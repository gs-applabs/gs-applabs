"""Validate the Linux capability contract and render it from its single source.

  py tools/platform_matrix.py          rewrite docs/PLATFORM-MATRIX.md and the support.html table
  py tools/platform_matrix.py --check  fail if either is out of date
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/roadmap/R5.0/PLATFORM-MATRIX.json"
INVENTORY = ROOT / "docs/roadmap/R5.0/SOURCE-INVENTORY.json"
DOC = ROOT / "docs/PLATFORM-MATRIX.md"
PAGE = ROOT / "support.html"
BEGIN, END = "<!-- gs:platform-matrix -->", "<!-- /gs:platform-matrix -->"
CLASSES = ("portable", "native_equivalent", "os_specific", "blocked")
SCOPES = ("planned", "windows_only")
RESULT_FIELDS = {"product", "distro", "desktop", "session", "architecture", "state", "sourceCommit",
                 "artifactSha256", "evidence", "date"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(matrix, inventory):
    require(matrix.get("schema") == 1, "unknown schema")
    ids = [p["id"] for p in matrix["products"]]
    require(len(ids) == len(set(ids)), "duplicate product id")
    repositories = {p["repository"] for p in matrix["products"]}
    require(repositories == set(inventory["repositories"]), "products and source inventory differ")
    for product in matrix["products"]:
        require(product["linuxScope"] in SCOPES, f"{product['id']}: unknown Linux scope")
        require(product["capabilities"], f"{product['id']}: no capabilities")
        for capability in product["capabilities"]:
            require(capability["class"] in CLASSES, f"{product['id']}: unknown capability class")
    distros = {d["id"] for d in matrix["distroFamilies"]}
    for result in matrix["results"]:
        # A result is only a result with an exact source, artifact and evidence (R45-LNX-04).
        require(set(result) == RESULT_FIELDS, "result needs exactly: " + ", ".join(sorted(RESULT_FIELDS)))
        require(result["product"] in ids, "result for unknown product")
        require(result["distro"] in distros and result["desktop"] in matrix["desktops"]
                and result["session"] in matrix["sessions"] and result["architecture"] in matrix["architectures"],
                "result outside the declared matrix")
        require(result["state"] in matrix["testStates"], "unknown test state")
        if result["state"].startswith("tested-"):
            require(re.fullmatch(r"[0-9a-f]{40}", result["sourceCommit"] or ""), "tested result without exact source commit")
            require(re.fullmatch(r"[0-9a-f]{64}", result["artifactSha256"] or ""), "tested result without artifact digest")
            require((result["evidence"] or "").startswith("https://"), "tested result without evidence link")
    for package in matrix["packages"]:
        require(package.get("product") in ids, "package for unknown product")
        require(set(package.get("lifecycle", {})) == set(matrix["packageLifecycle"]),
                "package needs a state for every lifecycle step (R45-LNX-03)")
        require(set(package["lifecycle"].values()) <= set(matrix["testStates"]), "unknown lifecycle state")


def portable_projects(inventory, repository):
    return [p for p in inventory["repositories"][repository]["projects"]
            if not p["testOrTool"] and p["classification"].startswith("portable")]


def linux_state(matrix, product):
    """Public wording. Never claims more than the recorded results."""
    if product["linuxScope"] == "windows_only":
        return ("Windows only; Linux is limited to file migration",
                "Μόνο Windows· για Linux μόνο μεταφορά αρχείων")
    if any(p["product"] == product["id"] for p in matrix["packages"]):
        return "Package listed; see the matrix", "Υπάρχει πακέτο· δες τον πίνακα"
    return "Planned · no package · untested", "Σχεδιάζεται · χωρίς πακέτο · αδοκίμαστο"


def code_state(inventory, product):
    count = len(portable_projects(inventory, product["repository"]))
    if not count:
        return "No portable project found", "Δεν βρέθηκε φορητό project"
    if count == 1:
        return "1 portable candidate, not run on Linux", "1 υποψήφιο φορητό project, χωρίς εκτέλεση σε Linux"
    return (f"{count} portable candidates, not run on Linux",
            f"{count} υποψήφια φορητά project, χωρίς εκτέλεση σε Linux")


def cell(pair, tag="td", extra=""):
    english, greek = (html.escape(text, quote=True) for text in pair)
    return f'<{tag}{extra} data-en="{english}" data-el="{greek}">{english}</{tag}>'


def page_section(matrix, inventory):
    rows = "".join(
        f'<tr><th scope="row">{html.escape(p["name"])}</th>{cell(linux_state(matrix, p))}{cell(code_state(inventory, p))}</tr>'
        for p in matrix["products"])
    head = "".join(cell(pair, "th", ' scope="col"') for pair in
                   (("Application", "Εφαρμογή"), ("Linux", "Linux"), ("Source code", "Πηγαίος κώδικας")))
    lead = ("Read from project files on each default branch. No application has a Linux package or a Linux test result yet.",
            "Από τα αρχεία project στον προεπιλεγμένο κλάδο. Καμία εφαρμογή δεν έχει ακόμη πακέτο ή αποτέλεσμα δοκιμής για Linux.")
    return (f'<section class="section" id="platform-matrix">{cell(("Linux status", "Κατάσταση Linux"), "h2")}'
            f'{cell(lead, "p", " class=" + chr(34) + "lead" + chr(34))}'
            f'<div class="table-wrap" tabindex="0" role="region" aria-label="Linux status"><table><thead><tr>{head}</tr></thead>'
            f'<tbody>{rows}</tbody></table></div></section>')


def document(matrix, inventory):
    lines = ["# Platform capability matrix / Πίνακας δυνατοτήτων ανά πλατφόρμα", "",
             "<!-- Generated by tools/platform_matrix.py from docs/roadmap/R5.0/PLATFORM-MATRIX.json. Do not edit. -->", "",
             f"Status: **{matrix['status']}** · {matrix['date']}. {matrix['scope']}", "",
             f"Test results recorded: **{len(matrix['results'])}** · packages recorded: **{len(matrix['packages'])}**. "
             "Every distribution, desktop and session combination without a result is **untested**.", "",
             "| Product | Linux | Source code | Portable | Linux equivalent needed | OS-specific | Blocked |",
             "|---|---|---|---|---|---|---|"]
    for product in matrix["products"]:
        cells = ["; ".join(c["name"] for c in product["capabilities"] if c["class"] == kind) or "—" for kind in CLASSES]
        lines.append(f"| {product['name']} | {linux_state(matrix, product)[0]} | {code_state(inventory, product)[0]} | "
                     + " | ".join(cells) + " |")
    lines += ["", "## Notes", ""]
    lines += [f"- **{p['name']}**: {p['note']}" for p in matrix["products"] if p.get("note")]
    lines += ["", "## Target matrix (all untested)", "",
              "| Family | Targets |", "|---|---|"]
    lines += [f"| {d['id']} | {d['targets']} |" for d in matrix["distroFamilies"]]
    lines += ["", f"Desktops: {', '.join(matrix['desktops'])}. Sessions: {', '.join(matrix['sessions'])}. "
              f"Architecture: {', '.join(matrix['architectures'])}.", "",
              "## Existing evidence", ""]
    lines += [f"- {e['repository']}: {e['what']}. {e['counts']}" for e in matrix["existingEvidence"]]
    lines += ["", "## Unlocated or unconfirmed applications (R45-LNX-14)", "", "| Item | State | Finding |", "|---|---|---|"]
    lines += [f"| {d['item']} | {d['state']} | {d['finding']} |" for d in matrix["discovery"]]
    return "\n".join(lines) + "\n"


def replace_block(page, begin, end, body):
    require(page.count(begin) == 1 and page.count(end) == 1, f"markers {begin} missing or repeated")
    head, rest = page.split(begin)
    return head + begin + body + end + rest.split(end)[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    matrix = json.loads(SOURCE.read_text(encoding="utf-8"))
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    validate(matrix, inventory)
    page = PAGE.read_bytes().decode("utf-8")
    wanted = {DOC: document(matrix, inventory), PAGE: replace_block(page, BEGIN, END, page_section(matrix, inventory))}
    stale = [path.name for path, text in wanted.items()
             if not path.is_file() or path.read_bytes().decode("utf-8").replace("\r\n", "\n") != text.replace("\r\n", "\n")]
    if args.check:
        if stale:
            sys.exit("out of date: " + ", ".join(stale))
    else:
        for path, text in wanted.items():
            path.write_bytes(text.encode("utf-8"))
    print(f"platform matrix: {len(matrix['products'])} products, {len(matrix['results'])} results, "
          f"{len(matrix['packages'])} packages")


if __name__ == "__main__":
    main()
