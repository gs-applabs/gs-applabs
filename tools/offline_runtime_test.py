"""Exercise the actual staged worker with both network emulation and a stopped origin."""
import json,subprocess,sys,time,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright, Error
BASE="http://127.0.0.1:8767/"
OUT=Path("/tmp/gs-website-previews")
OUT.mkdir(exist_ok=True)
def start_server():
    server=subprocess.Popen([sys.executable,"-m","http.server","8767","--bind","127.0.0.1","--directory","/tmp/gs-public"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                with urllib.request.urlopen(BASE,timeout=1):return server
            except OSError:time.sleep(.2)
        raise RuntimeError("Dedicated offline-test origin did not start")
    except BaseException:
        stop_server(server)
        raise
def stop_server(server):
    if server.poll() is None:
        server.terminate()
        try:server.wait(timeout=5)
        except subprocess.TimeoutExpired:server.kill();server.wait()
server=start_server()
try:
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
        stop_server(server)
        context.set_offline(True)
        response=page.goto(BASE+"gearwin/",wait_until="domcontentloaded")
        actual=page.locator("h1").first.inner_text() if page.locator("h1").count() else "(no heading)"
        print("Offline response:",response.status if response else None,"worker:",response.from_service_worker if response else None,"heading:",actual,flush=True)
        assert response and response.from_service_worker
        assert actual=="GS App Labs — Offline manual",actual
        assert page.locator("main article").count()==109
        assert page.locator("#offline-troubleshooting").count()==1
        assert page.locator("#offline-troubleshooting ol li").count()==8
        assert "No files are read" in page.locator("#offline-troubleshooting").inner_text()
        assert page.locator("a[href*='releases/download']").count()==0
        assert page.locator("script").count()==0
        for route in ["release-data.js","assets/not-an-approved-installer.exe"]:
            try:page.goto(BASE+route,wait_until="domcontentloaded",timeout=10000)
            except Error:pass
            else:assert page.locator("h1").count()==0 or "Offline manual" not in page.locator("h1").first.inner_text(),route
        server=start_server()
        context.set_offline(False)
        page.goto(BASE+"support.html",wait_until="domcontentloaded")
        page.locator("#gs-offline-enable").click()
        page.wait_for_function("async()=>!(await navigator.serviceWorker.getRegistration()) && !(await caches.keys()).some(n=>n.startsWith('gs-offline-guide:'))",timeout=30000)
        page.wait_for_function("()=>document.querySelector('#gs-offline-status').textContent.toLowerCase().includes('cache cleared')",timeout=30000)
        context.close()
        browser.close()
finally:
    stop_server(server)
report={"initial_opt_in":"pass","cache_only_manual":"pass","origin_stopped":True,"offline_product_fallback":"pass","feature_records":109,"non_document_routes_not_substituted":"pass","unregister_and_clear":"pass"}
(OUT/"offline-runtime-report.json").write_text(json.dumps(report,indent=2)+"\n")
print("PASS: actual offline origin shutdown, 109-feature fallback, no catalogue/binary cache, disable and clear")
