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
