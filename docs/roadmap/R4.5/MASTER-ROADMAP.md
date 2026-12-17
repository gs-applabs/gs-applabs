# GS APP LABS — MASTER ROADMAP 4.5

**DRAFT / INACTIVE — 2026-12-17 — NEXT GENERATION EXPERIENCE & CONTENT EXPANSION**

## Authority & activation gate
R4.1 remains the sole active master. R4.5 is a proposed future roadmap, not a task dispatch, not a release approval, and not a replacement of any current obligation. Interpret the owner's repeated “4.5” as intended “4.1” for the prerequisite; confirm explicitly at activation. No implementation, CI dispatch, automated agent execution, new dependency admission, production pin promotion or release under R4.5 before all R4.1 work is closed with evidence, content/legal/physical gates approved, and explicit owner authorization. An unresolved R4.1 task stays in R4.1, never reclassified as new work. This draft is isolated on a separate branch; do not merge into the live execution registry automatically.

## Evidence and limits
Reviewed current R4.1 MASTER-ROADMAP.md (blob 9a30bd534824b57c047520eb9d1db7197575b45e), TASKS.json (103 workstreams, 104 legacy packages/312 criteria, 20 reader requirements), current GitHub inventory (16 repositories), product READMEs and product guides. Selected source/commit diff samples: Opsis 18be09c, GearWin 852e0bc, Media Suite 0ae3910, EnfiaPro fc5f0b5, Chronikologio a9b8651, Opsis.UI a9c45ab, HELLENIKA 00d457a, PGK 5c1ca4d. Connector code search returned no matches for targeted queries; this is not a full source or branch audit. The R4.1 ledger itself explicitly states its 539 branch-name inventory is not a full source audit. All ideas are prospective deltas requiring exact final-R4.1 source reconciliation. No claim of current implementation absence, completion, or certification.

## Scope and principles
One canonical producer per capability, one reader foundation where appropriate, no parallel shell/renderer/data ownership. Preserve .NET 11 baseline unless separately authorized; Media Suite retains existing Electron/native boundaries. No new independent application required. Archived OpsisAppearance, OpsisMediaPlayerPro and Opsis.UI are read-only; Opsis.UI-public is canonical. Private Pagkosmia-Logotechnia is recovery-only; public application remains canonical and content distribution must pass rights review. Educational repository excluded. SoftOne Scheduled Importer and MotionDesk Studio are unlocated in R4.1; conditional discovery only, no execution or completion credit until exact repo and owner approval. ENFIA publication remains owner-gated; no legal or tax certification inferred. No mandatory cloud, no unconsented AI data transfers, no automatic privileged modifications, no fabricated or copied proprietary assets. Preserve existing file history and current product scopes.

## Owner amendment — production and editorial priority

R4.5 must deliver actual user-facing products and substantial content from accessible free sources, not previews, prototypes, sparse collections or unavailable paid services. The existing R4.1 obligations (including ongoing translation and philological completion) remain in R4.1 and cannot be delayed by this draft. Persistent GS Corpus Vault (LIT-01) and shared translation/philology production tooling are the first P1 priorities after P0; both reader applications reuse the pipeline, and ancillary reader enhancements wait for complete translations. R45-GOV-04 applies to every package. See [production and source plan](PRODUCTION-AND-SOURCES.md). No claimed access to physical GPU or external renderer; availability must be proved before admission. No new R4.5 implementation now.

## Delivery sequence
P0: activation, exact-tree delta audit and baselines. P1: high-value existing workflow enhancements and shared capabilities. P2: curated content and advanced experiences. P3: optional ambient/creative features after measured product benefit. Every task has acceptance criteria and an independent closure gate. Existing R4.1 features (shell picker, Aero restoration, Windhawk, core cinematic renderer, ticker/dedup, cultural atlas, parallel reader, basic glossary/search, 0.7 integration, intro/splash, release catalog) are explicitly not new R4.5 tasks. Upgrade only incremental features, not reimplementation. If a candidate already exists in the final baseline, mark covered, link evidence and remove duplicate scope; partial overlap retains only the delta.

## Proposed work packages (55)

