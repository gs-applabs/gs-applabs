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
        page=browser.new_page(viewport=size,locale="en-US",color_scheme="dark")
        errors=[];page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto(base,wait_until="domcontentloaded")
        assert page.locator(".appcard:visible").count()==9
        assert page.locator('meta[name="referrer"]').get_attribute("content")=="strict-origin-when-cross-origin"
        assert page.locator('script[type="application/ld+json"]').count()==1
        assert page.request.get(base+"robots.txt").ok
        assert page.locator('meta[http-equiv="Content-Security-Policy"]').count()==1
        assert page.locator(".home-feature").count()==9
        assert page.locator(".hero-art[role=group]").count()==1
        assert page.locator(".home-feature-media img[src^=\'assets/home-captures/\']").count()==7
        assert page.locator(".spot-link img").evaluate("(img)=>img.src")==base+"assets/home-captures/opsis-wallpapers.webp"
        import json
        captures=json.loads(page.request.get(base+"assets/home-captures/manifest.json").text())
        assert len(captures)==7
        for capture in captures:
            response=page.request.get(base+capture["preview"])
            assert response.ok and len(response.body())==capture["bytes"]<=300*1024
        for slug in ("opsis","hellenika","world-literature","enfia"):
            icon=page.locator(f'a.orbit-tile[href="{slug}/"] img')
            assert icon.get_attribute("src")==f"assets/projects/{slug}-verified-r41.webp"
            assert page.request.get(base+icon.get_attribute("src")).ok
        assert page.locator(".home-feature[data-home-kind=diagram]").count()==2
        assert page.locator(".home-feature[data-home-kind=synthetic]").count()==1
        assert page.locator(".spot-dots button").count()==9
        assert page.locator(".spot-dots button:enabled").count()==9
        assert page.locator("#gs-spot-play").is_enabled()
        page.locator(".spot-dots button").last.click()
        assert "Illustrative workflow" in page.locator(".spot-evidence").inner_text()
        page.locator(".spot-dots button").first.click()
        assert page.locator("#gs-spot-film video").get_attribute("src") is None
        page.locator("#gs-spot-play").click()
        page.wait_for_function("() => {const v=document.querySelector(\'#gs-spot-film video\');return v && !v.closest(\'[hidden]\') && v.readyState>=1}",timeout=30000)
        page.locator("#gs-spot-close").click()
        assert page.locator("#gs-spot-film").is_hidden()
        assert page.locator(".development-notice").is_visible()
        assert page.locator(".appcard .product-stage").count()==9
        assert page.locator("#downloads tbody tr").count()==6
        assert page.locator("#gs-download-grid").get_attribute("data-prebuilt")=="true"
        assert page.locator(".appcard .gs-platform-downloads").count()==9
        assert page.locator("#gs-download-grid .download-product").count()==9
        assert page.locator("#gs-download-grid .linux-roadmap button:disabled").count()==9
        assert page.locator("#gs-download-grid [data-platform-download]").count()==8
        assert page.locator(".release-timeline-row").count()==6
        page.locator("#gs-compat-app").select_option("gearwin")
        page.locator("#gs-compat-os").select_option("Linux")
        assert page.locator(".compatibility-result a.primary").count()==0
        page.locator("#gs-compat-os").select_option("Windows 11 x64")
        assert page.locator(".compatibility-result a.primary").count()==1
        page.locator('[data-download-filter="windows"]').click()
        assert page.locator("#gs-download-grid .download-product").count()==6
        page.locator('[data-download-filter="pending"]').click()
        assert page.locator("#gs-download-grid .download-product").count()==3
        assert page.locator("#gs-download-grid [data-platform-download]").count()==0
        page.locator('[data-download-filter="linux"]').click()
        assert page.locator("#gs-download-grid .linux-roadmap:visible").count()==9
        assert page.locator("#gs-download-grid [data-platform-download]:visible").count()==0
        page.locator('[data-download-filter="all"]').click()
        if name=="mobile":
            page.locator("#gs-mobile-nav").click()
        page.locator("header [data-global-search]").click()
        page.locator("#gs-search-query").fill("GearWin")
        assert page.locator("#gs-universal-search").is_visible()
        assert page.locator(".universal-result").count()>0
        page.keyboard.press("Escape")
        page.locator("#gs-universal-search").wait_for(state="hidden")
        page.locator('[data-filter="finance"]').click()
        assert page.locator(".appcard:visible").count()==1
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
        page.goto(base+"features/",wait_until="domcontentloaded")
        assert page.locator("#feature-results").get_attribute("data-prebuilt")=="true"
        assert page.locator(".site-breadcrumb").count()==1
        assert page.locator("#gs-mobile-nav").count()==1
        assert page.locator(".site-product-menu").count()==1
        assert page.locator("[data-static-features][aria-current=page]").count()==1
        assert page.locator(".explorer-result").count()==109
        page.locator("#gs-app-comparison summary").click()
        page.locator("#gs-compare-left").select_option("media")
        page.locator("#gs-compare-right").select_option("gearwin")
        assert page.locator(".comparison-product").count()==2
        assert page.locator(".comparison-product").first.locator("li").count()==10
        page.locator("#feature-stage").select_option("r41")
        assert page.locator(".explorer-result").count()==10
        page.locator("#feature-product").select_option("hellenika")
        assert page.locator(".explorer-result").count()==5
        page.locator("#feature-reset").click()
        page.locator("#feature-query").fill("χρονολογιο")
        assert page.locator(".explorer-result").count()>0
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        page.locator("#feature-reset").click()
        page.locator("#feature-product").select_option("crawler")
        assert page.locator(".explorer-result").count()==16
        page.locator(".explorer-result h2 a").first.click()
        assert page.locator("[data-product-tour=crawler]").count()==1
        assert page.locator("#product-switch").input_value()=="crawler"
        page.locator("#product-switch").select_option("gearwin")
        page.locator(".product-switcher button").click()
        assert page.locator("[data-product-tour=gearwin]").count()==1
        for slug in ["opsis","gearwin","media","crawler","kombos","chronikologio"]:
            page.goto(base+slug+".html",wait_until="domcontentloaded")
            assert page.locator("[data-download]").first.get_attribute("href").startswith("https://github.com/gs-applabs/")
            page.locator("[data-image]").first.click()
            assert page.locator("#lightbox").is_visible()
            page.keyboard.press("Escape")
            assert not page.locator("#lightbox").is_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),slug
        for slug,count in [("crawler",16),("chronikologio",13),("opsis",14),("gearwin",12),("media",10),("kombos",9),("hellenika",11),("world-literature",10),("enfia",9),("opsis-ui",5)]:
            page.goto(base+slug+"/",wait_until="domcontentloaded")
            assert page.locator(".feature-row").count()==count
            lab=page.locator("#gs-interactive-lab")
            assert lab.count()==1
            lab.locator("summary").click()
            assert lab.locator("[data-lab-output]").is_visible()
            old=lab.locator("[data-lab-output]").inner_text()
            control=lab.locator(".lab-inputs input,.lab-inputs select").first
            tag=control.evaluate("(e)=>e.tagName")
            typ=control.get_attribute("type")
            if tag=="SELECT":
                control.select_option(index=1)
            elif typ=="checkbox":
                control.click()
            elif typ=="range":
                control.fill("2")
            elif typ=="date":
                control.fill("2026-01-03")
            assert lab.locator("[data-lab-output]").inner_text()!=old,slug
            lab.locator("button").filter(has_text="Reset example").click()
            assert lab.locator("[data-lab-output]").inner_text()==old,slug
            lab.locator("summary").click()
            page.locator("#gs-tour-search").fill("zzzz-no-such-feature")
            assert page.locator(".feature-row:visible").count()==0
            page.locator("#gs-tour-search").fill("")
            page.locator("#gs-tour-tools button").click()
            assert page.locator("[data-product-tour]").evaluate("(el) => el.classList.contains(\'reading-mode\')")
            page.locator("#gs-tour-tools button").click()
            assert page.locator(".feature-share").count()==count
            assert page.locator(".feature-index-grid[role=navigation][aria-label]").count()==1
            if page.locator(".theme-comparison").count():
                paired=page.locator(".theme-comparison").first
                assert paired.locator("summary").is_visible()
                assert paired.locator(".theme-compare-frame img").count()==2
                assert paired.locator(".compare-dark").get_attribute("src") is None
            assert page.locator("[data-demo]").count()==count
            assert page.locator(".generated-illustration").count()==count
            for clip in page.locator("[data-clip]").evaluate_all("(nodes) => nodes.map(n=>n.dataset.clip)"):
                for file in [clip,clip.replace(".webm",".webp"),clip.replace(".webm",".mp4")]:
                    response=page.request.head(base+"assets/feature-demos/"+file)
                    assert response.ok,(file,response.status)
            assert page.locator(".appcard").count()==0
            assert page.locator(".feature-index-grid a").count()==count
            assert page.locator(".development-notice").is_visible()
            assert page.locator(".product-stage").is_visible()
            if slug in {"hellenika","world-literature"}:
                assert page.locator(".roadmap-preview").is_visible()
                assert "1.5.0" in page.locator(".roadmap-preview").inner_text()
            if slug in {"hellenika","world-literature","enfia","opsis-ui"}:
                assert page.locator("[data-download]").count()==0
            else:
                assert page.locator("[data-download]").first.get_attribute("href").startswith("https://github.com/gs-applabs/")
            page.evaluate("localStorage.removeItem('gs-theme')")
            page.emulate_media(color_scheme="light")
            page.reload(wait_until="domcontentloaded")
            assert page.locator("html").get_attribute("data-theme")=="light"
            if page.locator(".product-banner").count():
                assert page.locator(".product-banner").get_attribute("src").endswith("-light.svg")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),slug
            page.screenshot(path=str(out/f"{slug}-{name}-light.png"))
            page.locator("#lang").click()
            assert page.locator("html").get_attribute("lang")=="el"
            assert "ΥΠΟ ΑΝΑΠΤΥΞΗ" in page.locator(".development-label").inner_text()
            page.locator("[data-next]").first.click()
            assert page.locator("[data-counter]").first.inner_text()=="2 / 2"
            page.locator("[data-prev]").first.click()
            assert page.locator("[data-counter]").first.inner_text()=="1 / 2"
            page.locator("[data-video]").first.click()
            page.wait_for_function("() => {const v=document.querySelector('[data-demo] video');return v && !v.hidden && v.readyState>=1 && v.duration>=7.9}",timeout=30000)
            page.locator("[data-prev]").first.click()
            assert page.locator("[data-demo] video").first.is_hidden()
            poster=page.locator(".generated-illustration").first
            poster.wait_for(state="visible",timeout=30000)
            assert poster.locator("img").evaluate("(img) => img.complete && img.naturalWidth===960")
            poster.locator("[data-tour-image]").click()
            assert page.locator("#lightbox").is_visible()
            page.keyboard.press("Escape")
            assert not page.locator("#lightbox").is_visible()
            page.emulate_media(color_scheme="dark")
            page.wait_for_function("document.documentElement.dataset.theme==='dark'")
            if page.locator(".product-banner").count():
                assert page.locator(".product-banner").get_attribute("src").endswith("-dark.svg")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),slug
            page.screenshot(path=str(out/f"{slug}-{name}-dark.png"))
            page.locator("#lang").click()
            assert page.locator("html").get_attribute("lang")=="en"
        page.goto(base+"showcase.html",wait_until="domcontentloaded")
        assert page.locator("video").count() >= 6
        for video in page.locator("video").all():
            poster=video.get_attribute("poster")
            if poster:
                assert poster.endswith(".webp"),poster
                assert page.request.get(base+poster).ok,poster
        page.goto(base+"support.html",wait_until="domcontentloaded")
        assert page.request.get(base+"site.webmanifest").ok
        assert page.request.get(base+"offline-guide.html").ok
        assert "Offline manual" in page.request.get(base+"offline-guide.html").text()
        assert page.locator("#trust-center .trust-metric").count()==6
        assert page.locator("#gs-support-builder").is_visible()
        page.locator("#gs-support-app").select_option("gearwin")
        assert page.locator("#gs-support-save").is_disabled()
        page.locator("#gs-support-version").select_option("v7.0.0")
        page.locator("#gs-support-os").select_option("win11")
        report=json.loads(page.locator("#gs-support-preview").inner_text())
        assert report["product"]=="gearwin" and report["version"]=="v7.0.0"
        assert report["release"]["notes"]=="https://github.com/gs-applabs/GearWin/releases/tag/v7.0.0"
        assert report["device_inspected"] is False and report["logs_collected"] is False
        page.locator("#gs-support-consent").check()
        assert page.locator("#gs-support-save").is_enabled()
        page.locator("#gs-support-os").select_option("linux")
        assert page.locator("#gs-support-save").is_disabled()
        assert "No verified Linux installer" in page.locator("#gs-support-advice").inner_text()
        page.locator("#gs-support-consent").check()
        with page.expect_download() as downloaded:
            page.locator("#gs-support-save").click()
        assert downloaded.value.suggested_filename=="gs-support-gearwin.json"
        saved=json.loads(Path(downloaded.value.path()).read_text(encoding="utf-8"))
        assert saved==json.loads(page.locator("#gs-support-preview").inner_text())
        assert saved["os"]=="linux" and page.locator("#gs-support-save").is_disabled()
        page.locator("#gs-support-app").select_option("hellenika")
        report=json.loads(page.locator("#gs-support-preview").inner_text())
        assert report["version"] is None and report["release"] is None
        assert page.locator("#gs-support-links a").count()==1
        page.locator("#lang").click()
        assert page.locator("#gs-support-save").is_disabled()
        assert page.locator("#gs-support-app").input_value()=="hellenika"
        page.locator("#lang").click()
        page.locator("#gs-support-reset").click()
        assert page.locator("#gs-support-version").input_value()=="unknown"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        page.locator("#gs-faq-search").fill("warning")
        assert page.locator("#faq details:visible").count()==1
        page.locator("#faq summary:visible").first.click()
        assert page.locator("#faq details:visible").first.get_attribute("open") is not None
        page.locator("#gs-faq-search").fill("")
        assert not errors,errors
        page.close()
    # Validate the no-JavaScript homepage against the same staged release snapshot.
    fallback=browser.new_context(java_script_enabled=False,viewport={"width":1440,"height":1000},locale="en-US")
    page=fallback.new_page()
    page.goto(base,wait_until="domcontentloaded")
    assert page.locator("#gs-hero-spotlight").is_visible()
    assert page.locator("#gs-download-grid .download-product").count()==9
    assert page.locator(".appcard .gs-platform-downloads").count()==9
    assert page.locator(".spot-link").get_attribute("href")=="opsis/#wallpapers"
    assert page.locator(".spot-dots button:disabled").count()==9
    assert page.locator("#gs-spot-play").is_disabled()
    assert page.locator(".spot-count").inner_text()=="1 / 9"
    assert page.locator(".spot-evidence").inner_text()=="Development capture"
    import json
    releases=json.loads(page.request.get(base+"release-data.js").text().split("=",1)[1].strip().rstrip(";"))["releases"]
    for repo,release in releases.items():
        anchors=page.locator(f'a[data-download="{repo}"]')
        assert anchors.count()>0,repo
        for anchor in anchors.all():
            assert anchor.get_attribute("href")==release["installer"]["url"],repo
    for route in ("features/","features.html"):
        page.goto(base+route,wait_until="domcontentloaded")
        assert page.locator(".explorer-result").count()==109
        assert page.locator(".site-breadcrumb").count()==1
        assert page.locator(".explorer-result h2 a").first.get_attribute("href")
    fallback.close()
    print("PASS: no-JavaScript homepage, initial feature preview and exact release fallbacks.")
    browser.close()
print("PASS: desktop/mobile filters, translations, themes, download links, lightbox, FAQ, ten product routes, development labels, preview-only download policy and video playback.")
