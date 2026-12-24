"""Read-only source inventory for the R5 baseline and Linux capability contract.

Usage: py tools/roadmap/inventory_platforms.py SCAN_DIR [--prs prs.json]

SCAN_DIR holds bare clones named <repo>.git (--filter=tree:0 is enough; trees and
the few inspected blobs are fetched on demand). Writes two generated records:

  docs/roadmap/R5.0/BASELINE-HEADS.json    exact heads and ahead/behind (R45-GOV-01)
  docs/roadmap/R5.0/SOURCE-INVENTORY.json  project files per default head (R45-LNX-01)

It reads project files only. It builds nothing and certifies nothing.
"""
import argparse
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/roadmap/R5.0"
REPOS = ("Opsis", "GearWin", "OpsisMediaSuite", "OpsisNewsCrawler", "Kombos", "san-shmera",
         "EnfiaPro", "HELLENIKA", "Pagkosmia-Logotechnia-App", "Opsis.UI-public")
SKIP = re.compile(r"(^|/)(node_modules|bin|obj|archive|_handoff|CLAUDE_CODE_HANDOFF|publish|dist|history)/", re.I)
TEST = re.compile(r"test|fixture|smoke|bench|probe|harness|sample|capture", re.I)
# Source markers that prove a project reaches Windows APIs despite a neutral TFM.
NATIVE = re.compile(r"\[(?:DllImport|LibraryImport)\b|Microsoft\.Win32|System\.Windows\b|Windows\.Win32|\bRegistry(?:Key)?\.")
WINDOWS_PACKAGE = re.compile(r"Win32|\.Windows\b|windows-x|WebView2|System\.Management|LibreHardwareMonitor|TraceEvent|ProtectedData|System\.Speech", re.I)


def git(repo, *args):
    return subprocess.run(["git", "--git-dir", str(repo), *args], check=True, capture_output=True,
                          timeout=600).stdout.decode("utf-8", "replace")


def heads(repo):
    default = git(repo, "symbolic-ref", "--short", "HEAD").strip()
    branches = []
    for line in git(repo, "for-each-ref", "--format=%(refname:short) %(objectname) %(committerdate:short)",
                    "refs/heads").splitlines():
        name, sha, date = line.rsplit(" ", 2)
        behind, ahead = git(repo, "rev-list", "--left-right", "--count", f"{default}...{sha}").split()
        branches.append({"name": name, "sha": sha, "date": date, "ahead": int(ahead), "behind": int(behind)})
    return {"defaultBranch": default, "head": git(repo, "rev-parse", "HEAD").strip(),
            "branches": sorted(branches, key=lambda b: b["name"])}


def local(tag):
    return tag.rsplit("}", 1)[-1]


def csproj(text, everything=False):
    tree = ET.fromstring(text.lstrip("﻿"))
    values, packages, references = {}, [], []
    for node in tree.iter():
        key = local(node.tag)
        if key in ("TargetFramework", "TargetFrameworks", "RuntimeIdentifier", "RuntimeIdentifiers",
                   "UseWPF", "UseWindowsForms", "OutputType") and node.text or everything and node.text and node.text.strip():
            values.setdefault(key, node.text.strip())
        elif key == "PackageReference" and node.get("Include"):
            packages.append(node.get("Include"))
        elif key == "ProjectReference" and node.get("Include"):
            references.append(node.get("Include").replace("\\", "/"))
    return values, sorted(packages), sorted(references)


def evaluate(value, properties):
    """Substitute $(Name) from Directory.Build.props; unknown names stay as written."""
    return re.sub(r"\$\((\w+)\)", lambda m: properties.get(m.group(1), m.group(0)), value)


def classify(values, packages, markers):
    frameworks = values.get("TargetFrameworks") or values.get("TargetFramework") or ""
    reasons = []
    if "-windows" in frameworks:
        reasons.append("windows target framework")
    for key in ("UseWPF", "UseWindowsForms"):
        if values.get(key, "").lower() == "true":
            reasons.append(key)
    if (values.get("RuntimeIdentifier") or values.get("RuntimeIdentifiers") or "").startswith("win"):
        reasons.append("Windows runtime identifier")
    reasons += [f"package {p}" for p in packages if WINDOWS_PACKAGE.search(p)]
    if markers:
        reasons.append(f"Windows API markers in {markers} source file(s)")
    if reasons:
        return "windows_bound", reasons
    if not frameworks or "$(" in frameworks:
        return "unresolved", ["target framework comes from a property this scan does not evaluate"]
    return "portable_candidate_unverified", ["no Windows marker found; not built or run on Linux"]