### UI

- **R45-UI-01 · P1 · Adaptive density & typography** (gs-applabs/Opsis.UI-public) — Ενιαία κλίμακα Compact/Comfort/Reading ανά μέγεθος οθόνης, με ανεξάρτητη προσαρμογή κειμένου.
  - Acceptance: Οι ίδιοι semantic tokens αποδίδονται σε WPF/WinForms/CSS, χωρίς αποκοπή στο 100–200% DPI.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-UI-02 · P1 · Motion language** (gs-applabs/Opsis.UI-public) — Βιβλιοθήκη διακριτικών μεταβάσεων με interruption, reduced motion και προσαρμογή ισχύος.
  - Acceptance: Τα animation ακυρώνονται ομαλά, reduced motion παρακάμπτει μη ουσιώδη κίνηση, χωρίς δεύτερο renderer.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-UI-03 · P1 · Cinematic Director** (gs-applabs/Opsis.UI-public) — Production Cinematic Director: υπάρχων engine, deterministic timeline, πραγματικές 3D/2.5D σκηνές και batch render μέσω υπάρχοντος renderer ή Blender CLI/FFmpeg ως εξωτερικά εργαλεία παραγωγής, όχι δεύτερος runtime. Ελεύθερα/πρωτότυπα assets, σταθερή κάμερα/καιρός/φωτισμός, offline reproducible scene recipes.
  - Acceptance: Πραγματικό end-to-end rendered video και source pack, frame count/PTS/resolution μέσω ffprobe, visual temporal and loop review, no fake motion or upscaled native label, tested OPSIS playback, CPU/GPU/power budget, no mandatory subscription. Full UHD60/30–60s target subject to actual R4.1 contract and hardware; lower tiers explicitly labeled, not substitute for required target.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-UI-04 · P2 · Accessible design playground** (gs-applabs/Opsis.UI-public) — Διαδραστικός κατάλογος controls με states, contrast simulator, DPI preview και export θεμάτων.
  - Acceptance: Κάθε εγκεκριμένο control εμφανίζει states και accessibility metadata, με exact version contract.
  - Dependencies: R45-GOV-01, R45-GOV-04

### OPS

- **R45-OPS-01 · P1 · Contextual workspaces** (gs-applabs/Opsis) — Προφίλ εργασίας/παιχνιδιών/ανάγνωσης με κανόνες οθόνης, τροφοδοσίας και εφαρμογής· συντονισμός υπαρχόντων shell/profile owners.
  - Acceptance: Προεπισκόπηση αλλαγών, ατομική εφαρμογή, undo και offline fallback, χωρίς αυθαίρετο shell switch.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-02 · P1 · Explorer research workspace** (gs-applabs/Opsis) — Εικονικές συλλογές αρχείων, tags, saved queries, side-by-side previews και project boards πάνω στον υπάρχοντα Explorer Studio.
  - Acceptance: Καμία μετακίνηση αρχείου χωρίς εντολή· ακριβής αναζήτηση και ανάκτηση συλλογών μετά από restart.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-03 · P1 · Living Worlds gallery** (gs-applabs/Opsis) — Living Worlds — 24 πλήρεις πρωτότυπες τελικές σκηνές, 4 ανά 6 θεματικές συλλογές. Δημιουργία static UHD και πραγματικής animation, όχι web εικόνες/μακέτες. Original/free assets with recorded license; GPU/CPU render route and offline delivery using existing gallery.
  - Acceptance: 24/24 admitted gallery entries only after native 3840×2160 static, playable 30–60s FHD60 and UHD60 when required by admitted baseline, preview, fallback, recipe/source and manifest SHA256. ffprobe verifies frames/PTS; visual inspection verifies actual distinct motion, continuity, seams, no watermarks, no duplicated assets. Real install/playback/resource evidence, no placeholder. If GPU unavailable, mark blocked; do not claim final product. Lower quality tiers are optional and labeled.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-UI-03
