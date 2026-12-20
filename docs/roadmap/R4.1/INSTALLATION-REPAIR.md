# R4.1 — Installation Repair / Επιδιόρθωση εγκατάστασης

**Mandatory owner requirement, 19 December 2026.** Apply to every distributed product. This is separate from fresh install, version upgrade, factory reset, rollback and uninstall. Use the existing installer and updater; Inno Setup maintenance is implemented via explicit in-place exact-version repair. Windows Settings / Programs and Features entry and in-app Help must use a trusted maintenance source, not a random elevated download. The pilot has an existing setup wizard and /REPAIR route; ARP/in-app maintenance links remain open.

## Common acceptance contract

- **REPAIR-01** — Expose localized Repair Installation in existing maintenance wizard and application Help/Diagnostics. Windows Apps & Features / Modify must use an authenticated exact-version maintenance source; no new competing updater.
- **REPAIR-02** — Repair original product identity, version, architecture, installation scope and canonical registered path. Reject mismatched versions or products; never silently upgrade/downgrade. Recover missing program binary from authoritative registry and verified manifest.
- **REPAIR-03** — Restore only owned executable, DLL, assets, shared UI and dependency payload from authenticated exact package. Validate hashes and signatures where applicable; no privileged execution of user-writable or unverified cached installers. Preserve settings, data, conversations, tax records, calendars, translations, bookmarks, plugins and license/credentials. Preserve startup choices.
- **REPAIR-04** — No uninstall/reinstall shortcut deleting user data, no first-run reset, no intro, no unsolicited network or launch. Maintain a single installed identity. Use existing installer/update/recovery ownership and do not duplicate concurrent work.
- **REPAIR-05** — Provide explicit review of affected files, error and cancellation reporting, safe recovery from interrupted operation; if exact package unavailable, stop and offer a verified matching installer, do not pretend repair succeeded.
- **REPAIR-06** — For supported Linux packages use the native package-manager reinstall/verification or exact portable payload repair, preserving user XDG/home and permissions; separate distro evidence. Do not promise platform support before native tests.
- **REPAIR-07** — Disposable CI: fresh install, remove owned DLL/asset, corrupt executable, same-version repair, exact SHA256 and byte-identical private data/setting fixture, unchanged autostart, launch, repeat repair idempotence, uninstall. Reject missing installation/wrong version, test cancellation/locked files and rollback independently. Distinguish from upgrade and physical acceptance.

## Initial source inventory (not exhaustive branch reconciliation)

| Application | Existing installer | State |
|---|---|---|
| Kombos | installer/Kombos.iss | source-implemented; real repair CI pending |
| GearWin | installer/OptimizerWpf.iss | existing in-place reinstall; reconcile |
| OPSIS Spectrum | installer.iss | audit existing owner and candidate branches |
| OPSIS Media Suite | installer/OpsisMediaSuite.iss | coordinate existing Claude lane |
| OPSIS News Crawler | OpsisNewsCrawler.iss | audit existing owner and candidate branches |
| ENFIA Pro | installer/EnfiaPro.iss | coordinate existing Claude lane |
| Χρονικολόγιο | installer/ChronikologioHeritagePreview.iss | reconcile production versus review installer identities |
| HELLENIKA | installer/HELLENIKA.iss | audit existing owner and active reader candidate |
| Παγκόσμια Λογοτεχνία | installer/PGK.iss | audit existing owner and active reader candidate |
| EnterSoftOne / SoftOne Scheduled Importer | Not located | blocked: source repo not identified in accessible organization |

GearWin already documents repair through in-place reinstallation; preserve its existing logic. Archived products and shared OPSIS.UI are not separate install targets. The library is repaired by its consumers. The older PGK repository must be reconciled, not independently modified. EnterSoftOne source was not accessible under that repository name; requirement retained.

## First implementation

Kombos exact source d5acb8d93338a8b7eb6c284b6eda5df0559990b0, normal CI 50497720717 PASS. Central R7 candidate d95bd674cbfa56a6abc4b4dadbb357e14eec2407; repair CI 50497876100 pending. No claim that repair works on all apps until exact native gates complete. Existing Claude handoffs updated without ownership switch. Current historical metrics remain unchanged.