def projects(repo):
    files = git(repo, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    found, properties = [], {}
    if "Directory.Build.props" in files:
        properties = csproj(git(repo, "show", "HEAD:Directory.Build.props"), everything=True)[0]
    for path in files:
        if SKIP.search(path):
            continue
        if path.endswith(".csproj"):
            try:
                values, packages, references = csproj(git(repo, "show", f"HEAD:{path}"))
            except ET.ParseError as error:
                found.append({"path": path, "kind": "dotnet", "targetFramework": "", "testOrTool": bool(TEST.search(path)),
                              "packages": [], "projectReferences": [], "classification": "unresolved",
                              "reasons": [f"project file is not well-formed XML: {error}"]})
                continue
            values = {key: evaluate(value, properties) for key, value in values.items()}
            frameworks = values.get("TargetFrameworks") or values.get("TargetFramework") or ""
            markers = 0
            if "-windows" not in frameworks and not TEST.search(path):
                folder = path.rsplit("/", 1)[0] + "/" if "/" in path else ""
                for source in files:
                    if source.startswith(folder) and source.endswith(".cs") and not SKIP.search(source):
                        markers += bool(NATIVE.search(git(repo, "show", f"HEAD:{source}")))
            state, reasons = classify(values, packages, markers)
            found.append({"path": path, "kind": "dotnet", "targetFramework": frameworks,
                          "testOrTool": bool(TEST.search(path)), "packages": packages,
                          "projectReferences": references, "classification": state, "reasons": reasons})
        elif path == "package.json" or path.endswith("/package.json"):
            data = json.loads(git(repo, "show", f"HEAD:{path}").lstrip("﻿"))
            build = data.get("build") or {}
            electron = "electron" in {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            if electron:
                found.append({"path": path, "kind": "electron", "testOrTool": False,
                              "packagingTargets": sorted(k for k in ("win", "linux", "mac") if k in build),
                              "packages": sorted(data.get("dependencies", {})),
                              "classification": "portable_shell_unverified" if "linux" in build else "windows_packaged_only",
                              "reasons": ["Electron renderer; Linux needs a build target, native providers and real tests"]})
    return sorted(found, key=lambda p: p["path"])


def write(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scan", type=Path)
    parser.add_argument("--prs", type=Path, help="gh search prs --json repository,number,title,updatedAt")
    args = parser.parse_args()
    observed = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    open_prs = None
    if args.prs:
        raw = args.prs.read_bytes()
        rows = json.loads(raw.decode("utf-16" if raw[:2] == b"\xff\xfe" else "utf-8-sig"))
        open_prs = {}
        for row in rows:
            open_prs.setdefault(row["repository"]["name"], []).append(row["number"])
    baseline, inventory = {}, {}
    for name in REPOS:
        repo = args.scan / f"{name}.git"
        if not repo.is_dir():
            sys.exit(f"missing clone: {repo}")
        baseline[name] = heads(repo)
        baseline[name]["openPullRequests"] = None if open_prs is None else sorted(open_prs.get(name, []))
        inventory[name] = {"head": baseline[name]["head"], "projects": projects(repo)}
        print(name, len(baseline[name]["branches"]), "branches,", len(inventory[name]["projects"]), "projects")
    write("BASELINE-HEADS.json", {"schema": 1, "requirement": "R45-GOV-01", "observedUtc": observed,
          "scope": "Branch heads and open PR numbers only. ahead > 0 means commits not reachable from the default branch; "
                   "it does not show whether the same change already landed by another commit. No semantic reconciliation.",
          "repositories": baseline})
    write("SOURCE-INVENTORY.json", {"schema": 1, "requirement": "R45-LNX-01", "observedUtc": observed,
          "scope": "Project files at each default-branch head. Other branches are not scanned. Nothing was built or run.",
          "repositories": inventory})


if __name__ == "__main__":
    main()
