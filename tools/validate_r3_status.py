"""Validate sanitized R3 status overlay without changing the original requirements.
Run: python tools/validate_r3_status.py [path] [--self-test].
Only verifies registry structure and arithmetic, not truth of cited external evidence.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path

ALLOWED = {"planned", "partial", "failed_ci", "blocked_original_files", "certified"}
def require(ok, message):
    if not ok:
        raise ValueError(message)

def validate(d):
    rows = d["packages"]
    by_id = {p["id"]: p for p in rows}
    require(len(rows) == len(by_id) == d["package_count"] == 104, "duplicate/missing IDs")
    require(sum(len(p["depends_on"]) for p in rows) == d["dependency_count"] == 238, "dependency count changed")
    visiting, done = set(), set()
    def visit(i):
        require(i in by_id, f"unknown dependency {i}")
        require(i not in visiting, f"dependency cycle {i}")
        if i in done:
            return
        visiting.add(i)
        p = by_id[i]
        require(len(set(p["depends_on"])) == len(p["depends_on"]), f"duplicate dependency {i}")
        require(p["status"] in ALLOWED and p["baseline_status"] in ALLOWED, f"bad status {i}")
        if p["status"] != p["baseline_status"] or p["basis"] == "scoped_evidence":
            require(p.get("evidence", {}).get("ref") and p["evidence"].get("scope"), f"missing evidence {i}")
        if p["status"] == "certified":
            require(p.get("acceptance_evidence"), f"missing full acceptance {i}")
        for dep in p["depends_on"]:
            visit(dep)
            if p["status"] == "certified":
                require(by_id[dep]["status"] == "certified", f"unclosed dependency {i}")
        visiting.remove(i)
        done.add(i)
    for i in by_id:
        visit(i)
    require(dict(Counter(p["baseline_status"] for p in rows)) == d["baseline"], "baseline mismatch")
    counts = dict(Counter(p["status"] for p in rows))
    require(counts == d["counts"], "status count mismatch")
    pct = round((counts.get("partial", 0) * .5 + counts.get("certified", 0)) / len(rows) * 100, 2)
    require(pct == d["weighted_percent"], "weighted score mismatch")
    owners = {}
    for p in rows:
        o = owners.setdefault(p["owner"], {"total": 0, "partial": 0, "certified": 0})
        o["total"] += 1
        if p["status"] in ("partial", "certified"):
            o[p["status"]] += 1
    require(owners == d["by_owner"], "owner counts mismatch")
    return pct

def self_test(d):
    def rejects(mutator):
        bad = copy.deepcopy(d)
        mutator(bad)
        try:
            validate(bad)
        except ValueError:
            return
        raise AssertionError("invalid registry accepted")
    rejects(lambda x: x["packages"][1].update(id=x["packages"][0]["id"]))
    rejects(lambda x: x["packages"][0]["depends_on"].append("MISSING"))
    rejects(lambda x: x.update(weighted_percent=99))
    def fake_cert(x):
        x["packages"][0]["status"] = "certified"
    rejects(fake_cert)
    def cycle(x):
        p = next(p for p in x["packages"] if p["depends_on"])
        p["depends_on"][0] = p["id"]
    rejects(cycle)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", default="docs/roadmap/R3-EVIDENCE-STATUS.json")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    d = json.loads(Path(args.path).read_text(encoding="utf-8"))
    pct = validate(d)
    if args.self_test:
        self_test(d)
    print(f"R3 overlay: {len(d['packages'])} IDs; {d['dependency_count']} edges; {pct:.2f}% weighted evidence. Not release certification.")
