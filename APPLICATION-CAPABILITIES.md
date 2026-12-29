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
