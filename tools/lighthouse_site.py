"""Local Lighthouse CLI reports; no external deployment or score assertions."""
import json,os,subprocess,statistics
from pathlib import Path
out=Path("/tmp/gs-website-previews")
out.mkdir(exist_ok=True)
cli=Path(os.environ["GS_LIGHTHOUSE_CLI"])
assert cli.is_file()
summary=[]
for route,label in [("","home"),("features/","features")]:
    for mode in ("mobile","desktop"):
        runs=[]
        for attempt in range(1,4):
            file=out/f"lighthouse-{label}-{mode}-{attempt}.json"
            args=[str(cli),"http://127.0.0.1:8766/"+route,"--quiet","--port=0","--output=json","--output-path="+str(file),
                  "--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage","--only-categories=performance,accessibility,best-practices,seo"]
            if mode=="desktop":args.append("--preset=desktop")
            subprocess.run(args,check=True,timeout=120)
            data=json.loads(file.read_text(encoding="utf-8"))
            if data.get("runtimeError"):raise RuntimeError(data["runtimeError"])
            scores={k:round(v["score"]*100) if v.get("score") is not None else None for k,v in data["categories"].items()}
            audits=data["audits"]
            metrics={k:audits.get(k,{}).get("numericValue") for k in ("first-contentful-paint","largest-contentful-paint","total-blocking-time","cumulative-layout-shift","speed-index")}
            runs.append({"attempt":attempt,"scores":scores,"metrics":metrics,"report":file.name})
            print("LIGHTHOUSE_RUN",label,mode,attempt,scores,metrics,flush=True)
            for key in ("layout-shifts","cls-culprits-insight","lcp-breakdown-insight","long-tasks","bootup-time","mainthread-work-breakdown"):
                if key in audits:print("DIAGNOSTIC",label,mode,attempt,key,json.dumps(audits[key].get("details",{}),ensure_ascii=False)[:12000],flush=True)
        medians={k:statistics.median(r["scores"][k] for r in runs) for k in runs[0]["scores"]}
        metrics={k:statistics.median(r["metrics"][k] for r in runs) for k in runs[0]["metrics"] if all(isinstance(r["metrics"][k],(int,float)) for r in runs)}
        record={"page":label,"mode":mode,"scores":medians,"metrics":metrics,"runs":runs}
        summary.append(record)
        print("LIGHTHOUSE_MEDIAN",label,mode,medians,metrics,flush=True)
(out/"lighthouse-summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
