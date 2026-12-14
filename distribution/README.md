# Free distribution readiness / Προετοιμασία δωρεάν διανομής

These are six **draft** WinGet manifests, not accepted public package IDs. The source of the package version, URL and SHA-256 is the corresponding GitHub published release. The product name, publisher and Inno Setup GUID are based on the source at the release tag. The Inno uninstall product code is derived from the GUID; it still needs runtime registry validation.

| Product | Candidate ID | Version | Current installer publisher |
|---|---|---|---|
| Opsis - Desktop Customization | `GSAppLabs.OPSIS` | 2.8.0.2511 | gs-applabs |
| GearWin - Complete PC Care | `GSAppLabs.GearWin` | 7.0.0 | gs-applabs |
| Opsis Media Suite | `GSAppLabs.OpsisMediaSuite` | 2.4.2 | gs-applabs |
| Opsis News Crawler | `GSAppLabs.OpsisNewsCrawler` | 0.30.0 | gs-applabs |
| Κόμβος | `GSAppLabs.Kombos` | 4.9.9 | gs-applabs |
| Χρονικολόγιο | `GSAppLabs.Chronikologio` | 2.0.0 | Chronikologio |

**No submissions or certification.** All package IDs are proposed, not reserved. WinGet community acceptance requires successful validation, installation/uninstallation and policy checks. Existing installer branding is preserved; Chronikologio's tagged installer publisher differs from the common handle. Do not silently change existing ARP identity or AppId.

## Validation
- Generate drafts: `python tools/create_winget_drafts.py`
- The Windows workflow downloads the six actual published installer assets and SHA-256 sidecars. It checks all three hashes (API digest, sidecar, downloaded binary), records file metadata and existing signature status without signing, and runs WinGet manifest validation if the CLI is available.
- Next: verify product codes, publisher, clean silent install, noninteractive upgrade and uninstall in separate disposable Windows VMs. Test runtime dependencies and plugin installation modes; never modify a user's actual Windows PC during this validation.
- News Crawler has integrated and standalone modes; Chronikologio has plugin components. Do not submit a generic silent package until default component choices are verified.
- Chocolatey and Microsoft Store are not submitted. Store packaging and signature decisions remain deferred. No paid services, new copyright holders, or separate Software Center.

Official guidance: https://learn.microsoft.com/windows/package-manager/package/manifest and https://learn.microsoft.com/windows/package-manager/package/winget-validation.

## Verified audit — 2026-11-27

[Windows audit run 45982574863](https://github.com/gs-applabs/gs-applabs/actions/runs/45982574863) completed successfully. All six downloaded installer files matched their API digests and SHA-256 sidecars. This does not certify malware safety or digital signatures. Manifest CLI availability is recorded in the attached report.

[Clean installation and uninstall test run](https://github.com/gs-applabs/gs-applabs/actions/runs/45982879786) — consult actual job conclusions; a queued or failed test is not a pass.

2026-12-14: Chronikologio 2.0.0 metadata and local draft updated; prior 1.2.1 audit remains historical, not certification for 2.0.0. New asset bytes and runtime require separate validation.
