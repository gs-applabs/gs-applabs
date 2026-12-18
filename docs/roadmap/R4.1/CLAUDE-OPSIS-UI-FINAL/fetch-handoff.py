#!/usr/bin/env python3
"""Read-only pinned checkout bootstrap; no project execution or push."""
import argparse, json, pathlib, re, subprocess
p=argparse.ArgumentParser()
p.add_argument("--out",required=True)
p.add_argument("--consumers",action="store_true")
a=p.parse_args()
lock=json.loads(pathlib.Path(__file__).with_name("LOCK.json").read_text(encoding="utf-8"))
root=pathlib.Path(a.out).expanduser().resolve()
root.mkdir(parents=True,exist_ok=False)
for s in lock["sources"]:
    if not a.consumers and s["id"] not in ("provider","roadmap"): continue
    if not re.fullmatch(r"[A-Za-z0-9._-]+",s["id"]) or not re.fullmatch(r"gs-applabs/[A-Za-z0-9._-]+",s["repo"]) or not re.fullmatch(r"[0-9a-f]{40}",s["sha"]): raise SystemExit("Invalid locked source")
    dest=root/s["id"]
    subprocess.run(["git","init",str(dest)],check=True)
    subprocess.run(["git","-C",str(dest),"remote","add","origin","https://github.com/"+s["repo"]+".git"],check=True)
    subprocess.run(["git","-C",str(dest),"fetch","--depth=1","origin",s["sha"]],check=True)
    subprocess.run(["git","-C",str(dest),"checkout","--detach","FETCH_HEAD"],check=True)
    got=subprocess.check_output(["git","-C",str(dest),"rev-parse","HEAD"],text=True).strip()
    if got!=s["sha"]: raise SystemExit("Pinned SHA mismatch")
    print("VERIFIED",s["id"],got)
print("Pinned source checkouts ready; no code executed or production changed.")
