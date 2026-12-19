"""Exercise the actual staged opt-in offline worker, not a mock."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, Error
BASE="http://127.0.0.1:8765/"
OUT=Path("/tmp/gs-website-previews")
OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch()
    context=browser.new_context(service_workers="allow",locale="en-US")
    page=context.new_page()
    page.goto(BASE+"support.html",wait_until="domcontentloaded")
    toggle=page.locator("#gs-offline-enable")
    assert toggle.is_enabled()
    assert page.evaluate("async()=>!(await navigator.serviceWorker.getRegistration())")
    toggle.click()
    page.wait_for_function("async()=>{const r=await navigator.serviceWorker.getRegistration();return r?.active?.state==='activated' && !!navigator.serviceWorker.controller}",timeout=30000)
    page.wait_for_function("()=>document.querySelector('#gs-offline-status').textContent.includes('Offline manual ready')",timeout=30000)
    cache=page.evaluate("async()=>{const names=await caches.keys();return Object.fromEntries(await Promise.all(names.map(async n=>[n,(await (await caches.open(n)).keys()).map(r=>r.url)])))}")
    assert len(cache)==1,cache
    assert next(iter(cache)).startswith("gs-offline-guide:/:"),cache
    assert next(iter(cache.values()))==[BASE+"offline-guide.html"],cache
    context.set_offline(True)
    page.goto(BASE+"gearwin/",wait_until="domcontentloaded")
    assert page.locator("h1").inner_text()=="GS App Labs — Offline manual"
    assert page.locator("main article").count()==109
    assert page.locator("a[href*='releases/download']").count()==0
    assert page.locator("script").count()==0
    for route in ["release-data.js","assets/not-an-approved-installer.exe"]:
        try:
            page.goto(BASE+route,wait_until="domcontentloaded",timeout=10000)
        except Error:
            pass
        else:
            assert page.locator("h1").count()==0 or "Offline manual" not in page.locator("h1").first.inner_text(),route
    context.set_offline(False)
    page.goto(BASE+"support.html",wait_until="domcontentloaded")
    page.locator("#gs-offline-enable").click()
    page.wait_for_function("async()=>!(await navigator.serviceWorker.getRegistration()) && !(await caches.keys()).some(n=>n.startsWith('gs-offline-guide:'))",timeout=30000)
    assert "cache cleared" in page.locator("#gs-offline-status").inner_text().lower()
    context.close()
    browser.close()
report={"initial_opt_in":"pass","cache_only_manual":"pass","offline_product_fallback":"pass","feature_records":109,"non_document_routes_not_substituted":"pass","unregister_and_clear":"pass"}
(OUT/"offline-runtime-report.json").write_text(json.dumps(report,indent=2)+"\n")
print("PASS: actual offline opt-in, 109-feature fallback, no catalogue/binary cache, disable and clear")
