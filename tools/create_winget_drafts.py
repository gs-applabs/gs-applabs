"""Draft manifests only. Preserve the publisher names from the tagged installer scripts.
Validate on Windows and test silent install/uninstall before any external submission.
"""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
specs=json.loads((root/"distribution/release-specs.json").read_text(encoding="utf-8"))
allowed={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
assert {a["repo"] for a in specs}==allowed
def q(v): return json.dumps(v,ensure_ascii=False)
for a in specs:
    repo=a["repo"]; pkg=a["packageId"]; version=a["version"]
    assert a["url"].startswith(f"https://github.com/gs-applabs/{repo}/releases/download/v{version}/")
    assert len(a["sha256"])==64 and all(c in "0123456789ABCDEF" for c in a["sha256"])
    f=root/"distribution/winget-drafts"/pkg/version/(pkg+".yaml")
    f.parent.mkdir(parents=True,exist_ok=True)
    lines=[
        "# Draft for local validation only. Not submitted or accepted by WinGet.",
        "# yaml-language-server: $schema=https://aka.ms/winget-manifest.singleton.1.6.0.schema.json",
        f"PackageIdentifier: {pkg}",f"PackageVersion: {q(version)}",
        "PackageLocale: en-US",f"Publisher: {q(a['publisher'])}",
        f"PublisherUrl: https://github.com/gs-applabs",
        f"PublisherSupportUrl: https://github.com/gs-applabs/{repo}/issues",
        f"PackageName: {q(a['packageName'])}",
        f"PackageUrl: https://github.com/gs-applabs/{repo}",
        "License: MIT",f"LicenseUrl: https://github.com/gs-applabs/{repo}/blob/v{version}/LICENSE",
        f"ShortDescription: {q(a['description'])}",
        f"ReleaseNotesUrl: https://github.com/gs-applabs/{repo}/releases/tag/v{version}",
        "InstallerType: inno","Scope: machine","Installers:",
        "  - Architecture: x64",f"    InstallerUrl: {a['url']}",
        f"    InstallerSha256: {a['sha256']}",f"    ProductCode: {q(a['appId'])}",
        "ManifestType: singleton","ManifestVersion: 1.6.0",""
    ]
    f.write_text("\n".join(lines),encoding="utf-8")
    print(f.relative_to(root))
