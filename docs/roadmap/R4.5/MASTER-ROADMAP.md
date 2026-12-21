# GS APP LABS — MASTER ROADMAP 4.5

> **SUPERSEDED FOR FUTURE EXECUTION — 2026-12-21.** Owner merged all 65 outstanding R4.5 requirements into the [unified R5.0 plan and registry](https://github.com/gs-applabs/gs-applabs/tree/roadmap/r5.0-draft/docs/roadmap/R5.0). This original plan is retained for historical traceability only; do not activate or dispatch R4.5 separately. R4.1 remains sole active master until its closure and explicit R5 activation.

**FINAL PLAN / INACTIVE — 2026-12-17 — NEXT GENERATION EXPERIENCE, CONTENT EXPANSION & NATIVE LINUX**

## Authority & activation gate
R4.1 remains the sole active master. R4.5 is the finalized future roadmap, not a task dispatch, not a release approval, and not a replacement of any current obligation. Interpret the owner's repeated “4.5” as intended “4.1” for the prerequisite; confirm explicitly at activation. No implementation, CI dispatch, automated agent execution, new dependency admission, production pin promotion or release under R4.5 before all R4.1 work is closed with evidence, content/legal/physical gates approved, and explicit owner authorization. An unresolved R4.1 task stays in R4.1, never reclassified as new work. This draft is isolated on a separate branch; do not merge into the live execution registry automatically.

## Evidence and limits
Reviewed current R4.1 MASTER-ROADMAP.md (blob 9a30bd534824b57c047520eb9d1db7197575b45e), TASKS.json (103 workstreams, 104 legacy packages/312 criteria, 20 reader requirements), current GitHub inventory (16 repositories), product READMEs and product guides. Selected source/commit diff samples: Opsis 18be09c, GearWin 852e0bc, Media Suite 0ae3910, EnfiaPro fc5f0b5, Chronikologio a9b8651, Opsis.UI a9c45ab, HELLENIKA 00d457a, PGK 5c1ca4d. Connector code search returned no matches for targeted queries; this is not a full source or branch audit. The R4.1 ledger itself explicitly states its 539 branch-name inventory is not a full source audit. All ideas are prospective deltas requiring exact final-R4.1 source reconciliation. No claim of current implementation absence, completion, or certification.

## Scope and principles
One canonical producer per capability, one reader foundation where appropriate, no parallel shell/renderer/data ownership. Preserve .NET 11 baseline unless separately authorized; Media Suite retains existing Electron/native boundaries. No new independent application required. Archived OpsisAppearance, OpsisMediaPlayerPro and Opsis.UI are read-only; Opsis.UI-public is canonical. Private Pagkosmia-Logotechnia is recovery-only; public application remains canonical and content distribution must pass rights review. Educational repository excluded. SoftOne Scheduled Importer and MotionDesk Studio are unlocated in R4.1; conditional discovery only, no execution or completion credit until exact repo and owner approval. ENFIA publication remains owner-gated; no legal or tax certification inferred. No mandatory cloud, no unconsented AI data transfers, no automatic privileged modifications, no fabricated or copied proprietary assets. Preserve existing file history and current product scopes.

## Owner amendment — production and editorial priority

R4.5 must deliver actual user-facing products and substantial content from accessible free sources, not previews, prototypes, sparse collections or unavailable paid services. The existing R4.1 obligations (including ongoing translation and philological completion) remain in R4.1 and cannot be delayed by this draft. Persistent GS Corpus Vault (LIT-01) and shared translation/philology production tooling are the first P1 priorities after P0; both reader applications reuse the pipeline, and ancillary reader enhancements wait for complete translations. R45-GOV-04 applies to every package. See [production and source plan](PRODUCTION-AND-SOURCES.md). No claimed access to physical GPU or external renderer; availability must be proved before admission. No new R4.5 implementation now.

## Delivery sequence
P0: activation, exact-tree delta audit and baselines. P1: high-value existing workflow enhancements and shared capabilities. P2: curated content and advanced experiences. P3: optional ambient/creative features after measured product benefit. Every task has acceptance criteria and an independent closure gate. Existing R4.1 features (shell picker, Aero restoration, Windhawk, core cinematic renderer, ticker/dedup, cultural atlas, parallel reader, basic glossary/search, 0.7 integration, intro/splash, release catalog) are explicitly not new R4.5 tasks. Upgrade only incremental features, not reimplementation. If a candidate already exists in the final baseline, mark covered, link evidence and remove duplicate scope; partial overlap retains only the delta.

## Branch-aware reassessment

[Full 55-proposal reconciliation and exact branch evidence](BRANCH-DELTA-REVIEW.md). 541 visible branch refs across 16 repositories enumerated, 22 selected recursive trees fetched (21 complete, HELLENIKA truncated and targeted directories read); selected source files and R4.1 live task registry inspected. 4 overlapping standalone proposals retired or merged; 51 conditional candidates/gates remain. Not a complete audit of every branch or proof that retained features are absent. Existing R4.1 requirements remain active there.

## Retained enhancement work packages (51)

### UI

- **R45-UI-01 · P1 · User-selectable cross-framework density only if missing** (gs-applabs/Opsis.UI-public) — Add persisted per-user density and independent reading text scaling on existing tokens; compare current WPF/WinForms/CSS values and eliminate parity work already owed by R4.1.
  - Acceptance: Actual three-framework layout and keyboard validation at 100–200% DPI; no second token system.
  - Evidence: Opsis.UI design/opsis-ui6-tokens.json; src/Opsis.UI/Tokens.cs; R4.1 passes 6/24
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-UI-03 · P1 · Production authoring on existing renderer** (gs-applabs/Opsis.UI-public) — Only operator-facing editable timeline, reusable non-destructive scene variants, shot review and batch orchestration beyond existing recipe/batch/renderer, if not already present. Existing required renderer/render targets remain R4.1.
  - Acceptance: One actual scene rendered with pinned recipe, edit/replay and visual loop review; existing production code reused; no paid dependency or claim of GPU access.
  - Evidence: Opsis.UI-public tools/cinematic-engine/batch.py (dc59b07); scenes.py (d8eb616); R4.1 passes 17–19
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-UI-04 · P2 · Developer accessibility inspector** (gs-applabs/Opsis.UI-public) — Only interactive cross-framework inspection/export of semantic states and contrast diagnostics beyond existing samples/QA.
  - Acceptance: Real catalog coverage and repeatable contrast/state export; no duplicate test harness.
  - Evidence: Opsis.UI controls, tokens and R4.1 0.7 producer gates; existing gallery not exhaustively examined
  - Dependencies: R45-GOV-01, R45-GOV-04

### OPS

- **R45-OPS-01 · P1 · Context rules and workspace transition simulation** (gs-applabs/Opsis) — Extend existing profile transaction: explainable opt-in rules, dry-run topology map and portable monitor remapping across changed hardware if absent. Absorbs OPS-05.
  - Acceptance: Rules are deterministic, show differences, never switch shell without consent; 1/2/3-monitor restore and rollback using existing owner.
  - Evidence: Opsis WorkspaceProfileService.cs (3296600), VirtualWorkspaces.cs, MonitorTopologyService.cs, ProfileMonitorMappingDialog.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-02 · P1 · Virtual research collections** (gs-applabs/Opsis) — Existing saved sessions, library import/export and folders are not new. Add metadata-only tags, virtual file collections and saved content queries, only after inspecting native Explorer search integration.
  - Acceptance: No file mutation; indexed queries and tags survive restart; validate performance and removable drives.
  - Evidence: Opsis ExplorerSessionStore.cs (6742fef), OpsisExplorerStudioForm.cs, ExplorerViewProfiles.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-03 · P1 · 24 demonstrably new finished scenes** (gs-applabs/Opsis) — Inventory existing standard/weather/add-on/seasonal/astronomy and all source variants; 24 new distinct scenes after removing overlap, not remaking Red Canyon/Winter Pines/Firefly or other R4.1 obligations.
  - Acceptance: 24 distinct rights-cleared original gallery entries with native static UHD, actual motion video under approved quality contract, provenance and real install/playback; no web reference as output.
  - Evidence: Opsis WallpaperGalleryCatalog.cs, WeatherSceneComposer.cs; Cinematic scenes.py; R4.1 gallery/visual passes 16/19
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-UI-03
- **R45-OPS-04 · P2 · Theme recipe variant editor** (gs-applabs/Opsis) — Existing theme packs, preview and transactional install are baseline. Add side-by-side recipe comparison, named variants and selective non-destructive component reuse only if absent.
  - Acceptance: Existing bundle schema/owner reused; deterministic variants, preview and conflict-safe reversible apply.
  - Evidence: Opsis OpsisThemeBundle.cs (911cc25), ThemeManager, existing reviewed import/export
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-06 · P3 · Focus-aware dashboard composition** (gs-applabs/Opsis) — Only user-authored focus/briefing layout policies over existing widgets, no new feed engine; defer if insufficient differentiated value.
  - Acceptance: Actual offline widget composition with opt-in scheduling and resource budgets.
  - Evidence: Opsis existing widgets/dashboard; R4.1 O24/O25 and cross-app shell integration
  - Dependencies: R45-GOV-01, R45-GOV-04

### GW

- **R45-GW-01 · P1 · Explainable longitudinal correlation** (gs-applabs/GearWin) — Existing health timeline correlates crashes and recent installs. Add cross-metric baseline/variance comparison and user-set retention only for verified gaps.
  - Acceptance: Actual histories with explicit missing data; causal claims prohibited; before/after report validated.
  - Evidence: GearWin HealthTimelineService.cs (18f92e6), HealthScoreHistoryService, DiskHealthHistoryService
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-02 · P1 · Maintenance dependency planning** (gs-applabs/GearWin) — Existing schedules not new. Only risk/impact preview, dependency-aware sequencing and consented maintenance plan across existing operations, if not already wired.
  - Acceptance: Dry-run, prerequisite/risk details, per-operation consent and rollback feasibility; existing scheduler reused.
  - Evidence: GearWin TaskSchedulerService.cs (a33fdec), MaintenanceCenterWindow, SystemMaintenanceService
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-03 · P2 · Repeatable comparative benchmark reports** (gs-applabs/GearWin) — Keep only standardized reproducible before/after workload methodology and export not found in final baseline; no duplicate sensors or gaming optimizer.
  - Acceptance: Actual measured hardware baseline, repeatability, cancel/thermal stop and source-specific metadata.
  - Evidence: GearWin integration/gearwin-7.3-visual-performance; PerformanceProfileService; R4.1 Performance scope
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-04 · P2 · Storage visualization and trend** (gs-applabs/GearWin) — Remove duplicate-finder proposal. Only treemap and historical size/change attribution over existing scan capabilities if not present.
  - Acceptance: Read-only scan, no deletion by default, bounded memory, no junction traversal hazards.
  - Evidence: GearWin DuplicateFileService.cs (edd1f6a) read-only SHA256 scan and separate deletion review
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-05 · P2 · Migration preflight report delta** (gs-applabs/GearWin) — Existing inventory, planner, verification and migration are baseline. Keep only comparative target-machine incompatibility explanation and rehearsal using existing plans if absent.
  - Acceptance: No credentials/license keys; actual fixture restore simulation and compatibility evidence.
  - Evidence: GearWin migration/GearWin.Migration.Core/ApplicationInventory.cs, PackagePlanner.cs, PackageVerification.cs, ProfileBundle.cs
  - Dependencies: R45-GOV-01, R45-GOV-04

### MED

- **R45-MED-01 · P1 · Incremental cross-media index** (gs-applabs/OpsisMediaSuite) — Existing on-demand folder scan explicitly has no watcher. Extend existing library with opt-in incremental watch, unified metadata and cross-media smart collections if missing; no parallel library.
  - Acceptance: Actual offline index, file change reconciliation and no original modifications.
  - Evidence: Media Suite music-library.js (3b4e389), renderer/photolib.js, metadata modules
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-02 · P1 · Endpoint comparison/calibration workflow** (gs-applabs/OpsisMediaSuite) — Existing equalizer, DSP and endpoint inventory baseline. Add measured A/B loudness and saved calibration differences only if absent.
  - Acceptance: Actual audio endpoint measurements and clipping checks; no fake calibration or hidden gain.
  - Evidence: Media Suite renderer/audiolib.js, native-player/AudioEndpointInventory.cs; R4.1 DSP
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-03 · P2 · Non-destructive editing timeline** (gs-applabs/OpsisMediaSuite) — Existing autosync, subtitle batch and format tools not new. Retain visual editing timeline, chapters, waveform and reusable edit decision list only where missing.
  - Acceptance: Real export from edit list, original bytes retained, A/V sync and subtitle round-trip.
  - Evidence: Media Suite subtitle-autosync.js (f692d4b), subtitle-batch.js, subtitle-multi.js
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-04 · P2 · Advanced photo edit recipes** (gs-applabs/OpsisMediaSuite) — Remove RAW/HEIC/ICC as new obligation where R4.1 already covers them. Keep virtual copies, histogram/soft-proof and contact-sheet workflow only beyond verified baseline.
  - Acceptance: Actual supported codecs and color pipeline; no claim of RAW support without real decode; preserve originals.
  - Evidence: Media Suite renderer/photo.js, photolib.js, photo-metadata.js; R4.1 Photo/Collage pass 23
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-05 · P3 · New finished creative collections** (gs-applabs/OpsisMediaSuite) — 20 genuinely new, distinct production assets beyond existing visualizers, collage and R4.1 visuals; no new renderer.
  - Acceptance: Actual assets installed and previewed; rights/source recipe and no duplicates.
  - Evidence: Media Suite existing renderer/collage.js and R4.1 creative visual work
  - Dependencies: R45-GOV-01, R45-GOV-04

### KOM

- **R45-KOM-01 · P1 · Typed workflow DAG editor** (gs-applabs/Kombos) — Only multi-step graph execution, checkpoints and replay beyond current agent/gateway commands; inspect all orchestration code before admitting.
  - Acceptance: Actual local workflow with deterministic dry-run, explicit approval for external writes and bounded costs.
  - Evidence: Kombos Services/GatewayServer.cs, PendingWrites.cs, PluginTrust.cs; R4.1 gateway/tool consent
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-02 · P1 · Local cited content retrieval** (gs-applabs/Kombos) — Reuse existing project index; add opt-in full-text content retrieval, passage citations and purge; embeddings optional, no paid dependency.
  - Acceptance: Actual local text search with source citations, deletion and no implicit cloud transfer.
  - Evidence: Kombos ProjectMemoryStore.cs (caf1862) indexes paths/hashes, not file contents
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-03 · P2 · Reproducible provider evaluation** (gs-applabs/Kombos) — Existing usage logging and budget not new. Add user-owned comparison workloads and results, with free/local provider feasibility gate.
  - Acceptance: Actual calls only, comparable tasks, budget and privacy checks; no fake scores.
  - Evidence: Kombos UsageLogStore.cs, GatewayAttemptBudget.cs, provider clients
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-04 · P2 · Complete workflow templates** (gs-applabs/Kombos) — 15 runnable multi-step templates for real user workflows beyond simple existing presets, conditional on KOM-01.
  - Acceptance: Each template has input contract, actual dry-run and safe consent; no mere prompt list.
  - Evidence: Kombos PresetsStore.cs (2006de4) already stores presets/personas
  - Dependencies: R45-GOV-01, R45-GOV-04

### NEWS

- **R45-NEWS-01 · P1 · Cross-source story evolution** (gs-applabs/OpsisNewsCrawler) — Existing archive, dedup and topic detection not new. Add stable event grouping and chronological cross-source evidence with manual splits/merges if absent.
  - Acceptance: Evaluate distinct events and correction history on actual lawful feeds; no fabricated article content.
  - Evidence: Crawler NewsArchive.cs (1c940ab) records title changes; EmergingTopics.cs (5521a2f), HeadlineDedup.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-NEWS-02 · P1 · Personal editorial workspace** (gs-applabs/OpsisNewsCrawler) — Retain only persistent topic/entity watchlists, curated reading workflow and user-defined briefing composition if absent. Absorbs NEWS-04 only where useful.
  - Acceptance: Actual substantial free feed coverage, timestamps, local opt-in profile, no full article redistribution without permission.
  - Evidence: Crawler NewsArchive.cs (1c940ab), NewsDigest.cs, NewsKeywordFilter.cs, Portfolio.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-NEWS-03 · P2 · Historical comparative market research** (gs-applabs/OpsisNewsCrawler) — Existing finance data and portfolios not new. Comparative overlays and event-linked data only for verified free historical datasets, rates and terms.
  - Acceptance: Real free sufficient data series with timestamps and currencies; no paid-feed substitute or sparse demo.
  - Evidence: Crawler MarketMetrics.cs, Portfolio.cs, EconomicCalendar.cs, FinanceSourcePolicy.cs
  - Dependencies: R45-GOV-01, R45-GOV-04

### CHR

- **R45-CHR-01 · P1 · Cross-domain evidence relationships** (gs-applabs/san-shmera) — Existing genealogy and atlas not new. Add typed non-genealogical event/person/place relations and evidence links across existing datasets only where absent.
  - Acceptance: Actual rights-cleared graph and source provenance, ambiguity handling, no duplicate person DB.
  - Evidence: Chronikologio GenealogyGraph.cs, AtlasCatalog.cs (1518b63), HistoryLink.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-02 · P1 · Complete curated historical journeys** (gs-applabs/san-shmera) — 12 substantive source-backed routes on existing atlas/timeline, only after removing existing exhibitions/journeys and obtaining free sources.
  - Acceptance: Each full route has chronology, places, narrative and rights; no thin samples.
  - Evidence: Chronikologio AtlasCatalog.cs (1518b63), HistoryCatalog, HistoryQuizDialog.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-03 · P2 · Expanded heritage collections** (gs-applabs/san-shmera) — No new calendar or cultural pack format. Add six substantial missing themes/regions if source coverage adequate.
  - Acceptance: Complete scope per pack, source and dates verified, no duplicate events.
  - Evidence: Chronikologio CulturalPack.cs, PersonalCalendar.cs, CalendarTools.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-04 · P2 · Curated offline museum exhibitions** (gs-applabs/san-shmera) — Existing museum catalog and quiz baseline. Only authored narrative exhibitions, offline admitted artwork and linked thematic viewing beyond catalog browsing.
  - Acceptance: 8 substantial exhibits if open-access source/art coverage passes gate; real offline gallery, provenance, no automatic remote image pulls.
  - Evidence: Chronikologio MuseumCatalog.cs (f617e3e), local Met object data; HistoryQuizDialog.cs
  - Dependencies: R45-GOV-01, R45-GOV-04

### HEL

- **R45-HEL-02 · P2 · Evidence for difficult passages** (gs-applabs/HELLENIKA) — Only lawful multiple-edition comparison beyond existing audits, prioritized for translation quality; no fabricated variants or new critical edition.
  - Acceptance: Complete applicable edition source, traceable variant evidence; defer if sources insufficient.
  - Evidence: HELLENIKA editorial-reviews, herodotus-audit, thucydides-audit, reader R41-LIB-13
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-03
- **R45-HEL-03 · P1 · New complete source-led Greek corpus** (gs-applabs/HELLENIKA) — Existing required works, translations and illustrations must finish in R4.1. After exact final inventory, add only missing complete surviving works and clearly defined fragments from lawful sources.
  - Acceptance: 100% approved source IDs, new Greek translation, full philological review, real reader/export and artwork; no arbitrary five-work cap.
  - Evidence: HELLENIKA consolidated-manifest.json (0f6bc54), data/library-audit, translation-master and R4.1 passes 33/34
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-04
- **R45-HEL-04 · P3 · Full learning courses after corpus** (gs-applabs/HELLENIKA) — Only coherent complete learning paths beyond existing glossary/readers after production targets; defer if no substantive sources or no capacity.
  - Acceptance: At least 10 meaningful lessons if admitted; verified exercises and offline evidence.
  - Evidence: R4.1 reader glossary/concordance/search/speech and existing texts
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-HEL-03

### PGK

- **R45-PGK-01 · P3 · Evidence-linked comparative analysis** (gs-applabs/Pagkosmia-Logotechnia-App) — Only actual cross-work motif relationships beyond existing movements/author pages; lower priority after complete collections.
  - Acceptance: Real citations and complete theme scope; no generated unsupported associations.
  - Evidence: R41-LIB-14 literary movements, series, journal; R4.1 reader scope
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03
- **R45-PGK-02 · P2 · Separate annotated editions** (gs-applabs/Pagkosmia-Logotechnia-App) — Only source-supported notes, character relations and historical contexts distinct from existing work details; no canonical changes.
  - Acceptance: Complete approved book commentary, source evidence and opt-in spoilers, after collection acceptance.
  - Evidence: R41-LIB-08/14/16 author details, movement/journal and export
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03
- **R45-PGK-03 · P1 · New complete public-domain author collections** (gs-applabs/Pagkosmia-Logotechnia-App) — Subtract existing titles and incomplete R4.1 obligations from author-level catalogue; do not treat Doyle, Verne, Dumas, Hugo as wholly new. Prioritize genuinely absent collections (Austen/Zola candidates only, not verified absent), complete missing lawful titles of established cycles only after R4.1 closure.
  - Acceptance: Full bibliographic membership and original-language bytes, rights, translations, complete review and art; no duplicate work IDs or eight-title cap.
  - Evidence: R260 manifest (709df68) already has Verne, Holmes, Dumas opening/preface, Hugo and other works; R125 coverage (4d1f91e) historical only
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-04
- **R45-PGK-04 · P3 · Complete discussion packs** (gs-applabs/Pagkosmia-Logotechnia-App) — No duplicate EPUB or journal work. Only complete reading-club discussion sets and accessible editorial editions if beyond final baseline.
  - Acceptance: 10 useful full packs if admitted; preserve reader and export contracts.
  - Evidence: R41-LIB-12/14/16/18 reading journal, annotations, export, accessibility
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03

### ENF

- **R45-ENF-01 · P1 · Explainable multi-year variance** (gs-applabs/EnfiaPro) — Existing calculations/reports are baseline. Only portfolio-level decomposition of changes by rules and inputs, if not already available.
  - Acceptance: Verified official cases, exact inputs and rules per year; no inferred values.
  - Evidence: EnfiaPro Calculator.cs, ProjectFile.cs, E9Store.cs, ReportService.cs
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-02 · P1 · Non-destructive scenario comparison** (gs-applabs/EnfiaPro) — No new calculator. Compare existing calculators under immutable alternative scenarios and show attribution, only after UI/source audit.
  - Acceptance: No submission, original portfolio unchanged, reviewed legal examples and versioned rules.
  - Evidence: EnfiaPro Calculator, Usufruct, InheritanceCalculator, DonationCalculator, E9Draft
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-03 · P2 · Property-specific evidence linking** (gs-applabs/EnfiaPro) — Existing legal document library is not new. Add user-approved links between individual property entries and document/page/evidence, privacy-safe dossier export only if absent.
  - Acceptance: Original bytes, source/hash, local privacy and redaction, no automatic legal conclusion.
  - Evidence: EnfiaPro DocLibrary.cs (c8692e8) already imports PDFs, stores local reviewed text and indexes
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-04 · P2 · Multi-year consistency workbench** (gs-applabs/EnfiaPro) — Do not repeat R4.1 E9 comparison/validation. Retain only cross-source longitudinal inconsistency explanations beyond existing compare tools.
  - Acceptance: Official forms and real reviewed fixtures; user confirmation, no automatic AADE changes.
  - Evidence: EnfiaPro E9Audit.cs (2de60f4), E9Draft, E9Import, E9Tools; R4.1 E9 correctness
  - Dependencies: R45-GOV-01, R45-GOV-04

### WEB

- **R45-WEB-01 · P1 · Interactive actual feature walkthroughs** (gs-applabs/gs-applabs) — Existing product pages are baseline. Only interactive real-version walkthrough and capability differences linked to admitted assets.
  - Acceptance: Actual screenshots and version evidence; no simulated preview as released feature.
  - Evidence: gs-applabs product-features.js, product.js, product.css; existing product pages
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-WEB-02 · P2 · Approved content discovery layer** (gs-applabs/gs-applabs) — Extend existing product/release catalogue only with discoverability of rights-cleared book/scene/heritage packs; no competing download manifest.
  - Acceptance: Substantial actual published collections, hashes, rights, no private content.
  - Evidence: gs-applabs catalog.js, distribution/catalogue-approvals.json, release-data.js
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-WEB-03 · P2 · Version-aware diagnostics and support** (gs-applabs/gs-applabs) — Existing support page not new. Add guided offline troubleshooting/opt-in redacted diagnostic bundle tied to actual app version.
  - Acceptance: Actual reproducible support flows; no automatic personal-data upload.
  - Evidence: gs-applabs support.html, release-preflight.ps1
  - Dependencies: R45-GOV-01, R45-GOV-04

### GOV

- **R45-GOV-01 · P0 · Activation and exact baseline delta** (gs-applabs/gs-applabs) — Keep R4.1 sole active. Reconcile all relevant divergent exact heads and open PRs, resolve inherited requirements and final acceptance before activation.
  - Acceptance: Owner approval, complete R4.1 closure and per-task unique residual evidence. No unreviewed assumption.
  - Evidence: R4.1 TASKS 9483ab2; source closure plan passes 1–46 and SYNC01
  - Dependencies: R4.1 closure and owner approval
- **R45-GOV-02 · P1 · Opt-in portable cross-app preferences** (gs-applabs/gs-applabs) — Only non-sensitive shareable profile values and deep-link contracts beyond existing interop; no new central data owner.
  - Acceptance: Explicit scope/consent, encryption where appropriate, actual round-trip and independent app ownership.
  - Evidence: R4.1 common gateway/interop/ownership, Opsis workspace profiles
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GOV-03 · P1 · Measured user-workflow quality trends** (gs-applabs/gs-applabs) — Do not repeat CI, release tests or certification. Add longitudinal actual performance and resource regression budgets measured after final R4.1 baseline.
  - Acceptance: Comparable workloads and hardware; actual results, no arbitrary target guarantee.
  - Evidence: R4.1 CI/QA policy; source closure acceptance passes 41–46
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GOV-04 · P0 · Free-source and production feasibility** (gs-applabs/gs-applabs) — Require actual lawful full source, coverage, free toolchain and resource feasibility for each retained candidate; do not duplicate existing legal acceptance.
  - Acceptance: Source/rights/size/coverage and actual end-to-end feasibility proof, otherwise defer.
  - Evidence: Owner amendment; R4.1 existing rights/approval gates
  - Dependencies: R45-GOV-01

### LIT

- **R45-LIT-01 · P1 · Persistent cache on current corpus owners** (gs-applabs/HELLENIKA) — Do not create a new corpus store/importer. Add shared cache lookup contract and durable content-addressed cross-session access to already pinned sources; only missing capabilities: offline cache hits, selective source shards, integrity and indexed retrieval. R260 recovery and R4.1 outstanding access stay R4.1.
  - Acceptance: Actual persistent storage availability verified; repeated lookup of approved source zero network reads, exact bytes and stable IDs, no duplicate corpus/paid LFS; existing archive reused.
  - Evidence: HELLENIKA prepare_offline.py (37b5fce), apply_translation_deltas.py (6e58229); PGK recover_corpus_local.py (e45ff5b), prepare_source_backlog.py (46bb5e1); R260 322818484 bytes
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-LIT-02 · P1 · Measured translation throughput improvements** (gs-applabs/HELLENIKA) — Extend existing packets rather than implement again: contextual overlap, work-wide name/term memory, benchmarked source word/token budgets and conflict-safe leases/checkpoints beyond current implementation. HEL-01 absorbed as production assistance.
  - Acceptance: Representative benchmark both libraries on accepted words/hour, quality not degraded; zero known critical omissions; 2x only target if measured. Existing R4.1 translations stay R4.1.
  - Evidence: PGK prepare_translation_batch.py (005fb37) already bounds by blocks and chars; translation-glossaries, HELLENIKA drafts/checkpoint; central file_scope_lease.py
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-01
- **R45-LIT-03 · P1 · Measured semantic review throughput** (gs-applabs/Pagkosmia-Logotechnia-App) — Existing editorial reconciliation and structural validators stay baseline. Add risk-ranked re-review and traceable accepted-word metrics only for missing capability; full semantic review still required, no synthetic certification.
  - Acceptance: 100% source alignment and primary review for every admitted book, critical issues closed; benchmark rework and quality; no external reviewer assumed.
  - Evidence: HELLENIKA apply_translation_deltas.py (6e58229), editorial-reviews; PGK export_completed_editorial_corpus.py (abc3dae), replay_editorial_r376.py, editorial-certification
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-02
- **R45-LIT-04 · P1 · Collection-level completeness and reproducible delivery** (gs-applabs/Pagkosmia-Logotechnia-App) — Existing book publishing, artwork and exports are not new. Add collection-membership gate across existing pipelines and incremental, rights-cleared full-series delivery only if absent.
  - Acceptance: Actual complete collection manifest, no partial books advertised as complete, real reader/export/installer and provenance; no new parallel publication pipeline.
  - Evidence: PGK export_completed_editorial_corpus.py (abc3dae), pack_corpus.py, verify_exports.py; HELLENIKA publish_unified_data.py, render_active_author_covers.py; R4.1 art/export
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-03

### Retired / merged proposal IDs (not executable)
- R45-UI-02: Retire standalone proposal: existing shared timer and reduced-motion behavior; any missing shared motion parity belongs to R4.1.
- R45-OPS-05: Retire separate monitor/profile owner; optional remaining spatial simulation lives in OPS-01.
- R45-NEWS-04: Retire generic weather/civic briefing; only differentiated composition of existing feeds in NEWS-02 if verified missing.
- R45-HEL-01: No independent philology lab or duplicate morphology/glossary owner; only benchmarked production assistance under LIT-02.

## Mandatory Linux compatibility — 14 additional work packages

[Full platform architecture, exact source evidence and distro matrix](LINUX-COMPATIBILITY.md). All active products must deliver native Linux x64 versions alongside preserved Windows x64, with reusable portable cores and OS-specific adapters. Broad support for modern supported distro families, verified per app/version/desktop; not blanket certification of all historical or custom distros. Existing WPF/WinForms remain Windows; open-source Avalonia candidate for Linux, Electron reused for Media Suite. No mandatory Wine, paid runtime or unsafe sandbox bypass. GearWin existing distro workflow is migration/recovery coverage only. Windows-only APIs get genuine Linux equivalents where possible or explicit capability limits. Unlocated products remain blocked discovery, not exempt. All 51 previous tasks have cross-platform disposition/acceptance in TASKS.json. Prioritize shared LIT pipeline and Linux architecture after R4.1. The 14 new packages below are mandatory but inactive.

- **R45-LNX-01 · P0 · Cross-platform architecture and capability contract** (gs-applabs/gs-applabs) — Extract only portable logic into net11.0 libraries, preserve Windows UI and APIs behind explicit OS providers. Inventory all native dependencies, architecture, filesystem, privileges, licenses, and existing Linux paths. Define capability matrix per product/desktop/distro; every feature must be native equivalent, portable, explicitly OS-specific, or blocked. Native Linux desktop apps, no mandatory Wine/VM or paid service.
  - Acceptance: Build and run shared-core tests on Windows and Linux; no Windows API reachable on Linux; existing Windows API/ABI and data preserved. Exact baseline source and capability inventory approved before ports.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-LNX-02 · P1 · OPSIS.UI Linux design adapter** (gs-applabs/Opsis.UI-public) — Add open-source Avalonia adapter on existing shared semantic tokens/assets; preserve WPF/WinForms ABI and Electron CSS. X11 and Wayland capability gates, typography, polytonic Greek, keyboard, accessibility, DPI, reduced motion and themes. No paid XPF dependency; pin compatible stable Avalonia and verify package licenses.
  - Acceptance: Real Linux controls/host and shared design tests, accessible keyboard/screen-reader smoke, mixed DPI and Wayland/X11 tests. No second design owner.
  - Dependencies: R45-LNX-01
- **R45-LNX-03 · P1 · Cross-distro packaging, updates and local integration** (gs-applabs/gs-applabs) — Flatpak primary for ordinary sandboxable desktop apps, AppImage and portable tar.zst fallback where compatible; DEB/RPM where useful, Arch/Nix recipes as admitted. Self-contained .NET linux-x64 and native matching libraries; musl/Alpine native targets only if dependencies support them, otherwise verified Flatpak or documented alternative. XDG dirs, desktop entries, portals, MIME, secrets, signed manifests and rollback. Privileged shell/system agents installed separately, not privileged Flatpaks; no sandbox disabling.
  - Acceptance: Real packages installed, launched, updated, rolled back and uninstalled on tested target families. Secure offline/portable path, dependency and license checks, no unapproved network/privilege; truthful per-platform catalog.
  - Dependencies: R45-LNX-01
- **R45-LNX-04 · P1 · Linux compatibility and Windows regression matrix** (gs-applabs/gs-applabs) — Use existing GearWin distro test workflow as evidence and reuse compatible patterns, not desktop certification. Container tests for cores/package managers, VM or actual desktop tests for GNOME/KDE/Xfce/Cinnamon and Wayland/X11. Current supported x86_64 versions of Debian/Ubuntu, Mint/Pop!_OS, Fedora/RHEL-family, Arch/Manjaro/EndeavourOS, openSUSE, Alpine, NixOS and immutable systems. Gentoo, Void, Slackware and derivatives via capability-based tests and community tier. ARM64 optional follow-on only after dependency audit; no x86_64 package claim on ARM. Free CI limits and local VM capacity verified.
  - Acceptance: Versioned public compatibility table per app/distro/desktop/architecture; actual results with exact SHA and artifact. Windows full regression, Linux native install/run/core functionality, accessibility, permissions, offline, update and rollback. Untested listed separately; no blanket claim all distributions certified. No privileged tests on personal disks.
  - Dependencies: R45-LNX-01, R45-LNX-03
- **R45-LNX-05 · P1 · OPSIS Linux personalization and desktop adapters** (gs-applabs/Opsis) — Reuse gallery, wallpapers, widgets, layouts, themes, portable preferences and scene assets. Native adapters for GNOME/KDE and Xfce/Cinnamon; support desktop APIs, XDG portals, D-Bus and compositor-approved protocols. X11 window operations only where permitted; Wayland capability checks, no arbitrary global input interception. Windows-only Aero/DWM, Explorer shell replacement, Windhawk, Windows Start/taskbar stay Windows; equivalent Linux launcher, desktop widgets, file collections and native appearance where supported. No replacing Linux compositor or desktop shell by default.
  - Acceptance: Install actual Linux desktop app, apply/revert wallpapers/themes and widgets on admitted desktops; verified differences for live wallpaper/tiling/shortcuts; no breakage of compositor, session or native settings. Existing R4.1 shell work unchanged.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-06 · P1 · GearWin Linux system care** (gs-applabs/GearWin) — Extend existing portable migration CLI and recovery tooling plus existing linux-distros workflow. Linux provider for health via procfs/sysfs/hwmon/SMART when available, logs via journald or distro equivalent, package updates via apt/dnf/pacman/zypper/apk and admitted others, disk usage, cleanup, process and backup management. Polkit/explicit elevation, distro-native package manager locks and rollback capability. Registry, ViVeTool, Windows Defender and Windows drivers remain Windows-only; equivalent Linux functions where feasible, no unsafe kernel or package writes.
  - Acceptance: Real Linux GUI and read-only diagnostics in all admitted families; privileged actions isolated, consented, tested in disposable VM/loop disks, safe failure when unsupported. No false backup/restore or performance claims; existing migration/recovery functionality reused.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-07 · P1 · Media Suite native Linux packaging and audio/video providers** (gs-applabs/OpsisMediaSuite) — Retain Electron renderer, Node portable modules and creative tools. Add Linux build targets, Linux FFmpeg and LibVLC/portable playback provider, PipeWire/PulseAudio routing, device detection, MPRIS, native file dialogs and audio permissions. DirectShow, Equalizer APO and Windows native player remain Windows; no mandatory system-wide DSP or codec without rights/availability. Keep existing session owner.
  - Acceptance: Play real local audio/video, convert formats, sync subtitles, photo edits, collage and export on tested Linux systems, verify codecs and audio endpoints; package sandbox preserved. Windows native playback regression.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-08 · P1 · Kombos Linux agent workspace** (gs-applabs/Kombos) — Extract portable gateway, projects, presets and usage logic; Avalonia front end. Replace DPAPI with Secret Service/KWallet when available or user-controlled encrypted store, System.Speech with admitted local speech provider, Windows shell/Office integration with capability-based equivalents. Respect plugin platform and consent; no mandatory cloud.
  - Acceptance: Local/remote approved model workflows, projects, secure storage, plugin failure handling and explicit permissions tested; no cross-OS secret leakage.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-09 · P1 · News Crawler Linux reader and desktop integration** (gs-applabs/OpsisNewsCrawler) — Reuse existing net11.0 core, providers, archive, caches and feed contracts. Avalonia desktop and optional ticker/notification/tray adapters via desktop-approved APIs; portable HTTP, storage and WebView alternative only if needed. No Windows taskbar emulation claim.
  - Acceptance: Actual feed/weather/markets using admitted free sources, archive, refresh, notification and offline fallback across tested desktops; no invented provider data.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-10 · P1 · Chronikologio Linux cultural calendar** (gs-applabs/san-shmera) — Reuse existing portable core, ICS, cultural atlas and museum data. Avalonia desktop, portable fonts/render/export, native notification and calendar integration where supported; Linux plugin adapter shares feed contract.
  - Acceptance: Real offline calendar, Greek/Cyprus holidays, historical content, atlas/museum, ICS, timezone and locale on Linux, existing data integrity and rights preserved.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-11 · P1 · HELLENIKA / ancient Greek literature Linux reader** (gs-applabs/HELLENIKA) — Reuse existing canonical corpus and translation/editorial tooling. Extract portable reader/services, Avalonia and Linux-compatible WebP/PDF/font rendering, polytonic search, parallel text, annotations, A5 export and installer content packages. If Ancient Greek Literature is a distinct product/repo, locate exact owner under LNX-14; do not assume or duplicate it.
  - Acceptance: Actual full rights-cleared corpus offline, Greek/polytonic typography, search, translation alignment, notes, exports and installed content gauges match Windows, no missing works or placeholder data.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-12 · P1 · World Literature Linux reader** (gs-applabs/Pagkosmia-Logotechnia-App) — Reuse canonical public reader corpus, exact R260 recovery and existing publication/translation tooling; share portable reader infrastructure with HELLENIKA where already compatible. Avalonia/Linux rendering, portable alternative to WebView2, annotations, complete collection updates and offline A5/EPUB where already approved. No second private/public corpus owner.
  - Acceptance: Actual rights-cleared corpus and complete collections readable/exportable offline, source and translation hashes, bookmarks round trip, fonts and pagination validated against Windows.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-13 · P1 · ENFIA Pro Linux desktop** (gs-applabs/EnfiaPro) — Extract existing tax/E9 rules, calculator, legal source library and project model; Avalonia UI, Linux-compatible PDF/OCR/Excel paths and secure local file handling. No separate calculator, no invented rules, no automatic AADE submission; owner publication gate preserved.
  - Acceptance: Identical deterministic tax results for same reviewed rule versions/input, actual E9 imports/exports and document reading with Greek text; legal and owner approval still required.
  - Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03
- **R45-LNX-14 · P0 · Remaining application discovery and Linux scope** (gs-applabs/gs-applabs) — Locate exact repository, ownership and current product scope without assuming it is absent or complete. Windows-specific ERP desktop automation cannot be mirrored natively if vendor lacks Linux client/API: deliver approved portable scheduling/import preparation, supported vendor API or Windows bridge as applicable, explicitly mark remote Windows dependency; no fake native SoftOne runtime. MotionDesk reuse existing cinematic owner where appropriate. Apply same universal Linux admission to any recovered active product, no archive reactivation.
  - Acceptance: Exact source and vendor/platform evidence, owner-approved product-specific Linux capability and acceptance matrix; if unlocated or vendor-restricted, explicit blocked state, not silent exemption or completion. No new product without owner approval.
  - Dependencies: R45-GOV-01, R45-GOV-04

## Mandatory native OS coexistence and future redesign

[Native OS coexistence specification and build/source watchlist](NATIVE-OS-COEXISTENCE.md). All 65 records now require native/GS/third-party ownership disposition for applicable overlapping functions. Preserve user choice (Auto, native, GS, Off), one active owner per proven resource scope, existing ShellAuthorityManager and GearWin ViVeTool owners, documented API capability evidence, explicit opt-in handoff, crash-safe recovery and measured resource/compatibility acceptance. No duplicate daemon, renderer, scheduler, DSP or hooks; unknown owner fails closed. Native video/day-night wallpapers remain reported experiments as of 2026-12-17; no automatic flag mutation or unsupported theme/COM writes. Reassess OS releases and future native parity before implementation and release, and retain/delegate/extend/isolate/retire redundant backends only with evidence. Linux native providers follow same contract. No task count increase or activation; existing R4.1 obligations remain in R4.1.

## Measurement and handoff
All 65 retained candidates/gates are draft, not started; zero implementation/certification credit and no measured progress. Maintain independent accepted-scope code, content, visual, legal/rights and certification denominators after delta audit; no averaging or fabricated uplift. For each pass record exact commit/tree, changed paths, dependencies, scope delta, real tests, blocked external gates and user-facing evidence. Suggested baseline-relative targets (not commitments): 20% lower cold-start time, 15% lower idle memory where feasible, no regression in existing core paths, 100% traceability for distributed corpus/asset/rule records. Freeze target hardware and workload first; no artificial denominator inflation. ChatGPT proposes/implements approved code/visual/editorial scope per assigned ownership; Claude independent testing/final certification per owner-approved handoff; no change to R4.1 assignments. P0 must be approved before R4.5 becomes active. Numerical pilots are feasibility checks, not final content acceptance. Whole collections and all admitted works must be complete. See PRODUCTION-AND-SOURCES.md.

## Final planning status
65 unique active-plan records (51 reconciled enhancement candidates/gates + 14 mandatory Linux work packages), 4 retired aliases, 0 implemented or certified under R4.5. Finalized planning does not authorize execution. All proposals still require final R4.1 baseline reconciliation, free-source feasibility and real acceptance. No R4.1 change.
