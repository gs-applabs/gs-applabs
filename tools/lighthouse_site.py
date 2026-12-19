"""Local Lighthouse CLI reports; no external deployment or score assertions."""
import json,os,subprocess
from pathlib import Path
out=Path("/tmp/gs-website-previews")
out.mkdir(exist_ok=True)
cli=Path(os.environ["GS_LIGHTHOUSE_CLI"])
assert cli.is_file()
for route,label in [("","home"),("features/","features")]:
    for mode in ("mobile","desktop"):
        file=out/f"lighthouse-{label}-{mode}.json"
        args=[str(cli),"http://127.0.0.1:8766/"+route,"--quiet","--port=0","--output=json","--output-path="+str(file),
              "--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage","--only-categories=performance,accessibility,best-practices,seo"]
        if mode=="desktop":args.append("--preset=desktop")
        subprocess.run(args,check=True,timeout=120)
        data=json.loads(file.read_text(encoding="utf-8"))
        if data.get("runtimeError"):raise RuntimeError(data["runtimeError"])
        print(label,mode,{k:round(v["score"]*100) if v.get("score") is not None else None for k,v in data["categories"].items()},flush=True)
