"""Automated browser checks for the standalone mock, not production RUX certification.
Run: python browser-test.py (Playwright + Chromium installed in QA environment).
Uses file://, no backend or external application services. Outputs JSON evidence.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent
URL = (ROOT / "index.html").as_uri()
REPORT = ROOT / "qa-results"
REPORT.mkdir(exist_ok=True)
results = []

def route(p, path):
    p.evaluate("(path) => location.hash = path", path)
    p.wait_for_function("(path) => location.hash === '#' + path", arg=path)
    p.wait_for_timeout(80)

def login(p, who):
    p.locator("#demo-role").select_option(who)
    p.wait_for_timeout(100)
    expect(p.locator("main h1")).to_be_visible()

def cmd(p, action, id=None, value=None, expect_error=False):
    sel = f'button[data-a="{action}"]'
    if id is not None:
        sel += f'[data-id="{id}"]'
    if value is not None:
        sel += f'[data-v="{value}"]'
    b = p.locator(sel).first
    expect(b).to_be_visible()
    b.click()
    d = p.locator("#confirm")
    if action not in ("register", "verify"):
        expect(d).to_be_visible()
        p.locator("#confirm-check").check()
        p.locator("#confirm-ok").click()
        expect(d).not_to_be_visible()
    expect(p.locator(".alert.success,.alert.error").first).to_be_visible(timeout=5000)
    p.wait_for_timeout(350)
    if expect_error:
        expect(p.locator(".alert.error").first).to_be_visible()
    else:
        expect(p.locator(".alert.success").first).to_be_visible()

def case(p, sub=""):
    route(p, "/app/repair-cases/REP-001" + ("/" + sub if sub else ""))

def portal(p, sub=""):
    route(p, "/portal/repair-cases/REP-001" + ("/" + sub if sub else ""))

def setup(p, stage):
    login(p, "R"); case(p); cmd(p, "assign", "REP-001")
    if stage == 1: return
    login(p, "C1"); portal(p, "diagnostic-consent"); cmd(p, "consent", "REP-001")
    login(p, "T"); case(p, "diagnostic"); cmd(p, "diagnose", "REP-001")
    if stage == 2: return
    login(p, "R"); case(p, "quotes"); cmd(p, "draft", "REP-001"); cmd(p, "submit", "REP-001")
    if stage == 3: return
    login(p, "C1"); portal(p, "quotes/1"); cmd(p, "accept", "REP-001")
    if stage == 4: return
    login(p, "S"); route(p, "/app/stock/parts/P2")
    p.locator("#qty-P2").fill("2"); cmd(p, "entryCost", "P2")
    route(p, "/app/stock/reservations"); cmd(p, "reserve", "REP-001")
    login(p, "T"); case(p, "interventions"); cmd(p, "plan", "REP-001")
    if stage == 5: return
    login(p, "S"); route(p, "/app/stock/reservations"); cmd(p, "issue", "REP-001")
    login(p, "T"); case(p, "interventions"); cmd(p, "start", "REP-001")
    if stage == 6: return
    cmd(p, "end", "REP-001"); case(p, "tests")
    cmd(p, "test", "REP-001", "0"); cmd(p, "test", "REP-001", "1"); cmd(p, "success", "REP-001")
    if stage == 7: return
    login(p, "R"); case(p, "finance"); cmd(p, "finalize", "REP-001")
    if stage == 8: return
    cmd(p, "pay", "REP-001")

def test(name, f, width=1440, theme="light"):
    ctx = browser.new_context(viewport={"width":width,"height":900}, color_scheme="light")
    p = ctx.new_page()
    errors = []
    p.on("pageerror", lambda err: errors.append(str(err)))
    try:
        p.goto(URL)
        p.locator("#theme-mode").select_option(theme)
        f(p)
        assert not errors, errors
        p.screenshot(path=str(REPORT / (name + ".png")), full_page=True)
        results.append({"test":name,"status":"PASS","width":width,"theme":theme,"evidence":name+".png"})
    except Exception as err:
        try: p.screenshot(path=str(REPORT / (name + ".png")), full_page=True)
        except Exception: pass
        results.append({"test":name,"status":"FAIL","width":width,"theme":theme,"error":str(err),"page_errors":errors})
    finally:
        ctx.close()

def theme_nav(p):
    login(p,"G")
    expect(p.locator("html")).to_have_attribute("data-theme","light")
    assert round(p.locator("aside").bounding_box()["width"])==256
    p.locator("[data-collapse]").click()
    p.wait_for_timeout(260)
    assert round(p.locator("aside").bounding_box()["width"])==72
    expect(p.locator('aside a[aria-label="Dossiers"]')).to_be_visible()
    p.locator('aside a[aria-label="Dossiers"]').click()
    expect(p.locator("main h1")).to_contain_text("Dossiers")
    p.locator("#theme-mode").select_option("dark")
    expect(p.locator("html")).to_have_attribute("data-theme","dark")
    p.locator("#theme-mode").select_option("system")
    p.emulate_media(color_scheme="dark")
    expect(p.locator("html")).to_have_attribute("data-theme","dark")
    p.emulate_media(color_scheme="light")
    expect(p.locator("html")).to_have_attribute("data-theme","light")
    expect(p.locator("main h1")).to_contain_text("Dossiers")

def drawer(p):
    login(p,"G")
    p.locator(".mobile-toggle").click()
    expect(p.locator('aside[role="dialog"][aria-modal="true"]')).to_be_visible()
    assert p.locator(".workspace").evaluate("(el)=>el.inert")
    assert p.locator(".demo").evaluate("(el)=>el.inert")
    for _ in range(20):
        p.keyboard.press("Tab")
        assert p.evaluate("!!document.activeElement.closest('aside')")
    for _ in range(20):
        p.keyboard.press("Shift+Tab")
        assert p.evaluate("!!document.activeElement.closest('aside')")
    p.keyboard.press("Escape")
    expect(p.locator("aside")).not_to_be_visible()
    expect(p.locator(".mobile-toggle")).to_be_focused()
    assert not p.locator(".workspace").evaluate("(el)=>el.inert")
    p.locator(".mobile-toggle").click()
    p.locator(".drawer-close").click()
    expect(p.locator(".mobile-toggle")).to_be_focused()
    p.locator(".mobile-toggle").click()
    p.locator(".drawer-backdrop").click(position={"x":p.viewport_size["width"]-8,"y":400})
    expect(p.locator("aside")).not_to_be_visible()
    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), "global horizontal overflow"
    p.emulate_media(reduced_motion="reduce")
    assert p.locator(".shell").evaluate("(el)=>getComputedStyle(el).transitionDuration")== "0s"

def roles(p):
    for who in ("G","R","T","S","C1","C2"):
        login(p,who)
        if who=="C2": expect(p.locator("main h1")).to_contain_text("Vérifiez")
    route(p,"/portal")
    expect(p.locator("main h1")).to_contain_text("Accès refusé")
    expect(p.locator("nav")).to_have_count(0)
    login(p,"C1"); route(p,"/portal/repair-cases/REP-002")
    expect(p.locator("main h1")).to_contain_text("Ressource introuvable")
    login(p,"T"); case(p)
    expect(p.locator("main h1")).to_contain_text("Ressource introuvable")
    login(p,"S"); route(p,"/app/dashboard")
    expect(p.locator("main h1")).to_contain_text("Accès refusé")

def last_manager(p):
    login(p,"G"); route(p,"/app/users")
    cmd(p,"accountToggle","G",expect_error=True)
    p.locator("#internal-role").select_option("G"); cmd(p,"accountCreate")
    opts=p.locator("#demo-role option").evaluate_all("(els)=>els.map(x=>x.value)")
    g=next(x for x in opts if x.startswith("U"))
    login(p,g); route(p,"/app/users"); cmd(p,"accountToggle","G")
    p.locator("#demo-role").select_option("G")
    expect(p.locator(".alert.error")).to_be_visible()

def d44(p):
    setup(p,5)
    login(p,"S"); route(p,"/app/stock/reservations")
    expect(p.locator("main")).to_contain_text("Lot complet réservé")
    login(p,"G"); route(p,"/app/settings")
    p.locator("#duration").fill("3600"); cmd(p,"duration")
    # Clock expires the active session; this may show a session-expired notice.
    b=p.locator('button[data-a="clock"][data-v="172800"]'); b.click()
    p.locator("#confirm-check").check(); p.locator("#confirm-ok").click(); p.wait_for_timeout(500)
    login(p,"S"); route(p,"/app/stock/reservations")
    expect(p.locator("main")).to_contain_text("Lot expiré")
    cmd(p,"issue","REP-001",expect_error=True)
    cmd(p,"releaseExpired")
    expect(p.locator("main")).to_contain_text("Lot à réserver")
    cmd(p,"tick")
    expect(p.locator("main")).to_contain_text("Lot complet réservé")

def lifecycle(p):
    setup(p,5)
    login(p,"T"); case(p,"interventions"); cmd(p,"start","REP-001",expect_error=True)
    login(p,"S"); route(p,"/app/stock/reservations"); cmd(p,"issue","REP-001")
    login(p,"T"); case(p,"interventions"); cmd(p,"start","REP-001")
    p.locator("#suspend-reason").fill("Obstacle"); cmd(p,"suspend","REP-001"); cmd(p,"resume","REP-001")
    cmd(p,"end","REP-001"); case(p,"tests"); cmd(p,"success","REP-001",expect_error=True)
    cmd(p,"testFail","REP-001","0"); expect(p.locator("main")).to_contain_text("Échoué")
    cmd(p,"newIntervention","REP-001")
    expect(p.locator("main")).to_contain_text("Intervention 1 terminée")

def payment(p):
    setup(p,8)
    p.locator("#payment").fill("500"); cmd(p,"pay","REP-001",expect_error=True)
    p.locator("#payment").fill("750")
    p.locator('button[data-a="pay"]').click()
    expect(p.locator("#confirm-text")).to_contain_text("750.00 MAD")
    p.keyboard.press("Escape")
    expect(p.locator("#confirm")).not_to_be_visible()
    expect(p.locator("main")).to_contain_text("Solde : 750.00 MAD")
    p.locator("#uncertain-next").check()
    p.locator('button[data-a="pay"]').dblclick()
    p.locator("#confirm-check").check(); p.locator("#confirm-ok").click()
    expect(p.locator(".alert.error").first).to_be_visible()
    expect(p.locator('button[data-a="pay"]')).to_be_disabled()
    p.locator('button[data-a="read"]').click()
    expect(p.locator("main")).to_contain_text("Solde : 0.00 MAD")
    case(p,"finance/corrections")
    expect(p.locator("main").get_by_text("ENCAISSEMENT · 750.00 MAD", exact=False)).to_have_count(1)
    case(p,"return"); cmd(p,"return","REP-001"); cmd(p,"return","REP-001",expect_error=True)

def filters(p):
    login(p,"R"); route(p,"/app/repair-cases")
    p.locator("#q").fill("REP-001")
    p.wait_for_timeout(450)
    expect(p.locator("#q")).to_have_value("REP-001")
    assert "q=REP-001" in p.url
    p.locator("#avancement").select_option("RECU")
    p.wait_for_timeout(450)
    assert "avancement=RECU" in p.url
    p.locator("#q").fill("introuvable")
    p.wait_for_timeout(450)
    expect(p.locator("main")).to_contain_text("Aucun résultat pour ces critères")
    p.go_back(); p.wait_for_timeout(150)
    expect(p.locator("#q")).to_have_value("REP-001")

def states(p):
    login(p,"G"); route(p,"/app/clients")
    for state, heading in [("loading","Chargement simulé"),("error","Erreur de lecture"),("empty","Aucune donnée"),("filled","Fiches clients")]:
        p.locator("#demo-state").select_option(state)
        expect(p.locator("main")).to_contain_text(heading)

def print_styles(p):
    setup(p,9); case(p,"documents")
    p.emulate_media(media="print")
    expect(p.locator(".demo")).not_to_be_visible()
    expect(p.locator("aside")).not_to_be_visible()
    expect(p.locator("main")).to_contain_text("ENCAISSEMENT")
    assert p.locator(".panel").first.evaluate("(el)=>getComputedStyle(el).backgroundColor") == "rgb(255, 255, 255)"

if __name__ == "__main__":
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True)
        test("RUX01-35-theme-desktop",theme_nav)
        for width in (360,768):
            for theme in ("light","dark"):
                test(f"RUX35-drawer-{width}-{theme}",drawer,width,theme)
        for theme in ("light","dark"):
            test(f"RUX01-02-roles-{theme}",roles,1440,theme)
            test(f"RUX06-manager-{theme}",last_manager,1440,theme)
            test(f"RUX19-20-D44-{theme}",d44,1440,theme)
            test(f"RUX22-23-lifecycle-{theme}",lifecycle,1440,theme)
            test(f"RUX27-30-36-payment-{theme}",payment,1440,theme)
            test(f"RUX33-states-{theme}",states,1440,theme)
            test(f"RUX31-print-{theme}",print_styles,1440,theme)
        test("RUX34-url",filters)
        browser.close()
    (REPORT / "results.json").write_text(json.dumps(results,ensure_ascii=False,indent=2), encoding="utf-8")
    print(json.dumps(results,ensure_ascii=False,indent=2))
    raise SystemExit(int(any(r["status"]!="PASS" for r in results)))