- **R45-OPS-04 · P2 · Personalization Studio** (gs-applabs/Opsis) — Δημιουργία δικού σου theme recipe: wallpaper, accent, chrome, widgets, preview πριν από εφαρμογή, shareable pack.
  - Acceptance: Round-trip export/import χωρίς κρυφά paths ή εκτελέσιμο κώδικα· ο χρήστης εγκρίνει κάθε αλλαγή.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-05 · P2 · Spatial desktop** (gs-applabs/Opsis) — Οπτικός χάρτης πολλαπλών monitors, ζώνες ανά virtual desktop, μεταφορά layout μεταξύ διαφορετικών αναλύσεων.
  - Acceptance: Πιλοτικά 1/2/3 monitors και αλλαγή DPI/αποσύνδεση χωρίς offscreen παράθυρα.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-OPS-06 · P3 · Ambient dashboard** (gs-applabs/Opsis) — Παραμετροποιήσιμο dashboard ημερήσιου briefing και focus sessions από υπάρχοντα widget feeds, χωρίς δεύτερο data owner.
  - Acceptance: Εμφανίζει πηγή/ώρα ανανέωσης, pause ανά feed, graceful offline και opt-in.
  - Dependencies: R45-GOV-01, R45-GOV-04

### GW

- **R45-GW-01 · P1 · PC health history** (gs-applabs/GearWin) — Χρονοσειρές θερμοκρασίας, boot, δίσκου, RAM και συμβάντων, baseline ανά μηχάνημα και τεκμηριωμένες ανωμαλίες.
  - Acceptance: Ο χρήστης ορίζει retention, εμφανίζεται confidence/unknown και δεν γίνεται αυθαίρετη διάγνωση.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-02 · P1 · Maintenance planner** (gs-applabs/GearWin) — Συστάσεις με κόστος χρόνου, impact, prerequisites, dry-run, παράθυρο συντήρησης και rollback plan.
  - Acceptance: Καμία privileged αλλαγή χωρίς consent και έλεγχο owner· audit trail πριν/μετά.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-03 · P2 · Performance laboratory** (gs-applabs/GearWin) — Επαναλήψιμα benchmarks εκκίνησης, CPU/GPU/δίσκου και frame pacing με σύγκριση πριν/μετά.
  - Acceptance: Ίδιες συνθήκες και μεθοδολογία, export με metadata, θερμικά όρια και ακύρωση.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-04 · P2 · Storage intelligence** (gs-applabs/GearWin) — Treemap, εντοπισμός μεγάλων αρχείων και πιθανών διπλοτύπων με hash, ταξινόμηση ανά ηλικία/τύπο.
  - Acceptance: Read-only scan default· καμία αυτόματη διαγραφή, junction-safe, recycle/quarantine όπου υποστηρίζεται.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GW-05 · P2 · Migration readiness** (gs-applabs/GearWin) — Αναφορά συμβατότητας μεταφοράς σε νέο PC: εφαρμογές, ρυθμίσεις, drivers και recoverable manifest.
  - Acceptance: Δεν αποκαλύπτονται credentials ή license keys· επιλεκτική δοκιμή restore σε fixture.
  - Dependencies: R45-GOV-01, R45-GOV-04

### MED

- **R45-MED-01 · P1 · Unified media library** (gs-applabs/OpsisMediaSuite) — Τοπική βιβλιοθήκη μουσικής/βίντεο/φωτογραφιών, έξυπνες λίστες, metadata conflicts, duplicate candidates και watch folders.
  - Acceptance: Ευρετήριο χωρίς αλλαγές originals, incremental rescan, δικαιώματα και offline λειτουργία.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-02 · P1 · Listening profiles** (gs-applabs/OpsisMediaSuite) — Calibration ανά endpoint/ακουστικά, loudness normalization, A/B presets και σαφής ένδειξη clipping.
  - Acceptance: Μετρήσιμη σύγκριση loudness και latency, limiter ασφαλής, no hidden gain.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-03 · P2 · Video & subtitle studio** (gs-applabs/OpsisMediaSuite) — Μη καταστροφική timeline για trim/chapters, waveform, subtitle alignment και batch recipes.
  - Acceptance: Originals διατηρούνται, timebase/Unicode round-trip, preview και ακυρώσιμο export.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-04 · P2 · Photo workflow** (gs-applabs/OpsisMediaSuite) — Μη καταστροφικό RAW/HEIC/ICC μόνο αν δεν έχει ήδη καλυφθεί από R4.1· νέα virtual copies, histogram, soft proof και contact sheets.
  - Acceptance: Μηδενική μεταβολή originals, διατήρηση metadata και color profile όπου υποστηρίζεται, σαφείς περιορισμοί codec.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-MED-05 · P3 · Media creation packs** (gs-applabs/OpsisMediaSuite) — Πρωτότυπα visualizers, collage collections, title cards, photo slideshows και reusable export presets.
  - Acceptance: Πιλοτικά 20 assets με provenance και deterministic recipe export, χωρίς νέα δεύτερη DSP/renderer βάση.
  - Dependencies: R45-GOV-01, R45-GOV-04

