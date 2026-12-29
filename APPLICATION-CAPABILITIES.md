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
| Opsis.UI-public | CORE-04 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-05 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | CORE-06 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | OPS-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | OPS-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | OPS-03 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | OPS-04 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | GW-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | GW-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | GW-03 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | GW-04 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Kombos | KOM-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Kombos | KOM-02 | R5.0 original | U | U | U | HEAD 31ec9ec commit message cites unified cited retrieval/project-file admission; inspect actual code and compare all original criteria. |
| Kombos | KOM-03 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisNewsCrawler | NEWS-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisNewsCrawler | NEWS-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisNewsCrawler | NEWS-03 | R5.0 original | U | U | U | HEAD ff9d428 commit message cites fresh near-move observations; inspect actual code and compare all original criteria. |
| san-shmera | CHR-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| san-shmera | CHR-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| san-shmera | CHR-03 | R5.0 original | U | U | U | HEAD f039a30 commit message cites private GEDCOM leaf editing; inspect actual code and compare all original criteria. |
| EnfiaPro | ENF-01 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/Analysis.cs TaxReconciliation uses existing EnfiaCalculator, old/current data and rule-effect reconciliation, uncertainty fields; release-to-dev criterion audit and actual assessment/legal acceptance remain. See docs/R5-COVERAGE-ENFIA.md at d4c9abb. |
| EnfiaPro | ENF-02 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/ProjectFile.cs Scenario and AuditEntry, Analysis.cs comparison; documented missing map/geometry comparison and full original criterion validation. No filing. |
| EnfiaPro | ENF-03 | R5.0 original | U | IMPLEMENTED_PARTIAL | U | R5 Services/Dossier.cs EvidenceLink/EvidencePack and ProjectFile.cs client storage; existing bulk review and encryption reported in local coverage. Full source/fixture, privacy/security and legal gates pending, not new implementation from scratch. |
| HELLENIKA | HEL-01 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | HEL-02 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | HEL-03 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | PGK-01 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | PGK-02 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | PGK-03 | R5.0 original | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | WEB-01 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | WEB-02 | R5.0 original | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-01 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-02 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-03 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-04 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-05 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-06 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-07 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-08 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | UX-09 | R5.0 UX | U | U | U | Stable UI scoped run 52061137700 passed exact Media Suite baseline; full UX-09, later HEAD, physical and all modes not established. |
| OpsisMediaSuite | UX-10 | R5.0 UX | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis.UI-public | R45-UI-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | R45-OPS-02 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Opsis | R45-OPS-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| GearWin | R45-GW-05 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| OpsisMediaSuite | R45-MED-05 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-HEL-04 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-WEB-02 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-GOV-01 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| gs-applabs | R45-GOV-04 | R4.5 standalone | U | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-LIT-01 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| HELLENIKA | R45-LIT-02 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | R45-LIT-03 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
| Pagkosmia-Logotechnia-App | R45-LIT-04 | R4.5 standalone | NR | U | U | Evaluate original criteria against both exact refs; record only missing delta. |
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
**Selected first: OPSIS Media Suite**, provisionally on the strongest observed release-gate evidence, not a fully audited global readiness percentage. Canonical lane `chatgpt/r41-media-source-closure` at `0cbb888bc1bf30cd4860d637287192d7614c8171`; last published v3.1.1. Native acceptance [51910311864](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51910311864) at 338c85f completed PASS: full unit/security/locale/real FFmpeg suite, three isolated restarts, actual Electron renderer, real print comparison and workspace/visualizer captures. Installer lifecycle/security [51489187348](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/51489187348) at ad5220d completed PASS: actual install/upgrade/removal and RC security checks. Current HEAD is five commits ahead of 338c85f, 13 changed paths, including shared UI adoption and existing notification and converter improvements; do not extend prior PASS to this HEAD. Verify remaining UX/R41/content/visual obligations, exact recent source deltas, physical/long-soak and final installer gates before publication. No new CI or release opened.
 
Other observed lanes, not a definitive ranking: Crawler serial 52099497930 FAIL at 8eea875; Chronikologio 52136625758 FAIL at 192d145; Kombos 52161400223 FAIL at cfa28e0 (published 5.0.0 remains protected); Spectrum 50595841055 design evidence FAIL at 0481696; GearWin 51909410093 focused PASS at abb6220 with unresolved parallel-lane/roadmap work; ENFIA 51493529392 PASS at 3a2c434 but newer pin combination untested and legal/geometry/privacy/visual criteria remain; HELLENIKA 51305586527 and installer 51305586765 PASS at 41ad752 but corpus/final acceptance open; PGK 51311883954 WPF PASS and 51311883996 cover review FAIL at b518e93, corpus/editorial gates open. These are historical scoped runs, not verdicts on newer HEADs. Refresh selection when verified residual scope changes; no other product development unless blocked or explicitly instructed.
