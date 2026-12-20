"""Keyboard-only interaction and forced-colors smoke on staged HTML.

Browser emulation is not a manual WCAG audit or a screen-reader test.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE="http://127.0.0.1:8765/"
OUT=Path("/tmp/gs-website-previews")
OUT.mkdir(exist_ok=True)
report=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width in (390,1440):
        for locale in ("en-US","el-GR"):
            context=browser.new_context(viewport={"width":width,"height":900},locale=locale,reduced_motion="reduce",forced_colors="active")
            page=context.new_page()
            page.route("https://raw.githubusercontent.com/**",lambda r:r.abort())
            page.goto(BASE,wait_until="domcontentloaded")
            assert page.evaluate("matchMedia('(forced-colors: active)').matches")
            page.keyboard.press("Tab")
            assert page.locator("a.skip").evaluate("(el)=>el===document.activeElement")
            page.keyboard.press("Enter")
            assert page.locator("main#main").evaluate("(el)=>el===document.activeElement")
            menu=page.locator("#gs-mobile-nav")
            if width==390:
                menu.focus()
                page.keyboard.press("Enter")
                assert menu.get_attribute("aria-expanded")=="true"
                assert page.locator("header nav").evaluate("(el)=>el.contains(document.activeElement)")
                page.keyboard.press("Escape")
                assert menu.get_attribute("aria-expanded")=="false"
                assert menu.evaluate("(el)=>el===document.activeElement")
                page.keyboard.press("Space")
                assert page.locator("header nav").evaluate("(el)=>el.contains(document.activeElement)")
            directory=page.locator("header .site-product-menu summary")
            directory.focus()
            page.keyboard.press("Enter")
            assert directory.locator("..").get_attribute("open") is not None
            page.keyboard.press("Escape")
            assert directory.locator("..").get_attribute("open") is None
            assert directory.evaluate("(el)=>el===document.activeElement")
            if width==390:
                assert menu.get_attribute("aria-expanded")=="true"
            search=page.locator("header [data-global-search]")
            search.focus()
            page.keyboard.press("Enter")
            page.locator("#gs-search-query").wait_for(state="visible")
            assert page.locator("#gs-search-query").evaluate("(el)=>el===document.activeElement")
            page.keyboard.type("GearWin")
            page.locator(".universal-result").first.wait_for(state="visible")
            page.keyboard.press("Escape")
            page.locator("#gs-universal-search").wait_for(state="hidden")
            origin=menu if width==390 else search
            page.wait_for_function("(el)=>el===document.activeElement",arg=origin.element_handle())
            page.goto(BASE+"features/",wait_until="domcontentloaded")
            query=page.locator("#feature-query")
            query.focus()
            page.keyboard.type("GearWin")
            assert page.locator(".explorer-result").count()>0
            assert page.locator(".explorer-result").count()<109
            page.locator("#feature-reset").focus()
            page.keyboard.press("Enter")
            assert page.locator(".explorer-result").count()==109
            assert query.evaluate("(el)=>el===document.activeElement")
            page.goto(BASE+"gearwin/",wait_until="domcontentloaded")
            lab=page.locator("#gs-interactive-lab")
            lab.locator("summary").focus()
            page.keyboard.press("Enter")
            assert lab.get_attribute("open") is not None
            check=lab.locator("input[type=checkbox]").first
            old=lab.locator("[data-lab-output]").inner_text()
            check.focus()
            page.keyboard.press("Space")
            assert lab.locator("[data-lab-output]").inner_text()!=old
            lab.locator("summary").focus()
            page.keyboard.press("Enter")
            assert lab.get_attribute("open") is None
            report.append({"width":width,"locale":locale,"forced_colors":True,"skip_link":"pass","navigation":"pass","search_focus":"pass","explorer_reset":"pass","lab_keyboard":"pass"})
            context.close()
    browser.close()
(OUT/"keyboard-accessibility-report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print("PASS:",len(report),"keyboard interaction cases, forced-colors emulation; manual WCAG review still required")