### KOM

- **R45-KOM-01 · P1 · Workflow canvas** (gs-applabs/Kombos) — Οπτικός συντάκτης πολυβηματικών flows με typed inputs/outputs, human approvals, retry, checkpoints και templates.
  - Acceptance: Replay dry-run, explicit consent πριν από external writes, branch/error handling και cost cap.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-02 · P1 · Local project knowledge** (gs-applabs/Kombos) — Επιλεκτικό local RAG από φακέλους με citations, incremental indexing, αποκλεισμούς και διαγραφή index.
  - Acceptance: Καμία αυτόματη αποστολή αρχείων σε cloud· citations επαληθεύσιμα και purge tested.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-03 · P2 · Model evaluation lab** (gs-applabs/Kombos) — Συγκριτική αξιολόγηση providers με κοινά prompts, latency, κόστος, output quality και privacy policy.
  - Acceptance: Μετρήσεις από actual calls, όχι εικονικά scores· secrets redacted, budget respected.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-KOM-04 · P2 · Agent template gallery** (gs-applabs/Kombos) — Επιμελημένα workflows για ERP/reporting, coding, ανάγνωση, research και προσωπική παραγωγικότητα.
  - Acceptance: Πιλοτικά 15 templates με scopes, εκτιμώμενες ανάγκες, dry-run, ασφαλή default και version history.
  - Dependencies: R45-GOV-01, R45-GOV-04

### NEWS

- **R45-NEWS-01 · P1 · Story evolution** (gs-applabs/OpsisNewsCrawler) — Ομαδοποίηση συναφών άρθρων σε evolving stories με χρονογραμμή, πηγές, διαφοροποίηση γεγονότος/δημοσίευσης, corrections.
  - Acceptance: Δεν συγχωνεύονται διαφορετικά γεγονότα· επιθεώρηση clusters και manual split/merge.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-NEWS-02 · P1 · Personal editorial desk** (gs-applabs/OpsisNewsCrawler) — Θεματικοί φάκελοι, watchlists οντοτήτων, read-later, briefing επιλογών και τοπικό αρχείο.
  - Acceptance: Opt-in personalization, source attribution, no invented headlines, feed timestamps.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-NEWS-03 · P2 · Market intelligence views** (gs-applabs/OpsisNewsCrawler) — Συγκριτικοί δείκτες, overlays, event markers και watchlist dashboard με freshness/market-status.
  - Acceptance: Σαφές delayed/real-time label, currency/timezone/source, no investment recommendation.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-NEWS-04 · P2 · Weather & civic briefing** (gs-applabs/OpsisNewsCrawler) — Πολυήμερη σύγκριση τοποθεσιών, confidence alerts και ενιαία ημερήσια παρουσίαση πολιτισμού από Χρονικολόγιο.
  - Acceptance: Alerts με πραγματική πηγή, stale/offline label, καμία επανάληψη τίτλου Σαν Σήμερα ανά κάρτα.
  - Dependencies: R45-GOV-01, R45-GOV-04

### CHR

