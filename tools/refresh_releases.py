"""Refresh public catalogue only from explicitly approved exact release identities.

The approval file is a reviewed repository input, not a certification generator.
Existing catalogue entries are retained until a reviewed replacement is supplied.
Never treat distribution/release-specs.json (drafts) or releases/latest as approval.
"""
import json
import os
import re
import tempfile
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOS = ("Opsis", "GearWin", "OpsisMediaSuite", "OpsisNewsCrawler", "Kombos", "san-shmera")
SHA = re.compile(r"[a-f0-9]{64}")
TAG = re.compile(r"v[0-9]+(?:\.[0-9]+){1,3}")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
COMMIT = re.compile(r"[a-f0-9]{40}")
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "GS-App-Labs-Catalogue"}
if os.environ.get("GH_TOKEN"):
    HEADERS["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RuntimeError("Unexpected release API redirect")


def get(url):
    if not url.startswith("https://api.github.com/repos/gs-applabs/"):
        raise ValueError("Unexpected API origin")
    with urllib.request.build_opener(NoRedirect()).open(
        urllib.request.Request(url, headers=HEADERS), timeout=30
    ) as response:
        payload = response.read(4 * 1024 * 1024 + 1)
        if len(payload) > 4 * 1024 * 1024:
            raise ValueError("Release metadata too large")
        return json.loads(payload, object_pairs_hook=unique_object)


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("Duplicate approval key")
        out[key] = value
    return out


def asset(release, repo, tag, spec):
    if set(spec) != {"name", "id", "bytes", "sha256"}:
        raise ValueError("Unexpected approved asset fields")
    name = spec["name"]
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError("Invalid asset name")
    if type(spec["id"]) is not int or spec["id"] <= 0 or type(spec["bytes"]) is not int or not 0 < spec["bytes"] <= 1073741824:
        raise ValueError("Invalid asset identity")
    if not isinstance(spec["sha256"], str) or not SHA.fullmatch(spec["sha256"]):
        raise ValueError("Invalid asset digest")
    matches = [a for a in release["assets"] if a["name"] == name]
    if len(matches) != 1:
        raise RuntimeError("Missing or duplicate approved asset")
    item = matches[0]
    url = f"https://github.com/gs-applabs/{repo}/releases/download/{tag}/{name}"
    if (item["id"], item["size"], item.get("digest"), item["browser_download_url"]) != (
        spec["id"], spec["bytes"], "sha256:" + spec["sha256"], url
    ):
        raise RuntimeError("Approved asset identity changed")
    return item


def approved_entry(repo, spec):
    if set(spec) != {"tag", "releaseId", "sourceCommit", "installer", "checksum", "portable", "approvalEvidence"}:
        raise ValueError("Unexpected approval fields")
    tag = spec["tag"]
    if not isinstance(tag, str) or not TAG.fullmatch(tag) or not isinstance(spec["sourceCommit"], str) or not COMMIT.fullmatch(spec["sourceCommit"]):
        raise ValueError("Invalid tag or source commit")
    if type(spec["releaseId"]) is not int or spec["releaseId"] <= 0:
        raise ValueError("Invalid release ID")
    # An explicit review reference is required; this code cannot establish its
    # authenticity or the physical acceptance itself. Repository review is the gate.
    if not isinstance(spec["approvalEvidence"], str) or not spec["approvalEvidence"].strip() or len(spec["approvalEvidence"]) > 512:
        raise ValueError("Missing review evidence")
    base = f"https://api.github.com/repos/gs-applabs/{repo}"
    meta = get(base)
    if meta.get("private") is not False or meta.get("archived") is not False:
        raise RuntimeError("Public active repository required")
    release = get(base + "/releases/tags/" + tag)
    source = get(base + "/commits/" + tag)
    if (release.get("draft") is not False or release.get("prerelease") is not False or
        release.get("tag_name") != tag or release.get("id") != spec["releaseId"] or
        source.get("sha") != spec["sourceCommit"]):
        raise RuntimeError("Approved release/tag changed")
    exe = asset(release, repo, tag, spec["installer"])
    checksum = asset(release, repo, tag, spec["checksum"])
    if not re.fullmatch(r".*setup.*\.exe", exe["name"], re.I) or checksum["name"] != exe["name"] + ".sha256" or checksum["size"] > 4096:
        raise ValueError("Invalid installer/checksum pairing")
    portable = None if spec["portable"] is None else asset(release, repo, tag, spec["portable"])
    if portable is not None and not portable["name"].lower().endswith("-portable.zip"):
        raise ValueError("Invalid portable asset")
    published = release.get("published_at")
    if not isinstance(published, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", published):
        raise ValueError("Invalid publication timestamp")
    datetime.strptime(published, "%Y-%m-%dT%H:%M:%SZ")
    if type(exe.get("download_count")) is not int or exe["download_count"] < 0:
        raise ValueError("Invalid download count")
    return {"tag":tag, "date":published[:10],
            "installer":{"name":exe["name"],"url":exe["browser_download_url"],"size":exe["size"],
                         "downloads":exe["download_count"],"sha256":spec["installer"]["sha256"]},
            "checksum":checksum["browser_download_url"],
            "release":f"https://github.com/gs-applabs/{repo}/releases/tag/{tag}",
            "portable":None if portable is None else portable["browser_download_url"]}


def refresh():
    file = ROOT / "release-data.js"
    old = json.loads(file.read_text(encoding="utf-8").split("=", 1)[1].strip().rstrip(";"),
                     object_pairs_hook=unique_object)
    approvals = json.loads((ROOT / "distribution/catalogue-approvals.json").read_text(encoding="utf-8"),
                           object_pairs_hook=unique_object)
    if set(approvals) != {"schema", "approved"} or approvals["schema"] != 1 or not isinstance(approvals["approved"], dict):
        raise ValueError("Invalid approval schema")
    approved = approvals["approved"]
    if set(approved) - set(REPOS) or set(old["releases"]) != set(REPOS):
        raise ValueError("Unexpected public catalogue scope")
    releases = dict(old["releases"])
    for repo in REPOS:
        if repo in approved:
            releases[repo] = approved_entry(repo, approved[repo])
        else:
            print(f"{repo}: retained existing catalogue entry; no approved replacement")
    if releases == old["releases"]:
        print("No changes.")
        return
    new = {"updated": datetime.now(timezone.utc).date().isoformat(), "releases": releases}
    # All approvals must pass before any write. Replace in the same directory.
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=file.parent,
                                         prefix=".release-data-", delete=False) as handle:
            tmp = Path(handle.name)
            handle.write("window.GS_RELEASES = " + json.dumps(new, ensure_ascii=False, indent=2) + ";\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, file)
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()
    print("Approved release metadata updated.")


if __name__ == "__main__":
    refresh()
