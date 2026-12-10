"""Browser checks in the git-archive copy only; no tracked checkout mutation."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

evidence = Path(sys.argv[1])
source = Path("frontend/src/app/foundation-page.tsx")
original = source.read_text()
assert original.count(">Socle technique<") == 1
results = {}
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(color_scheme="light", viewport={"width": 1280, "height": 900})
    sockets = []
    frames = []
    diagnostics = []
    def record(kind, message):
        diagnostics.append({"kind": kind, "message": str(message)[:1200]})
    def response_seen(response):
        if response.status >= 400:
            record("http", f"{response.status} {urlsplit(response.url).path}")
    page.on("response", response_seen)
    page.on("requestfailed", lambda request: record("requestfailed", f"{urlsplit(request.url).path}: {request.failure}"))
    page.on("pageerror", lambda error: record("pageerror", error))
    page.on("console", lambda message: record("console", message.text) if message.type in ("error", "warning") else None)
    def wait_for_theme_hydration():
        # The provider sets inline colorScheme only in its client layout effect.
        page.wait_for_function("['light', 'dark'].includes(document.documentElement.style.colorScheme)", timeout=30000)
    def on_socket(ws):
        if urlsplit(ws.url).path == "/_next/hmr":
            sockets.append(ws.url)
            ws.on("framereceived", lambda payload: frames.append(True))
    page.on("websocket", on_socket)
    try:
        response = page.goto("http://localhost:8080/", wait_until="networkidle", timeout=90000)
        assert response.status == 200
        expect(page.get_by_role("heading", name="Socle technique")).to_be_visible()
        dark = page.get_by_role("button", name="Sombre")
        light = page.get_by_role("button", name="Clair")
        system = page.get_by_role("button", name="Système")
        wait_for_theme_hydration()
        dark.focus()
        expect(dark).to_be_focused()
        dark.press("Enter")
        expect(dark).to_have_attribute("aria-pressed", "true")
        expect(page.locator("html")).to_have_class("dark")
        assert dark.evaluate("(el) => parseFloat(getComputedStyle(el).minHeight)") >= 44
        page.screenshot(path=str(evidence / "theme-dark.png"))
        page.reload(wait_until="networkidle")
        wait_for_theme_hydration()
        expect(dark).to_have_attribute("aria-pressed", "true")
        expect(page.locator("html")).to_have_class("dark")
        light.focus()
        expect(light).to_be_focused()
        light.press("Space")
        expect(light).to_have_attribute("aria-pressed", "true")
        expect(page.locator("html")).not_to_have_class("dark")
        system.click()
        expect(system).to_have_attribute("aria-pressed", "true")
        page.emulate_media(color_scheme="dark")
        expect(page.locator("html")).to_have_class("dark")
        page.emulate_media(color_scheme="light")
        expect(page.locator("html")).not_to_have_class("dark")
        page.screenshot(path=str(evidence / "theme-light.png"))
        results["FT-08"] = "PASS: Base UI buttons, Tailwind, keyboard, themes, preference reload"
        assert sockets, "No Next.js /_next/hmr WebSocket observed"
        print("FT-10: observed Next.js /_next/hmr WebSocket")
        # Trigger a real Fast Refresh on the disposable copy only.
        frames.clear()
        source.write_text(original.replace(">Socle technique<", ">Socle technique FT-10<"))
        expect(page.get_by_role("heading", name="Socle technique FT-10")).to_be_visible(timeout=90000)
        assert frames, "No HMR frames observed"
        source.write_text(original)
        expect(page.get_by_role("heading", name="Socle technique", exact=True)).to_be_visible(timeout=90000)
        response = page.goto("http://localhost:8080/app/dashboard", wait_until="networkidle")
        assert response.status == 404
        expect(page.get_by_role("heading", name="Page indisponible")).to_be_visible()
        assert page.reload(wait_until="networkidle").status == 404
        results["FT-10"] = "PASS: real HMR change and restore, gateway reload, expected 404"
    except Exception:
        page.screenshot(path=str(evidence / "browser-failure.png"))
        raise
    finally:
        source.write_text(original)
        print(json.dumps(diagnostics, indent=2))
        (evidence / "browser-diagnostics.json").write_text(json.dumps(diagnostics, indent=2))
        browser.close()
        (evidence / "browser-results.json").write_text(json.dumps(results, indent=2))
print(json.dumps(results))