## 2026-12-19 — ULTRA GIGA 27
- Kombos exact R7 candidate on d5acb8d93338a8b7eb6c284b6eda5df0559990b0: run 50497876100 all four jobs PASS, 230/230 native tests and 43/43 lifecycle checks, artifact 17313408046. Source 46963a831ffd04c1f75cd1e162a65179d3bbac63 adds repeat repair and mismatched-version/absent-install refusal; new CI pending.
- Chronikologio 912408ea22ae3b3267a0c5100b9d3525e430911c: existing Heritage Preview installer now has EL/EN same-version repair with exact restored published payload, repeat, installed smoke, private calendar/setting retention and absent-install refusal. PR42 WPF run 50499739836 pending. Production/review installer identities unchanged.
- GearWin 92e737d18598204ad776e24c9a534b946f122283: explicit and interactive matching-version repair with 14 locale titles/details; existing in-app silent update/relaunch path retained; fresh lifecycle reuses the established installer gate on two Windows runners, run 50499940495 pending. No new setup engine.
- Central 771dee82e5b01bf9b7e4c32d59dc31e3bb4216aa: re-pins exact current sources for R7 candidate replay, run 50500217580 pending. All three are still candidates for commercial maintenance acceptance; no ARP/in-app verified maintenance link, locked-file/cancellation or interrupted transaction rollback certified. No release or historical criterion credit.

## 2026-12-19 — ULTRA GIGA 28
- Kombos 46963a831ffd04c1f75cd1e162a65179d3bbac63: exact R7 run 50500217580 all four jobs PASS, 57/57 lifecycle checks, evidence 17314652057, candidate artifact 17314921235. Repeat repair, wrong registered version and missing installation refusal verified.
- Chronikologio 912408ea22ae3b3267a0c5100b9d3525e430911c: exact PR42 WPF run 50499739836 success; installer/resource gate PASS, repair/repeat/absent fixture evidence 17314424083; preview installer 17315415048. Heritage Preview scope only.
- GearWin run 50499940495 failed before setup at 12 desktop regression tests. 1a901e26393f7a5dfc3eeb0a5e4776fa1ac683c7 updates the static check to include the new third intro payload call and repair fixtures; narrow intro regression 50532598987 passed. Other 11 failures require investigation; no installer repair PASS claimed, no disabled tests.
- PGK 0668246b09c18c610c3bfd2630d2643a7178b581 adds existing per-user edition/version repair, exact full payload/repeat fixture in Build-Windows; CI 50532675348 pending. HELLENIKA 4e3c71cfe89daac6c807eb13c047d6f92eed3c15 extends existing per-user embedded/external/wrapped installer and repeat/negative fixtures with existing production external SHA256 gate intact; CI 50532850107/50532850112 pending. Both keep QA identities; reader candidate/parallel intro branches must be reconciled, no editorial or rights change.
- 5/10 product source implementations (including preview scopes), 2/10 scoped actual repair lifecycle evidence. This is coverage, not full commercial maintenance completion. Trusted repair entry/cache, physical acceptance, private-profile retention beyond tested fixtures, wrong-version/absence and interruption/recovery across products remain open. No release or historical criterion credit.


## 2026-12-20 — ULTRA GIGA 59
GearWin candidate 37e1a73d2a60a8fb31bd62ff79f87733ad8b956b: 50596408916 all eight jobs successful, including two fresh OS scenarios. Windows 2022 fresh job 156124395511 verified corruption/missing component restoration and repeat, exact settings and private fixture preservation, installed intro and poster bytes, single identity, startup and uninstall, and absent-identity refusal. Prior blocker before installer build is resolved for this exact candidate. New build-hygiene candidate 4f3be5f3c27c37ff9c72bb5e2339150d8cf58b4d requires its own lifecycle 50605682709. Trusted maintenance entry, interruption and physical acceptance remain separate. No all-products repair certificate.


