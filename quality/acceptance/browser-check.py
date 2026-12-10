"""Browser checks in the git-archive copy only; no tracked checkout mutation."""
import json
import sys
from pathlib import Path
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
    def on_socket(ws):
        if "/_next/webpack-hmr" in ws.url:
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
        dark.focus()
        page.keyboard.press("Enter")
        expect(dark).to_have_attribute("aria-pressed", "true")
        expect(page.locator("html")).to_have_class("dark")
        assert dark.evaluate("(el) => parseFloat(getComputedStyle(el).minHeight)") >= 44
        page.screenshot(path=str(evidence / "theme-dark.png"))
        page.reload(wait_until="networkidle")
        expect(dark).to_have_attribute("aria-pressed", "true")
        expect(page.locator("html")).to_have_class("dark")
        light.focus()
        page.keyboard.press("Space")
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
        assert sockets, "No HMR WebSocket observed"
        # Trigger a real Fast Refresh on the disposable copy only.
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
    finally:
        source.write_text(original)
        browser.close()
        (evidence / "browser-results.json").write_text(json.dumps(results, indent=2))
print(json.dumps(results))
