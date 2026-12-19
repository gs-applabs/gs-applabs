#!/usr/bin/env python3
"""Read-only pinned checkout; no push, merge, or credentials."""
import json, pathlib, subprocess, sys
lock=json.loads(pathlib.Path(__file__).with_name("LOCK.json").read_text(encoding="utf-8"))
if len(sys.argv)!=2: raise SystemExit("Usage: python fetch-handoff.py NEW_CHECKOUT_DIRECTORY")
dest=pathlib.Path(sys.argv[1]).resolve()
if dest.exists(): raise SystemExit("Destination already exists; choose an empty new path")
subprocess.run(["git","clone","--no-checkout","https://github.com/"+lock["repo"]+".git",str(dest)],check=True)
subprocess.run(["git","-C",str(dest),"fetch","origin",lock["branch"]],check=True)
subprocess.run(["git","-C",str(dest),"checkout","--detach",lock["candidate"]],check=True)
actual=subprocess.check_output(["git","-C",str(dest),"rev-parse","HEAD"],text=True).strip()
if actual!=lock["candidate"]: raise SystemExit("Unexpected candidate SHA")
print("Pinned candidate:",actual)
print("Inspect git branch -a, open PRs, and exact CI before creating a work branch.")
