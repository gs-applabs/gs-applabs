# GS App Labs — APPLICATION CAPABILITIES / Μητρώο πραγματικών δυνατοτήτων
**MANDATORY FIRST READ — ChatGPT, Claude, Codex and every development session.** Owner directive 2026-12-29. This is the single living inventory of existing product capabilities, not a second roadmap. [MASTER ROADMAP](docs/roadmap/R5.0/MASTER-ROADMAP.md) and [TASKS.json](docs/roadmap/R5.0/TASKS.json) remain the sole requirement authority.

## 0. Mandatory preflight and maintenance
1. Read this file from central main FIRST, even if resuming a prior chat, automation, branch or handoff. Do not rely on assistant memory, earlier summaries, release README alone or old branch names.
2. Read local AGENTS.md / CLAUDE.md, current journal, master/tasks and [Source First](docs/roadmap/R5.0/SOURCE-FIRST-RECONCILIATION.md). Identify the actual active branch, exact HEAD, open PRs, concurrent edits and relevant branch-only changes. Use exact SHA and compare with recorded baseline. Paginate; disclose unavailable evidence.
3. For each requested change, search the registry by capability ID, synonyms, related app, service, UI entry point and dependency. Inspect relevant real source, callers, tests, resources, installer and settings, including changed paths since last verified SHA. Do not repeat unchanged audits; reuse evidence tied to exact SHA.
4. Classify as EXISTING_REUSE, PARTIAL_R41_CLOSE, VERIFIED_NEW_DELTA, BLOCKED_UNVERIFIED or DEFERRED_RIGHTS. Existing feature: reuse; partial: close only the missing delta; unknown: investigate, never assume absent. Cross-app shared implementations belong to one semantic owner; platform adapters are allowed, competing engines are not.
5. Before ending every session, update this same file with verified additions, corrections, removals, exact refs, paths, checks, remaining gaps, and any changed owner. Update existing IDs in place; do not make a new inventory per session. Preserve older evidence through Git history, not duplicate rows. Read back committed result. If no verified change, do not manufacture progress. If write unavailable, disclose it and hand off exact evidence.
6. Mandatory completion distinction: documentation-reported, code-observed, build/test-certified (scope/commit/run), installed/runtime-certified, final released, deferred/unknown. Never turn documentation into proof of implementation, candidate into stable, or CI into final release. No new development or duplicate queue until existing owner and actual delta are established. No production merge, release or deletion implied.
7. For each atomic capability, retain stable ID, aliases, platforms, owning repo/ref/SHA, exact source symbols/paths, UI route, configuration/data owner, common dependencies, tests/receipts, status, missing delta, last verified date. Record all capabilities including existing hidden/advanced features; enumerate per-app UI destinations and controls, presets, visualizations, workflows, integrations and failure modes. Missing fields are UNKNOWN, not absent. Archive, fixture, generated and vendored copies are classified separately; do not remove blindly.
8. Universal rules: one balloon per event with common OPSIS.UI routing where compatible, no parallel native/custom notification; preserve branding, local languages, accessibility and quiet settings. Code and visuals first; one consolidated serial Windows runner per candidate, no duplicate queues. Platform-specific acceptance and licenses remain mandatory. Windows-only GearWin, Crawler/Spectrum Linux hold, separate native reader Linux lanes; Kombos Linux separately verify. Existing owner decisions and release locks remain in force.

## 0.1 Mandatory three-way reconciliation (owner instruction 2026-12-29)
Before each session, for **each affected application and each active requirement**, compare (A) latest officially published stable release tag and resolved commit/installer identity, (B) current canonical development branch and exact HEAD, including outstanding parallel branches, (C) applicable active roadmap revision, requirement ID and original acceptance criteria. If no stable release exists, record NO_STABLE_RELEASE, separately record latest published product beta and archived/draft releases; never use an archive as a released production version. Compare actual source, call sites, UI/resources, settings/migrations, assets and tests on both sides, not README or version labels alone. Determine what is already released, what is new in development, what is only partial and precisely what remains. If development is behind/diverged, reconcile missing release fixes and preserve newer useful changes; don't overwrite either history. Use commit ancestry/diff as a locator, not a feature-completion metric; for truncated comparisons use trees/diffs by path. Update section 5 and the requirement rows **in place** at the end of each session, recording exact SHA/paths/receipts and residual criteria, including when a feature is removed or regresses. Only implement verified missing deltas, preserving best existing code; do not redo fulfilled criteria. Keep roadmap and TASKS.json as the requirement authority, this file as the observed implementation/evidence authority. For each requirement track release and development implementation independently from certification and deployment. Use UNASSESSED if evidence is missing; never infer NOT_IMPLEMENTED from silence. Reuse unchanged evidence by exact SHA and refresh affected rows only. 

## 0.2 Unified ROADMAP 5.0 — sole active comparison authority
Owner clarification 2026-12-29: the third side of every release/development comparison is the **complete unified [ROADMAP 5.0](docs/roadmap/R5.0/MASTER-ROADMAP.md)**, not just older roadmap lists or their carry-forward obligations. Read the live master, [TASKS.json](docs/roadmap/R5.0/TASKS.json), [R41-CARRY-FORWARD.json](docs/roadmap/R5.0/R41-CARRY-FORWARD.json) and applicable linked annexes/amendments before reconciling. R4.1 and R4.5 are incorporated in R5.0 and are not separate execution queues. Preserve every original criterion and its acceptance evidence; one canonical implementation may satisfy multiple mapped obligations only when each criterion is individually verified. Do not double-count mapped requirements, recreate retired aliases, or reduce R5-only scope to older carry-forward work.

Verified source snapshot: MASTER-ROADMAP Git blob `64e2c94df445cadb466f8db3849b173512eb1cfa`; TASKS Git blob `329b4b507b0bc3910171cee71dd5771e7f3e4e96`; revision `5.0-unified-R41-R45`. Refresh on changed blob/revision and owner amendments.
- 44 original R5 requirements (34 original core/product workstreams and 10 UX owner-amendment workstreams).
- 65 imported R4.5 requirements: 38 mapped to existing R5 owners, 27 standalone. Therefore 71 canonical coordination workstreams and 109 original R5/R4.5 requirement records, **not 174 separate tasks**.
- R4.1 carry-forward: 103 workstream records, 100 open/unverified at source and 3 historical; 104 original packages, 312 criteria (303 active), 20 reader requirements and 38 reader app-specific gates. Reconcile under existing R5 owners without losing original acceptance.
- Include 22 conditional integration-research records, all applicable owner amendments and product/platform annexes. Four retired aliases are read-only traceability, never new development.
- Distinguish full, partial, missing, regression, deferred and unassessed separately for released version and development branch; verify each original functional, visual, data/security, platform and acceptance criterion. No blended progress percentage or inflated counts. Section 5 is implementation evidence, not a second roadmap.

## 0.3 Release-nearest priority — mandatory owner rule (2026-12-29)
Select the application closest to its next **complete, authorized release** before starting or resuming development. This rule supersedes older fixed product ordering, not safety, platform holds, published-version protection, prerequisite or acceptance requirements. Determine priority using the latest published release, actual active development HEAD(s), complete unified R5.0 requirements and verified residuals in section 5. Compare remaining functional code, visual/UI and content work, dependency/installer readiness, regression/acceptance results, and external blockers. Do not rank by commit counts, age, raw test totals or unsupported completion percentages. A missing audit is UNKNOWN, not a finished requirement.
Maintain one active product closure lane at a time; finish the nearest viable release's verified code/visual/content residuals and then its consolidated exact-candidate certification before switching to the next closest. Only switch early for an explicit owner instruction or a documented blocker that prevents useful progress; record the blocker and next viable product. Shared dependency fixes required by the active product are allowed, not an excuse to open unrelated development queues. Preserve all existing code, approved functionality, platform holds and explicit release locks. No automatic publication or duplicate GitVM queues. Refresh the priority decision in the living registry whenever release, HEAD, requirements or blockers materially change; ChatGPT, Claude, Codex and scheduled sessions must follow the same selection.
 
## 0.4 Full portfolio evaluation gate — owner instruction 2026-12-29
Before resuming product development, complete the three-way evaluation of **all active applications** against the unified R5.0, including inherited requirements, active legacy criteria, reader/platform gates and owner amendments. Freeze and verify release and development identities, resolve parallel work and release regressions, assess actual implementation and outstanding acceptance separately, and record precise residuals in this registry. Only after this portfolio-wide evaluation is complete may the release-nearest product be selected for serial closure. A provisional preference, previous successful run, counts of commits/tests or partial evidence does not satisfy this gate. Do not start new product code, visuals, releases or additional certification queues during this evaluation unless the owner explicitly overrides the gate. Preserve exact historical evidence without redoing already-proven unchanged work. Record unknowns and blockers honestly; do not mark an unassessed criterion complete or invent an overall completion percentage. This gate applies equally to ChatGPT, Claude, Codex and scheduled sessions.
 
