"""Refresh release metadata using only the explicitly public app allowlist."""
import json, os, re, urllib.request
from datetime import datetime, timezone
from pathlib import Path
root=Path(__file__).resolve().parents[1]
repos=["Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"]
file=root/"release-data.js"
old=json.loads(file.read_text(encoding="utf-8").split("=",1)[1].strip().rstrip(";"))
headers={"Accept":"application/vnd.github+json","User-Agent":"GS-App-Labs-Catalogue"}
if os.environ.get("GH_TOKEN"): headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as f:return json.load(f)
releases={}
for repo in repos:
    base=f"https://api.github.com/repos/gs-applabs/{repo}"
    meta=get(base)
    if meta.get("private") or meta.get("archived"):raise RuntimeError(f"Repository is not public and active: {repo}")
    r=get(base+"/releases/latest")
    if r["draft"] or r["prerelease"]:raise RuntimeError(f"Unexpected non-stable release: {repo}")
    assets=r["assets"]
    options=[a for a in assets if re.search(r"setup.*\.exe$",a["name"],re.I)]
    if len(options)!=1:raise RuntimeError(f"Ambiguous installer for {repo}")
    a=options[0]
    prefix=f"https://github.com/gs-applabs/{repo}/releases/download/"
    if not a["browser_download_url"].startswith(prefix):raise RuntimeError("Unexpected asset host")
    checksum=next((x["browser_download_url"] for x in assets if x["name"]==a["name"]+".sha256"),None)
    portable=next((x["browser_download_url"] for x in assets if x["name"].lower().endswith("-portable.zip")),None)
    releases[repo]={"tag":r["tag_name"],"date":r["published_at"][:10],"installer":{"name":a["name"],"url":a["browser_download_url"],"size":a["size"],"downloads":a["download_count"]},"checksum":checksum,"release":r["html_url"],"portable":portable}
if old["releases"]!=releases:
    new={"updated":datetime.now(timezone.utc).date().isoformat(),"releases":releases}
    file.write_text("window.GS_RELEASES = "+json.dumps(new,ensure_ascii=False,indent=2)+";\n",encoding="utf-8")
    print("Release metadata updated.")
else:print("No changes.")
