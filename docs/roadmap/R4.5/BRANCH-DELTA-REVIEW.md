# R4.5 — Branch-aware proposal reconciliation (2026-12-17)

**Inactive planning only.** Reviewed every one of the 55 previous proposals. 51 candidate/gate records retained, 4 standalone proposals retired/merged. Candidate means conditional new delta, not proven absence or approved development. No R4.1 obligation shifted. No implementation or certification credit. Existing code snippets establish presence, not final completeness or runtime correctness.

## Live inventory
GitHub branches endpoint paginated through final short page for 16 visible repositories: GearWin 67, Kombos 13, OpsisMediaSuite 69, Opsis 161, OpsisNewsCrawler 76, EnfiaPro 5, san-shmera 62, gs-applabs 3, HELLENIKA 12, Pagkosmia-Logotechnia 11, Pagkosmia-Logotechnia-App 12, Opsis.UI-public 18, OpsisAppearance 2, OpsisMediaPlayerPro 1, Opsis.UI 28, educational '-' 1; total 541. Branch heads observed during live audit; parallel work may advance them. Archived repos read-only; private PGK recovery only. SoftOne and MotionDesk still unlocated. R4.1 TASKS.json at central main b6334e2 / blob 9483ab2e42827e873b1ff3f3dfd0d833977b5e92 contains 103 workstreams, 40 implementation + 6 acceptance passes, and explicitly incomplete branch reconciliation. No assumption that its current source completion is measured.

