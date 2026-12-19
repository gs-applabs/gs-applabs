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
