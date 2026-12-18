"""Cross-engine responsive smoke tests on the packaged site, not physical devices."""
import json,time,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
base="http://127.0.0.1:8765/"
out=Path("/tmp/gs-website-previews");out.mkdir(exist_ok=True)
for _ in range(50):
    try:
        urllib.request.urlopen(base,timeout=1).close();break
    except OSError:time.sleep(.2)
report=[]
with sync_playwright() as p:
    for engine in ("chromium","firefox","webkit"):
        browser=getattr(p,engine).launch(headless=True)
        for width in (320,390,768,1024,1440):
            context=browser.new_context(viewport={"width":width,"height":900},locale="el-GR",color_scheme="dark",reduced_motion="reduce")
            page=context.new_page();errors=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            # The layout is tested independently of third-party image service availability.
            page.route("https://raw.githubusercontent.com/**",lambda route:route.abort())
            page.goto(base,wait_until="domcontentloaded")
            assert page.locator("#gs-download-grid .download-product").count()==9,(engine,width)
            assert page.locator("html").get_attribute("lang")=="el",(engine,width)
            assert page.locator("#gs-spot-film video").get_attribute("src") is None
            if width<=760:
                page.locator("#gs-mobile-nav").click()
                assert page.locator("header nav").is_visible()
            page.locator("header [data-global-search]").click()
            page.locator("#gs-search-query").fill("GearWin")
            assert page.locator(".universal-result").count()>0
            page.keyboard.press("Escape")
            page.locator("#gs-universal-search").wait_for(state="hidden")
            checks=[]
            for theme in ("dark","light","glass"):
                assert page.locator("html").get_attribute("data-theme")==theme
                page.evaluate("window.scrollTo(0,0)")
                # Report real overflow; never silently clip the page to pass.
                extent=page.evaluate("({viewport:innerWidth,document:document.documentElement.scrollWidth})")
                checks.append({"theme":theme,**extent,"overflow":max(0,extent["document"]-extent["viewport"])})
                page.locator("#theme").click()
            page.locator("#lang").click()
            assert page.locator("html").get_attribute("lang")=="en"
            page.goto(base+"gearwin/",wait_until="domcontentloaded")
            assert page.locator(".feature-row").count()==12
            page.locator("#gs-tour-search").fill("zzzz-no-such-feature")
            assert page.locator(".feature-row:visible").count()==0
            page.locator("#gs-tour-search").fill("")
            page.locator("#gs-tour-tools button").click()
            assert page.locator("[data-product-tour]").evaluate("(el)=>el.classList.contains('reading-mode')")
            page.locator("#gs-tour-tools button").click()
            assert not errors,(engine,width,errors)
            report.append({"engine":engine,"viewport":width,"home_layout":checks,"script_errors":errors,"core_interactions":"pass"})
            context.close()
        browser.close()
(out/"cross-browser-report.json").write_text(json.dumps(report,indent=2)+"\n")
overflow=[(r["engine"],r["viewport"],c["theme"],c["overflow"]) for r in report for c in r["home_layout"] if c["overflow"]>1]
print("Cross-browser cases:",len(report),"; home theme measurements:",sum(len(r["home_layout"]) for r in report))
assert not overflow,overflow
print("PASS: 3 engines, 5 viewport widths, 3 themes; core navigation and guide interactions")
