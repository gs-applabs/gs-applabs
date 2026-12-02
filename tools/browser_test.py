"""Exercise the website itself; save screenshots from Chromium."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import time,urllib.request
out=Path("/tmp/gs-website-previews");out.mkdir(exist_ok=True)
base="http://127.0.0.1:8765/"
for _ in range(50):
    try:
        urllib.request.urlopen(base,timeout=1).close();break
    except OSError:time.sleep(.2)
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for name,size in [("desktop",{"width":1440,"height":1000}),("mobile",{"width":390,"height":844})]:
        page=browser.new_page(viewport=size,locale="en-US")
        errors=[];page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto(base,wait_until="domcontentloaded")
        assert page.locator(".appcard:visible").count()==6
        page.locator('[data-filter="media"]').click()
        assert page.locator(".appcard:visible").count()==1
        page.locator('[data-filter="all"]').click()
        page.locator("#search").fill("GearWin")
        assert page.locator(".appcard:visible").count()==1
        page.locator("#search").fill("")
        page.locator("#lang").click()
        assert page.locator("html").get_attribute("lang")=="el"
        page.locator("#theme").click()
        assert page.locator("html").get_attribute("data-theme")=="light"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),name
        page.locator("#theme").click()
        assert page.locator("html").get_attribute("data-theme")=="glass"
        page.locator("#theme").click();page.locator("#lang").click()
        page.screenshot(path=str(out/f"home-{name}.png"),full_page=True)
        for slug in ["opsis","gearwin","media","crawler","kombos","chronikologio"]:
            page.goto(base+slug+".html",wait_until="domcontentloaded")
            assert page.locator("[data-download]").get_attribute("href").startswith("https://github.com/gs-applabs/")
            page.locator("[data-image]").first.click()
            assert page.locator("dialog").is_visible()
            page.keyboard.press("Escape")
            assert not page.locator("dialog").is_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),slug
        page.goto(base+"showcase.html",wait_until="domcontentloaded")
        assert page.locator("video").count() >= 6
        for video in page.locator("video").all():
            poster=video.get_attribute("poster")
            if poster:
                assert poster.endswith(".webp"),poster
                assert page.request.get(base+poster).ok,poster
        page.goto(base+"support.html",wait_until="domcontentloaded")
        page.locator("summary").first.click()
        assert page.locator("details").first.get_attribute("open") is not None
        assert not errors,errors
        page.close()
    browser.close()
print("PASS: desktop/mobile filters, translations, themes, download links, lightbox and FAQ.")