- **R45-CHR-01 · P1 · Historical knowledge graph** (gs-applabs/san-shmera) — Σχέσεις προσώπων/τόπων/γεγονότων/εποχών πάνω στον υφιστάμενο πολιτιστικό άτλαντα.
  - Acceptance: Stable IDs, citations, alias normalization, ambiguous entity review και μη καταστροφική συγχώνευση.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-02 · P1 · Interactive historical journeys** (gs-applabs/san-shmera) — Θεματικές διαδρομές όπως αρχαία Ελλάδα, Βυζάντιο, 1821, νεότερη Ευρώπη, επιστήμη και τέχνη.
  - Acceptance: Πιλοτικά 12 επιμελημένες διαδρομές με πηγές και χρονική/γεωγραφική αβεβαιότητα.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-03 · P2 · Calendar & heritage packs** (gs-applabs/san-shmera) — Δεύτερο επίπεδο θεματικών πολιτιστικών ημερολογίων και τοπικής ιστορίας Ελλάδας/Κύπρου.
  - Acceptance: Πιλοτικά 6 θεματικά packs, ελεγμένα δικαιώματα και ημερομηνίες, χωρίς duplicate event IDs.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-CHR-04 · P2 · Museum mode** (gs-applabs/san-shmera) — Διαδραστικές εκθέσεις ημέρας/εποχής, galleries, quizzes και offline παρουσιάσεις.
  - Acceptance: Πιλοτικά 8 εκθέσεις, license/attribution ανά asset, προσβάσιμη ανάγνωση και export.
  - Dependencies: R45-GOV-01, R45-GOV-04

### HEL

- **R45-HEL-01 · P1 · Philology laboratory** (gs-applabs/HELLENIKA) — Φιλολογικό εργαστήριο ως εργαλείο παραγωγής, όχι μόνο reader: alignment, ονοματολογία, μορφολογία και συντακτικά βοηθήματα με evidence, terminology memory, context packs, compare-and-edit πάνω στον πρωτότυπο αρχαίο λόγο.
  - Acceptance: Δείγμα διαφορετικών ειδών (πεζός, ποίηση, τεχνικός λόγος), 100% passage IDs, source hashes and review ledger; no fabricated morphology or skipped lines; reviewer decisions traceable.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-02
- **R45-HEL-02 · P2 · Critical witness comparison** (gs-applabs/HELLENIKA) — Νόμιμες παράλληλες μαρτυρίες για δύσκολα χωρία και δεύτερο πέρασμα επιμέλειας, όχι νέα κριτική έκδοση χωρίς πλήρη και προσπελάσιμα δεδομένα. Προτεραιότητα στην παραγωγή μετάφρασης.
  - Acceptance: Πηγές pinned και προσπελάσιμες offline, σαφής διάκριση έκδοσης/παραλλαγής/ερμηνείας, no invented variants, no paid corpus dependency. Reader extras after translation targets.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-03
- **R45-HEL-03 · P1 · New complete corpora** (gs-applabs/HELLENIKA) — Πληρότητα μεταφρασμένου corpus: πρώτα ολοκλήρωση όλων των υποχρεώσεων R4.1 μέσα στο R4.1, κατόπιν πλήρης απογραφή και κάλυψη νέου εγκεκριμένου corpus αρχαίας ελληνικής γραμματείας από Perseus/First1KGreek και επαληθευμένες ανοικτές εκδόσεις. Όχι όριο 5 έργων ή αποσπασματική επιλογή. Πλήρη έργα/βιβλία ανά συγγραφέα, αρχαίο κείμενο→νέα ελληνικά.
  - Acceptance: 100% of approved and accessible canonical passage inventory per admitted work; source alignment, faithful translation, philological review, per-book complete export, covers/back covers and illustrations per approved spec. Missing/fragmentary witnesses explicitly listed, never counted complete; source limits distinguish surviving fragments from omissions.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-04
- **R45-HEL-04 · P3 · Ancient Greek learning paths** (gs-applabs/HELLENIKA) — Εκπαιδευτικές διαδρομές και ασκήσεις μόνο μετά τις εγκεκριμένες προτεραιότητες μετάφρασης και επιμέλειας, με ουσιαστικό ελεύθερο corpus.
  - Acceptance: Πλήρης αυτοτελής κύκλος τουλάχιστον 10 μαθημάτων εφόσον υπάρχει επαρκής πηγή, verified answers, citations, accessible offline mode. Otherwise defer.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-HEL-03