## Exact trees retrieved (22, one truncated)
| Repository | Branch | Exact head | Entries | Complete |
|---|---|---|---:|---|
| GearWin | master | [09a8366](https://github.com/gs-applabs/GearWin/tree/09a8366c0b982d70726f47b249850c9f21d9ef74) | 715 | Yes |
| GearWin | claude/gearwin-7.5-sync01 | [c202a0d](https://github.com/gs-applabs/GearWin/tree/c202a0d58af2ef8000e0354f307c0923a30445f4) | 836 | Yes |
| GearWin | integration/gearwin-7.3-visual-performance | [4fa1673](https://github.com/gs-applabs/GearWin/tree/4fa1673c478f3e81a7c6fcfd5f2941a1555efeac) | 737 | Yes |
| Opsis | develop/3.6.0.3800 | [20d7d6a](https://github.com/gs-applabs/Opsis/tree/20d7d6a3fdcbb8eccb49db5da1727437a2ef33d1) | 1148 | Yes |
| Opsis | claude/3800-r4-nonvisual | [4498083](https://github.com/gs-applabs/Opsis/tree/449808396c60bca78ca2c08abddc6fa018bc7d0c) | 1131 | Yes |
| Opsis | main | [6f318dd](https://github.com/gs-applabs/Opsis/tree/6f318ddd236e61659e25c85bdfc408225a2bab78) | 714 | Yes |
| OpsisMediaSuite | chatgpt/r4-visual-closure | [04053b4](https://github.com/gs-applabs/OpsisMediaSuite/tree/04053b4685f27fdbbec587513080a2ca58559506) | 393 | Yes |
| OpsisMediaSuite | master | [4d0ef32](https://github.com/gs-applabs/OpsisMediaSuite/tree/4d0ef3233e3dd13d379835fbe7ee3424c3bdb875) | 241 | Yes |
| Kombos | claude/r4-kombos | [05e6616](https://github.com/gs-applabs/Kombos/tree/05e6616daea85bf5dda17f63528f13e5f9b4c4a3) | 259 | Yes |
| Kombos | master | [9b0db2a](https://github.com/gs-applabs/Kombos/tree/9b0db2a2a4ad6124ee47e43a727e8484725568c0) | 258 | Yes |
| OpsisNewsCrawler | feat/r4-sync01-nonvisual | [2119170](https://github.com/gs-applabs/OpsisNewsCrawler/tree/2119170739ea392196003b1b9bbec6cf19877e4c) | 603 | Yes |
| OpsisNewsCrawler | main | [9793706](https://github.com/gs-applabs/OpsisNewsCrawler/tree/979370679c0844510e5734041237ba16dd1c7f7e) | 600 | Yes |
| san-shmera | feat/r4-calendar-nonvisual | [b2bad60](https://github.com/gs-applabs/san-shmera/tree/b2bad60173baada2065bcb06a6e8c84c42fc8a7b) | 5505 | Yes |
| san-shmera | main | [0477c9e](https://github.com/gs-applabs/san-shmera/tree/0477c9efc3f50e73966f715d2289bfb5cbbac97e) | 5503 | Yes |
| EnfiaPro | main | [65a8c62](https://github.com/gs-applabs/EnfiaPro/tree/65a8c628805f065a68fc02cc71b0082b9f277d6f) | 371 | Yes |
| Opsis.UI-public | chatgpt/cinematic-code-first-r135 | [06507df](https://github.com/gs-applabs/Opsis.UI-public/tree/06507df645fd2eaabb196c9421a6b39317afd042) | 596 | Yes |
| Opsis.UI-public | integration/r3-one-public-ui | [0d8b077](https://github.com/gs-applabs/Opsis.UI-public/tree/0d8b077a347b5f3ef2e53f4a1c97de925e229646) | 527 | Yes |
| gs-applabs | main | [b6334e2](https://github.com/gs-applabs/gs-applabs/tree/b6334e2a2390183d10a24cdc0ef0be7366774323) | 340 | Yes |
| HELLENIKA | main | [0df1fc1](https://github.com/gs-applabs/HELLENIKA/tree/0df1fc10e89c525b3cdd3363bb43fea1860b8865) | 58556 | No (truncated; targeted directories read) |
| Pagkosmia-Logotechnia-App | main | [0610be1](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/tree/0610be1909dd153d62911c41c3f7b51ebe487e3d) | 3535 | Yes |
| Pagkosmia-Logotechnia-App | integration/full-public-corpus | [d0cf82c](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/tree/d0cf82caef66f7384bbe0b7aa48803c9005bcdee) | 709 | Yes |
| Pagkosmia-Logotechnia | corpus/r376-813-recovered-9c7778a | [10ec1da](https://github.com/gs-applabs/Pagkosmia-Logotechnia/tree/10ec1daa0b06fc3b08f506763b4a720937b7fa04) | 938 | Yes |

## All 55 decisions
Evidence strings distinguish inspected source blobs (short SHA), tree path presence, and R4.1 planning scope. They do not prove an unobserved feature is absent. Full relevant source and PR comparison remains mandatory at activation. The 4 retired IDs stay in historical registry for traceability. 51 retained candidates include 2 mandatory gates, not 51 confirmed missing features.

### R45-UI-01 — delta
Previous: Adaptive density & typography. Evidence: Opsis.UI design/opsis-ui6-tokens.json; src/Opsis.UI/Tokens.cs; R4.1 passes 6/24.
Decision: User-selectable cross-framework density only if missing. Add persisted per-user density and independent reading text scaling on existing tokens; compare current WPF/WinForms/CSS values and eliminate parity work already owed by R4.1.
Acceptance: Actual three-framework layout and keyboard validation at 100–200% DPI; no second token system.

### R45-UI-02 — covered_r41
Previous: Motion language. Evidence: Opsis.UI src/Opsis.UI/Motion.cs (1c17c7c); R4.1 passes 6/24.
Decision: Existing shared motion. Retire standalone proposal: existing shared timer and reduced-motion behavior; any missing shared motion parity belongs to R4.1.
Acceptance: No R4.5 credit; reference existing motion owner and R4.1 criteria.

### R45-UI-03 — delta
Previous: Cinematic Director. Evidence: Opsis.UI-public tools/cinematic-engine/batch.py (dc59b07); scenes.py (d8eb616); R4.1 passes 17–19.
Decision: Production authoring on existing renderer. Only operator-facing editable timeline, reusable non-destructive scene variants, shot review and batch orchestration beyond existing recipe/batch/renderer, if not already present. Existing required renderer/render targets remain R4.1.
Acceptance: One actual scene rendered with pinned recipe, edit/replay and visual loop review; existing production code reused; no paid dependency or claim of GPU access.

### R45-UI-04 — conditional_delta
Previous: Accessible design playground. Evidence: Opsis.UI controls, tokens and R4.1 0.7 producer gates; existing gallery not exhaustively examined.
Decision: Developer accessibility inspector. Only interactive cross-framework inspection/export of semantic states and contrast diagnostics beyond existing samples/QA.
Acceptance: Real catalog coverage and repeatable contrast/state export; no duplicate test harness.

### R45-OPS-01 — delta
Previous: Contextual workspaces. Evidence: Opsis WorkspaceProfileService.cs (3296600), VirtualWorkspaces.cs, MonitorTopologyService.cs, ProfileMonitorMappingDialog.cs.
Decision: Context rules and workspace transition simulation. Extend existing profile transaction: explainable opt-in rules, dry-run topology map and portable monitor remapping across changed hardware if absent. Absorbs OPS-05.
Acceptance: Rules are deterministic, show differences, never switch shell without consent; 1/2/3-monitor restore and rollback using existing owner.

### R45-OPS-02 — delta
Previous: Explorer research workspace. Evidence: Opsis ExplorerSessionStore.cs (6742fef), OpsisExplorerStudioForm.cs, ExplorerViewProfiles.cs.
Decision: Virtual research collections. Existing saved sessions, library import/export and folders are not new. Add metadata-only tags, virtual file collections and saved content queries, only after inspecting native Explorer search integration.
Acceptance: No file mutation; indexed queries and tags survive restart; validate performance and removable drives.

### R45-OPS-03 — content_delta
Previous: Living Worlds gallery. Evidence: Opsis WallpaperGalleryCatalog.cs, WeatherSceneComposer.cs; Cinematic scenes.py; R4.1 gallery/visual passes 16/19.
Decision: 24 demonstrably new finished scenes. Inventory existing standard/weather/add-on/seasonal/astronomy and all source variants; 24 new distinct scenes after removing overlap, not remaking Red Canyon/Winter Pines/Firefly or other R4.1 obligations.
Acceptance: 24 distinct rights-cleared original gallery entries with native static UHD, actual motion video under approved quality contract, provenance and real install/playback; no web reference as output.

### R45-OPS-04 — delta
Previous: Personalization Studio. Evidence: Opsis OpsisThemeBundle.cs (911cc25), ThemeManager, existing reviewed import/export.
Decision: Theme recipe variant editor. Existing theme packs, preview and transactional install are baseline. Add side-by-side recipe comparison, named variants and selective non-destructive component reuse only if absent.
Acceptance: Existing bundle schema/owner reused; deterministic variants, preview and conflict-safe reversible apply.

### R45-OPS-05 — merged
Previous: Spatial desktop. Evidence: Opsis WorkspaceProfileService.cs (3296600) already stores monitor IDs, sizes and zones.
Decision: Merged into OPS-01. Retire separate monitor/profile owner; optional remaining spatial simulation lives in OPS-01.
Acceptance: No independent task or duplicate implementation.

### R45-OPS-06 — conditional_delta
Previous: Ambient dashboard. Evidence: Opsis existing widgets/dashboard; R4.1 O24/O25 and cross-app shell integration.
Decision: Focus-aware dashboard composition. Only user-authored focus/briefing layout policies over existing widgets, no new feed engine; defer if insufficient differentiated value.
Acceptance: Actual offline widget composition with opt-in scheduling and resource budgets.

### R45-GW-01 — delta
Previous: PC health history. Evidence: GearWin HealthTimelineService.cs (18f92e6), HealthScoreHistoryService, DiskHealthHistoryService.
Decision: Explainable longitudinal correlation. Existing health timeline correlates crashes and recent installs. Add cross-metric baseline/variance comparison and user-set retention only for verified gaps.
Acceptance: Actual histories with explicit missing data; causal claims prohibited; before/after report validated.

### R45-GW-02 — delta
Previous: Maintenance planner. Evidence: GearWin TaskSchedulerService.cs (a33fdec), MaintenanceCenterWindow, SystemMaintenanceService.
Decision: Maintenance dependency planning. Existing schedules not new. Only risk/impact preview, dependency-aware sequencing and consented maintenance plan across existing operations, if not already wired.
Acceptance: Dry-run, prerequisite/risk details, per-operation consent and rollback feasibility; existing scheduler reused.

### R45-GW-03 — conditional_delta
Previous: Performance laboratory. Evidence: GearWin integration/gearwin-7.3-visual-performance; PerformanceProfileService; R4.1 Performance scope.
Decision: Repeatable comparative benchmark reports. Keep only standardized reproducible before/after workload methodology and export not found in final baseline; no duplicate sensors or gaming optimizer.
Acceptance: Actual measured hardware baseline, repeatability, cancel/thermal stop and source-specific metadata.

### R45-GW-04 — delta
Previous: Storage intelligence. Evidence: GearWin DuplicateFileService.cs (edd1f6a) read-only SHA256 scan and separate deletion review.
Decision: Storage visualization and trend. Remove duplicate-finder proposal. Only treemap and historical size/change attribution over existing scan capabilities if not present.
Acceptance: Read-only scan, no deletion by default, bounded memory, no junction traversal hazards.

### R45-GW-05 — conditional_delta
Previous: Migration readiness. Evidence: GearWin migration/GearWin.Migration.Core/ApplicationInventory.cs, PackagePlanner.cs, PackageVerification.cs, ProfileBundle.cs.
Decision: Migration preflight report delta. Existing inventory, planner, verification and migration are baseline. Keep only comparative target-machine incompatibility explanation and rehearsal using existing plans if absent.
Acceptance: No credentials/license keys; actual fixture restore simulation and compatibility evidence.

### R45-MED-01 — delta
Previous: Unified media library. Evidence: Media Suite music-library.js (3b4e389), renderer/photolib.js, metadata modules.
Decision: Incremental cross-media index. Existing on-demand folder scan explicitly has no watcher. Extend existing library with opt-in incremental watch, unified metadata and cross-media smart collections if missing; no parallel library.
Acceptance: Actual offline index, file change reconciliation and no original modifications.

### R45-MED-02 — conditional_delta
Previous: Listening profiles. Evidence: Media Suite renderer/audiolib.js, native-player/AudioEndpointInventory.cs; R4.1 DSP.
Decision: Endpoint comparison/calibration workflow. Existing equalizer, DSP and endpoint inventory baseline. Add measured A/B loudness and saved calibration differences only if absent.
Acceptance: Actual audio endpoint measurements and clipping checks; no fake calibration or hidden gain.

### R45-MED-03 — delta
Previous: Video & subtitle studio. Evidence: Media Suite subtitle-autosync.js (f692d4b), subtitle-batch.js, subtitle-multi.js.
Decision: Non-destructive editing timeline. Existing autosync, subtitle batch and format tools not new. Retain visual editing timeline, chapters, waveform and reusable edit decision list only where missing.
Acceptance: Real export from edit list, original bytes retained, A/V sync and subtitle round-trip.

### R45-MED-04 — delta
Previous: Photo workflow. Evidence: Media Suite renderer/photo.js, photolib.js, photo-metadata.js; R4.1 Photo/Collage pass 23.
Decision: Advanced photo edit recipes. Remove RAW/HEIC/ICC as new obligation where R4.1 already covers them. Keep virtual copies, histogram/soft-proof and contact-sheet workflow only beyond verified baseline.
Acceptance: Actual supported codecs and color pipeline; no claim of RAW support without real decode; preserve originals.

### R45-MED-05 — content_delta
Previous: Media creation packs. Evidence: Media Suite existing renderer/collage.js and R4.1 creative visual work.
Decision: New finished creative collections. 20 genuinely new, distinct production assets beyond existing visualizers, collage and R4.1 visuals; no new renderer.
Acceptance: Actual assets installed and previewed; rights/source recipe and no duplicates.

### R45-KOM-01 — conditional_delta
Previous: Workflow canvas. Evidence: Kombos Services/GatewayServer.cs, PendingWrites.cs, PluginTrust.cs; R4.1 gateway/tool consent.
Decision: Typed workflow DAG editor. Only multi-step graph execution, checkpoints and replay beyond current agent/gateway commands; inspect all orchestration code before admitting.
Acceptance: Actual local workflow with deterministic dry-run, explicit approval for external writes and bounded costs.

### R45-KOM-02 — delta
Previous: Local project knowledge. Evidence: Kombos ProjectMemoryStore.cs (caf1862) indexes paths/hashes, not file contents.
Decision: Local cited content retrieval. Reuse existing project index; add opt-in full-text content retrieval, passage citations and purge; embeddings optional, no paid dependency.
Acceptance: Actual local text search with source citations, deletion and no implicit cloud transfer.

### R45-KOM-03 — conditional_delta
Previous: Model evaluation lab. Evidence: Kombos UsageLogStore.cs, GatewayAttemptBudget.cs, provider clients.
Decision: Reproducible provider evaluation. Existing usage logging and budget not new. Add user-owned comparison workloads and results, with free/local provider feasibility gate.
Acceptance: Actual calls only, comparable tasks, budget and privacy checks; no fake scores.

### R45-KOM-04 — content_delta
Previous: Agent template gallery. Evidence: Kombos PresetsStore.cs (2006de4) already stores presets/personas.
Decision: Complete workflow templates. 15 runnable multi-step templates for real user workflows beyond simple existing presets, conditional on KOM-01.
Acceptance: Each template has input contract, actual dry-run and safe consent; no mere prompt list.

### R45-NEWS-01 — delta
Previous: Story evolution. Evidence: Crawler NewsArchive.cs (1c940ab) records title changes; EmergingTopics.cs (5521a2f), HeadlineDedup.cs.
Decision: Cross-source story evolution. Existing archive, dedup and topic detection not new. Add stable event grouping and chronological cross-source evidence with manual splits/merges if absent.
Acceptance: Evaluate distinct events and correction history on actual lawful feeds; no fabricated article content.

### R45-NEWS-02 — delta
Previous: Personal editorial desk. Evidence: Crawler NewsArchive.cs (1c940ab), NewsDigest.cs, NewsKeywordFilter.cs, Portfolio.cs.
Decision: Personal editorial workspace. Retain only persistent topic/entity watchlists, curated reading workflow and user-defined briefing composition if absent. Absorbs NEWS-04 only where useful.
Acceptance: Actual substantial free feed coverage, timestamps, local opt-in profile, no full article redistribution without permission.

### R45-NEWS-03 — conditional_delta
Previous: Market intelligence views. Evidence: Crawler MarketMetrics.cs, Portfolio.cs, EconomicCalendar.cs, FinanceSourcePolicy.cs.
Decision: Historical comparative market research. Existing finance data and portfolios not new. Comparative overlays and event-linked data only for verified free historical datasets, rates and terms.
Acceptance: Real free sufficient data series with timestamps and currencies; no paid-feed substitute or sparse demo.

### R45-NEWS-04 — merged
Previous: Weather & civic briefing. Evidence: Crawler HostWeatherPayload.cs, Hazards.cs, NewsDigest.cs and R4.1 Crawler/Chronikologio feed.
Decision: Folded into NEWS-02. Retire generic weather/civic briefing; only differentiated composition of existing feeds in NEWS-02 if verified missing.
Acceptance: No second feed owner or duplicate briefing engine.

### R45-CHR-01 — delta
Previous: Historical knowledge graph. Evidence: Chronikologio GenealogyGraph.cs, AtlasCatalog.cs (1518b63), HistoryLink.cs.
Decision: Cross-domain evidence relationships. Existing genealogy and atlas not new. Add typed non-genealogical event/person/place relations and evidence links across existing datasets only where absent.
Acceptance: Actual rights-cleared graph and source provenance, ambiguity handling, no duplicate person DB.

### R45-CHR-02 — content_delta
Previous: Interactive historical journeys. Evidence: Chronikologio AtlasCatalog.cs (1518b63), HistoryCatalog, HistoryQuizDialog.cs.
Decision: Complete curated historical journeys. 12 substantive source-backed routes on existing atlas/timeline, only after removing existing exhibitions/journeys and obtaining free sources.
Acceptance: Each full route has chronology, places, narrative and rights; no thin samples.

### R45-CHR-03 — content_delta
Previous: Calendar & heritage packs. Evidence: Chronikologio CulturalPack.cs, PersonalCalendar.cs, CalendarTools.cs.
Decision: Expanded heritage collections. No new calendar or cultural pack format. Add six substantial missing themes/regions if source coverage adequate.
Acceptance: Complete scope per pack, source and dates verified, no duplicate events.

### R45-CHR-04 — delta
Previous: Museum mode. Evidence: Chronikologio MuseumCatalog.cs (f617e3e), local Met object data; HistoryQuizDialog.cs.
Decision: Curated offline museum exhibitions. Existing museum catalog and quiz baseline. Only authored narrative exhibitions, offline admitted artwork and linked thematic viewing beyond catalog browsing.
Acceptance: 8 substantial exhibits if open-access source/art coverage passes gate; real offline gallery, provenance, no automatic remote image pulls.

### R45-HEL-01 — merged
Previous: Philology laboratory. Evidence: HELLENIKA translation tools and R4.1 glossary/concordance; LIT-02 covers production.
Decision: Folded into LIT-02. No independent philology lab or duplicate morphology/glossary owner; only benchmarked production assistance under LIT-02.
Acceptance: No separate task or count.

### R45-HEL-02 — conditional_delta
Previous: Critical witness comparison. Evidence: HELLENIKA editorial-reviews, herodotus-audit, thucydides-audit, reader R41-LIB-13.
Decision: Evidence for difficult passages. Only lawful multiple-edition comparison beyond existing audits, prioritized for translation quality; no fabricated variants or new critical edition.
Acceptance: Complete applicable edition source, traceable variant evidence; defer if sources insufficient.

### R45-HEL-03 — content_delta
Previous: New complete corpora. Evidence: HELLENIKA consolidated-manifest.json (0f6bc54), data/library-audit, translation-master and R4.1 passes 33/34.
Decision: New complete source-led Greek corpus. Existing required works, translations and illustrations must finish in R4.1. After exact final inventory, add only missing complete surviving works and clearly defined fragments from lawful sources.
Acceptance: 100% approved source IDs, new Greek translation, full philological review, real reader/export and artwork; no arbitrary five-work cap.

### R45-HEL-04 — conditional_delta
Previous: Ancient Greek learning paths. Evidence: R4.1 reader glossary/concordance/search/speech and existing texts.
Decision: Full learning courses after corpus. Only coherent complete learning paths beyond existing glossary/readers after production targets; defer if no substantive sources or no capacity.
Acceptance: At least 10 meaningful lessons if admitted; verified exercises and offline evidence.

### R45-PGK-01 — conditional_delta
Previous: Comparative literature studio. Evidence: R41-LIB-14 literary movements, series, journal; R4.1 reader scope.
Decision: Evidence-linked comparative analysis. Only actual cross-work motif relationships beyond existing movements/author pages; lower priority after complete collections.
Acceptance: Real citations and complete theme scope; no generated unsupported associations.

### R45-PGK-02 — conditional_delta
Previous: Reader editions. Evidence: R41-LIB-08/14/16 author details, movement/journal and export.
Decision: Separate annotated editions. Only source-supported notes, character relations and historical contexts distinct from existing work details; no canonical changes.
Acceptance: Complete approved book commentary, source evidence and opt-in spoilers, after collection acceptance.

### R45-PGK-03 — content_delta
Previous: Complete famous public-domain author collections. Evidence: R260 manifest (709df68) already has Verne, Holmes, Dumas opening/preface, Hugo and other works; R125 coverage (4d1f91e) historical only.
Decision: New complete public-domain author collections. Subtract existing titles and incomplete R4.1 obligations from author-level catalogue; do not treat Doyle, Verne, Dumas, Hugo as wholly new. Prioritize genuinely absent collections (Austen/Zola candidates only, not verified absent), complete missing lawful titles of established cycles only after R4.1 closure.
Acceptance: Full bibliographic membership and original-language bytes, rights, translations, complete review and art; no duplicate work IDs or eight-title cap.

### R45-PGK-04 — conditional_delta
Previous: Reading clubs & accessible editions. Evidence: R41-LIB-12/14/16/18 reading journal, annotations, export, accessibility.
Decision: Complete discussion packs. No duplicate EPUB or journal work. Only complete reading-club discussion sets and accessible editorial editions if beyond final baseline.
Acceptance: 10 useful full packs if admitted; preserve reader and export contracts.

### R45-ENF-01 — conditional_delta
Previous: Property portfolio analytics. Evidence: EnfiaPro Calculator.cs, ProjectFile.cs, E9Store.cs, ReportService.cs.
Decision: Explainable multi-year variance. Existing calculations/reports are baseline. Only portfolio-level decomposition of changes by rules and inputs, if not already available.
Acceptance: Verified official cases, exact inputs and rules per year; no inferred values.

### R45-ENF-02 — conditional_delta
Previous: Scenario laboratory. Evidence: EnfiaPro Calculator, Usufruct, InheritanceCalculator, DonationCalculator, E9Draft.
Decision: Non-destructive scenario comparison. No new calculator. Compare existing calculators under immutable alternative scenarios and show attribution, only after UI/source audit.
Acceptance: No submission, original portfolio unchanged, reviewed legal examples and versioned rules.

### R45-ENF-03 — delta
Previous: Property evidence dossier. Evidence: EnfiaPro DocLibrary.cs (c8692e8) already imports PDFs, stores local reviewed text and indexes.
Decision: Property-specific evidence linking. Existing legal document library is not new. Add user-approved links between individual property entries and document/page/evidence, privacy-safe dossier export only if absent.
Acceptance: Original bytes, source/hash, local privacy and redaction, no automatic legal conclusion.

### R45-ENF-04 — conditional_delta
Previous: Data quality workbench. Evidence: EnfiaPro E9Audit.cs (2de60f4), E9Draft, E9Import, E9Tools; R4.1 E9 correctness.
Decision: Multi-year consistency workbench. Do not repeat R4.1 E9 comparison/validation. Retain only cross-source longitudinal inconsistency explanations beyond existing compare tools.
Acceptance: Official forms and real reviewed fixtures; user confirmation, no automatic AADE changes.

### R45-WEB-01 — delta
Previous: Interactive product tours. Evidence: gs-applabs product-features.js, product.js, product.css; existing product pages.
Decision: Interactive actual feature walkthroughs. Existing product pages are baseline. Only interactive real-version walkthrough and capability differences linked to admitted assets.
Acceptance: Actual screenshots and version evidence; no simulated preview as released feature.

### R45-WEB-02 — conditional_delta
Previous: Content discovery. Evidence: gs-applabs catalog.js, distribution/catalogue-approvals.json, release-data.js.
Decision: Approved content discovery layer. Extend existing product/release catalogue only with discoverability of rights-cleared book/scene/heritage packs; no competing download manifest.
Acceptance: Substantial actual published collections, hashes, rights, no private content.

### R45-WEB-03 — delta
Previous: Support & feedback hub. Evidence: gs-applabs support.html, release-preflight.ps1.
Decision: Version-aware diagnostics and support. Existing support page not new. Add guided offline troubleshooting/opt-in redacted diagnostic bundle tied to actual app version.
Acceptance: Actual reproducible support flows; no automatic personal-data upload.

### R45-GOV-01 — gate
Previous: R4.5 activation & delta audit. Evidence: R4.1 TASKS 9483ab2; source closure plan passes 1–46 and SYNC01.
Decision: Activation and exact baseline delta. Keep R4.1 sole active. Reconcile all relevant divergent exact heads and open PRs, resolve inherited requirements and final acceptance before activation.
Acceptance: Owner approval, complete R4.1 closure and per-task unique residual evidence. No unreviewed assumption.

### R45-GOV-02 — conditional_delta
Previous: Cross-app personal workspace. Evidence: R4.1 common gateway/interop/ownership, Opsis workspace profiles.
Decision: Opt-in portable cross-app preferences. Only non-sensitive shareable profile values and deep-link contracts beyond existing interop; no new central data owner.
Acceptance: Explicit scope/consent, encryption where appropriate, actual round-trip and independent app ownership.

### R45-GOV-03 — delta
Previous: Quality and sustainability budgets. Evidence: R4.1 CI/QA policy; source closure acceptance passes 41–46.
Decision: Measured user-workflow quality trends. Do not repeat CI, release tests or certification. Add longitudinal actual performance and resource regression budgets measured after final R4.1 baseline.
Acceptance: Comparable workloads and hardware; actual results, no arbitrary target guarantee.

### R45-GOV-04 — gate
Previous: Free-source & feasibility admission. Evidence: Owner amendment; R4.1 existing rights/approval gates.
Decision: Free-source and production feasibility. Require actual lawful full source, coverage, free toolchain and resource feasibility for each retained candidate; do not duplicate existing legal acceptance.
Acceptance: Source/rights/size/coverage and actual end-to-end feasibility proof, otherwise defer.

### R45-LIT-01 — delta
Previous: GS Corpus Vault — persistent shared offline acquisition and exact-byte cache. Evidence: HELLENIKA prepare_offline.py (37b5fce), apply_translation_deltas.py (6e58229); PGK recover_corpus_local.py (e45ff5b), prepare_source_backlog.py (46bb5e1); R260 322818484 bytes.
Decision: Persistent cache on current corpus owners. Do not create a new corpus store/importer. Add shared cache lookup contract and durable content-addressed cross-session access to already pinned sources; only missing capabilities: offline cache hits, selective source shards, integrity and indexed retrieval. R260 recovery and R4.1 outstanding access stay R4.1.
Acceptance: Actual persistent storage availability verified; repeated lookup of approved source zero network reads, exact bytes and stable IDs, no duplicate corpus/paid LFS; existing archive reused.

### R45-LIT-02 — delta
Previous: Translation production accelerator. Evidence: PGK prepare_translation_batch.py (005fb37) already bounds by blocks and chars; translation-glossaries, HELLENIKA drafts/checkpoint; central file_scope_lease.py.
Decision: Measured translation throughput improvements. Extend existing packets rather than implement again: contextual overlap, work-wide name/term memory, benchmarked source word/token budgets and conflict-safe leases/checkpoints beyond current implementation. HEL-01 absorbed as production assistance.
Acceptance: Representative benchmark both libraries on accepted words/hour, quality not degraded; zero known critical omissions; 2x only target if measured. Existing R4.1 translations stay R4.1.

### R45-LIT-03 — delta
Previous: Philological quality pipeline and targeted re-review. Evidence: HELLENIKA apply_translation_deltas.py (6e58229), editorial-reviews; PGK export_completed_editorial_corpus.py (abc3dae), replay_editorial_r376.py, editorial-certification.
Decision: Measured semantic review throughput. Existing editorial reconciliation and structural validators stay baseline. Add risk-ranked re-review and traceable accepted-word metrics only for missing capability; full semantic review still required, no synthetic certification.
Acceptance: 100% source alignment and primary review for every admitted book, critical issues closed; benchmark rework and quality; no external reviewer assumed.

### R45-LIT-04 — delta
Previous: Complete collection publishing factory. Evidence: PGK export_completed_editorial_corpus.py (abc3dae), pack_corpus.py, verify_exports.py; HELLENIKA publish_unified_data.py, render_active_author_covers.py; R4.1 art/export.
Decision: Collection-level completeness and reproducible delivery. Existing book publishing, artwork and exports are not new. Add collection-membership gate across existing pipelines and incremental, rights-cleared full-series delivery only if absent.
Acceptance: Actual complete collection manifest, no partial books advertised as complete, real reader/export/installer and provenance; no new parallel publication pipeline.

## Remaining blockers
No exhaustive semantic review of every branch or PR, no binary corpus extraction, no full author-level catalogue of final R4.1, no physical runtime tests, no paid/free provider coverage validation for every proposal yet. HELLENIKA recursive tree truncated at 58,556 entries; direct root, tools, data and WPF directories inspected. R260 manifest contains 549 file entries, 322,818,484 bytes; historical R125 catalogue is not current coverage. Verne, Holmes, Dumas opening/preface, Hugo already evidenced; cannot count entire author cycles as new. Do not fetch restricted corpus or mutate active repos; no new implementation. Reconcile exact final baseline before admission, remove any additional overlap, verify feasibility and actual sources before execution. Preserve local storage proposal as incremental cache, not duplicate canonical owner.
