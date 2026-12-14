# Governance

Verified 2/27 (7.41%), implemented additional 0, unassessed 25.

## Existing / evidence
104/104 recovered overlay IDs match 312 operational criteria. Historical evidence retained, exact repository heads and key divergence checked.

## Remaining Claude nonvisual
Recover immutable original R3 JSON/MD and 56 original requirements, original exact acceptance/dependencies; full paginated branch/PR semantic audit, CAS file/passage leases, toolchain preflight, cross-app capability owners, SBOM, native/physical and release governance.

## ChatGPT exclusively
ChatGPT exclusive visual scope; Claude tests/reports only.

## Source refs

## Reconciled package scope and criteria

### GS2-G01 — Ανάκτηση αρχικών 56 εργασιών
Recover immutable R3 JSON/MD and original 56 IDs; preserve every historical requirement and mapping.
Dependencies: none; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G01.1 | unassessed | Recover immutable original R3 JSON and Markdown |
| GS2-G01.2 | unassessed | Verify SHA256 and all 104 original titles and acceptance requirements |
| GS2-G01.3 | unassessed | Compare exact recovered registry to overlay and resolve differences |

### GS2-G02 — Απογραφή branch/PR και exact HEAD
Enumerate active branches/PRs with pagination; exact heads/CI/merge ancestry; compare patch IDs and do not overwrite dirty worktrees.
Dependencies: none; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G02.1 | unassessed | Validate canonical repository and owner inventory |
| GS2-G02.2 | unassessed | Record one active owner and branch per function |
| GS2-G02.3 | unassessed | Check no retired repo write or duplicate engine |

### GS2-G03 — Κοινό μητρώο και locks
Private canonical registry, compare-and-swap leases with file scopes and expiry; reconcile open PR before reclaim.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G03.1 | verified | Validate all IDs and dependency edges |
| GS2-G03.2 | unassessed | Implement atomic file-scope ownership leases |
| GS2-G03.3 | unassessed | Test concurrent claims and stale lease recovery |

### GS2-G04 — Release manifest
Single version source, artifact manifest, release channels, SHA256, signing/provenance, compatible UI/ABI/runtime and rollback.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G04.1 | unassessed | Validate exact release source and asset digests |
| GS2-G04.2 | unassessed | Extend release contract to active product catalog |
| GS2-G04.3 | unassessed | Reject missing or inconsistent manifest in CI |

### GS2-G05 — Ασφάλεια, άδειες, ιδιωτικότητα
Dependency licences/SBOM, security scans, private/public allowlists, consent and data minimization.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G05.1 | unassessed | Produce per-app threat model and SBOM |
| GS2-G05.2 | unassessed | Run secrets dependency and private-data audits |
| GS2-G05.3 | unassessed | Resolve verified findings with exact CI |

### GS2-G06 — Κοινή CI/QA πολιτική
Exact SHA functional gates, physical tests separate from VM, failing logs recovery, independent candidate freeze, evidence IDs.
Dependencies: GS2-G04, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G06.1 | unassessed | Run clean install upgrade uninstall rollback matrices |
| GS2-G06.2 | unassessed | Record exact hash and VM evidence per product |
| GS2-G06.3 | unassessed | Record independent physical acceptance or explicit block |

### GS2-G07 — Κοινό installer/update συμβόλαιο
Per-app installers and update contracts, offline/upgrade/uninstall/rollback, no forced shared dependency deletion. Installer last.
Dependencies: GS2-G04, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-G07.1 | unassessed | Maintain one release preflight and updater standard |
| GS2-G07.2 | unassessed | Exercise interruption rollback and invalid payload rejection |
| GS2-G07.3 | unassessed | Verify adoption in each active product |

### GS3-G08 — Environment preflight
.NET11 SDK approved feature band, Git/MSVC/SDK/Inno per workload, PS5.1 shell/encoding/exit codes, explicit unavailable gates.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-G08.1 | unassessed | Verify Windows PowerShell 5.1 environment preflight |
| GS3-G08.2 | unassessed | Test clean machine dependencies and failure diagnostics |
| GS3-G08.3 | unassessed | Apply preflight across active apps |

### GS3-G09 — Ownership/interop
ABI 1.0.0.0 with additive adapters; feed/calendar/media/layout/notification/command APIs; safe same-user IPC; unique owner; no private DB cross access.
Dependencies: GS2-G04, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-G09.1 | unassessed | Verify cross-app capability ownership and negotiation |
| GS3-G09.2 | verified | Run live four-app coexistence and transport |
| GS3-G09.3 | unassessed | Complete capability and safety matrix |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).