### PGK

- **R45-PGK-01 · P3 · Comparative literature studio** (gs-applabs/Pagkosmia-Logotechnia-App) — Συγκριτική λογοτεχνία μόνο μετά την παραγωγή πλήρων νέων συλλογών και εφόσον τα κείμενα/συσχετίσεις επαρκούν.
  - Acceptance: Πραγματικές παραπομπές, πλήρης θεματική κάλυψη ορισμένου κύκλου, no fabricated links; defer rather than a small demo.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03
- **R45-PGK-02 · P2 · Reader editions** (gs-applabs/Pagkosmia-Logotechnia-App) — Σχολιασμένες εκδόσεις και ιστορικό πλαίσιο μόνο μετά την πλήρη έκδοση έργων της επιλεγμένης συλλογής.
  - Acceptance: Ξεχωριστή βαθμίδα σχολιασμού, no canonical alteration, source/rights evidence per note, spoilers opt-in.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03
- **R45-PGK-03 · P1 · Complete famous public-domain author collections** (gs-applabs/Pagkosmia-Logotechnia-App) — Νέες πλήρεις σειρές διάσημων συγγραφέων, όχι μεμονωμένα τυχαία έργα. Προτεραιότητα σε ολοκληρωμένους κύκλους Zola/Rougon-Macquart, Doyle/Holmes, Austen/6 novels, Dumas/Musketeers, Balzac/Comédie humaine, Verne/Voyages extraordinaires, Dickens/novels, Twain/Tom Sawyer-Huck Finn, με επιπλέον συγγραφείς μόνο μετά verified catalogue and delta audit. Εξαίρεση ήδη καλυμμένων τίτλων· συμπλήρωση ελλιπών σειρών όπου εφικτό. Original-language public-domain text preferred; new Greek translation, not modern copyrighted translations.
  - Acceptance: 100% of independently defined collection membership, originals lawfully redistributable in intended jurisdictions, full source editions acquired offline and hashed before starting. All works translated and philologically reviewed, cover/back cover/illustrations and A5/reader integration. No cap of 8 titles; no paid API or licensed modern translation; no collection labelled complete until every approved title accepted. Source gaps block collection, not silently shrink it.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-04
- **R45-PGK-04 · P3 · Reading clubs & accessible editions** (gs-applabs/Pagkosmia-Logotechnia-App) — Reading clubs and accessible editions only after complete author collections, full coherent reading packs and free source rights.
  - Acceptance: At least 10 useful complete packs or defer; valid accessible EPUB where supported; no mandatory cloud.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-PGK-03

### ENF

- **R45-ENF-01 · P1 · Property portfolio analytics** (gs-applabs/EnfiaPro) — Ιστορική εξέλιξη επιβαρύνσεων ανά ακίνητο/δικαίωμα/έτος και explainable variance waterfall.
  - Acceptance: Κάθε ποσό traceable σε versioned inputs/rules· μη διαθέσιμα δεδομένα δεν γίνονται μηδέν.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-02 · P1 · Scenario laboratory** (gs-applabs/EnfiaPro) — Σύγκριση υποθετικών αλλαγών ποσοστού, δικαιώματος, επιφάνειας, χρόνου και documented rules, χωρίς υποβολή.
  - Acceptance: Original portfolio immutable, σαφή υπόθεση και διαφορά, official cases reviewed by qualified reviewer.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-03 · P2 · Property evidence dossier** (gs-applabs/EnfiaPro) — Ελεγχόμενος συσχετισμός εγγράφων/παραστατικών/χαρτών και audit pack ανά ακίνητο, με local encryption.
  - Acceptance: Αρχικά αρχεία ανέπαφα, source/date/hash, export με redaction και no automatic legal conclusion.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-ENF-04 · P2 · Data quality workbench** (gs-applabs/EnfiaPro) — Έλεγχος ασυνέπειας μεταξύ ετών/πηγών, explainable suggested corrections και comparison views.
  - Acceptance: Μόνο επιβεβαιωμένες διορθώσεις από χρήστη· no fabricated values, no automatic AADE submission.
  - Dependencies: R45-GOV-01, R45-GOV-04

