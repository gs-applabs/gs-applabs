# GS App Labs — application self-update standard (GearWin reference)

2026-12-09 · rollout candidates, not published binaries.

Every active application has exactly one self-update owner. Use existing updater where present; do not introduce a competing download, notification or installer engine. Settings or About show current version, optional periodic notification (offline/private readers opt in only after release-channel approval), Check now, distinct Download and install / What's new, progress and cancellation. Never install without explicit consent. Stable release only, exact official repository/tag/asset and published SHA-256, bounded payload, persisted verification and safe process launch, preserve settings/data. No source credentials, private corpus, CI installer or automatic plugin installation. OPSIS owns hosted plugin maintenance. ENFIA legal-content refresh is separate. Libraries, portfolio website and placeholder repositories do not have standalone runtime updaters.

| Repository | Owner / candidate | Evidence |
| --- | --- | --- |
| GearWin | SelfUpdateService / reference UI | https://github.com/gs-applabs/GearWin/pull/18 |
| Opsis | 3600 release candidate + 3750 development | https://github.com/gs-applabs/Opsis/pull/77 ; https://github.com/gs-applabs/Opsis/pull/76 |
| OpsisNewsCrawler | existing checker and installer | https://github.com/gs-applabs/OpsisNewsCrawler/pull/57 |
| san-shmera | existing standalone updater | https://github.com/gs-applabs/san-shmera/pull/38 |
| OpsisMediaSuite | existing suite IPC/update helper | https://github.com/gs-applabs/OpsisMediaSuite/pull/53 |
| EnfiaPro | existing AppUpdateService plus official GitHub adapter | https://github.com/gs-applabs/EnfiaPro/pull/2 |
| Kombos | existing UpdateInstaller / MainWindow workflow | https://github.com/gs-applabs/Kombos/pull/6 |
| HELLENIKA | reader update candidate; no accessible release | https://github.com/gs-applabs/HELLENIKA/pull/6 |
| Pagkosmia-Logotechnia | reader update candidate; private distribution unapproved | https://github.com/gs-applabs/Pagkosmia-Logotechnia/pull/3 |
| Pagkosmia-Logotechnia-App | public code mirror; no published installer | https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/pull/2 |

## Mandatory completion gate
For each exact candidate: build; parser tests (same/older/newer, malformed, missing release, duplicate/wrong asset and checksum); transport/offline/cancel; verify rejection of tampered payload; one active operation; check settings UI at light/dark and scaling; real Windows installer upgrade and rollback or recoverable failure; verify application data retained. Do not mark draft PRs or code-only changes as certified. Align remaining legacy dialogs visually to GearWin while keeping their original updater owners. No PowerShell 7 requirement. Archived repositories are outside scope.

## Exact release identity and distribution evidence

Use the existing public-only `distribution/release-specs.json` and `tools/audit_release_drafts.ps1` for the six public installer products. The frozen draft records tag commit, release/asset IDs, exact bytes and API SHA256 for installer and sidecar. The audit rechecks official tag and asset identity and downloads both files before checking bytes. Tag commit signature, Authenticode, WinGet validation and actual install/upgrade/uninstall/rollback are separate evidence. No automatic promotion/submission. Private products and beta-only readers remain outside public distribution; their private candidate manifests must not be copied here. No new updater or installer engine.

## Shared distribution preflight (NEXT-07)
The existing release audit and published-installer smoke now call the same `tools/release-preflight.ps1` for the six stable public products: exact source, duplicate and path rejection, tag/asset provenance and downloaded-byte/sidecar verification. Windows PowerShell 5.1 fixture tests exercise tampering and malformed identities. Smoke must use a clean isolated directory and the exact registered uninstaller; no new runtime updater. A green public smoke does not certify private apps, upgrades or rollback.

## R3 NEXT-08 — exact evidence and remaining gates (2026-12-09)

- Distribution at `14ade64b233b8d4cdecc0c51c299b1eaf90af80b`: published installer clean install/uninstall [48275446814](https://github.com/gs-applabs/gs-applabs/actions/runs/48275446814), 6/6 jobs successful; release/WinGet draft audit [48275446952](https://github.com/gs-applabs/gs-applabs/actions/runs/48275446952) successful. No signature, upgrade, rollback or runtime-launch claim.
- OPSIS 3600 fix PR #77, exact `e2387591908d1c6a4b4eecc1d9eb4406af48d2b2`: plugin compatibility, integration, VM audit, installer E2E, performance and SDK2 worker checks successful. Published family gate [48274343660](https://github.com/gs-applabs/Opsis/actions/runs/48274343660) failed at the Chronikologio published ZIP assembly identity; native recovery and U142 delivery still pending at observation. Do not waive strict ABI or mark published family accepted.
- Chronikologio: exact published 1.2.1 source `36e7f043f58104b7a9b3a28309b817d42cd5b455` lacks explicit plugin AssemblyVersion/FileVersion; development already pins both. Stable-source candidate `97d150aa13965a692f3bf1e51587315daee65bb8` reuses PR #33 ZIP verification with Windows PowerShell 5.1; [48281640068](https://github.com/gs-applabs/san-shmera/actions/runs/48281640068) started. Keep production ZIP and published family gate unchanged until exact candidate ZIP/host proof and an approved distinct release identity; do not overwrite existing release bytes. This is a release-repair lane, not another runtime or development migration.
- Opsis.UI-public PR #3 `9a9bac16f7d6fb0cc5471442aa8bca9cd5183fac`: CI, cinematic and WPF candidate certification passed, including Chronikologio and four public WPF consumers. Stacked PR #4 now `f281e9775a1251984ccb18b79e7b8ab95a4a6a42` synchronizes exact GearWin consumer revision and restores all WPF consumer gates; [48281937436](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48281937436) and [48281937652](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48281937652) started. No change to production DLL pins or candidate publish policy. Review remaining private-only history/PRs and certify combined source before retirement or promotion.
- Crawler PR #58 `6594403bfe59c4b488fd7d4b25ecacabb27cbbe9`: installer E2E [48270198067](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48270198067) passed including integrated-live-host. No new loader or updater. No published release change.
