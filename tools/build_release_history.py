"""Version history and installer digests for the catalogued releases.

  py tools/build_release_history.py --from DIR  refresh the snapshot from DIR/rel-<repo>.json
                                                (gh api repos/gs-applabs/<repo>/releases?per_page=100)
  py tools/build_release_history.py             rewrite the support.html section from the snapshot
  py tools/build_release_history.py --check     fail if the section is out of date

Only the catalogued release and older ones are listed; a newer release does not
appear until the catalogue approves it. This adds no download control.
"""
import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from platform_matrix import cell, replace_block, require  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "distribution/release-history.json"
PAGE = ROOT / "support.html"
BEGIN, END = "<!-- gs:release-history -->", "<!-- /gs:release-history -->"
NAMES = {"Opsis": "OPSIS Spectrum", "GearWin": "GearWin", "OpsisMediaSuite": "OPSIS Media Suite",
         "OpsisNewsCrawler": "OPSIS News Crawler", "Kombos": "Kombos AI", "san-shmera": "Χρονικολόγιο"}
TAG = re.compile(r"v[0-9]+(?:\.[0-9]+){1,3}")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
SHA = re.compile(r"[0-9a-f]{64}")
LIMIT = 5


def catalogue():
    text = (ROOT / "release-data.js").read_text(encoding="utf-8")
    return json.loads(text.split("=", 1)[1].strip().rstrip(";"))["releases"]


def version(tag):
    parts = [int(n) for n in tag[1:].split(".")]
    return parts + [0] * (4 - len(parts))


def read_api(path):
    raw = path.read_bytes()
    return json.loads(raw.decode("utf-16" if raw[:2] == b"\xff\xfe" else "utf-8-sig"))


def snapshot_from(folder, approved):
    products = {}
    for repo, entry in approved.items():
        releases = read_api(folder / f"rel-{repo}.json")
        listed = sorted((r for r in releases if TAG.fullmatch(r["tag_name"]) and not r["draft"] and not r["prerelease"]
                         and version(r["tag_name"]) <= version(entry["tag"])),
                        key=lambda r: version(r["tag_name"]), reverse=True)
        require(listed and listed[0]["tag_name"] == entry["tag"], f"{repo}: catalogued release not found")
        assets = [a for a in listed[0]["assets"] if a["name"] == entry["installer"]["name"]]
        require(len(assets) == 1 and assets[0]["size"] == entry["installer"]["size"],
                f"{repo}: published installer differs from the catalogue")
        digest = (assets[0].get("digest") or "").removeprefix("sha256:")
        require(SHA.fullmatch(digest), f"{repo}: GitHub reports no digest")
        products[repo] = {"tag": entry["tag"], "installer": entry["installer"]["name"],
                          "size": entry["installer"]["size"], "sha256": digest,
                          "versions": [{"tag": r["tag_name"], "date": r["published_at"][:10]} for r in listed[:LIMIT]]}
    return {"schema": 1, "observedUtc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
            "source": "GitHub release API. Digests are as reported by GitHub; installers were not downloaded or run.",
            "products": products}


def validate(snapshot, approved):
    require(snapshot.get("schema") == 1, "unknown schema")
    require(set(snapshot["products"]) == set(approved) <= set(NAMES), "history and catalogue products differ")
    for repo, item in snapshot["products"].items():
        entry = approved[repo]
        require((item["tag"], item["installer"], item["size"]) ==
                (entry["tag"], entry["installer"]["name"], entry["installer"]["size"]),
                f"{repo}: history is for a different catalogue entry; refresh it")
        require(SHA.fullmatch(item["sha256"]), f"{repo}: bad digest")
        require(entry["installer"].get("sha256") in (None, item["sha256"]), f"{repo}: digest differs from the catalogue")
        require(item["versions"] and item["versions"][0]["tag"] == item["tag"], f"{repo}: current version missing")
        for row in item["versions"]:
            require(TAG.fullmatch(row["tag"]) and DATE.fullmatch(row["date"]), f"{repo}: bad version row")


def section(snapshot):
    blocks = []
    for repo, item in snapshot["products"].items():
        name = NAMES[repo]
        links = "".join(
            f'<li><a href="https://github.com/gs-applabs/{repo}/releases/tag/{row["tag"]}" rel="noopener">'
            f'{html.escape(name)} {row["tag"]}</a> · <time datetime="{row["date"]}">{row["date"]}</time></li>'
            for row in item["versions"])
        blocks.append(f'<details><summary>{html.escape(name)} · {item["tag"]}</summary><ul>{links}</ul>'
                      f'<p><span>SHA-256 · {html.escape(item["installer"])} ({item["size"]} bytes)</span></p>'
                      f'<p><code class="digest">{item["sha256"]}</code></p></details>')
    observed = snapshot["observedUtc"][:10]
    lead = (f"Release notes of the catalogued version and the versions before it. Digests as reported by GitHub on {observed}; "
            "compare them with the file you downloaded.",
            f"Σημειώσεις της έκδοσης του καταλόγου και των προηγούμενων. Τα digest είναι όπως τα δήλωσε το GitHub στις {observed}· "
            "σύγκρινέ τα με το αρχείο που κατέβασες.")
    return (f'<section class="section" id="version-history">'
            f'{cell(("Versions and checksums", "Εκδόσεις και checksums"), "h2")}'
            f'{cell(lead, "p", " class=" + chr(34) + "lead" + chr(34))}{"".join(blocks)}</section>')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--from", dest="folder", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    approved = catalogue()
    if args.folder:
        snapshot = snapshot_from(args.folder, approved)
        SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    validate(snapshot, approved)
    page = PAGE.read_bytes().decode("utf-8")
    wanted = replace_block(page, BEGIN, END, section(snapshot))
    if args.check:
        if wanted != page:
            sys.exit("out of date: support.html")
    else:
        PAGE.write_bytes(wanted.encode("utf-8"))
    print(f"release history: {len(snapshot['products'])} products")


if __name__ == "__main__":
    main()