### WEB

- **R45-WEB-01 · P1 · Interactive product tours** (gs-applabs/gs-applabs) — Περιηγήσεις με πραγματικά screenshots, capability map και συγκρίσεις εκδόσεων ανά προϊόν.
  - Acceptance: Διαχωρισμός διαθέσιμων/preview, captions, light/dark, no false certification claims.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-WEB-02 · P2 · Content discovery** (gs-applabs/gs-applabs) — Δημόσιος κατάλογος μόνο εγκεκριμένων wallpapers, βιβλίων, θεματικών εκθέσεων και media packs με filters και release manifests.
  - Acceptance: No private corpus or unapproved assets, hashes, licenses, accessibility και mobile layout.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-WEB-03 · P2 · Support & feedback hub** (gs-applabs/gs-applabs) — Ενιαία βάση γνώσεων, guided troubleshooting, opt-in issue export και δημόσιος status/changelog πίνακας.
  - Acceptance: Καμία διαβίβαση personal data χωρίς review, reproducible versioned help, no forced registration.
  - Dependencies: R45-GOV-01, R45-GOV-04

### GOV

- **R45-GOV-01 · P0 · R4.5 activation & delta audit** (gs-applabs/gs-applabs) — Μετά το πλήρες R4.1 closure, exact-tree delta audit, baseline, feasibility/free-source gate για κάθε πακέτο. Καμία μετάθεση εκκρεμότητας R4.1 στο R4.5.
  - Acceptance: Ρητή έγκριση owner, R4.1 πλήρως αποδεκτό, πραγματικά προσπελάσιμη πηγή/άδεια/όγκος, end-to-end μικρό δοκιμαστικό παραγωγής με εργαλεία χωρίς υποχρεωτική πληρωμή, διαθέσιμο execution hardware, κόστος/χρόνος και πλήρης κατάλογος παραδοτέων. Όσα δεν περνούν αποκλείονται ή ανασχεδιάζονται πριν από ανάπτυξη.
  - Dependencies: R4.1 closure and owner approval
- **R45-GOV-02 · P1 · Cross-app personal workspace** (gs-applabs/gs-applabs) — Προαιρετικό φορητό profile manifest για theme, favorites, approved links και επιλεκτικά backups· deep links μεταξύ εφαρμογών.
  - Acceptance: Κάθε εφαρμογή διατηρεί data ownership· encrypted/export opt-in, no implicit sharing of tax or AI data.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GOV-03 · P1 · Quality and sustainability budgets** (gs-applabs/gs-applabs) — Ανεξάρτητα baseline/target measurements για launch, memory, UI responsiveness, resource usage, accessibility και regressions.
  - Acceptance: Μηδενικά νέα critical blockers, exact reproducible evidence, product-specific targets validated after baseline.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-GOV-04 · P0 · Free-source & feasibility admission** (gs-applabs/gs-applabs) — Mandatory gate for every task: source availability/rights, full coverage, actual toolchain/hardware, realistic execution and delivery path, no mandatory paid API/subscription. If free alternative is insufficient, defer rather than deliver a thin sample.
  - Acceptance: Source manifest pinned, license terms and derivative/redistribution conditions, offline cache or lawful provider plan, quantified coverage, real end-to-end pilot plus cost/resource budget; no mock result as final.
  - Dependencies: R45-GOV-01

### LIT