## 1. Baseline identity and common OPSIS.UI
Observed on 2026-12-29: exact stable provider [v0.7.0](https://github.com/gs-applabs/Opsis.UI-public/releases/tag/v0.7.0), source d96d01df75d681255cb981ecb022971816c794ea. WPF SHA256 2361d9aa10c08faa7d6854e59b11920e846f85728e69803839940984b201fa51; WinForms SHA256 1a0abf38ad63c0a3f3bf21ad08ef781cad621320c6d2e2669082027ee36a86f9; Electron CSS SHA256 1a7b018b755b97a540d8835b1a1e2d969e914968631ab5cdaA0b576a57126b30 (case insensitive). FileVersion 0.7.0.0; frozen WPF ABI 0.6.1.0, WinForms ABI 0.1.0.0. Do not confuse ABI or retained rollback manifests with product version.
[Run 52061137700](https://github.com/gs-applabs/gs-applabs/actions/runs/52061137700) completed success, one Windows job 160974187113, 4932/4932 logged automated tests, zero failed, real host/plugin load, WPF normal builds/smoke and actual Electron renderer. [Receipt](https://github.com/gs-applabs/gs-applabs/blob/integration/ui070-stable-adoption/docs/roadmap/ui070-stable-adoption-receipt.json). Exact certified baseline below, NOT assertion of latest active heads, full feature coverage or final installers. Before claiming a missing 0.7.0 pin, inspect actual project reference and current branch, compare to these commits.
 
| Product | Exact certified consumer SHA | UI flavor |
|---|---|---|
| Spectrum | [507f1c0](https://github.com/gs-applabs/Opsis/tree/507f1c071b3316f485e3341f0abe690ecf353742) | WinForms |
| Media Suite | [06338f6](https://github.com/gs-applabs/OpsisMediaSuite/tree/06338f6444a043726fedcf68826bbdbd8df356de) | Electron CSS |
| News Crawler | [c6c0d51](https://github.com/gs-applabs/OpsisNewsCrawler/tree/c6c0d5168e3c3c943a34959950caed0ae8036aba) | WinForms/plugin |
| GearWin | [efe30ec](https://github.com/gs-applabs/GearWin/tree/efe30ec997b019c96328a7a550165722b810ab3a) | WPF versioned libs/0.7.0 |
| Kombos | [32e2114](https://github.com/gs-applabs/Kombos/tree/32e2114c771716797d79496d6c25fe48bdcb076a) | WPF |
| Chronikologio | [089a323](https://github.com/gs-applabs/san-shmera/tree/089a3239868702aff9a82b1055cd4f39289ee7a3) | WPF + WinForms/plugin |
| HELLENIKA | [a6378d2](https://github.com/gs-applabs/HELLENIKA/tree/a6378d2dae9022fb8704f47d6ab945d33492da44) | WPF |
| World Literature | [ea5d23a](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/tree/ea5d23abfa336de0a0941f37bd19b706a5764678) | WPF |
| ENFIA Pro | [82512cf](https://github.com/gs-applabs/EnfiaPro/tree/82512cf07f01f382d72e159fce3953fa011e44c4) | WPF |

## 2. Initial inventory — expand in place, never treat as exhaustive
Legend: C = source/path observed (not full runtime verification); D = documented at linked baseline, implementation coverage to inspect; O = owner/prior-session report, verify against exact code; T = scoped test-certified above; U = unresolved. Each group below has stable IDs; split into atomic child IDs as source audit progresses, retaining parent. All unlisted per-feature routes, source paths, config, tests and exact current branch status are U. Links to the baseline trees above and README.md at those refs are initial evidence, not complete source audit.

### Spectrum (Opsis)
- OPS-C01 [C/D] DeskZones, window rules, snapping/occupancy, AutoTile grid/columns/main-stack/binary, layout import/export and Workspace Profiles/VirtualWorkspaces. Existing symbols ZoneLayoutEditorForm, ZoneLayoutStore, ZoneSnapEngine, ZoneOccupancy, AutoTileLayout, AutoTileService, WindowZoneRule, WorkspaceProfileService. Source-first annex records exact historical evidence. No second workspace engine.
- OPS-C02 [C/D] Wallpapers: existing playback host, per-monitor/virtual desktop, package import/export and properties (WallpaperInterop.cs, WallpaperPackages.cs, WallpaperManifest.cs); widgets, customization, gallery. Reconcile interactive/animated/weather/cinematic variants and approved originals; do not duplicate renderer.
- OPS-C03 [C/O] TrayApplicationContext.cs, page search, shared theme adapter OpsisUiTokens.cs; DeskStrip/taskbar/start menu and music desktop visualization already reported. Dynamic Island optional, status U; not a replacement.
- OPS-C04 [U] Detailed UI destination, wallpaper asset/installer coverage, native GPU and individual feature certification inventory still needed. Linux HOLD.

### Media Suite (OpsisMediaSuite)
- MED-C01 [D] Electron player, music/video playlists, equalizer, normalization, sound effects, audio/video conversion, visualizers. Existing player/renderer ownership; no second transport.
- MED-C02 [D/O] Photo tools, audio enhancer, tag/library tools, subtitles, printing, collage and media encoding; exact mode list and test scope to reconcile against current renderer, IPC and docs/RC1-ACCEPTANCE.md; do not count variants as distinct without evidence.
- MED-C03 [T/D] Canonical renderer/opsis-ui6.css design adapter, native Electron runtime 45.5.0 tested in run above. OPSIS plugin bridge and existing installer lifecycle/repair/rollback; verify actual installed session controls and notification ownership. 17 focused Node tests in run, not full suite. 144 destinations referenced by central UX roadmap; expand atomic entries from actual navigation.
 
### News Crawler (OpsisNewsCrawler)
- NEWS-C01 [D/C] RSS/news ticker, topic timelines, article comparison/search, market/news graphs, optional local archive, BreakingEngine/BreakingFeedback/BreakingWhy.
- NEWS-C02 [D/C] Weather and price checkpoints, economic calendar (BLS/Eurostat, optional US dividends, JSON/ICS, revisions/history); preserve canonical checkpoint owners.
- NEWS-C03 [C/T] Plugin host contracts, standalone Program.cs notification path, Windows FlatControls.cs and shared UI; 117 plugin tests, host-load scope. Audit custom/native routing and local controls for actual overlap; no blanket removal.
- NEWS-C04 [O/U] 0.33.0 numbering, publisher-source visualization, expanded help reported; verify exact feature state and current active branch; Linux HOLD.

### GearWin
- GW-C01 [D/C] Windows updates, cleanup, repair, WinGet, drivers, Defender, firewall, privacy; UpdatesHubService, UpdateNotificationService, CoreFeatureLifecycle, TrayIconService, AppSettingsService. Preserve existing dedup and timer ownership.
- GW-C02 [D] System image, migration planner, offline cloning kit; Windows-to-Linux user-file migration only, no native Linux system-care development. Physical boot/restore not certified.
- GW-C03 [T] Stable versioned WPF pin at wpf/OptimizerWpf/libs/0.7.0/; 3260 tests in stable run. Legacy unversioned manifest is not evidence that normal build uses 0.6.1. Inspect project reference before changing.
 
### Kombos / Κόμβος
- KOM-C01 [D/O] Multi-agent chat, comparison/handoff, projects/prompts/plugins, provider credentials and local API-key storage. Existing Gateway, 15 workflows, research notebook and AnywhereBar reported by owner/session; do not reimplement, verify exact individual paths and runtime coverage.
- KOM-C02 [C/T] PluginLoader, Services/UpdateNotifier.cs uses shared NotificationRouter, Services/TrayIconService.cs native path, WPF common resources. 285 scoped tests. Preserve Windows 5.0.0 release; bug-only changes there per owner, verify development branch separately.
- KOM-C03 [U] Storage/settings unification, encrypted backup + restore preview, Beginner/Pro density, distribution/version rollback: investigate existing owners and precise gaps before dispatch, not presumed new. Linux separate lane, checkpoint harmonization reported; source/runtime status U.

### Chronikologio / Χρονικολόγιο (san-shmera)
- CHR-C01 [D] Name days, saints, historical events, search/timeline, calendar and astronomy tools (Gregorian/Julian/Hebrew/Islamic/Persian conversions, day differences, solar/lunar/annual phenomena), personal calendar with JSON backup/merge and ICS export.
- CHR-C02 [C/T] FeedExchange/shared feed lease, OPSIS plugin and News Crawler integration; WPF and WinForms; 95 plugin tests plus WPF smoke. Keep one feed writer protocol.
- CHR-C03 [O/U] Museum exhibits/narrative stations and object source mapping reported; verify counts and actual UI/data paths before expansion. Audit storage/notification ownership and rollback rather than recreating.
 
### HELLENIKA
- HEL-C01 [D] Offline ancient Greek library, author/work/collection search, original and available modern Greek/English parallel reading, annotations, A5 book layout/export. Corpus and translation completeness separate from code.
- HEL-C02 [C/T] WPF shared dictionaries in App.xaml, local Resources/OpsisUI.xaml and OpsisControls.xaml exist at observed baseline; inspect effective use and intentional app styles before removing. 131 tests in stable run. Source sync and native Linux reader coverage U; preserve approved new logo and per-work R4 illustration contract.
 
### World Literature (Pagkosmia-Logotechnia-App)
- PGK-C01 [D/C] Offline library, parallel texts, themes, local annotations, A5 export; ReaderState with backup/recovery tested in Smoke.cs. WPF normal-build/smoke in stable run.
- PGK-C02 [D] Native Avalonia Linux preview: catalogue, full text search, contents, parallel languages, themes, favorites, bookmarks, notes. At baseline README explicitly lacks export/printing/TTS/comparison/AutoSync; verify later deltas before implementing.
- PGK-C03 [D/O] Editorial pipeline, corpus/rights gates, public canonical repo, R4 covers; historical private repo recovery-only. Translation/editorial progress must be recorded separately and verified against source passages.
 
### ENFIA Pro
- ENF-C01 [D] E9 records, year comparison, Excel import/export; date-aware ENFIA, inheritance, gift/parental transfer, property transfer taxes, calculation breakdown/legal references, local JSON rules/data. Primary-law coverage needs independent validation.
- ENF-C02 [C/T] WPF App.xaml imports shared dictionaries; local Themes/opsis-ui6-*.xaml observed in older default branch, inspect actual runtime use before deleting. Stable pin at certified commit; 1027 tests. Automated FEK/rules updating status U.
 
### OPSIS.UI-public (shared owner)
- UI-C01 [D/T] Shared WinForms checkbox/toggle/slider/button/combo/tabs/chrome, themes; WPF dictionaries/controls; canonical Electron design CSS. Stable core verified above.
- UI-C02 [C/O] Common NotificationRouter (consumer code observed), command/density mechanisms reported; verify provider API and each consumer invocation. One event/one notification, preserve adapters/branding.
- UI-C03 [D] Composition/Signature Glass and cinematic tooling separate experimental/optional scope; no dual backend per HWND, no claim of physical GPU or final product coverage. Preserve renderer and source ownership.
 
### Central gs-applabs / website
- GS-C01 [C] MASTER ROADMAP 5.0, TASKS.json, source-first/continuity protocol and canonical serial CI; existing stable receipt. Website/product showcase and real logos documented; verify responsive/download requirements in actual site code. No second roadmap.
- GS-C02 [C] This registry is the sole preflight inventory; per-app detailed documentation remains source evidence, linked rather than copied as conflicting ledgers.

## 3. Coverage and remaining work
Initial registry bootstrapped 2026-12-29 from the nine exact stable consumer commits, README evidence, observed code search snippets, central source-first annex and completed stable run. **Not exhaustive**: all active branch heads, full source tree/token/AST clone scan, every UI route, per-feature tests and current installer/Linux state remain unverified. Complete per-app rows incrementally from real code; do not treat grouped entries as completion counts. A feature outside this initial inventory is UNKNOWN, not automatically new. Never certify a full app solely from the shared UI run.

## 4. Intra-application redundancy register — mandatory owner rule (2026-12-29)
Scope is **one application at a time**: identical, near-identical, superseded or unused code inside its own active source tree. Similar features in different products are not a duplicate finding under this register. Compare branch variants to preserve the most complete implementation, not to count historical copies as simultaneous production code.
For every finding record ID, app, exact commit and path/line/symbol pairs, calling paths, differences, security/error handling, accessibility, platform behavior, dependency footprint and tests. Classify CONFIRMED_EXACT, CANDIDATE_SEMANTIC, INTENTIONAL, DEAD_CODE_UNPROVEN, CONSOLIDATED or NO_FINDING_WITHIN_SCOPE. Prefer the implementation with verified wider functionality, stronger correctness/security, migration compatibility and tested performance, not merely newer date or greater code length. Merge unique strengths, retain API contracts and add regression tests before removing redundant bodies. No deletion based on names or textual similarity alone. Test/fixture/generated/vendor/archive and rollback copies must be distinguished. No cross-app feature comparisons. No weakening tests or discarding useful functionality.

| ID | App | Evidence and locations | Disposition |
|---|---|---|---|
| MED-DUP-001 | Media Suite | CONSOLIDATED_SOURCE: canonical development lane `chatgpt/r41-media-source-closure` originally [06338f6](https://github.com/gs-applabs/OpsisMediaSuite/tree/06338f6444a043726fedcf68826bbdbd8df356de): `renderer/convlib.js` line 27 and `renderer/vidlib.js` line 135 contain identical sanitizeSuffix bodies. Also observed in parallel Claude ref 79e2482 and default branch 62aabfb. | [0cbb888](https://github.com/gs-applabs/OpsisMediaSuite/commit/0cbb888bc1bf30cd4860d637287192d7614c8171) moved one unchanged body to existing `renderer/path-identity.js`; removed both redundant bodies, both original public exports share one function. Existing converter test expanded to Node/browser VM parity and original defaults. Atomic commit verified on canonical branch; regression execution and parallel-lane reconciliation pending. No new release or CI queue. |
| GW-DUP-001 | GearWin | CANDIDATE_SEMANTIC: [1f7f991](https://github.com/gs-applabs/GearWin/tree/1f7f991a8d95ba4c37b2a526eed548873fdd901a), GameSaveBackupService.cs DirSize uses EnumerateFilesNoReparse; SystemService.cs references a similar safe directory walk in QuickCleanService. Existing tools/audit/source_inventory.py already provides duplicate-window-candidates.csv and summary. | Compare actual traversal semantics, reparse protection, cancellation, inaccessible directories and callers before selecting owner. Reuse existing scanner; no confirmed dead code. |
| HEL-DUP-001 | HELLENIKA | CANDIDATE_SEMANTIC: [e4395ce](https://github.com/gs-applabs/HELLENIKA/tree/e4395ce75be483076ef417a12f7adf2a84b7043a), App.xaml merges shared Controls.xaml and local Resources/OpsisControls.xaml. | Compare effective resource keys, intentional overrides, themes and visual regression. Retain more complete styles; not confirmed duplicate merely from both imports. |
| CHR-DUP-001 | Chronikologio | INTENTIONAL until contrary evidence: [653fa8f](https://github.com/gs-applabs/san-shmera/tree/653fa8f8fc6537f1b930522ae0392a77d3786853), Core FeedExchange and FeedPublication cooperate via shared lease; WPF FeedWorkspace invokes FeedExchange.Build. | Preserve cooperating owner and adapter; no second feed engine found in inspected excerpts. |
| OPS-DUP-001 | Spectrum | CONFIRMED_EXACT FILE CONTENT at certified 507f1c0: `widget-sdk/catalog/day-progress/theme.css` and `widget-sdk/catalog/local-time/theme.css`, same blob cd990c7a88d8d5d0696204cb22f9e21d15449015 (350 bytes). | INTENTIONAL package-local dependency provisionally retained: each distinct widget has its own manifest and index.html directly referencing theme.css. Removing one breaks its standalone package unless canonical build-time materialization and install/load parity are verified. No duplicated functional engine found by this match. |
| NEWS-DUP-000 | News Crawler | Search only, no confirmed redundant production body yet. | Compare actual local controls, checkpoints and notification paths on active tree. |
| KOM-DUP-000 | Kombos | Search only; native tray presentation and router are not automatically duplicates. | Full source scan pending, preserve released Windows 5.0.0. |
| PGK-DUP-000 | World Literature | Search only, ReaderState callers and recovery smoke are not production duplicate bodies. | Full source scan pending. |
| ENF-DUP-000 | ENFIA Pro | Search only, RejectDuplicateProperties and its tests are not duplicate production implementations. | Full source scan pending. |
| UI-DUP-000 | OPSIS.UI | Search only. Separate platform adapters and optional composition are not inherently duplicates. | Full source scan pending. |

Coverage of this first pass: targeted search of ten repositories, full read of Media Suite converter modules at default branch and relevant lines of active branch, read of GearWin's existing audit script. No full repository clone, semantic reachability or branch-wide duplicate audit yet; network unavailable from local runtime. No candidate is authorized for deletion solely by this table.

### 4.1 Exact-file hash census — 2026-12-29
Each app compared **only against itself**. GitHub recursive tree read of the nine exact stable consumer commits and provider listed in section 1. HELLENIKA recursive root was truncated; separately read complete WPF, installer and tools subtrees plus two root build scripts. Filtered source suffixes cs, xaml, js/cjs/mjs/ts/tsx, py, ps1, cpp/h/hpp/c/rs, html/css, sh/bat/cmd/iss; excluded tests/fixtures, history/archive, vendor/third-party, generated/minified, bin/obj, data/corpus, samples, .github and empty blobs. This counts identical nonempty **entire file** Git blobs, not duplicated methods or unused code.
 
| App | Exact baseline SHA (see section 1) | Source files compared | Identical whole-file groups |
|---|---|---:|---:|
| Spectrum | 507f1c0 | 442 | 1 (OPS-DUP-001) |
| Media Suite | 06338f6 | 130 | 0 |
| News Crawler | c6c0d51 | 202 | 0 |
| GearWin | efe30ec | 455 | 0 |
| Kombos | 32e2114 | 92 | 0 |
| Chronikologio | 089a323 | 286 | 0 |
| HELLENIKA | a6378d2 | 108 | 0 (selected source subtrees only) |
| World Literature | ea5d23a | 134 | 0 |
| ENFIA Pro | 82512cf | 88 | 0 |
| OPSIS.UI | d96d01d | 388 | 0 |
| **Total** | | **2325** | **1** |

All non-HELLENIKA recursive trees were nontruncated. A zero in this census means no identical whole-file blobs within the specified scope, not zero method/semantic duplicates. Confirmed Media Suite method-level duplicate independently, now consolidated at source on canonical branch. Continue with existing GearWin lexical scanner and per-repository repeated-method, near-clone, reachability and caller audit; re-read newer branch tips and preserve strongest implementation. Do not equate lexical candidates with redundant behavior or erase cross-platform adapters. Full per-method audit, active-branch reconciliation, native execution and regression acceptance remain pending.

## 5. Release ↔ development ↔ roadmap reconciliation — living evidence
Last observation: 2026-12-29. Baselines below were obtained from GitHub latest-release API, published release lists for readers, resolved tag commits and direct branch/compare API reads. Selected development refs are observed lanes, not a guarantee of sole/current owner across all parallel branches. Resolve and compare actual active HEAD every time. Counts are ancestry, never requirement progress. Product release status is independent of test or installer certification. Linux-specific development/ref and release baselines remain UNASSESSED; add separate platform rows without assigning Windows results to Linux.

| Application | Latest stable release (beta explicitly labeled) / exact tag commit | Observed development lane / exact HEAD | Ahead / behind release | Reconciliation note |
|---|---|---|---:|---|
| Spectrum | [v3.0.1.3645](https://github.com/gs-applabs/Opsis/releases/tag/v3.0.1.3645) / [e9a95ea](https://github.com/gs-applabs/Opsis/commit/e9a95ead9b0f088e4e20d019809abf9779fd1a02) | `develop/3.6.0.3800` / [507f1c0](https://github.com/gs-applabs/Opsis/commit/507f1c071b3316f485e3341f0abe690ecf353742) | 1310 / 0 | 300-file compare cap; inspect exact paths |
| Media Suite | [v3.1.1](https://github.com/gs-applabs/OpsisMediaSuite/releases/tag/v3.1.1) / [1f9cd67](https://github.com/gs-applabs/OpsisMediaSuite/commit/1f9cd67d9303c3e7953a88ae19b95896e23ce143) | `chatgpt/r41-media-source-closure` / [0cbb888](https://github.com/gs-applabs/OpsisMediaSuite/commit/0cbb888bc1bf30cd4860d637287192d7614c8171) | 130 / 0 | MED-DUP-001 consolidated after stable UI acceptance; regression execution pending |
| News Crawler | [v0.31.0](https://github.com/gs-applabs/OpsisNewsCrawler/releases/tag/v0.31.0) / [920affa](https://github.com/gs-applabs/OpsisNewsCrawler/commit/920affa2ec68b73f008da816a7991dc28c37dd0d) | `r5/crawler-owner-20261223` / [ff9d428](https://github.com/gs-applabs/OpsisNewsCrawler/commit/ff9d428e690f12cfdf0e5ea5b9c8bbdc9a010562) | 318 / 0 | Later HEAD than stable UI baseline; verify pin/criteria |
| GearWin | [v7.1.1](https://github.com/gs-applabs/GearWin/releases/tag/v7.1.1) / [e5de23d](https://github.com/gs-applabs/GearWin/commit/e5de23d260a81c41c7a1bbe52b3bbdcc3087c725) | `claude/gearwin-7.5-r5fix` / [6307099](https://github.com/gs-applabs/GearWin/commit/6307099cceaa9d1d4db916efde844e8bedabd2c4) | 1136 / 0 | Parallel Claude lane diverges from stable commit efe30ec by 2 ahead / 7 behind. Local canonical chatgpt/r41-current-source-closure is exactly efe30ec (certified pin); do not replace it or discard parallel notification improvements. Compare actual notification changes before integration. |
| Kombos Windows | [v5.0.0](https://github.com/gs-applabs/Kombos/releases/tag/v5.0.0) / [f710726](https://github.com/gs-applabs/Kombos/commit/f71072649c0f1f958c7b56b7c76c25a1289102b7) | `chatgpt/r41-source-closure-51` / [31ec9ec](https://github.com/gs-applabs/Kombos/commit/31ec9ec5ec60d823945e724d7d0dc380e0fcdc16) | 24 / 0 | Development only; published 5.0.0 remains intact |
| Chronikologio | [v2.0.0](https://github.com/gs-applabs/san-shmera/releases/tag/v2.0.0) / [28110ef](https://github.com/gs-applabs/san-shmera/commit/28110ef970f07f13cf4d10c69a45168abb2b1f3c) | `integration/r5-chronikologio` / [f039a30](https://github.com/gs-applabs/san-shmera/commit/f039a302106175a624ff9db9ed79f0df26555b34) | 182 / 0 | Compare actual GEDCOM and earlier features against original criteria |
| HELLENIKA | [v1.1.2-beta](https://github.com/gs-applabs/HELLENIKA/releases/tag/v1.1.2-beta) / [c33056b](https://github.com/gs-applabs/HELLENIKA/commit/c33056bd19bd08378e3bde54389ead211825a806) | `integration/r41-reader-main-reconciled` / [a6378d2](https://github.com/gs-applabs/HELLENIKA/commit/a6378d2dae9022fb8704f47d6ab945d33492da44) | 1087 / 0 | NO_STABLE_RELEASE; published beta comparison only; 300-file cap |
| World Literature | NO_STABLE_RELEASE | `integration/r41-reader-main-reconciled` / [ea5d23a](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/commit/ea5d23abfa336de0a0941f37bd19b706a5764678) | N/A | NO_STABLE_RELEASE; archive prereleases exist, newest published archive pgk-archive-v0.8.0-beta; no production baseline inferred |
| ENFIA Pro | [v3.3.0](https://github.com/gs-applabs/EnfiaPro/releases/tag/v3.3.0) / [fdc747f](https://github.com/gs-applabs/EnfiaPro/commit/fdc747f6125d25bc5ab506c7f6b37bed342db9b9) | `r5/enfia-pro` / [d4c9abb](https://github.com/gs-applabs/EnfiaPro/commit/d4c9abb992f1204ee8af44fb8b875131e3cc20eb) | 5 / 0 | Newer R5 lane preserves published 3.3.0 and subsequent analysis/project/Fluent changes. Exact stable WPF dependency ported from 82512cf, four-path atomic source commit. Older r41 lane retained; new combination build/test pending. |
| OPSIS.UI | [v0.7.0](https://github.com/gs-applabs/Opsis.UI-public/releases/tag/v0.7.0) / [b02a784](https://github.com/gs-applabs/Opsis.UI-public/commit/b02a784beb7c1badc1364a7126b7bcf64a08f1c4) | `feat/r5-core-ui` / [3ed58fe](https://github.com/gs-applabs/Opsis.UI-public/commit/3ed58fef09562d19d28091c9a2ccce6e48f196a2) | 0 / 6 | BEHIND release; old feature lane, not proven canonical current development. Determine owner before changes |

Additional provider observations: OPSIS.UI `main` [551470b](https://github.com/gs-applabs/Opsis.UI-public/commit/551470bf82cc1587bc928ff492dc078c4e08d023) is 2 ahead / 258 behind v0.7.0; `integration/r3-glass-composition` [f281e97](https://github.com/gs-applabs/Opsis.UI-public/commit/f281e9775a1251984ccb18b79e7b8ab95a4a6a42) is 0 ahead / 285 behind. Do not select either by name alone. No merge or promotion performed by this audit.

### 5.1 Requirement-level status contract
Maintain one row per atomic requirement/criterion, including inherited requirements and owner amendments. Columns: ID; released state (RELEASED_FULL, RELEASED_PARTIAL, VERIFIED_ABSENT, NO_STABLE_RELEASE, UNASSESSED); development state (IMPLEMENTED_FULL, IMPLEMENTED_PARTIAL, VERIFIED_NOT_IMPLEMENTED, DEFERRED, BLOCKED, REGRESSED, UNASSESSED); acceptance state (NOT_RUN, PARTIAL, PASS scoped to exact SHA, FAIL, UNASSESSED); exact evidence and residual action. Implementation full requires all original functional and visual subcriteria satisfied, not certification alone. PASS requires original gate evidence; final published release separately verified. A completed source requirement with tests outstanding is not reimplemented. For partial, explicitly list done and missing subcriteria, and preserve previous accepted code; keep original requirement ID and link to source authority. For actual regression, record lost released behavior and recovery source. If a criterion is known absent only on one side, do not generalize to other platforms. No artificial percentages; counts by state from verified atomic criteria only. 

The initial index below is seeded from the actual [TASKS.json](docs/roadmap/R5.0/TASKS.json) blob `329b4b507b0bc3910171cee71dd5771e7f3e4e96`. `U` = UNASSESSED (no criterion-level conclusion from this ancestry audit), `NR` = no stable release baseline for reader products, not absent code. `P` may be assigned only when specific implemented and missing criteria are documented. A known code change or scoped stable UI PASS is evidence to inspect, not a blanket roadmap PASS. Rows point to original scopes/acceptance rather than redefining them.

### 5.2 Active canonical workstreams (71)
| App/repo | Requirement ID | Origin in unified R5 | Release | Dev | Acceptance | Evidence / residual |
|---|---|---|---|---|---|---|
| Opsis.UI-public | CORE-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-03 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-04 | R5.0 original | U | U | U | Provider d96d01d WPF DensityAndInspection.cs: ScopeDensity.Apply and AutomationInspector; stable shared NotificationRouter.cs. Actual three-framework density/docking and per-consumer accessibility parity still unassessed. |
| Opsis.UI-public | CORE-05 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-06 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | OPS-01 | R5.0 original | U | U | U | 507f1c0 WorkspaceProfileService.cs includes monitor/zone, settings, wallpaper and widget state; actual choreography rules, reversible journal and release/physical parity require inspection. |
| Opsis | OPS-02 | R5.0 original | U | U | U | 507f1c0 WeatherSceneComposer.cs contains persisted scene model; weather.js and weather-spatial assets located. Complete capital/scene asset census, actual 2K/4K playback and all seasonal criteria unassessed. |
| Opsis | OPS-03 | R5.0 original | U | U | U | WeatherSceneComposer.cs provides an existing authoring owner; inspect full Scene Director keyframe/camera/material/export contract and approved cinematic inventory before adding an engine. |
| Opsis | OPS-04 | R5.0 original | U | U | U | 507f1c0 WorkspaceProfileService.cs, VirtualWorkspaces.cs and AutoTile sources verified present; inspect exact restore, per-monitor and reversible preview criteria, no duplicate workspace engine. |
| GearWin | GW-01 | R5.0 original | U | U | U | efe30ec HealthScoreService.cs HealthResult.IsComplete, evidence-weight coverage and unknown score handling observed; compare remaining approved visual, weighted-health and physical sensor criteria. |
| GearWin | GW-02 | R5.0 original | U | U | U | efe30ec IncidentObservationHistory.cs stores timestamped metrics/process observations and baseline statistics; assess complete attribution/replay and actual recorder fixtures. |
| GearWin | GW-03 | R5.0 original | U | U | U | efe30ec HealthMaintenancePlan.cs exists; prior journal documents safety planning; exact plan/approval/rollback and device gates require body/caller audit. |
| GearWin | GW-04 | R5.0 original | U | U | U | efe30ec BenchmarkComparison.cs rejects unlike volume identity; game and storage owners present. Full provider/migration/profile/storage-map/benchmark acceptance not yet established. |
| Kombos | KOM-01 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | 31ec9ec WorkflowEngine.cs: typed input/output, versioned templates, dependency ordering and run records; current CHANGELOG states explicit branching/retry and monetary cap remain; do not recreate 15 workflows. |
| Kombos | KOM-02 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | 31ec9ec Retrieval.cs: bounded local BM25, citation hashes/relocation/coverage; current journal identifies incremental passage cache and cancellation design remaining; verify notebook export/purge and fixture. |
| Kombos | KOM-03 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | 31ec9ec Providers.cs RoutingRules, local-first ordering and recorded billing models; current journal states common provider dispatch/settings/notification reconciliation remains. No fabricated eval scores. |
| OpsisNewsCrawler | NEWS-01 | R5.0 original | U | U | U | ff9d428 FactCheckSupport.cs Review builds canonical publisher groups and origin hints with linked reports. Dossier timeline/correction, full independence and current live/visual acceptance unassessed; preserve existing owner. |
| OpsisNewsCrawler | NEWS-02 | R5.0 original | U | U | U | ff9d428 TopicWatch.cs PrepareEntityWatch normalizes duplicate names; native AnalyticsForm entity coverage and selection sources changed. Verify actual alerts, briefings, failover and acceptance; do not recreate watches. |
| OpsisNewsCrawler | NEWS-03 | R5.0 original | U | U | U | ff9d428 NewsAnalytics.cs IsNearMoveObservation admits fresh actionable quotes, AnalyticsForm shows UTC/provider/delay. Energy/dividend live acceptance failed on older 8eea875; changes since failure untested. Full workbench requirements unassessed. |
| san-shmera | CHR-01 | R5.0 original | U | U | U | f039a30 AtlasWorkspace.cs has actual map and year/source/search controls; HistoryCatalog and journey sources updated. Verify slider, conflict/uncertainty and source coverage before adding features. |
| san-shmera | CHR-02 | R5.0 original | U | U | U | f039a30 CuratedMuseumExhibitions.cs has original bilingual narrative tours keyed by museum object IDs; actual image rights/offline completeness and source-backed journey criteria require full check. |
| san-shmera | CHR-03 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | f039a30 GedcomPreview.cs supports bounded person/family review; current journal explicitly limits lossless editing to unique existing NAME/birth/death DATE, no general serializer or add/delete. Original criteria and privacy/calendar native gates remain. |
| EnfiaPro | ENF-01 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/Analysis.cs TaxReconciliation uses existing EnfiaCalculator, old/current data and rule-effect reconciliation, uncertainty fields; release-to-dev criterion audit and actual assessment/legal acceptance remain. See docs/R5-COVERAGE-ENFIA.md at d4c9abb. |
| EnfiaPro | ENF-02 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/ProjectFile.cs Scenario and AuditEntry, Analysis.cs comparison; documented missing map/geometry comparison and full original criterion validation. No filing. |
| EnfiaPro | ENF-03 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/Dossier.cs EvidenceLink/EvidencePack and ProjectFile.cs client storage; existing bulk review and encryption reported in local coverage. Full source/fixture, privacy/security and legal gates pending, not new implementation from scratch. |
| HELLENIKA | HEL-01 | R5.0 original | NR | U | U | a6378d2 SourceBibliography.cs provides passage/source/license citation; verify witness comparison, uncertain reading and complete aligned texts against original criteria. |
| HELLENIKA | HEL-02 | R5.0 original | NR | U | U | a6378d2 TranslationDeltaOverlay.cs contains source recovery, translation counters and credit tracking. Actual complete lawful corpus and independent editorial sampling remain unverified. |
| HELLENIKA | HEL-03 | R5.0 original | NR | U | U | a6378d2 ReadingExportService.cs exports EPUB/PDF with existing A5 layout and artwork. Native printer/real-book, exact source and rights acceptance separate. |
| Pagkosmia-Logotechnia-App | PGK-01 | R5.0 original | NR | IMPLEMENTED_PARTIAL | U | ea5d23a InstalledCoverage.cs explicitly reports known/unknown catalogue and actual file coverage; editorial branch and corpus review remain, independent philology not complete. No stable release. |
| Pagkosmia-Logotechnia-App | PGK-02 | R5.0 original | NR | IMPLEMENTED_PARTIAL | U | ea5d23a EditionExport.cs supports original/translation and paired modes; current journal documents existing R4 artwork/export work. Prior cover workflow failed incomplete portrait/backcover source recovery; actual new-head art/print coverage unverified. |
| Pagkosmia-Logotechnia-App | PGK-03 | R5.0 original | NR | U | U | ea5d23a LiteraryComparison.cs verifies selected excerpt identity, SHA-256 and exact text; existing reader research owner. Full themes/movements/journal/content criteria unassessed. |
| gs-applabs | WEB-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | WEB-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-01 | R5.0 UX | U | U | U | 0cbb888 renderer/index.html has Home workspace, contextual navigation and shortcuts; feature-guide.js current entries. Prior journal gaps cannot be blindly reapplied. All stable IDs/reachability, migration and native layout still require complete comparison. |
| OpsisMediaSuite | UX-02 | R5.0 UX | U | U | U | 0cbb888 feature-guide.js saved music views/artist-album-genre collections and playlist commands; current source includes catalogue. Full metadata/collection/large library and actual file acceptance unassessed. |
| OpsisMediaSuite | UX-03 | R5.0 UX | U | U | U | 0cbb888 index.html includes enhancer signal panel; actual graph/meter logic and precise control resets need full mapping. Prior native run 51910311864 scoped, not current HEAD or physical endpoint. |
| OpsisMediaSuite | UX-04 | R5.0 UX | U | U | U | 0cbb888 timeline.js existing converter segment/chapter editor and EDL; native video/subtitle controls already recorded. Full independent subtitle workflow and actual Linux/physical playback require exact audit. |
| OpsisMediaSuite | UX-05 | R5.0 UX | U | U | U | 0cbb888 photo.js/photolib.js, backup.js allow photo gallery/ratings/virtual copies; exact content/ICC/export/collage and real file acceptance outstanding assessment. |
| OpsisMediaSuite | UX-06 | R5.0 UX | U | U | U | 0cbb888 converter.js/video.js/convlib.js/vidlib.js existing audio/video queues; common suffix body consolidated MED-DUP-001; shared job presentation documented. Full pause/retry/cleanup and current regression acceptance unassessed. |
| OpsisMediaSuite | UX-07 | R5.0 UX | U | U | U | 0cbb888 index.html includes favorite/recent finder buttons; feature-guide.js current locale registry, backup.js persisted finder preference. Earlier missing-favorites journal is stale; exact current 144+ destination/20 locale coverage must be measured. |
| OpsisMediaSuite | UX-08 | R5.0 UX | U | U | U | 0cbb888 backup.js validates default/classic/compact and per-layout shortcuts/context. Full dock/resize/skin/locale/DPI matrix and migration unassessed. |
| OpsisMediaSuite | UX-09 | R5.0 UX | U | U | U | 0cbb888 stable dependency retained; renderer/shared-visualizers.js actual producer functions; previous exact 06338f6 stable adoption PASS, not current full visual matrix/R7/physical evidence. |
| OpsisMediaSuite | UX-10 | R5.0 UX | U | U | PARTIAL | Prior native run 51910311864 at 338c85f and installer/security 51489187348 at ad5220d PASS. Current 0cbb888 five commits ahead of native run, no exact current full suite/installer/physical/soak certification. |
| Opsis.UI-public | R45-UI-04 | R4.5 standalone | U | U | U | Provider d96d01d DensityAndInspection.cs implements WPF automation-peer traversal; all developer inspector framework/screen criteria unassessed. |
| Opsis | R45-OPS-02 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | R45-OPS-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | R45-GW-05 | R4.5 standalone | U | U | U | efe30ec migration/GearWin.Migration.Core/PackagePlanner.cs contains candidate preflight and destination-match models; file-transfer scope and complete native migration acceptance unassessed. No Linux system-care expansion. |
| OpsisMediaSuite | R45-MED-05 | R4.5 standalone | U | U | U | 0cbb888 shared-visualizers.js contains actual procedural producer, prior journal records creative assets. Verify distinct mode IDs, exact original 20+ owner 30 requirement and gallery/installed acceptance, not count variants. |
| HELLENIKA | R45-HEL-04 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-WEB-02 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-GOV-01 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-GOV-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-LIT-01 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-LIT-02 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | R45-LIT-03 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | R45-LIT-04 | R4.5 standalone | NR | U | U | ea5d23a InstalledCoverage.cs checks duplicate IDs and distinguishes actual counts from unknown denominator. Complete rights-cleared edition/reproducible delivery still unassessed. |
| gs-applabs | R45-LNX-01 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | R45-LNX-02 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-LNX-03 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-LNX-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | R45-LNX-05 | R4.5 standalone | U | DEFERRED | U | Owner Linux hold for Spectrum/Crawler; no implementation admission. |
| GearWin | R45-LNX-06 | R4.5 standalone | U | DEFERRED | U | Owner Windows-only GearWin rule; native Linux system care separate future product. |
| OpsisMediaSuite | R45-LNX-07 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Kombos | R45-LNX-08 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisNewsCrawler | R45-LNX-09 | R4.5 standalone | U | DEFERRED | U | Owner Linux hold for Spectrum/Crawler; no implementation admission. |
| san-shmera | R45-LNX-10 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-LNX-11 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | R45-LNX-12 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| EnfiaPro | R45-LNX-13 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-LNX-14 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |

### 5.3 Inherited R4.5 requirement rows (65)
These are original obligations, not separate new development tickets. Reuse canonical parent evidence only if the specific inherited criterion is covered; assess each independently.
| Original ID | Canonical parent | Release | Dev | Acceptance | Evidence / residual |
|---|---|---|---|---|---|
| R45-UI-01 | CORE-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-UI-03 | OPS-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-UI-04 | R45-UI-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-OPS-01 | OPS-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-OPS-02 | R45-OPS-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-OPS-03 | OPS-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-OPS-04 | R45-OPS-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-OPS-06 | OPS-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GW-01 | GW-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GW-02 | GW-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GW-03 | GW-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GW-04 | GW-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GW-05 | R45-GW-05 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-MED-01 | UX-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-MED-02 | UX-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-MED-03 | UX-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-MED-04 | UX-05 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-MED-05 | R45-MED-05 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-KOM-01 | KOM-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-KOM-02 | KOM-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-KOM-03 | KOM-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-KOM-04 | KOM-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-NEWS-01 | NEWS-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-NEWS-02 | NEWS-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-NEWS-03 | NEWS-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-CHR-01 | CHR-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-CHR-02 | CHR-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-CHR-03 | CHR-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-CHR-04 | CHR-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-HEL-02 | HEL-01 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-HEL-03 | HEL-02 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-HEL-04 | R45-HEL-04 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-PGK-01 | PGK-03 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-PGK-02 | PGK-01 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-PGK-03 | PGK-01 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-PGK-04 | PGK-03 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-ENF-01 | ENF-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-ENF-02 | ENF-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-ENF-03 | ENF-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-ENF-04 | ENF-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-WEB-01 | WEB-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-WEB-02 | R45-WEB-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-WEB-03 | WEB-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GOV-01 | R45-GOV-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GOV-02 | CORE-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GOV-03 | CORE-05 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-GOV-04 | R45-GOV-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LIT-01 | R45-LIT-01 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LIT-02 | R45-LIT-02 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LIT-03 | R45-LIT-03 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LIT-04 | R45-LIT-04 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-01 | R45-LNX-01 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-02 | R45-LNX-02 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-03 | R45-LNX-03 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-04 | R45-LNX-04 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-05 | R45-LNX-05 | U | DEFERRED | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-06 | R45-LNX-06 | U | DEFERRED | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-07 | R45-LNX-07 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-08 | R45-LNX-08 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-09 | R45-LNX-09 | U | DEFERRED | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-10 | R45-LNX-10 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-11 | R45-LNX-11 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-12 | R45-LNX-12 | NR | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-13 | R45-LNX-13 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |
| R45-LNX-14 | R45-LNX-14 | U | U | U | Inspect original scope and criteria; no duplicate implementation. |

### 5.4 R4.1 carry-forward (103)
Authority: [R41-CARRY-FORWARD.json](docs/roadmap/R5.0/R41-CARRY-FORWARD.json) blob `f34014460cd7eae485318f8ea9336dca8391553e`. Original historical status is retained there; U here means a **new release/development comparison not yet completed**, not that prior evidence is erased. Carry-forward mapping does not imply semantic equivalence or completion. Historical-only entries do not generate work.
| Original workstream | Parent | Execution repo | Release | Dev | Acceptance | Evidence / residual |
|---|---|---|---|---|---|---|
| GOV-AUDIT | R45-GOV-01 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GOV-OWNERSHIP | R45-GOV-04 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GOV-DISTRIBUTION | CORE-06 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GOV-SECURITY | CORE-02 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GOV-QA | CORE-05 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| UI-PRODUCER | CORE-04 | Opsis.UI-public | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-UI-ADOPTION | CORE-04 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-UI-ADOPTION | CORE-04 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-UI-ADOPTION | CORE-04 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-UI-ADOPTION | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O01 | R45-GOV-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O02 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O03 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O04 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O05 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O06 | CORE-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O07 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O08 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O09 | OPS-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O10 | CORE-02 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| CINEMATIC | OPS-03 | Opsis.UI-public | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O14 | CORE-06 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-ACCEPT | CORE-05 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M01 | UX-09 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M02 | UX-02 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M03 | UX-03 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M04 | UX-05 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M05 | CORE-02 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-ACCEPT | UX-10 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-N01 | CORE-04 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-N02 | NEWS-03 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-N03 | NEWS-02 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-N04 | CORE-02 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-ACCEPT | CORE-05 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| san-shmera-CULTURAL | CHR-01 | san-shmera | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| san-shmera-C02 | CHR-01 | san-shmera | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| san-shmera-ACCEPT | CORE-05 | san-shmera | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-W01 | GW-03 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-W02 | GW-02 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-W03 | GW-03 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-ACCEPT | CORE-05 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-K01 | KOM-03 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-K02 | KOM-03 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-K03 | CORE-01 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-ACCEPT | CORE-05 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E01 | ENF-01 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E02 | ENF-01 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E03 | ENF-01 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E04 | ENF-03 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E05 | ENF-01 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-CORPUS | HEL-02 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-CORPUS | PGK-01 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-EDITORIAL | PGK-02 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-READER | HEL-03 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-ACCEPT | CORE-05 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-ACCEPT | CORE-05 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| gs-applabs-D01 | WEB-01 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| gs-applabs-ACCEPT | WEB-02 | gs-applabs | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HIST-OpsisAppearance |  |  | U | HISTORICAL_ONLY | U | Read-only retained evidence; no new work. |
| HIST-OpsisMediaPlayerPro |  |  | U | HISTORICAL_ONLY | U | Read-only retained evidence; no new work. |
| HIST-- |  |  | U | HISTORICAL_ONLY | U | Read-only retained evidence; no new work. |
| Opsis-O16 | R45-GOV-01 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O17 | CORE-06 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O18 | CORE-05 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O19 | CORE-05 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O20 | CORE-03 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O21 | CORE-06 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O22 | CORE-05 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-UI-ADOPTION | CORE-04 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O24 | OPS-03 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O25 | OPS-04 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O26 | OPS-04 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O27 | R45-MED-05 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Opsis-O28 | CORE-02 | Opsis | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-UI-ADOPTION | CORE-04 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisNewsCrawler-N07 | NEWS-01 | OpsisNewsCrawler | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-UI-ADOPTION | CORE-04 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| OpsisMediaSuite-M08 | UX-09 | OpsisMediaSuite | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| san-shmera-UI-ADOPTION | CORE-04 | san-shmera | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| GearWin-W05 | GW-03 | GearWin | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Kombos-K05 | KOM-03 | Kombos | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E06 | ENF-01 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| EnfiaPro-E07 | ENF-03 | EnfiaPro | U | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-READER | PGK-02 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-UI-ADOPTION | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-BRANDING | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-BRANDING | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-CONTROLS | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-CONTROLS | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-THEMES | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-THEMES | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-READER-LAYOUT | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-READER-LAYOUT | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-LIBRARY | HEL-02 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-LIBRARY | PGK-01 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-ATLAS-READER | HEL-03 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-ATLAS-READER | PGK-03 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-PERFORMANCE | CORE-05 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-PERFORMANCE | CORE-05 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-ACCESSIBILITY | CORE-04 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-ACCESSIBILITY | CORE-04 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| HELLENIKA-INSTALLER | CORE-06 | HELLENIKA | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |
| Pagkosmia-Logotechnia-App-INSTALLER | CORE-06 | Pagkosmia-Logotechnia-App | NR | U | U | Reconcile linked original packages/criteria and reader requirements individually. |

### 5.5 Criterion and amendment completion rule
The carry-forward contains 104 original packages with 312 atomic criteria and 20 reader requirements. As each workstream is audited, expand the relevant row with **every original criterion ID**, its independent release/dev/test state and exact residual. Never substitute parent-level progress for those criteria. Include all applicable owner amendments and current additional requirements; reference the original authority, not new roadmap IDs. Retired aliases stay historical.

| Owner amendment ID | Release | Dev | Acceptance | Evidence / residual |
|---|---|---|---|---|
| LIB-PRINT-01 | U | U | U | Compare each affected application's exact source and release against original owner amendment. |
| INTRO-BRAND-01 | U | U | U | Compare each affected application's exact source and release against original owner amendment. |
| OPS-READY-01 | U | U | U | Compare each affected application's exact source and release against original owner amendment. |
| PGK-RETIRE-ASSET-EXCEPTION-01 | U | U | U | Compare each affected application's exact source and release against original owner amendment. |
| PGK-PUBLIC-ONLY-STORAGE-01 | U | U | U | Compare each affected application's exact source and release against original owner amendment. |
| OWNER-30-VISUALIZERS | U | U | U | Compare each affected application's exact source and release against original owner amendment. |

Coverage limitation: this first reconciliation resolves real release/development refs and indexes all canonical workstreams, inherited R4.5 requirements and R4.1 workstreams; it does not claim per-criterion inspection has been finished. Later sessions must replace U with actual release/dev evidence and exact missing criteria, not repeat the index creation. This section does not supersede the intra-app redundancy register in section 4. No source modification, certification queue, installer or release was started by creating this comparison.

### 5.6 Unified R5 integration research and retired aliases
Research is conditional, not a new independent implementation or certification queue. The original source contract and applicable owner criteria govern. U means release/development evidence unassessed; preserve planning admission state until actual evidence is reviewed.

| Research ID | Existing canonical owners | Admission state | Release | Dev | Acceptance |
|---|---|---|---|---|---|
| WRI-01 | OPS-02, OPS-03, GW-01 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-02 | OPS-01, OPS-04, OPS-02, OPS-03 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-03 | GW-01, GW-02 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-04 | GW-03 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-05 | GW-01 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-06 | R45-MED-05, OPS-03, OPS-04 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-07 | UX-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-08 | UX-04, UX-06, KOM-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-09 | KOM-01, KOM-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-10 | KOM-01, KOM-03, CORE-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-11 | NEWS-01, NEWS-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-12 | NEWS-03 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-13 | CHR-01, CHR-02, HEL-01 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-14 | CHR-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-15 | CHR-01, NEWS-01, ENF-02 | EXISTING_BASELINE_DELTA_ONLY | U | U | U |
| WRI-16 | HEL-01, HEL-03, ENF-03, KOM-02 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-17 | ENF-03, KOM-01 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-18 | HEL-01, HEL-03 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-19 | PGK-01, R45-LIT-01, R45-LIT-04 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-20 | PGK-02, HEL-03 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-21 | CORE-04, CORE-05, R45-UI-04 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |
| WRI-22 | CORE-02, CORE-05, KOM-03, UX-03 | CONDITIONAL_RECONCILIATION_REQUIRED | U | U | U |

Retired aliases (non-executable, retained for traceability): `R45-UI-02` (Existing shared motion); `R45-OPS-05` (Merged into OPS-01); `R45-NEWS-04` (Folded into NEWS-02); `R45-HEL-01` (Folded into LIT-02). No independent development or acceptance credit.

### 5.7 Reconciliation delta — 2026-12-29 (ENFIA and active consumer pins)
- ENFIA: published fdc747f is ancestor of R5 3a2c434; original older stable-adoption lane 82512cf diverged by 1/5 from release. Ported only the exact existing stable dependency into the newer R5 source at d4c9abb. Normal-build project retains version 3.3.0, frozen WPF ABI 0.6.1.0, existing fail-closed hash guard and rollback. Binary blob e29f0d18f3a5946c62b6f4d7f6bcebfb3fb0d09f; manifest 663b66404058913a3e7b2d4596112544740f33df; SHA256 2361d9aa10c08faa7d6854e59b11920e846f85728e69803839940984b201fa51. Branch and manifest readback confirmed. No new release or test execution. R5 full criterion acceptance is not established.
- Active source manifest checks: Crawler ff9d428 WinForms 0.7.0; Chronikologio f039a30 WPF 0.7.0; Kombos 31ec9ec WPF 0.7.0, all provider d96d01d. Do not redo dependency adoption. Later HEAD acceptance and full functional integration still separate.
- GearWin canonical branch chatgpt/r41-current-source-closure exact certified efe30ec; parallel claude/gearwin-7.5-r5fix at 6307099 diverges (+2/-7). Its new notification changes must be reconciled with existing canonical owner before transfer. No pin change on either branch in this pass.

### 5.8 Active release-nearest product selection — 2026-12-29
**Historical provisional preference: OPSIS Media Suite** — SUSPENDED by owner full-portfolio evaluation gate (section 0.4). No application selected for active development until all applicable requirements have been reconciled. The earlier preference was based on strongest observed release-gate evidence, not a fully audited global readiness percentage. Canonical lane `chatgpt/r41-media-source-closure` at `0cbb888bc1bf30cd4860d637287192d7614c8171`; last published v3.1.1. Native acceptance [51910311864](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51910311864) at 338c85f completed PASS: full unit/security/locale/real FFmpeg suite, three isolated restarts, actual Electron renderer, real print comparison and workspace/visualizer captures. Installer lifecycle/security [51489187348](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51489187348) at ad5220d completed PASS: actual install/upgrade/removal and RC security checks. Current HEAD is five commits ahead of 338c85f, 13 changed paths, including shared UI adoption and existing notification and converter improvements; do not extend prior PASS to this HEAD. Verify remaining UX/R41/content/visual obligations, exact recent source deltas, physical/long-soak and final installer gates before publication. No new CI or release opened.
 
Other observed lanes, not a definitive ranking: Crawler serial 52099497930 FAIL at 8eea875; Chronikologio 52136625758 FAIL at 192d145; Kombos 52161400223 FAIL at cfa28e0 (published 5.0.0 remains protected); Spectrum 50595841055 design evidence FAIL at 0481696; GearWin 51909410093 focused PASS at abb6220 with unresolved parallel-lane/roadmap work; ENFIA 51493529392 PASS at 3a2c434 but newer pin combination untested and legal/geometry/privacy/visual criteria remain; HELLENIKA 51305586527 and installer 51305586765 PASS at 41ad752 but corpus/final acceptance open; PGK 51311883954 WPF PASS and 51311883996 cover review FAIL at b518e93, corpus/editorial gates open. These are historical scoped runs, not verdicts on newer HEADs. Refresh selection when verified residual scope changes; no other product development unless blocked or explicitly instructed.

### 5.9 Portfolio evaluation checkpoint — owner gate ACTIVE (2026-12-29)
All nine recorded product development refs re-read directly from GitHub and unchanged from section 5 (ENFIA d4c9abb canonical newer R5 lane). Open PR collections read for 11 repositories (179 total, 177 in nine applications); not all PRs represent unresolved changes. Do not infer missing feature from open PR or merge blindly. Prior baseline releases retained from section 5; no release was promoted. Actual source excerpts, exact journal records and Git-tree path/blob comparisons examined, plus failed CI job logs. This is a material audit checkpoint, NOT completed portfolio evaluation. No product selected, modified or newly queued during this pass. Before lifting the gate complete remaining source/criterion, parallel branch, Linux/platform, visual/content and acceptance evidence. The source subset observed in section 5.2 does not certify full workstreams, and U remains unassessed.
 
| Repo | Observed HEAD | Open PRs | Prior scoped run(s) | Run source | Concrete findings / remaining |
|---|---|---:|---|---|---|
| Opsis | 507f1c0 | 64 | [50595841055](https://github.com/gs-applabs/Opsis/actions/runs/50595841055) | 0481696 | Design-reference gate lacked TrayApplicationContext.cs entry; later register file changed, exact rerun not established. Four partial/planned core modules and physical/Windhawk/approved cinematic inventory remain to reconcile. |
| OpsisMediaSuite | 0cbb888 | 42 | [51910311864](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51910311864) / [51489187348](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51489187348) | 338c85f / ad5220d | Historical native and installer/security PASS, not latest HEAD. 5 newer commits vs native pass. 10 UX workstreams have source evidence, full original criteria, current guide coverage, physical/soak and exact installer unassessed. |
| OpsisNewsCrawler | ff9d428 | 30 | [52099497930](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/52099497930) | 8eea875 | Core assertion expected 1 actual 0, settings/layout, daily energy (Brent/gas/WTI) and EIA discovery, free dividends, five installer scenarios and integrated host failed. 29 subsequent commits; verify corrections on exact current source before reopening failures. |
| GearWin | efe30ec | 5 | [51909410093](https://github.com/gs-applabs/GearWin/actions/runs/51909410093) | abb6220 | Focused PASS plus stable UI scoped PASS; divergent Claude lane and actual safety/maintenance/storage/gaming/migration/physical acceptance not reconciled. |
| Kombos | 31ec9ec | 2 | [52161400223](https://github.com/gs-applabs/Kombos/actions/runs/52161400223) | cfa28e0 | InputsCannotEscapeTheProjectOrPlantPlaceholders failed; 6 subsequent commits touch workflow/tests. Current source has typed workflows, bounded retrieval and routing. Branch/retry/budget and provider integration residuals. Published 5.0.0 protected. |
| san-shmera | f039a30 | 26 | [52136625758](https://github.com/gs-applabs/san-shmera/actions/runs/52136625758) | 192d145 | WPF CS0117 DayStore.Json. Current HistoryWorkspace.cs line 314 uses System.Text.Json.JsonSerializer.Serialize, old invalid call not present in inspected path; 13 subsequent commits, exact build not established. GEDCOM/atlas/museum and distribution gates remain. |
| HELLENIKA | a6378d2 | 3 | [51305586527](https://github.com/gs-applabs/HELLENIKA/actions/runs/51305586527) / [51305586765](https://github.com/gs-applabs/HELLENIKA/actions/runs/51305586765) | 41ad752 | Historical WPF and internal installer PASS; no stable release. Real corpus, independent scholarly/rights, original intro and current reader/installed/native gates remain; root tree truncated, selected WPF subtrees only. |
| Pagkosmia-Logotechnia-App | ea5d23a | 5 | [51311883954](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/51311883954) / [51311883996](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/51311883996) | b518e93 | Historical WPF PASS, cover review FAIL portrait/backcover source recovery incomplete; 1015 later commits, reader/editorial branches and full corpus need exact evaluation; no stable release. |
| EnfiaPro | d4c9abb | 0 | [51493529392](https://github.com/gs-applabs/EnfiaPro/actions/runs/51493529392) | 3a2c434 | Historical CI PASS; latest combination incorporates stable UI only. Existing analysis/scenarios/dossier; legal primary forms/assessment, map/geometry, document redaction, privacy, accessibility and installed QA remain. |
| Opsis.UI-public | d96d01d (verified provider) | 1 | [52061137700](https://github.com/gs-applabs/gs-applabs/actions/runs/52061137700) | certified consumer baselines | Stable dependency adopted on exact consumer baselines; current provider branch identity/divergence and every shared capability/adapter need evaluation, no final product inference. |
| gs-applabs | main | 1 | — | — | Website/central governance remain independent scope; full release/download/OS evidence and website criteria unassessed. |

#### R4.1 original atomic criteria — historical evidence retained, current audit not completed
Imported directly from authoritative carry-forward blob `f34014460cd7eae485318f8ea9336dca8391553e`. 312 criteria: 303 active, 9 historical-only. At source, 117 verified, 13 implemented, 182 unassessed (including 9 historical). These are **historical ledger states**, not current release/development completion counts. Do not repeat valid unchanged work. Verify each historical scope against current exact release/HEAD and original acceptance; update this same row. Current state U means current three-way criterion reconciliation not complete; retired rows HISTORICAL_ONLY must not generate work. Source notes and original detailed evidence remain in R41-CARRY-FORWARD.json, linked by criterion ID.
 
| Original criterion ID | Owner | Historical state | Exact previous evidence | Current release | Current dev | Current acceptance |
|---|---|---|---|---|---|---|
| GS2-G01.1 — Recover immutable original R3 JSON and Markdown | governance | unassessed | — | U | U | U |
| GS2-G01.2 — Verify SHA256 and all 104 original titles and acceptance requirements | governance | unassessed | — | U | U | U |
| GS2-G01.3 — Compare exact recovered registry to overlay and resolve differences | governance | unassessed | — | U | U | U |
| GS2-G02.1 — Validate canonical repository and owner inventory | governance | unassessed | — | U | U | U |
| GS2-G02.2 — Record one active owner and branch per function | governance | unassessed | — | U | U | U |
| GS2-G02.3 — Check no retired repo write or duplicate engine | governance | unassessed | — | U | U | U |
| GS2-G03.1 — Validate all IDs and dependency edges | governance | verified | [c6080f6](https://github.com/gs-applabs/gs-applabs/commit/c6080f63e1c5eb732e17316d15ded9b876dafac2) | U | U | U |
| GS2-G03.2 — Implement atomic file-scope ownership leases | governance | unassessed | — | U | U | U |
| GS2-G03.3 — Test concurrent claims and stale lease recovery | governance | unassessed | — | U | U | U |
| GS2-G04.1 — Validate exact release source and asset digests | governance | unassessed | — | U | U | U |
| GS2-G04.2 — Extend release contract to active product catalog | governance | unassessed | — | U | U | U |
| GS2-G04.3 — Reject missing or inconsistent manifest in CI | governance | unassessed | — | U | U | U |
| GS2-G05.1 — Produce per-app threat model and SBOM | governance | unassessed | — | U | U | U |
| GS2-G05.2 — Run secrets dependency and private-data audits | governance | unassessed | — | U | U | U |
| GS2-G05.3 — Resolve verified findings with exact CI | governance | unassessed | — | U | U | U |
| GS2-G06.1 — Run clean install upgrade uninstall rollback matrices | governance | unassessed | — | U | U | U |
| GS2-G06.2 — Record exact hash and VM evidence per product | governance | unassessed | — | U | U | U |
| GS2-G06.3 — Record independent physical acceptance or explicit block | governance | unassessed | — | U | U | U |
| GS2-G07.1 — Maintain one release preflight and updater standard | governance | unassessed | — | U | U | U |
| GS2-G07.2 — Exercise interruption rollback and invalid payload rejection | governance | unassessed | — | U | U | U |
| GS2-G07.3 — Verify adoption in each active product | governance | unassessed | — | U | U | U |
| GS2-U01.1 — Inventory common WinForms UI ABI and canonical assembly source | Opsis.UI | verified | [2126ca8](https://github.com/gs-applabs/Opsis.UI-public/commit/2126ca843e6502ae555eb913eaaf10a4f61fe872); [48502087703](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48502087703) | U | U | U |
| GS2-U01.2 — Verify exact shared DLL and host load context | Opsis.UI | verified | [2126ca8](https://github.com/gs-applabs/Opsis.UI-public/commit/2126ca843e6502ae555eb913eaaf10a4f61fe872); [48502087703](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48502087703) | U | U | U |
| GS2-U01.3 — Exercise existing consumer contract regression | Opsis.UI | verified | [2126ca8](https://github.com/gs-applabs/Opsis.UI-public/commit/2126ca843e6502ae555eb913eaaf10a4f61fe872); [48502087703](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48502087703) | U | U | U |
| GS2-U02.1 — Build reproducible public WPF package | Opsis.UI | verified | [e81be63](https://github.com/gs-applabs/Opsis.UI-public/commit/e81be6334710b268892e3c7fde590c3f15224ab4); [49203664335](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49203664335) | U | U | U |
| GS2-U02.2 — Verify DLL identity and package hashes | Opsis.UI | verified | [470bf1f](https://github.com/gs-applabs/Opsis.UI-public/commit/470bf1f0340846deaf16c02b70c9e339d24b5da5); [48530352569](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48530352569) | U | U | U |
| GS2-U02.3 — Complete independent WPF producer acceptance | Opsis.UI | verified | [f281e97](https://github.com/gs-applabs/Opsis.UI-public/commit/f281e9775a1251984ccb18b79e7b8ab95a4a6a42); [48281937436](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48281937436), [48530352569](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48530352569) | U | U | U |
| GS2-U03.1 — Pin GearWin WPF dependency and installed hash | GearWin | implemented | [de3ad64](https://github.com/gs-applabs/GearWin/commit/de3ad64c099738bd3a7656f219c59d7b7da2632c); [49213215909](https://github.com/gs-applabs/GearWin/actions/runs/49213215909) | U | U | U |
| GS2-U03.2 — Pass deferred row detection regression | GearWin | verified | [7751deb](https://github.com/gs-applabs/GearWin/commit/7751deb08bc5a55a8a99f415ea9203d5fddccd82); [48533471626](https://github.com/gs-applabs/GearWin/actions/runs/48533471626) | U | U | U |
| GS2-U03.3 — Run all-language native UI matrix | GearWin | verified | [7751deb](https://github.com/gs-applabs/GearWin/commit/7751deb08bc5a55a8a99f415ea9203d5fddccd82); [48533491744](https://github.com/gs-applabs/GearWin/actions/runs/48533491744) | U | U | U |
| GS2-U04.1 — Pin Kombos WPF dependency and installed hash | Kombos | verified | [360daee](https://github.com/gs-applabs/Kombos/commit/360daee697cb1a5713c94cd63c13c3259d65322e); [48714164806](https://github.com/gs-applabs/Kombos/actions/runs/48714164806), [48714164821](https://github.com/gs-applabs/Kombos/actions/runs/48714164821) | U | U | U |
| GS2-U04.2 — Pass exact WPF consumer build and tests | Kombos | verified | [470bf1f](https://github.com/gs-applabs/Opsis.UI-public/commit/470bf1f0340846deaf16c02b70c9e339d24b5da5); [48530352569](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48530352569) | U | U | U |
| GS2-U04.3 — Certify candidate lifecycle without publication | Kombos | verified | [4486540](https://github.com/gs-applabs/Kombos/commit/4486540033450d39709f193209725f23bf9c7564); [48708795073](https://github.com/gs-applabs/Kombos/actions/runs/48708795073) | U | U | U |
| GS2-U05.1 — Pin ENFIA WPF dependency and deployed hash | EnfiaPro | verified | [4352587](https://github.com/gs-applabs/EnfiaPro/commit/4352587be8731e438fa64321129e491cb9b12de6); [48493611330](https://github.com/gs-applabs/EnfiaPro/actions/runs/48493611330) | U | U | U |
| GS2-U05.2 — Pass exact WPF consumer tests | EnfiaPro | verified | [4352587](https://github.com/gs-applabs/EnfiaPro/commit/4352587be8731e438fa64321129e491cb9b12de6); [48493611330](https://github.com/gs-applabs/EnfiaPro/actions/runs/48493611330) | U | U | U |
| GS2-U05.3 — Certify upgrade and rollback against candidate | EnfiaPro | unassessed | — | U | U | U |
| GS2-U06.1 — Pin PGK WPF dependency and deployed hash | Pagkosmia-Logotechnia-App | verified | [e6fc90c](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/commit/e6fc90c88ae171ccc8e031b5c962b58878bab727); [48486267038](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/48486267038) | U | U | U |
| GS2-U06.2 — Exercise real reader corpus in WPF | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-U06.3 — Verify installer acceptance with permitted corpus | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-U07.1 — Verify one canonical WPF producer and consumer pins | Opsis.UI-public | verified | [470bf1f](https://github.com/gs-applabs/Opsis.UI-public/commit/470bf1f0340846deaf16c02b70c9e339d24b5da5); [48530352569](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48530352569), [49203664335](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49203664335) | U | U | U |
| GS2-U07.2 — Remove redundant producer dependencies | Opsis.UI-public | verified | [5527141](https://github.com/gs-applabs/Opsis.UI-public/commit/55271412f29883642949f5391263da029aaf33c5); [49256433831](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49256433831) | U | U | U |
| GS2-U07.3 — Pass all five consumer integration gates | Opsis.UI-public | verified | [470bf1f](https://github.com/gs-applabs/Opsis.UI-public/commit/470bf1f0340846deaf16c02b70c9e339d24b5da5); [48530352569](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48530352569) | U | U | U |
| GS2-U08.1 — Inventory common UI composition API | Opsis.UI | verified | [2126ca8](https://github.com/gs-applabs/Opsis.UI-public/commit/2126ca843e6502ae555eb913eaaf10a4f61fe872); [48496061206](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48496061206), [48498097388](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48498097388) | U | U | U |
| GS2-U08.2 — Verify versioned ABI and compatibility with existing apps | Opsis.UI | verified | [abe78b8](https://github.com/gs-applabs/Opsis.UI-public/commit/abe78b8b8cf10ca77a983c66d79b8707a7505a4b); [49208114904](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49208114904), [49208114814](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49208114814) | U | U | U |
| GS2-U08.3 — Test reduced-motion and fallback | Opsis.UI | verified | [ced6009](https://github.com/gs-applabs/Opsis.UI-public/commit/ced6009fbeef4070c46f4f3301a0b4c0da94359e); [49201816762](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49201816762), [49201816745](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49201816745) | U | U | U |
| GS2-O01.1 — Inventory Opsis module identities and owners | Opsis | implemented | [365eedb](https://github.com/gs-applabs/Opsis/commit/365eedb13425c9780126cb254bd2628887f9187b); [48502719875](https://github.com/gs-applabs/Opsis/actions/runs/48502719875) | U | U | U |
| GS2-O01.2 — Validate dependency graph and registration invariants | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS2-O01.3 — Exercise module registry on actual host | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS2-O02.1 — Exercise recovery UI and journal on real profile | Opsis | unassessed | — | U | U | U |
| GS2-O02.2 — Inject failed writes and verify rollback | Opsis | verified | [e18db8f](https://github.com/gs-applabs/Opsis/commit/e18db8f4bf89267c0193d03b115fd43404d86059); [48711391416](https://github.com/gs-applabs/Opsis/actions/runs/48711391416) | U | U | U |
| GS2-O02.3 — Verify native registry recovery with approved test profile | Opsis | verified | [e18db8f](https://github.com/gs-applabs/Opsis/commit/e18db8f4bf89267c0193d03b115fd43404d86059); [48711391416](https://github.com/gs-applabs/Opsis/actions/runs/48711391416) | U | U | U |
| GS2-O03.1 — Validate shell feature admission and dependencies | Opsis | unassessed | — | U | U | U |
| GS2-O03.2 — Test compatibility hold and owner isolation | Opsis | unassessed | — | U | U | U |
| GS2-O03.3 — Run native desktop feature acceptance | Opsis | unassessed | — | U | U | U |
| GS2-O04.1 — Audit existing desktop feature controls and wiring | Opsis | unassessed | — | U | U | U |
| GS2-O04.2 — Implement missing confirmed behavior in existing owner | Opsis | implemented | [6a6113a](https://github.com/gs-applabs/Opsis/commit/6a6113a1340df49b1c10fdea0e4f6a23249e1d3b) | U | U | U |
| GS2-O04.3 — Run focused native UI tests | Opsis | unassessed | — | U | U | U |
| GS2-O05.1 — Audit existing appearance controls and settings persistence | Opsis | unassessed | — | U | U | U |
| GS2-O05.2 — Implement missing confirmed behavior without parallel owner | Opsis | implemented | [6a6113a](https://github.com/gs-applabs/Opsis/commit/6a6113a1340df49b1c10fdea0e4f6a23249e1d3b) | U | U | U |
| GS2-O05.3 — Run theme and rollback acceptance | Opsis | unassessed | — | U | U | U |
| GS2-O06.1 — Validate command search and history input | Opsis | implemented | [10071a7](https://github.com/gs-applabs/Opsis/commit/10071a738cf8775907dfc382feee5a9d3f5f5531) | U | U | U |
| GS2-O06.2 — Test command routing and restart persistence | Opsis | unassessed | — | U | U | U |
| GS2-O06.3 — Exercise keyboard navigation and accessibility | Opsis | unassessed | — | U | U | U |
| GS2-O07.1 — Inventory existing desktop layout behavior | Opsis | unassessed | — | U | U | U |
| GS2-O07.2 — Close confirmed feature gaps in existing modules | Opsis | implemented | [98128d4](https://github.com/gs-applabs/Opsis/commit/98128d469078d1de19838230c4abbfb2200d5d50) | U | U | U |
| GS2-O07.3 — Verify mixed DPI multi-monitor behavior | Opsis | unassessed | — | U | U | U |
| GS2-O08.1 — Inventory existing workspace and automation settings | Opsis | unassessed | — | U | U | U |
| GS2-O08.2 — Implement confirmed missing behavior in current engines | Opsis | implemented | [16d7228](https://github.com/gs-applabs/Opsis/commit/16d7228c6e1a921cdead264b885af166387f44c9) | U | U | U |
| GS2-O08.3 — Test session changes and cancellation | Opsis | unassessed | — | U | U | U |
| GS2-O09.1 — Recover exact original scope before coding | Opsis | unassessed | — | U | U | U |
| GS2-O09.2 — Implement only approved behavior in existing owner | Opsis | unassessed | — | U | U | U |
| GS2-O09.3 — Run security and native acceptance | Opsis | unassessed | — | U | U | U |
| GS2-O10.1 — Validate plugin identity ABI and product compatibility | Opsis | verified | [6007432](https://github.com/gs-applabs/Opsis/commit/6007432f31f97f3dfa0b3c6b91e040bc5fbe1bdc); [48502038392](https://github.com/gs-applabs/Opsis/actions/runs/48502038392), [48499849090](https://github.com/gs-applabs/Opsis/actions/runs/48499849090) | U | U | U |
| GS2-O10.2 — Verify shared lifecycle and scoped trust approval | Opsis | verified | [de23a06](https://github.com/gs-applabs/Opsis/commit/de23a066f1c5746f5110bcd5caac38e12845bd5a); [48499849120](https://github.com/gs-applabs/Opsis/actions/runs/48499849120), [48499849090](https://github.com/gs-applabs/Opsis/actions/runs/48499849090) | U | U | U |
| GS2-O10.3 — Pass actual current hosted provider matrix | Opsis | verified | [de23a06](https://github.com/gs-applabs/Opsis/commit/de23a066f1c5746f5110bcd5caac38e12845bd5a); [48499849090](https://github.com/gs-applabs/Opsis/actions/runs/48499849090), [48498804439](https://github.com/gs-applabs/Opsis/actions/runs/48498804439) | U | U | U |
| GS2-O11.1 — Validate weather and media source admission | Opsis | unassessed | — | U | U | U |
| GS2-O11.2 — Test resource bounds and fallback | Opsis | unassessed | — | U | U | U |
| GS2-O11.3 — Run actual weather and wallpaper playback matrix | Opsis | unassessed | — | U | U | U |
| GS2-O12.1 — Recover exact wallpaper/security requirement | Opsis | unassessed | — | U | U | U |
| GS2-O12.2 — Implement missing safety checks in existing wallpaper engine | Opsis | unassessed | — | U | U | U |
| GS2-O12.3 — Run malformed asset and native acceptance | Opsis | unassessed | — | U | U | U |
| GS2-O13.1 — Recover exact wallpaper follow-on requirements | Opsis | unassessed | — | U | U | U |
| GS2-O13.2 — Implement approved scene functions in existing renderer | Opsis | unassessed | — | U | U | U |
| GS2-O13.3 — Verify resource and visual acceptance | Opsis | unassessed | — | U | U | U |
| GS2-O14.1 — Verify exact setup intro asset identity | Opsis | verified | [957c109](https://github.com/gs-applabs/Opsis/commit/957c109d99485d7d2aa5a17b1d73832bb2fe2057); [48556164521](https://github.com/gs-applabs/Opsis/actions/runs/48556164521) | U | U | U |
| GS2-O14.2 — Exercise interactive and silent setup intro behavior | Opsis | unassessed | — | U | U | U |
| GS2-O14.3 — Verify poster fallback and install launch order | Opsis | unassessed | — | U | U | U |
| GS2-O15.1 — Run complete exact 3750 installer matrix | Opsis | verified | [da94eca](https://github.com/gs-applabs/Opsis/commit/da94eca8a0e626ed380a00e68f1c5379930c09b2); [48701355840](https://github.com/gs-applabs/Opsis/actions/runs/48701355840) | U | U | U |
| GS2-O15.2 — Verify recovery and unchanged user settings | Opsis | verified | [da94eca](https://github.com/gs-applabs/Opsis/commit/da94eca8a0e626ed380a00e68f1c5379930c09b2); [48701355840](https://github.com/gs-applabs/Opsis/actions/runs/48701355840) | U | U | U |
| GS2-O15.3 — Complete physical acceptance or record explicit block | Opsis | unassessed | — | U | U | U |
| GS2-M01.1 — Inventory unified player and converter ownership | OpsisMediaSuite | verified | [53605d2](https://github.com/gs-applabs/OpsisMediaSuite/commit/53605d2b5c7cd5fc8f8274284e197ab0f8657377) | U | U | U |
| GS2-M01.2 — Verify single lifecycle and configuration path | OpsisMediaSuite | unassessed | — | U | U | U |
| GS2-M01.3 — Exercise unified startup and shutdown | OpsisMediaSuite | verified | [f11e76a](https://github.com/gs-applabs/OpsisMediaSuite/commit/f11e76af14c76d495a71cd6025c0f2301663200f); [48707950399](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48707950399) | U | U | U |
| GS2-M02.1 — Verify shared media transport contract | OpsisMediaSuite | verified | [53605d2](https://github.com/gs-applabs/OpsisMediaSuite/commit/53605d2b5c7cd5fc8f8274284e197ab0f8657377); [48703499793](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48703499793) | U | U | U |
| GS2-M02.2 — Test host commands and identity checks | OpsisMediaSuite | verified | [08a8eba](https://github.com/gs-applabs/OpsisMediaSuite/commit/08a8eba0b8104d8f5544db9b25ee0a8d53ede329); [48702374180](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48702374180), [48702381707](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48702381707), [48702381709](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48702381709) | U | U | U |
| GS2-M02.3 — Run native SMTC integration | OpsisMediaSuite | verified | [fe9a6d3](https://github.com/gs-applabs/OpsisMediaSuite/commit/fe9a6d3668564194d8c900005fe1c9e735a2e8fd); [48549860756](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48549860756) | U | U | U |
| GS2-M03.1 — Run real FFmpeg conversion fixtures | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380346](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380346) | U | U | U |
| GS2-M03.2 — Verify DSP and native playback behavior | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380541](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380541), [48542380346](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380346), [48542380493](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380493) | U | U | U |
| GS2-M03.3 — Verify physical audio output and device changes | OpsisMediaSuite | unassessed | — | U | U | U |
| GS2-M04.1 — Verify unified Collage A3 document persistence | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380346](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380346) | U | U | U |
| GS2-M04.2 — Test export dimensions and failure recovery | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380346](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380346) | U | U | U |
| GS2-M04.3 — Run real print and creative output acceptance | OpsisMediaSuite | unassessed | — | U | U | U |
| GS2-M05.1 — Audit renderer IPC and navigation privileges | OpsisMediaSuite | implemented | [7a8b965](https://github.com/gs-applabs/OpsisMediaSuite/commit/7a8b9654158eaa76440b39221abcd11a3ed18fb8); [48496009494](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48496009494) | U | U | U |
| GS2-M05.2 — Run dependency and local-path security tests | OpsisMediaSuite | verified | [7a8b965](https://github.com/gs-applabs/OpsisMediaSuite/commit/7a8b9654158eaa76440b39221abcd11a3ed18fb8); [48496009494](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48496009494) | U | U | U |
| GS2-M05.3 — Resolve remaining confirmed security findings | OpsisMediaSuite | verified | [fe9a6d3](https://github.com/gs-applabs/OpsisMediaSuite/commit/fe9a6d3668564194d8c900005fe1c9e735a2e8fd); [48498929825](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48498929825) | U | U | U |
| GS2-M06.1 — Verify RC package and exact installer payload | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380369](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380369), [48542380410](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380410) | U | U | U |
| GS2-M06.2 — Exercise install upgrade uninstall and rollback | OpsisMediaSuite | verified | [fdb2b7b](https://github.com/gs-applabs/OpsisMediaSuite/commit/fdb2b7b7594bd418b8fdf14c96befa5aee5049a2); [48707955473](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48707955473), [48723993933](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48723993933) | U | U | U |
| GS2-M06.3 — Complete physical audio and native release gates | OpsisMediaSuite | unassessed | — | U | U | U |
| GS2-N01.1 — Verify single Crawler integration identity and package contract | OpsisNewsCrawler | verified | [4c40f1d](https://github.com/gs-applabs/OpsisNewsCrawler/commit/4c40f1d7a1503ea2d9ff7962aaca1a9f1df36cf6); [48550075973](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075973), [48550075930](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075930) | U | U | U |
| GS2-N01.2 — Exercise hosted and standalone modes independently | OpsisNewsCrawler | verified | [4c40f1d](https://github.com/gs-applabs/OpsisNewsCrawler/commit/4c40f1d7a1503ea2d9ff7962aaca1a9f1df36cf6); [48550075930](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075930) | U | U | U |
| GS2-N01.3 — Pass exact current provider integration matrix | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N02.1 — Enforce shared provider request budgets across parallel refreshes | OpsisNewsCrawler | verified | [0211aea](https://github.com/gs-applabs/OpsisNewsCrawler/commit/0211aeae97ecd9612c1621e9eff3c84e3c479646); [48493779912](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48493779912), [48493779856](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48493779856) | U | U | U |
| GS2-N02.2 — Track first failure and dormant classification across retries | OpsisNewsCrawler | verified | [0211aea](https://github.com/gs-applabs/OpsisNewsCrawler/commit/0211aeae97ecd9612c1621e9eff3c84e3c479646); [48493779912](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48493779912) | U | U | U |
| GS2-N02.3 — Verify real provider cadence and cancellation matrix | OpsisNewsCrawler | implemented | [c73823d](https://github.com/gs-applabs/OpsisNewsCrawler/commit/c73823dc251ca404d37bce46b9a30f9653066f93); [48498236574](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48498236574), [48498236501](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48498236501) | U | U | U |
| GS2-N03.1 — Verify calendar feed contract and alert lifecycle | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N03.2 — Exercise duplicate alert prevention and settings persistence | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N03.3 — Run actual cross-app feed test | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N04.1 — Recover exact cross-app provider requirements | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N04.2 — Implement approved permission and fallback bridge | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N04.3 — Test host and gateway interoperability | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS2-N05.1 — Verify standalone and integrated installer payloads | OpsisNewsCrawler | verified | [4c40f1d](https://github.com/gs-applabs/OpsisNewsCrawler/commit/4c40f1d7a1503ea2d9ff7962aaca1a9f1df36cf6); [48550075930](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075930) | U | U | U |
| GS2-N05.2 — Test update helper and rollback | OpsisNewsCrawler | verified | [4c40f1d](https://github.com/gs-applabs/OpsisNewsCrawler/commit/4c40f1d7a1503ea2d9ff7962aaca1a9f1df36cf6); [48550075973](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075973), [48550075930](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48550075930) | U | U | U |
| GS2-N05.3 — Pass final packaging gate without publication | OpsisNewsCrawler | verified | [87be169](https://github.com/gs-applabs/OpsisNewsCrawler/commit/87be1695501505f4149d960e84c72e989a141533); [48694892278](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48694892278) | U | U | U |
| GS2-C01.1 — Inventory calendar sources and rights | san-shmera | verified | [8fd5fed](https://github.com/gs-applabs/san-shmera/commit/8fd5fed107e28dde9ddb30da520e926cbb94d06b); [50275021858](https://github.com/gs-applabs/san-shmera/actions/runs/50275021858) | U | U | U |
| GS2-C01.2 — Validate offline source provenance and data safety | san-shmera | unassessed | — | U | U | U |
| GS2-C01.3 — Close confirmed missing rights and coverage | san-shmera | unassessed | — | U | U | U |
| GS2-C02.1 — Verify ICS parse import recurrence and exception handling | san-shmera | verified | [d54255b](https://github.com/gs-applabs/san-shmera/commit/d54255bd5e8fafbc73fce314b16e97b98b406d04); [48495644243](https://github.com/gs-applabs/san-shmera/actions/runs/48495644243) | U | U | U |
| GS2-C02.2 — Exercise export round-trip and personal models | san-shmera | verified | [d54255b](https://github.com/gs-applabs/san-shmera/commit/d54255bd5e8fafbc73fce314b16e97b98b406d04); [48495644243](https://github.com/gs-applabs/san-shmera/actions/runs/48495644243) | U | U | U |
| GS2-C02.3 — Validate canonical feed data | san-shmera | verified | [b34296b](https://github.com/gs-applabs/san-shmera/commit/b34296bbf798bec98cddb85540207994719727a3); [48502458184](https://github.com/gs-applabs/san-shmera/actions/runs/48502458184) | U | U | U |
| GS2-C03.1 — Verify WPF navigation and genealogy integration | san-shmera | verified | [8fd5fed](https://github.com/gs-applabs/san-shmera/commit/8fd5fed107e28dde9ddb30da520e926cbb94d06b); [50275021954](https://github.com/gs-applabs/san-shmera/actions/runs/50275021954) | U | U | U |
| GS2-C03.2 — Exercise all-culture accessibility and theme matrix | san-shmera | unassessed | — | U | U | U |
| GS2-C03.3 — Validate rights and preview resources | san-shmera | unassessed | — | U | U | U |
| GS2-C04.1 — Verify hosted plugin and standalone 2.0 candidate | san-shmera | verified | [4786034](https://github.com/gs-applabs/san-shmera/commit/478603493fde3811668ad9ab3073ea3576fa5a57); [48499131828](https://github.com/gs-applabs/san-shmera/actions/runs/48499131828) | U | U | U |
| GS2-C04.2 — Run exact upgrade and uninstall matrix | san-shmera | verified | [6dc1989](https://github.com/gs-applabs/san-shmera/commit/6dc19891de12fe19d24a9cbece6150eea44fcab3); [48701562607](https://github.com/gs-applabs/san-shmera/actions/runs/48701562607) | U | U | U |
| GS2-C04.3 — Complete production acceptance before promotion | san-shmera | unassessed | — | U | U | U |
| GS2-W01.1 — Audit maintenance privilege and feature admission | GearWin | unassessed | — | U | U | U |
| GS2-W01.2 — Test explicit consent and fail-closed policy | GearWin | verified | [7751deb](https://github.com/gs-applabs/GearWin/commit/7751deb08bc5a55a8a99f415ea9203d5fddccd82); [48533471626](https://github.com/gs-applabs/GearWin/actions/runs/48533471626) | U | U | U |
| GS2-W01.3 — Validate native safety matrix | GearWin | unassessed | — | U | U | U |
| GS2-W02.1 — Verify migration data and application identity | GearWin | verified | [7751deb](https://github.com/gs-applabs/GearWin/commit/7751deb08bc5a55a8a99f415ea9203d5fddccd82); [48533471626](https://github.com/gs-applabs/GearWin/actions/runs/48533471626) | U | U | U |
| GS2-W02.2 — Test actual restore and interrupted migration | GearWin | unassessed | — | U | U | U |
| GS2-W02.3 — Run native clean destination acceptance | GearWin | unassessed | — | U | U | U |
| GS2-W03.1 — Run focused maintenance regression without touching frozen release | GearWin | verified | [bfb5ff6](https://github.com/gs-applabs/GearWin/commit/bfb5ff66a8501ad144a1211f93ac87783e4c55a8); [48499863770](https://github.com/gs-applabs/GearWin/actions/runs/48499863770) | U | U | U |
| GS2-W03.2 — Verify UI localization and status consistency | GearWin | verified | [7152b61](https://github.com/gs-applabs/GearWin/commit/7152b619dcf77a7ef128fafa36e463131d03c3a0); [48494778660](https://github.com/gs-applabs/GearWin/actions/runs/48494778660), [48494778665](https://github.com/gs-applabs/GearWin/actions/runs/48494778665) | U | U | U |
| GS2-W03.3 — Complete confirmed defect queue | GearWin | unassessed | — | U | U | U |
| GS2-W04.1 — Verify exact installer intro and deployed files | GearWin | unassessed | — | U | U | U |
| GS2-W04.2 — Run installation and rollback matrix | GearWin | verified | [7152b61](https://github.com/gs-applabs/GearWin/commit/7152b619dcf77a7ef128fafa36e463131d03c3a0); [48494778572](https://github.com/gs-applabs/GearWin/actions/runs/48494778572) | U | U | U |
| GS2-W04.3 — Complete native final certification | GearWin | unassessed | — | U | U | U |
| GS2-K01.1 — Verify plugin trust and loopback request admission | Kombos | verified | [5fa8412](https://github.com/gs-applabs/Kombos/commit/5fa8412c3887e67094ecf3838c4236bf22c1d708); [48496192799](https://github.com/gs-applabs/Kombos/actions/runs/48496192799), [48496192843](https://github.com/gs-applabs/Kombos/actions/runs/48496192843) | U | U | U |
| GS2-K01.2 — Reject malformed HTTP content and message payloads | Kombos | verified | [aeec17e](https://github.com/gs-applabs/Kombos/commit/aeec17e84030efe46c1ffe0ddb9d80bb85740745); [48494199521](https://github.com/gs-applabs/Kombos/actions/runs/48494199521), [48494199548](https://github.com/gs-applabs/Kombos/actions/runs/48494199548) | U | U | U |
| GS2-K01.3 — Prevent provider error secrets leaking to client or diagnostics | Kombos | verified | [5fa8412](https://github.com/gs-applabs/Kombos/commit/5fa8412c3887e67094ecf3838c4236bf22c1d708); [48496192799](https://github.com/gs-applabs/Kombos/actions/runs/48496192799) | U | U | U |
| GS2-K02.1 — Bound gateway cancellation and listener restart | Kombos | verified | [5fa8412](https://github.com/gs-applabs/Kombos/commit/5fa8412c3887e67094ecf3838c4236bf22c1d708); [48496192799](https://github.com/gs-applabs/Kombos/actions/runs/48496192799) | U | U | U |
| GS2-K02.2 — Prevent duplicate paid fallback after response failure | Kombos | verified | [807482a](https://github.com/gs-applabs/Kombos/commit/807482a259f6de0f48f0797f10397c8900fca2eb); [48499294847](https://github.com/gs-applabs/Kombos/actions/runs/48499294847) | U | U | U |
| GS2-K02.3 — Run cross-app permission and provider fallback tests | Kombos | implemented | [7135b37](https://github.com/gs-applabs/Kombos/commit/7135b37899d0bb0ed8fe89e772138aa36df4271e); [48502609561](https://github.com/gs-applabs/Kombos/actions/runs/48502609561), [48502609298](https://github.com/gs-applabs/Kombos/actions/runs/48502609298) | U | U | U |
| GS2-K03.1 — Verify existing AnywhereBar and shell integration | Kombos | unassessed | — | U | U | U |
| GS2-K03.2 — Exercise optional shell negotiation | Kombos | unassessed | — | U | U | U |
| GS2-K03.3 — Test visibility and fallback under host shutdown | Kombos | unassessed | — | U | U | U |
| GS2-K04.1 — Verify exact WPF installer and update payload | Kombos | verified | [86cd53e](https://github.com/gs-applabs/Kombos/commit/86cd53ecf8c101a5f6cd845d40d953e772048638); [48539838340](https://github.com/gs-applabs/Kombos/actions/runs/48539838340) | U | U | U |
| GS2-K04.2 — Run clean lifecycle and rollback acceptance | Kombos | verified | [2f6d557](https://github.com/gs-applabs/Kombos/commit/2f6d55781bcd04a2a37e4732a0c9622d5589ebfe); [49272081839](https://github.com/gs-applabs/Kombos/actions/runs/49272081839) | U | U | U |
| GS2-K04.3 — Complete physical usability gates | Kombos | unassessed | — | U | U | U |
| GS2-E01.1 — Verify exact WPF runtime and core test baseline | EnfiaPro | verified | [be4da78](https://github.com/gs-applabs/EnfiaPro/commit/be4da78ebd047437120fc6f8e9a5b326c3b5e3f5); [49262900747](https://github.com/gs-applabs/EnfiaPro/actions/runs/49262900747) | U | U | U |
| GS2-E01.2 — Audit supported tax-year rule inputs | EnfiaPro | verified | [aa94da0](https://github.com/gs-applabs/EnfiaPro/commit/aa94da0d090040f3eb5ddcbe9d0e5105f417319a); [50288705274](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705274), [50288705299](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705299) | U | U | U |
| GS2-E01.3 — Separate legal review from software certification | EnfiaPro | verified | [aa94da0](https://github.com/gs-applabs/EnfiaPro/commit/aa94da0d090040f3eb5ddcbe9d0e5105f417319a); [50288705274](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705274), [50288705299](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705299) | U | U | U |
| GS2-E02.1 — Verify official FEK intake and provenance | EnfiaPro | unassessed | — | U | U | U |
| GS2-E02.2 — Exercise missing PDF and gap recovery | EnfiaPro | verified | [86c17c0](https://github.com/gs-applabs/EnfiaPro/commit/86c17c0180c101924315b5d5d09847408fe53b17); [50288705274](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705274), [50288705299](https://github.com/gs-applabs/EnfiaPro/actions/runs/50288705299) | U | U | U |
| GS2-E02.3 — Run automated editorial review queue | EnfiaPro | unassessed | — | U | U | U |
| GS2-E03.1 — Verify calculation and rounding fixtures | EnfiaPro | verified | [569afaa](https://github.com/gs-applabs/EnfiaPro/commit/569afaa4acb112188343921bd0c78fc41d8b40a5); [48701927790](https://github.com/gs-applabs/EnfiaPro/actions/runs/48701927790) | U | U | U |
| GS2-E03.2 — Cross-check rules against official legal source | EnfiaPro | unassessed | — | U | U | U |
| GS2-E03.3 — Record human-reviewed tax-year acceptance | EnfiaPro | unassessed | — | U | U | U |
| GS2-E04.1 — Reject oversized external-link macro and formula E9 workbook inputs | EnfiaPro | verified | [4352587](https://github.com/gs-applabs/EnfiaPro/commit/4352587be8731e438fa64321129e491cb9b12de6); [48493611330](https://github.com/gs-applabs/EnfiaPro/actions/runs/48493611330), [48493611336](https://github.com/gs-applabs/EnfiaPro/actions/runs/48493611336) | U | U | U |
| GS2-E04.2 — Exercise actual E9 import and audit round-trip with valid fixtures | EnfiaPro | verified | [fa2137d](https://github.com/gs-applabs/EnfiaPro/commit/fa2137d03117f63634b3d699703c30746f626364); [48498664117](https://github.com/gs-applabs/EnfiaPro/actions/runs/48498664117), [48498664100](https://github.com/gs-applabs/EnfiaPro/actions/runs/48498664100) | U | U | U |
| GS2-E04.3 — Verify privacy and accessibility in E9 UI | EnfiaPro | verified | [5c3310a](https://github.com/gs-applabs/EnfiaPro/commit/5c3310aea586c3341247d455f585e963bbcc7952); [48501584891](https://github.com/gs-applabs/EnfiaPro/actions/runs/48501584891), [48501584830](https://github.com/gs-applabs/EnfiaPro/actions/runs/48501584830) | U | U | U |
| GS2-E05.1 — Verify all tax rule and E9 prerequisites | EnfiaPro | unassessed | — | U | U | U |
| GS2-E05.2 — Run exact final candidate build and installer | EnfiaPro | unassessed | — | U | U | U |
| GS2-E05.3 — Record legal and release acceptance separately | EnfiaPro | unassessed | — | U | U | U |
| GS2-L01.1 — Inventory canonical works and immutable identifiers | HELLENIKA | unassessed | — | U | U | U |
| GS2-L01.2 — Validate corpus references and deduplicate work | HELLENIKA | unassessed | — | U | U | U |
| GS2-L01.3 — Verify recovered source and editorial inventory | HELLENIKA | unassessed | — | U | U | U |
| GS2-L02.1 — Verify provenance and offline corpus checks | HELLENIKA | unassessed | — | U | U | U |
| GS2-L02.2 — Track passage-level translation and editorial review | HELLENIKA | unassessed | — | U | U | U |
| GS2-L02.3 — Complete independent philological acceptance | HELLENIKA | unassessed | — | U | U | U |
| GS2-L03.1 — Recover real permitted PGK corpus bytes | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L03.2 — Verify exact archive hashes before materialization | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L03.3 — Run public reader against full actual corpus | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L04.1 — Verify translation and illustration integration tools | Pagkosmia-Logotechnia-App | verified | [327f580](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/commit/327f5805fce76cc6701f2c026a81347360cac453); [48713019121](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/48713019121) | U | U | U |
| GS2-L04.2 — Materialize approved art and translated content | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L04.3 — Run editorial review of actual works | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L05.1 — Verify archive admission and tampering rejection | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L05.2 — Recover R376 real permitted archive | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L05.3 — Run complete corpus consistency and reader checks | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L06.1 — Recover original reader scope and verify WPF contract | HELLENIKA | unassessed | — | U | U | U |
| GS2-L06.2 — Implement confirmed reader gaps using existing WPF owner | HELLENIKA | unassessed | — | U | U | U |
| GS2-L06.3 — Run privacy and accessibility acceptance | HELLENIKA | unassessed | — | U | U | U |
| GS2-L07.1 — Verify exact offline reader and installer on actual corpus | HELLENIKA | verified | [7e8a9af](https://github.com/gs-applabs/HELLENIKA/commit/7e8a9afdd9fae963f60111fe83667adc892c4e62); [48494440645](https://github.com/gs-applabs/HELLENIKA/actions/runs/48494440645) | U | U | U |
| GS2-L07.2 — Run current translation and editorial acceptance | HELLENIKA | verified | [655d15b](https://github.com/gs-applabs/HELLENIKA/commit/655d15b4fdd4c37cce36bd04575e3dd259f0bce2); [48555769057](https://github.com/gs-applabs/HELLENIKA/actions/runs/48555769057), [48555769013](https://github.com/gs-applabs/HELLENIKA/actions/runs/48555769013) | U | U | U |
| GS2-L07.3 — Verify final export and production corpus identity | HELLENIKA | verified | [655d15b](https://github.com/gs-applabs/HELLENIKA/commit/655d15b4fdd4c37cce36bd04575e3dd259f0bce2); [48555769057](https://github.com/gs-applabs/HELLENIKA/actions/runs/48555769057), [48555769013](https://github.com/gs-applabs/HELLENIKA/actions/runs/48555769013) | U | U | U |
| GS2-L08.1 — Verify actual corpus translation and illustration gates | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L08.2 — Run exact WPF package and installer | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-L08.3 — Complete release acceptance without duplicate repository | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS2-D01.1 — Verify stable public product catalog and identities | gs-applabs | unassessed | — | U | U | U |
| GS2-D01.2 — Expand verified catalog to approved applications | gs-applabs | unassessed | — | U | U | U |
| GS2-D01.3 — Audit asset and manifest consistency | gs-applabs | unassessed | — | U | U | U |
| GS2-D02.1 — Verify clean public installer lifecycle | gs-applabs | unassessed | — | U | U | U |
| GS2-D02.2 — Test upgrade rollback and tampered package rejection | gs-applabs | unassessed | — | U | U | U |
| GS2-D02.3 — Complete approved distribution matrix | gs-applabs | unassessed | — | U | U | U |
| GS2-A01.1 — Read-only verify retired Appearance ownership | OpsisAppearance | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A01.2 — Record canonical built-in replacement | OpsisAppearance | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A01.3 — No archived repository modifications | OpsisAppearance | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A02.1 — Read-only verify retired media player ownership | OpsisMediaPlayerPro | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A02.2 — Record Media Suite successor | OpsisMediaPlayerPro | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A02.3 — No archived repository modifications | OpsisMediaPlayerPro | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A03.1 — Read-only verify placeholder repository disposition | - | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A03.2 — Record owner decision before any migration | - | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS2-A03.3 — No placeholder repository modifications | - | unassessed | — | HISTORICAL_ONLY | HISTORICAL_ONLY | HISTORICAL_ONLY |
| GS3-G08.1 — Verify Windows PowerShell 5.1 environment preflight | governance | unassessed | — | U | U | U |
| GS3-G08.2 — Test clean machine dependencies and failure diagnostics | governance | unassessed | — | U | U | U |
| GS3-G08.3 — Apply preflight across active apps | governance | unassessed | — | U | U | U |
| GS3-G09.1 — Verify cross-app capability ownership and negotiation | governance | unassessed | — | U | U | U |
| GS3-G09.2 — Run live four-app coexistence and transport | governance | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964103](https://github.com/gs-applabs/Opsis/actions/runs/48493964103) | U | U | U |
| GS3-G09.3 — Complete capability and safety matrix | governance | unassessed | — | U | U | U |
| GS3-O16.1 — Reject duplicate lifecycle owner registration and rollback once | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS3-O16.2 — Verify dependency-ordered start stop and cancellation | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS3-O16.3 — Exercise existing host lifecycle on exact Windows build | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS3-O17.1 — Verify dependency manifest and runtime version admission | Opsis | verified | [f2b30c9](https://github.com/gs-applabs/Opsis/commit/f2b30c95381424a9e81e095a3e02feaf4763c8eb); [48498450752](https://github.com/gs-applabs/Opsis/actions/runs/48498450752) | U | U | U |
| GS3-O17.2 — Test missing and corrupt dependency fallback | Opsis | verified | [9a999e4](https://github.com/gs-applabs/Opsis/commit/9a999e4788bfae9ed6ca35ee31b36eab57eec8ac); [48724225148](https://github.com/gs-applabs/Opsis/actions/runs/48724225148), [48724225130](https://github.com/gs-applabs/Opsis/actions/runs/48724225130), [48724225158](https://github.com/gs-applabs/Opsis/actions/runs/48724225158) | U | U | U |
| GS3-O17.3 — Validate installer and runtime contract match | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS3-O18.1 — Reject malformed resource configuration without releasing safety hold | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202) | U | U | U |
| GS3-O18.2 — Verify fair budgeted batches and resource events | Opsis | unassessed | — | U | U | U |
| GS3-O18.3 — Run exact long-running resource and physical hardware acceptance | Opsis | unassessed | — | U | U | U |
| GS3-O19.1 — Verify existing security compatibility and recovery owner coordination | Opsis | unassessed | — | U | U | U |
| GS3-O19.2 — Inject startup and shutdown failure | Opsis | unassessed | — | U | U | U |
| GS3-O19.3 — Run real Windows update and safe-mode acceptance | Opsis | unassessed | — | U | U | U |
| GS3-O20.1 — Verify shell authority and exact owner handoff | Opsis | unassessed | — | U | U | U |
| GS3-O20.2 — Test Explorer restart and rollback journal | Opsis | unassessed | — | U | U | U |
| GS3-O20.3 — Complete native original-user registry recovery gate | Opsis | unassessed | — | U | U | U |
| GS3-O21.1 — Verify shared updater transaction and compatibility admission | Opsis | verified | [f2b30c9](https://github.com/gs-applabs/Opsis/commit/f2b30c95381424a9e81e095a3e02feaf4763c8eb); [48498450752](https://github.com/gs-applabs/Opsis/actions/runs/48498450752) | U | U | U |
| GS3-O21.2 — Inject package replacement interruption and recovery | Opsis | verified | [f2b30c9](https://github.com/gs-applabs/Opsis/commit/f2b30c95381424a9e81e095a3e02feaf4763c8eb); [48498450752](https://github.com/gs-applabs/Opsis/actions/runs/48498450752) | U | U | U |
| GS3-O21.3 — Run exact update lifecycle acceptance | Opsis | verified | [19ca3ef](https://github.com/gs-applabs/Opsis/commit/19ca3efc95d581fcbc3d9f9f4e8aa2aa5c408a14); [48543940214](https://github.com/gs-applabs/Opsis/actions/runs/48543940214), [48543940255](https://github.com/gs-applabs/Opsis/actions/runs/48543940255) | U | U | U |
| GS3-O22.1 — Verify combined Core and shell platform gates | Opsis | unassessed | — | U | U | U |
| GS3-O22.2 — Run exact clean Windows native integration | Opsis | unassessed | — | U | U | U |
| GS3-O22.3 — Record full release acceptance limitations | Opsis | unassessed | — | U | U | U |
| GS3-U09.1 — Verify canonical composition and glass source | Opsis.UI | verified | [8a8c7cc](https://github.com/gs-applabs/Opsis.UI-public/commit/8a8c7cc1953008e3d5d483307a2fbc4ae65fb843); [48496061206](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48496061206) | U | U | U |
| GS3-U09.2 — Run reduced-motion high-contrast and fallback smoke | Opsis.UI | verified | [08457a7](https://github.com/gs-applabs/Opsis.UI-public/commit/08457a7f24bb011de9e084cc6a1d2af390f17b37); [48498097388](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48498097388) | U | U | U |
| GS3-U09.3 — Complete exact 0.7 package and physical compatibility | Opsis.UI | implemented | [86e34e3](https://github.com/gs-applabs/Opsis.UI-public/commit/86e34e326175d818b8e9de756c2bc2a84fe741b6); [49203664223](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49203664223), [49203664163](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49203664163), [49203664335](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49203664335), [49208114904](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49208114904), [49208114883](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49208114883), [49208114814](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49208114814), [49209847524](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49209847524), [49209847469](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49209847469), [49209847503](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49209847503), [49213011190](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213011190), [49213011297](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213011297), [49213011220](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213011220), [49213215998](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215998), [49213215909](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215909), [49213215915](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215915) | U | U | U |
| GS3-U10.1 — Build and hash single public 0.7 provider | Opsis.UI-public | verified | [d075624](https://github.com/gs-applabs/Opsis.UI-public/commit/d075624cb47569686459fda89041e76fe21461db); [48498097388](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48498097388), [48498804439](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48498804439) | U | U | U |
| GS3-U10.2 — Test consumer compatibility without duplicate UI engine | Opsis.UI-public | verified | [d075624](https://github.com/gs-applabs/Opsis.UI-public/commit/d075624cb47569686459fda89041e76fe21461db); [48498804439](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/48498804439) | U | U | U |
| GS3-U10.3 — Publish only after approved acceptance | Opsis.UI-public | unassessed | — | U | U | U |
| GS3-O23.1 — Verify existing 3750 consumer UI contracts | Opsis | verified | [6007432](https://github.com/gs-applabs/Opsis/commit/6007432f31f97f3dfa0b3c6b91e040bc5fbe1bdc); [48502038392](https://github.com/gs-applabs/Opsis/actions/runs/48502038392) | U | U | U |
| GS3-O23.2 — Integrate certified UI version only after producer gate | Opsis | verified | [6007432](https://github.com/gs-applabs/Opsis/commit/6007432f31f97f3dfa0b3c6b91e040bc5fbe1bdc); [48498804439](https://github.com/gs-applabs/Opsis/actions/runs/48498804439), [48502038392](https://github.com/gs-applabs/Opsis/actions/runs/48502038392) | U | U | U |
| GS3-O23.3 — Run mixed theme and DPI integration | Opsis | unassessed | — | U | U | U |
| GS3-O24.1 — Verify responsive layout and theme controls | Opsis | unassessed | — | U | U | U |
| GS3-O24.2 — Run complete locale DPI and keyboard matrix | Opsis | unassessed | — | U | U | U |
| GS3-O24.3 — Complete physical visual acceptance | Opsis | unassessed | — | U | U | U |
| GS3-O25.1 — Verify plugin navigation and active owner mapping | Opsis | verified | [6007432](https://github.com/gs-applabs/Opsis/commit/6007432f31f97f3dfa0b3c6b91e040bc5fbe1bdc); [48502038392](https://github.com/gs-applabs/Opsis/actions/runs/48502038392) | U | U | U |
| GS3-O25.2 — Exercise install activation and shutdown | Opsis | verified | [a852299](https://github.com/gs-applabs/Opsis/commit/a8522998797d274fae73d6e31bc284f79cc50ea2); [48549860640](https://github.com/gs-applabs/Opsis/actions/runs/48549860640), [48549860756](https://github.com/gs-applabs/Opsis/actions/runs/48549860756) | U | U | U |
| GS3-O25.3 — Run actual host integration with supported SDK | Opsis | verified | [de23a06](https://github.com/gs-applabs/Opsis/commit/de23a066f1c5746f5110bcd5caac38e12845bd5a); [48499849120](https://github.com/gs-applabs/Opsis/actions/runs/48499849120), [48499849090](https://github.com/gs-applabs/Opsis/actions/runs/48499849090) | U | U | U |
| GS3-O26.1 — Verify existing Help and feature navigation | Opsis | unassessed | — | U | U | U |
| GS3-O26.2 — Exercise welcome guide and main UI lifecycle | Opsis | unassessed | — | U | U | U |
| GS3-O26.3 — Run full all-theme all-language UX gate | Opsis | unassessed | — | U | U | U |
| GS3-O27.1 — Verify visualizer and shared native media routing | Opsis | unassessed | — | U | U | U |
| GS3-O27.2 — Test controls across display and device changes | Opsis | unassessed | — | U | U | U |
| GS3-O27.3 — Complete physical audio and visual acceptance | Opsis | unassessed | — | U | U | U |
| GS3-O28.1 — Run actual hosted Crawler and Chronikologio | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964103](https://github.com/gs-applabs/Opsis/actions/runs/48493964103) | U | U | U |
| GS3-O28.2 — Run integrated Media Suite transport and device tests | Opsis | verified | [8d6bc85](https://github.com/gs-applabs/Opsis/commit/8d6bc850d38292efe785aa3480fd5cdad56e6c48); [49259448983](https://github.com/gs-applabs/Opsis/actions/runs/49259448983) | U | U | U |
| GS3-O28.3 — Complete supported suite coexistence acceptance | Opsis | unassessed | — | U | U | U |
| GS3-O29.1 — Verify installer resource identity and exact MP4 asset compile gate | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964202](https://github.com/gs-applabs/Opsis/actions/runs/48493964202), [48493964147](https://github.com/gs-applabs/Opsis/actions/runs/48493964147) | U | U | U |
| GS3-O29.2 — Exercise actual upgrade rollback and installed payload | Opsis | verified | [8939d1a](https://github.com/gs-applabs/Opsis/commit/8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19); [48493964147](https://github.com/gs-applabs/Opsis/actions/runs/48493964147) | U | U | U |
| GS3-O29.3 — Complete distribution acceptance | Opsis | unassessed | — | U | U | U |
| GS3-N06.1 — Recover exact SDK/UI extension requirement | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS3-N06.2 — Integrate Crawler capability using existing host contract | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS3-N06.3 — Verify provider acceptance without parallel engine | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS3-N07.1 — Verify economic calendar and price weather alert rules | OpsisNewsCrawler | verified | [87be169](https://github.com/gs-applabs/OpsisNewsCrawler/commit/87be1695501505f4149d960e84c72e989a141533); [48694892228](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/48694892228) | U | U | U |
| GS3-N07.2 — Exercise retry cadence and resource limits | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS3-N07.3 — Validate live provider coverage | OpsisNewsCrawler | unassessed | — | U | U | U |
| GS3-M07.1 — Verify media transport under shared host contract | OpsisMediaSuite | unassessed | — | U | U | U |
| GS3-M07.2 — Integrate certified 0.7 extension when available | OpsisMediaSuite | unassessed | — | U | U | U |
| GS3-M07.3 — Test suite coexistence and fallback | OpsisMediaSuite | implemented | [fe9a6d3](https://github.com/gs-applabs/OpsisMediaSuite/commit/fe9a6d3668564194d8c900005fe1c9e735a2e8fd); [48549860756](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48549860756), [48701355791](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48701355791) | U | U | U |
| GS3-M08.1 — Verify real native playback and frame advancement | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380493](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380493) | U | U | U |
| GS3-M08.2 — Verify strict physical audio output evidence | OpsisMediaSuite | unassessed | — | U | U | U |
| GS3-M08.3 — Run creative and codec regression matrix | OpsisMediaSuite | verified | [355e057](https://github.com/gs-applabs/OpsisMediaSuite/commit/355e057096b2f60bee66dbd58d00b0180e5d2c8c); [48542380346](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380346), [48542380321](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380321), [48542380408](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/48542380408) | U | U | U |
| GS3-C05.1 — Recover exact calendar host extension requirement | san-shmera | unassessed | — | U | U | U |
| GS3-C05.2 — Implement approved capability in existing plugin | san-shmera | unassessed | — | U | U | U |
| GS3-C05.3 — Run actual host coexistence acceptance | san-shmera | verified | [0584db8](https://github.com/gs-applabs/san-shmera/commit/0584db85ec8bac5d5269202dcabb6417adc8524e); [49259448983](https://github.com/gs-applabs/san-shmera/actions/runs/49259448983), [49259328877](https://github.com/gs-applabs/san-shmera/actions/runs/49259328877), [49259328852](https://github.com/gs-applabs/san-shmera/actions/runs/49259328852), [49259328856](https://github.com/gs-applabs/san-shmera/actions/runs/49259328856) | U | U | U |
| GS3-C06.1 — Verify private GEDCOM graph and offline preservation | san-shmera | verified | [d54255b](https://github.com/gs-applabs/san-shmera/commit/d54255bd5e8fafbc73fce314b16e97b98b406d04); [48495644243](https://github.com/gs-applabs/san-shmera/actions/runs/48495644243) | U | U | U |
| GS3-C06.2 — Validate atlas and rights records | san-shmera | unassessed | — | U | U | U |
| GS3-C06.3 — Test import and export with consent and privacy | san-shmera | implemented | [4786034](https://github.com/gs-applabs/san-shmera/commit/478603493fde3811668ad9ab3073ea3576fa5a57); [48499131828](https://github.com/gs-applabs/san-shmera/actions/runs/48499131828) | U | U | U |
| GS3-W05.1 — Verify recovery transaction fixtures | GearWin | verified | [7751deb](https://github.com/gs-applabs/GearWin/commit/7751deb08bc5a55a8a99f415ea9203d5fddccd82); [48533491564](https://github.com/gs-applabs/GearWin/actions/runs/48533491564) | U | U | U |
| GS3-W05.2 — Exercise interruption and privilege failure on native VM | GearWin | unassessed | — | U | U | U |
| GS3-W05.3 — Complete physical recovery acceptance | GearWin | unassessed | — | U | U | U |
| GS3-K05.1 — Recover exact gateway follow-on requirement | Kombos | unassessed | — | U | U | U |
| GS3-K05.2 — Implement approved permission fallback in existing gateway | Kombos | unassessed | — | U | U | U |
| GS3-K05.3 — Verify cross-app acceptance | Kombos | unassessed | — | U | U | U |
| GS3-E06.1 — Verify rules update digest manifest and size | EnfiaPro | verified | [4e4a36e](https://github.com/gs-applabs/EnfiaPro/commit/4e4a36eccb332c49bbb43a6b4c2eda0e622cca74); [48708799592](https://github.com/gs-applabs/EnfiaPro/actions/runs/48708799592) | U | U | U |
| GS3-E06.2 — Test corruption and redirect rejection without replacement | EnfiaPro | verified | [4e4a36e](https://github.com/gs-applabs/EnfiaPro/commit/4e4a36eccb332c49bbb43a6b4c2eda0e622cca74); [48708799592](https://github.com/gs-applabs/EnfiaPro/actions/runs/48708799592) | U | U | U |
| GS3-E06.3 — Complete editorial and legal review workflow | EnfiaPro | unassessed | — | U | U | U |
| GS3-E07.1 — Recover exact final E9 calculation extension requirement | EnfiaPro | unassessed | — | U | U | U |
| GS3-E07.2 — Implement only legally validated rules and UI | EnfiaPro | unassessed | — | U | U | U |
| GS3-E07.3 — Run reviewed tax-year and accessibility acceptance | EnfiaPro | unassessed | — | U | U | U |
| GS3-L09.1 — Inventory staged reviewed sections and exact refs | HELLENIKA | unassessed | — | U | U | U |
| GS3-L09.2 — Verify independent philological review per section | HELLENIKA | unassessed | — | U | U | U |
| GS3-L09.3 — Integrate only approved translations | HELLENIKA | unassessed | — | U | U | U |
| GS3-L10.1 — Protect reader profile against stale overwrites and oversized input | HELLENIKA | verified | [7e8a9af](https://github.com/gs-applabs/HELLENIKA/commit/7e8a9afdd9fae963f60111fe83667adc892c4e62); [48494440680](https://github.com/gs-applabs/HELLENIKA/actions/runs/48494440680) | U | U | U |
| GS3-L10.2 — Verify current reader print and export behavior | HELLENIKA | verified | [7e8a9af](https://github.com/gs-applabs/HELLENIKA/commit/7e8a9afdd9fae963f60111fe83667adc892c4e62); [48494440680](https://github.com/gs-applabs/HELLENIKA/actions/runs/48494440680) | U | U | U |
| GS3-L10.3 — Run exact production corpus accessibility acceptance | HELLENIKA | unassessed | — | U | U | U |
| GS3-L11.1 — Recover exact illustration and translation follow-on scope | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS3-L11.2 — Implement approved art and editorial integration | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS3-L11.3 — Verify real materialized corpus | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS3-L12.1 — Verify public WPF reader and editorial regression | Pagkosmia-Logotechnia-App | verified | [980742d](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/commit/980742d0a2a22b3cdbb1e303ee23bb90ec8808fe); [48495828542](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/48495828542) | U | U | U |
| GS3-L12.2 — Run actual permitted full corpus | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS3-L12.3 — Verify production package and export identity | Pagkosmia-Logotechnia-App | unassessed | — | U | U | U |
| GS3-D03.1 — Recover exact distribution extension requirement | gs-applabs | unassessed | — | U | U | U |
| GS3-D03.2 — Implement approved release manifest and updater policy | gs-applabs | unassessed | — | U | U | U |
| GS3-D03.3 — Verify final cross-app distribution acceptance | gs-applabs | unassessed | — | U | U | U |

#### Reader requirements — original 20 records and 38 applicable app-specific gates
Each applicable app gets its own current criterion row; no combined reader pass. Historical status comes from carry-forward. Remaining wording is the prior ledger residual, which may have changed; current evidence must supersede it rather than redo it.
| Requirement | Application | Historical status | Current release | Current dev | Current acceptance | Prior recorded residual (verify against HEAD) |
|---|---|---|---|---|---|---|
| R41-LIB-01 — Baseline audit, branch isolation, Opsis.UI compatibility | HELLENIKA | partial | NR | U | U | Obtain independently verified WPF 0.7.0 provider DLL and artifact, run exact consumer acceptance, then approve and update all production pins together; latest CI and upstream reconciliation pending. Existing 0.6.1 production pin unchanged. |
| R41-LIB-01 — Baseline audit, branch isolation, Opsis.UI compatibility | PGK | partial | NR | U | U | Obtain independently verified WPF 0.7.0 provider DLL and artifact, run exact consumer acceptance, then approve and update all production pins together; latest CI and upstream reconciliation pending. Existing 0.6.1 production pin unchanged. |
| R41-LIB-02 — Application logos, ICO sizes and branding | HELLENIKA | partial | NR | U | U | aesthetic acceptance and Windows rendering |
| R41-LIB-02 — Application logos, ICO sizes and branding | PGK | partial | NR | U | U | aesthetic acceptance and Windows rendering |
| R41-LIB-03 — Vector icons, commands, buttons, focus and control states | HELLENIKA | partial | NR | U | U | Windows runtime and review of remaining specialized dialog controls |
| R41-LIB-03 — Vector icons, commands, buttons, focus and control states | PGK | partial | NR | U | U | Windows runtime and review of remaining specialized dialog controls |
| R41-LIB-04 — Themes, palettes, typography and reader-specific appearance | HELLENIKA | partial | NR | U | U | Windows theme smoke and visual acceptance |
| R41-LIB-04 — Themes, palettes, typography and reader-specific appearance | PGK | partial | NR | U | U | Windows theme smoke and visual acceptance |
| R41-LIB-05 — Main window and navigation, DPI and responsive layouts | HELLENIKA | partial | NR | U | U | Windows smoke result, actual DPI/size screenshot and real-data layout acceptance; Native confirmation of unchanged 150px reader height and visual acceptance. |
| R41-LIB-05 — Main window and navigation, DPI and responsive layouts | PGK | partial | NR | U | U | Windows smoke result, actual DPI/size screenshot and real-data layout acceptance; Native confirmation of unchanged 150px reader height and visual acceptance. |
| R41-LIB-06 — Home, reading resume and editorial features | HELLENIKA | partial | NR | U | U | Real-profile startup and visual acceptance |
| R41-LIB-06 — Home, reading resume and editorial features | PGK | partial | NR | U | U | Real-profile startup and visual acceptance |
| R41-LIB-07 — Library, covers, filters and virtualization | HELLENIKA | partial | NR | U | U | Real corpus visual/virtualization measurement |
| R41-LIB-07 — Library, covers, filters and virtualization | PGK | partial | NR | U | U | Real corpus visual/virtualization measurement |
| R41-LIB-08 — Author and work detail pages | HELLENIKA | partial | NR | U | U | Real corpus author/series page acceptance |
| R41-LIB-08 — Author and work detail pages | PGK | partial | NR | U | U | Real corpus author/series page acceptance |
| R41-LIB-09 — Reader engine, pagination, focus, progress and settings | HELLENIKA | partial | NR | U | U | Actual Windows execution; resume/pagination and focus acceptance; Native verification and real corpus acceptance. |
| R41-LIB-09 — Reader engine, pagination, focus, progress and settings | PGK | partial | NR | U | U | Actual Windows execution; resume/pagination and focus acceptance; Native verification and real corpus acceptance. |
| R41-LIB-10 — Aligned parallel/trilingual reading, preserve existing modes | HELLENIKA | partial | NR | U | U | Native test execution and visual acceptance; no multi-DPI certification; Native paired/triple layout verification. |
| R41-LIB-10 — Aligned parallel/trilingual reading, preserve existing modes | PGK | partial | NR | U | U | Native test execution and visual acceptance; no multi-DPI certification; Native paired/triple layout verification. |
| R41-LIB-11 — Search, indexing, ranking and polytonic normalization | HELLENIKA | partial | NR | U | U | Native CI, real-corpus latency/relevance and completeness; HELLENIKA ordinary substring scan; Native CI and real corpus relevance/latency. |
| R41-LIB-11 — Search, indexing, ranking and polytonic normalization | PGK | partial | NR | U | U | Native CI, real-corpus latency/relevance and completeness; HELLENIKA ordinary substring scan; Native CI and real corpus relevance/latency. |
| R41-LIB-12 — Notes, highlights, bookmarks, collections, stable IDs and backup | HELLENIKA | partial | NR | U | U | Native recovery and audit tests; manual reconciliation of ambiguous identifiers; no automatic reassignment |
| R41-LIB-12 — Notes, highlights, bookmarks, collections, stable IDs and backup | PGK | partial | NR | U | U | Native recovery and audit tests; manual reconciliation of ambiguous identifiers; no automatic reassignment |
| R41-LIB-13 — HELLENIKA reader-focused philology, glossary, concordance and passage citations | HELLENIKA | partial | NR | U | U | Reader-focused native acceptance only for this task; original PDF payload migration and LSJ runtime validation now belong to Chronikologio, not R4.1 reader feature implementation. Original PDF resources retained pending safe migration. |
| R41-LIB-14 — PGK literary movements, series and reading journal | PGK | partial | NR | U | U | Retrieve actual R260 binary bytes using authorized workstation or working private Actions runner; actual R80 catalogue now fully inventoried (120 entries) and three older metadata members recovered with exact SHA-256; R260 generated index and inventory hashes differ. Reconcile R260/R376 and work-level source classifications. Native acceptance remains. Actions failed twice before available step records; no further blind rerun. |
| R41-LIB-15 — Atlases and timelines, preserve existing chronology | HELLENIKA | partial | NR | U | U | HELLENIKA reader scope unchanged. PGK validate bibliography and publication chronology on real catalogue; Chronikologio owns modern literary layer source review and native atlas acceptance. |
| R41-LIB-15 — Atlases and timelines, preserve existing chronology | PGK | partial | NR | U | U | HELLENIKA reader scope unchanged. PGK validate bibliography and publication chronology on real catalogue; Chronikologio owns modern literary layer source review and native atlas acceptance. |
| R41-LIB-16 — A5 preview and export formats, preserve editorial contracts | HELLENIKA | partial | NR | U | U | Native navigation, real-book export/print and visual acceptance |
| R41-LIB-16 — A5 preview and export formats, preserve editorial contracts | PGK | partial | NR | U | U | Native navigation, real-book export/print and visual acceptance |
| R41-LIB-17 — Performance, caches, corpus validation and incremental updates | HELLENIKA | partial | NR | U | U | Real-corpus performance and incremental update measurements; Native CI and real corpus performance measurement. |
| R41-LIB-17 — Performance, caches, corpus validation and incremental updates | PGK | partial | NR | U | U | Real-corpus performance and incremental update measurements; Native CI and real corpus performance measurement. |
| R41-LIB-18 — Accessibility, keyboard, contrast, speech | HELLENIKA | partial | NR | U | U | Full keyboard, speech, screen reader and contrast review |
| R41-LIB-18 — Accessibility, keyboard, contrast, speech | PGK | partial | NR | U | U | Full keyboard, speech, screen reader and contrast review |
| R41-LIB-19 — Installer, intro, updater, isolated preview profile and release identity | HELLENIKA | partial | NR | U | U | Actual render artifact and full playback visual review, PGK opening HELLENIKA icon tracking, authentic HELLENIKA source recovery, app-specific splash approval and install/rollback/intro tests. Original masters and pins unchanged. PGK: complete actual corpus rights review (original editions, translations, images, exports, attribution and territorial scope), approved exact distribution ledger and authorized release channel. |
| R41-LIB-19 — Installer, intro, updater, isolated preview profile and release identity | PGK | partial | NR | U | U | Actual render artifact and full playback visual review, PGK opening HELLENIKA icon tracking, authentic HELLENIKA source recovery, app-specific splash approval and install/rollback/intro tests. Original masters and pins unchanged. PGK: complete actual corpus rights review (original editions, translations, images, exports, attribution and territorial scope), approved exact distribution ledger and authorized release channel. |
| R41-LIB-20 — Final integration, Windows QA, real-corpus acceptance and release gates | HELLENIKA | partial | NR | U | U | Functional metadata coverage and remaining specialist control review; final Windows and real corpus acceptance, no release authorization. |
| R41-LIB-20 — Final integration, Windows QA, real-corpus acceptance and release gates | PGK | partial | NR | U | U | Functional metadata coverage and remaining specialist control review; final Windows and real corpus acceptance, no release authorization. |

Gate remains ACTIVE: no global readiness ranking or completion percentage until all applicable current criteria have been assessed. Historic CI failures above are not automatically current defects. New source evidence is recorded in canonical rows; exact execution is distinct. The latest master and TASKS remain normative; no new workstreams or roadmap counts created by the audit.