## 2026-12-20 — ULTRA GIGA 60
- GearWin corrected candidate 4f3be5f3c27c37ff9c72bb5e2339150d8cf58b4d: exact lifecycle 50605682709 8/8, fresh Windows 2022 job 156152344614 actual repair/repeat, private fixture preservation, missing component/executable restoration and absent refusal. Full security 50605682544 passed, including portable trace scan. No certificate for physical hardware or every maintenance-entry/rollback scenario.
- Media Suite merged candidate 8162499f3db5174fc4491a8e9ae13b70945194d9: 50596477557 job 156147918751 successful install, synthetic-base upgrade/rollback, exact same-version repair/repeat, profile retention and uninstall/reinstall. All five PR workflows passed. Physical audio and trusted repair entry still separate.
- Chronikologio legacy package footprint twice cancelled at uninstall; new source `b6c1511` handles existing reminder cleanup command without UI through the same scheduler ownership routine used by WPF. Latest `a7132ba` also includes corrected calendar visuals. Exact installer revalidation pending; no additional repair certification.


## 2026-12-20 — ULTRA GIGA 61
GearWin latest diagnostic-only candidate ed7f2cc56e1185444f85f9d6ed105e5a834ac2f1 reuses exact installer lifecycle 50630725509; previous corrected 4f3be5f3c27c37ff9c72bb5e2339150d8cf58b4d installer 50605682709 retains its successful scoped evidence, not silently transferred to a new source hash. Five-hour resource and populated Windows 2022 UWP acceptance independent. Chronikologio a7132baf93299f811b1517a5428d2e6993b57c10 exact footprint 50610248617 proves noninteractive installed reminder cleanup and clean standalone uninstall; not equivalent to all product identities or commercial repair acceptance. Media Suite 8162499f3db5174fc4491a8e9ae13b70945194d9 exact lifecycle 50596477557 remains passed. No all-app repair certification.


## 2026-12-20 — ULTRA GIGA 62
GearWin diagnostic candidate ed7f2cc56e1185444f85f9d6ed105e5a834ac2f1 installer 50630725509 completed all eight jobs. New SMART worker candidate c8fca81c2a873ad39a46b3e429d8e1bdb7f7765f must independently pass exact installer lifecycle 50645451301; no transfer of evidence to new source, no all-app certification.


## 2026-12-20 — ULTRA GIGA 63
GearWin ULTRA62 installer 50645451301 failed before E2E because test output GearWin.dll remained locked by GearWin PID 3208. Corrected startup candidate 25d3e5f7ff61132c6dba2a40882e47799caa99a4 must pass exact installer lifecycle 50646150398. No transfer of prior installer evidence to a new source hash.


## 2026-12-20 — ULTRA GIGA 65
GearWin exact corrected worker candidate 25d3e5f7ff61132c6dba2a40882e47799caa99a4 installer 50646150398 passed 8/8 jobs, six Windows 2022/2025 lifecycle scenarios. No all-app repair certification; trusted maintenance entry/interruption and physical gates remain independent.


## 2026-12-20 — ULTRA GIGA 66A–C
New GearWin circular updater and storage candidate 47afe213a4772c0ac201ee1dff1ed3d732e8fb70; exact installer workflow 50652831508 pending. Prior ULTRA63 8/8 evidence not transferred to new source.


## 2026-12-20 — ULTRA GIGA 67B–C
ULTRA66 exact installer 50652831508 passed all 8 jobs. SDIO final source 652eb5f5ce84a1ab8fb835f7a112e3b5b11071aa has a new installer workflow 50655718455 pending. Hardware validation and interrupted servicing remain separate.


## 2026-12-20 — ULTRA GIGA 68A
Branch audit found older repair-caption branch is superseded by current RepairMode and matching target checks; do not duplicate or regress. ULTRA67C installer preflight 50655718455 failed; exact reconciled candidate 7ca4ad2ceb61790910fce7ef1e14f760dacf2b5f, installer 50656694781 pending.


## 2026-12-20 — ULTRA GIGA 68C–E
Crawler unified merge e0769c937a883d2fa8c289c6749f4a573b75c2a8 installer 50659186732 pending; previous candidate and main installer successes remain hash-bound. GearWin 7ca4ad2ceb61790910fce7ef1e14f760dacf2b5f recovery 4/4, security and snapshots passed; exact installer 50656694781 in progress. No all-app repair certification.
