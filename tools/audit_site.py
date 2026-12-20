"""Report-only baseline: accessibility findings and local lab timings."""
import json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
from contrast_evidence import sample_case, recheck_baseline
base="http://127.0.0.1:8765/"
out=Path("/tmp/gs-website-previews")
out.mkdir(exist_ok=True)
axe=Path(os.environ["GS_AXE_PATH"])
assert axe.is_file()
routes=["","features/","support.html","showcase.html","opsis/","gearwin/","media/","crawler/","kombos/","chronikologio/","hellenika/","world-literature/","enfia/","opsis-ui/"]
report=[]
contrast_report=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for route,width,theme in [(r,w,t) for r,w in ([(r,1440) for r in routes]+[("",390),("gearwin/",390)]) for t in ("dark","light","glass")]:
        context=browser.new_context(viewport={"width":width,"height":900},locale="el-GR",color_scheme="dark",reduced_motion="reduce")
        page=context.new_page()
        page.add_init_script("localStorage.setItem(\'gs-theme\',"+json.dumps(theme)+")")
        page.goto(base+route,wait_until="domcontentloaded")
        assert page.locator("html").get_attribute("data-theme")==theme
        lab=page.locator("#gs-interactive-lab")
        if lab.count():lab.locator("summary").click()
        # Explicitly render deferred cards for a full-page audit, not only the viewport.
        page.add_style_tag(content=".explorer-result,.home-feature,.appcard{content-visibility:visible!important;contain-intrinsic-size:none!important}")
        page.add_script_tag(path=str(axe))
        result=page.evaluate("async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})")
        timing=page.evaluate("()=>{const n=performance.getEntriesByType('navigation')[0];return {domContentLoadedMs:n.domContentLoadedEventEnd,resources:performance.getEntriesByType('resource').length,localTransferredBytes:performance.getEntriesByType('resource').filter(r=>r.name.startsWith(location.origin+'/')).reduce((n,r)=>n+r.transferSize,0)}}")
        report.append({"route":route or "/","width":width,"theme":theme,"lab_open":bool(lab.count()),"violations":result["violations"],"incomplete":result["incomplete"],"passed_rules":len(result["passes"]),"timing":timing})
        print(route or "/",width,theme,"axe violations:",len(result["violations"]),flush=True)
        for v in result["violations"]:
            print("AXE",v["id"],[(n["target"],n.get("failureSummary","")) for n in v["nodes"][:3]],flush=True)
        # Diagnostic only: this cannot clear an axe finding or grant WCAG conformance.
        try:
            sampled=sample_case(page,result)
            sampled["status"]="sampled"
            sampled["pass23_regression"]=recheck_baseline(page,route,width,theme)
        except Exception as error:
            sampled={"status":"diagnostic-error","error":str(error),"sampled_selectors":0,"below_threshold_samples":0}
        contrast_report.append({"route":route or "/","width":width,"theme":theme,**sampled})
        for item in sampled.get("pass23_regression",[]):
            print("CONTRAST_RECHECK",route,width,theme,item["status"],item["selector"],item["baseline_ratio"],(item["measurement"] or {}).get("min_ratio"),flush=True)
        print("CONTRAST_SCREEN",route or "/",width,theme,sampled["status"],sampled["sampled_selectors"],sampled["below_threshold_samples"],flush=True)
        context.close()
    browser.close()
(out/"accessibility-performance-baseline.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("REPORT:",len(report),"cases; zero-violation cases:",sum(not r["violations"] for r in report),"; rule findings:",sum(len(r["violations"]) for r in report),"; automated findings require manual review; local lab timings are not Lighthouse or field Core Web Vitals.")

# Preserve unresolved findings as an explicit review queue, not automatic failures or passes.
from collections import Counter
queue=[]
for case in report:
    for rule in case["incomplete"]:
        queue.append({"route":case["route"],"width":case["width"],"theme":case["theme"],"rule":rule["id"],"nodes":len(rule["nodes"]),"targets":[n["target"] for n in rule["nodes"]]})
counts=Counter(r["rule"] for r in queue)
(out/"manual-accessibility-review.json").write_text(json.dumps({"status":"manual-review-required" if queue else "no-axe-incomplete-records","case_rule_records":len(queue),"by_rule":dict(counts),"records":queue,"limitations":["Axe incomplete is not an automatic violation or a manual pass.","Review contrast against actual composed backgrounds, keyboard and screen-reader behavior, and video alternatives separately."]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("MANUAL_REVIEW",dict(counts),flush=True)

contrast_summary={"status":"screening-only","cases":contrast_report,"sampled_selectors":sum(r["sampled_selectors"] for r in contrast_report),"below_threshold_samples":sum(r["below_threshold_samples"] for r in contrast_report),"diagnostic_errors":sum(r["status"]=="diagnostic-error" for r in contrast_report),"limitations":["Measured only visible direct text at up to four scroll positions per case.","The screenshot suppresses text fill while preserving CSS color. Other content, overlays, clipping, gradients and rendering changes can affect conservative pixel samples.","Icons, unsupported color/paint states and offscreen or unmatched nodes are not cleared.","A low sample requires visual confirmation; a high sample does not certify WCAG.","Original axe incomplete findings remain in the manual review queue."]}
(out/"rendered-contrast-screening.json").write_text(json.dumps(contrast_summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("CONTRAST_SCREEN_SUMMARY",{k:v for k,v in contrast_summary.items() if k not in ("cases","limitations")},flush=True)

baseline_results=[{"route":c["route"],"width":c["width"],"theme":c["theme"],**r} for c in contrast_report for r in c.get("pass23_regression",[])]
baseline_summary={"expected":18,"reported":len(baseline_results),"measured":sum(r["measurement"] is not None for r in baseline_results),"at_or_above_threshold":sum(r["status"]=="at-or-above-threshold" for r in baseline_results),"below_threshold":sum(r["status"]=="below-threshold" for r in baseline_results),"unmeasured":sum(r["status"]=="unmeasured" for r in baseline_results),"status":"screening-only","records":baseline_results}
(out/"contrast-pass23-regression.json").write_text(json.dumps(baseline_summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("CONTRAST_RECHECK_SUMMARY",{k:v for k,v in baseline_summary.items() if k!="records"},flush=True)