- **R45-LIT-01 · P1 · GS Corpus Vault — persistent shared offline acquisition and exact-byte cache** (gs-applabs/HELLENIKA) — Acquire each approved source once; persistent configurable local SSD/HDD vault plus GitHub rights-cleared small immutable text shards and manifests for cross-session access. Reuse existing corpus/importer owners and R260 bytes. Raw immutable objects content-addressed SHA256, normalized UTF-8/TEI, SQLite FTS5 index, exact source editions/CTS IDs, offsets, checkpoints, rights allowlist, no network on cache hit. Pin public snapshots; Project Gutenberg official catalog and mirror acquisition, no main-site scraping. Incremental refresh only by explicit version diff. Backup and restore; no assumed direct access to user's PC or persistent chat sandbox.
  - Acceptance: First admission checks file-level rights, actual byte count/free space and representative whole-work retrieval in both apps; cache-hit source network requests=0, exact raw and normalized hash match, stable IDs and reader-active R260 preserved, no duplicates, recovery from missing/corrupt shard via manifest without manual source reread. GitHub only small text shards and manifests (proposed 1–8 MiB per shard, prefer smaller connector-readable chunks; test exact readback); no ZIP >100 MiB in ordinary Git, no LFS fees without approval, no private or unlicensed publication. Local path configurable, initial 20 GB budget proposal for text only, not measured size. User PC execution requires explicit available local environment; GitHub fallback persists across chats. Record actual storage and cache hit-rate; test offline restore and atomic sync. No corpus download under inactive R4.5.
  - Dependencies: R45-GOV-01, R45-GOV-04
- **R45-LIT-02 · P1 · Translation production accelerator** (gs-applabs/HELLENIKA) — One reusable packet schema and editorial tools adopted by both libraries: context windows across chapter boundaries, character/name/term registry, accepted translation memory exact and fuzzy suggestions only, parallel non-overlapping work leases, immutable source hashes, resume/checkpoints, atomic merge to existing canonical data. Ancient Greek directly to modern Greek; PGK original language directly to Greek.
  - Acceptance: Benchmark at least 3 representative works per library on approved baseline; accepted source words/hour and cost per 1000 accepted words, not generated tokens. Proposed 2x throughput target with no quality regression; verify no skipped lines, no conflicting writes, no unauthorized reuse. No paid dependency; local tools for preprocessing/validation, existing user-authorized ChatGPT sessions for translation, optional models only if license/resources proven.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-01
- **R45-LIT-03 · P1 · Philological quality pipeline and targeted re-review** (gs-applabs/Pagkosmia-Logotechnia-App) — Shared review protocol consumed by both libraries: structural validators 100% of passages, source-vs-translation semantic review 100% per accepted book, names/numbers/negation/references/omissions checks, risk-prioritized second review, versioned reviewer decisions and audit. AI assistance not independent human certification.
  - Acceptance: Blind stratified comparison with previous accepted baseline; no critical omissions/inversions, 100% required sections source-aligned, unresolved critical issues block work. Measure accepted reviewed words/hour and error rates; distinguish automated checks, ChatGPT philological review and any external/human review, no false certification. No sampling substitutes for full primary editorial review.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-02
- **R45-LIT-04 · P1 · Complete collection publishing factory** (gs-applabs/Pagkosmia-Logotechnia-App) — Reusable production pipeline with book manifest, chapter structure, approved translation, covers/back covers, recurring character visual bible, illustrations, reader ingestion, offline packages, exports and checksums; both apps reuse approved contract and existing reader tooling.
  - Acceptance: Whole collection delivery with per-book proof, no drafts exposed as complete; source and image rights verified, real reader/export/installer checks, rollback and incremental content bundles.
  - Dependencies: R45-GOV-01, R45-GOV-04, R45-LIT-03

## Measurement and handoff
All 55 tasks are draft, not started; zero implementation/certification credit and no measured progress. Maintain independent accepted-scope code, content, visual, legal/rights and certification denominators after delta audit; no averaging or fabricated uplift. For each pass record exact commit/tree, changed paths, dependencies, scope delta, real tests, blocked external gates and user-facing evidence. Suggested baseline-relative targets (not commitments): 20% lower cold-start time, 15% lower idle memory where feasible, no regression in existing core paths, 100% traceability for distributed corpus/asset/rule records. Freeze target hardware and workload first; no artificial denominator inflation. ChatGPT proposes/implements approved code/visual/editorial scope per assigned ownership; Claude independent testing/final certification per owner-approved handoff; no change to R4.1 assignments. P0 must be approved before R4.5 becomes active. Numerical pilots are feasibility checks, not final content acceptance. Whole collections and all admitted works must be complete. See PRODUCTION-AND-SOURCES.md.
