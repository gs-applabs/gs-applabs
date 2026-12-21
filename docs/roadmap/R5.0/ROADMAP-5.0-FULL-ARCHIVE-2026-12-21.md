# GS App Labs — ROADMAP 5.0 | Πλήρες ενοποιημένο αρχείο

**21/12/2026 — Ενεργό ενιαίο πρότυπο R4.1 + R4.5 + R5.0.**

Στατικό αρχείο αναφοράς. Η ενεργή πηγή είναι [TASKS.json](TASKS.json), η αρχική R4.1 πηγή είναι [ακριβές snapshot](https://github.com/gs-applabs/gs-applabs/blob/95c990829e42e2f836c5c1bf50a9295c30903653/docs/roadmap/R4.1/TASKS.json). Οι μετρήσεις αφορούν συγκεκριμένα commits και όχι ενιαία πιστοποίηση εφαρμογών. 71/71 συντονιστικά πακέτα implemented=null, 0/71 certified. 100/100 ενεργές R4.1 εγγραφές codeComplete=null. Άγνωστο δεν σημαίνει ανύπαρκτο. Δεν υπολογίζεται αυθαίρετο ποσοστό συνολικής ανάπτυξης.

## 1. Συγχώνευση

| Μετρική | Πλήθος |
|---|---:|
| R5 αρχικές απαιτήσεις | 44 |
| R4.5 απαιτήσεις | 65 (38 mapped + 27 standalone) |
| R5 πακέτα συντονισμού | 71 |
| R5/R4.5 requirements | 109 |
| R4.1 εγγραφές | 103 (100 active/unverified, 3 read-only) |
| R4.1 legacy packages | 104 |
| R4.1 κριτήρια | 312 (303 ενεργά, 9 ιστορικά) |
| Reader requirements | 20 (38 app-specific gates, partial) |
| Web candidates | 22 |
| Native Linux | 14 |
| Media Suite Ultimate UX | 10 |

100% καταγεγραμμένη μεταφορά, όχι 100% ανάπτυξη. Κάθε αρχικό κριτήριο διατηρείται. Οι γονείς συντονισμού δεν αλλάζουν ιδιοκτήτη ή acceptance. Η διαγραφή PGK σε HOLD.

## 2. Στατιστικά ανά εφαρμογή

| Εφαρμογή | R4.1 ενεργές εγγραφές | R5 πακέτα ανά repo | Ιστορικά verified | Implemented-only | Unassessed | Ιστορικό evidenced | Τρέχουσα πλήρης αποδοχή |
|---|---:|---:|---:|---:|---:|---:|---|
| OPSIS Spectrum | 25 | 7 | 29/87 (33.33%) | 6 | 52 | 35/87 | Άγνωστη |
| GearWin | 6 | 6 | 8/18 (44.44%) | 1 | 9 | 9/18 | Άγνωστη |
| OPSIS Media Suite | 8 | 12 | 15/24 (62.50%) | 2 | 7 | 17/24 | Άγνωστη |
| Κόμβος | 6 | 4 | 10/18 (55.56%) | 1 | 7 | 11/18 | Άγνωστη |
| OPSIS News Crawler | 7 | 4 | 8/21 (38.10%) | 1 | 12 | 9/21 | Άγνωστη |
| Χρονικολόγιο | 4 | 4 | 9/18 (50.00%) | 1 | 8 | 10/18 | Άγνωστη |
| ENFIA Pro | 8 | 4 | 12/24 (50.00%) | 0 | 12 | 12/24 | Άγνωστη |
| HELLENIKA | 13 | 7 | 5/18 (27.78%) | 0 | 13 | 5/18 | Άγνωστη |
| Παγκόσμια Λογοτεχνία | 14 | 6 | 3/21 (14.29%) | 0 | 18 | 3/21 | Άγνωστη |
| OPSIS.UI / Cinematic | 2 | 8 | 16/18 (88.89%) | 1 | 1 | 17/18 | Άγνωστη |
| Ιστοσελίδα / διανομή | 2 | 9 | 0/9 (0.00%) | 0 | 9 | 0/9 | Άγνωστη |
| Διακυβέρνηση | 5 | shared | 2/27 (7.41%) | 0 | 25 | 2/27 | Άγνωστη |
| **Σύνολο** | 100 | 71 | 117/303 (38.61%) | 13 | 173 | 130/303 (42.90%) | Άγνωστη |

Ιστορικά verified δεν είναι σημερινά PASS. Τα 9 ιστορικά κριτήρια excluded, reader 38 gates και cinematic 55/75 δεν προστίθενται στα ποσοστά. Οι R5 ιδιοκτήτες συντονισμού περιλαμβάνουν δια-app υποχρεώσεις.

## 3. Ακριβή CI και πραγματική πρόοδος

### OPSIS Spectrum
- Repo: [Opsis](https://github.com/gs-applabs/Opsis); 163 branches; selected SHA [17ba2f5](https://github.com/gs-applabs/Opsis/commit/17ba2f52d7d4da2116c62f5b41594e341452b1e6).
- **Τεσταρισμένα:** Weather renderer 2/2 Windows jobs PASS; texture candidates in progress
- **Runs:** [50793731578](https://github.com/gs-applabs/Opsis/actions/runs/50793731578) PASS; [50793731714](https://github.com/gs-applabs/Opsis/actions/runs/50793731714) IN PROGRESS
- **Ολοκληρωμένα / scoped evidence:** 163/163 prior tree inventory; 117/278 unique Markdown retrievals; 52/52 capitals, 93/93 island image paths; 30 existing Studio scenes; not visual/rights acceptance
- **Εκκρεμή:** Interactive wallpapers, actual production textures/24 scenes, DeskZones parity, graphics remasters, 2K/4K, physical acceptance, UI and Linux

### GearWin
- Repo: [GearWin](https://github.com/gs-applabs/GearWin); 70 branches; selected SHA [3bb7ef3](https://github.com/gs-applabs/GearWin/commit/3bb7ef3d2687094ed7fa2de64d093b3b8d1b0a96).
- **Τεσταρισμένα:** 3012/3022 desktop; 117/117 migration; recovery and installer FAIL; snapshots/security PASS. Separate 9ede513 healthcheck 8/8 new tests, 3002/3011 desktop, 117/117 migration; full CI FAIL.
- **Runs:** [50793670641](https://github.com/gs-applabs/GearWin/actions/runs/50793670641) FAIL; [50793670690](https://github.com/gs-applabs/GearWin/actions/runs/50793670690) FAIL; [50793670664](https://github.com/gs-applabs/GearWin/actions/runs/50793670664) PASS; [50793670629](https://github.com/gs-applabs/GearWin/actions/runs/50793670629) PASS; [50789560870](https://github.com/gs-applabs/GearWin/actions/runs/50789560870) FAIL (separate feature)
- **Ολοκληρωμένα / scoped evidence:** v7.1.1 e5de23d: 10/10 workflows, 9/9 certification jobs, 2065 desktop and 117 migration tests; 300min modes. Exact original motherboard unchanged.
- **Εκκρεμή:** 10 latest failed tests: 5 Bloatware navigation, runtime protection, clipping, circular updater layout, localization, detached telemetry discovery. Reconcile feature, full native screenshot, SDIO, UWP/handles, physical/signed installer

### OPSIS Media Suite
- Repo: [OpsisMediaSuite](https://github.com/gs-applabs/OpsisMediaSuite); 73 branches; selected SHA [4fc2eb3](https://github.com/gs-applabs/OpsisMediaSuite/commit/4fc2eb3b07e2e25517fbc71f546cc69272951ec0).
- **Τεσταρισμένα:** 645/645 ledger; exact CI PASS. Separate 8bce198 source closure: no push/PR run found.
- **Runs:** [50668814636](https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/50668814636) PASS
- **Ολοκληρωμένα / scoped evidence:** v3.1.1 1f9cd67: 640/640, 4/4 workflows; updater fix and installer lifecycle; 144 feature destinations and 20 visualizer IDs baseline
- **Εκκρεμή:** UX-01–10, 20 distinct creative assets, host coexistence, Help, DPI, audio/print, R7, Linux

### Κόμβος
- Repo: [Kombos](https://github.com/gs-applabs/Kombos); 15 branches; selected SHA [cd8f1f1](https://github.com/gs-applabs/Kombos/commit/cd8f1f18774c30b5b4499896bf88ec9ba704ea0d).
- **Τεσταρισμένα:** 244/244 Windows tests; product snapshots PASS
- **Runs:** [50659489023](https://github.com/gs-applabs/Kombos/actions/runs/50659489023) PASS; [50659489015](https://github.com/gs-applabs/Kombos/actions/runs/50659489015) PASS
- **Ολοκληρωμένα / scoped evidence:** Close-state safeguard and deferred close source; prior R7 and 57 installer checks scoped
- **Εκκρεμή:** Real 15 workflows, permissions, model/connector cost, provider, shared UI and Linux

### OPSIS News Crawler
- Repo: [OpsisNewsCrawler](https://github.com/gs-applabs/OpsisNewsCrawler); 80 branches; selected SHA [e0769c9](https://github.com/gs-applabs/OpsisNewsCrawler/commit/e0769c937a883d2fa8c289c6749f4a573b75c2a8).
- **Τεσταρισμένα:** 909/909 core + 124/124 plugin = 1033/1033; installer PASS
- **Runs:** [50659186517](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/50659186517) PASS; [50659186732](https://github.com/gs-applabs/OpsisNewsCrawler/actions/runs/50659186732) PASS
- **Ολοκληρωμένα / scoped evidence:** 15 exact existing files reused, test-data isolation and existing icon
- **Εκκρεμή:** Authorized feeds, macro series, source provenance, GDELT admission, UI/native, actual release

### Χρονικολόγιο
- Repo: [san-shmera](https://github.com/gs-applabs/san-shmera); 62 branches; selected SHA [49b65ff](https://github.com/gs-applabs/san-shmera/commit/49b65ff56845b67d94a3eec3fdce56d7956744ec).
- **Τεσταρισμένα:** No push/PR run found at selected head. Older fdd7347c26d4726e2b2292f0b40fabc04edd7efa: 11/11 PR workflows; 531 core + 98 plugin, additional scoped commands not summed.
- **Runs:** [50646902875](https://github.com/gs-applabs/san-shmera/actions/runs/50646902875) PASS (older head)
- **Ολοκληρωμένα / scoped evidence:** Existing calendar/atlas, prior exact ICS/media/installer gates
- **Εκκρεμή:** Licensed sources, transfer head acceptance, real 12 journeys/6 collections/8 exhibitions conditional, no empty encyclopedia

### ENFIA Pro
- Repo: [EnfiaPro](https://github.com/gs-applabs/EnfiaPro); 8 branches; selected SHA [7c96268](https://github.com/gs-applabs/EnfiaPro/commit/7c96268597f5509209f82bd5e76c533cf6b2a001).
- **Τεσταρισμένα:** 1018/1018 release ledger; exact three listed runs PASS; Sandbox install/upgrade/uninstall PASS
- **Runs:** [50466554390](https://github.com/gs-applabs/EnfiaPro/actions/runs/50466554390) PASS; [50465616340](https://github.com/gs-applabs/EnfiaPro/actions/runs/50465616340) PASS; [50465616396](https://github.com/gs-applabs/EnfiaPro/actions/runs/50465616396) PASS
- **Ολοκληρωμένα / scoped evidence:** v3.2.0 published, Greek decimal fix, Excel safeguards, preserve user data
- **Εκκρεμή:** Independent legal review, scenarios/E9, rights, DPI/signing/power-loss and intro/physical Linux

### HELLENIKA
- Repo: [HELLENIKA](https://github.com/gs-applabs/HELLENIKA); 14 branches; selected SHA [839aa11](https://github.com/gs-applabs/HELLENIKA/commit/839aa11e40f1a8ffda5ea990c18e8d7abd0b093c).
- **Τεσταρισμένα:** 63/63; synthetic profile/startup/print/polytonic smoke PASS; no actual corpus certification
- **Runs:** [50595076926](https://github.com/gs-applabs/HELLENIKA/actions/runs/50595076926) PASS
- **Ολοκληρωμένα / scoped evidence:** Existing corpus and reader; preserve delegated translation lane
- **Εκκρεμή:** Full real corpus, independent philology, real WPF pins, 20 partial reader requirements, rights, installer/native/intro/Linux

### Παγκόσμια Λογοτεχνία
- Repo: [Pagkosmia-Logotechnia-App](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App); 13 branches; selected SHA [59f8384](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/commit/59f8384c861acc901e3ce6e15711193cd49f7380).
- **Τεσταρισμένα:** 3/3 jobs PASS; 89 Python + 12 Node editorial tests, exact provider build and synthetic reader/print/export/install gates
- **Runs:** [50595164876](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/actions/runs/50595164876) PASS
- **Ολοκληρωμένα / scoped evidence:** 828/833 old-main blobs in public main, 832/833 across public tips; 286/286 historical residuals present
- **Εκκρεμή:** Seven unmatched historical blobs; 45 release assets not verified backed up; deletion HOLD. Real corpus, rights/editorial and reader/installer/Linux

### OPSIS.UI / Cinematic
- Repo: [Opsis.UI-public](https://github.com/gs-applabs/Opsis.UI-public); 20 branches; selected SHA [71b99b5](https://github.com/gs-applabs/Opsis.UI-public/commit/71b99b5e4cdab0fd5bd8091f9e75e1795e966418).
- **Τεσταρισμένα:** 239/239 library + 3 Python design tests; four workflows PASS; WPF 6/6 jobs, PGK existing app-tests step skipped
- **Runs:** [50595698856](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/50595698856) PASS; [50595698860](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/50595698860) PASS; [50595698876](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/50595698876) PASS; [50595698855](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/50595698855) PASS
- **Ολοκληρωμένα / scoped evidence:** Exact candidate provider, reproducible DLL, historical design exports 9/9; 55/75 cinematic observed/implemented historical
- **Εκκρεμή:** Production pin coordination, actual all consumer/native/physical acceptance, cinematic output, Linux

### Ιστοσελίδα / διανομή — ULTRA GIGA WEBSITE PASS 25

Η προηγούμενη ένδειξη «δεν επαληθεύτηκαν runtime tests» αντικαθίσταται από τα ακριβή browser/CI αποτελέσματα που υποδείχθηκαν από τον ιδιοκτήτη και επαληθεύτηκαν στους δύο κύκλους εκτέλεσης.

| Κριτήριο | PASS 24 / 50662912572 | PASS 25 / 50722444193 |
|---|---:|---:|
| Δειγματοληπτική αντίθεση | 1042/1042 | 1040/1040 |
| Κάτω από όριο / διαγνωστικά σφάλματα | 0 / 0 | 0 / 0 |
| Επανέλεγχοι 18 διορθώσεων | 18/18 | 18/18 |
| Ελάχιστη αναλογία των 18 σημείων | 5,413:1 | 5,413:1 |
| axe cases χωρίς violations | 48/48 | 48/48 |
| Keyboard cases | 4/4 | 4/4 |
| Lighthouse medians: Home desktop/mobile, Features desktop/mobile | 100 / 98 / 100 / 100 | 100 / 98 / 100 / 100 |
| Μέση τιμή τεσσάρων διαμέσων Performance | 99,5/100 | 99,5/100 |
| Lighthouse performance runs ≥95 | 12/12 | 12/12 |
| Publication Readiness | PASS | PASS |
| Verify job | PASS | PASS |
| Publish website step | SKIPPED | SKIPPED |

- [Run 50662912572](https://github.com/gs-applabs/gs-applabs/actions/runs/50662912572) — commit 320c8038e4443414d1fe62b84ef79f745c7addf3, verify logs 156333203062.
- [Run 50722444193](https://github.com/gs-applabs/gs-applabs/actions/runs/50722444193) — commit [20bb2c5](https://github.com/gs-applabs/gs-applabs/commit/20bb2c5ec7242d47339f6aa556ed3eef73df7be8), verify logs 156517571511, completed SUCCESS. Publication-readiness JSON reports 1040 sampled, zero below threshold, 18 regression passes, 4 keyboard cases, 48 axe cases and 51 incomplete rule records. Local lab, not field Core Web Vitals.
- Owner-supplied PASS 25 ledger: prior 1020/1038 contrast (98.27%), corrected 1042/1042 (100%), minimum 3.662→5.413; publication protection engine tests 27/27 (previous 15), download catalogue 28/28, file integrity 455/455, seven local preview routes; branding, sampled contrast, Lighthouse target, keyboard and offline runtime marked 100% within their own scopes. The 27/28, 455 and seven-route counts are retained as owner-provided evidence, not independently re-executed or verified from these logs.
- **Completed, scoped:** automated publication protection against regression, browser contrast corrections, lab performance and keyboard checks, publication readiness. No claim of live deployment or full WCAG compliance.
- **Remaining:** manual WCAG review (including incomplete axe records and video captions), actual physical-device checks, latest authentic product screenshots and approved R7 intros, SourceForge authorization and GitHub Pages configuration/deployment. Publication gate PASS is not publication itself. Historical 0/9 R4.1 VERIFIED figures remain frozen historical counts; no automatic certification transfer into the 71 current R5 packages.
- Documentation [9588f7e](https://github.com/gs-applabs/gs-applabs/commit/9588f7eee664bfdc3592f2c62b48c407e6aeb4ac), historical R4.1 ledger [be384fd](https://github.com/gs-applabs/gs-applabs/commit/be384fddf59d9439bf103920b50ba287b3971be4). R5 remains sole active standard.


## 4. Πλήρης κατάλογος 71 πακέτων R5

### CORE-01 — gs-applabs/Opsis.UI-public

Shared command IDs, searchable actions and foreground/in-window shortcut configuration only; existing owner. No process-global keyboard capture, remapping or availability probe; preserve Windows/Microsoft 365 priority and existing native OS actions.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Opsis-O06, Kombos-K03; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CORE-02 — gs-applabs/Opsis.UI-public

typed local automation/events with capability/consent boundary; test replay/dedup and unauthorized denial, no arbitrary privileged shell.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GOV-SECURITY, Opsis-O10, OpsisMediaSuite-M05, OpsisNewsCrawler-N04, Opsis-O28; R4.5: —; research: WRI-10, WRI-22.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CORE-03 — gs-applabs/Opsis.UI-public

optional encrypted portable incremental backup with migration preview, checksums, restore dry-run; test cross-version restore and corruption, reuse existing backup/repair owners.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Opsis-O20; R4.5: R45-GOV-02; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CORE-04 — gs-applabs/Opsis.UI-public

adaptive beginner/pro layouts, docking/saved panels, semantic tokens, accessible status; real 100–200% DPI, narrow/wide and reduced motion/contrast tests.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: UI-PRODUCER, GearWin-UI-ADOPTION, Kombos-UI-ADOPTION, EnfiaPro-UI-ADOPTION, Pagkosmia-Logotechnia-App-UI-ADOPTION, OpsisNewsCrawler-N01, Opsis-UI-ADOPTION, OpsisNewsCrawler-UI-ADOPTION, OpsisMediaSuite-UI-ADOPTION, san-shmera-UI-ADOPTION, HELLENIKA-UI-ADOPTION, HELLENIKA-BRANDING, Pagkosmia-Logotechnia-App-BRANDING, HELLENIKA-CONTROLS, Pagkosmia-Logotechnia-App-CONTROLS, HELLENIKA-THEMES, Pagkosmia-Logotechnia-App-THEMES, HELLENIKA-READER-LAYOUT, Pagkosmia-Logotechnia-App-READER-LAYOUT, HELLENIKA-ACCESSIBILITY, Pagkosmia-Logotechnia-App-ACCESSIBILITY; R4.5: R45-UI-01; research: WRI-21.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CORE-05 — gs-applabs/Opsis.UI-public

performance lab: measured cold/warm startup, idle CPU/GPU, memory/handles, large-data workflows and reproducible baseline; no invented metrics.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GOV-QA, Opsis-ACCEPT, OpsisNewsCrawler-ACCEPT, san-shmera-ACCEPT, GearWin-ACCEPT, Kombos-ACCEPT, HELLENIKA-ACCEPT, Pagkosmia-Logotechnia-App-ACCEPT, Opsis-O18, Opsis-O19, Opsis-O22, HELLENIKA-PERFORMANCE, Pagkosmia-Logotechnia-App-PERFORMANCE; R4.5: R45-GOV-03; research: WRI-21, WRI-22.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CORE-06 — gs-applabs/Opsis.UI-public

distribution: existing updater/repair plus build provenance, SBOM, signed manifest verification, opt-in staged channels/rollback, offline packs; reject tampered/wrong channel, preserve profile, one progress window. Signing requires keys.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis.UI-public; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GOV-DISTRIBUTION, Opsis-O14, Opsis-O17, Opsis-O21, HELLENIKA-INSTALLER, Pagkosmia-Logotechnia-App-INSTALLER; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### OPS-01 — gs-applabs/Opsis

desktop choreography with editable rules/transition previews, per-monitor mapping and reversible journal; unplug/mixed-DPI tests.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Opsis-O02, Opsis-O03, Opsis-O04, Opsis-O05, Opsis-O07, Opsis-O08, Opsis-O09; R4.5: R45-OPS-01; research: WRI-02.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### OPS-02 — gs-applabs/Opsis

Living Earth weather/season/daylight scenes, Greek and European capitals, realistic vegetation/cloud/water with deterministic seeds and fallback; real 2K/4K assets and playback, pause under load.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-OPS-03; research: WRI-01, WRI-02.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### OPS-03 — gs-applabs/Opsis

Scene Director: existing renderer with keyframe curves/camera/layers/materials, proxy and hardware budgets; real authored/exported scene and installed playback.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: CINEMATIC, Opsis-O24; R4.5: R45-UI-03; research: WRI-01, WRI-02, WRI-06.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### OPS-04 — gs-applabs/Opsis

DeskZones + existing Workspace Profiles evolution; verify remaining FancyZones/Workspaces capability gaps, application layouts, per-context dashboard and reversible preview; no separate Workspace Studio engine.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Opsis; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Opsis-O25, Opsis-O26; R4.5: R45-OPS-06; research: WRI-02, WRI-06.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### GW-01 — gs-applabs/GearWin

Explainable system health: weighted observable metrics, show missing sensors/confidence and recommendations, no fake 100% score; known-good/bad/unknown fixtures. Owner-approved existing motherboard asset retained exactly; new scan detail card and ordered checklist, same real stage pipeline, focus crop from same asset, unknown data explicit. Scoped implementation authorized; native acceptance pending.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/GearWin; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-GW-01; research: WRI-01, WRI-03, WRI-05.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.
- Scoped implementation: {"scope":"owner-approved scan information arrangement; existing artwork and regions unchanged","status":"SOURCE_IMPLEMENTED_SCOPED_TESTS_PASS_FULL_CI_FAILURE","evidence":{"repository":"gs-applabs/GearWin","branch":"feature/r5-healthcheck-presentation","baseCommit":"1e6417e8c555a84fb2d9f58d5b6293bbcb1222a3","implementationCommit":"2699c8fec4f62935740029f41e503c14049e5a54","verifiedHead":"9ede51336a6cd5e85ebe5a71d022f0125d79d270","sourceChangesVerified":true,"unchangedAssetBlob":"e946e12fab1ecc57d1aa576e67ea9b103856d947","unchangedRegionsBlob":"9f6f2f510fa143ba9812cb7fd018c7b2c0af8c16","ciRunId":50789560870,"ciStatusAtRecording":"in_progress","nativeVisualAcceptance":false,"merged":false,"released":false,"latestCI":{"commit":"9ede51336a6cd5e85ebe5a71d022f0125d79d270","run":50789560870,"status":"failure","desktop":{"passed":3002,"total":3011,"failed":9},"migration":{"passed":117,"total":117},"newScanTests":{"passed":8,"total":8},"originalBoardHashTest":"PASS","failureGroups":[{"group":"TabLayoutTests (Bloatware navigation, index and section layout)","count":5},{"group":"BloatwareProtectionTests (Visual C++ runtime removal protection)","count":1},{"group":"UiClippingProbeTests","count":1},{"group":"GridTextLayoutTests (circular updater overlays)","count":1},{"group":"LocalizationCoverageTests (Bloatware Greek literals)","count":1}],"nativeVisualAcceptance":false,"merged":false,"released":false,"latestObservedR41Head":"3bb7ef3d2687094ed7fa2de64d093b3b8d1b0a96","parallelChanges":"Four later R4.1 commits, source paths disjoint from health-check patch; reconcile active candidate before integration; recheck all nine failures on exact latest merged candidate.","noTransferredCertification":true}}}

### GW-02 — gs-applabs/GearWin

Diagnostic recorder: time-correlated telemetry and incident replay, process/resource attribution without unsupported causality; bounded recording, actual fixture.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/GearWin; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GearWin-W02; R4.5: —; research: WRI-03.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### GW-03 — gs-applabs/GearWin

Safe maintenance planner: dependency/risk preview, update/SDIO per-device evidence, rollback journal, circular update control, no automatic privileged install; real sandbox/device gates.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/GearWin; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GearWin-W01, GearWin-W03, GearWin-W05; R4.5: R45-GW-02; research: WRI-04.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### GW-04 — gs-applabs/GearWin

Gaming and Storage command center: game/library compatibility, selective profiles, storage map, large-file review, before/after reproducible benchmarks; no unsafe deletion or unverifiable FPS promises.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/GearWin; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-GW-03, R45-GW-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### KOM-01 — gs-applabs/Kombos

local workflow studio with typed input/output, versioned templates, checkpoint resume and explicit write approval; real replay and cost cap.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Kombos; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-KOM-01, R45-KOM-04; research: WRI-09, WRI-10, WRI-17.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### KOM-02 — gs-applabs/Kombos

research workspace over existing R45 local retrieval: citation verification, evidence notebook, export and purge; offline corpus fixture.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Kombos; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-KOM-02; research: WRI-08, WRI-09, WRI-16.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### KOM-03 — gs-applabs/Kombos

provider control plane: per-task routing rules, local-first capability negotiation and eval dashboards with real recorded results; no paid service needed for baseline, no fabricated scores.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Kombos; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Kombos-K01, Kombos-K02, Kombos-K05; R4.5: R45-KOM-03; research: WRI-10, WRI-22.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### NEWS-01 — gs-applabs/OpsisNewsCrawler

event dossier: cross-source timeline, correction/version differences, provenance and source independence indicators; evaluate real lawful feed fixtures, no fabricated article content.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/OpsisNewsCrawler; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisNewsCrawler-N07; R4.5: R45-NEWS-01; research: WRI-11, WRI-15.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### NEWS-02 — gs-applabs/OpsisNewsCrawler

research dashboards: saved entities, alerts with duplicate suppression, explainable relevance, export briefings with links; offline/online failover and source freshness.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/OpsisNewsCrawler; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisNewsCrawler-N03; R4.5: R45-NEWS-02; research: WRI-11.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### NEWS-03 — gs-applabs/OpsisNewsCrawler

market workbench: watchlists, normalized history, comparative overlays and economic events; timestamp, currency, delayed/stale labeling and actual provider limits. No invented live quotes or paid-feed claims.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/OpsisNewsCrawler; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisNewsCrawler-N02; R4.5: R45-NEWS-03; research: WRI-12.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CHR-01 — gs-applabs/san-shmera

interactive historical atlas with time slider and source-backed event/person/place relations; real historical sources, uncertainty and conflicting dates.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/san-shmera; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: san-shmera-CULTURAL, san-shmera-C02; R4.5: R45-CHR-01; research: WRI-13, WRI-15.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CHR-02 — gs-applabs/san-shmera

heritage exhibition builder: thematic timelines, images, biographies, narrative trails, offline packs with rights; complete exhibitions, not samples.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/san-shmera; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-CHR-02, R45-CHR-03, R45-CHR-04; research: WRI-13, WRI-14.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### CHR-03 — gs-applabs/san-shmera

family history research notebook: evidence links, duplicate/relationship review, GEDCOM round-trip, calendar/DST verification; privacy-first local storage.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/san-shmera; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### ENF-01 — gs-applabs/EnfiaPro

property change diff and explainable tax reconciliation with per-rule source/year, amounts and uncertainties; official forms and verified assessments, no invented rules.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/EnfiaPro; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: EnfiaPro-E01, EnfiaPro-E02, EnfiaPro-E03, EnfiaPro-E05, EnfiaPro-E06; R4.5: R45-ENF-01; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### ENF-02 — gs-applabs/EnfiaPro

property scenario workspace: E9 variations, non-destructive comparison, map/geometry where lawfully available, audit trail; no filing actions or authoritative property boundaries inferred.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/EnfiaPro; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-ENF-02, R45-ENF-03; research: WRI-15.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### ENF-03 — gs-applabs/EnfiaPro

accounting portfolio: bulk Excel import review, duplicate/missing-field checks, historical comparisons, evidence pack export and encrypted client separation; fixture and access/privacy tests. Legal acceptance separate.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/EnfiaPro; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: EnfiaPro-E04, EnfiaPro-E07; R4.5: R45-ENF-04; research: WRI-16, WRI-17.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### HEL-01 — gs-applabs/HELLENIKA

critical-edition workspace: compare lawful witnesses/editions, link uncertain readings, Greek/English alignment and citations; actual source evidence, no duplicate glossary/morphology.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/HELLENIKA; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-HEL-02; research: WRI-13, WRI-16, WRI-18.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### HEL-02 — gs-applabs/HELLENIKA

corpus production: reuse R45 LIT vault, incremental dedup/hash, resumable translations and independent editorial sampling; complete source-led corpus before ancillary enhancements. Human scholarly review separate.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/HELLENIKA; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: HELLENIKA-CORPUS, HELLENIKA-LIBRARY; R4.5: R45-HEL-03; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### HEL-03 — gs-applabs/HELLENIKA

professional reader exports: study editions with notes/citations, glossary and aligned text, PDF/EPUB only where supported/rights-cleared; actual rendered output and stable references.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/HELLENIKA; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: HELLENIKA-READER, HELLENIKA-ATLAS-READER; R4.5: —; research: WRI-16, WRI-18, WRI-20.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### PGK-01 — gs-applabs/Pagkosmia-Logotechnia-App

complete rights-cleared editions with aligned source/translation, independent philological review, variant notes and per-work provenance; no counting drafts as approved translations.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Pagkosmia-Logotechnia-App-CORPUS, Pagkosmia-Logotechnia-App-LIBRARY; R4.5: R45-PGK-02, R45-PGK-03; research: WRI-19.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### PGK-02 — gs-applabs/Pagkosmia-Logotechnia-App

publishing studio: original covers/back covers/illustrations consistent with approved style, typography, proof and reproducible print/digital exports; real assets, rights and actual export.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Pagkosmia-Logotechnia-App-EDITORIAL, Pagkosmia-Logotechnia-App-READER; R4.5: —; research: WRI-20.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### PGK-03 — gs-applabs/Pagkosmia-Logotechnia-App

literary research and learning: cross-work evidence, themes, movements, reading journals, notes and annotated comparisons; actual cited excerpts and privacy-safe local storage; content first.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Pagkosmia-Logotechnia-App-ATLAS-READER; R4.5: R45-PGK-01, R45-PGK-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### WEB-01 — gs-applabs/gs-applabs

product studio: actual interactive walkthroughs, screen/video evidence, verified release downloads per OS, accessibility/mobile, versioned changelogs.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/gs-applabs; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: gs-applabs-D01; R4.5: R45-WEB-01; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### WEB-02 — gs-applabs/gs-applabs

transparent trust center: release manifest/hash, OS capability matrix, measured quality/status, known limitations, support guides and diagnostics redaction; no fabricated availability/certification.

- Acceptance: Βλ. scopeAndAcceptance
- Repository: gs-applabs/gs-applabs; origin: R5.0; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: gs-applabs-ACCEPT; R4.5: R45-WEB-03; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-01 — gs-applabs/OpsisMediaSuite

Unified navigation: Home/Now Playing, Music, Audio Enhancer, Video, Subtitles, Photo Studio, Converter, Settings; persistent context bar, contextual commands, category cards, basic/advanced views, responsive navigation and shortcuts

- Acceptance: Every existing command mapped to stable ID and reachable via menus or search; no orphaned screens; restore last workspace and settings safely
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-02 — gs-applabs/OpsisMediaSuite

Music: album/artist/genre/folder/playlist, queue, cover grid/list, track details, editable metadata with preview, smart collections and configurable player panels

- Acceptance: Existing playback, queue, metadata, playlists, resume and keyboard actions survive redesign; real supported files, missing-file and corrupted metadata tests; reuse R45-MED-01
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisMediaSuite-M02; R4.5: R45-MED-01; research: WRI-07.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-03 — gs-applabs/OpsisMediaSuite

Enhancer: basic sound profile; advanced EQ, dynamics, spatial, loudness, filters and device-specific controls only where DSP supports them; per-control and category reset, A/B bypass, numeric values and units, signal/clipping indicator sourced from actual engine

- Acceptance: Existing DSP mappings/ranges/presets intact; changes apply exactly once, reset only selected scope; physical endpoint and clipping evidence separately required; reuse R45-MED-02
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisMediaSuite-M03; R4.5: R45-MED-02; research: WRI-22.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-04 — gs-applabs/OpsisMediaSuite

Video: unobtrusive transport, chapters, tracks, playback speed, fullscreen/mini player, advanced video settings; independent subtitles center for import, selection, styling, timing, preview, synchronization and batch operations

- Acceptance: Real playback and subtitle round-trip including Linux, keyboard and accessibility, existing subtitle paths and formats retained; preserve original files; integrate R45-MED-03
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-MED-03; research: WRI-08.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-05 — gs-applabs/OpsisMediaSuite

Photo Studio: browser/catalog, collection filters, compare, edit workspace with histogram where supported, non-destructive edit history, collage, metadata, batch preview and export

- Acceptance: Original bytes preserved; actual edits and exports, EXIF/ICC and supported codec checks, collage and batch regressions; use R45-MED-04; no claims for unsupported RAW/HEIC
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisMediaSuite-M04; R4.5: R45-MED-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-06 — gs-applabs/OpsisMediaSuite

Converter: unified jobs for existing audio/video/photo/subtitle operations where compatible; source/output preview, presets, codec/container validation, queue reorder/pause/cancel/retry where backend supports, logs and summary

- Acceptance: Actual encoding outputs inspected, cancel/retry and collision handling; bounded resources, partial file cleanup, no silent overwrite; existing engines retained
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: —; research: WRI-08.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-07 — gs-applabs/OpsisMediaSuite

Universal search, favorites, recent settings: stable searchable command/setting registry, synonyms, accents, locale aliases, route and focus target, optional user-managed recent/favorites

- Acceptance: All baseline 144 destinations plus newly inventoried ones resolve to exact live visible controls; searches never execute actions, change values or invoke privilege; privacy and clear-history controls
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-08 — gs-applabs/OpsisMediaSuite

Modern, Classic, Compact: layout families independent of all 20 skins; dock/resize/collapse panels, context menus, shortcut editor, per-layout persistence, sane reset

- Acceptance: Three layouts × 20 skins × 20 locales logical matrix, targeted real renders and automated coverage; mixed DPI 100–200%, long/RTL text where applicable, keyboard, reduced motion, contrast and minimum size; settings migration round-trip
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-09 — gs-applabs/OpsisMediaSuite

Unified visual acceptance: OPSIS.UI 0.7.0 + Signature Glass, original branding and approved R7 intro, shared vector icons, tokens and states, tooltips/help and native/fallback composition

- Acceptance: Actual application screenshots for each module/layout, light/dark and representative locales/DPI, all 20 skins and all 20 locales checked for strings/layout; no generic mockup as final evidence; intro asset hash and playback acceptance
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisMediaSuite-M01, OpsisMediaSuite-M08; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### UX-10 — gs-applabs/OpsisMediaSuite

Consolidated final certification after code and visualization closure

- Acceptance: Exact candidate: complete inventory mapping, all regression suites, security, installer install/upgrade/repair/rollback/uninstall, real data migration, host integration and native Windows/Linux capability matrix, actual screenshot artifacts and separate physical hardware gates; no new release without approval
- Repository: gs-applabs/OpsisMediaSuite; origin: R5.0_owner_amendment; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: OpsisMediaSuite-ACCEPT; R4.5: —; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-UI-04 — Developer accessibility inspector

Only interactive cross-framework inspection/export of semantic states and contrast diagnostics beyond existing samples/QA.

- Acceptance: Real catalog coverage and repeatable contrast/state export; no duplicate test harness.
- Repository: gs-applabs/Opsis.UI-public; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-UI-04; research: WRI-21.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-OPS-02 — Virtual research collections

Existing saved sessions, library import/export and folders are not new. Add metadata-only tags, virtual file collections and saved content queries, only after inspecting native Explorer search integration.

- Acceptance: No file mutation; indexed queries and tags survive restart; validate performance and removable drives.
- Repository: gs-applabs/Opsis; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-OPS-02; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-OPS-04 — Theme recipe variant editor

Existing theme packs, preview and transactional install are baseline. Add side-by-side recipe comparison, named variants and selective non-destructive component reuse only if absent.
Native coexistence amendment: Native theme settings vs GS theme variants: no simultaneous writers; preserve user changes and never overwrite unmanaged settings.

- Acceptance: Existing bundle schema/owner reused; deterministic variants, preview and conflict-safe reversible apply.
Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- Repository: gs-applabs/Opsis; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-OPS-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-GW-05 — Migration preflight report delta

Existing inventory, planner, verification and migration are baseline. Keep only comparative target-machine incompatibility explanation and rehearsal using existing plans if absent.

- Acceptance: No credentials/license keys; actual fixture restore simulation and compatibility evidence.
- Repository: gs-applabs/GearWin; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-GW-05; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-MED-05 — New finished creative collections

20 genuinely new, distinct production assets beyond existing visualizers, collage and R4.1 visuals; no new renderer.

- Acceptance: Actual assets installed and previewed; rights/source recipe and no duplicates.
- Repository: gs-applabs/OpsisMediaSuite; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: Opsis-O27; R4.5: R45-MED-05; research: WRI-06.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-HEL-04 — Full learning courses after corpus

Only coherent complete learning paths beyond existing glossary/readers after production targets; defer if no substantive sources or no capacity.

- Acceptance: At least 10 meaningful lessons if admitted; verified exercises and offline evidence.
- Repository: gs-applabs/HELLENIKA; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-HEL-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-WEB-02 — Approved content discovery layer

Extend existing product/release catalogue only with discoverability of rights-cleared book/scene/heritage packs; no competing download manifest.

- Acceptance: Substantial actual published collections, hashes, rights, no private content.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-WEB-02; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-GOV-01 — Activation and exact baseline delta

Keep R4.1 sole active. Reconcile all relevant divergent exact heads and open PRs, resolve inherited requirements and final acceptance before activation.
Native coexistence amendment: At activation, audit all native/third-party overlaps across final R4.1 branches and current Windows stable/Insider releases. Each feature has an explicit owner and transition/failure contract; preserve ongoing R4.1 fixes.

- Acceptance: Owner approval, complete R4.1 closure and per-task unique residual evidence. No unreviewed assumption.
Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GOV-AUDIT, Opsis-O01, Opsis-O16; R4.5: R45-GOV-01; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-GOV-04 — Free-source and production feasibility

Require actual lawful full source, coverage, free toolchain and resource feasibility for each retained candidate; do not duplicate existing legal acceptance.

- Acceptance: Source/rights/size/coverage and actual end-to-end feasibility proof, otherwise defer.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: GOV-OWNERSHIP; R4.5: R45-GOV-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LIT-01 — Persistent cache on current corpus owners

Do not create a new corpus store/importer. Add shared cache lookup contract and durable content-addressed cross-session access to already pinned sources; only missing capabilities: offline cache hits, selective source shards, integrity and indexed retrieval. R260 recovery and R4.1 outstanding access stay R4.1.

- Acceptance: Actual persistent storage availability verified; repeated lookup of approved source zero network reads, exact bytes and stable IDs, no duplicate corpus/paid LFS; existing archive reused.
- Repository: gs-applabs/HELLENIKA; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LIT-01; research: WRI-19.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LIT-02 — Measured translation throughput improvements

Extend existing packets rather than implement again: contextual overlap, work-wide name/term memory, benchmarked source word/token budgets and conflict-safe leases/checkpoints beyond current implementation. HEL-01 absorbed as production assistance.

- Acceptance: Representative benchmark both libraries on accepted words/hour, quality not degraded; zero known critical omissions; 2x only target if measured. Existing R4.1 translations stay R4.1.
- Repository: gs-applabs/HELLENIKA; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LIT-02; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LIT-03 — Measured semantic review throughput

Existing editorial reconciliation and structural validators stay baseline. Add risk-ranked re-review and traceable accepted-word metrics only for missing capability; full semantic review still required, no synthetic certification.

- Acceptance: 100% source alignment and primary review for every admitted book, critical issues closed; benchmark rework and quality; no external reviewer assumed.
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LIT-03; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LIT-04 — Collection-level completeness and reproducible delivery

Existing book publishing, artwork and exports are not new. Add collection-membership gate across existing pipelines and incremental, rights-cleared full-series delivery only if absent.

- Acceptance: Actual complete collection manifest, no partial books advertised as complete, real reader/export/installer and provenance; no new parallel publication pipeline.
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LIT-04; research: WRI-19.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-01 — Cross-platform architecture and capability contract

Extract only portable logic into net11.0 libraries, preserve Windows UI and APIs behind explicit OS providers. Inventory all native dependencies, architecture, filesystem, privileges, licenses, and existing Linux paths. Define capability matrix per product/desktop/distro; every feature must be native equivalent, portable, explicitly OS-specific, or blocked. Native Linux desktop apps, no mandatory Wine/VM or paid service.
Native coexistence amendment: Extend existing ShellAuthorityManager and platform owner adapters, do not introduce a competing coordinator or duplicate GearWin ViVeTool owner. Capability evidence and exclusive per-resource leases, journaled handoff, external-change yield, conservative default.

- Acceptance: Build and run shared-core tests on Windows and Linux; no Windows API reachable on Linux; existing Windows API/ABI and data preserved. Exact baseline source and capability inventory approved before ports.
Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-01; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-02 — OPSIS.UI Linux design adapter

Add open-source Avalonia adapter on existing shared semantic tokens/assets; preserve WPF/WinForms ABI and Electron CSS. X11 and Wayland capability gates, typography, polytonic Greek, keyboard, accessibility, DPI, reduced motion and themes. No paid XPF dependency; pin compatible stable Avalonia and verify package licenses.

- Acceptance: Real Linux controls/host and shared design tests, accessible keyboard/screen-reader smoke, mixed DPI and Wayland/X11 tests. No second design owner.
- Repository: gs-applabs/Opsis.UI-public; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-02; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-03 — Cross-distro packaging, updates and local integration

Flatpak primary for ordinary sandboxable desktop apps, AppImage and portable tar.zst fallback where compatible; DEB/RPM where useful, Arch/Nix recipes as admitted. Self-contained .NET linux-x64 and native matching libraries; musl/Alpine native targets only if dependencies support them, otherwise verified Flatpak or documented alternative. XDG dirs, desktop entries, portals, MIME, secrets, signed manifests and rollback. Privileged shell/system agents installed separately, not privileged Flatpaks; no sandbox disabling.

- Acceptance: Real packages installed, launched, updated, rolled back and uninstalled on tested target families. Secure offline/portable path, dependency and license checks, no unapproved network/privilege; truthful per-platform catalog.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-03; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-04 — Linux compatibility and Windows regression matrix

Use existing GearWin distro test workflow as evidence and reuse compatible patterns, not desktop certification. Container tests for cores/package managers, VM or actual desktop tests for GNOME/KDE/Xfce/Cinnamon and Wayland/X11. Current supported x86_64 versions of Debian/Ubuntu, Mint/Pop!_OS, Fedora/RHEL-family, Arch/Manjaro/EndeavourOS, openSUSE, Alpine, NixOS and immutable systems. Gentoo, Void, Slackware and derivatives via capability-based tests and community tier. ARM64 optional follow-on only after dependency audit; no x86_64 package claim on ARM. Free CI limits and local VM capacity verified.
Native coexistence amendment: Test OS cumulative update/build/UBR, feature rollout reversal, driver/shell restart, lock/sleep/resume, multi-display, battery/fullscreen, native Settings changes, simultaneous competing requests and third-party presence. Separate supported stable and experimental test lanes; no preview certification.

- Acceptance: Versioned public compatibility table per app/distro/desktop/architecture; actual results with exact SHA and artifact. Windows full regression, Linux native install/run/core functionality, accessibility, permissions, offline, update and rollback. Untested listed separately; no blanket claim all distributions certified. No privileged tests on personal disks.
Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-04; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-05 — OPSIS Linux personalization and desktop adapters

Reuse gallery, wallpapers, widgets, layouts, themes, portable preferences and scene assets. Native adapters for GNOME/KDE and Xfce/Cinnamon; support desktop APIs, XDG portals, D-Bus and compositor-approved protocols. X11 window operations only where permitted; Wayland capability checks, no arbitrary global input interception. Windows-only Aero/DWM, Explorer shell replacement, Windhawk, Windows Start/taskbar stay Windows; equivalent Linux launcher, desktop widgets, file collections and native appearance where supported. No replacing Linux compositor or desktop shell by default.

- Acceptance: Install actual Linux desktop app, apply/revert wallpapers/themes and widgets on admitted desktops; verified differences for live wallpaper/tiling/shortcuts; no breakage of compositor, session or native settings. Existing R4.1 shell work unchanged.
- Repository: gs-applabs/Opsis; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-05; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-06 — GearWin Linux system care

Extend existing portable migration CLI and recovery tooling plus existing linux-distros workflow. Linux provider for health via procfs/sysfs/hwmon/SMART when available, logs via journald or distro equivalent, package updates via apt/dnf/pacman/zypper/apk and admitted others, disk usage, cleanup, process and backup management. Polkit/explicit elevation, distro-native package manager locks and rollback capability. Registry, ViVeTool, Windows Defender and Windows drivers remain Windows-only; equivalent Linux functions where feasible, no unsafe kernel or package writes.

- Acceptance: Real Linux GUI and read-only diagnostics in all admitted families; privileged actions isolated, consented, tested in disposable VM/loop disks, safe failure when unsupported. No false backup/restore or performance claims; existing migration/recovery functionality reused.
- Repository: gs-applabs/GearWin; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-06; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-07 — Media Suite native Linux packaging and audio/video providers

Retain Electron renderer, Node portable modules and creative tools. Add Linux build targets, Linux FFmpeg and LibVLC/portable playback provider, PipeWire/PulseAudio routing, device detection, MPRIS, native file dialogs and audio permissions. DirectShow, Equalizer APO and Windows native player remain Windows; no mandatory system-wide DSP or codec without rights/availability. Keep existing session owner.

- Acceptance: Play real local audio/video, convert formats, sync subtitles, photo edits, collage and export on tested Linux systems, verify codecs and audio endpoints; package sandbox preserved. Windows native playback regression.
- Repository: gs-applabs/OpsisMediaSuite; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-07; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-08 — Kombos Linux agent workspace

Extract portable gateway, projects, presets and usage logic; Avalonia front end. Replace DPAPI with Secret Service/KWallet when available or user-controlled encrypted store, System.Speech with admitted local speech provider, Windows shell/Office integration with capability-based equivalents. Respect plugin platform and consent; no mandatory cloud.

- Acceptance: Local/remote approved model workflows, projects, secure storage, plugin failure handling and explicit permissions tested; no cross-OS secret leakage.
- Repository: gs-applabs/Kombos; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-08; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-09 — News Crawler Linux reader and desktop integration

Reuse existing net11.0 core, providers, archive, caches and feed contracts. Avalonia desktop and optional ticker/notification/tray adapters via desktop-approved APIs; portable HTTP, storage and WebView alternative only if needed. No Windows taskbar emulation claim.

- Acceptance: Actual feed/weather/markets using admitted free sources, archive, refresh, notification and offline fallback across tested desktops; no invented provider data.
- Repository: gs-applabs/OpsisNewsCrawler; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-09; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-10 — Chronikologio Linux cultural calendar

Reuse existing portable core, ICS, cultural atlas and museum data. Avalonia desktop, portable fonts/render/export, native notification and calendar integration where supported; Linux plugin adapter shares feed contract.

- Acceptance: Real offline calendar, Greek/Cyprus holidays, historical content, atlas/museum, ICS, timezone and locale on Linux, existing data integrity and rights preserved.
- Repository: gs-applabs/san-shmera; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-10; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-11 — HELLENIKA / ancient Greek literature Linux reader

Reuse existing canonical corpus and translation/editorial tooling. Extract portable reader/services, Avalonia and Linux-compatible WebP/PDF/font rendering, polytonic search, parallel text, annotations, A5 export and installer content packages. If Ancient Greek Literature is a distinct product/repo, locate exact owner under LNX-14; do not assume or duplicate it.

- Acceptance: Actual full rights-cleared corpus offline, Greek/polytonic typography, search, translation alignment, notes, exports and installed content gauges match Windows, no missing works or placeholder data.
- Repository: gs-applabs/HELLENIKA; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-11; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-12 — World Literature Linux reader

Reuse canonical public reader corpus, exact R260 recovery and existing publication/translation tooling; share portable reader infrastructure with HELLENIKA where already compatible. Avalonia/Linux rendering, portable alternative to WebView2, annotations, complete collection updates and offline A5/EPUB where already approved. No second private/public corpus owner.

- Acceptance: Actual rights-cleared corpus and complete collections readable/exportable offline, source and translation hashes, bookmarks round trip, fonts and pagination validated against Windows.
- Repository: gs-applabs/Pagkosmia-Logotechnia-App; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-12; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-13 — ENFIA Pro Linux desktop

Extract existing tax/E9 rules, calculator, legal source library and project model; Avalonia UI, Linux-compatible PDF/OCR/Excel paths and secure local file handling. No separate calculator, no invented rules, no automatic AADE submission; owner publication gate preserved.

- Acceptance: Identical deterministic tax results for same reviewed rule versions/input, actual E9 imports/exports and document reading with Greek text; legal and owner approval still required.
- Repository: gs-applabs/EnfiaPro; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-13; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

### R45-LNX-14 — Remaining application discovery and Linux scope

Locate exact repository, ownership and current product scope without assuming it is absent or complete. Windows-specific ERP desktop automation cannot be mirrored natively if vendor lacks Linux client/API: deliver approved portable scheduling/import preparation, supported vendor API or Windows bridge as applicable, explicitly mark remote Windows dependency; no fake native SoftOne runtime. MotionDesk reuse existing cinematic owner where appropriate. Apply same universal Linux admission to any recovered active product, no archive reactivation.

- Acceptance: Exact source and vendor/platform evidence, owner-approved product-specific Linux capability and acceptance matrix; if unlocated or vendor-restricted, explicit blocked state, not silent exemption or completion. No new product without owner approval.
- Repository: gs-applabs/gs-applabs; origin: R4.5; state: planned_reconcile_first; implemented: null; certified: false.
- R4.1 carry-forward: —; R4.5: R45-LNX-14; research: —.
- Content admission: PRODUCTION_FEASIBILITY_PENDING.

## 5. Όλες οι 103 εγγραφές R4.1 και αντιστοίχιση

| ID | Owner | Title | R5 parent | State | Legacy packages | Criteria | Reader gates |
|---|---|---|---|---|---|---|---|
| GOV-AUDIT | governance | Governance / G | R45-GOV-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-G01, GS2-G02 | GS2-G01.1, GS2-G01.2, GS2-G01.3, GS2-G02.1, GS2-G02.2, GS2-G02.3 |  |
| GOV-OWNERSHIP | governance | Governance / G | R45-GOV-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-G03, GS3-G09 | GS2-G03.1, GS2-G03.2, GS2-G03.3, GS3-G09.1, GS3-G09.2, GS3-G09.3 |  |
| GOV-DISTRIBUTION | governance | Governance / G | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-G04, GS2-G07 | GS2-G04.1, GS2-G04.2, GS2-G04.3, GS2-G07.1, GS2-G07.2, GS2-G07.3 |  |
| GOV-SECURITY | governance | Governance / G | CORE-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-G05 | GS2-G05.1, GS2-G05.2, GS2-G05.3 |  |
| GOV-QA | governance | Governance / G | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-G06, GS3-G08 | GS2-G06.1, GS2-G06.2, GS2-G06.3, GS3-G08.1, GS3-G08.2, GS3-G08.3 |  |
| UI-PRODUCER | Opsis.UI-public | One canonical OPSIS.UI 0.7.0 producer and distribution | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-U01, GS2-U02, GS2-U07, GS2-U08, GS3-U09, GS3-U10 | GS2-U01.1, GS2-U01.2, GS2-U01.3, GS2-U02.1, GS2-U02.2, GS2-U02.3, GS2-U07.1, GS2-U07.2, GS2-U07.3, GS2-U08.1, GS2-U08.2, GS2-U08.3, GS3-U09.1, GS3-U09.2, GS3-U09.3, GS3-U10.1, GS3-U10.2, GS3-U10.3 |  |
| GearWin-UI-ADOPTION | GearWin | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-U03 | GS2-U03.1, GS2-U03.2, GS2-U03.3 |  |
| Kombos-UI-ADOPTION | Kombos | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-U04 | GS2-U04.1, GS2-U04.2, GS2-U04.3 |  |
| EnfiaPro-UI-ADOPTION | EnfiaPro | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-U05 | GS2-U05.1, GS2-U05.2, GS2-U05.3 |  |
| Pagkosmia-Logotechnia-App-UI-ADOPTION | Pagkosmia-Logotechnia-App | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-U06 | GS2-U06.1, GS2-U06.2, GS2-U06.3 | R41-LIB-01@Pagkosmia-Logotechnia-App |
| Opsis-O01 | Opsis | RC Windows 2025 gate | R45-GOV-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O01 | GS2-O01.1, GS2-O01.2, GS2-O01.3 |  |
| Opsis-O02 | Opsis | Native containers/recovery | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O02 | GS2-O02.1, GS2-O02.2, GS2-O02.3 |  |
| Opsis-O03 | Opsis | Shell Authority / reservation broker | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O03 | GS2-O03.1, GS2-O03.2, GS2-O03.3 |  |
| Opsis-O04 | Opsis | DeskStrip και FLOAT | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O04 | GS2-O04.1, GS2-O04.2, GS2-O04.3 |  |
| Opsis-O05 | Opsis | Native Taskbar / alternate appearance | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O05 | GS2-O05.1, GS2-O05.2, GS2-O05.3 |  |
| Opsis-O06 | Opsis | Start, launcher, search | CORE-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O06 | GS2-O06.1, GS2-O06.2, GS2-O06.3 |  |
| Opsis-O07 | Opsis | Explorer tabs/command bar/context | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O07 | GS2-O07.1, GS2-O07.2, GS2-O07.3 |  |
| Opsis-O08 | Opsis | Quick Settings, Notifications, Volume, Spotlight | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O08 | GS2-O08.1, GS2-O08.2, GS2-O08.3 |  |
| Opsis-O09 | Opsis | Global tray/context menu | OPS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O09 | GS2-O09.1, GS2-O09.2, GS2-O09.3 |  |
| Opsis-O10 | Opsis | Plugin SDK/ABI | CORE-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O10 | GS2-O10.1, GS2-O10.2, GS2-O10.3 |  |
| CINEMATIC | Opsis.UI-public | Cinematic engine and OPSIS wallpaper integration | OPS-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O11, GS2-O12, GS2-O13 | GS2-O11.1, GS2-O11.2, GS2-O11.3, GS2-O12.1, GS2-O12.2, GS2-O12.3, GS2-O13.1, GS2-O13.2, GS2-O13.3 |  |
| Opsis-O14 | Opsis | Family integration/safe installer | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O14 | GS2-O14.1, GS2-O14.2, GS2-O14.3 |  |
| Opsis-ACCEPT | Opsis | Product release and acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-O15, GS3-O29 | GS2-O15.1, GS2-O15.2, GS2-O15.3, GS3-O29.1, GS3-O29.2, GS3-O29.3 |  |
| OpsisMediaSuite-M01 | OpsisMediaSuite | Συμφιλίωση PR/native candidate | UX-09 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M01 | GS2-M01.1, GS2-M01.2, GS2-M01.3 |  |
| OpsisMediaSuite-M02 | OpsisMediaSuite | Media transport/session | UX-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M02 | GS2-M02.1, GS2-M02.2, GS2-M02.3 |  |
| OpsisMediaSuite-M03 | OpsisMediaSuite | Native DSP/converters/subtitles | UX-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M03 | GS2-M03.1, GS2-M03.2, GS2-M03.3 |  |
| OpsisMediaSuite-M04 | OpsisMediaSuite | Creative/Collage A3 | UX-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M04 | GS2-M04.1, GS2-M04.2, GS2-M04.3 |  |
| OpsisMediaSuite-M05 | OpsisMediaSuite | Electron security | CORE-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M05 | GS2-M05.1, GS2-M05.2, GS2-M05.3 |  |
| OpsisMediaSuite-ACCEPT | OpsisMediaSuite | Product release and acceptance | UX-10 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-M06 | GS2-M06.1, GS2-M06.2, GS2-M06.3 |  |
| OpsisNewsCrawler-N01 | OpsisNewsCrawler | 0.31 host/UI compatibility | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-N01 | GS2-N01.1, GS2-N01.2, GS2-N01.3 |  |
| OpsisNewsCrawler-N02 | OpsisNewsCrawler | Canonical news/weather/economy provider | NEWS-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-N02 | GS2-N02.1, GS2-N02.2, GS2-N02.3 |  |
| OpsisNewsCrawler-N03 | OpsisNewsCrawler | Calendar/alert feed | NEWS-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-N03 | GS2-N03.1, GS2-N03.2, GS2-N03.3 |  |
| OpsisNewsCrawler-N04 | OpsisNewsCrawler | Optional AI gateway | CORE-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-N04 | GS2-N04.1, GS2-N04.2, GS2-N04.3 |  |
| OpsisNewsCrawler-ACCEPT | OpsisNewsCrawler | Product release and acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-N05 | GS2-N05.1, GS2-N05.2, GS2-N05.3 |  |
| san-shmera-CULTURAL | san-shmera | Cultural atlas and historical reference, rights and privacy | CHR-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-C01, GS2-C03, GS3-C06 | GS2-C01.1, GS2-C01.2, GS2-C01.3, GS2-C03.1, GS2-C03.2, GS2-C03.3, GS3-C06.1, GS3-C06.2, GS3-C06.3 |  |
| san-shmera-C02 | san-shmera | Canonical calendar/feed | CHR-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-C02 | GS2-C02.1, GS2-C02.2, GS2-C02.3 |  |
| san-shmera-ACCEPT | san-shmera | Product release and acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-C04 | GS2-C04.1, GS2-C04.2, GS2-C04.3 |  |
| GearWin-W01 | GearWin | Maintenance authority | GW-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-W01 | GS2-W01.1, GS2-W01.2, GS2-W01.3 |  |
| GearWin-W02 | GearWin | Migration/diagnostics | GW-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-W02 | GS2-W02.1, GS2-W02.2, GS2-W02.3 |  |
| GearWin-W03 | GearWin | 7.1 closure queue | GW-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-W03 | GS2-W03.1, GS2-W03.2, GS2-W03.3 |  |
| GearWin-ACCEPT | GearWin | Product release and acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-W04 | GS2-W04.1, GS2-W04.2, GS2-W04.3 |  |
| Kombos-K01 | Kombos | AI provider/privacy/plugin trust | KOM-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-K01 | GS2-K01.1, GS2-K01.2, GS2-K01.3 |  |
| Kombos-K02 | Kombos | Shared opt-in gateway | KOM-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-K02 | GS2-K02.1, GS2-K02.2, GS2-K02.3 |  |
| Kombos-K03 | Kombos | AnywhereBar/commands | CORE-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-K03 | GS2-K03.1, GS2-K03.2, GS2-K03.3 |  |
| Kombos-ACCEPT | Kombos | Product release and acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-K04 | GS2-K04.1, GS2-K04.2, GS2-K04.3 |  |
| EnfiaPro-E01 | EnfiaPro | Legal/WPF baselines | ENF-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-E01 | GS2-E01.1, GS2-E01.2, GS2-E01.3 |  |
| EnfiaPro-E02 | EnfiaPro | Official law intake | ENF-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-E02 | GS2-E02.1, GS2-E02.2, GS2-E02.3 |  |
| EnfiaPro-E03 | EnfiaPro | Versioned tax rule engine | ENF-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-E03 | GS2-E03.1, GS2-E03.2, GS2-E03.3 |  |
| EnfiaPro-E04 | EnfiaPro | E9/accessibility | ENF-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-E04 | GS2-E04.1, GS2-E04.2, GS2-E04.3 |  |
| EnfiaPro-E05 | EnfiaPro | ENFIA production | ENF-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-E05 | GS2-E05.1, GS2-E05.2, GS2-E05.3 |  |
| HELLENIKA-CORPUS | HELLENIKA | Corpus, translations and philological evidence | HEL-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L01, GS2-L02, GS3-L09 | GS2-L01.1, GS2-L01.2, GS2-L01.3, GS2-L02.1, GS2-L02.2, GS2-L02.3, GS3-L09.1, GS3-L09.2, GS3-L09.3 |  |
| Pagkosmia-Logotechnia-App-CORPUS | Pagkosmia-Logotechnia-App | Permitted corpus recovery and projection | PGK-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L03, GS2-L05 | GS2-L03.1, GS2-L03.2, GS2-L03.3, GS2-L05.1, GS2-L05.2, GS2-L05.3 |  |
| Pagkosmia-Logotechnia-App-EDITORIAL | Pagkosmia-Logotechnia-App | Editorial and artwork integration | PGK-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L04, GS3-L11 | GS2-L04.1, GS2-L04.2, GS2-L04.3, GS3-L11.1, GS3-L11.2, GS3-L11.3 |  |
| HELLENIKA-READER | HELLENIKA | Reader, search, annotation and export | HEL-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L06, GS3-L10 | GS2-L06.1, GS2-L06.2, GS2-L06.3, GS3-L10.1, GS3-L10.2, GS3-L10.3 | R41-LIB-06@HELLENIKA, R41-LIB-11@HELLENIKA, R41-LIB-12@HELLENIKA, R41-LIB-13@HELLENIKA, R41-LIB-16@HELLENIKA |
| HELLENIKA-ACCEPT | HELLENIKA | Offline product and release acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L07 | GS2-L07.1, GS2-L07.2, GS2-L07.3 | R41-LIB-20@HELLENIKA |
| Pagkosmia-Logotechnia-App-ACCEPT | Pagkosmia-Logotechnia-App | Real corpus release acceptance | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-L08 | GS2-L08.1, GS2-L08.2, GS2-L08.3 | R41-LIB-20@Pagkosmia-Logotechnia-App |
| gs-applabs-D01 | gs-applabs | Published catalog | WEB-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-D01 | GS2-D01.1, GS2-D01.2, GS2-D01.3 |  |
| gs-applabs-ACCEPT | gs-applabs | Product release and acceptance | WEB-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS2-D02, GS3-D03 | GS2-D02.1, GS2-D02.2, GS2-D02.3, GS3-D03.1, GS3-D03.2, GS3-D03.3 |  |
| HIST-OpsisAppearance | OpsisAppearance | Historical read-only reference | historical | HISTORICAL_READ_ONLY | GS2-A01 | GS2-A01.1, GS2-A01.2, GS2-A01.3 |  |
| HIST-OpsisMediaPlayerPro | OpsisMediaPlayerPro | Historical read-only reference | historical | HISTORICAL_READ_ONLY | GS2-A02 | GS2-A02.1, GS2-A02.2, GS2-A02.3 |  |
| HIST-- | - | Historical read-only reference | historical | HISTORICAL_READ_ONLY | GS2-A03 | GS2-A03.1, GS2-A03.2, GS2-A03.3 |  |
| Opsis-O16 | Opsis | Controlled 3750/3800 Core baseline | R45-GOV-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O16 | GS3-O16.1, GS3-O16.2, GS3-O16.3 |  |
| Opsis-O17 | Opsis | Dependency Manager/Windows abstraction | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O17 | GS3-O17.1, GS3-O17.2, GS3-O17.3 |  |
| Opsis-O18 | Opsis | Core lifecycle/module graph | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O18 | GS3-O18.1, GS3-O18.2, GS3-O18.3 |  |
| Opsis-O19 | Opsis | Resources/events/settings | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O19 | GS3-O19.1, GS3-O19.2, GS3-O19.3 |  |
| Opsis-O20 | Opsis | Security/compatibility/recovery | CORE-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O20 | GS3-O20.1, GS3-O20.2, GS3-O20.3 |  |
| Opsis-O21 | Opsis | Core integration/diagnostics/update | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O21 | GS3-O21.1, GS3-O21.2, GS3-O21.3 |  |
| Opsis-O22 | Opsis | Independent Core QA | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O22 | GS3-O22.1, GS3-O22.2, GS3-O22.3 |  |
| Opsis-UI-ADOPTION | Opsis | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O23 | GS3-O23.1, GS3-O23.2, GS3-O23.3 |  |
| Opsis-O24 | Opsis | Layout/rendering substrate + Spectrum/splash | OPS-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O24 | GS3-O24.1, GS3-O24.2, GS3-O24.3 |  |
| Opsis-O25 | Opsis | Widget host/dashboard | OPS-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O25 | GS3-O25.1, GS3-O25.2, GS3-O25.3 |  |
| Opsis-O26 | Opsis | Appearance/profiles/alternate shells | OPS-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O26 | GS3-O26.1, GS3-O26.2, GS3-O26.3 |  |
| Opsis-O27 | Opsis | Audio visualizers/media widgets | R45-MED-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O27 | GS3-O27.1, GS3-O27.2, GS3-O27.3 |  |
| Opsis-O28 | Opsis | Four-app shell integration | CORE-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-O28 | GS3-O28.1, GS3-O28.2, GS3-O28.3 |  |
| OpsisNewsCrawler-UI-ADOPTION | OpsisNewsCrawler | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-N06 | GS3-N06.1, GS3-N06.2, GS3-N06.3 |  |
| OpsisNewsCrawler-N07 | OpsisNewsCrawler | Feed quality/economy/alerts | NEWS-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-N07 | GS3-N07.1, GS3-N07.2, GS3-N07.3 |  |
| OpsisMediaSuite-UI-ADOPTION | OpsisMediaSuite | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-M07 | GS3-M07.1, GS3-M07.2, GS3-M07.3 |  |
| OpsisMediaSuite-M08 | OpsisMediaSuite | Native media/creative/physical | UX-09 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-M08 | GS3-M08.1, GS3-M08.2, GS3-M08.3 |  |
| san-shmera-UI-ADOPTION | san-shmera | Canonical shared UI/host integration | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-C05 | GS3-C05.1, GS3-C05.2, GS3-C05.3 |  |
| GearWin-W05 | GearWin | Privileged maintenance/recovery | GW-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-W05 | GS3-W05.1, GS3-W05.2, GS3-W05.3 |  |
| Kombos-K05 | Kombos | Provider resilience/local AI/tool permissions | KOM-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-K05 | GS3-K05.1, GS3-K05.2, GS3-K05.3 |  |
| EnfiaPro-E06 | EnfiaPro | Legal evidence/review/rollback | ENF-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-E06 | GS3-E06.1, GS3-E06.2, GS3-E06.3 |  |
| EnfiaPro-E07 | EnfiaPro | E9/calculation/accessibility | ENF-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-E07 | GS3-E07.1, GS3-E07.2, GS3-E07.3 |  |
| Pagkosmia-Logotechnia-App-READER | Pagkosmia-Logotechnia-App | Offline reader and export | PGK-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED | GS3-L12 | GS3-L12.1, GS3-L12.2, GS3-L12.3 | R41-LIB-06@Pagkosmia-Logotechnia-App, R41-LIB-11@Pagkosmia-Logotechnia-App, R41-LIB-12@Pagkosmia-Logotechnia-App, R41-LIB-14@Pagkosmia-Logotechnia-App, R41-LIB-16@Pagkosmia-Logotechnia-App |
| HELLENIKA-UI-ADOPTION | HELLENIKA | Shared UI adoption | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-01@HELLENIKA |
| HELLENIKA-BRANDING | HELLENIKA | Branding and approved icons | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-02@HELLENIKA |
| Pagkosmia-Logotechnia-App-BRANDING | Pagkosmia-Logotechnia-App | Branding and approved icons | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-02@Pagkosmia-Logotechnia-App |
| HELLENIKA-CONTROLS | HELLENIKA | Specialized control states and focus | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-03@HELLENIKA |
| Pagkosmia-Logotechnia-App-CONTROLS | Pagkosmia-Logotechnia-App | Specialized control states and focus | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-03@Pagkosmia-Logotechnia-App |
| HELLENIKA-THEMES | HELLENIKA | Reader theme and typography | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-04@HELLENIKA |
| Pagkosmia-Logotechnia-App-THEMES | Pagkosmia-Logotechnia-App | Reader theme and typography | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-04@Pagkosmia-Logotechnia-App |
| HELLENIKA-READER-LAYOUT | HELLENIKA | One responsive reader/main layout implementation (LIB05/09/10) | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-05@HELLENIKA, R41-LIB-09@HELLENIKA, R41-LIB-10@HELLENIKA |
| Pagkosmia-Logotechnia-App-READER-LAYOUT | Pagkosmia-Logotechnia-App | One responsive reader/main layout implementation (LIB05/09/10) | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-05@Pagkosmia-Logotechnia-App, R41-LIB-09@Pagkosmia-Logotechnia-App, R41-LIB-10@Pagkosmia-Logotechnia-App |
| HELLENIKA-LIBRARY | HELLENIKA | Library and detail pages | HEL-02 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-07@HELLENIKA, R41-LIB-08@HELLENIKA |
| Pagkosmia-Logotechnia-App-LIBRARY | Pagkosmia-Logotechnia-App | Library and detail pages | PGK-01 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-07@Pagkosmia-Logotechnia-App, R41-LIB-08@Pagkosmia-Logotechnia-App |
| HELLENIKA-ATLAS-READER | HELLENIKA | Reader-only geography and chronology links; historical reference lives in Chronikologio | HEL-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-15@HELLENIKA |
| Pagkosmia-Logotechnia-App-ATLAS-READER | Pagkosmia-Logotechnia-App | Reader-only biography and publication chronology; standalone atlas owned by Chronikologio | PGK-03 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-15@Pagkosmia-Logotechnia-App |
| HELLENIKA-PERFORMANCE | HELLENIKA | Performance and incremental update | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-17@HELLENIKA |
| Pagkosmia-Logotechnia-App-PERFORMANCE | Pagkosmia-Logotechnia-App | Performance and incremental update | CORE-05 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-17@Pagkosmia-Logotechnia-App |
| HELLENIKA-ACCESSIBILITY | HELLENIKA | Accessibility and speech | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-18@HELLENIKA |
| Pagkosmia-Logotechnia-App-ACCESSIBILITY | Pagkosmia-Logotechnia-App | Accessibility and speech | CORE-04 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-18@Pagkosmia-Logotechnia-App |
| HELLENIKA-INSTALLER | HELLENIKA | Installer, intro/splash and preview release identity | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-19@HELLENIKA |
| Pagkosmia-Logotechnia-App-INSTALLER | Pagkosmia-Logotechnia-App | Installer, intro/splash and preview release identity | CORE-06 | CARRY_FORWARD_OPEN_OR_UNVERIFIED |  |  | R41-LIB-19@Pagkosmia-Logotechnia-App |

## 6. Όλα τα 104 αρχικά πακέτα και τα 312 κριτήρια

Ακριβής ιστορική τεκμηρίωση όπως ανακτήθηκε στο R4.1, όχι απόδειξη πλήρους αρχικού R3. Η αρχική κατάσταση δεν αναβαθμίζεται αυτόματα.

### GS2-G01 — Ανάκτηση αρχικών 56 εργασιών

- Owner: governance; R5: R45-GOV-01; scope: Recover immutable R3 JSON/MD and original 56 IDs; preserve every historical requirement and mapping.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: blocked_original_files; dependencies: []; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G01.1 | Recover immutable original R3 JSON and Markdown | unassessed | AUDIT_EXISTING_OWNER_FIRST | Recovered R3-NEXT-40 104/104 IDs in prior read; later export read failed. Immutable original R3/56 IDs and original acceptance exact text need recovery. |
| GS2-G01.2 | Verify SHA256 and all 104 original titles and acceptance requirements | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G01.3 | Compare exact recovered registry to overlay and resolve differences | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G02 — Απογραφή branch/PR και exact HEAD

- Owner: governance; R5: R45-GOV-01; scope: Enumerate active branches/PRs with pagination; exact heads/CI/merge ancestry; compare patch IDs and do not overwrite dirty worktrees.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: []; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G02.1 | Validate canonical repository and owner inventory | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G02.2 | Record one active owner and branch per function | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G02.3 | Check no retired repo write or duplicate engine | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G03 — Κοινό μητρώο και locks

- Owner: governance; R5: R45-GOV-04; scope: Private canonical registry, compare-and-swap leases with file scopes and expiry; reconcile open PR before reclaim.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/gs-applabs","ref":"NEXT-22","scope":"Reconciled immutable-ID status overlay and graph validator; atomic file-scope leases not implemented."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G03.1 | Validate all IDs and dependency edges | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-G03.2 | Implement atomic file-scope ownership leases | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G03.3 | Test concurrent claims and stale lease recovery | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G04 — Release manifest

- Owner: governance; R5: CORE-06; scope: Single version source, artifact manifest, release channels, SHA256, signing/provenance, compatible UI/ABI/runtime and rollback.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/gs-applabs","ref":"48275446952","scope":"Frozen six-product release metadata, source and digest audit; family-wide release contracts remain open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G04.1 | Validate exact release source and asset digests | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G04.2 | Extend release contract to active product catalog | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G04.3 | Reject missing or inconsistent manifest in CI | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G05 — Ασφάλεια, άδειες, ιδιωτικότητα

- Owner: governance; R5: CORE-02; scope: Dependency licences/SBOM, security scans, private/public allowlists, consent and data minimization.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"48463997822","scope":"Defender, secrets, dependency and private-data trace scans; threat models and SBOMs for every repository remain open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G05.1 | Produce per-app threat model and SBOM | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G05.2 | Run secrets dependency and private-data audits | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G05.3 | Resolve verified findings with exact CI | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G06 — Κοινή CI/QA πολιτική

- Owner: governance; R5: CORE-05; scope: Exact SHA functional gates, physical tests separate from VM, failing logs recovery, independent candidate freeze, evidence IDs.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"48465404322","scope":"Exact-hash clean Windows E2E matrix and explicit physical limitations; common full QA policy not fully certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G06.1 | Run clean install upgrade uninstall rollback matrices | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G06.2 | Record exact hash and VM evidence per product | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G06.3 | Record independent physical acceptance or explicit block | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-G07 — Κοινό installer/update συμβόλαιο

- Owner: governance; R5: CORE-06; scope: Per-app installers and update contracts, offline/upgrade/uninstall/rollback, no forced shared dependency deletion. Installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/gs-applabs","ref":"334de64702aeb23f8421c8478d199a08519a8366","scope":"Shared release preflight and updater standard merged, individual rollout and rollback still open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-G07.1 | Maintain one release preflight and updater standard | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G07.2 | Exercise interruption rollback and invalid payload rejection | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-G07.3 | Verify adoption in each active product | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-U01 — Συμφιλίωση WinForms 0.6.0/0.6.1

- Owner: Opsis.UI-public; R5: CORE-04; scope: Public source only; preserve compatible assembly ABI and exact frozen DLL; historical private master archived.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U01.1 | Inventory common WinForms UI ABI and canonical assembly source | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U01.2 | Verify exact shared DLL and host load context | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U01.3 | Exercise existing consumer contract regression | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-U02 — Ανεξάρτητη παραγωγή WPF 0.6.1

- Owner: Opsis.UI-public; R5: CORE-04; scope: Build .NET11 independently; exact ZIP/DLL/hash and assembly 0.6.1.0; recover prior failures.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis.UI-public","ref":"48283155646","scope":"Exact public WPF producer ZIP and DLL plus consumer jobs; stable promotion and full private history remain open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U02.1 | Build reproducible public WPF package | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U02.2 | Verify DLL identity and package hashes | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U02.3 | Complete independent WPF producer acceptance | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-U03 — DeferredRowsGetRealStateAfterDetection

- Owner: GearWin; R5: CORE-04; scope: Preserve prior fix; verify detection lifecycle and exact frozen WPF DLL on GearWin current candidate.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/GearWin","ref":"48465369202","scope":"Original DeferredRowsGetRealStateAfterDetection explicitly passed; complete DLL/native matrix remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U03.1 | Pin GearWin WPF dependency and installed hash | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-U03.2 | Pass deferred row detection regression | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U03.3 | Run all-language native UI matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-U04 — Loaded WPF DLL Kombos

- Owner: Kombos; R5: CORE-04; scope: Verify exact output/loaded WPF assembly and hash, prior post-test failure evidence; no repeat of passed scope.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis.UI-public","ref":"48283155646","scope":"Kombos consumer job 148231680035: 156/156 tests and deployed DLL hash; candidate publication not authorized."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U04.1 | Pin Kombos WPF dependency and installed hash | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U04.2 | Pass exact WPF consumer build and tests | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U04.3 | Certify candidate lifecycle without publication | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-U05 — ENFIA WPF

- Owner: EnfiaPro; R5: CORE-04; scope: Recover failed CI and exact pin admission without weakening guards.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"48464399288","scope":"Merged exact WPF acceptance, 869-test candidate and deployed hash; production pin not promoted."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U05.1 | Pin ENFIA WPF dependency and deployed hash | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U05.2 | Pass exact WPF consumer tests | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U05.3 | Certify upgrade and rollback against candidate | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-U06 — PGK private WPF

- Owner: Pagkosmia-Logotechnia; R5: CORE-04; scope: Recover private CI evidence, exact WPF DLL and publication restrictions; public synthetic evidence separate.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Pagkosmia-Logotechnia-App","ref":"48304615491","scope":"Exact WPF reader runtime and synthetic fixture passed; real R376 not certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U06.1 | Pin PGK WPF dependency and deployed hash | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U06.2 | Exercise real reader corpus in WPF | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-U06.3 | Verify installer acceptance with permitted corpus | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-U07 — Καθολική consumer matrix

- Owner: Opsis.UI-public; R5: CORE-04; scope: GearWin/Kombos/Chronikologio/HELLENIKA/public PGK/private PGK/ENFIA, independent producer, stable only after gates.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U01","GS2-U02","GS2-U03","GS2-U04","GS2-U05","GS2-U06"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U07.1 | Verify one canonical WPF producer and consumer pins | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U07.2 | Remove redundant producer dependencies | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U07.3 | Pass all five consumer integration gates | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-U08 — 0.7 design system

- Owner: Opsis.UI-public; R5: CORE-04; scope: Separate common 0.6.1 tokens from advanced Shell 0.7 APIs; compatibility and optional adapter.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U01","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-U08.1 | Inventory common UI composition API | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U08.2 | Verify versioned ABI and compatibility with existing apps | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-U08.3 | Test reduced-motion and fallback | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-O01 — RC Windows 2025 gate

- Owner: Opsis; R5: R45-GOV-01; scope: Recover exact run 47803343694 evidence, fix only concrete failures, preserve Windows 2022 gate.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"365eedb13425c9780126cb254bd2628887f9187b","scope":"Existing canonical catalog kept; duplicate JSON properties rejected and independent Safe Mode reduction allowed. Full mapping of all module IDs to actual runtime owners still open. First test compile failure duplicate local corrected without removing assertion; current CI pending. Corrected Windows 2022 core job PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O01.1 | Inventory Opsis module identities and owners | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O01.2 | Validate dependency graph and registration invariants | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O01.3 | Exercise module registry on actual host | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-O02 — Native containers/recovery

- Owner: Opsis; R5: OPS-01; scope: Preserve native containers; migration and rollback/crash recovery; prior 47803343426 scoped.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"f985b1667b2ef11a608f48f306548b208122aca1","scope":"Recovery Hub allowlist and snapshot include managed-theme receipts and DeskZones preset library."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O02.1 | Exercise recovery UI and journal on real profile | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O02.2 | Inject failed writes and verify rollback | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O02.3 | Verify native registry recovery with approved test profile | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-O03 — Shell Authority / reservation broker

- Owner: Opsis; R5: OPS-01; scope: Existing DeskStrip/ReplacementTaskbar ownership and per-monitor/edge reservation transaction; fail closed, restore on crash.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O18","GS3-O20","GS2-G04"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O03.1 | Validate shell feature admission and dependencies | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O03.2 | Test compatibility hold and owner isolation | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O03.3 | Run native desktop feature acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O04 — DeskStrip και FLOAT

- Owner: Opsis; R5: OPS-01; scope: Existing pin/group/preview/DPI; FLOAT left/right attached or optional floating; compact/glass/flat/retro/high contrast profiles, no duplicate bar.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O03","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"33835695998731ef19f12cdb2bce5859912b3444","scope":"Explorer restore: optional explicitly reviewed omission of already open verified local folders, stable owner/layout/selection checks before append. Rainmeter mixed data-only String/Bar/Histogram/Shape/Image stacked rows, using native validated widget renderer; arbitrary mixed placement unsupported."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O04.1 | Audit existing desktop feature controls and wiring | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O04.2 | Implement missing confirmed behavior in existing owner | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O04.3 | Run focused native UI tests | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O05 — Native Taskbar / alternate appearance

- Owner: Opsis; R5: OPS-01; scope: Preferences and opt-in replacement; layouts, previews, pins, native restoration, no unsupported OS patch.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O03","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"f985b1667b2ef11a608f48f306548b208122aca1","scope":"Official theme versions managed by existing bundle owner, side-by-side update, idempotent install, version receipts and digest validation, refuse removal of edited presets, compensating removal rollback and recovery snapshot. No automatic apply or active-setting rollback. Screenshots, crash recovery and production catalog still open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O05.1 | Audit existing appearance controls and settings persistence | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O05.2 | Implement missing confirmed behavior without parallel owner | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O05.3 | Run theme and rollback acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O06 — Start, launcher, search

- Owner: Opsis; R5: CORE-01; scope: Native Start preferences, launcher/search handoff, shortcut ownership, respect Windows fallback and accessibility.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O03","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"10071a738cf8775907dfc382feee5a9d3f5f5531","scope":"Bound command history input, filter application IDs and control characters, explicit clear/remove with error feedback, direct catalog feature routing, keyboard result actions. Full restart and accessibility acceptance deferred."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O06.1 | Validate command search and history input | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O06.2 | Test command routing and restart persistence | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O06.3 | Exercise keyboard navigation and accessibility | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O07 — Explorer tabs/command bar/context

- Owner: Opsis; R5: OPS-01; scope: Tabs/navigation persistence, command bar, context menus, supported native helper only if necessary; capability and restore tests.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O03","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"7e8e47c6529b5326bfad44f7cd8b26b57f2a1da9","scope":"Composite native widget editor preserves visual row payloads across reordering, revert, preview and save; strict serialized size limit."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O07.1 | Inventory existing desktop layout behavior | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O07.2 | Close confirmed feature gaps in existing modules | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O07.3 | Verify mixed DPI multi-monitor behavior | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O08 — Quick Settings, Notifications, Volume, Spotlight

- Owner: Opsis; R5: OPS-01; scope: Supported surfaces only; no duplicate notification or media control ownership.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O03","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"b9cbeddd9141f7961ebff553cdb51cdae8a244bd","scope":"DeskStrip ordered group launches now single-flight across monitors with cancellation, admission checks and truthful request/skip/failure counts."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O08.1 | Inventory existing workspace and automation settings | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O08.2 | Implement confirmed missing behavior in current engines | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-O08.3 | Test session changes and cancellation | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O09 — Global tray/context menu

- Owner: Opsis; R5: OPS-01; scope: Optional GS Tray/context menu aggregation, stable command IDs, native fallback, no duplicated hotkeys.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-O03","GS2-G05","GS3-O24"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O09.1 | Recover exact original scope before coding | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O09.2 | Implement only approved behavior in existing owner | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O09.3 | Run security and native acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O10 — Plugin SDK/ABI

- Owner: Opsis; R5: CORE-02; scope: Exact shared ABI/DLL, SDK1 compatibility, SDK2 worker boundaries, hash-bound consent, bounded IPC and lifecycle.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-U01","GS3-G09","GS3-O16"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"de23a066f1c5746f5110bcd5caac38e12845bd5a","scope":"Exact host and both plugin assembly identities, product admission and shared hash checks, invalid/duplicate Crawler fixtures and real loader passed. Latest full CI in progress. Exact core actual SDK2 worker protocol/lifecycle and real plugin host approval/load passed. Scoped trust fixtures and distinct provider ownership verified; 0.7 current rerun separate. Exact supported provider matrix and live four-app coexistence PASS; 0.7 candidate test on pinned development providers separately PASS. Not all latest standalone releases or physical hardware. Exact adoption compatibility workflow 48502038392 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O10.1 | Validate plugin identity ABI and product compatibility | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O10.2 | Verify shared lifecycle and scoped trust approval | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O10.3 | Pass actual current hosted provider matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-O11 — Wallpaper renderer/Motion Fields

- Owner: Opsis; R5: OPS-03; scope: Single renderer interface, WEBM/static fallback, Motion Fields, frame pacing, suspend/battery/device loss. ChatGPT wallpaper/renderer lane.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O02","GS3-O18"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"94972fa1bcf46e13acc580093789f76a9196e161","scope":"Weather Scene Composer: complete editor for all existing scene fields; load, update with recovery snapshot, save new, validated portable JSON review and export; existing Weather renderer unchanged."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O11.1 | Validate weather and media source admission | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O11.2 | Test resource bounds and fallback | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O11.3 | Run actual weather and wallpaper playback matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O12 — Cinematic ownership/licensing

- Owner: Opsis; R5: OPS-03; scope: Audit cinematic source/rights, move research to correct owner; optional AMD/Vulkan, no CUDA/mandatory SDK; no duplicate renderer.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-O11","GS2-G05"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O12.1 | Recover exact wallpaper/security requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O12.2 | Implement missing safety checks in existing wallpaper engine | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O12.3 | Run malformed asset and native acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O13 — Wallpaper artistic/resource gates

- Owner: Opsis; R5: OPS-03; scope: Native FHD/UHD assets, approved art, stable camera, believable distinct motion, no repetitive effects except justified climate; physical AMD tests.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-O11"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O13.1 | Recover exact wallpaper follow-on requirements | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O13.2 | Implement approved scene functions in existing renderer | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O13.3 | Verify resource and visual acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O14 — Family integration/safe installer

- Owner: Opsis; R5: CORE-06; scope: Family discovery, verified dependencies/manifest, opt-in install/rollback; standalone independent.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O10","GS2-G07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"940bdbb2b312cabbc39f53a6f487d18cda72258a","scope":"Exact published 3625 MP4 copied as soundtrack under existing Spectrum-only presentation; interactive intro mandatory, silent remains silent, bounded poster fallback; new source/digest and installed intro CI pending."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O14.1 | Verify exact setup intro asset identity | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O14.2 | Exercise interactive and silent setup intro behavior | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-O14.3 | Verify poster fallback and install launch order | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-O15 — 3750 final acceptance

- Owner: Opsis; R5: CORE-05; scope: Exact version/gates/release manifest; mandatory visual approval of canonical glass Spectrum and authentic reproduced splash GS3-O24.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O29","GS2-G06"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-O15.1 | Run complete exact 3750 installer matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O15.2 | Verify recovery and unchanged user settings | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-O15.3 | Complete physical acceptance or record explicit block | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-M01 — Συμφιλίωση PR/native candidate

- Owner: OpsisMediaSuite; R5: UX-09; scope: Compare PRs 45/48/49 and actual candidate; preserve A3/taskbar fixes, no blind merges.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M01.1 | Inventory unified player and converter ownership | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M01.2 | Verify single lifecycle and configuration path | unassessed | AUDIT_EXISTING_OWNER_FIRST | 867c5fb exact 49275509158 job 151604504921 571/571 PASS; real converter settings restore/stale controls and active FFmpeg drain. Full single configuration owner still open. |
| GS2-M01.3 | Exercise unified startup and shutdown | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-M02 — Media transport/session

- Owner: OpsisMediaSuite; R5: UX-02; scope: One session owner, real state, shared audio capture policy, media keys arbitration and cleanup.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M01","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M02.1 | Verify shared media transport contract | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M02.2 | Test host commands and identity checks | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M02.3 | Run native SMTC integration | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-M03 — Native DSP/converters/subtitles

- Owner: OpsisMediaSuite; R5: UX-03; scope: Native audio/video, DSP, conversion/subtitles/track readback, lifecycle and quality.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"48463997757","scope":"Real FFmpeg conversion and native DSP integration tests; physical audio output remains blocked."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M03.1 | Run real FFmpeg conversion fixtures | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M03.2 | Verify DSP and native playback behavior | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M03.3 | Verify physical audio output and device changes | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-M04 — Creative/Collage A3

- Owner: OpsisMediaSuite; R5: UX-05; scope: Free canvas, shape rotation, fonts/colors, titles, templates, effects, undo/redo, export/print and unsaved edits.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"932a3928a1cb6b50e898a8952d53f3f60a2a697f","scope":"Unified Collage A3 source integrated; full creative/print acceptance not claimed."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M04.1 | Verify unified Collage A3 document persistence | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M04.2 | Test export dimensions and failure recovery | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M04.3 | Run real print and creative output acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-M05 — Electron security

- Owner: OpsisMediaSuite; R5: CORE-02; scope: Lockfile/support, secure preload/IPC, codec licences, native package and installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M01","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"fe9a6d3668564194d8c900005fe1c9e735a2e8fd","scope":"Exact dependency audit and security/unit/local path tests PASS, including new stream identity test; renderer self-test also PASS. Existing renderer IPC and navigation static security gates PASS and selected file ticket regression PASS; broad audit of remaining channels not closed. Existing local media grant invalidates changed file identity and rechecks consent snapshot. Exact CI pending; native open remains path-based, no complete TOCTOU guarantee. Exact latest 48498929825 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M05.1 | Audit renderer IPC and navigation privileges | implemented | VALIDATE_EXISTING_SOURCE | — |
| GS2-M05.2 | Run dependency and local-path security tests | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M05.3 | Resolve remaining confirmed security findings | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-M06 — Media Suite 3.0 acceptance

- Owner: OpsisMediaSuite; R5: UX-10; scope: Standalone exact 3.0 candidate, physical audio/render endpoint, CI and installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M02","GS2-M03","GS2-M04","GS2-M05","GS3-M08","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"48463997822","scope":"RC package and installer lifecycle accepted in VM; physical audio/native and release gates open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-M06.1 | Verify RC package and exact installer payload | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M06.2 | Exercise install upgrade uninstall and rollback | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-M06.3 | Complete physical audio and native release gates | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-N01 — 0.31 host/UI compatibility

- Owner: OpsisNewsCrawler; R5: CORE-04; scope: 0.31 standalone and exact 0.6.1 host pin; legacy 2.8 via 0.30.1; no hash bypass.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-U01","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-N01.1 | Verify single Crawler integration identity and package contract | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N01.2 | Exercise hosted and standalone modes independently | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N01.3 | Pass exact current provider integration matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-N02 — Canonical news/weather/economy provider

- Owner: OpsisNewsCrawler; R5: NEWS-03; scope: One provider owner, cache TTL/source timestamps and attribution, failure handling.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-N01","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisNewsCrawler","ref":"c73823dc251ca404d37bce46b9a30f9653066f93","scope":"Exact source refresh serialization, reuse and cancellation tests with injected HTTP provider PASS; live external provider cadence remains unverified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-N02.1 | Enforce shared provider request budgets across parallel refreshes | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N02.2 | Track first failure and dormant classification across retries | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N02.3 | Verify real provider cadence and cancellation matrix | implemented | VALIDATE_EXISTING_SOURCE | — |

### GS2-N03 — Calendar/alert feed

- Owner: OpsisNewsCrawler; R5: NEWS-02; scope: Feed contract, cross-app dedup and bounded notification dispatch.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-N02","GS2-C02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/san-shmera","ref":"48459096196","scope":"Real News Crawler feed contract passed on 2.0 integration; full alert lifecycle remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-N03.1 | Verify calendar feed contract and alert lifecycle | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-N03.2 | Exercise duplicate alert prevention and settings persistence | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-N03.3 | Run actual cross-app feed test | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-N04 — Optional AI gateway

- Owner: OpsisNewsCrawler; R5: CORE-02; scope: Use Kombos optional gateway; no new credential store/mandatory paid API; local fallback.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-N02","GS2-K02"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-N04.1 | Recover exact cross-app provider requirements | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-N04.2 | Implement approved permission and fallback bridge | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-N04.3 | Test host and gateway interoperability | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-N05 — Standalone/plugin acceptance

- Owner: OpsisNewsCrawler; R5: CORE-05; scope: Supported host compatibility, security/feed and exact installer; 3.6 adapter separate.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-N01","GS2-N02","GS2-N03","GS3-N07","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisNewsCrawler","ref":"48465295632","scope":"Merged standalone/host integrated installer matrix including update helper; release publication not done."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-N05.1 | Verify standalone and integrated installer payloads | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N05.2 | Test update helper and rollback | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-N05.3 | Pass final packaging gate without publication | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-C01 — Chronikologio rights/physical

- Owner: san-shmera; R5: CHR-01; scope: Verify actual rights scope and physical 0/9 baseline, exact evidence, separate metadata from release.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G05","GS2-G02"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-C01.1 | Inventory calendar sources and rights | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C01.2 | Validate offline source provenance and data safety | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-C01.3 | Close confirmed missing rights and coverage | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-C02 — Canonical calendar/feed

- Owner: san-shmera; R5: CHR-01; scope: Stable event IDs, DailySnapshot date/region/language, feed exchange/private opt-in.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-C01","GS2-G04"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/san-shmera","ref":"b34296bbf798bec98cddb85540207994719727a3","scope":"Exact core and plugin test step passed in job 148999871559: canonical wire payload compared to both regional stores and both languages for 366 dates, with UTF8 bound. Remaining installer job still running; independent historical source rights not certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-C02.1 | Verify ICS parse import recurrence and exception handling | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C02.2 | Exercise export round-trip and personal models | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C02.3 | Validate canonical feed data | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-C03 — WPF cultural experience/data

- Owner: san-shmera; R5: CHR-01; scope: Timeline, offline corpus, accessibility, WPF 0.6.1 and approved visuals.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-C02","GS2-U07","GS3-C06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/san-shmera","ref":"48459096231","scope":"WPF preview and genealogy integration; all-culture native accessibility and rights gates open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-C03.1 | Verify WPF navigation and genealogy integration | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C03.2 | Exercise all-culture accessibility and theme matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-C03.3 | Validate rights and preview resources | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-C04 — 2.0 publication/plugin

- Owner: san-shmera; R5: CORE-05; scope: Rights, actual upgrade, plugin ABI/standalone certification; reconcile published 2.0 first.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-C03","GS3-G09","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/san-shmera","ref":"478603493fde3811668ad9ab3073ea3576fa5a57","scope":"Exact final 2.0 candidate passed existing plugin package and standalone WPF candidate workflow; draft publication skipped."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-C04.1 | Verify hosted plugin and standalone 2.0 candidate | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C04.2 | Run exact upgrade and uninstall matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-C04.3 | Complete production acceptance before promotion | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-W01 — Maintenance authority

- Owner: GearWin; R5: GW-03; scope: Single owner, no competing shell registry writers, diagnostic snapshot/explicit delegation.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-G05","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-W01.1 | Audit maintenance privilege and feature admission | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-W01.2 | Test explicit consent and fail-closed policy | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-W01.3 | Validate native safety matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-W02 — Migration/diagnostics

- Owner: GearWin; R5: GW-02; scope: Planner, inventory, rollback/recovery, driver backups, signed sources, no destructive defaults.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-W01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/GearWin","ref":"48465369202","scope":"117 migration regression tests passed; native migration/restore acceptance remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-W02.1 | Verify migration data and application identity | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-W02.2 | Test actual restore and interrupted migration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-W02.3 | Run native clean destination acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-W03 — 7.1 closure queue

- Owner: GearWin; R5: GW-03; scope: Preserve 92-item local ROADMAP and historical weights; separate from 7.5; close actual gaps.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U03","GS2-W01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/GearWin","ref":"bfb5ff66a8501ad144a1211f93ac87783e4c55a8","scope":"Parallel active development owner's focused checks PASS; no frozen release or competing branch edited by ACC04."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-W03.1 | Run focused maintenance regression without touching frozen release | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-W03.2 | Verify UI localization and status consistency | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-W03.3 | Complete confirmed defect queue | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-W04 — GearWin exact release

- Owner: GearWin; R5: CORE-05; scope: Current maintenance/authorized candidate full recovery and certification; installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-W02","GS2-W03","GS3-W05","GS2-U07","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/GearWin","ref":"7152b619dcf77a7ef128fafa36e463131d03c3a0","scope":"Parallel owner exact installer E2E six Windows 2022/2025 fresh/from-latest/in-app jobs PASS; physical recovery remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-W04.1 | Verify exact installer intro and deployed files | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-W04.2 | Run installation and rollback matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-W04.3 | Complete native final certification | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-K01 — AI provider/privacy/plugin trust

- Owner: Kombos; R5: KOM-03; scope: Existing PluginTrust and GatewayServer; consent, scoped tokens, no paid calls by default.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G05","GS2-U04"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"5fa8412c3887e67094ecf3838c4236bf22c1d708","scope":"Exact 174/174 tests including existing PluginTrust and GatewaySafety plus installer PASS; no full privacy certification."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-K01.1 | Verify plugin trust and loopback request admission | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K01.2 | Reject malformed HTTP content and message payloads | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K01.3 | Prevent provider error secrets leaking to client or diagnostics | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-K02 — Shared opt-in gateway

- Owner: Kombos; R5: KOM-03; scope: Authenticated local gateway, request limits/cancel/timeout/fallback and typed API.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-K01","GS2-G04"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"7135b37899d0bb0ed8fe89e772138aa36df4271e","scope":"Exact build/tests 176/176 PASS. Browser-origin and fetch-metadata denial, duplicate JSON field rejection, native loopback client fallback with injected providers. Does not authenticate arbitrary local processes or certify all cross-app consumers; installer pending. Exact installer 48502609298 PASS; wider cross-app matrix open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-K02.1 | Bound gateway cancellation and listener restart | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K02.2 | Prevent duplicate paid fallback after response failure | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K02.3 | Run cross-app permission and provider fallback tests | implemented | VALIDATE_EXISTING_SOURCE | 5853141 exact 49275571390 job 151604726186 200/200 PASS; GET /v1/models and local auth scoped. Actual external-client permissions open. |

### GS2-K03 — AnywhereBar/commands

- Owner: Kombos; R5: CORE-01; scope: Command palette, conflict-free global shortcuts/overlay, explicit action registration.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-K02","GS3-G09"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"da23ec3ea327b6752b1531ff8a69c6291fe63897","scope":"Existing AnywhereBarWindow in exact green candidate; optional shell negotiation still not verified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-K03.1 | Verify existing AnywhereBar and shell integration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-K03.2 | Exercise optional shell negotiation | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-K03.3 | Test visibility and fallback under host shutdown | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-K04 — Kombos release acceptance

- Owner: Kombos; R5: CORE-05; scope: Exact build/tests/privacy, optional provider smoke and WPF acceptance; installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-K02","GS2-K03","GS3-K05","GS2-U07","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"48465404322","scope":"Exact installer lifecycle five jobs pass; full physical and rollback acceptance not claimed."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-K04.1 | Verify exact WPF installer and update payload | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K04.2 | Run clean lifecycle and rollback acceptance | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-K04.3 | Complete physical usability gates | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-E01 — Legal/WPF baselines

- Owner: EnfiaPro; R5: ENF-01; scope: Recover private failed CI and legal source/rule versions separately.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02","GS2-U05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"48464399302","scope":"Postmerge regular test baseline passed; legal correctness remains separate."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-E01.1 | Verify exact WPF runtime and core test baseline | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E01.2 | Audit supported tax-year rule inputs | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E01.3 | Separate legal review from software certification | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-E02 — Official law intake

- Owner: EnfiaPro; R5: ENF-01; scope: Official source/date/hash, dedup/extraction, ambiguity review.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-E01","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"cb4f297e9748382dc1eac9a5628a651d3d993f6e","scope":"LawWatchRepoTests cover official FEK intake, gap fallback, missing PDF scan and memory; full official pipeline remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-E02.1 | Verify official FEK intake and provenance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-E02.2 | Exercise missing PDF and gap recovery | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E02.3 | Run automated editorial review queue | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-E03 — Versioned tax rule engine

- Owner: EnfiaPro; R5: ENF-01; scope: Existing deterministic Calculator per year, golden tests, versioned promotion/rollback.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-E02","GS3-E06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"48463780933","scope":"Calculation and rules regressions among 869/869 tests; tax-year human review not certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-E03.1 | Verify calculation and rounding fixtures | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E03.2 | Cross-check rules against official legal source | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-E03.3 | Record human-reviewed tax-year acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-E04 — E9/accessibility

- Owner: EnfiaPro; R5: ENF-03; scope: Import/export, property consistency, guided/expert, accessible and private storage.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-E01","GS2-U07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"5c3310aea586c3341247d455f585e963bbcc7952","scope":"Both exact CI PASS. E9 controls carry automation names/labels, AFM mask and explicit clipboard consent; STA test checks names and masking. Physical screen-reader and broad privacy review remain separate."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-E04.1 | Reject oversized external-link macro and formula E9 workbook inputs | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E04.2 | Exercise actual E9 import and audit round-trip with valid fixtures | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-E04.3 | Verify privacy and accessibility in E9 UI | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-E05 — ENFIA production

- Owner: EnfiaPro; R5: ENF-01; scope: Exact rules/source package, WPF regression, legal traceability and installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-E03","GS2-E04","GS3-E07","GS2-G06"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-E05.1 | Verify all tax rule and E9 prerequisites | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-E05.2 | Run exact final candidate build and installer | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-E05.3 | Record legal and release acceptance separately | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L01 — HELLENIKA canonical corpus/leases

- Owner: HELLENIKA; R5: HEL-02; scope: Canonical passage IDs, source inventories, active translation leases, no overlap.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G03"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L01.1 | Inventory canonical works and immutable identifiers | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L01.2 | Validate corpus references and deduplicate work | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L01.3 | Verify recovered source and editorial inventory | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L02 — Philological completion

- Owner: HELLENIKA; R5: HEL-02; scope: Direct translation, corrections, provenance and explicit editorial states.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L01","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/HELLENIKA","ref":"47780346744","scope":"Canonical offline corpus and provenance audit; independent passage-level philological review incomplete."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L02.1 | Verify provenance and offline corpus checks | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L02.2 | Track passage-level translation and editorial review | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L02.3 | Complete independent philological acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L03 — Private corpus materialization

- Owner: Pagkosmia-Logotechnia; R5: PGK-01; scope: Recover private WPF/snapshot failure logs, materialize permitted corpus and reconcile checkpoints without fabricated coverage.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: failed_ci; dependencies: ["GS2-G02","GS2-G05"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L03.1 | Recover real permitted PGK corpus bytes | unassessed | AUDIT_EXISTING_OWNER_FIRST | Private ea3c35f actual integration 49263045180 failed; logs unavailable 404 BlobNotFound. No real corpus credit. |
| GS2-L03.2 | Verify exact archive hashes before materialization | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L03.3 | Run public reader against full actual corpus | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L04 — Translation/illustration pipeline

- Owner: Pagkosmia-Logotechnia; R5: PGK-02; scope: Book/block IDs, actual translation integration, five approved interiors per book where required, visual continuity and rights.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L03","GS2-G03"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Pagkosmia-Logotechnia-App","ref":"ba9ffdf98b1655eeede986c2403f7283bfb78bb5","scope":"Translation batching and illustration integration tools in public canonical source; actual approved artwork and materialization not verified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L04.1 | Verify translation and illustration integration tools | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-L04.2 | Materialize approved art and translated content | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L04.3 | Run editorial review of actual works | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L05 — Public/private projection

- Owner: Pagkosmia-Logotechnia; R5: PGK-01; scope: Canonical private source and deterministic allowlisted projection, check LibraryRepository overlay divergence.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L03","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Pagkosmia-Logotechnia-App","ref":"48486273921","scope":"Archive admission and editorial tests pass, actual R376 bytes unavailable; no corpus completion."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L05.1 | Verify archive admission and tampering rejection | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L05.2 | Recover R376 real permitted archive | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L05.3 | Run complete corpus consistency and reader checks | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L06 — Shared reader primitives

- Owner: HELLENIKA; R5: HEL-03; scope: Compare source; extract only proven generic stateless functionality with adapters, not merged translation engine.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-L01","GS2-U07","GS2-G05"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L06.1 | Recover original reader scope and verify WPF contract | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L06.2 | Implement confirmed reader gaps using existing WPF owner | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L06.3 | Run privacy and accessibility acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-L07 — HELLENIKA offline acceptance

- Owner: HELLENIKA; R5: CORE-05; scope: Exact Windows CI/offline corpus/export, canonical audit and editorial scope; installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L02","GS3-L09","GS3-L10","GS2-U07","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/HELLENIKA","ref":"47780346744","scope":"Actual prior offline reader and installer acceptance; new exact production corpus acceptance after merge pending."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L07.1 | Verify exact offline reader and installer on actual corpus | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-L07.2 | Run current translation and editorial acceptance | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS2-L07.3 | Verify final export and production corpus identity | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS2-L08 — PGK coordinated release

- Owner: Pagkosmia-Logotechnia; R5: CORE-05; scope: Private/public source sync, approved corpus, verified offline and release; installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-L04","GS2-L05","GS3-L11","GS3-L12","GS2-U07","GS2-G06"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-L08.1 | Verify actual corpus translation and illustration gates | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L08.2 | Run exact WPF package and installer | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-L08.3 | Complete release acceptance without duplicate repository | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-D01 — Published catalog

- Owner: gs-applabs; R5: WEB-01; scope: Approved public releases only, no private content, exact versions and checksum links.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/gs-applabs","ref":"48275446952","scope":"Six exact stable public products in release-spec audit; broader approved catalog open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-D01.1 | Verify stable public product catalog and identities | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-D01.2 | Expand verified catalog to approved applications | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-D01.3 | Audit asset and manifest consistency | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-D02 — Distribution acceptance

- Owner: gs-applabs; R5: WEB-02; scope: Links, artifact hashes, installer and website smoke; no stale metadata.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-D01","GS3-D03","GS2-G07","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/gs-applabs","ref":"48465185356","scope":"Six-product clean install/uninstall public distribution postmerge; full upgrade, rollback and signing not covered."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-D02.1 | Verify clean public installer lifecycle | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-D02.2 | Test upgrade rollback and tampered package rejection | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-D02.3 | Complete approved distribution matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-A01 — Archived Appearance

- Owner: OpsisAppearance; R5: historical; scope: Read-only legacy reference, attribution, successor Opsis, no separate engine.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-G02"]; historicalOnly: true
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-A01.1 | Read-only verify retired Appearance ownership | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A01.2 | Record canonical built-in replacement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A01.3 | No archived repository modifications | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-A02 — Archived MediaPlayerPro

- Owner: OpsisMediaPlayerPro; R5: historical; scope: Read-only map missing functions to Media Suite, no separate release.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-G02"]; historicalOnly: true
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-A02.1 | Read-only verify retired media player ownership | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A02.2 | Record Media Suite successor | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A02.3 | No archived repository modifications | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS2-A03 — Educational repository

- Owner: -; R5: historical; scope: Preserve README; no work beyond inventory without approval.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-G02"]; historicalOnly: true
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS2-A03.1 | Read-only verify placeholder repository disposition | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A03.2 | Record owner decision before any migration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS2-A03.3 | No placeholder repository modifications | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-G08 — Environment preflight

- Owner: governance; R5: CORE-05; scope: .NET11 SDK approved feature band, Git/MSVC/SDK/Inno per workload, PS5.1 shell/encoding/exit codes, explicit unavailable gates.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Kombos","ref":"48465404322","scope":"Existing installer build and E2E executed with Windows PowerShell 5.1; broader environment preflight open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-G08.1 | Verify Windows PowerShell 5.1 environment preflight | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-G08.2 | Test clean machine dependencies and failure diagnostics | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-G08.3 | Apply preflight across active apps | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-G09 — Ownership/interop

- Owner: governance; R5: R45-GOV-04; scope: ABI 1.0.0.0 with additive adapters; feed/calendar/media/layout/notification/command APIs; safe same-user IPC; unique owner; no private DB cross access.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-G04","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"48293913520","scope":"Four-app coexistence and live media transport under existing host contract; capability coverage remains partial."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-G09.1 | Verify cross-app capability ownership and negotiation | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-G09.2 | Run live four-app coexistence and transport | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-G09.3 | Complete capability and safety matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O16 — Controlled 3750/3800 Core baseline

- Owner: Opsis; R5: R45-GOV-01; scope: Audit Claude/3600 and PR ancestry/patch-ID; OpsisModCore, RuntimeSessionPolicy, AppSettings, HardwareProfileService, RecoveryHub, PluginHost; preserve exact version and branch.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O01","GS2-G02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19","scope":"Existing CoreStartupScope rejects duplicate owner registration and compensates once; focused regression added. Exact CI pending. Exact 48493964202 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O16.1 | Reject duplicate lifecycle owner registration and rollback once | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O16.2 | Verify dependency-ordered start stop and cancellation | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O16.3 | Exercise existing host lifecycle on exact Windows build | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-O17 — Dependency Manager/Windows abstraction

- Owner: Opsis; R5: CORE-06; scope: Required/optional/build-only exact version/hash/licence, Win32/COM STA, WebView2/FFmpeg/Vulkan/VC on demand, consent and verified offline cache.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O16","GS3-G08","GS2-G05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"f2b30c95381424a9e81e095a3e02feaf4763c8eb","scope":"Exact Windows 2022 job 148986492030 logged manifest runtime identity and R118 runtime dependency identity/version PASS; no physical dependency environment inference."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O17.1 | Verify dependency manifest and runtime version admission | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O17.2 | Test missing and corrupt dependency fallback | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O17.3 | Validate installer and runtime contract match | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-O18 — Core lifecycle/module graph

- Owner: Opsis; R5: CORE-05; scope: Existing graph with requires/conflicts/health, lazy lifecycle start/suspend/resume/stop/dispose, idempotency, timeout, failure isolation, unsubscribe; true splash startup contract.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O17","GS3-G09"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19","scope":"Existing ResourceEvidence treats nonfinite/out-of-range limits and invalid margin as unknown instead of calm. Exact CI pending. Exact 48493964202 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O18.1 | Reject malformed resource configuration without releasing safety hold | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O18.2 | Verify fair budgeted batches and resource events | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O18.3 | Run exact long-running resource and physical hardware acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O19 — Resources/events/settings

- Owner: Opsis; R5: CORE-05; scope: Bounded event bus, cancellation/backpressure/thread affinity; atomic settings/migration/LKG/crash journal; per-module resource budgets and real idle/active measurements.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O18"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O19.1 | Verify existing security compatibility and recovery owner coordination | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O19.2 | Inject startup and shutdown failure | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O19.3 | Run real Windows update and safe-mode acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O20 — Security/compatibility/recovery

- Owner: Opsis; R5: CORE-03; scope: SafeMode/WindowsUpdateGuard/Protection/Rollback, journals, Explorer restart/device loss/interruption, bounded retries, hash-bound plugin trust; restore owned changes only.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O18","GS2-O02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"33835695998731ef19f12cdb2bce5859912b3444","scope":"Existing Start launcher: screen-work-area clamping and DPI reflow, Ctrl+Alt+Shift+Esc alternative when Ctrl+Esc registration fails, close on workspace change or dock yield. Windows key stays native; full native takeover not claimed."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O20.1 | Verify shell authority and exact owner handoff | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O20.2 | Test Explorer restart and rollback journal | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O20.3 | Complete native original-user registry recovery gate | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O21 — Core integration/diagnostics/update

- Owner: Opsis; R5: CORE-06; scope: PluginHost/isolated worker same-user ACL IPC, handshake, rotating logs, diagnostics/correlation, update lifecycle; local fallback, no auto-start providers; actual host fixtures.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O19","GS3-O20","GS2-O10","GS2-G07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"f2b30c95381424a9e81e095a3e02feaf4763c8eb","scope":"Exact Windows 2022 job 148986492030 logged official update eligibility runtime product pin and maintenance invalid Crawler identity regression PASS. Exact Windows 2022 job logged PASS for actual primary journal and filesystem recovery phases 0/1/2, idempotency, and tampered bytes refusal. Interrupted phases constructed explicitly, not killed process. All three exact 3750 workflows 48498450726/752/765 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O21.1 | Verify shared updater transaction and compatibility admission | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O21.2 | Inject package replacement interruption and recovery | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O21.3 | Run exact update lifecycle acceptance | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-O22 — Independent Core QA

- Owner: Opsis; R5: CORE-05; scope: Startup/shutdown, graph, concurrent events/crash/missing dependencies, Windows 2022/2025 vs physical Win11, display/fullscreen/Explorer/rollback/soak vs baseline.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O21","GS2-O03","GS2-G06"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O22.1 | Verify combined Core and shell platform gates | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O22.2 | Run exact clean Windows native integration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O22.3 | Record full release acceptance limitations | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-U09 — Composition/Glass

- Owner: Opsis.UI-public; R5: CORE-04; scope: Existing Composition, native DLL/Glass, one primitive owner, tokens/DPI/reduced motion/accessibility/lifecycle/fallback; WinForms compatibility; Electron CSS/JSON not WPF DLL.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-U08","GS3-G09","GS3-G08"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis.UI-public","ref":"08457a7f24bb011de9e084cc6a1d2af390f17b37","scope":"Canonical public native/managed composition source compiled and lifecycle smoke passed. Private producer unchanged. Exact native composition lifecycle smoke with actual GlassState reduced-effects/high-contrast/safe-mode/battery fallback tests PASS. Environment overrides are simulated, physical display not certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-U09.1 | Verify canonical composition and glass source | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-U09.2 | Run reduced-motion high-contrast and fallback smoke | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-U09.3 | Complete exact 0.7 package and physical compatibility | implemented | VALIDATE_EXISTING_SOURCE | — |

### GS3-U10 — 0.7 producer gate

- Owner: Opsis.UI-public; R5: CORE-04; scope: Independent compile/test/package, target/ABI/hash; OPSIS/Crawler/Media/Calendar fixtures; candidate freeze, stable only after GS3-O28, keep 0.6.1 independent.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS3-U09","GS2-U01","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis.UI-public","ref":"d075624cb47569686459fda89041e76fe21461db","scope":"Public 0.7.0 candidate managed DLL identity/hash job 148987671700 PASS; native/managed companion manifest on 08457a7f PASS. d075624c changes CI only. No package published; consumer gate still open. Exact 3750 and pinned Crawler/Chronikologio candidate tests; previous attempt blocked by old hash gate. CI-only exact candidate digest passed to existing MSBuild gates, no consumer pins or release changed. Current CI pending. Exact corrected 48498804439 PASS including actual host and two plugins."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-U10.1 | Build and hash single public 0.7 provider | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-U10.2 | Test consumer compatibility without duplicate UI engine | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-U10.3 | Publish only after approved acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O23 — 0.7 integration

- Owner: Opsis; R5: CORE-04; scope: Use exact frozen producer once, preserve compatible plugin base, native fallback/safe mode, no mandatory full WPF migration.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O22","GS3-U10"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"6007432f31f97f3dfa0b3c6b91e040bc5fbe1bdc","scope":"Exact hosted plugin job passed ABI, shared byte checks, live load and actual default load context single DLL steps; remaining workflow still running at snapshot. Exact source artifact downloaded and SHA256 verified locally, Git blob 0e6df660cb4aa8369982c26fa86cc60453104ecc, 240640 bytes. Producer gate previously passed, exact adopted binary committed to development 3750; real live host gate step passed. No production release. Exact adoption compatibility workflow 48502038392 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O23.1 | Verify existing 3750 consumer UI contracts | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O23.2 | Integrate certified UI version only after producer gate | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O23.3 | Run mixed theme and DPI integration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O24 — Layout/rendering substrate + Spectrum/splash

- Owner: Opsis; R5: OPS-03; scope: Per-monitor work area/DPI/RTL/hotplug/fullscreen; reuse D3D11/D2D/DComp and caches, device loss, render budgets. Canonical authentic glass Spectrum and historical pre-2.6 splash from original assets, one identity, real startup checkpoints, no delay/duplicate/focus stealing, visual/latency tests. All visual changes ChatGPT.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O23"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"94972fa1bcf46e13acc580093789f76a9196e161","scope":"Scene editor and automation review UI wired to existing validation and persistence; native DPI/accessibility acceptance not yet tested."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O24.1 | Verify responsive layout and theme controls | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O24.2 | Run complete locale DPI and keyboard matrix | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O24.3 | Complete physical visual acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O25 — Widget host/dashboard

- Owner: Opsis; R5: OPS-04; scope: Catalog, consent, lifecycle, cached stale data; host rendering/provider domain data; common theme, keyboard, resize, dashboards/clock/calendar/feeds.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O24","GS2-O10"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"de23a066f1c5746f5110bcd5caac38e12845bd5a","scope":"Exact hosted job passed actual Crawler family active/installed/nonstandalone/navigation key/single owner validation, with invalid/duplicate staged fixtures. Actual SDK2 worker protocol and real supported hosted provider matrix passed; 0.7 live load step also passed on subsequent 6007432f. Exact adoption compatibility workflow 48502038392 PASS."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O25.1 | Verify plugin navigation and active owner mapping | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O25.2 | Exercise install activation and shutdown | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O25.3 | Run actual host integration with supported SDK | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-O26 — Appearance/profiles/alternate shells

- Owner: Opsis; R5: OPS-04; scope: Reuse actual engines, presets/glass/flat/retro/high contrast, per-monitor preview/apply/rollback, unsupported fallback; tray/hotkey arbitration and coexistence.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-O04","GS2-O05","GS2-O06","GS2-O07","GS2-O08","GS2-O09","GS3-O24"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"98128d469078d1de19838230c4abbfb2200d5d50","scope":"Greek/English contextual Help extended for recovery, explicit visualizer display, stop preview and cancelable workspace navigation."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O26.1 | Verify existing Help and feature navigation | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O26.2 | Exercise welcome guide and main UI lifecycle | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O26.3 | Run full all-theme all-language UX gate | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O27 — Audio visualizers/media widgets

- Owner: Opsis; R5: R45-MED-05; scope: Real Media Suite session read/control, native fallback, one consented loopback, stop inactive; never invent metadata; visualizer design ChatGPT.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O25","GS3-G09"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"c33dd73ca3d2df8e96bd3e183cffcf5600b67ae0","scope":"Portable visualizer style: strict schema and bounded JSON, preset/palette/size/position review, atomic persistence; retains current display, input consent, enabled and privacy settings."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O27.1 | Verify visualizer and shared native media routing | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O27.2 | Test controls across display and device changes | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-O27.3 | Complete physical audio and visual acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O28 — Four-app shell integration

- Owner: Opsis; R5: CORE-02; scope: Native/replacement taskbar, DeskStrip/FLOAT, DPI, Explorer restart; Crawler+Media+Calendar, no duplicate hotkeys/feeds/timers/reservations; all start/stop/crash orders; physical AMD.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O26","GS3-O27","GS3-N06","GS3-M07","GS3-C05","GS2-G06"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"148962358388","scope":"Exact fe0ce509 real hosted Crawler/Chronikologio job PASS, existing profile 3630 CI 48490940658 PASS; full physical and broader integration acceptance remain open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O28.1 | Run actual hosted Crawler and Chronikologio | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O28.2 | Run integrated Media Suite transport and device tests | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O28.3 | Complete supported suite coexistence acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-O29 — Final OPSIS installer

- Owner: Opsis; R5: CORE-05; scope: Exact candidate/version, no unexpected legacy payload, supported upgrade/clean/uninstall/native restore/settings; only approved wallpaper modes; canonical Spectrum and independent intro; installer last.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS3-O28","GS2-O14","GS2-G07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"8939d1a4fb99de4e0e9632b3a0ae6fe0d2233f19","scope":"Actual prior installer CI 48492191352 and 48492191308 Windows 2025 failed stale intro.webm check; exact guard fixed to shipped MP4; compatibility prior 48492191248 PASS. Current CI pending. Exact core and actual installer upgrade 48493964202/48493964147 PASS; Windows 2022/2025."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-O29.1 | Verify installer resource identity and exact MP4 asset compile gate | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O29.2 | Exercise actual upgrade rollback and installed payload | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-O29.3 | Complete distribution acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-N06 — 0.7 ticker/widgets/taskbar adapter

- Owner: OpsisNewsCrawler; R5: CORE-04; scope: Existing plugin/WidgetStudio/TaskbarWindow and COEXISTENCE; one ticker per surface, host reservations; lifecycle, DPI/theme/permission/fallback, compatible separate legacy artifact.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-N01","GS3-U10","GS3-O23","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-N06.1 | Recover exact SDK/UI extension requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-N06.2 | Integrate Crawler capability using existing host contract | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-N06.3 | Verify provider acceptance without parallel engine | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-N07 — Feed quality/economy/alerts

- Owner: OpsisNewsCrawler; R5: NEWS-01; scope: RSS/news/weather/commodities/currencies/calendar/dividends, timestamps/rate limits/offline/retries/dedup/opt-in; cultural feed contract and optional Kombos.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-N02","GS2-N03"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisNewsCrawler","ref":"48465295678","scope":"Economic calendar, feed activity/deadline and price/weather alert regressions in exact source; live coverage remains partial."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-N07.1 | Verify economic calendar and price weather alert rules | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-N07.2 | Exercise retry cadence and resource limits | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-N07.3 | Validate live provider coverage | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-M07 — 0.7 taskbar/media/widget adapter

- Owner: OpsisMediaSuite; R5: CORE-04; scope: Existing taskbar-policy/plugin, not WPF rewrite; real state/registration/ownership, mini-player work area/thumbnails/Jump List/media keys/fullscreen; no host/crash/multi-session/legacy.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M02","GS3-U10","GS3-O23","GS3-G09"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Opsis","ref":"48293913520","scope":"Real media transport and family compatibility; final 0.7 extension acceptance open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-M07.1 | Verify media transport under shared host contract | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-M07.2 | Integrate certified 0.7 extension when available | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-M07.3 | Test suite coexistence and fallback | implemented | VALIDATE_EXISTING_SOURCE | 867c5fb exact 49275509209 job 151604504507 15/15 plugin tests; actual host lifecycle not certified. |

### GS3-M08 — Native media/creative/physical

- Owner: OpsisMediaSuite; R5: UX-09; scope: Native audio/DSP, subtitle timing/tracks/converter errors/cancel/licensing; A3 canvas/rotation/text/templates/undo/export; Photo unsaved edits, ICC/metadata/print; physical audio and soak not VM.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-M03","GS2-M04","GS2-M05"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/OpsisMediaSuite","ref":"48298132193","scope":"Native MF playback and actual frame advancement passed before strict output gate blocked on missing render endpoint."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-M08.1 | Verify real native playback and frame advancement | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-M08.2 | Verify strict physical audio output evidence | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-M08.3 | Run creative and codec regression matrix | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-C05 — Chronikologio 0.7 adapter

- Owner: san-shmera; R5: CORE-04; scope: Existing IPluginWidgetProvider/IPluginHostSettingsAware, ABI/FeedKey, built-in calendar replacement only while active, fallback on stop/crash; no second timer.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-C02","GS2-O10","GS3-O23","GS3-G09"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-C05.1 | Recover exact calendar host extension requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-C05.2 | Implement approved capability in existing plugin | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-C05.3 | Run actual host coexistence acceptance | verified | PRESERVE_SCOPED_EVIDENCE | — |

### GS3-C06 — Cultural atlas/personal calendar/offline

- Owner: san-shmera; R5: CHR-01; scope: Rights and approved sources; saints/names/flags/history/photos/atlas/GEDCOM; timezone/region/locale/dedup/search/accessibility; physical 0/9 separately.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-C02","GS2-C01"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/san-shmera","ref":"478603493fde3811668ad9ab3073ea3576fa5a57","scope":"Exact full CI PASS for private ICS archive linked-ancestor rejection; broad GEDCOM import/export consent and privacy matrix not yet closed."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-C06.1 | Verify private GEDCOM graph and offline preservation | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-C06.2 | Validate atlas and rights records | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-C06.3 | Test import and export with consent and privacy | implemented | VALIDATE_EXISTING_SOURCE | — |

### GS3-W05 — Privileged maintenance/recovery

- Owner: GearWin; R5: GW-03; scope: Drivers/software, diagnostics/services/disk/RAM/CPU, migration Windows/Linux, explicit unresolved/manual items; read-only health snapshot for OPSIS/delegation; reconcile 92 historical items.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-W01","GS2-W02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/GearWin","ref":"48306371369","scope":"Recovery VM gate on maintenance candidate; broader privilege/physical acceptance not certified."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-W05.1 | Verify recovery transaction fixtures | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-W05.2 | Exercise interruption and privilege failure on native VM | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-W05.3 | Complete physical recovery acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-K05 — Provider resilience/local AI/tool permissions

- Owner: Kombos; R5: KOM-03; scope: Optional local models/providers, budget/cancel/timeout, conversation/memory import-export, privacy/redaction/plugin permissions; typed commands/artifacts, no arbitrary privileged shell, registered AnywhereBar.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-K01","GS2-K02"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-K05.1 | Recover exact gateway follow-on requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-K05.2 | Implement approved permission fallback in existing gateway | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-K05.3 | Verify cross-app acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-E06 — Legal evidence/review/rollback

- Owner: EnfiaPro; R5: ENF-01; scope: Official FEK/AADE metadata/hash/dedup/parse/diff/classify, bounded schedule, deterministic effective dates and tests, approval/rollback, no personal data sent without consent.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-E02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/EnfiaPro","ref":"cb4f297e9748382dc1eac9a5628a651d3d993f6e","scope":"RulesUpdateSafetyTests reject corrupt hash, malformed manifest, oversize and redirect without replacement; editorial/legal review workflow remains open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-E06.1 | Verify rules update digest manifest and size | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-E06.2 | Test corruption and redirect rejection without replacement | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-E06.3 | Complete editorial and legal review workflow | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-E07 — E9/calculation/accessibility

- Owner: EnfiaPro; R5: ENF-03; scope: E9 years, inheritance/transactions, property forms, exemptions/deadlines/effective dates; undo/validation/keyboard/high contrast/print/export/backups; official law+regression, no second Calculator.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-E03","GS2-E04"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-E07.1 | Recover exact final E9 calculation extension requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-E07.2 | Implement only legally validated rules and UI | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-E07.3 | Run reviewed tax-year and accessibility acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-L09 — Herodotus/Thucydides/shorts

- Owner: HELLENIKA; R5: HEL-02; scope: Exact HEAD/passage leases, next canonical untranslated passage, corrections/philological review; draft/translated/edited/final separate; approved covers/back cover/summary/interiors and offline provenance.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L01","GS2-L02"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/HELLENIKA","ref":"cf6c6e04370fcef90d56f9b5905240780f452981","scope":"91 staged internally reviewed sections in exact prior source; independent philological certification open."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-L09.1 | Inventory staged reviewed sections and exact refs | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-L09.2 | Verify independent philological review per section | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-L09.3 | Integrate only approved translations | unassessed | AUDIT_EXISTING_OWNER_FIRST | HELLENIKA 001d533b audit passed but P0 staging CS1566 missing data/english-overlays/index.json. Full editorial acceptance open. |

### GS3-L10 — Reader/search/annotation/export

- Owner: HELLENIKA; R5: HEL-03; scope: Typography/bookmarks/notes/search/speech/export shared only if proven; catalogue/delta/WebP/offline, metadata/language/accessibility/actual routes.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L06","GS2-U07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/HELLENIKA","ref":"7e8a9afdd9fae963f60111fe83667adc892c4e62","scope":"Bounded local profile load and stale-write prevention in existing ReaderStateStore; no corpus changes, exact CI pending. Exact WPF 48494440680 and reader safety step PASS; full corpus and installer pending."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-L10.1 | Protect reader profile against stale overwrites and oversized input | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-L10.2 | Verify current reader print and export behavior | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-L10.3 | Run exact production corpus accessibility acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-L11 — PGK translation/artwork per book

- Owner: Pagkosmia-Logotechnia; R5: PGK-02; scope: Reconcile 117/120 inventory, verified translation corrections and missing/duplicate blocks; >=5 approved interiors where required, cover/back cover/summary, consistent recurring characters/meaningful scenes, no unnecessary replacement.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-L04"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-L11.1 | Recover exact illustration and translation follow-on scope | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-L11.2 | Implement approved art and editorial integration | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-L11.3 | Verify real materialized corpus | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-L12 — Public projection/offline reader

- Owner: Pagkosmia-Logotechnia; R5: PGK-02; scope: Resolve LibraryRepository/TranslationOverlay divergence in canonical private source, allowlisted code/data manifest, no private leak; notes/search/accessibility and exact real corpus where permitted.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: partial; dependencies: ["GS2-L05","GS2-U07"]; historicalOnly: false
- Prior evidence: {"repo":"gs-applabs/Pagkosmia-Logotechnia-App","ref":"980742d0a2a22b3cdbb1e303ee23bb90ec8808fe","scope":"Reader profile safety, stale and oversize checks added; exact WPF and editorial jobs pass; synthetic only, production corpus remains unavailable. All three exact CI jobs PASS (synthetic only)."}

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-L12.1 | Verify public WPF reader and editorial regression | verified | PRESERVE_SCOPED_EVIDENCE | — |
| GS3-L12.2 | Run actual permitted full corpus | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-L12.3 | Verify production package and export identity | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

### GS3-D03 — Catalog/final package sync

- Owner: gs-applabs; R5: WEB-02; scope: Catalog from verified manifests/channels; approved screenshots, exact installer link/hash/architecture/runtime; independent releases not gated by unrelated products.
- Qualification: Reconstructed from the previously read R3-NEXT-40 planning overlay; not byte-verified original R3 or exact original acceptance. Preserve actual original acceptance when recovered.
- Acceptance: NOT_FULLY_CERTIFIED; prior status: planned; dependencies: ["GS2-D01","GS2-G07"]; historicalOnly: false
- Prior evidence: —

| Criterion | Title | State | Next action | R4 observation |
|---|---|---|---|---|
| GS3-D03.1 | Recover exact distribution extension requirement | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-D03.2 | Implement approved release manifest and updater policy | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |
| GS3-D03.3 | Verify final cross-app distribution acceptance | unassessed | AUDIT_EXISTING_OWNER_FIRST | — |

## 7. Όλες οι 20 reader requirements

### R41-LIB-01 — Baseline audit, branch isolation, Opsis.UI compatibility
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: Three-tree audit; zero overlaps at audit; unchanged exact WPF binary and manifest; isolated branch and fixture workflows; PGK exact pinned OPSIS.UI candidate, deployed DLL verification and native synthetic smoke all succeeded in 49539191574; full latest-head integration and eventual one-way reconciliation remain.; Both preview projects now have a post-build exact deployed OPSIS.UI SHA-256 check (PGK existing; HELLENIKA added). Existing 0.6.1 manifest and hash pin remain unchanged; 0.7.0 not substituted.; PGK: explicit deployed WPF identity contract; public provider main WPF project still 0.6.1, WinForms product 0.7.0 is not a WPF substitute.; PGK: exact production OPSIS WPF SHA-256 and assembly identity enforced in final PublishDir, distinct from Build output; single-file payload rejected; candidate publish remains blocked (588a7f2296b68dd8091a8782d141816be962fce3). No provider promotion or native execution.; PGK: actual provider candidate/ui-0.7.0 at 2f97efb8800a459d5b9b1dc0ac6d40a18eeff178 declares WPF .NET 11, product 0.7.0/file 0.7.0.0, unchanged ABI 0.6.1.0. Corrected consumer candidate product-version admission to distinguish historical 0.6.1 workflow from explicit CI-only 0.7.0 candidate, retaining exact hash/ABI and publish guards (ff131fc2bc232e85403526d3aa450c8064a20203). Source handoff c0082e5b9759f08e46338acc38d21ffca99d8707 contains no invented binary hash or approval.
- remaining: Obtain independently verified WPF 0.7.0 provider DLL and artifact, run exact consumer acceptance, then approve and update all production pins together; latest CI and upstream reconciliation pending. Existing 0.6.1 production pin unchanged.
- sourceCheck: Implementation-only commits; no new native build, tests or acceptance.

### R41-LIB-02 — Application logos, ICO sizes and branding
- Scope: both; weight: 4; status: partial; verified: false.
- implementation: Two SVG marks, each 7 valid ICO frames, animated headers; legacy assets unchanged
- remaining: aesthetic acceptance and Windows rendering
- sourceCheck: checked committed files; CI pending

### R41-LIB-03 — Vector icons, commands, buttons, focus and control states
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: 64 XAML motion attachments, reusable geometry/templates, semantic motion, secondary menu/dialog helper, persisted reduced-motion option; Semantic animated glyphs and accessible captions for the newly added historical lexicon, manuscript and map dialogs; parallel HELLENIKA visual closure b2abf49 added keyboard-resizable panels and visible focus before this pass.; HELLENIKA atlas author button now uses animated semantic icon and named list; PGK literary context selection gates open button.; HELLENIKA highlights and collection buttons use animated glyph captions; PGK author browser adds themed window, filter, live counts and selection-dependent action.
- remaining: Windows runtime and review of remaining specialized dialog controls
- sourceCheck: Reader-first-04 source commits 540cd50 / 89bd69f; uncompiled.

### R41-LIB-04 — Themes, palettes, typography and reader-specific appearance
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: 10 and 9 app themes, four independent paper modes, min 7.852:1 on three new reader pairs, preferences persisted HELLENIKA restores and saves reader font family/margins through existing atomic settings; both readers expose Ctrl+0 and font shortcuts.
- remaining: Windows theme smoke and visual acceptance
- sourceCheck: Reader-first pass 01: source commits and readback only; runtime unverified.

### R41-LIB-05 — Main window and navigation, DPI and responsive layouts
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: Wide/compact adaptive headers, wrapped PGK reader controls, adaptive library and TOC, added runtime chrome assertions; PGK compact reader smoke now settles the dispatcher before measuring and logs actual viewport and column widths; thresholds unchanged; PGK diagnostic confirmed scroll height 143 at 1000x650; compact focus header eliminates third row and keeps all commands; test added, original geometry thresholds retained; PGK compact focus header padding reduced, preview/export captions become icon-only with accessible names and tooltips, search and mode controls narrowed; full controls restored outside compact focus.; HELLENIKA CI 49539000733: build and all 59 tests passed, native triple-pane min-size smoke failed; compact focused header changes (two rows, shorter search, smaller margins), dispatcher settle and explicit geometry diagnostics committed d965aa0; thresholds unchanged.; HELLENIKA native diagnostics measured three 286/287px wide panes but 134px height at 960x620; compact reader tool/action strips are now horizontally scrollable, commands preserved, no threshold relaxation. PGK prior compact candidate 5bb33c7 passed all three CI jobs.; HELLENIKA prior native pane height increased 134 to 174px; latest compact reader frame margins reclaim another 18 DIP without reducing original 180px threshold (1883bc6).
- remaining: Windows smoke result, actual DPI/size screenshot and real-data layout acceptance; Native confirmation of unchanged 150px reader height and visual acceptance.
- sourceCheck: Non-intro closure 07; PGK d896ef9 CI success, HELLENIKA 1a6c91e CI native failure; new heads pending.

### R41-LIB-06 — Home, reading resume and editorial features
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: Explicit opened-work history and resume; PGK catalogue coverage count; HELLENIKA startup prefers most recent actually opened work over last catalogue selection; PGK: History and resume reject ambiguous work IDs; author counts use known exact alias groups.
- remaining: Real-profile startup and visual acceptance
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-07 — Library, covers, filters and virtualization
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: PGK multiword metadata search includes genre; series filter from details; Cover failures preserve catalogue entries; Parallel HELLENIKA b2abf49 adds keyboard-resizable library and reading panels; actual visual/virtualization acceptance remains.; PGK metadata cache builds only from unique IDs and falls back to actual row metadata for ambiguous IDs, avoiding duplicate-key exception in this specific cache. Repository-level duplicate handling remains to be verified.; PGK: Catalogue filters and metadata search use exact known aliases without fuzzy surname merging.
- remaining: Real corpus visual/virtualization measurement
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-08 — Author and work detail pages
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: HELLENIKA author work list opens selected work; PGK series drill-down; Actual author header; PGK source-backed year and languages; PGK searchable author browser supports multiword normalized name filter and Enter navigation.; PGK: Author browser and author filters unify recognized aliases.; PGK: dedicated author profiles with source links, bibliography coverage, filter, selected-work opening and return to catalogue.
- remaining: Real corpus author/series page acceptance
- sourceCheck: Implementation-only commits; no new native build, tests or acceptance.

### R41-LIB-09 — Reader engine, pagination, focus, progress and settings
- Scope: both; weight: 7; status: partial; verified: false.
- implementation: PGK reader bounds; HELLENIKA recent-work navigation; HELLENIKA opening tab explicitly saves position; full-corpus search navigates by stable section reference; PGK ranked corpus results resolve stable block IDs; missing IDs reported without opening a new tab; PGK within-work and annotation results navigate by stable block identifier; Compact reader native smoke assertions expanded on both apps; PGK compact reader smoke now settles the dispatcher before measuring and logs actual viewport and column widths; thresholds unchanged; HELLENIKA rejects missing/ambiguous search references before changing selected work; PGK diagnostic confirmed scroll height 143 at 1000x650; compact focus header eliminates third row and keeps all commands; test added, original geometry thresholds retained; PGK compact focus layout candidate preserves reader controls and original smoke threshold.; HELLENIKA CI 49539000733: build and all 59 tests passed, native triple-pane min-size smoke failed; compact focused header changes (two rows, shorter search, smaller margins), dispatcher settle and explicit geometry diagnostics committed d965aa0; thresholds unchanged.; PGK native reader smoke passed on 5bb33c7; HELLENIKA tool-row geometry correction is pending CI.; HELLENIKA compact reader frame spacing candidate after measured 174px failure; PGK 49542263480 passed. Both readers implement bounded section-number jump by Ctrl+G and clickable position indicator; PGK tracks illustration, separator and note anchors and the last section at scroll boundary.; PGK rejects ambiguous work/section IDs before navigation, and only restores a unique section ID; HELLENIKA stops old spoken passage on reader text change.; PGK: Avoid recursive tab selection and preserve unique saved paragraph IDs.
- remaining: Actual Windows execution; resume/pagination and focus acceptance; Native verification and real corpus acceptance.
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-10 — Aligned parallel/trilingual reading, preserve existing modes
- Scope: both; weight: 6; status: partial; verified: false.
- implementation: PGK accessible aligned block labels; existing pair/triple modes retained; HELLENIKA triple pane width/height assertions at minimum window size; PGK paired/triple layout assertions for available modes at compact focused size; PGK compact reader smoke now settles the dispatcher before measuring and logs actual viewport and column widths; thresholds unchanged; PGK diagnostic confirmed scroll height 143 at 1000x650; compact focus header eliminates third row and keeps all commands; test added, original geometry thresholds retained; PGK compact viewport candidate without altering paired/triple modes or geometry thresholds.; HELLENIKA CI 49539000733: build and all 59 tests passed, native triple-pane min-size smoke failed; compact focused header changes (two rows, shorter search, smaller margins), dispatcher settle and explicit geometry diagnostics committed d965aa0; thresholds unchanged.; PGK paired/triple geometry gate passed on 5bb33c7 synthetic fixture; HELLENIKA 134px vs required 180px, new scrollable compact rows pending.; HELLENIKA 60/60 unit tests passed but 174px vs 180px triple-reader smoke failed. New margin candidate 1883bc6 pending.
- remaining: Native test execution and visual acceptance; no multi-DPI certification; Native paired/triple layout verification.
- sourceCheck: Non-intro closure 07; PGK d896ef9 CI success, HELLENIKA 1a6c91e CI native failure; new heads pending.

### R41-LIB-11 — Search, indexing, ranking and polytonic normalization
- Scope: both; weight: 6; status: partial; verified: false.
- implementation: HELLENIKA result language and normalized text filters; PGK multiword catalogue search and bounded folded-text cache; HELLENIKA cancellable full-corpus scan, progress, 300-hit bound and error count; PGK existing fingerprint cache; Both apps bounded persistent per-work corpus-text index, versioned keys, SHA-256 integrity, atomic writes, fallback and eviction; HELLENIKA stable section references; PGK normalized disk cache; corruption/revision regression assertions; Both apps rank entire eligible corpus with bounded top 300 and total matches, whole-word/title/author/heading signals; PGK persistent per-work trigram postings with exact verification and fallback for short, supplementary-Unicode and oversized cases; independent repository fork, progress and skipped-work count; HELLENIKA Greek CompareInfo retained; regression assertions added; HELLENIKA explicit whole-token mode with persistent Greek CompareInfo sort-key inverted postings, collation revision key, exact token verification and bounded fallback; ordinary substring mode preserved; Explicit alias for HELLENIKA Services.TextSearch resolves four observed CS0104 compile diagnostics; PGK groups exact path and source-language for reuse of decoding, ranks every catalogue identity and reports per-work counts, added shared-path/language regression assertion; HELLENIKA validates unique work and section refs against current book before changing reader selection; PGK deduplicates trigram query planning, bounded to 64 distinct grams and first 4096 positions, with full exact verification; regression for long pasted text.; PGK full-corpus ranking and catalogue search reuse unique-ID metadata cache with per-row fallback.; PGK: Disk cache integrity binds both key and payload; old entries fall back to authoritative corpus; linked paths rejected.; HELLENIKA cache v2 (f6e1b13d86fbdf60326ce3c08d9f7596033f117c): binds payload integrity to exact projection identity, rechecks reparse status before eviction. Source only, no QA credit.
- remaining: Native CI, real-corpus latency/relevance and completeness; HELLENIKA ordinary substring scan; Native CI and real corpus relevance/latency.
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-12 — Notes, highlights, bookmarks, collections, stable IDs and backup
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: PGK explicit local JSON snapshot to new file outside active profile; HELLENIKA already provides export; PGK journal sanitization and explicit failed-save feedback; Both apps additive snapshot recovery with conflict preservation; xUnit/native fixture assertions; PGK live highlight count; Stable search navigation by section reference; previously added additive snapshot recovery remains; PGK search navigation uses stable block ID, rejects missing references; additive snapshot recovery remains; HELLENIKA snapshot import validates same bounded byte buffer and rejects duplicate JSON keys; PGK read-only reference audit for missing/duplicate IDs, changed hashes and unreadable works, null annotation filtering and duplicate snapshot assertion; HELLENIKA read-only audit of missing/duplicate work/section IDs, changed highlight fingerprints, unreadable works, cancellable worker; profile-byte-preservation fixture. PGK audit moved off UI thread with cancellation and duplicate-work detection; PGK synthetic reader and native integration tests succeeded on 5bb33c7, real-profile validation remains. PGK updates stable reading position on viewport movement and includes illustrated blocks.; PGK saved-position resolution refuses duplicate block identifiers; no profile migration or reassignment.; HELLENIKA highlight removal is enabled only on valid selection; named highlight/collection controls; high-contrast highlight uses system colors.; PGK: Reject annotations on ambiguous or blank block IDs; prevent ambiguous annotation navigation; staged additive snapshot merge rejects oversized result before mutation; failed exit-save offers cancellation and backup.
- remaining: Native recovery and audit tests; manual reconciliation of ambiguous identifiers; no automatic reassignment
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-13 — HELLENIKA reader-focused philology, glossary, concordance and passage citations
- Scope: HELLENIKA; weight: 5; status: partial; verified: false.
- implementation: Introductory reading glossary, passage citations and concordance remain. Standalone historical LSJ and PDF manuscript UI/services/PdfPig removed from isolated HELLENIKA preview at 1ac36aa. Transferred source to Chronikologio isolated branch at e63a1aa.
- remaining: Reader-focused native acceptance only for this task; original PDF payload migration and LSJ runtime validation now belong to Chronikologio, not R4.1 reader feature implementation. Original PDF resources retained pending safe migration.
- sourceCheck: Source only, no build or runtime acceptance.

### R41-LIB-14 — PGK literary movements, series and reading journal
- Scope: PGK; weight: 5; status: partial; verified: false.
- implementation: PGK persistent local dated reading journal with add/delete/open; PGK series drill-down and fixture journal persistence assertion; PGK actual series counts and genre/series browser; PGK journal multiword search, current-work filter, edit preserving entry ID/time, unique-work opening and filter fixture; PGK catalogue explorer now groups by six dimensions including original language, plot decade and author, with independent work filter and counts. Sourced literary movements still incomplete.; PGK sourced movement and literary-tradition browser with 7 initial author associations, exact normalized aliases, unknown status, source display and regression checks (5e5f003). Full catalogue classification remains incomplete.; PGK context browser now covers 12 starter author records, including Kafka/Doyle/Leblanc/Chesterton/Wells; dynamic categories, separates genres from literary movements; sourced geographical browser and per-author works. Actual catalogue coverage still incomplete.; PGK: author-profile work list with exact aliases and source links; full real-corpus source metadata coverage not established.; PGK catalogue provenance browser separates author movement/activity from declared work genre and series, adds independent facets, actual distinct-author coverage, missing/ambiguous alias status, separate work-source field and atomic local JSON inventory for full-catalogue reconciliation (64b54ea4996eb4f04d7db135bfbe013d01a36f50).; PGK recovered 117/117 historical work paths and author credits from pinned visual register, reconciled against E001 and R260 manifest references; all 117 match exact author-context aliases after adding joint Leblanc/de Croisset credit (e44ec3e5c2709f95d1daa4be68a35bf9e555de37, 4ccd5382c10d861c8f81ddc60859bf683f5851e3). Added local extraction of 7 exact hash-pinned historical catalogue members from an authorized R260 ZIP (b60099b69f76fffb9bdf94778c52b496624ede0e). Historical metadata only, not actual R376 or work-level source verification.; Private migration-only Base64 transport workflow created (5b0b29e06c3be88fca35b162d07de7060aa2e624), plus independent local decoder enforcing seven original pinned member SHA-256 values (6ca6b8f106dd1e5cdb60326a42281b6e90542522). Recovery run 49900763132 failed on attempts 1 and 2, both job logs returned 404 BlobNotFound and step summaries were empty; no transfer manifest or artifacts produced.; Actual historical R80 reader index, inventory and Lupin catalogue recovered by decoding the exact archived Base64 part06 ZIP range without Actions, independently matched all three SHA-256 pins from the R80 manifest at data-r81 and verified after remote readback. 120 unique catalogue entries, 117 nonempty distinct text paths, 120/120 exact author-context aliases, 120 declared genres and series, 117 declared source URLs, 60 declared years. Three entries have no text file. Private raw bytes retained only in migration branch; public aggregate evidence 6214841755053e01e324b7b9e9e975f49c1a9336. R80 is not R260 or production R376.; PGK: targeted multi-source exact metadata recovery from installed corpus directories and backup ZIPs with independent per-member R260 pins, optional existing authorized gh session download and authenticated asset API fallback, separate partial evidence and no publication (0859c8f4df2434bd8d81455b32859ecf397f8d7e, 024757e12630e95abd120ab2daa8db16d4eecf56, docs 764270e366f7d76e5c736ca870ff138fb6f23128). Actual R260 bytes still not retrieved.; PGK: exact pinned R80/R260 catalogue reconciliation CLI with optional explicitly unverified current candidate, work-ID joins and per-field metadata/coverage changes (ce6344ce72c6a033ae0a48b9441d8ac81dc55ec2). Real historical R80 vs visual-register comparison: 117 shared paths, 116 normalized titles, 91 normalized author credits, 24 Leblanc spelling variants and 2 coauthor credit differences; four R80/R260 manifest pins match, three differ (3e946f88b0996d6fc51ec2b7e5eff9811d4d0098). Production corpus gate now rejects duplicate IDs, unsafe book paths and mismatched inventory keysets (5833c5bf3103e76e98f673c0b69bf5ead16c2df5). No actual R260 index, build, native acceptance or classification approval.; PGK publication timeline now offers alias-aware author facet, declared/missing year and explicit year interval, metadata source display and separate details/read actions; no inferred dates or classification (db3b1a0).; PGK: catalogue-only entries now remain accessible in work details and author bibliography without empty reader sessions, including central Open guard and explicit text availability status (427ec8f4187956d2a3c6d6ba42d8364b58533f16, fdad9875affb8d14b976e50a59b673f9bafdcc58). User-initiated local filtered reading journal JSON export with temporary-file staging and durable flush (cf8da9847f9c4e841a8164b4df1b0493d63b9598).
- remaining: Retrieve actual R260 binary bytes using authorized workstation or working private Actions runner; actual R80 catalogue now fully inventoried (120 entries) and three older metadata members recovered with exact SHA-256; R260 generated index and inventory hashes differ. Reconcile R260/R376 and work-level source classifications. Native acceptance remains. Actions failed twice before available step records; no further blind rerun.
- sourceCheck: Implementation-only commits; no new native build, tests or acceptance.

### R41-LIB-15 — Atlases and timelines, preserve existing chronology
- Scope: both; weight: 4; status: partial; verified: false.
- implementation: HELLENIKA chronology text filter; PGK catalogue publication-year browser, unknown dates explicit; PGK multiword publication timeline filter; HELLENIKA unknown dates explicitly listed; PGK catalogue decade explorer; HELLENIKA chronology includes century filter, real catalogue coverage and known/unknown filtered rows, keyboard navigation; PGK separates publication decade and plot decade, adds language and author grouping and independent result filter. Sourced geographic atlas still absent.; HELLENIKA searchable geographic author index of six sourced place associations across three authors, with coverage and catalogue navigation (346a463). PGK sourced literary tradition grouping; geographical atlas map and broader validated geographic records remain incomplete. PGK chronology/explorer previous CI passed.; Both native atlas controls with selectable grouped pins, offline embedded Natural Earth 1:50m physical land polygons (1421 polygons, 31807 vertices after simplification), explicit source links, approximate modern coordinates and actual unknown coverage. HELLENIKA six initial place associations, PGK twelve initial author birthplace entries. Real-corpus data extension still needed, not certification only.; HELLENIKA geographic lookup refuses nonunique author IDs; PGK atlas source has accessible name and Dickinson birthplace citation points to the museum. Catalogue coverage remains incomplete.; PGK author birthplace map transferred to existing Chronikologio atlas as a separate modern literary layer; PGK retains bibliography, author birthplace text, literary movements and publication timeline. No HELLENIKA scope change.; PGK publication timeline source-only extension: exact author-group filter, year availability and range, unknown-year counts, work source display and separate details/read actions (db3b1a0). Atlas ownership unchanged.
- remaining: HELLENIKA reader scope unchanged. PGK validate bibliography and publication chronology on real catalogue; Chronikologio owns modern literary layer source review and native atlas acceptance.
- sourceCheck: PGK and Chronikologio source commits recorded; build and Windows acceptance pending.

### R41-LIB-16 — A5 preview and export formats, preserve editorial contracts
- Scope: both; weight: 6; status: partial; verified: false.
- implementation: HELLENIKA preview mode and A5 dimensions; PGK page jump/first/last and keyboard navigation; PGK A5 preview zoom and animated accessible navigation; HELLENIKA A5 animated navigation controls, current page/total binding, validated page jump with Enter, zoom 25–300%; PGK prior exact native smoke and synthetic Windows build/export gates passed; latest CI and real-book review remain.; PGK: responsive A5 fit and zoom, synchronized page number and navigation boundaries, selected physical print range, explicit supported A5 edition menu for trilingual reader; HTML/TXT approved synopsis parity and durable temp-file flush; export extension consistency; PDF worker lifecycle.
- remaining: Native navigation, real-book export/print and visual acceptance
- sourceCheck: PGK exact blob readback, source-only pass; no build or acceptance credit.

### R41-LIB-17 — Performance, caches, corpus validation and incremental updates
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: PGK bounded full-text search prioritizes works matching metadata; PGK bounded normalized-text cache with SHA-256 content fingerprint, cancellation and LRU eviction; Reconciled persistent search caches, word/trigram indexes from 06–12; PGK shares source decoding only for exact path and language, retaining each work's ranking; Both apps close cache read stream before touching eviction timestamp; regression tests set old timestamp then check recency. PGK bounded trigram query planning.; Both persistent cache eviction restricts removal to owned SHA-256 digest-named non-reparse-point files; no new runtime benchmarks.; PGK: Versioned key-bound index checksum and reparse-path rejection.; HELLENIKA cache v2 (f6e1b13d86fbdf60326ce3c08d9f7596033f117c): binds payload integrity to exact projection identity, rechecks reparse status before eviction. Source only, no QA credit.
- remaining: Real-corpus performance and incremental update measurements; Native CI and real corpus performance measurement.
- sourceCheck: PGK source readback on fa7f38b26cd278e74c8f79a7d4d196fb510ed0da, c44e315685aa2a85af0d68fd5f9376c7118483ac, 9aa5253dd44634761720d2aa583d5759200a0b9c; uncompiled, no new acceptance credit.

### R41-LIB-18 — Accessibility, keyboard, contrast, speech
- Scope: both; weight: 4; status: partial; verified: false.
- implementation: Keyboard navigation and accessible names in new reference/timeline/journal/preview controls; HELLENIKA keyboard result filter and author-list navigation; Animated glossary and A5 controls; startup settings accessible names; HELLENIKA full-text result list and progress named for accessibility, polite status live setting; Accessible glossary/journal status and controls; HELLENIKA accessible scroll strips and concordance status/chronology controls; PGK named group selectors and filtered lists, polite status.; New geographic and movement browser filters, keyboard navigation and source display. Full accessibility review remains.; New specialist dialog controls carry accessible names, keyboard navigation, cancellation/progress and source labels; atlas selection preserves focus. No native screen reader or contrast certification yet. Both readers add accessible named position controls, keyboard accelerators and validation feedback.; Named HELLENIKA atlas and PGK context lists, selection-dependent controls and HELLENIKA speech stop on passage change.; Named controls and polite live statuses on HELLENIKA highlights/collections and PGK author/timeline lists; native assistive technology validation remains.; PGK: A5 live page counter, named chapter selector, keyboard first/last; accessible PDF status and progress; explicit speech language selection in bilingual/trilingual modes, stop on passage change, exact installed SAPI locale preferred.
- remaining: Full keyboard, speech, screen reader and contrast review
- sourceCheck: PGK exact blob readback, source-only pass; no build or acceptance credit.

### R41-LIB-19 — Installer, intro, updater, isolated preview profile and release identity
- Scope: both; weight: 3; status: partial; verified: false.
- implementation: Preview production updater entry blocked; HELLENIKA separate mutex; PGK session and per-save lock separated; HELLENIKA preview-specific manuscript cache folder; Both: isolated draft Inno installers, local startup preferences, provisional static splash, updated user guides. PGK reuses approved 15.028s Spectrum V2 Footer R5 intro, startup/replay/setup opt-in. HELLENIKA video unavailable and disabled. PGK approved R5 original and new 1.5 SVG verified; old final logo visually located from actual poster. Review-only rendering pipeline and queued CI; HELLENIKA new SVG located, read-only verified installer inventory workflow added after branch/tag search.; PGK previous synthetic Windows build/install/uninstall gates passed, latest-head and real-profile release validation remain. Intro work excluded.; Preview installer source now requires self-contained non-single-file publish payload, expected app/shared-library file versions, and core/runtime files. PGK additionally requires corpus index and rejects CI fixture marker. Existing isolated identities and intro logic retained. HELLENIKA requires existing packaging rename to HELLENIKA.exe.; PGK: Interactive preview lease before corpus access, asynchronous managed catalogue loading during splash, preview installer mutex and optional postinstall launch, persisted intro mute preference, bounded durable startup settings, high-contrast splash, full local intro asset availability, player start guard and explicit resource whitelist.; PGK: integrated updater status UI, disabled network/install commands when release channel not authorized; stable updater code retained, no preview/production distribution.; PGK: existing exact-file distribution rights gate preserved; new private per-work rights review draft inventory with all actual file SHA-256 values, source indicators, component and embedded-rights review, explicit GR ordinary-term screening with evidence per author and joint-author latest death, never automatic approval (7e6cc3aa7a9e0d7077444847ff8e5737cbb93afd, docs 6597ddf74b8943979563fd3737796991eb14eb90). No real corpus run, legal approval or public distribution.; Existing exact rights verifier now rejects duplicate JSON keys, non-string reviewer identities, ambiguous portable file paths and case-folded fixture marker; draft ledger creation exclusive and outside corpus (0006718b96bd97d0899f8c48bc321641401f8c6d). No legal approval or publication.; PGK private work rights inventory now follows original artwork and WPF fallback mapping in both directions, preserves ambiguous candidates and counts unresolved references, deduplicates file/work/role associations (c8dc1ee8856385bdbb6202ead113fdf70c6c3068). Historical R80 schema observation: 141 mappings and all 96 declared cover paths occur as mapped fallback values. No actual rights review executed.; HELLENIKA original V2 technical import gate (9e8247864709d5b81814da56dec54aa31cbe01a4): local ffprobe validates documented media profile before writing exact approved bytes; original remains missing, no media imported.
- remaining: Actual render artifact and full playback visual review, PGK opening HELLENIKA icon tracking, authentic HELLENIKA source recovery, app-specific splash approval and install/rollback/intro tests. Original masters and pins unchanged. PGK: complete actual corpus rights review (original editions, translations, images, exports, attribution and territorial scope), approved exact distribution ledger and authorized release channel.
- sourceCheck: Implementation-only commits; no new native build, tests or acceptance.

### R41-LIB-20 — Final integration, Windows QA, real-corpus acceptance and release gates
- Scope: both; weight: 5; status: partial; verified: false.
- implementation: Branch commits and CI recorded; HELLENIKA WPF compiled and 58/59 tests passed on prior head; sole failure pinned-actions contract fixed with two exact SHA substitutions using skip ci, no intro content or process changed; HELLENIKA CI 49539000733: build and all 59 tests passed, native triple-pane min-size smoke failed; compact focused header changes (two rows, shorter search, smaller margins), dispatcher settle and explicit geometry diagnostics committed d965aa0; thresholds unchanged.; PGK 49539191574 completed all three jobs successfully on previous head; latest 49542263480 in progress. HELLENIKA previous build/59 tests passed but native triple-pane failed; next CI 49542387503 queued.; PGK 49542263480 success on d896ef9; HELLENIKA 49542387503 60/60 unit tests passed, native layout failure; new exact heads pending.; Functional-development-first pass; no manual CI/test/certification started. All new commits use [skip ci]; prior/parallel CI status not assessed in this pass. Updated Greek guides in both apps.; Source-only reader safety/accessibility pass committed on both isolated branches; no manual CI or certification started.; Preview installer source guard and HELLENIKA deployed DLL check committed; Inno compiler, publish, native installation and rollback not executed. No promotion.; Reader-first-04 source-only specialist UI and duplicate-key guard commits; no new tests or certification.; PGK consolidated Claude integration handoff docs/R4.1-CLAUDE-FINAL-HANDOFF-EL.md (e5bb2d34815e9d23726356016fb6f0b58bb5c677), explicit outstanding provider artifact, R260/R376 retrieval, rights clearance and native acceptance. Existing delivery contains WPF 0.6.1 only; no promotion or test execution.
- remaining: Functional metadata coverage and remaining specialist control review; final Windows and real corpus acceptance, no release authorization.
- sourceCheck: Reader-first-04 source commits 540cd50 / 89bd69f; uncompiled.

## 8. Όλες οι 65 αρχικές απαιτήσεις R4.5

Τα draft flags είναι ιστορικά και δεν αποδεικνύουν απουσία κώδικα.

### R45-UI-01 — User-selectable cross-framework density only if missing
- R5 parent: CORE-04; repo: gs-applabs/Opsis.UI-public; priority: P1.
- scope: Add persisted per-user density and independent reading text scaling on existing tokens; compare current WPF/WinForms/CSS values and eliminate parity work already owed by R4.1.
- acceptance: Actual three-framework layout and keyboard validation at 100–200% DPI; no second token system.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Adaptive density & typography
- previousScope: Ενιαία κλίμακα Compact/Comfort/Reading ανά μέγεθος οθόνης, με ανεξάρτητη προσαρμογή κειμένου.
- previousAcceptance: Οι ίδιοι semantic tokens αποδίδονται σε WPF/WinForms/CSS, χωρίς αποκοπή στο 100–200% DPI.
- disposition: delta
- evidence: Opsis.UI design/opsis-ui6-tokens.json; src/Opsis.UI/Tokens.cs; R4.1 passes 6/24
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-UI-03 — Production authoring on existing renderer
- R5 parent: OPS-03; repo: gs-applabs/Opsis.UI-public; priority: P1.
- scope: Only operator-facing editable timeline, reusable non-destructive scene variants, shot review and batch orchestration beyond existing recipe/batch/renderer, if not already present. Existing required renderer/render targets remain R4.1.
- acceptance: One actual scene rendered with pinned recipe, edit/replay and visual loop review; existing production code reused; no paid dependency or claim of GPU access.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Cinematic Director
- previousScope: Production Cinematic Director: υπάρχων engine, deterministic timeline, πραγματικές 3D/2.5D σκηνές και batch render μέσω υπάρχοντος renderer ή Blender CLI/FFmpeg ως εξωτερικά εργαλεία παραγωγής, όχι δεύτερος runtime. Ελεύθερα/πρωτότυπα assets, σταθερή κάμερα/καιρός/φωτισμός, offline reproducible scene recipes.
- previousAcceptance: Πραγματικό end-to-end rendered video και source pack, frame count/PTS/resolution μέσω ffprobe, visual temporal and loop review, no fake motion or upscaled native label, tested OPSIS playback, CPU/GPU/power budget, no mandatory subscription. Full UHD60/30–60s target subject to actual R4.1 contract and hardware; lower tiers explicitly labeled, not substitute for required target.
- disposition: delta
- evidence: Opsis.UI-public tools/cinematic-engine/batch.py (dc59b07); scenes.py (d8eb616); R4.1 passes 17–19
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-UI-04 — Developer accessibility inspector
- R5 parent: R45-UI-04; repo: gs-applabs/Opsis.UI-public; priority: P2.
- scope: Only interactive cross-framework inspection/export of semantic states and contrast diagnostics beyond existing samples/QA.
- acceptance: Real catalog coverage and repeatable contrast/state export; no duplicate test harness.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Accessible design playground
- previousScope: Διαδραστικός κατάλογος controls με states, contrast simulator, DPI preview και export θεμάτων.
- previousAcceptance: Κάθε εγκεκριμένο control εμφανίζει states και accessibility metadata, με exact version contract.
- disposition: conditional_delta
- evidence: Opsis.UI controls, tokens and R4.1 0.7 producer gates; existing gallery not exhaustively examined
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-OPS-01 — Context rules and workspace transition simulation
- R5 parent: OPS-01; repo: gs-applabs/Opsis; priority: P1.
- scope: Extend existing profile transaction: explainable opt-in rules, dry-run topology map and portable monitor remapping across changed hardware if absent. Absorbs OPS-05. Native coexistence amendment: Apply exclusive native or GS ownership to workspace/shell resources; reuse ShellAuthorityManager; preserve external changes on recovery.
- acceptance: Rules are deterministic, show differences, never switch shell without consent; 1/2/3-monitor restore and rollback using existing owner. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Contextual workspaces
- previousScope: Προφίλ εργασίας/παιχνιδιών/ανάγνωσης με κανόνες οθόνης, τροφοδοσίας και εφαρμογής· συντονισμός υπαρχόντων shell/profile owners.
- previousAcceptance: Προεπισκόπηση αλλαγών, ατομική εφαρμογή, undo και offline fallback, χωρίς αυθαίρετο shell switch.
- disposition: delta
- evidence: Opsis WorkspaceProfileService.cs (3296600), VirtualWorkspaces.cs, MonitorTopologyService.cs, ProfileMonitorMappingDialog.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-OPS-02 — Virtual research collections
- R5 parent: R45-OPS-02; repo: gs-applabs/Opsis; priority: P1.
- scope: Existing saved sessions, library import/export and folders are not new. Add metadata-only tags, virtual file collections and saved content queries, only after inspecting native Explorer search integration.
- acceptance: No file mutation; indexed queries and tags survive restart; validate performance and removable drives.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Explorer research workspace
- previousScope: Εικονικές συλλογές αρχείων, tags, saved queries, side-by-side previews και project boards πάνω στον υπάρχοντα Explorer Studio.
- previousAcceptance: Καμία μετακίνηση αρχείου χωρίς εντολή· ακριβής αναζήτηση και ανάκτηση συλλογών μετά από restart.
- disposition: delta
- evidence: Opsis ExplorerSessionStore.cs (6742fef), OpsisExplorerStudioForm.cs, ExplorerViewProfiles.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-OPS-03 — 24 demonstrably new finished scenes
- R5 parent: OPS-02; repo: gs-applabs/Opsis; priority: P1.
- scope: Inventory existing standard/weather/add-on/seasonal/astronomy and all source variants; 24 new distinct scenes after removing overlap, not remaking Red Canyon/Winter Pines/Firefly or other R4.1 obligations. Native coexistence amendment: Separate cinematic content production from playback owner. Native video/day-night wallpaper is observed experimental only; native rendering/setting integration only with verified public API or explicit user Windows Settings handoff. No concurrent GS WorkerW, decoder/WebView or wallpaper timer when Windows owns same scope; static fallback if uncertain.
- acceptance: 24 distinct rights-cleared original gallery entries with native static UHD, actual motion video under approved quality contract, provenance and real install/playback; no web reference as output. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-UI-03","R45-LNX-01"]
- previousTitle: Living Worlds gallery
- previousScope: Living Worlds — 24 πλήρεις πρωτότυπες τελικές σκηνές, 4 ανά 6 θεματικές συλλογές. Δημιουργία static UHD και πραγματικής animation, όχι web εικόνες/μακέτες. Original/free assets with recorded license; GPU/CPU render route and offline delivery using existing gallery.
- previousAcceptance: 24/24 admitted gallery entries only after native 3840×2160 static, playable 30–60s FHD60 and UHD60 when required by admitted baseline, preview, fallback, recipe/source and manifest SHA256. ffprobe verifies frames/PTS; visual inspection verifies actual distinct motion, continuity, seams, no watermarks, no duplicated assets. Real install/playback/resource evidence, no placeholder. If GPU unavailable, mark blocked; do not claim final product. Lower quality tiers are optional and labeled.
- disposition: content_delta
- evidence: Opsis WallpaperGalleryCatalog.cs, WeatherSceneComposer.cs; Cinematic scenes.py; R4.1 gallery/visual passes 16/19
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-OPS-04 — Theme recipe variant editor
- R5 parent: R45-OPS-04; repo: gs-applabs/Opsis; priority: P2.
- scope: Existing theme packs, preview and transactional install are baseline. Add side-by-side recipe comparison, named variants and selective non-destructive component reuse only if absent. Native coexistence amendment: Native theme settings vs GS theme variants: no simultaneous writers; preserve user changes and never overwrite unmanaged settings.
- acceptance: Existing bundle schema/owner reused; deterministic variants, preview and conflict-safe reversible apply. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Personalization Studio
- previousScope: Δημιουργία δικού σου theme recipe: wallpaper, accent, chrome, widgets, preview πριν από εφαρμογή, shareable pack.
- previousAcceptance: Round-trip export/import χωρίς κρυφά paths ή εκτελέσιμο κώδικα· ο χρήστης εγκρίνει κάθε αλλαγή.
- disposition: delta
- evidence: Opsis OpsisThemeBundle.cs (911cc25), ThemeManager, existing reviewed import/export
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-OPS-06 — Focus-aware dashboard composition
- R5 parent: OPS-04; repo: gs-applabs/Opsis; priority: P3.
- scope: Only user-authored focus/briefing layout policies over existing widgets, no new feed engine; defer if insufficient differentiated value. Native coexistence amendment: Widgets and taskbar/Start surfaces must not duplicate native host or polling; non-overlapping supplemental content only.
- acceptance: Actual offline widget composition with opt-in scheduling and resource budgets. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Ambient dashboard
- previousScope: Παραμετροποιήσιμο dashboard ημερήσιου briefing και focus sessions από υπάρχοντα widget feeds, χωρίς δεύτερο data owner.
- previousAcceptance: Εμφανίζει πηγή/ώρα ανανέωσης, pause ανά feed, graceful offline και opt-in.
- disposition: conditional_delta
- evidence: Opsis existing widgets/dashboard; R4.1 O24/O25 and cross-app shell integration
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GW-01 — Explainable longitudinal correlation
- R5 parent: GW-01; repo: gs-applabs/GearWin; priority: P1.
- scope: Existing health timeline correlates crashes and recent installs. Add cross-metric baseline/variance comparison and user-set retention only for verified gaps.
- acceptance: Actual histories with explicit missing data; causal claims prohibited; before/after report validated.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: PC health history
- previousScope: Χρονοσειρές θερμοκρασίας, boot, δίσκου, RAM και συμβάντων, baseline ανά μηχάνημα και τεκμηριωμένες ανωμαλίες.
- previousAcceptance: Ο χρήστης ορίζει retention, εμφανίζεται confidence/unknown και δεν γίνεται αυθαίρετη διάγνωση.
- disposition: delta
- evidence: GearWin HealthTimelineService.cs (18f92e6), HealthScoreHistoryService, DiskHealthHistoryService
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GW-02 — Maintenance dependency planning
- R5 parent: GW-03; repo: gs-applabs/GearWin; priority: P1.
- scope: Existing schedules not new. Only risk/impact preview, dependency-aware sequencing and consented maintenance plan across existing operations, if not already wired. Native coexistence amendment: Use native Windows Update/Task Scheduler/Defender/storage settings where supported; no second scheduler, servicing engine or competing optimizer writes. ViVeTool remains one GearWin owner; flag success not functional capability.
- acceptance: Dry-run, prerequisite/risk details, per-operation consent and rollback feasibility; existing scheduler reused. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Maintenance planner
- previousScope: Συστάσεις με κόστος χρόνου, impact, prerequisites, dry-run, παράθυρο συντήρησης και rollback plan.
- previousAcceptance: Καμία privileged αλλαγή χωρίς consent και έλεγχο owner· audit trail πριν/μετά.
- disposition: delta
- evidence: GearWin TaskSchedulerService.cs (a33fdec), MaintenanceCenterWindow, SystemMaintenanceService
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GW-03 — Repeatable comparative benchmark reports
- R5 parent: GW-04; repo: gs-applabs/GearWin; priority: P2.
- scope: Keep only standardized reproducible before/after workload methodology and export not found in final baseline; no duplicate sensors or gaming optimizer.
- acceptance: Actual measured hardware baseline, repeatability, cancel/thermal stop and source-specific metadata.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Performance laboratory
- previousScope: Επαναλήψιμα benchmarks εκκίνησης, CPU/GPU/δίσκου και frame pacing με σύγκριση πριν/μετά.
- previousAcceptance: Ίδιες συνθήκες και μεθοδολογία, export με metadata, θερμικά όρια και ακύρωση.
- disposition: conditional_delta
- evidence: GearWin integration/gearwin-7.3-visual-performance; PerformanceProfileService; R4.1 Performance scope
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GW-04 — Storage visualization and trend
- R5 parent: GW-04; repo: gs-applabs/GearWin; priority: P2.
- scope: Remove duplicate-finder proposal. Only treemap and historical size/change attribution over existing scan capabilities if not present.
- acceptance: Read-only scan, no deletion by default, bounded memory, no junction traversal hazards.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Storage intelligence
- previousScope: Treemap, εντοπισμός μεγάλων αρχείων και πιθανών διπλοτύπων με hash, ταξινόμηση ανά ηλικία/τύπο.
- previousAcceptance: Read-only scan default· καμία αυτόματη διαγραφή, junction-safe, recycle/quarantine όπου υποστηρίζεται.
- disposition: delta
- evidence: GearWin DuplicateFileService.cs (edd1f6a) read-only SHA256 scan and separate deletion review
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GW-05 — Migration preflight report delta
- R5 parent: R45-GW-05; repo: gs-applabs/GearWin; priority: P2.
- scope: Existing inventory, planner, verification and migration are baseline. Keep only comparative target-machine incompatibility explanation and rehearsal using existing plans if absent.
- acceptance: No credentials/license keys; actual fixture restore simulation and compatibility evidence.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Migration readiness
- previousScope: Αναφορά συμβατότητας μεταφοράς σε νέο PC: εφαρμογές, ρυθμίσεις, drivers και recoverable manifest.
- previousAcceptance: Δεν αποκαλύπτονται credentials ή license keys· επιλεκτική δοκιμή restore σε fixture.
- disposition: conditional_delta
- evidence: GearWin migration/GearWin.Migration.Core/ApplicationInventory.cs, PackagePlanner.cs, PackageVerification.cs, ProfileBundle.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-MED-01 — Incremental cross-media index
- R5 parent: UX-02; repo: gs-applabs/OpsisMediaSuite; priority: P1.
- scope: Existing on-demand folder scan explicitly has no watcher. Extend existing library with opt-in incremental watch, unified metadata and cross-media smart collections if missing; no parallel library.
- acceptance: Actual offline index, file change reconciliation and no original modifications.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Unified media library
- previousScope: Τοπική βιβλιοθήκη μουσικής/βίντεο/φωτογραφιών, έξυπνες λίστες, metadata conflicts, duplicate candidates και watch folders.
- previousAcceptance: Ευρετήριο χωρίς αλλαγές originals, incremental rescan, δικαιώματα και offline λειτουργία.
- disposition: delta
- evidence: Media Suite music-library.js (3b4e389), renderer/photolib.js, metadata modules
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-MED-02 — Endpoint comparison/calibration workflow
- R5 parent: UX-03; repo: gs-applabs/OpsisMediaSuite; priority: P1.
- scope: Existing equalizer, DSP and endpoint inventory baseline. Add measured A/B loudness and saved calibration differences only if absent. Native coexistence amendment: One DSP/sink per stream/device where resources conflict; respect existing Media Suite audio ownership gate and OS audio processing; no double equalization or gain.
- acceptance: Actual audio endpoint measurements and clipping checks; no fake calibration or hidden gain. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Listening profiles
- previousScope: Calibration ανά endpoint/ακουστικά, loudness normalization, A/B presets και σαφής ένδειξη clipping.
- previousAcceptance: Μετρήσιμη σύγκριση loudness και latency, limiter ασφαλής, no hidden gain.
- disposition: conditional_delta
- evidence: Media Suite renderer/audiolib.js, native-player/AudioEndpointInventory.cs; R4.1 DSP
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-MED-03 — Non-destructive editing timeline
- R5 parent: UX-04; repo: gs-applabs/OpsisMediaSuite; priority: P2.
- scope: Existing autosync, subtitle batch and format tools not new. Retain visual editing timeline, chapters, waveform and reusable edit decision list only where missing.
- acceptance: Real export from edit list, original bytes retained, A/V sync and subtitle round-trip.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Video & subtitle studio
- previousScope: Μη καταστροφική timeline για trim/chapters, waveform, subtitle alignment και batch recipes.
- previousAcceptance: Originals διατηρούνται, timebase/Unicode round-trip, preview και ακυρώσιμο export.
- disposition: delta
- evidence: Media Suite subtitle-autosync.js (f692d4b), subtitle-batch.js, subtitle-multi.js
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-MED-04 — Advanced photo edit recipes
- R5 parent: UX-05; repo: gs-applabs/OpsisMediaSuite; priority: P2.
- scope: Remove RAW/HEIC/ICC as new obligation where R4.1 already covers them. Keep virtual copies, histogram/soft-proof and contact-sheet workflow only beyond verified baseline.
- acceptance: Actual supported codecs and color pipeline; no claim of RAW support without real decode; preserve originals.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Photo workflow
- previousScope: Μη καταστροφικό RAW/HEIC/ICC μόνο αν δεν έχει ήδη καλυφθεί από R4.1· νέα virtual copies, histogram, soft proof και contact sheets.
- previousAcceptance: Μηδενική μεταβολή originals, διατήρηση metadata και color profile όπου υποστηρίζεται, σαφείς περιορισμοί codec.
- disposition: delta
- evidence: Media Suite renderer/photo.js, photolib.js, photo-metadata.js; R4.1 Photo/Collage pass 23
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-MED-05 — New finished creative collections
- R5 parent: R45-MED-05; repo: gs-applabs/OpsisMediaSuite; priority: P3.
- scope: 20 genuinely new, distinct production assets beyond existing visualizers, collage and R4.1 visuals; no new renderer.
- acceptance: Actual assets installed and previewed; rights/source recipe and no duplicates.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Media creation packs
- previousScope: Πρωτότυπα visualizers, collage collections, title cards, photo slideshows και reusable export presets.
- previousAcceptance: Πιλοτικά 20 assets με provenance και deterministic recipe export, χωρίς νέα δεύτερη DSP/renderer βάση.
- disposition: content_delta
- evidence: Media Suite existing renderer/collage.js and R4.1 creative visual work
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-KOM-01 — Typed workflow DAG editor
- R5 parent: KOM-01; repo: gs-applabs/Kombos; priority: P1.
- scope: Only multi-step graph execution, checkpoints and replay beyond current agent/gateway commands; inspect all orchestration code before admitting.
- acceptance: Actual local workflow with deterministic dry-run, explicit approval for external writes and bounded costs.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Workflow canvas
- previousScope: Οπτικός συντάκτης πολυβηματικών flows με typed inputs/outputs, human approvals, retry, checkpoints και templates.
- previousAcceptance: Replay dry-run, explicit consent πριν από external writes, branch/error handling και cost cap.
- disposition: conditional_delta
- evidence: Kombos Services/GatewayServer.cs, PendingWrites.cs, PluginTrust.cs; R4.1 gateway/tool consent
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-KOM-02 — Local cited content retrieval
- R5 parent: KOM-02; repo: gs-applabs/Kombos; priority: P1.
- scope: Reuse existing project index; add opt-in full-text content retrieval, passage citations and purge; embeddings optional, no paid dependency.
- acceptance: Actual local text search with source citations, deletion and no implicit cloud transfer.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Local project knowledge
- previousScope: Επιλεκτικό local RAG από φακέλους με citations, incremental indexing, αποκλεισμούς και διαγραφή index.
- previousAcceptance: Καμία αυτόματη αποστολή αρχείων σε cloud· citations επαληθεύσιμα και purge tested.
- disposition: delta
- evidence: Kombos ProjectMemoryStore.cs (caf1862) indexes paths/hashes, not file contents
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-KOM-03 — Reproducible provider evaluation
- R5 parent: KOM-03; repo: gs-applabs/Kombos; priority: P2.
- scope: Existing usage logging and budget not new. Add user-owned comparison workloads and results, with free/local provider feasibility gate.
- acceptance: Actual calls only, comparable tasks, budget and privacy checks; no fake scores.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Model evaluation lab
- previousScope: Συγκριτική αξιολόγηση providers με κοινά prompts, latency, κόστος, output quality και privacy policy.
- previousAcceptance: Μετρήσεις από actual calls, όχι εικονικά scores· secrets redacted, budget respected.
- disposition: conditional_delta
- evidence: Kombos UsageLogStore.cs, GatewayAttemptBudget.cs, provider clients
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-KOM-04 — Complete workflow templates
- R5 parent: KOM-01; repo: gs-applabs/Kombos; priority: P2.
- scope: 15 runnable multi-step templates for real user workflows beyond simple existing presets, conditional on KOM-01.
- acceptance: Each template has input contract, actual dry-run and safe consent; no mere prompt list.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Agent template gallery
- previousScope: Επιμελημένα workflows για ERP/reporting, coding, ανάγνωση, research και προσωπική παραγωγικότητα.
- previousAcceptance: Πιλοτικά 15 templates με scopes, εκτιμώμενες ανάγκες, dry-run, ασφαλή default και version history.
- disposition: content_delta
- evidence: Kombos PresetsStore.cs (2006de4) already stores presets/personas
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-NEWS-01 — Cross-source story evolution
- R5 parent: NEWS-01; repo: gs-applabs/OpsisNewsCrawler; priority: P1.
- scope: Existing archive, dedup and topic detection not new. Add stable event grouping and chronological cross-source evidence with manual splits/merges if absent.
- acceptance: Evaluate distinct events and correction history on actual lawful feeds; no fabricated article content.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Story evolution
- previousScope: Ομαδοποίηση συναφών άρθρων σε evolving stories με χρονογραμμή, πηγές, διαφοροποίηση γεγονότος/δημοσίευσης, corrections.
- previousAcceptance: Δεν συγχωνεύονται διαφορετικά γεγονότα· επιθεώρηση clusters και manual split/merge.
- disposition: delta
- evidence: Crawler NewsArchive.cs (1c940ab) records title changes; EmergingTopics.cs (5521a2f), HeadlineDedup.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-NEWS-02 — Personal editorial workspace
- R5 parent: NEWS-02; repo: gs-applabs/OpsisNewsCrawler; priority: P1.
- scope: Retain only persistent topic/entity watchlists, curated reading workflow and user-defined briefing composition if absent. Absorbs NEWS-04 only where useful.
- acceptance: Actual substantial free feed coverage, timestamps, local opt-in profile, no full article redistribution without permission.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Personal editorial desk
- previousScope: Θεματικοί φάκελοι, watchlists οντοτήτων, read-later, briefing επιλογών και τοπικό αρχείο.
- previousAcceptance: Opt-in personalization, source attribution, no invented headlines, feed timestamps.
- disposition: delta
- evidence: Crawler NewsArchive.cs (1c940ab), NewsDigest.cs, NewsKeywordFilter.cs, Portfolio.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-NEWS-03 — Historical comparative market research
- R5 parent: NEWS-03; repo: gs-applabs/OpsisNewsCrawler; priority: P2.
- scope: Existing finance data and portfolios not new. Comparative overlays and event-linked data only for verified free historical datasets, rates and terms.
- acceptance: Real free sufficient data series with timestamps and currencies; no paid-feed substitute or sparse demo.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Market intelligence views
- previousScope: Συγκριτικοί δείκτες, overlays, event markers και watchlist dashboard με freshness/market-status.
- previousAcceptance: Σαφές delayed/real-time label, currency/timezone/source, no investment recommendation.
- disposition: conditional_delta
- evidence: Crawler MarketMetrics.cs, Portfolio.cs, EconomicCalendar.cs, FinanceSourcePolicy.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-CHR-01 — Cross-domain evidence relationships
- R5 parent: CHR-01; repo: gs-applabs/san-shmera; priority: P1.
- scope: Existing genealogy and atlas not new. Add typed non-genealogical event/person/place relations and evidence links across existing datasets only where absent.
- acceptance: Actual rights-cleared graph and source provenance, ambiguity handling, no duplicate person DB.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Historical knowledge graph
- previousScope: Σχέσεις προσώπων/τόπων/γεγονότων/εποχών πάνω στον υφιστάμενο πολιτιστικό άτλαντα.
- previousAcceptance: Stable IDs, citations, alias normalization, ambiguous entity review και μη καταστροφική συγχώνευση.
- disposition: delta
- evidence: Chronikologio GenealogyGraph.cs, AtlasCatalog.cs (1518b63), HistoryLink.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-CHR-02 — Complete curated historical journeys
- R5 parent: CHR-02; repo: gs-applabs/san-shmera; priority: P1.
- scope: 12 substantive source-backed routes on existing atlas/timeline, only after removing existing exhibitions/journeys and obtaining free sources.
- acceptance: Each full route has chronology, places, narrative and rights; no thin samples.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Interactive historical journeys
- previousScope: Θεματικές διαδρομές όπως αρχαία Ελλάδα, Βυζάντιο, 1821, νεότερη Ευρώπη, επιστήμη και τέχνη.
- previousAcceptance: Πιλοτικά 12 επιμελημένες διαδρομές με πηγές και χρονική/γεωγραφική αβεβαιότητα.
- disposition: content_delta
- evidence: Chronikologio AtlasCatalog.cs (1518b63), HistoryCatalog, HistoryQuizDialog.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-CHR-03 — Expanded heritage collections
- R5 parent: CHR-02; repo: gs-applabs/san-shmera; priority: P2.
- scope: No new calendar or cultural pack format. Add six substantial missing themes/regions if source coverage adequate.
- acceptance: Complete scope per pack, source and dates verified, no duplicate events.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Calendar & heritage packs
- previousScope: Δεύτερο επίπεδο θεματικών πολιτιστικών ημερολογίων και τοπικής ιστορίας Ελλάδας/Κύπρου.
- previousAcceptance: Πιλοτικά 6 θεματικά packs, ελεγμένα δικαιώματα και ημερομηνίες, χωρίς duplicate event IDs.
- disposition: content_delta
- evidence: Chronikologio CulturalPack.cs, PersonalCalendar.cs, CalendarTools.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-CHR-04 — Curated offline museum exhibitions
- R5 parent: CHR-02; repo: gs-applabs/san-shmera; priority: P2.
- scope: Existing museum catalog and quiz baseline. Only authored narrative exhibitions, offline admitted artwork and linked thematic viewing beyond catalog browsing.
- acceptance: 8 substantial exhibits if open-access source/art coverage passes gate; real offline gallery, provenance, no automatic remote image pulls.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Museum mode
- previousScope: Διαδραστικές εκθέσεις ημέρας/εποχής, galleries, quizzes και offline παρουσιάσεις.
- previousAcceptance: Πιλοτικά 8 εκθέσεις, license/attribution ανά asset, προσβάσιμη ανάγνωση και export.
- disposition: delta
- evidence: Chronikologio MuseumCatalog.cs (f617e3e), local Met object data; HistoryQuizDialog.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-HEL-02 — Evidence for difficult passages
- R5 parent: HEL-01; repo: gs-applabs/HELLENIKA; priority: P2.
- scope: Only lawful multiple-edition comparison beyond existing audits, prioritized for translation quality; no fabricated variants or new critical edition.
- acceptance: Complete applicable edition source, traceable variant evidence; defer if sources insufficient.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-03","R45-LNX-01"]
- previousTitle: Critical witness comparison
- previousScope: Νόμιμες παράλληλες μαρτυρίες για δύσκολα χωρία και δεύτερο πέρασμα επιμέλειας, όχι νέα κριτική έκδοση χωρίς πλήρη και προσπελάσιμα δεδομένα. Προτεραιότητα στην παραγωγή μετάφρασης.
- previousAcceptance: Πηγές pinned και προσπελάσιμες offline, σαφής διάκριση έκδοσης/παραλλαγής/ερμηνείας, no invented variants, no paid corpus dependency. Reader extras after translation targets.
- disposition: conditional_delta
- evidence: HELLENIKA editorial-reviews, herodotus-audit, thucydides-audit, reader R41-LIB-13
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-HEL-03 — New complete source-led Greek corpus
- R5 parent: HEL-02; repo: gs-applabs/HELLENIKA; priority: P1.
- scope: Existing required works, translations and illustrations must finish in R4.1. After exact final inventory, add only missing complete surviving works and clearly defined fragments from lawful sources.
- acceptance: 100% approved source IDs, new Greek translation, full philological review, real reader/export and artwork; no arbitrary five-work cap.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-04","R45-LNX-01"]
- previousTitle: New complete corpora
- previousScope: Πληρότητα μεταφρασμένου corpus: πρώτα ολοκλήρωση όλων των υποχρεώσεων R4.1 μέσα στο R4.1, κατόπιν πλήρης απογραφή και κάλυψη νέου εγκεκριμένου corpus αρχαίας ελληνικής γραμματείας από Perseus/First1KGreek και επαληθευμένες ανοικτές εκδόσεις. Όχι όριο 5 έργων ή αποσπασματική επιλογή. Πλήρη έργα/βιβλία ανά συγγραφέα, αρχαίο κείμενο→νέα ελληνικά.
- previousAcceptance: 100% of approved and accessible canonical passage inventory per admitted work; source alignment, faithful translation, philological review, per-book complete export, covers/back covers and illustrations per approved spec. Missing/fragmentary witnesses explicitly listed, never counted complete; source limits distinguish surviving fragments from omissions.
- disposition: content_delta
- evidence: HELLENIKA consolidated-manifest.json (0f6bc54), data/library-audit, translation-master and R4.1 passes 33/34
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-HEL-04 — Full learning courses after corpus
- R5 parent: R45-HEL-04; repo: gs-applabs/HELLENIKA; priority: P3.
- scope: Only coherent complete learning paths beyond existing glossary/readers after production targets; defer if no substantive sources or no capacity.
- acceptance: At least 10 meaningful lessons if admitted; verified exercises and offline evidence.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-HEL-03","R45-LNX-01"]
- previousTitle: Ancient Greek learning paths
- previousScope: Εκπαιδευτικές διαδρομές και ασκήσεις μόνο μετά τις εγκεκριμένες προτεραιότητες μετάφρασης και επιμέλειας, με ουσιαστικό ελεύθερο corpus.
- previousAcceptance: Πλήρης αυτοτελής κύκλος τουλάχιστον 10 μαθημάτων εφόσον υπάρχει επαρκής πηγή, verified answers, citations, accessible offline mode. Otherwise defer.
- disposition: conditional_delta
- evidence: R4.1 reader glossary/concordance/search/speech and existing texts
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-PGK-01 — Evidence-linked comparative analysis
- R5 parent: PGK-03; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P3.
- scope: Only actual cross-work motif relationships beyond existing movements/author pages; lower priority after complete collections.
- acceptance: Real citations and complete theme scope; no generated unsupported associations.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-PGK-03","R45-LNX-01"]
- previousTitle: Comparative literature studio
- previousScope: Συγκριτική λογοτεχνία μόνο μετά την παραγωγή πλήρων νέων συλλογών και εφόσον τα κείμενα/συσχετίσεις επαρκούν.
- previousAcceptance: Πραγματικές παραπομπές, πλήρης θεματική κάλυψη ορισμένου κύκλου, no fabricated links; defer rather than a small demo.
- disposition: conditional_delta
- evidence: R41-LIB-14 literary movements, series, journal; R4.1 reader scope
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-PGK-02 — Separate annotated editions
- R5 parent: PGK-01; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P2.
- scope: Only source-supported notes, character relations and historical contexts distinct from existing work details; no canonical changes.
- acceptance: Complete approved book commentary, source evidence and opt-in spoilers, after collection acceptance.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-PGK-03","R45-LNX-01"]
- previousTitle: Reader editions
- previousScope: Σχολιασμένες εκδόσεις και ιστορικό πλαίσιο μόνο μετά την πλήρη έκδοση έργων της επιλεγμένης συλλογής.
- previousAcceptance: Ξεχωριστή βαθμίδα σχολιασμού, no canonical alteration, source/rights evidence per note, spoilers opt-in.
- disposition: conditional_delta
- evidence: R41-LIB-08/14/16 author details, movement/journal and export
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-PGK-03 — New complete public-domain author collections
- R5 parent: PGK-01; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P1.
- scope: Subtract existing titles and incomplete R4.1 obligations from author-level catalogue; do not treat Doyle, Verne, Dumas, Hugo as wholly new. Prioritize genuinely absent collections (Austen/Zola candidates only, not verified absent), complete missing lawful titles of established cycles only after R4.1 closure.
- acceptance: Full bibliographic membership and original-language bytes, rights, translations, complete review and art; no duplicate work IDs or eight-title cap.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-04","R45-LNX-01"]
- previousTitle: Complete famous public-domain author collections
- previousScope: Νέες πλήρεις σειρές διάσημων συγγραφέων, όχι μεμονωμένα τυχαία έργα. Προτεραιότητα σε ολοκληρωμένους κύκλους Zola/Rougon-Macquart, Doyle/Holmes, Austen/6 novels, Dumas/Musketeers, Balzac/Comédie humaine, Verne/Voyages extraordinaires, Dickens/novels, Twain/Tom Sawyer-Huck Finn, με επιπλέον συγγραφείς μόνο μετά verified catalogue and delta audit. Εξαίρεση ήδη καλυμμένων τίτλων· συμπλήρωση ελλιπών σειρών όπου εφικτό. Original-language public-domain text preferred; new Greek translation, not modern copyrighted translations.
- previousAcceptance: 100% of independently defined collection membership, originals lawfully redistributable in intended jurisdictions, full source editions acquired offline and hashed before starting. All works translated and philologically reviewed, cover/back cover/illustrations and A5/reader integration. No cap of 8 titles; no paid API or licensed modern translation; no collection labelled complete until every approved title accepted. Source gaps block collection, not silently shrink it.
- disposition: content_delta
- evidence: R260 manifest (709df68) already has Verne, Holmes, Dumas opening/preface, Hugo and other works; R125 coverage (4d1f91e) historical only
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-PGK-04 — Complete discussion packs
- R5 parent: PGK-03; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P3.
- scope: No duplicate EPUB or journal work. Only complete reading-club discussion sets and accessible editorial editions if beyond final baseline.
- acceptance: 10 useful full packs if admitted; preserve reader and export contracts.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-PGK-03","R45-LNX-01"]
- previousTitle: Reading clubs & accessible editions
- previousScope: Reading clubs and accessible editions only after complete author collections, full coherent reading packs and free source rights.
- previousAcceptance: At least 10 useful complete packs or defer; valid accessible EPUB where supported; no mandatory cloud.
- disposition: conditional_delta
- evidence: R41-LIB-12/14/16/18 reading journal, annotations, export, accessibility
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-ENF-01 — Explainable multi-year variance
- R5 parent: ENF-01; repo: gs-applabs/EnfiaPro; priority: P1.
- scope: Existing calculations/reports are baseline. Only portfolio-level decomposition of changes by rules and inputs, if not already available.
- acceptance: Verified official cases, exact inputs and rules per year; no inferred values.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Property portfolio analytics
- previousScope: Ιστορική εξέλιξη επιβαρύνσεων ανά ακίνητο/δικαίωμα/έτος και explainable variance waterfall.
- previousAcceptance: Κάθε ποσό traceable σε versioned inputs/rules· μη διαθέσιμα δεδομένα δεν γίνονται μηδέν.
- disposition: conditional_delta
- evidence: EnfiaPro Calculator.cs, ProjectFile.cs, E9Store.cs, ReportService.cs
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-ENF-02 — Non-destructive scenario comparison
- R5 parent: ENF-02; repo: gs-applabs/EnfiaPro; priority: P1.
- scope: No new calculator. Compare existing calculators under immutable alternative scenarios and show attribution, only after UI/source audit.
- acceptance: No submission, original portfolio unchanged, reviewed legal examples and versioned rules.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Scenario laboratory
- previousScope: Σύγκριση υποθετικών αλλαγών ποσοστού, δικαιώματος, επιφάνειας, χρόνου και documented rules, χωρίς υποβολή.
- previousAcceptance: Original portfolio immutable, σαφή υπόθεση και διαφορά, official cases reviewed by qualified reviewer.
- disposition: conditional_delta
- evidence: EnfiaPro Calculator, Usufruct, InheritanceCalculator, DonationCalculator, E9Draft
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-ENF-03 — Property-specific evidence linking
- R5 parent: ENF-02; repo: gs-applabs/EnfiaPro; priority: P2.
- scope: Existing legal document library is not new. Add user-approved links between individual property entries and document/page/evidence, privacy-safe dossier export only if absent.
- acceptance: Original bytes, source/hash, local privacy and redaction, no automatic legal conclusion.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Property evidence dossier
- previousScope: Ελεγχόμενος συσχετισμός εγγράφων/παραστατικών/χαρτών και audit pack ανά ακίνητο, με local encryption.
- previousAcceptance: Αρχικά αρχεία ανέπαφα, source/date/hash, export με redaction και no automatic legal conclusion.
- disposition: delta
- evidence: EnfiaPro DocLibrary.cs (c8692e8) already imports PDFs, stores local reviewed text and indexes
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-ENF-04 — Multi-year consistency workbench
- R5 parent: ENF-03; repo: gs-applabs/EnfiaPro; priority: P2.
- scope: Do not repeat R4.1 E9 comparison/validation. Retain only cross-source longitudinal inconsistency explanations beyond existing compare tools.
- acceptance: Official forms and real reviewed fixtures; user confirmation, no automatic AADE changes.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Data quality workbench
- previousScope: Έλεγχος ασυνέπειας μεταξύ ετών/πηγών, explainable suggested corrections και comparison views.
- previousAcceptance: Μόνο επιβεβαιωμένες διορθώσεις από χρήστη· no fabricated values, no automatic AADE submission.
- disposition: conditional_delta
- evidence: EnfiaPro E9Audit.cs (2de60f4), E9Draft, E9Import, E9Tools; R4.1 E9 correctness
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-WEB-01 — Interactive actual feature walkthroughs
- R5 parent: WEB-01; repo: gs-applabs/gs-applabs; priority: P1.
- scope: Existing product pages are baseline. Only interactive real-version walkthrough and capability differences linked to admitted assets.
- acceptance: Actual screenshots and version evidence; no simulated preview as released feature.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Interactive product tours
- previousScope: Περιηγήσεις με πραγματικά screenshots, capability map και συγκρίσεις εκδόσεων ανά προϊόν.
- previousAcceptance: Διαχωρισμός διαθέσιμων/preview, captions, light/dark, no false certification claims.
- disposition: delta
- evidence: gs-applabs product-features.js, product.js, product.css; existing product pages
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-WEB-02 — Approved content discovery layer
- R5 parent: R45-WEB-02; repo: gs-applabs/gs-applabs; priority: P2.
- scope: Extend existing product/release catalogue only with discoverability of rights-cleared book/scene/heritage packs; no competing download manifest.
- acceptance: Substantial actual published collections, hashes, rights, no private content.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Content discovery
- previousScope: Δημόσιος κατάλογος μόνο εγκεκριμένων wallpapers, βιβλίων, θεματικών εκθέσεων και media packs με filters και release manifests.
- previousAcceptance: No private corpus or unapproved assets, hashes, licenses, accessibility και mobile layout.
- disposition: conditional_delta
- evidence: gs-applabs catalog.js, distribution/catalogue-approvals.json, release-data.js
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-WEB-03 — Version-aware diagnostics and support
- R5 parent: WEB-02; repo: gs-applabs/gs-applabs; priority: P2.
- scope: Existing support page not new. Add guided offline troubleshooting/opt-in redacted diagnostic bundle tied to actual app version.
- acceptance: Actual reproducible support flows; no automatic personal-data upload.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: Support & feedback hub
- previousScope: Ενιαία βάση γνώσεων, guided troubleshooting, opt-in issue export και δημόσιος status/changelog πίνακας.
- previousAcceptance: Καμία διαβίβαση personal data χωρίς review, reproducible versioned help, no forced registration.
- disposition: delta
- evidence: gs-applabs support.html, release-preflight.ps1
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GOV-01 — Activation and exact baseline delta
- R5 parent: R45-GOV-01; repo: gs-applabs/gs-applabs; priority: P0.
- scope: Keep R4.1 sole active. Reconcile all relevant divergent exact heads and open PRs, resolve inherited requirements and final acceptance before activation. Native coexistence amendment: At activation, audit all native/third-party overlaps across final R4.1 branches and current Windows stable/Insider releases. Each feature has an explicit owner and transition/failure contract; preserve ongoing R4.1 fixes.
- acceptance: Owner approval, complete R4.1 closure and per-task unique residual evidence. No unreviewed assumption. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: []
- previousTitle: R4.5 activation & delta audit
- previousScope: Μετά το πλήρες R4.1 closure, exact-tree delta audit, baseline, feasibility/free-source gate για κάθε πακέτο. Καμία μετάθεση εκκρεμότητας R4.1 στο R4.5.
- previousAcceptance: Ρητή έγκριση owner, R4.1 πλήρως αποδεκτό, πραγματικά προσπελάσιμη πηγή/άδεια/όγκος, end-to-end μικρό δοκιμαστικό παραγωγής με εργαλεία χωρίς υποχρεωτική πληρωμή, διαθέσιμο execution hardware, κόστος/χρόνος και πλήρης κατάλογος παραδοτέων. Όσα δεν περνούν αποκλείονται ή ανασχεδιάζονται πριν από ανάπτυξη.
- disposition: gate
- evidence: R4.1 TASKS 9483ab2; source closure plan passes 1–46 and SYNC01
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GOV-02 — Opt-in portable cross-app preferences
- R5 parent: CORE-03; repo: gs-applabs/gs-applabs; priority: P1.
- scope: Only non-sensitive shareable profile values and deep-link contracts beyond existing interop; no new central data owner. Native coexistence amendment: Global shortcut registry/check against Windows, Office365 and installed apps; avoid foreground app shortcuts even if RegisterHotKey succeeds; release on disable, never intercept reserved OS input. Reuse existing HotkeyManager and per-app owners.
- acceptance: Explicit scope/consent, encryption where appropriate, actual round-trip and independent app ownership. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04"]
- previousTitle: Cross-app personal workspace
- previousScope: Προαιρετικό φορητό profile manifest για theme, favorites, approved links και επιλεκτικά backups· deep links μεταξύ εφαρμογών.
- previousAcceptance: Κάθε εφαρμογή διατηρεί data ownership· encrypted/export opt-in, no implicit sharing of tax or AI data.
- disposition: conditional_delta
- evidence: R4.1 common gateway/interop/ownership, Opsis workspace profiles
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GOV-03 — Measured user-workflow quality trends
- R5 parent: CORE-05; repo: gs-applabs/gs-applabs; priority: P1.
- scope: Do not repeat CI, release tests or certification. Add longitudinal actual performance and resource regression budgets measured after final R4.1 baseline. Native coexistence amendment: Include matched idle/active CPU, GPU engines, VRAM/RAM, wakeups, energy where sensor exists, frame pacing and crash/handle evidence for native-only vs GS-only; measure no duplicate active resource consumers, no fixed unsupported threshold.
- acceptance: Comparable workloads and hardware; actual results, no arbitrary target guarantee. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04"]
- previousTitle: Quality and sustainability budgets
- previousScope: Ανεξάρτητα baseline/target measurements για launch, memory, UI responsiveness, resource usage, accessibility και regressions.
- previousAcceptance: Μηδενικά νέα critical blockers, exact reproducible evidence, product-specific targets validated after baseline.
- disposition: delta
- evidence: R4.1 CI/QA policy; source closure acceptance passes 41–46
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-GOV-04 — Free-source and production feasibility
- R5 parent: R45-GOV-04; repo: gs-applabs/gs-applabs; priority: P0.
- scope: Require actual lawful full source, coverage, free toolchain and resource feasibility for each retained candidate; do not duplicate existing legal acceptance.
- acceptance: Source/rights/size/coverage and actual end-to-end feasibility proof, otherwise defer.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01"]
- previousTitle: Free-source & feasibility admission
- previousScope: Mandatory gate for every task: source availability/rights, full coverage, actual toolchain/hardware, realistic execution and delivery path, no mandatory paid API/subscription. If free alternative is insufficient, defer rather than deliver a thin sample.
- previousAcceptance: Source manifest pinned, license terms and derivative/redistribution conditions, offline cache or lawful provider plan, quantified coverage, real end-to-end pilot plus cost/resource budget; no mock result as final.
- disposition: gate
- evidence: Owner amendment; R4.1 existing rights/approval gates
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LIT-01 — Persistent cache on current corpus owners
- R5 parent: R45-LIT-01; repo: gs-applabs/HELLENIKA; priority: P1.
- scope: Do not create a new corpus store/importer. Add shared cache lookup contract and durable content-addressed cross-session access to already pinned sources; only missing capabilities: offline cache hits, selective source shards, integrity and indexed retrieval. R260 recovery and R4.1 outstanding access stay R4.1.
- acceptance: Actual persistent storage availability verified; repeated lookup of approved source zero network reads, exact bytes and stable IDs, no duplicate corpus/paid LFS; existing archive reused.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LNX-01"]
- previousTitle: GS Corpus Vault — persistent shared offline acquisition and exact-byte cache
- previousScope: Acquire each approved source once; persistent configurable local SSD/HDD vault plus GitHub rights-cleared small immutable text shards and manifests for cross-session access. Reuse existing corpus/importer owners and R260 bytes. Raw immutable objects content-addressed SHA256, normalized UTF-8/TEI, SQLite FTS5 index, exact source editions/CTS IDs, offsets, checkpoints, rights allowlist, no network on cache hit. Pin public snapshots; Project Gutenberg official catalog and mirror acquisition, no main-site scraping. Incremental refresh only by explicit version diff. Backup and restore; no assumed direct access to user's PC or persistent chat sandbox.
- previousAcceptance: First admission checks file-level rights, actual byte count/free space and representative whole-work retrieval in both apps; cache-hit source network requests=0, exact raw and normalized hash match, stable IDs and reader-active R260 preserved, no duplicates, recovery from missing/corrupt shard via manifest without manual source reread. GitHub only small text shards and manifests (proposed 1–8 MiB per shard, prefer smaller connector-readable chunks; test exact readback); no ZIP >100 MiB in ordinary Git, no LFS fees without approval, no private or unlicensed publication. Local path configurable, initial 20 GB budget proposal for text only, not measured size. User PC execution requires explicit available local environment; GitHub fallback persists across chats. Record actual storage and cache hit-rate; test offline restore and atomic sync. No corpus download under inactive R4.5.
- disposition: delta
- evidence: HELLENIKA prepare_offline.py (37b5fce), apply_translation_deltas.py (6e58229); PGK recover_corpus_local.py (e45ff5b), prepare_source_backlog.py (46bb5e1); R260 322818484 bytes
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LIT-02 — Measured translation throughput improvements
- R5 parent: R45-LIT-02; repo: gs-applabs/HELLENIKA; priority: P1.
- scope: Extend existing packets rather than implement again: contextual overlap, work-wide name/term memory, benchmarked source word/token budgets and conflict-safe leases/checkpoints beyond current implementation. HEL-01 absorbed as production assistance.
- acceptance: Representative benchmark both libraries on accepted words/hour, quality not degraded; zero known critical omissions; 2x only target if measured. Existing R4.1 translations stay R4.1.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-01","R45-LNX-01"]
- previousTitle: Translation production accelerator
- previousScope: One reusable packet schema and editorial tools adopted by both libraries: context windows across chapter boundaries, character/name/term registry, accepted translation memory exact and fuzzy suggestions only, parallel non-overlapping work leases, immutable source hashes, resume/checkpoints, atomic merge to existing canonical data. Ancient Greek directly to modern Greek; PGK original language directly to Greek.
- previousAcceptance: Benchmark at least 3 representative works per library on approved baseline; accepted source words/hour and cost per 1000 accepted words, not generated tokens. Proposed 2x throughput target with no quality regression; verify no skipped lines, no conflicting writes, no unauthorized reuse. No paid dependency; local tools for preprocessing/validation, existing user-authorized ChatGPT sessions for translation, optional models only if license/resources proven.
- disposition: delta
- evidence: PGK prepare_translation_batch.py (005fb37) already bounds by blocks and chars; translation-glossaries, HELLENIKA drafts/checkpoint; central file_scope_lease.py
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LIT-03 — Measured semantic review throughput
- R5 parent: R45-LIT-03; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P1.
- scope: Existing editorial reconciliation and structural validators stay baseline. Add risk-ranked re-review and traceable accepted-word metrics only for missing capability; full semantic review still required, no synthetic certification.
- acceptance: 100% source alignment and primary review for every admitted book, critical issues closed; benchmark rework and quality; no external reviewer assumed.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-02","R45-LNX-01"]
- previousTitle: Philological quality pipeline and targeted re-review
- previousScope: Shared review protocol consumed by both libraries: structural validators 100% of passages, source-vs-translation semantic review 100% per accepted book, names/numbers/negation/references/omissions checks, risk-prioritized second review, versioned reviewer decisions and audit. AI assistance not independent human certification.
- previousAcceptance: Blind stratified comparison with previous accepted baseline; no critical omissions/inversions, 100% required sections source-aligned, unresolved critical issues block work. Measure accepted reviewed words/hour and error rates; distinguish automated checks, ChatGPT philological review and any external/human review, no false certification. No sampling substitutes for full primary editorial review.
- disposition: delta
- evidence: HELLENIKA apply_translation_deltas.py (6e58229), editorial-reviews; PGK export_completed_editorial_corpus.py (abc3dae), replay_editorial_r376.py, editorial-certification
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LIT-04 — Collection-level completeness and reproducible delivery
- R5 parent: R45-LIT-04; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P1.
- scope: Existing book publishing, artwork and exports are not new. Add collection-membership gate across existing pipelines and incremental, rights-cleared full-series delivery only if absent.
- acceptance: Actual complete collection manifest, no partial books advertised as complete, real reader/export/installer and provenance; no new parallel publication pipeline.
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- dependsOn: ["R45-GOV-01","R45-GOV-04","R45-LIT-03","R45-LNX-01"]
- previousTitle: Complete collection publishing factory
- previousScope: Reusable production pipeline with book manifest, chapter structure, approved translation, covers/back covers, recurring character visual bible, illustrations, reader ingestion, offline packages, exports and checksums; both apps reuse approved contract and existing reader tooling.
- previousAcceptance: Whole collection delivery with per-book proof, no drafts exposed as complete; source and image rights verified, real reader/export/installer checks, rollback and incremental content bundles.
- disposition: delta
- evidence: PGK export_completed_editorial_corpus.py (abc3dae), pack_corpus.py, verify_exports.py; HELLENIKA publish_unified_data.py, render_active_author_covers.py; R4.1 art/export
- sourceAbsenceProven: false
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-01 — Cross-platform architecture and capability contract
- R5 parent: R45-LNX-01; repo: gs-applabs/gs-applabs; priority: P0.
- products: All active products
- scope: Extract only portable logic into net11.0 libraries, preserve Windows UI and APIs behind explicit OS providers. Inventory all native dependencies, architecture, filesystem, privileges, licenses, and existing Linux paths. Define capability matrix per product/desktop/distro; every feature must be native equivalent, portable, explicitly OS-specific, or blocked. Native Linux desktop apps, no mandatory Wine/VM or paid service. Native coexistence amendment: Extend existing ShellAuthorityManager and platform owner adapters, do not introduce a competing coordinator or duplicate GearWin ViVeTool owner. Capability evidence and exclusive per-resource leases, journaled handoff, external-change yield, conservative default.
- acceptance: Build and run shared-core tests on Windows and Linux; no Windows API reachable on Linux; existing Windows API/ABI and data preserved. Exact baseline source and capability inventory approved before ports. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-GOV-01","R45-GOV-04"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-02 — OPSIS.UI Linux design adapter
- R5 parent: R45-LNX-02; repo: gs-applabs/Opsis.UI-public; priority: P1.
- products: All .NET desktop applications
- scope: Add open-source Avalonia adapter on existing shared semantic tokens/assets; preserve WPF/WinForms ABI and Electron CSS. X11 and Wayland capability gates, typography, polytonic Greek, keyboard, accessibility, DPI, reduced motion and themes. No paid XPF dependency; pin compatible stable Avalonia and verify package licenses.
- acceptance: Real Linux controls/host and shared design tests, accessible keyboard/screen-reader smoke, mixed DPI and Wayland/X11 tests. No second design owner.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-03 — Cross-distro packaging, updates and local integration
- R5 parent: R45-LNX-03; repo: gs-applabs/gs-applabs; priority: P1.
- products: All active products
- scope: Flatpak primary for ordinary sandboxable desktop apps, AppImage and portable tar.zst fallback where compatible; DEB/RPM where useful, Arch/Nix recipes as admitted. Self-contained .NET linux-x64 and native matching libraries; musl/Alpine native targets only if dependencies support them, otherwise verified Flatpak or documented alternative. XDG dirs, desktop entries, portals, MIME, secrets, signed manifests and rollback. Privileged shell/system agents installed separately, not privileged Flatpaks; no sandbox disabling.
- acceptance: Real packages installed, launched, updated, rolled back and uninstalled on tested target families. Secure offline/portable path, dependency and license checks, no unapproved network/privilege; truthful per-platform catalog.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-04 — Linux compatibility and Windows regression matrix
- R5 parent: R45-LNX-04; repo: gs-applabs/gs-applabs; priority: P1.
- products: All active products
- scope: Use existing GearWin distro test workflow as evidence and reuse compatible patterns, not desktop certification. Container tests for cores/package managers, VM or actual desktop tests for GNOME/KDE/Xfce/Cinnamon and Wayland/X11. Current supported x86_64 versions of Debian/Ubuntu, Mint/Pop!_OS, Fedora/RHEL-family, Arch/Manjaro/EndeavourOS, openSUSE, Alpine, NixOS and immutable systems. Gentoo, Void, Slackware and derivatives via capability-based tests and community tier. ARM64 optional follow-on only after dependency audit; no x86_64 package claim on ARM. Free CI limits and local VM capacity verified. Native coexistence amendment: Test OS cumulative update/build/UBR, feature rollout reversal, driver/shell restart, lock/sleep/resume, multi-display, battery/fullscreen, native Settings changes, simultaneous competing requests and third-party presence. Separate supported stable and experimental test lanes; no preview certification.
- acceptance: Versioned public compatibility table per app/distro/desktop/architecture; actual results with exact SHA and artifact. Windows full regression, Linux native install/run/core functionality, accessibility, permissions, offline, update and rollback. Untested listed separately; no blanket claim all distributions certified. No privileged tests on personal disks. Mandatory native owner contract evidence where applicable; see NATIVE-OS-COEXISTENCE.md.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-05 — OPSIS Linux personalization and desktop adapters
- R5 parent: R45-LNX-05; repo: gs-applabs/Opsis; priority: P1.
- products: Opsis
- scope: Reuse gallery, wallpapers, widgets, layouts, themes, portable preferences and scene assets. Native adapters for GNOME/KDE and Xfce/Cinnamon; support desktop APIs, XDG portals, D-Bus and compositor-approved protocols. X11 window operations only where permitted; Wayland capability checks, no arbitrary global input interception. Windows-only Aero/DWM, Explorer shell replacement, Windhawk, Windows Start/taskbar stay Windows; equivalent Linux launcher, desktop widgets, file collections and native appearance where supported. No replacing Linux compositor or desktop shell by default.
- acceptance: Install actual Linux desktop app, apply/revert wallpapers/themes and widgets on admitted desktops; verified differences for live wallpaper/tiling/shortcuts; no breakage of compositor, session or native settings. Existing R4.1 shell work unchanged.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-06 — GearWin Linux system care
- R5 parent: R45-LNX-06; repo: gs-applabs/GearWin; priority: P1.
- products: GearWin
- scope: Extend existing portable migration CLI and recovery tooling plus existing linux-distros workflow. Linux provider for health via procfs/sysfs/hwmon/SMART when available, logs via journald or distro equivalent, package updates via apt/dnf/pacman/zypper/apk and admitted others, disk usage, cleanup, process and backup management. Polkit/explicit elevation, distro-native package manager locks and rollback capability. Registry, ViVeTool, Windows Defender and Windows drivers remain Windows-only; equivalent Linux functions where feasible, no unsafe kernel or package writes.
- acceptance: Real Linux GUI and read-only diagnostics in all admitted families; privileged actions isolated, consented, tested in disposable VM/loop disks, safe failure when unsupported. No false backup/restore or performance claims; existing migration/recovery functionality reused.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-07 — Media Suite native Linux packaging and audio/video providers
- R5 parent: R45-LNX-07; repo: gs-applabs/OpsisMediaSuite; priority: P1.
- products: OpsisMediaSuite
- scope: Retain Electron renderer, Node portable modules and creative tools. Add Linux build targets, Linux FFmpeg and LibVLC/portable playback provider, PipeWire/PulseAudio routing, device detection, MPRIS, native file dialogs and audio permissions. DirectShow, Equalizer APO and Windows native player remain Windows; no mandatory system-wide DSP or codec without rights/availability. Keep existing session owner.
- acceptance: Play real local audio/video, convert formats, sync subtitles, photo edits, collage and export on tested Linux systems, verify codecs and audio endpoints; package sandbox preserved. Windows native playback regression.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-08 — Kombos Linux agent workspace
- R5 parent: R45-LNX-08; repo: gs-applabs/Kombos; priority: P1.
- products: Kombos
- scope: Extract portable gateway, projects, presets and usage logic; Avalonia front end. Replace DPAPI with Secret Service/KWallet when available or user-controlled encrypted store, System.Speech with admitted local speech provider, Windows shell/Office integration with capability-based equivalents. Respect plugin platform and consent; no mandatory cloud.
- acceptance: Local/remote approved model workflows, projects, secure storage, plugin failure handling and explicit permissions tested; no cross-OS secret leakage.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-09 — News Crawler Linux reader and desktop integration
- R5 parent: R45-LNX-09; repo: gs-applabs/OpsisNewsCrawler; priority: P1.
- products: OpsisNewsCrawler
- scope: Reuse existing net11.0 core, providers, archive, caches and feed contracts. Avalonia desktop and optional ticker/notification/tray adapters via desktop-approved APIs; portable HTTP, storage and WebView alternative only if needed. No Windows taskbar emulation claim.
- acceptance: Actual feed/weather/markets using admitted free sources, archive, refresh, notification and offline fallback across tested desktops; no invented provider data.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-10 — Chronikologio Linux cultural calendar
- R5 parent: R45-LNX-10; repo: gs-applabs/san-shmera; priority: P1.
- products: san-shmera
- scope: Reuse existing portable core, ICS, cultural atlas and museum data. Avalonia desktop, portable fonts/render/export, native notification and calendar integration where supported; Linux plugin adapter shares feed contract.
- acceptance: Real offline calendar, Greek/Cyprus holidays, historical content, atlas/museum, ICS, timezone and locale on Linux, existing data integrity and rights preserved.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-11 — HELLENIKA / ancient Greek literature Linux reader
- R5 parent: R45-LNX-11; repo: gs-applabs/HELLENIKA; priority: P1.
- products: HELLENIKA
- scope: Reuse existing canonical corpus and translation/editorial tooling. Extract portable reader/services, Avalonia and Linux-compatible WebP/PDF/font rendering, polytonic search, parallel text, annotations, A5 export and installer content packages. If Ancient Greek Literature is a distinct product/repo, locate exact owner under LNX-14; do not assume or duplicate it.
- acceptance: Actual full rights-cleared corpus offline, Greek/polytonic typography, search, translation alignment, notes, exports and installed content gauges match Windows, no missing works or placeholder data.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-12 — World Literature Linux reader
- R5 parent: R45-LNX-12; repo: gs-applabs/Pagkosmia-Logotechnia-App; priority: P1.
- products: Pagkosmia-Logotechnia-App
- scope: Reuse canonical public reader corpus, exact R260 recovery and existing publication/translation tooling; share portable reader infrastructure with HELLENIKA where already compatible. Avalonia/Linux rendering, portable alternative to WebView2, annotations, complete collection updates and offline A5/EPUB where already approved. No second private/public corpus owner.
- acceptance: Actual rights-cleared corpus and complete collections readable/exportable offline, source and translation hashes, bookmarks round trip, fonts and pagination validated against Windows.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-13 — ENFIA Pro Linux desktop
- R5 parent: R45-LNX-13; repo: gs-applabs/EnfiaPro; priority: P1.
- products: EnfiaPro
- scope: Extract existing tax/E9 rules, calculator, legal source library and project model; Avalonia UI, Linux-compatible PDF/OCR/Excel paths and secure local file handling. No separate calculator, no invented rules, no automatic AADE submission; owner publication gate preserved.
- acceptance: Identical deterministic tax results for same reviewed rule versions/input, actual E9 imports/exports and document reading with Greek text; legal and owner approval still required.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-LNX-01","R45-LNX-02","R45-LNX-03"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

### R45-LNX-14 — Remaining application discovery and Linux scope
- R5 parent: R45-LNX-14; repo: gs-applabs/gs-applabs; priority: P0.
- products: SoftOne Scheduled Importer, MotionDesk Studio, any distinct Ancient Greek Literature or unlocated active app
- scope: Locate exact repository, ownership and current product scope without assuming it is absent or complete. Windows-specific ERP desktop automation cannot be mirrored natively if vendor lacks Linux client/API: deliver approved portable scheduling/import preparation, supported vendor API or Windows bridge as applicable, explicitly mark remote Windows dependency; no fake native SoftOne runtime. MotionDesk reuse existing cinematic owner where appropriate. Apply same universal Linux admission to any recovered active product, no archive reactivation.
- acceptance: Exact source and vendor/platform evidence, owner-approved product-specific Linux capability and acceptance matrix; if unlocated or vendor-restricted, explicit blocked state, not silent exemption or completion. No new product without owner approval.
- disposition: new_cross_platform_requirement
- evidence: LINUX-COMPATIBILITY.md
- state: draft_blocked_by_R4_1
- implemented: false
- certified: false
- sourceAbsenceProven: false
- dependsOn: ["R45-GOV-01","R45-GOV-04"]
- platformAcceptance: Windows x64 and Linux x64 where portable or native equivalent; OS-specific exceptions require explicit evidence and documented capability, no silent omission. Linux admission and actual test matrix before release.
- nativeCoexistenceAcceptance: Applicable overlapping native/GS/third-party features use the existing owner, exclusive scope, supported capability evidence, explicit choice, fail-closed handoff and real regression/resource verification per NATIVE-OS-COEXISTENCE.md. Non-applicable requires reason; no duplicate implementation.

## 9. Οι 22 web candidates και τα τέσσερα retired aliases
- WRI-01: OPS-02, OPS-03, GW-01 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-02: OPS-01, OPS-04, OPS-02, OPS-03 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-03: GW-01, GW-02 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-04: GW-03 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-05: GW-01 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-06: R45-MED-05, OPS-03, OPS-04 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-07: UX-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-08: UX-04, UX-06, KOM-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-09: KOM-01, KOM-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-10: KOM-01, KOM-03, CORE-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-11: NEWS-01, NEWS-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-12: NEWS-03 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-13: CHR-01, CHR-02, HEL-01 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-14: CHR-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-15: CHR-01, NEWS-01, ENF-02 — EXISTING_BASELINE_DELTA_ONLY, admitted=false, certified=false.
- WRI-16: HEL-01, HEL-03, ENF-03, KOM-02 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-17: ENF-03, KOM-01 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-18: HEL-01, HEL-03 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-19: PGK-01, R45-LIT-01, R45-LIT-04 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-20: PGK-02, HEL-03 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-21: CORE-04, CORE-05, R45-UI-04 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- WRI-22: CORE-02, CORE-05, KOM-03, UX-03 — CONDITIONAL_RECONCILIATION_REQUIRED, admitted=false, certified=false.
- Retired R45-UI-02: Retire standalone proposal: existing shared timer and reduced-motion behavior; any missing shared motion parity belongs to R4.1.; No R4.5 credit; reference existing motion owner and R4.1 criteria..
- Retired R45-OPS-05: Retire separate monitor/profile owner; optional remaining spatial simulation lives in OPS-01.; No independent task or duplicate implementation..
- Retired R45-NEWS-04: Retire generic weather/civic briefing; only differentiated composition of existing feeds in NEWS-02 if verified missing.; No second feed owner or duplicate briefing engine..
- Retired R45-HEL-01: No independent philology lab or duplicate morphology/glossary owner; only benchmarked production assistance under LIT-02.; No separate task or count..

## 10. Interactive Live Wallpapers — ακριβές αρχικό μητρώο

```json
{
  "id": "R41-ILW",
  "date": "2026-12-21",
  "owner": "CHATGPT",
  "repository": "gs-applabs/Opsis",
  "workstream": "CINEMATIC",
  "legacyPackage": "GS2-O11",
  "status": "partial-source; hybrid WebM / real-time layers and scene production planned",
  "authority": "Owner explicit request: mouse-reactive live wallpapers in real core; upgrade existing implementation and add production to roadmap.",
  "source": {
    "branch": "roadmap/r41-5-spectrum-brand",
    "commit": "a079a392b29d6b064e4bc969fa0a76f420592319",
    "existingModes": 30,
    "scope": "Existing native 33 ms per-monitor pointer pump to trusted built-in Studio renderer; bounded smoothed screen-space optical displacement, strength Off/Gentle/Standard/Strong. No new capture timer or external frame data.",
    "certification": "pending native/shader/physical checks",
    "latest": {
      "commit": "141d4d325e4c6d73be6379cf810cd8e70926179d",
      "scope": "Independent procedural layer depth in existing Canyon, Snowfall and Fireflies, local wake/breeze/attraction; diagnostic renderer status and corrected test-only VM setup.",
      "previousEvidence": {
        "run": 50761052879,
        "windows2022": "build+Node+publish passed; fixed-time pixel comparison failed",
        "windows2025": "build+Node+publish passed; fixed-time pixel comparison failed"
      },
      "certification": "pending",
      "newHistoricalCredit": 0
    }
  },
  "packages": [
    {
      "id": "ILW-01",
      "title": "Shared pointer routing and bounded Studio response",
      "state": "partial-source; previous Node and .NET build PASS; pixel gate FAIL, revised diagnostics pending",
      "acceptance": "Real mouse movement on correct monitor changes shader; no duplicate hooks; native/JS pause and neutral reset; no pointer data sent to third-party frame."
    },
    {
      "id": "ILW-02",
      "title": "Layer-specific 2.5D and true 3D interaction",
      "state": "partial-source; three existing procedural 2.5D scenes upgraded, full 3D pending",
      "acceptance": "Independent foreground/midground/background depth, camera bounds and occlusion, correct mouse translation and perspective; no whole-image-only claim."
    },
    {
      "id": "ILW-03",
      "title": "Scene-local reactive effects and controls",
      "state": "partial-source; bounded river phase, foliage response and firefly attraction in existing shaders; physical simulation and controls pending",
      "acceptance": "Pointer-driven wakes/ripples, light/refraction, particles/flocking, foliage and weather; optional click/drag where safe without consuming desktop clicks; Off, movement only, sensitivity, damping and scene-specific settings, localized and accessible."
    },
    {
      "id": "ILW-04",
      "title": "Interactive wallpaper production batch",
      "state": "partial-source: ILW-04B final diagnostic PASS; ILW-04C full-resolution Tide candidates in CI; 0/24 final packages",
      "targetCount": 24,
      "groups": [
        {
          "id": "NATURE",
          "count": 4,
          "scenes": [
            "Firefly Grove — firefly flock follows/avoids cursor",
            "Cinder Pines — layer-specific forest depth and foliage sway",
            "Red Canyon — depth-separated cliffs and responsive river",
            "Alpine Meadow — grass, petals and butterfly movement"
          ]
        },
        {
          "id": "WATER",
          "count": 4,
          "scenes": [
            "Rain on Glass — droplets deflect around cursor",
            "Moonlit Lagoon — local wake and ripple field",
            "Koi Pond — reactive fish steering and water rings",
            "Ocean Shore — shoreline foam and local wave disturbance"
          ]
        },
        {
          "id": "SPACE",
          "count": 4,
          "scenes": [
            "Nebula Drift — local dust flow and layered starfield",
            "Gravity Lens — bounded optical bending",
            "Saturn Observatory — camera orbit with separate rings and planet",
            "Meteor Night — pointer-directed dust trails"
          ]
        },
        {
          "id": "GLASS",
          "count": 4,
          "scenes": [
            "Spectrum Refraction — live light bending across prisms",
            "Liquid Crystal — local shader deformation",
            "Aurora Ribbon — pointer-driven flow",
            "Opal Particles — local attraction/repulsion"
          ]
        },
        {
          "id": "URBAN",
          "count": 4,
          "scenes": [
            "Rainy Neon City — foreground droplets and background parallax",
            "Cyber Alley — independent depth planes and sign lighting",
            "Digital Grid — local magnetic distortion",
            "Night Skyline — layer-separated roofs and light beams"
          ]
        },
        {
          "id": "SEASONAL",
          "count": 4,
          "scenes": [
            "Autumn Forest — responsive leaves",
            "Winter Snow — snow displacement and accumulation visuals",
            "Spring Garden — petals and insects",
            "Summer Coast — responsive sand and water lighting"
          ]
        }
      ],
      "acceptance": "Each scene original/reviewed art, actual interactive renderer assets and manifest, motion independently observable at fixed time, static poster and fallback, no reused MP4 labeled interactive; reconcile existing gallery IDs and upgrade overlapping concepts rather than duplicate. Hybrid WebM layers where artistically useful, live procedural layers and static fallback; scene-local actual pointer response."
    },
    {
      "id": "ILW-05",
      "title": "Gallery, packaging and production integration",
      "state": "planned",
      "acceptance": "Dedicated Interactive category/filter and badges, genuine live preview, 2560×1440 and 3840×2160 adaptive rendering, offline source + asset hash/provenance, installer integration and restore/uninstall. Extend existing package manifest for local WebM/depth/overlay layer descriptors and verified decoder support; enforce provenance and resource budget without duplicate package owner."
    },
    {
      "id": "ILW-06",
      "title": "Exact runtime and physical acceptance",
      "state": "planned",
      "acceptance": "Mouse motion, monitor crossing, negative coordinates, mixed DPI, desktop icons, focused applications, remote/local privacy, pause/fullscreen/battery/Reduced Motion, shader/GPU fallback, 30/60 FPS target per profile, 2K/4K capture, CPU/GPU/VRAM/thermal budgets, no extra polling when disabled, physical AMD and Windows VM, actual installer update."
    }
  ],
  "certificationCreditAdded": 0,
  "productionRelease": false,
  "notes": "24 initial authored scene targets is a planning choice, not a delivered count or new historical denominator. Preserve existing legacy criterion counts and original ownership; not a new independent renderer/workstream.",
  "architecture": {
    "approved": "2026-12-21",
    "decision": "Hybrid interactive scene packages, not standalone video. WebM is an optional or required layer according to authored scene; real-time procedural-only scenes are allowed when video adds no benefit.",
    "layers": [
      {
        "format": "WebM (VP9 or AV1 subject to actual Windows/WebView2 decoding acceptance)",
        "use": "Looping motion background or independently composited scene layer; alpha only if verified on supported runtime. No baked mouse effects advertised as live."
      },
      {
        "format": "HTML5 / JavaScript / GLSL / WebGL",
        "use": "Live input, depth planes, lighting, particles, material displacement and dynamic composition."
      },
      {
        "format": "Cinematic Engine / reviewed 3D assets",
        "use": "Complex geometry and physically plausible effects using existing owners; no duplicate renderer."
      },
      {
        "format": "WebP / PNG",
        "use": "Exact authored static poster and reduced-motion fallback."
      }
    ],
    "packageContract": {
      "offline": true,
      "manifest": "Reuse opsis-wallpaper.json and existing WallpaperPackages owner; extend schema compatibly only where needed.",
      "required": [
        "stable existing scene ID or unique new ID",
        "per-scene input capability and strength",
        "local relative paths and SHA-256 for admitted assets",
        "layer ordering, depth and fit",
        "resolution / FPS profile and graceful degradation",
        "poster and pause/reduced-motion policy",
        "source/licence record and actual runtime evidence"
      ],
      "prohibitions": [
        "No network requirement or arbitrary remote script",
        "No duplicate scene ID or renderer",
        "No standalone MP4/WebM classified as interactive",
        "No mandatory AV1 or alpha until measured decoder support"
      ]
    },
    "production": {
      "target": "24 existing planned scene targets; upgrade overlaps, not 24 additional duplicates",
      "resolution": [
        "2560x1440",
        "3840x2160"
      ],
      "fpsTargets": [
        30,
        60
      ],
      "renderBudget": "Existing adaptive quality, decoded texture and GPU/VRAM budgets; suspend video decode and pointer effects when paused, reduced motion or disabled as appropriate.",
      "videoAdmission": "Validate exact codec, dimensions, duration/loop continuity, decode errors, layer alignment and static fallback; verify real-time interaction at fixed video and animation timestamps."
    }
  },
  "archaeology20261221": {
    "status": "targeted source reconciliation; full historical semantic review remains open",
    "scope": "Four historical documents; nine successful follow-up tree inspections, prior candidate/main/handoff and active branch ancestry audits; no exhaustive all-file semantic claim",
    "historicalSources": [
      {
        "path": "docs/ENGINE_ROADMAP.md",
        "ref": "3b59a2dd7baa49aa7e5ad3a9a9f70ea1a194445e",
        "reference": "Sucrose (ideas only, no GPL code) "
      },
      {
        "path": "docs/WALLPAPER_API.md",
        "ref": "3b59a2dd7baa49aa7e5ad3a9a9f70ea1a194445e",
        "reference": "local page v1 pointer/audio/props API"
      },
      {
        "path": "MOTIONDESK_MASTER_PROPOSALS_AND_ROADMAP.md",
        "ref": "3b59a2dd7baa49aa7e5ad3a9a9f70ea1a194445e",
        "reference": "Lively / Wallpaper Engine"
      },
      {
        "path": "ROADMAP-100-EL.md",
        "ref": "6f318ddd236e61659e25c85bdfc408225a2bab78",
        "reference": "historical master plan"
      }
    ],
    "verifiedCurrentOwners": [
      "WallpaperWindow",
      "WallpaperManifest",
      "WallpaperPackages",
      "WallpaperGalleryCatalog",
      "AppActivity",
      "AppSettings",
      "WebView2Support",
      "OtherAudioDetector",
      "MediaSource",
      "existing Studio renderer"
    ],
    "retired": [
      {
        "component": "ProcessFreezer",
        "decision": "do not restore",
        "evidence": "8d4c1f935e60fb9a68a7ab9ff71baa459a432cb0",
        "reason": "Intentional removal in 3.0.1.3646: shared WebView2 process suspension can freeze OPSIS and Explorer; retain JS pause and hidden WebView2 TrySuspendAsync; old preference compatibility only"
      }
    ],
    "open": [
      {
        "component": "ApplicationWallpaper",
        "evidence": "Historical source at 3b59a2dd7baa49aa7e5ad3a9a9f70ea1a194445e, current file absent",
        "decision": "Audit removal and security/ownership before any restoration; separate from current HTML/WebM scene scope"
      }
    ],
    "candidate": {
      "implementation": "715e26cdfb89c924b8d999e0c22a08a129d8ed49",
      "doc": "b91981baf552ec6ad7499b4104cf38948f75a4b1",
      "branch": "roadmap/r41-5-spectrum-brand",
      "changes": "Reset frame/source subscriptions; coalesced generation-aware existing host calls; block delayed paused data and stale props; resend first pointer sample; restored current author API doc; no duplicate timer or renderer",
      "priorRendererEvidence": {
        "commit": "141d4d325e4c6d73be6379cf810cd8e70926179d",
        "run": 50767993404,
        "windows2022": "PASS",
        "windows2025": "PASS",
        "scope": "published WebView2 fixed-time synthetic pointer pixels, not physical hardware"
      },
      "currentRun": 50778710509,
      "acceptance": "pending exact final CI and physical native acceptance"
    },
    "productionCount": 0,
    "certificationCreditAdded": 0
  },
  "signatureMouseResponse": {
    "state": "published WebView2 CI PASS on both Windows runners; physical acceptance pending",
    "existingSceneId": "opsis-glass-signature",
    "sourceCommit": "b2c1a6d6adc493e4fb87f342f649bac5a47bc6cb",
    "head": "7d777a7b2c0f5267770c5b2f18f0fc1595b883a1",
    "branch": "roadmap/r41-5-spectrum-brand",
    "changes": [
      "Reuse existing local v1 pointer subscription and animation loop",
      "Masked cursor-following light and bounded peripheral ribbon/floor refraction in existing WebGL and Canvas2D backends",
      "Per-scene bilingual strength slider 0..1, default 0.65; disable/reduced-motion/pause retire subscription",
      "Retain original approved scene, reflection mask, posters, emblem and CSP"
    ],
    "assetBlobs": {
      "scene": "8c527918611a5df7a5506b7b10ad9c740e119dbe",
      "mask": "62b84c49241d2c16a1b1a72b2ddb7ed7212cfefd",
      "posterPng": "a9e3a5706b96e408a714671a07e9a10d612e6211",
      "posterWebp": "73392080c22683f1d2a87dcea1870b9b23573594"
    },
    "priorApiEvidence": {
      "run": 50779179861,
      "windows2022": "PASS",
      "windows2025": "PASS"
    },
    "currentRun": 50783268750,
    "validation": "Actual published child-frame fixed-time WebGL and Canvas2D pixel comparisons; synthetic parent messages; compare zero strength with neutral; verify subscription retirement; no physical acceptance yet",
    "productionCountAdded": 0,
    "limitations": "Existing scene enhancement only, not a new WebM hybrid package; 24 planned production targets unchanged; no new certification credit.",
    "validationRun": {
      "run": 50783268750,
      "windows2022": "PASS",
      "windows2025": "PASS",
      "warningsPerBuild": 26,
      "errors": 0
    }
  },
  "tideHybridTexture": {
    "state": "implemented; final ILW-04B diagnostic WebView2 CI PASS; full-resolution candidate CI started",
    "existingMode": "Studio Tide",
    "productionTarget": "Moonlit Lagoon — reuse existing Moonlit Tide, no duplicate",
    "branch": "roadmap/r41-5-spectrum-brand",
    "sourceCommit": "aefced421aca925058ff09964f2341b2e8b84f12",
    "authoringCommit": "69c63a70fa5591a71e460c8fb57860be58438513",
    "head": "18c2dde96e2d07bd0c86a654b342ba3d125b9e79",
    "changes": "Optional fixed local silent VP9/WebM water layer, reuse existing video recovery/media elements and existing Tide WebGL texture slot, live localized pointer ripples, preserve procedural fallback, unload on reduced motion/low power/pause/mode change; bound failed decoder reset.",
    "runtimeEvidence": {
      "run": 50789128859,
      "windows2022": "PASS",
      "windows2025": "PASS",
      "scope": "diagnostic locally recorded WebM, actual WebView2 decode and texture comparison, fixed-time pointer comparison, reduced-motion decoder release, procedural fallback; not approved art or physical GPU"
    },
    "authoring": {
      "path": "tools/wallpaper/render-tide-motion.py",
      "profileTest": {
        "width": 640,
        "height": 360,
        "frames": 60,
        "fps": 30,
        "seconds": 2,
        "codec": "vp9",
        "audio": false,
        "bytes": 38231,
        "sha256": "924e2fb4c9bed914500834a784ff618178976c28cd38f13bd4cea07a2b1a891a"
      },
      "profiles2k4k": "Full-resolution render and independently probed candidate staging automated; results pending"
    },
    "productionCountAdded": 0,
    "limitations": "No approved binary texture, no finished new hybrid scene package, no actual 2K/4K GPU performance or installer acceptance.",
    "finalDiagnosticEvidence": {
      "run": 50789853275,
      "windows2022": "PASS",
      "windows2025": "PASS"
    },
    "productionCandidate": {
      "commit": "17ba2f52d7d4da2116c62f5b41594e341452b1e6",
      "run": 50793731714,
      "regressionRun": 50793731578,
      "profiles": [
        "2k",
        "4k"
      ],
      "state": "queued/in progress at observation; no PASS asserted",
      "acceptance": "Independent FFprobe/stream/hash checks; same bytes published into a CI-only checkout; Windows 2022 and 2025 actual WebView2 candidate decode, dimensions, pointer frame differences, neutral fallback and decoder release. Visual quality, physical GPU and installer separate."
    }
  }
}
```

## 11. Πλήρεις ενσωματωμένες κανονιστικές προδιαγραφές

Τα ακόλουθα έγγραφα παρατίθενται αυτούσια. Υπερισχύει η ενεργή αρχή R5.0, όχι παλιές ιστορικές αναφορές σε inactive draft. Τα links προς παραρτήματα βρίσκονται στον ίδιο φάκελο του GitHub. Το πλήρες JSON με παλαιά evidence και αρχικές εγγραφές είναι [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json). Οι συμπληρωματικές πηγές επισκευής, R7, branch sync και conversation registry παραμένουν στα αρχικά paths του R4.1 και στον ενεργό TASKS.json.

---

## ΠΑΡΑΡΤΗΜΑ — MASTER-ROADMAP.md

# GS APP LABS — MASTER ROADMAP 5.0
SOLE ACTIVE MASTER — UNIFIED R4.1 + R4.5 + R5.0 — 2026-12-21 — Premium, local-first, professional applications

## P0 — old World Literature repo retirement (HOLD)
**OWNER HOLD — 2026-12-21:** Owner is using another computer; defer local backup and deletion until the owner explicitly resumes. Keep both repositories unchanged; public remains the sole development owner. R5 active development proceeds for unrelated work; this hold does not waive backup, retirement or release acceptance gates. Do not delete either repository while HOLD remains.

Owner expressly requests deletion of PRIVATE gs-applabs/Pagkosmia-Logotechnia ID 1473506651, retaining PUBLIC gs-applabs/Pagkosmia-Logotechnia-App ID 1476362580. Both identities verified. Old repo is recovery-only, never a development lane. Before deletion: authenticated mirror of all refs, LFS, release assets, rights metadata and issue/PR exports; verify archive hashes and restore; compare old/new exact trees and unique histories including 45 assets cited in R4.1; migrate lawful missing material to public or private offline vault as appropriate, verify current workflows and release URLs, delete only old repo. 2026-12-21 final tip audit: [PGK migration audit](PGK-MIGRATION-AUDIT-20261221.md). 828/833 old main blobs match public main exactly; four translation variants are preserved exactly on public archive/migration branches. All 11 old and 13 public branch-tip trees examined, seven distinct unmatched historical blobs (six paths) remain, plus 45 release assets / 3,939,235,657 bytes not verified preserved. Connector does not expose repository deletion or binary release transfer; P0 blocked until preservation/explicit disposition of residuals and verified backup. No deletion performed. Never delete public repository or expose restricted material. Recheck public accessibility after deletion.

## Authority — owner approved unified development standard (2026-12-21)
R5.0 is the sole active master and dispatch registry, not a claim that applications are completed. R4.1 and R4.5 cease to be independent execution queues. [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) preserves 103/103 original workstream records, 100 open/unverified execution obligations and three historical read-only entries, all 104 original package records and 312 criteria (303 active), all 20 reader requirements and 38 app-specific gates. The 100 are mapped to coordination parents among the 71 existing R5/R4.5 packages, not declared semantically equivalent or added as duplicate independent implementations. Exact source owners, original scopes, dependencies, approved exclusions, old evidence, single development lane and delegated translation boundaries stay intact. The original source is pinned at [95c9908](https://github.com/gs-applabs/gs-applabs/blob/95c990829e42e2f836c5c1bf50a9295c30903653/docs/roadmap/R4.1/TASKS.json) with blob 8e581182e70b55f20966bda04b8285231012c212; preserve full evidence, all supplemental ledgers and exact per-app acceptance. R5 contains 109 original R5/R4.5 requirement records plus the separately tracked R4.1 obligations; no blended completion percentage.
R4.1 residual work is prioritized within each canonical R5 owner. New functionality follows Source First, Content First and actual platform/rights/feasibility gates. Closure of all R4.1 work is no longer a prerequisite to R5 governance activation; closure remains mandatory for each affected final product. No automatic product merge, publication, deletion, paid dependency, system-wide keyboard hooks, release, or certification. PGK legacy deletion HOLD persists. Existing R4.1 keyboard compatibility and branch synchronization rules govern all new work. Existing source/acceptance unknown stays unknown.
Prior published versions and source reconciliation evidence remain recorded in the predecessor ledger; consult the immutable full snapshot, not historical PASS alone.

## Mandatory Content First — owner amendment 2026-12-21
[Content-first admission and production contract](CONTENT-FIRST.md) governs all 71 coordination packages, 109 R5/R4.5 requirement records and all applicable R4.1 carry-forward obligations. Before coding a new content-dependent feature, prove baseline delta, complete scoped membership, actual obtainable sources, applicable rights for intended distribution, and measured production feasibility. Complete and install the admitted content before final acceptance; user-owned data workflows instead require real supported end-to-end workloads. No empty shell, demo catalogue, synthetic production data, unsupported free API, rights assumptions or fabricated certification. Keep all existing quantitative obligations conditional on real coverage; if infeasible, defer with evidence and seek owner approval for scope changes. Historical encyclopedia, universal archaeological coverage, unsupported 3D historical reconstructions and audiobooks are not admitted merely as ideas. GearWin owner approved preserving the exact existing photorealistic motherboard asset and implementing the new scan information arrangement only; no new motherboard model or renderer. [Hardware and Music Integration](HARDWARE-MUSIC-INTEGRATION.md) governs GW-01 and shared Media Suite/Spectrum visualizers. Preserve all original requirements, existing R4.1 work and current owner HOLD on legacy PGK deletion. No artificial increase in independent implementation packages. Development governance is active; release remains unauthorized. Official candidate source policies reviewed; actual source acquisition, item-level clearance, completeness, throughput and install acceptance remain unverified.

## Unified R5.0 execution registry
[Single TASKS.json](TASKS.json) is normative for unified R5 execution. All 65 R4.5 records were marked unimplemented/uncertified in the source ledger; that is planning state, not proof that each feature is absent from current source. All 65 have been imported verbatim as originalRecord with IDs, scopes, acceptance, dependencies, priority, evidence and repository ownership. 38 records are mapped into existing R5 packages with distinct acceptance; 27 remain standalone. Combined with 44 original R5 packages, this gives 71 coordination packages and 109 traceable R5/R4.5 requirement records; four retired aliases remain non-executable. No duplicate implementation or double certification credit. Final baseline audit may close already-covered requirements with evidence or narrow overlapping work to real residuals. Native Linux, free-source production/editorial priority and native coexistence contracts remain mandatory: [Production and sources](https://github.com/gs-applabs/gs-applabs/blob/roadmap/r4.5-draft/docs/roadmap/R4.5/PRODUCTION-AND-SOURCES.md), [Linux compatibility](https://github.com/gs-applabs/gs-applabs/blob/roadmap/r4.5-draft/docs/roadmap/R4.5/LINUX-COMPATIBILITY.md), [Native OS coexistence](https://github.com/gs-applabs/gs-applabs/blob/roadmap/r4.5-draft/docs/roadmap/R4.5/NATIVE-OS-COEXISTENCE.md). R4.1 obligations are integrated through the exact carry-forward crosswalk; separate acceptance, no separate dispatch queue. Cross-repository workstream mappings coordinate work, never transfer source ownership or remove a gate.

## Mandatory source-first reconciliation — owner amendment
[Source First Reconciliation](SOURCE-FIRST-RECONCILIATION.md) is mandatory before every proposal is admitted to development. Enumerate refs/SHAs, all unique relevant Markdown, PRs, source/tests/assets/dependencies and original roadmap obligations; do not infer missing functionality from paths. Preserve existing DeskZones/Workspace Profiles, AquaSnap, Sucrose, Lively and Wallpaper Engine design references and prior Poly Haven catalogue. Only verified residual deltas, no second engines. [Spectrum exact-ref source inventory](SPECTRUM-SOURCE-INVENTORY.json): 163/163 branch-tip trees retrieved, 278 distinct Markdown blobs and 91 distinct targeted source blobs identified; semantic review remains partial (117/278 unique Markdown retrieval records; see Source First III findings and exact catalogue path checks). Preserve existing Equinox/WinDynamicDesktop/PecoFence/Rainbow/FluentFlyout references, native widget designer and current asset ownership; no revived excluded content. Preserve newer 3800 profile/tiling safeguards, no global keyboard hooks/registrations or retired WebView2 process-tree freeze reintroduction. Owner approves incorporating 22 web research candidates under active R5; none are admitted for implementation without verified delta and Content First gates.

## Web integration research — conditional candidates
[Web Integration Research](WEB-INTEGRATION-RESEARCH.md) records 22 source-checked candidate investigations across all applications, with existing default-head evidence, rights/cost gates and production deliverables. These are mapped to existing workstreams, not 22 new packages or approved dependencies. Extend existing Pleiades, WinGet, LibreHardwareMonitor and shared visualizers only where verified gaps remain. No candidate-specific implementation admission before complete scope, exact branch audit and real feasibility tests; no automatic release authorization.

## Carry-forward matrix
| Owner | R4.1 residual / underway | R4.5 inherited families |
|---|---|---|
| OPSIS.UI-public | exact 0.7.0 producer/consumer WPF pin, native composition, cinematic production/physical | density, authoring, inspector, Linux adapter |
| OPSIS Spectrum | Start/Explorer fallback, theme transactions, Rainmeter/Windhawk, widget/renderer, weather/gallery, branding | workspace simulation, virtual collections, 24 new scenes, theme variants, focus dashboards, Linux |
| GearWin | reconcile 7.1.1 bulk GPU/selective refresh into 7.5; health score, circular updater, SDIO, storage/gaming/recovery; endurance/UWP | explainable trends, maintenance DAG, benchmark, treemap, migration, Linux |
| Media Suite | 3.1.1 updater fixes already shipped; host composition, coexistence, Help/localization, DPI/audio/print, codecs | incremental library, endpoint calibration, timeline, photo recipes, 20 creative assets, Linux |
| Kombos | gateway permissions/fallback, local provider, budget, native UI/repair | typed DAG, local cited retrieval, provider evaluation, 15 templates, Linux |
| News Crawler | existing RSS/archive/finance; ticker/widget, gateway, provider backoff/dedup | story evolution, editorial workspace, comparative finance, Linux |
| Chronikologio | existing atlas/calendar/ICS/GEDCOM, native host and rights | evidence graph, 12 journeys, six heritage collections, offline exhibitions, Linux |
| ENFIA Pro | 3.2.0 shipped; historical E9, lawful area/value data, official rules, hosting/legal approval | multi-year variance, scenarios, property evidence, consistency, Linux |
| HELLENIKA | source-led translation/summary/editorial work, stable IDs, offline corpus, UI, rights | corpus expansion, difficult readings, courses after content, LIT pipeline, Linux |
| World Literature | old repo removal HOLD, guarded R260/R376 replay, source IDs, actual public corpus, rights/illustrations/philology | public-domain collections, annotated editions, comparative analysis, discussion packs, LIT pipeline, Linux |
| Web / governance | real release manifests/screenshots, distribution, audit, repair/security | walkthroughs, discovery, support, preferences, quality trends, feasibility, Linux |

## R5 new packages (conditional deltas, no duplicate implementation)
Each numbered package requires exact baseline proof, functional software, localization/accessibility, failure/offline paths, test evidence and acceptance. Use free/local and rights-compatible dependencies where feasible; optional external services require consent, credentials and costs. Preserve approved art, data, branding, ABI, R7 intro and per-app scope.

### Shared platform / OPSIS.UI — 6
CORE-01 shared command IDs/searchable actions and foreground/in-window shortcut configuration only; one command owner per app, no global keyboard hooks/remapping/probes; test focus and Windows/Microsoft 365 compatibility.
CORE-02 typed local automation/events with capability/consent boundary; test replay/dedup and unauthorized denial, no arbitrary privileged shell.
CORE-03 optional encrypted portable incremental backup with migration preview, checksums, restore dry-run; test cross-version restore and corruption, reuse existing backup/repair owners.
CORE-04 adaptive beginner/pro layouts, docking/saved panels, semantic tokens, accessible status; real 100–200% DPI, narrow/wide and reduced motion/contrast tests.
CORE-05 performance lab: measured cold/warm startup, idle CPU/GPU, memory/handles, large-data workflows and reproducible baseline; no invented metrics.
CORE-06 distribution: existing updater/repair plus build provenance, SBOM, signed manifest verification, opt-in staged channels/rollback, offline packs; reject tampered/wrong channel, preserve profile, one progress window. Signing requires keys.

### OPSIS Spectrum — 4
OPS-01 desktop choreography with editable rules/transition previews, per-monitor mapping and reversible journal; unplug/mixed-DPI tests.
OPS-02 Living Earth weather/season/daylight scenes, Greek and European capitals, realistic vegetation/cloud/water with deterministic seeds and fallback; real 2K/4K assets and playback, pause under load.
OPS-03 Scene Director: existing renderer with keyframe curves/camera/layers/materials, proxy and hardware budgets; real authored/exported scene and installed playback.
OPS-04 DeskZones + existing Workspace Profiles evolution: verified remaining FancyZones/Workspaces gaps, application layouts, per-context dashboard and change rehearsal; consented apply/rollback, native ownership and resource budget. No separate Workspace Studio engine.

### GearWin — 4
GW-01 Explainable system health: weighted observable metrics, show missing sensors/confidence and recommendations, no fake 100% score; known-good/bad/unknown fixtures. Owner-approved original motherboard + new scan detail/checklist layout, existing scan and lifecycle preserved.
GW-02 Diagnostic recorder: time-correlated telemetry and incident replay, process/resource attribution without unsupported causality; bounded recording, actual fixture.
GW-03 Safe maintenance planner: dependency/risk preview, update/SDIO per-device evidence, rollback journal, circular update control, no automatic privileged install; real sandbox/device gates.
GW-04 Gaming and Storage command center: game/library compatibility, selective profiles, storage map, large-file review, before/after reproducible benchmarks; no unsafe deletion or unverifiable FPS promises.

### OPSIS Media Suite — 10 (mandatory owner amendment)
[Ultimate UX Redesign: UX-01–UX-10](MEDIA-SUITE-ULTIMATE-UX.md) is normative. Includes verified baseline of 144 feature destinations plus discovery, unified navigation, Music, Enhancer, Video/Subtitles, Photo, Converter, search/favorites, Modern/Classic/Compact, visual acceptance and consolidated final certification. Maintain 20 skins, 20 languages, OPSIS.UI 0.7.0, Signature Glass, R7 intro and actual official branding. No loss of function or settings. Integrates R45-MED-01..05/LNX-07 without duplicate engines.

### Kombos — 3
KOM-01 local workflow studio with typed input/output, versioned templates, checkpoint resume and explicit write approval; real replay and cost cap.
KOM-02 research workspace over existing R45 local retrieval: citation verification, evidence notebook, export and purge; offline corpus fixture.
KOM-03 provider control plane: per-task routing rules, local-first capability negotiation and eval dashboards with real recorded results; no paid service needed for baseline, no fabricated scores.

### News Crawler — 3
NEWS-01 event dossier: cross-source timeline, correction/version differences, provenance and source independence indicators; evaluate real lawful feed fixtures, no fabricated article content.
NEWS-02 research dashboards: saved entities, alerts with duplicate suppression, explainable relevance, export briefings with links; offline/online failover and source freshness.
NEWS-03 market workbench: watchlists, normalized history, comparative overlays and economic events; timestamp, currency, delayed/stale labeling and actual provider limits. No invented live quotes or paid-feed claims.

### Χρονικολόγιο — 3
CHR-01 interactive historical atlas with time slider and source-backed event/person/place relations; real historical sources, uncertainty and conflicting dates.
CHR-02 heritage exhibition builder: thematic timelines, images, biographies, narrative trails, offline packs with rights; complete exhibitions, not samples.
CHR-03 family history research notebook: evidence links, duplicate/relationship review, GEDCOM round-trip, calendar/DST verification; privacy-first local storage.

### ENFIA Pro — 3
ENF-01 property change diff and explainable tax reconciliation with per-rule source/year, amounts and uncertainties; official forms and verified assessments, no invented rules.
ENF-02 property scenario workspace: E9 variations, non-destructive comparison, map/geometry where lawfully available, audit trail; no filing actions or authoritative property boundaries inferred.
ENF-03 accounting portfolio: bulk Excel import review, duplicate/missing-field checks, historical comparisons, evidence pack export and encrypted client separation; fixture and access/privacy tests. Legal acceptance separate.

### HELLENIKA — 3
HEL-01 critical-edition workspace: compare lawful witnesses/editions, link uncertain readings, Greek/English alignment and citations; actual source evidence, no duplicate glossary/morphology.
HEL-02 corpus production: reuse R45 LIT vault, incremental dedup/hash, resumable translations and independent editorial sampling; complete source-led corpus before ancillary enhancements. Human scholarly review separate.
HEL-03 professional reader exports: study editions with notes/citations, glossary and aligned text, PDF/EPUB only where supported/rights-cleared; actual rendered output and stable references.

### Παγκόσμια Λογοτεχνία — 3
PGK-01 complete rights-cleared editions with aligned source/translation, independent philological review, variant notes and per-work provenance; no counting drafts as approved translations.
PGK-02 publishing studio: original covers/back covers/illustrations consistent with approved style, typography, proof and reproducible print/digital exports; real assets, rights and actual export.
PGK-03 literary research and learning: cross-work evidence, themes, movements, reading journals, notes and annotated comparisons; actual cited excerpts and privacy-safe local storage; content first.

### Website / distribution — 2
WEB-01 product studio: actual interactive walkthroughs, screen/video evidence, verified release downloads per OS, accessibility/mobile, versioned changelogs.
WEB-02 transparent trust center: release manifest/hash, OS capability matrix, measured quality/status, known limitations, support guides and diagnostics redaction; no fabricated availability/certification.

## Execution and certification
71 unified planning workstreams (44 original R5 + 27 standalone inherited; 38 other R4.5 requirements mapped to existing R5 packages). All 109 requirement records are traceable in TASKS.json. All conditional on exact-tree reconciliation; UX amendment mandatory. Preserve 65 inherited R4.5 IDs and all R4.1 obligations. P0 shared safety, exact source reconciliation and existing residuals first; old-repo removal stays HOLD without blocking unrelated work; shared foundations first; corpus translation/philology remains first content priority; product lanes complete one at a time (GearWin, Media, Chronikologio, others based on blockers, Spectrum last). Code/visuals first, consolidated final certification per app with long tests parallel where feasible, refresh evidence on changed SHA. All native Linux goals remain, portable cores plus OS adapters, no Wine requirement; claim only verified distributions and features.
Acceptance dimensions separately counted: functional implementation, UX, accessibility/localization, performance, security, installer/repair/rollback, actual platform/host integration, content/rights/physical/legal where applicable. 100% required applicable criteria with exact evidence before completion; unassessed/blocked never PASS; no average of unrelated percentages or inferred completion from branch counts. Report numerators/denominators and gate status. No release without authority.

## Current exact GearWin evidence (owner-approved hardware presentation)
[Run 50789560870](https://github.com/gs-applabs/GearWin/actions/runs/50789560870): new scoped scan tests 8/8 PASS and original asset hash PASS; desktop suite 3002/3011 PASS, nine failures (Bloatware routing/protection, clipping, updater layout, localization); migration 117/117 PASS. Overall CI FAIL, native screenshot/physical acceptance pending; do not merge/release on these results. Reconcile later R4.1 candidate 3bb7ef3; no overlap of changed source paths observed against the feature branch, but rerun exact integrated candidate. [Carry-forward](R41-CARRY-FORWARD.json) records blockers. This is not a full GW-01 or GearWin certification.


---

## ΠΑΡΑΡΤΗΜΑ — CONTENT-FIRST.md

# ROADMAP 5.0 — Content-first admission and production contract

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

Owner amendment, 2026-12-21. Mandatory across every application and all 109 requirement records / 71 existing workstreams. No new workstream count, no separate engine, no activation of R5 or waiver of R4.1. Prioritize actual complete useful products, not empty shells. The PGK repository deletion remains on owner HOLD.

## Admission rules (R45-GOV-04 and R45-GOV-01)
A feature is admitted only after (A) exact current source/branch inventory and no-duplication proof, (B) defined complete content or functional workload scope, (C) obtainable sources, pinned bytes or supported provider, rights and distribution territory/use review including derivative and commercial rights, (D) actual ingestion/render/playback/compute feasibility using approved free/local resources and measured storage/throughput/cost, (E) production completion of the admitted scope, (F) actual installed product, evidence and independent final acceptance. B–D precede feature coding beyond narrowly scoped feasibility; E/F precede release. Never infer license from public access, metadata from media, US public domain from worldwide status, or code license from bundled content. Do not copy competitors' assets, copyrighted articles, proprietary drivers, restricted map tiles, model weights, paid data, unapproved cultural images or personal files. No fake live data or synthetic demo counted as actual content. User-owned personal media, devices and documents need functional workflows rather than an artificial preloaded catalogue. Synthetic fixtures may test correctness but not certify production data.
Per requirement: inventory and source owner; scope/membership manifest with stable IDs; source URL/retrieval date/version/hash and creator; rights text and evidence, jurisdiction, attribution/SA/NC/ND/third-party constraints and distribution mode; required permissions; actual retrieval and integrity; transformation/review and approved output hash; completeness numerator/denominator frozen after scope approval; offline/cache and update plan; actual install/readback; blocking reasons. Separate source rights, factual accuracy, editorial quality, functional completion and final acceptance. No percentage for unknown denominator. Rights uncertain => quarantine, link-only when lawful, or exclude, never silent substitution. Content which is user-owned stays local unless explicit permission. Separate licenses and credits in the package, UI and export where required. Restrict exact sensitive archaeological locations, private genealogy, customer records and credentials. Removal/update/rebuild and license-change handling. No arbitrary quotas as substitute for useful scope.
Status definitions: SOURCE_CANDIDATE = official source/policy identified only; PRODUCTION_FEASIBILITY_PENDING = actual samples/full acquisition, coverage, cost and legal gates unverified; DEFERRED = do not build/advertise yet; USER_DATA_WORKFLOW = real local supported workload, not required bundled third-party content. All groups presently pending actual validation; no admitted new content, no production or certification credit. All original 4.5 acceptance criteria stay intact; if a quantified target cannot be supported, defer the affected feature, obtain owner approval for scope change, never mark a smaller sample as the original target.

## Product-specific decisions and production deliverables

### CHR — Χρονικολόγιο
Scope: supported ancient Mediterranean gazetteer, not an exhaustive Greek/world archaeological register. Pleiades complete downloadable snapshot (CC BY 3.0; check actual export and record credits) as candidate; Wikidata CC0 structured statements with source references only, not Wikipedia prose or Commons blanket rights; Natural Earth public-domain basemap, modern context explicitly labeled, not historical borders; no exact location for vulnerable sites. Validate coordinates, name variants, time ranges, uncertainty, merge duplicates, define geographic/temporal membership and full eligible source coverage. Candidate: linked ancient places and cited events, user navigation by time, no invented boundaries. Historical encyclopedia as unlimited standalone feature DEFERRED; only original cited complete thematic dossiers built from verified sources under CHR-01/02. Existing historical events remain. Archaeological atlas with real dataset conditional, no promise of comprehensive coverage. Met Open Access (~492,000 works advertised across all categories, not Greek objects count) and Smithsonian Open Access (>5.2m digital items advertised across all collections) as candidate CC0 assets; select only actually admitted assets with item rights and third-party review; Europeana CC0 metadata alone not image rights. Greek state monuments/photos subject to specific terms and permission regime; do not ingest or republish without documented applicable authorization. Use lawful museum holdings, own schematic maps and text; no AI substitute for genuine artifact/photo. Preserve R45-CHR-02 12 complete routes, CHR-03 six collections, CHR-04 eight complete exhibits as conditional targets; candidate themes: ceramics, coinage, trade and everyday life, ancient scripts, sculpture, classical and Hellenistic material culture; quantify eligible inventory before selecting, freeze complete scope, no placeholder. Family genealogy user data; GEDCOM round-trip and cited relationship evidence; no preloaded personal records. Historical border animation and 3D reconstructions DEFERRED pending complete sources and licenses; distinguish interpretation from evidence. 
Sources: https://pleiades.stoa.org/downloads ; https://pleiades.stoa.org/help ; https://www.wikidata.org/wiki/Wikidata:Data_access ; https://www.naturalearthdata.com/about/terms-of-use/ ; https://www.metmuseum.org/hubs/open-access ; https://www.si.edu/openaccess/faq ; https://www.europeana.eu/en/rights/europeana-data-sources ; https://pro.europeana.eu/index.php/page/selecting-a-rights-statement ; https://www.culture.gov.gr/el/ministry/SitePages/viewyphresia.aspx?iid=2441 ; https://haas.culture.gov.gr/usage-terms

### OPS — OPSIS Spectrum
Content = actual original scenes, theme recipes, icons, transitions, wallpapers and weather/location data, not blank scene browser. Inventory standard/add-on/seasonal/astronomy and R4.1 work. R45-OPS-03 24 unique finished scenes additional to existing obligations, native UHD 2K/4K assets and tested seamless motion/installed playback. Define scene membership first; original candidate scene families coastal/forest/alpine/urban/astronomical with seasonal variants only where distinct; no copyrighted game worlds, logos or photographs. Use existing renderer and original procedural assets, documented source/recipe, hash, and measured GPU/CPU/VRAM on actual hardware. Weather: Open-Meteo data CC BY 4.0, free hosted API noncommercial and quota/uptime limits; data license != service authorization. Evaluate existing provider, approved permitted weather feed or self-hosting with actual cost; no free-commercial guarantee. Offline fallback labels timestamp, never simulates live conditions. Greek cities and European capitals: licensed gazetteer and full approved location list, real coordinates/time zones. Existing DeskZones and Workspace Profiles, virtual collections, widgets and themes on actual user's desktop/preferences and approved original presets; no separate Workspace Studio, no new renderer or shell owner. Preserve Sucrose, Lively, Wallpaper Engine and prior Poly Haven references; see SOURCE-FIRST-RECONCILIATION.md. 3D worlds/custom widgets only after original assets, performance and native coexistence verified; no blank studio. Preserve Music Desktop Visualizer and shared 20-mode Media Suite baseline; synchronize creative catalogue and optional consented desktop handoff per HARDWARE-MUSIC-INTEGRATION.md.
Sources https://open-meteo.com/en/license ; https://open-meteo.com/en/terms ; https://open-meteo.com/en/pricing

### GW — GearWin
Content = real hardware/OS observations, supported update/driver metadata and tested troubleshooting library, not fabricated scores. Windows Update Agent supported API (https://learn.microsoft.com/en-us/windows/win32/wua_sdk/portal-client), existing OS/SDIO owners and vendor official compatibility evidence; do not redistribute driver packs without explicit rights, verify signature/hash/architecture. Native Linux package manager metadata, hardware providers. Inventory supported sensors and devices, unknown/missing shown, no fake 100%. Health score explainability, diagnostic recorder, circular updater, storage treemap, safe maintenance and migration use real local state and measured benchmarks, never pretend causation or hardware FPS/energy gains. Produce complete versioned troubleshooting guides for every admitted operation, safe recovery and rollback instructions, actual signed update outcomes. Existing motherboard image/interactive regions and WPF HardwareSnapshotScene are verified source baselines. Owner approved retaining the exact existing photorealistic motherboard image and redesigning only the scan information arrangement; no new board or renderer. Preserve actual detected hardware data and label illustrative geometry. See owner-approved scan presentation in HARDWARE-MUSIC-INTEGRATION.md. See HARDWARE-MUSIC-INTEGRATION.md. Upgrade simulator limited to evidenced socket/memory/PSU/case/vendor compatibility, no FPS prediction without measurements. Energy lab conditional on sensor/measurement availability. Actual VM and device evidence separate; no personal disk destructive tests.

### UX — OPSIS Media Suite
User-media workflow, not an unauthorized media streaming/catalogue. Complete Music/Enhancer/Video/Subtitles/Photo/Converter on real user-imported files; bundle original/rights-cleared offline media test pack covering all actually advertised formats, multichannel audio, subtitles, color profiles, metadata, corrupted edge cases, no copyrighted films/music. R45-MED-05 20 distinct original finished creative assets with tested installs, including only feasible visualizers, collage recipes, photo presets and encoding profiles; no duplicates or hidden placeholders. Existing 20 animated visualizers plus Album Art are shared baseline in Media Suite and Spectrum; extend one versioned creative library, count new shared assets once, and verify both installed hosts. See HARDWARE-MUSIC-INTEGRATION.md. Original test signals and measured A/B endpoint; never simulated physical calibration. Preserve 144+ inventoried destinations, 20 skins, 20 languages, R7 intro. Non-destructive timelines, audio restoration and panorama conditional on real processing and exports; speech transcription only if verified model weights/license, Greek quality, resources and offline behavior; no paid API baseline. FFmpeg LGPL/GPL build configuration, obligations, codec/patent and redistribution review, not blanket codec license. Use actual supported formats; no invented RAW/HEIC support.
Source https://ffmpeg.org/legal.html

### KOM — Κόμβος
User-data workflow: 15 runnable templates (R45-KOM-04) with original example input, output schemas, permission prompts, actual execution/replay, cost and privacy controls; not 15 prompt titles. Candidate categories local document search, compare invoices/tables, file inventory, summarize authorized notes, export/checklists, research with cited local sources, scheduling and safe backups; final template inventory depends on existing code and lawful connectors. Local model runtime and weights checked individually for license, RAM/disk, Greek quality and actual availability. Optional external providers clearly gated by credentials, pricing, quota and user consent; no promised free unlimited inference. Multi-agent orchestration only as incremental typed workflow, one owner, evidence and bounded costs; no unsupported autonomous actions. Local knowledge base indexes authorized user docs with purge/citations, not copied corpus.

### NEWS — OPSIS News Crawler
Content = real authorized feed metadata, timestamps, links, original summaries where permitted, corrections and source provenance; no republishing full articles or scraped images/paywalls without rights. Inventory existing feed list, terms for app redistribution/cache/summary per feed, outages and update costs; substantial active coverage by admitted languages/categories/regions, freeze denominators and monitor actual freshness and source independence. For market workbench, initial candidate official macro series from ECB and Eurostat, not live equities/commodities promised via free unofficial feeds. ECB ESCB statistics reuse source-quoted/unmodified with exceptions for third-party data; derived comparisons separate and only under allowed terms; Eurostat exceptions per dataset. Keep timestamps, delays, currency and revisions; don't substitute made-up quotes. Global event map only for source-backed unambiguous geographic references, not conjecture. Multi-perspective analysis with citations, no political bias inference or invented event causal links. If a data provider prohibits distribution, link or drop that source; maintain substantial eligible coverage before feature release.
Sources https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html ; https://ec.europa.eu/eurostat/help/copyright-notice

### ENF — ENFIA Pro
Content = official rule/year records, E9 schemas, tested official/reference cases, local user documents, not arbitrary assumed tax values or cadastral boundaries. AADE E9/ENFIA instructions/forms and applicable FEK/decisions with source version, legal effective dates, exceptions, and qualified review; explicit terms for any redistributed document/dataset. Produce verified per-year rule coverage, documented calculation examples and comparisons, inheritance/property-rights cases and audit-ready reports, no fake official assessment. Inheritance workflow models user-entered chronology, rights/share percentages and supporting documents; legal conclusion and submission remain human/authorized. No scraping myAADE, no credential capture, no redistribution of clients' E9. Map geometry only from lawful user-supplied/approved sources, no authoritative boundaries inferred; no paid cadastral service assumption. Actual reviewed anonymized or permissioned real cases separate from synthetic fixtures. 
Source https://www.aade.gr/dilosi-e9-enfia

### HEL — HELLENIKA
Finish existing source-led corpus, translations, full philological review first; no new course/grammar shell ahead of that. First1KGreek repo CC BY-SA 4.0 candidate, check TEI header/edition-specific rights, source completeness and dependencies; ancient author age does not automatically clear modern edition, translation, critical apparatus or image rights. Reuse existing local corpus vault and stable IDs, canonical work/edition manifest, variants from genuinely different lawful editions, align Greek translation and source, full review and approved output. No automatic generated variant, no invented lost texts. Add missing complete surviving works and explicitly labeled fragments after current inventory. For grammar, morphology and syntax, verify lawful lexical/treebank/model data and linguistically reviewed actual exercises; existing tools first, no duplicated morphology. 10 full lessons if R45-HEL-04 admitted only after corpus and rights. Original editorial art or item-level cleared art, actual exports.
Source https://github.com/OpenGreekAndLatin/First1KGreek ; https://github.com/OpenGreekAndLatin/First1KGreek/blob/master/license.md

### PGK — Παγκόσμια Λογοτεχνία
Complete existing works and philological review before new author collection, audiobook, maps or encyclopedia. Define each collection using bibliographic source membership, rights in intended distribution territories including Greece/EU; check original, edition, translation, illustrations, notes and audio separately. Project Gutenberg US copyright assessment is not EU clearance; use permitted bulk mirrors, no automated main-site scraping. Original Greek translations from admitted sources with traceable source alignment and editorial review. Original art and actual A5/PDF/EPUB outputs. New author collections only after dedup inventory and per-work rights; no claims Austen/Zola absent until checked. Annotated editions and ten reading-club packs as conditional prior targets; actual citations/complete coverage. Character relationships/maps are source-grounded, optional spoiler layer, fictional locations distinguished from real. Audiobooks DEFERRED pending narrator/voice/model license, pronunciation, actual full-book production and storage; do not claim based on excerpts. Corpus vault shared with HELLENIKA but ownership stays canonical; no reactivation of old private repo.
Sources https://www.gutenberg.org/policy/terms_of_use ; https://www.gutenberg.org/policy/permission

### CORE / UI / WEB / GOV / LIT / LNX
Content = complete original reusable control/icon states, accessible localization/help for all admitted functionality, design templates and real preview artifacts; original official logo/intro only. Design editor/animation tools extend existing renderer, no new asset library without actual production. Local backups and recovery tested on real representative data with consent; no mandatory shared profile. Website: actual releases, version hashes, real screenshots/video and working support guides; only downloadable OS artifacts that exist, rights-cleared content packs. Hub proposal limited to shared infrastructure/web or existing owners, no new application/engine authorization. Native Linux: same admitted content and real workflows, tested package lifecycle, platform capability matrix, no mock screenshots or empty port; no unsupported proprietary ERP client. Corpus LIT-01–04 actual cache, accepted words/hour, full source alignment and review; no fake throughput; offline datasets permitted in scope. All 14 LNX and governance requirements retained.

## Previews, review and delivery
Previews are design prototypes, use clearly labeled fixtures; final actual screenshots with real admitted content, real product version, not mockups. Do not publish placeholder galleries or unsupported features. Maintain separate original proposal inventory and admitted production scope; new ideas above are conditional deltas under existing owners, not additional approved tasks. For each feature report source inventory count, eligible count, actually downloaded count, reviewed/accepted count, installed count and blockers where applicable; user-data workflow reports real successful workloads instead. 100% of admitted scope and all independent applicable gates required; no arbitrary sample counts, no fabricated progress. Existing R4.1 tasks unchanged. No implementation or release authorization from this annex.


---

## ΠΑΡΑΡΤΗΜΑ — SOURCE-FIRST-RECONCILIATION.md

# R5.0 — Source-first reconciliation: DeskZones, Workspace Profiles, interactive wallpapers

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

Owner amendment 2026-12-21. Owner approves incorporation of remaining web integration research into R5 planning, after re-examination of existing capabilities. This is planning authorization only; R5 is now the sole active standard, with R4.1 obligations carried forward; legacy PGK deletion HOLD. No duplicate engines, no automatic dependency adoption, no certification.

## Evidence and limits
- Opsis main at 6f318ddd236e61659e25c85bdfc408225a2bab78: complete 714-entry tree; all 34 Markdown files fetched and searched for references. 163 branch names and exact ref tips enumerated through git/refs/heads. Nine targeted historical branch-tip trees examined in addition to main; selected relevant historical documents read, not all distinct Markdown blobs in every branch, not full source/ancestry/runtime audit. Branches with slash require exact SHA for tree queries; initial encoded ref requests failed and were retried by SHA. Other product default-head scans from WEB-INTEGRATION-RESEARCH are filename evidence, not proof of absent functionality.
- Main ROADMAP-100-EL.md lines 58–69 and 138–145 already specifies FancyZones/Workspaces/Command Palette, Stardock Fences/Groupy/Start11/WindowBlinds/DeskScapes, DisplayFusion, Lively, Seelen UI, Rainmeter, Flow Launcher, GlazeWM. README-EL.md 133–145 describes AutoTile modes, virtual desktop wallpapers, Music Desktop Visualizer. ZoneSnapEngine.cs and ZoneOccupancy.cs explicitly refer to AquaSnap. Historical 100-point requirements and R4.1 must be reconciled before new work.
- Main WallpaperInterop.cs cites Lively rocksdanister/lively WinDesktopCore.SetupDesktopLayer/TryAttachToDesktop, SetParentSafe, WorkerW/z-order/restart issue 2407. Existing WallpaperPackages.cs validates/imports/exports ZIP; WallpaperManifest.cs persists per-page properties; sample system-monitor exists. Preserve host, no second renderer.
- Historical review/wallpapers-100-addon-r19-handoff-20261124 @ 3b59a2dd7baa49aa7e5ad3a9a9f70ea1a194445e: docs/ENGINE_ROADMAP.md line 3 explicitly names Sucrose (GPL-3) as ideas-only source, forbids copying/translating code into MIT Opsis. Historical document records pause levels, per-monitor pause, heavy pause, Page/Image modes, audio auto-mute, Application mode and pointer gaps; old live results are historical not current certification. MOTIONDESK_MASTER_PROPOSALS_AND_ROADMAP.md lines 54–67 explicitly names Wallpaper Engine and Lively; ideas include fullscreen pause, WASAPI FFT, render/UI separation, WebView2/WebGL. docs/WALLPAPER_API.md describes local package and pause API. Maintain these references, not new dependencies.
- recovery/wallpapers-addon-1.3.0 @ 194be61215aa558602e3a8db88c56e8031652400: addons/opsis-100/authoring/FREE-ASSET-CATALOG.md line 13 already lists Poly Haven CC0. CINEMATIC-ENGINE-MOVED.md records R9 shared-renderer migration to Opsis.UI (historical ownership; verify canonical Opsis.UI-public now; do not reactivate archived owner). RECOVERY-HANDOFF.md and RC-3.0-FINAL-HANDOFF-EL.md preserve approved IDs, original assets, missing archive and installer gates; do not recreate recovered work or claim missing assets delivered.
- feat/3.0-wallpaper-webm-output @ 4aba6194c09eaeadaf90487d49847339d3b54ec4 docs/OPSIS-UNIFIED-P3-P5-FEATURES.md documents Weather Scene Composer, shared gallery, desktop spaces, recovery, widget/importer partials; exact gaps require newest branch audit. feat/weather-wallpaper-25d-3d @ e883bf6ea3f53c37bfccb76a6b152d0f25ca8c23 has 2.5D/3D handoff. roadmap/r41-5-spectrum-brand @ 141d4d325e4c6d73be6379cf810cd8e70926179d contains 132 Markdown files at tip; selected design/roadmap docs read. Other examined tips: fix/u84-wallpaper-preview dfbbc0a, fix/wallpaper-water-discharge-reference-20261208 266641f, opsis-275-wallpaper-check fad6f90, qa/u91-wallpaper-addon-inventory bc12af4. No full audit claimed.

## DeskZones evolution (OPS-01/04; not separate Workspace Studio engine)
Use existing ZoneLayoutEditorForm, ZoneLayoutStore, ZoneSnapEngine, ZoneOccupancy, AutoTileLayout/AutoTileService, WindowZoneRule, MainWindow.DeskZonesSnapping and WorkspaceProfileService/VirtualWorkspaces. Main code establishes per-screen templates, JSON preview/import/export, keyboard movement, adjacent-region join and shared-border resize, temporary two-zone span/restore, magnetic snap, neighbor resize and auto-tiling grid/columns/main-stack/binary (README). Existing WorkspaceProfileService saves/loads, exports/imports portable settings/widgets/wallpaper/monitor mapping; virtual desktops support per-desktop wallpapers. Exact current functional parity not certified. Retire "Workspace Studio" as a separate subsystem/name; use DeskZones + Workspace Profiles (existing UI).
Compare against official current Microsoft docs https://learn.microsoft.com/windows/powertoys/fancyzones and https://learn.microsoft.com/windows/powertoys/workspaces; no obligation to copy competitors or install PowerToys. Gap checklist, not asserted missing: free-form canvas vs grid editor; multiple named layouts per display and virtual desktop, hotkey/wheel switching and previews; arbitrary contiguous multi-zone selection vs existing two-zone span; reflow occupants on layout change; restore last known app zone/new-window rules; cycling multiple windows in same zone; keyboard navigation across monitors and rotation of groups; mixed-DPI handling (cross-display span only if geometry validated); configurable activation modifiers/mouse button, exclusions, visual overlay options; retain original size and undo; capture/relaunch/reposition application groups with ordered launch, safe arguments, existing-instance policy, missing-app errors, per-app progress and cancel; profile preview/diff and reversible restore. Existing implemented elements count as reuse, partials close under original R4.1 obligations, only true residual/new scope R5. No second hooks or window manager, no forced disabling Windows Snap/FancyZones, exclusive owner and consented handoff. Optional versioned layout import only if documented format and useful; no undocumented live settings writes. Acceptance actual app/window sets, existing/new instance, elevated mismatch, multi-monitor/mixed-DPI, virtual desktop, disconnect/reconnect, external changes, keyboard/accessibility, rollback, resource usage and real captures. Do not copy PowerToys UI/branding.

## Interactive wallpapers (OPS-02/03)
Preserve existing Sucrose, Lively, Wallpaper Engine and DeskScapes design references. Extend original OPSIS engine and existing shared authoring owner; re-audit historical pause, performance, multi-monitor, recovery, mouse/pointer/audio response, HTML/WebGL/video/image/application source, package schema and permissions, custom controls, source validation, weather scene editor, gallery, dynamic palette and content IDs. No duplicate engine, no GPL code/asset import without approved compliant licensing; no arbitrary executable/HTML from untrusted sources, sandbox remote content, explicit user permissions. Actual original finished interactive scenes: scene-specific controls (time, color, weather, intensity and where relevant pointer/audio reaction), preview, correct pause/resume and privacy, no fake data, 2K/4K native assets, measured rendering, full installation and rollback. Preserve original gallery/archive, R4.1 recovery and exact 24 truly new distinct R5 scenes only after dedup. Poly Haven already identified in historical free asset catalogue: WRI-01 is actual eligible material acquisition/use and quality improvement, not discovery or a new engine. Confirm asset-specific provenance/rights and use canonical content owner.

## Universal source-first protocol for all 9 applications, shared UI and website
Before *any* new feature recommendation is promoted to executable work: enumerate all refs and exact head SHAs, open PRs, complete relevant trees, unique Markdown blobs and original roadmap/owner instructions; inspect actual relevant source, tests, manifests, assets, dependencies, released artifact and branch-only deltas. Deduplicate identical blobs; record path/hash/branch, coverage denominators, failed retrievals and exclusions (retired repos not reactivated). Search competitor capability only after baseline; classify EXISTING_REUSE, PARTIAL_R41_CLOSE, VERIFIED_NEW_DELTA, BLOCKED_UNVERIFIED, DEFERRED_RIGHTS. Existing/partial work stays original owner, no duplicate credit. No feature marked absent from filename search alone. For large/truncated trees recurse subtrees; use exact SHAs, handle pagination. Unavailable evidence => blocked; can record research candidates but cannot dispatch development as verified gaps. Content-first scope/license/actual feasibility gates mandatory. Keep all original 109 requirements; no inflated counts.

## Web integration disposition (owner approved planning only)
All 22 WRI entries remain traceable under original workstream owners. WRI-01 reuse existing Poly Haven catalogue; WRI-02 DeskZones/Workspace Profiles gap analysis, existing Lively/Sucrose references; WRI-03 existing Spectrum LHM, check GearWin providers and delta; WRI-04 existing GearWin WinGet COM, delta only; WRI-05 conditional existing 3D renderer upgrade; WRI-06 existing shared 20 modes, projectM optional only if new distinct gap; WRI-07 local fingerprints first, hosted services restricted; WRI-08 local transcription conditional; WRI-09 document extraction conditional, ENFIA skill doc not runtime; WRI-10 MCP gateway adapter only after existing gateway/protocol audit; WRI-11 GDELT eligible bounded data; WRI-12 macro-series alerts/coverage delta; WRI-13 EDH scope/rights; WRI-14 Nomisma scope/rights; WRI-15 offline map engine only if existing atlas gap, Pleiades already in Chronikologio; WRI-16 OCR only verified gap; WRI-17 spreadsheet only verified gap; WRI-18 lexica source admission, NC treebank remains deferred; WRI-19 lawful edition metadata only; WRI-20 existing EPUB verification gap only; WRI-21 accessibility actual QA; WRI-22 optional runtime only if approved model gap. No external costs or code execution authorized. 22 planning candidates / 0 admitted as new implementation until exact reconciliation and feasibility; existing functionality preserved. 

## Source First II — complete branch-tip tree inventory, partial content review
2026-12-21: [SPECTRUM-SOURCE-INVENTORY.json](SPECTRUM-SOURCE-INVENTORY.json) now contains exact SHA and non-truncated recursive trees inventoried for all 163/163 branches, 139839 tree entries counting repeats, 7671 Markdown occurrences / 278 unique blobs and 2931 targeted code occurrences / 91 unique blobs; 13 branches contain no Markdown. This does not certify ancestry, merge equivalence, all code or all Markdown semantics. Explicit retrieval evidence ledger covers 46 distinct Markdown blobs (34 previous main and 12 3800 documents), with partial excerpt review for longer texts; historical evidence elsewhere remains separate. Current 3800 @ 04816965d52e71d4f79da5208412cbb9ae0b2448 source already contains reviewed AutoTile preview/approval/undo, ownership checks, startup profile recovery, monitor zone mapping, widget layout diff/review digest, and bounded ZoneSnap runtime admission. Preserve these as existing source; no new development credit. R41-KEYBOARD-COMPATIBILITY.md expressly denies native global keyboard registration and low-level keyboard hooks (including old zone/Desktop/Container chords), so proposed global shortcuts are NOT admitted; in-window shortcuts/native OS actions only unless separate explicit approval and compatibility proof. R41-3800-BRANCH-RECONCILIATION-01C.md expressly preserves retirement of WebView2 process-tree freezing; Sucrose historical heavy-pause ideas must not restore it. R41-PASS19 and GIGA46 retain 30 existing Studio scenes, original IDs, shader remasters and single owner; do not count as new R5 content. R41-P39 evidence crosswalk and R114 publish-integrity notes are historical scoped evidence, not current runtime certification. Complete distinct-document and targeted-code semantic review before final feature delta admission. No branch merges, builds, runtime tests or implementation in this pass.

## Source First III — historic specifications and real-content reconciliation
2026-12-21. 117/278 distinct Markdown blobs now have recorded retrieval evidence (not complete semantic review); 71 additional since 46. Source-first baseline: the historic REUSE_AUDIT, VISUALIZER-FEATURES, ENGINE_ROADMAP, APPEARANCE-MIGRATION-LEDGER, containers and RC/foundation/3800 closure documents identify existing Equinox, WinDynamicDesktop, PecoFence, Rainbow Music Visualizer, FluentFlyout, LockscreenGif, Sucrose, AquaSnap, TranslucentTB/RoundedTB/Mica For Everyone references. These are existing design precedents, not new dependencies. Preserve old SecureUxTheme rejection, original asset ownership and unresolved Rainbow font rights; optional Windhawk remains guarded by current reviewed contract. Older container gap rows must be rechecked against current source. Existing native widget designer and bounded Rainmeter importer confirmed in 3800 source; no new widget host or arbitrary script/plugin execution. Four existing original appearance bundle files present; PrismVeil, current profile review/undo, Explorer and recovery work are existing scope, not new R5 credit. Prior Media Suite ownership gate requires one active DSP owner, existing Spectrum visualization host and conditional APO; no duplicate DSP/capture; actual physical endpoint evidence still required. Preserve newer no-global-keyboard and no-process-tree-freeze restrictions over historical ideas.

Content inventory on 3800 exact tree: 52/52 distinct Greek capital catalogue IDs and 93/93 distinct island catalogue IDs have their declared image path present. This is path evidence, not visual/rights/production certification. Current scene manifest has 12 entries; reconcile other manifests and each actual asset, no assumption all are photos or rights-cleared. Historic 2.6.0-beta has eight photo sprites; 3800 and roadmap/r41-5-spectrum-brand retain four exact ones, with arta.webp, chalkida.webp, chania.webp and corinth.webp absent from same path and current sprite-ID list. Investigate retirement/replacement before restoring; review photo and monument rights independently and preserve newer exclusions. Do not count as new work or revive rejected assets. Current historical gaming and Christmas approvals are not authority over later explicit exclusions. Existing provider implementation and shared cinematic owner must be reused, not replaced. Full content/legal validation, 161 remaining unique Markdown retrievals, semantic review, full targeted-code review and runtime gates remain. Detailed evidence in SPECTRUM-SOURCE-INVENTORY.json. No changes to application source or active R4.1.


---

## ΠΑΡΑΡΤΗΜΑ — WEB-INTEGRATION-RESEARCH.md

# R5.0 — Web research: integration candidates and production value

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

2026-12-21. Content First + Hardware/Music Integration remain normative. All entries are conditional deltas under existing owners, not new approved packages, dependency adoption, source redistribution clearance or implementation. Official project/terms pages researched; no code or datasets downloaded or run. Before adoption: exact all relevant branches/PRs, dependency/feature inventory, legal and free-resource gate, real end-to-end workloads/content, performance, native ownership, rollback and supported Windows/Linux. Never replace an existing working engine merely to use an external library.

## Targeted repository comparison
Recursive default-head paths inspected: GearWin 1a901e2 (WinGetService, WingetComInventory, existing tests and live audit workflow), Opsis 6f318dd (LibreHardwareMonitorLib.dll, already known shared visualizers), OpsisMediaSuite 4fc2eb3, Kombos 46963a8 (ProjectMemoryStore.cs), OpsisNewsCrawler e115096, san-shmera 0477c9e (Pleiades retention workflow and delta evidence), EnfiaPro 7c96268 (MarkItDown skill documentation only), Pagkosmia-Logotechnia-App ce9d53b, HELLENIKA c4e226b (truncated tree). Path search is not source-semantic absence proof. Existing Pleiades, WinGet, LHM and local memory are not new proposals; extend only measured gaps. HELLENIKA source inspection incomplete.

## Candidate catalogue — prioritized by direct production value
WRI-01 | OPS-02/03 + GW-01 | EXISTING SOURCE CATALOGUE REUSE (historical FREE-ASSET-CATALOG.md), not new discovery | Poly Haven https://polyhaven.com/ | CC0 assets: HDRI, PBR textures and models; make original natural environments with actual scene recipes; no acquisition or replacement of GearWin's approved motherboard for the scan redesign. Download only selected assets and pin rights/hash; no assumption entire website or third-party assets CC0. First reuse existing scene/renderer; no new renderer. Hardware illustrative not SKU CAD. Priority A.
WRI-02 | OPS-01/04 + OPS-02/03 | EXISTING REFERENCES / DELTA ONLY | DeskZones and Workspace Profiles, not separate Workspace Studio; compare remaining FancyZones/Workspaces features against current exact branches. AquaSnap already in snapping code; Sucrose (ENGINE_ROADMAP.md), Lively and Wallpaper Engine already specified; no second engine. See SOURCE-FIRST-RECONCILIATION.md. Priority A existing gap audit.
WRI-03 | GW-01/02 | LibreHardwareMonitor https://github.com/LibreHardwareMonitor/LibreHardwareMonitor MPL-2.0 candidate for gaps, already Spectrum dependency; audit GearWin existing sensors/packages and shared telemetry provider before adoption. Native drivers and privileges separately reviewed; real known/missing data. Priority A delta only.
WRI-04 | GW-03 | WinGet https://github.com/microsoft/winget-cli MIT, COM already in GearWin. Improve update provenance, per-package eligibility, scope/version, failure, cancellation, restore feasibility and user-approved update plan; no new manager or promise of universal rollback. Priority A delta only.
WRI-05 | GW-01 | Helix Toolkit | Not needed for approved scan redesign; retain exact motherboard asset, existing BoardScanVisual and HardwareSnapshotScene. No dependency adoption. Separate future use only after verified independent gap and owner approval.
WRI-06 | R45-MED-05 + OPS-03/04 | projectM https://github.com/projectM-visualizer/projectm core LGPL-2.1, MilkDrop-compatible; optional local preset importer/isolated compatible rendering backend only if material gap and no parallel active renderer. Presets individually licensed; original cleared packs; no existing 20-mode credit, no automatic bundling of internet presets. Test both hosts, resource and ownership, actual compatibility. Priority B.
WRI-07 | UX-02 | Chromaprint https://github.com/acoustid/chromaprint MIT own code + dependencies/config licenses; local acoustic fingerprint duplicate/matching review, no deleting originals, actual false-match tests. MusicBrainz https://musicbrainz.org/doc/About/Data_License core CC0 subset, bulk data and license restrictions; hosted API free noncommercial only https://musicbrainz.org/doc/MusicBrainz_API, AcoustID hosted noncommercial only https://acoustid.org/webservice. No commercial hosted dependency or album-art rights assumption. Local metadata suggestions with explicit apply/undo. Priority A local fingerprint, C hosted.
WRI-08 | UX-04/06 + KOM-02 | whisper.cpp https://github.com/ggml-org/whisper.cpp MIT and original Whisper weights/code https://github.com/openai/whisper MIT; local transcription/subtitles SRT/VTT with Greek/English accuracy and timestamp review; user owns audio, no external upload, opt-in model download/storage; verify exact model/build/dependencies, actual memory and speed. No transcription claim until real media tests. Priority A.
WRI-09 | KOM-01/02 | MarkItDown https://github.com/microsoft/markitdown MIT, selected local converters for authorized PDF/Office inputs with page/cell provenance and no cloud extras by default. Assess Python footprint and existing converters; extraction not perfect; source references and original files preserved. Priority A.
WRI-10 | KOM-01/03 + CORE-02 | MCP https://modelcontextprotocol.io/ optional local protocol adapter to existing gateway; allowlisted tools, explicit user permissions, scoped local files, consent for writes, external tokens and no arbitrary command execution; actual templates and recorded calls, no duplicate orchestration. Protocol does not itself enforce safety. Priority A conditional.
WRI-11 | NEWS-01/02 | GDELT https://gdeltproject.org/data.html https://gdeltproject.org/about.html open datasets with attribution including commercial use; import bounded event metadata, actual country/time coverage, source links, uncertain automated classifications shown and verified; not republish linked articles/images or assume all source rights, no mandatory paid BigQuery, evaluate local subset ingestion and storage. Priority A.
WRI-12 | NEWS-03 | Eurostat catalogue RSS https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-detailed-guidelines/catalogue-api/rss plus existing ECB/Eurostat admitted series: data revisions and release alerts, source timestamp/currency/version; actual selected series coverage, rights exceptions; not live securities. Priority A.
WRI-13 | CHR-01/02 + HEL-01 | EDH https://github.com/epigraphic-database-heidelberg/data CC BY-SA 4.0 open-repository data, approx 82k inscriptions mostly Latin/bilingual, not 82k Greek works. Select complete geographic/time thematic subset with original translated descriptions and source IDs, actual bytes/download/counts, image rights/permissions and SA obligations; link Pleiades where supported; no universal archaeological registry. Priority A source feasibility.
WRI-14 | CHR-02 | Nomisma https://nomisma.org/ CC BY concepts, https://www.dainst.org/forschung/projekte/nomismaorg-a-linked-data-approach-to-numismatics/2098 ; complete admitted thematic numismatic catalogue with types/mints/chronology, licensed individual images separately; source metadata and exact uncertainty, no invented missing coin photos. Priority A.
WRI-15 | CHR-01 + NEWS-01 + ENF-02 | MapLibre GL JS https://github.com/maplibre/maplibre-gl-js BSD-3, PMTiles https://github.com/protomaps/PMTiles BSD-3 reference code; only if existing atlas cannot meet offline needs; original/rights-cleared basemap tiles, provenance, no scraping public tile servers; underlying datasets independent licenses. ENF user-supplied geometry only, not legal cadastral boundaries. Priority B.
WRI-16 | HEL-01/03 + ENF-03 + KOM-02 | Tesseract https://github.com/tesseract-ocr/tessdata Apache-2.0 Greek ell and Ancient Greek grc models; OCR workbench for permitted scanned editions/local docs, manual page-by-page correction, original scan/page citations, quality measured separately for polytonic; never treat OCR as reliable legal fields or certified text. Reuse existing OCR if present. Priority A.
WRI-17 | ENF-03 + KOM-01 | ClosedXML https://github.com/ClosedXML/ClosedXML MIT XLSX/XLSM data handling candidate only if existing Excel engine has measured gap; real E9 import/export, cell-level diffs, field and area safeguards, no unsupported macro preservation or AADE filing. Priority A delta only.
WRI-18 | HEL-01/03 | Perseus lexica https://github.com/PerseusDL/lexica CC BY-SA 4.0, complete eligible dictionary dataset, lemma search/linkage and edition provenance with attribution/share-alike and dedup. Existing glossary/morphology not redone. Perseus Ancient Greek UD https://universaldependencies.org/treebanks/grc_perseus/ CC BY-NC-SA 2.5: do NOT bundle as unrestricted commercial grammar dataset; defer unless compliant scope or alternative licensed corpus confirmed. Priority A lexica feasibility; C restricted treebank.
WRI-19 | PGK-01 + LIT-01/04 | Standard Ebooks https://standardebooks.org/ curated US public-domain editions, use as independent source comparison/metadata and lawful complete author membership only after Greece/EU edition, translation, cover rights. Not blanket clearance. Open Library https://openlibrary.org/developers/api low-volume lookup / bulk dumps; no automated cover harvest, covers/underlying books separate rights. Priority A.
WRI-20 | PGK-02 + HEL-03 | EPUBCheck https://github.com/w3c/epubcheck BSD-3 as independent conformance gate for actual exported EPUBs, not replacement of export engine or human editorial/pagination quality; Java/runtime feasibility in CI, actual complete books. Priority A.
WRI-21 | CORE-04/05 + R45-UI-04 | Accessibility Insights Windows https://github.com/microsoft/accessibility-insights-windows MIT external QA/inspection and reproducible accessibility issue reports, not a second UI stack. Test actual apps, screen-reader/keyboard/DPI independent. Priority A.
WRI-22 | CORE-02/05 + KOM/UX | ONNX Runtime https://github.com/microsoft/onnxruntime MIT optional shared offline inference only if specific approved model and runtime needs; model license, telemetry, CPU/GPU/memory, no universal model rights. No duplicated runtime or mandatory AI. Priority B.

## Owner-approved planning disposition
All 22 candidates are incorporated into the planning registry under existing owners, with mandatory source-first reconciliation, content rights and actual feasibility before development. Existing or partial capabilities are reused or finished under original ownership; no feature certified new from a path search. See SOURCE-FIRST-RECONCILIATION.md.

## Decision and evidence
22 research candidates; 9 app default trees inspected (8 non-truncated, 1 truncated). No full branch audit, integration build, downloaded complete datasets, asset admission or runtime certification. Priority A = investigate first due direct utility, B = conditional improvement, C = restricted/deferred until permission. No count changes (71 workstreams / 109 requirements). Existing Content First targets remain; no source counts advertised as delivered. Legacy PGK deletion remains HOLD, R5 is active as the unified standard; technical admission and release approval remain separate.


---

## ΠΑΡΑΡΤΗΜΑ — MEDIA-SUITE-ULTIMATE-UX.md

# R50-MED-UX — OPSIS Media Suite Ultimate UX Redesign

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

Owner amendment 2026-12-21. Mandatory R5.0 scope; inactive until predecessor gates and owner activation. No feature removals, new competing renderer, forced settings reset or replacement of approved R7 intro/branding.

## Baseline and reconciliation
Published 3.1.1 at 1f9cd67: 640/640 tests, 4/4 workflows; master 4fc2eb3: 645/645 per R4.1 release rebaseline. These do not certify R5. Existing [feature guide test](https://github.com/gs-applabs/OpsisMediaSuite/blob/4fc2eb3b07e2e25517fbc71f546cc69272951ec0/test/feature-guide.test.js) explicitly asserts 144 destinations, with Greek accent-insensitive and cross-language search. Preserve every destination and discover functions outside guide. Existing player, enhancer, converter, video, photo, settings, 20 skins, 20 languages, CSS and native DSP are starting points, not reimplementation. Audit all active branch pages, exact HEAD/tree/ancestry, PRs and unique relevant source before coding; no archived repo scan. Do not copy competitors' code, branding, icons or proprietary assets. Design references: MusicBee/AIMP (music workflow), FxSound (audio adjustment discoverability), VLC/PotPlayer (video controls), Lightroom/darktable (non-destructive photography), XnView MP (catalog/batch), HandBrake (encoding workflows).

## Packages and acceptance
| ID | Deliverable | Mandatory acceptance |
|---|---|---|
| UX-01 | Unified navigation: Home/Now Playing, Music, Audio Enhancer, Video, Subtitles, Photo Studio, Converter, Settings; persistent context bar, contextual commands, category cards, basic/advanced views, responsive navigation and shortcuts | Every existing command mapped to stable ID and reachable via menus or search; no orphaned screens; restore last workspace and settings safely |
| UX-02 | Music: album/artist/genre/folder/playlist, queue, cover grid/list, track details, editable metadata with preview, smart collections and configurable player panels | Existing playback, queue, metadata, playlists, resume and keyboard actions survive redesign; real supported files, missing-file and corrupted metadata tests; reuse R45-MED-01 |
| UX-03 | Enhancer: basic sound profile; advanced EQ, dynamics, spatial, loudness, filters and device-specific controls only where DSP supports them; per-control and category reset, A/B bypass, numeric values and units, signal/clipping indicator sourced from actual engine | Existing DSP mappings/ranges/presets intact; changes apply exactly once, reset only selected scope; physical endpoint and clipping evidence separately required; reuse R45-MED-02 |
| UX-04 | Video: unobtrusive transport, chapters, tracks, playback speed, fullscreen/mini player, advanced video settings; independent subtitles center for import, selection, styling, timing, preview, synchronization and batch operations | Real playback and subtitle round-trip including Linux, keyboard and accessibility, existing subtitle paths and formats retained; preserve original files; integrate R45-MED-03 |
| UX-05 | Photo Studio: browser/catalog, collection filters, compare, edit workspace with histogram where supported, non-destructive edit history, collage, metadata, batch preview and export | Original bytes preserved; actual edits and exports, EXIF/ICC and supported codec checks, collage and batch regressions; use R45-MED-04; no claims for unsupported RAW/HEIC |
| UX-06 | Converter: unified jobs for existing audio/video/photo/subtitle operations where compatible; source/output preview, presets, codec/container validation, queue reorder/pause/cancel/retry where backend supports, logs and summary | Actual encoding outputs inspected, cancel/retry and collision handling; bounded resources, partial file cleanup, no silent overwrite; existing engines retained |
| UX-07 | Universal search, favorites, recent settings: stable searchable command/setting registry, synonyms, accents, locale aliases, route and focus target, optional user-managed recent/favorites | All baseline 144 destinations plus newly inventoried ones resolve to exact live visible controls; searches never execute actions, change values or invoke privilege; privacy and clear-history controls |
| UX-08 | Modern, Classic, Compact: layout families independent of all 20 skins; dock/resize/collapse panels, context menus, shortcut editor, per-layout persistence, sane reset | Three layouts × 20 skins × 20 locales logical matrix, targeted real renders and automated coverage; mixed DPI 100–200%, long/RTL text where applicable, keyboard, reduced motion, contrast and minimum size; settings migration round-trip |
| UX-09 | Unified visual acceptance: OPSIS.UI 0.7.0 + Signature Glass, original branding and approved R7 intro, shared vector icons, tokens and states, tooltips/help and native/fallback composition | Actual application screenshots for each module/layout, light/dark and representative locales/DPI, all 20 skins and all 20 locales checked for strings/layout; no generic mockup as final evidence; intro asset hash and playback acceptance |
| UX-10 | Consolidated final certification after code and visualization closure | Exact candidate: complete inventory mapping, all regression suites, security, installer install/upgrade/repair/rollback/uninstall, real data migration, host integration and native Windows/Linux capability matrix, actual screenshot artifacts and separate physical hardware gates; no new release without approval |

## Shared visualizer content with OPSIS Spectrum
[Hardware and Music Integration](HARDWARE-MUSIC-INTEGRATION.md) is mandatory for UX-02/03/09 and R45-MED-05. Preserve the existing 20 common animated visualizers and Album Art, converge versioned IDs/recipes/palettes and compatible renderer artifacts, test both hosts, allow optional consented desktop handoff, avoid duplicate capture/DSP and count shared creative assets once. Source presence is not runtime or live IPC certification.

## Global interaction contract
- Basic mode exposes everyday tasks; advanced categories retain every option with plain-language tooltip, units/range/default/side effects, keyboard focus and per-control/category reset. Dangerous/destructive actions require explicit confirmation; search only navigates.
- Unified semantic vector iconography; OPSIS.UI 0.7.0 exact producer pin and Signature Glass with accessible non-glass fallback. Preserve 20 skins, 20 languages, R7 intro, approved official logo, existing data and preferences.
- Function registry schema: stable ID, original route, module, category, basic/advanced, locale keys, capability/OS, new route, default/reset scope, keyboard action, implementation reference, acceptance evidence. 144 is minimum baseline, not a cap. Unknown/duplicate candidates must be reconciled, not discarded.
- Design previews before final implementation per module; then actual in-app captures, not fabricated screenshots. Modern/Classic/Compact are proposals pending approved UI acceptance, not three separate codebases.
- Source/visual-first, fast local regression while editing, one consolidated final test campaign per exact candidate (long suites in parallel when feasible). Do not run redundant multi-hour suites for each small patch; if final candidate changes, affected evidence must be refreshed.
- 100% is mandatory target: mapped preserved capabilities / inventoried capabilities, complete implementation criteria / applicable criteria, verified acceptance / applicable criteria. Report numerator, denominator and unknown/blocked separately; all required independent gates must pass. No averaging, credit from old commits, or treating missing physical hardware as PASS.
- R4.1 obligations (host, composition, DPI, repair, accessibility, localization) and R4.5 MED-01..05/LNX-07 remain inherited, not duplicated. R5 UX-01..10 integrate residual/new user-facing changes with existing owners. No new development dispatch by this document.


---

## ΠΑΡΑΡΤΗΜΑ — HARDWARE-MUSIC-INTEGRATION.md

# R5.0 — Hardware Digital View and shared music visualizer evolution

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

Owner correction 2026-12-21. Existing work must be extended, not recreated. No separate task count or execution authorization; apply Content First and exact final R4.1 branch reconciliation before coding.

## Verified baseline (source inspection, not runtime acceptance)
GearWin master 1a901e26393f7a5dfc3eeb0a5e4776fa1ac683c7:
- wpf/OptimizerWpf/Assets/healthcheck/motherboard.png (894756 bytes; declared conceptual RGBA image with vector fallback), motherboard-regions.json (CPU, Memory, GPU, Storage, Network polygon regions; explicitly not detected physical slots).
- wpf/OptimizerWpf/Views/HardwareSnapshotScene.cs: WPF Model3D geometry, hit-test regions, software fallback; HardwareSceneModel.cs projects real snapshot/readings, not an independent sensor engine. HardwareSceneTests.cs includes missing temperature, incomplete GPU readback, software/high-contrast fallback tests. Source present; no claim tests were run or actual photorealistic current quality inspected.
OPSIS Media Suite master 4fc2eb3b07e2e25517fbc71f546cc69272951ec0 renderer/app.js VIS_MODES; OPSIS Spectrum main 6f318ddd236e61659e25c85bdfc408225a2bab78 src/Music/MusicOverlaySettings.cs and suite-visualizers.js: matching 20 animated modes and Album Art (21 selection entries). Spectrum JS expressly adapted from MIT Media Suite renderer; inspect bundled attribution/license and each asset before redistribution. Spectrum DesktopMusicController.cs, AudioSpectrumService.cs and SharedLoopbackCapture provide existing real WASAPI/FFT pipeline, private microphone selection, monitor/privacy handling. Presence of ported visuals does not establish a shared live IPC or release-parity contract.
20 canonical mode keys: bars, wave, circular, mirrorBars, dualWave, particles, starfield, tunnel, spiral, battery, plasma, fireworks, ribbon, kaleidoscope, rain, pulseRings, gridWave, vortex, sunburst, bubbles. Album Art (none) is not a new animated visualizer.

## Owner-approved scan presentation — 2026-12-21 (supersedes motherboard redesign proposals)
Retain the existing exact approved photorealistic motherboard PNG without replacement or alteration: `wpf/OptimizerWpf/Assets/healthcheck/motherboard.png`, Git blob `e946e12fab1ecc57d1aa576e67ea9b103856d947`, 960×640, 894756 bytes, SHA-256 `e69cd6d54efd04a96d096564469a2931e8a8dc8a7afd55209dc1d17857004421`. Same asset and region manifest verified in master 1a901e2, claude/gearwin-7.5-sync01 dabbd1b and chatgpt/r41-current-source-closure ac0fa25. Original asset viewed; current scan layout reconstructed from source, not a live screenshot. Preserve exact registered polygons, existing BoardScanVisual and separate HardwareSnapshotScene, low-profile and high-contrast behavior. No new board asset, CAD database, renderer, Helix dependency or PBR material acquisition for this approved scan redesign; prior suggestions are superseded in this scope. Owner approved the new information arrangement in the comparison mockup, not a new motherboard model, not its invented measurements or side-navigation labels.
- Header: scan title, actual current stage, real overall completed-stage progress, cancellation and retry when applicable.
- Left: original board image, aspect ratio retained, current region highlighted by existing cyan outline; a detail crop of the SAME image using existing polygons when room permits; no destructive edits or fabricated physical slots. Preserve original overview.
- Right: current-stage detail card with actual available observations, then ordered stage checklist. Separate ongoing, completed, incomplete/unknown and failure states using text/icons, not color alone. Completion is not a hardware PASS. Use real existing measurements only, no synthetic live temperature, capacity, wear or utilization, no new probe or DSP; shared thermal snapshot remains grouped. Maintain existing cancellation, retry, cleanup/optimization, report and health-score behavior. Preserve accessibility, localization, existing lifecycle, bounded drawing and fallback; do not restore continuous animation/render loops. Real native screenshot and runtime tests required before release.
- Owner authorizes implementation of this scoped redesign now on a separate development lane, not activation of all R5 packages or a release. Integrate with R4.1 after reconciliation, never merge/release on unverified evidence.


## R45-MED-05 + UX-02/03/09 + OPS-03/04 — Shared Music Visualizer library
Existing 20 animated modes plus Album Art are protected baseline, not additional R5 credit. Media Suite creative-content owner and Spectrum desktop host share versioned stable mode IDs, preset schema, original procedural render recipes, color palettes, preview assets and attribution. First prove current exact branch parity and reconcile variants. Prefer a single reusable pinned renderer module or deterministic generated adapter artifact compatible with each existing host, rather than a second engine or independently diverging copy. Preserve existing independent playback and local preferences; Spectrum must still respond to system audio when Media Suite closed. Do not assume live cross-app communication already implemented. Proposed optional local "Show on desktop" handoff from Media Suite, versioned preset import/export and synchronized palette/profile choice, with explicit consent and offline fallback. No required network/cloud, no audio recording/transmission; microphone explicit opt-in, no hidden capture. Existing capture/session/native ownership stays authoritative; avoid duplicate active capture or analysis where compatible and measurable, no second DSP or audio enhancement. No cross-process sharing of raw microphone data. Media Suite normal/mini/fullscreen; Spectrum wallpaper/desktop overlay/multi-monitor with per-display privacy, game/battery/fullscreen pause policies. Handle silence, device changes, sleep, disabled mode, failure, reduced-motion and high-contrast. Actual live system and player audio, real calibrated test signals, bounded CPU/GPU/VRAM, smooth frames and no idle rendering after pause/close. Same preset visual identity in both hosts, not forced equal audio timing or aspect ratio. New content candidates: spectrum waterfall, luminous frequency terrain, stereo phase constellation, aurora ribbons, harmonic lattice, cinematic orbit; approve only distinct genuinely new original recipes after baseline inventory and performance tests. Existing R45-MED-05 target is 20 new creative assets across visualizers/collage/photo/encoding, not 20 extra visualizers automatically. Count each shared creative asset once, not once per app. Complete previews, preset metadata, colors, instructions and real installed runtime evidence for each admitted asset.

## Continuing Content First production review
Do not add unverified new packages. Develop actual production manifests within existing owners:
- OPS-02/03: 24 distinct original finished UHD scenes, scene-by-scene inventory and provenance, weather data admission separate; exclude baseline/R4.1 remakes; original motion/render recipes and real playback.
- GW-03/04: complete operation-specific troubleshooting and update/rollback guidance linked to supported real sensors, update metadata and verified scenarios; no generic empty simulator.
- UX-05/06 and R45-MED-05: production catalogue of finished original photo/collage presets and supported conversion profiles, actual before/after and output validation; allocate 20 total across admitted distinct categories after dedup.
- KOM-01: 15 runnable templates with actual local inputs/outputs, schema, rights/privacy and replay; no prompt-only catalogue.
- NEWS-01/03: live authorized feeds and official historical macro-series inventory, measured coverage and freshness; no invented quotes, scraped copyrighted full articles or claimed free commercial market feed.
- CHR-01/02: Pleiades eligible ancient-place dataset and item-level cleared museum assets; complete bounded thematic routes/collections/exhibits only, retain conditional 12/6/8 targets. No generalized encyclopedia/archaeological coverage before lawful source and coverage validation.
- ENF-01/02/03: versioned official year/rule/form inventory, reviewed example coverage, local property dossiers and real user-data workflows; no invented tax calculations or boundary certainty.
- HEL/PGK + LIT: canonical work/edition membership, rights, complete translations, review and output/illustrations first; no additional courses/collections until admitted complete sources and capacity, no duplicate corpus.
- CORE/WEB/LNX: complete original asset/control/help catalogues, actual installed platform capability and real published versions, no placeholder product/download or false certification.
All above are planning refinements of existing requirements. New production quantities are not claimed delivered. Existing HOLD on private PGK deletion unchanged; R4.1 closure is now an integrated obligation, not a separate activation prerequisite.

## Scoped GearWin implementation evidence — 2026-12-21
Source implemented in [feature/r5-healthcheck-presentation](https://github.com/gs-applabs/GearWin/tree/feature/r5-healthcheck-presentation), exact head [9ede513](https://github.com/gs-applabs/GearWin/commit/9ede51336a6cd5e85ebe5a71d022f0125d79d270), based on current R4.1 closure 1e6417e8c555a84fb2d9f58d5b6293bbcb1222a3. Two commits, seven files including tests and existing development workflow admission. Exact tree comparison confirms unchanged original board and region-manifest blobs. Reuses one BoardScanVisual with bounded same-image detail crop, existing grouped thermal snapshot and eight-stage checklist. No extra probes/continuous animation/renderer; explicit observed/unknown/failure states. Added eight test cases (five parameterized crop cases, shared-group, state transitions, layout). [Existing Windows development checks](https://github.com/gs-applabs/GearWin/actions/runs/50789560870) observed in_progress; no successful test/build or native screenshot claim at recording. Entire GW-01 remains incomplete until full source reconciliation and native acceptance. No master/7.5 merge or release; R5 global activation and PGK deletion HOLD unchanged.

## Verified Windows result and unified authority — 2026-12-21
Run 50789560870 completed with failure: 8/8 new scan cases PASS, approved asset test PASS, desktop 3002/3011 (9 failed), migration 117/117. The nine failures concern Bloatware routing/protection, clipping, updater layout and localization; native screenshot and full release gates remain open. R5 is now the sole active coordination standard; the old R4.1 obligations are carried forward without certification transfer. Later R4.1 source changes require exact reconciliation before merge. No new board or renderer.


---

## ΠΑΡΑΡΤΗΜΑ — PRODUCTION-AND-SOURCES.md

# R4.5 — Production, free-source admission and literary scale

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

**Feasibility plan originally drafted 2026-12-17; adopted under unified R5.0 on 2026-12-21.** This is a feasibility plan, not completed corpus acquisition or rendered output.

## 1. Mandatory admission for all applications
A proposal must have a sufficiently large, coherent deliverable, actual obtainable source bytes, clear intended redistribution and derivative rights, reproducible free toolchain, hardware/resource and time budget, an offline or sustainable free-provider path and a real end-to-end feasibility pilot. Free access alone is not public domain; no mandatory paid API/subscription. Do not circumvent limits, rely on free-trial credits or call small samples a finished product. For news/weather/markets use only lawful documented feeds and free tiers whose actual rate/coverage can sustain the planned feature; stale data labelled. For ENFIA use official legal sources and reviewed rule inputs only. For history use accessible source editions, dates, licenses and substantive coverage. For AI workflows local optional models need separately verified license, RAM/VRAM and quality; no free unlimited ChatGPT/API claim. If a candidate cannot pass, defer or redesign; never reduce a full collection to a token excerpt.

## 2. OPSIS Living Worlds — actual product
Six categories × four scenes = 24 complete gallery entries, with original design/geometry/materials or individually admitted freely licensed assets. Web reference pictures are not application assets. Existing Cinematic Engine remains runtime owner. Production routes: existing engine; if technically suitable, external Blender headless rendering of reproducible scenes (https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) and FFmpeg packaging (https://ffmpeg.org/documentation.html, https://ffmpeg.org/legal.html). No paid video generator dependency. FFmpeg build/codec licensing checked before redistribution. Blender CLI and ffprobe existence are verified documentation, not evidence of installed tools or GPU access. Do not rely on access to owner's RX7900 GRE or a paid render farm unless separately established and approved.

Per scene: native 3840×2160 static PNG/WebP, real 30–60s 60fps FHD video and UHD60 when required by admitted R4.1 contract, preview, fallback, editable source or engine scene recipe, versioned asset licenses and SHA256 manifest, gallery integration with offline playback, low-power fallback and resource budget. 30–60s at 60fps = 1800–3600 frames per video; inspect actual frame variation, frame timing, loop seams, artifacts, output resolution, codec and app playback. ffprobe https://ffmpeg.org/ffprobe.html checks stream/frame facts, not artistic quality. A static image with zoom is not equivalent to an animated world. Upscaled outputs explicitly labelled; lower tiers cannot replace required native quality. First certify one real end-to-end scene, then batch production, QA every scene; blocked hardware or render time explicitly reported. All 24 delivered before full pack credit.

## 3. Source registry — accessible candidates, not per-file rights clearance
| Source | Use | Conditions |
|---|---|---|
| https://github.com/PerseusDL/canonical-greekLit | Original Greek, TEI/CTS identifiers | Generally CC BY-SA 4.0 unless otherwise stated; per-file exceptions and attribution/share-alike |
| https://github.com/OpenGreekAndLatin/First1KGreek | Greek texts beyond classic canon; edition catalogue | CC BY-SA 4.0 repository; check individual edition headers; no claim complete surviving corpus |
| https://opengreekandlatin.github.io/First1KGreek/ | Author/work edition catalogue | Check actual XML and completeness |
| https://www.gutenberg.org/ebooks/authors/search/ | Author catalogue, original-language and historical edition discovery | US rights determination only; verify original language, edition, rights in distribution jurisdictions; duplicate translations/volumes not distinct works |
| https://www.gutenberg.org/policy/robot_access.html | Offline catalogue, lawful mirror acquisition | Bulk via official mirrors/catalogue, not automated main-site scraping |
| https://www.gutenberg.org/policy/license.html | Gutenberg text and trademark terms | Check item-level license; no assumption of global public domain |
| https://standardebooks.org/ | Clean English source editions and witnesses | US public domain scope; use individual free downloads/repositories; no reliance on restricted bulk services |
| https://standardebooks.org/contribute/collections-policy | Collection definitions | US status not global rights |
| https://fr.wikisource.org/wiki/Auteur:%C3%89mile_Zola | French original editions | Check proofread/validated state and edition rights; validate chapter completeness |
| https://fr.wikisource.org/wiki/Les_Rougon-Macquart/Liseuse | Zola cycle indexed by 20 novels | Candidate source list; acquire all bytes and review completeness before admission |
| https://en.wikisource.org/wiki/Sherlock_Holmes | Canon bibliography and source candidates | 4 novels/56 stories; verify individual full texts and rights |
| https://www.gutenberg.org/ebooks/31565 | Balzac work index | Index is not a full collection; original French sources required |
| https://eur-lex.europa.eu/eli/dir/2006/116/oj/eng | EU protection term | General life+70; check editions, translations, joint authorship, publication rules and destination jurisdiction |

Ancient Greek treebanks at https://universaldependencies.org/treebanks/grc_perseus/ and https://universaldependencies.org/treebanks/grc_proiel/ have NC licenses; do not make them a distributable product dependency without permission. Use only compatible data or original rules. Keep public-domain originals, CC BY-SA source editions and newly produced derivatives explicitly identified and license-compatible; avoid implying CC BY-SA data are public domain. No access to TLG or paid dictionaries required. Missing witnesses recorded; scans are fallback only when openly obtainable and OCR quality checked. Store raw immutable bytes, normalized text, catalogue edition IDs, source URI/version/hash, acquisition date, rights and attribution. Cache on lawful local storage, publish only rights-cleared content.

## 4. Famous author collections — PGK
Prioritize complete known series rather than eight arbitrary works. Admission after comparison against actual final R4.1 catalogue and source availability. New additions count only previously absent works; incomplete existing collections may be completed without duplicating books. No claim these are all absent or all original-language source files already verified.

First candidate waves:
- Jane Austen: six completed major novels (6); original English catalogue via Gutenberg/Standard Ebooks.
- Alexandre Dumas: Musketeer trilogy (3 works; multi-volume editions count once per work); original French edition discovery via Gutenberg and French Wikisource; verify coauthor rights.
- Émile Zola: Les Rougon-Macquart (20 novels), original French via Wikisource; national bibliography https://pret.bnf.fr/resources/631f3aa1ee368700016ce790.
- Arthur Conan Doyle: Sherlock Holmes (4 novels and 56 stories; 9 conventional book collections/volumes, 60 narratives, not 60 books); https://en.wikisource.org/wiki/Sherlock_Holmes and https://standardebooks.org/collections/sherlock-holmes/downloads (individual free editions as allowed).
- Balzac: La Comédie humaine (fix exact edition and membership, no invented count; Gutenberg linked index https://www.gutenberg.org/ebooks/31565 is discovery only; obtain French originals).
- Jules Verne: Voyages extraordinaires (fix approved complete bibliographic scope, original French; distinguish posthumous editions/rewrites).
- Charles Dickens: completed novels (fix scope, unfinished works separate); original English catalogue.
- Mark Twain: coherent Tom Sawyer/Huckleberry Finn cycle, fix bibliography and status of unfinished material.
- Other famous candidates after full source discovery: Victor Hugo, Maupassant, Poe, Shakespeare, Dostoevsky, Tolstoy, Chekhov, H. G. Wells, Jack London, Stevenson, Cervantes, Goethe, Grimm, Andersen. Not yet collection-level source verified.

EU general copyright life+70 computed from Jan 1 of following year; not universal guarantee. Under general rule author death through 1955 ordinarily clears term by 2026, but specific works, translations, editorial contributions, images and coauthors require separate checking. Public-domain original is not permission to copy a modern Greek translation. Prefer direct original-language Greek translation; if source is a historical translation, explicitly declare and only use as witness unless separately approved. Each admitted collection needs defined full membership, actual offline original bytes and rights before production. Deliver every work with Greek translation, full source comparison, complete editorial pass, cover/back cover and illustrations per approved specs, A5 and reader integration, rights manifest and installer/offline package. Never label partial corpus complete.

## 5. HELLENIKA and PGK — common translation/philology production factory
Do not defer any existing R4.1 translations to R4.5. After activation, shared tooling accelerates new approved scope; use existing reader, overlay, stable passage and corpus ownership. Avoid duplication of R260 recovery and all earlier accepted translations.

Stages:
1. Inventory whole work and source acquisition once. Compare witnesses, pin source edition, preserve raw bytes, count source words and unique canonical IDs, resolve headings/footnotes and missing sections before work dispatch.
2. Build contextual packets per work/chapter: source IDs and exact hash, surrounding paragraph context, genre-specific instructions, characters/names, established terms, prior accepted passages, ambiguity notes. Use source word/token budgets, not fixed passage counts (1500 short passages vs 1500 long ones differ greatly). No context truncation.
3. Translate directly from source into natural accurate modern Greek. Preserve meaning, negations, numbers, quotations, chronology, tone and paragraph mapping; explicit uncertain readings. Exact translation memory used only for same source + compatible context; fuzzy matches suggestions, never auto-accept. No translating from summaries or invented source.
4. Full primary philological review vs original of every passage, with separate style/readability check. Structural validation for 100%: missing/duplicate IDs, source hash, numbers/names, empty targets, language, placeholder strings, mismatched spans; heuristics flag, never certify semantics. Risk-ranked second review for poetry, rare vocabulary, difficult syntax, ambiguities, suspicious omissions and flagged passages; targeted corrections with evidence. No external editor assumed, and ChatGPT's second pass is not independent human certification.
5. Concurrency: nonoverlapping file/work leases; reserve IDs, use exact source and base head, checkpoints, append-only audit, atomic conflict-safe merge, re-read actual repo before every pass; a failed packet retries only failed work, not the entire book. Use existing sessions or explicitly authorized capacity, no assumption of background/subagent access. Local deterministic tools handle acquisition, segmentation, validation and packaging; AI sessions handle semantic translation and review. Optional offline model may assist only after license/hardware/quality acceptance; never require paid API.
6. Publish only complete works: 100% required source IDs, 100% translation, 100% primary review, all critical issues closed, book-specific QA, artwork, offline reader and export evidence. No certification inferred from CI or word count. Rights allowlist before redistribution; accepted edits integrated once.

Benchmark at least three representative works per library (short prose, long prose, challenging poetry/technical or stylistic text). Compare accepted source words/hour, reviewed source words/hour, tokens and cost per 1000 accepted words, error rates, rework and blocked passages. Proposed 2x accepted throughput target, not guaranteed; quality must be no worse on blinded comparison, zero known critical errors. Calculate actual projected corpus effort only after measured rate and exact outstanding words: hours = remaining source words / accepted words per hour; record translation, review and packaging separately. Do not promise 1500 reviewed sections or fixed sessions when corpus varies. Report works fully released, distinct source words accepted, independently measured review coverage, pending and blocked items; do not count raw AI output or repeated review as net-new.

## 6. Gate order
R4.1 full closure and owner approval -> R45-GOV-01 + GOV-04 -> LIT-01 -> LIT-02 -> LIT-03 -> LIT-04 -> HEL-03 and PGK-03 full production, with HEL-01 supporting. Reader extras after collection goals. Parallel independent cinematic lane UI-03 -> OPS-03 only after free-source/real execution feasibility. All other tasks must pass GOV-04. This is planning only; no implementation, rendering or book acquisition commenced.

## 7. GS Corpus Vault — persistent storage policy (owner amendment)
Use a single logical source cache contract for both libraries without moving or duplicating canonical reader ownership. A source acquisition must not recur when a verified local or GitHub object exists. Lookup sequence: (1) existing canonical R4.1 raw bytes/overlay and admitted R260 snapshot, (2) persistent local vault verified by SHA256, (3) GitHub manifest and exact rights-cleared source shard, (4) original authorized provider/mirror only if absent/corrupt or a new edition is explicitly approved. Cache hit performs zero external source requests. No blind latest-edition overwrite.

Suggested configurable root D:\\GS-App-Labs\\CorpusVault (example only; do not assume user's D: exists): raw/sha256, normalized, catalog, indexes, work-packets, accepted-overlays (references/backup only, not second canonical owner), manifests, backups. SQLite/FTS5 is a rebuildable search index; source of truth is immutable exact bytes and manifests. Each record: source URI, provider/version, source language, author/work/edition/passage ID, raw SHA256, normalized SHA256, byte length, chapter offsets, rights/jurisdiction, attribution, acquisition time and review state. UTF-8 plain text/TEI preferred, scans only if necessary. Keep original normalized vs raw distinction, stable paragraph references, no copyrighted modern translations. Deduplicate identical objects, not distinct editions. No unnecessary PDF/image/audio downloads.

Measured example: First1KGreek Zenodo snapshot of 2026-08-20 version 1.1.32401591783 is 292.5 MB compressed, CC BY-SA 4.0, https://zenodo.org/records/22033525. It is an example, not necessarily latest, not downloaded here; check per-file terms. Perseus and First1KGreek snapshot sizes must be measured before admission. Gutenberg official offline catalogue https://www.gutenberg.org/ebooks/offline_catalogs.html and mirroring https://www.gutenberg.org/help/mirroring.html; download only approved author collections and relevant text editions first, not entire mirror. Initial local text-only budget 20 GB proposed, actual free space and extracted sizes must be measured; separate budgets for artwork/video. No mandatory paid storage.

GitHub: keep small rights-cleared immutable text files/shards plus manifests and offsets, exact source references, review and delivery state. Prefer per work/chapter readable UTF-8 and 1–8 MiB upper shard planning target, smaller where connector read limits require; validate actual readback. Avoid huge binary archives, generated DB files and repeated full corpus copies in application Git history. GitHub ordinary Git blocks files >100 MiB; LFS can incur storage/bandwidth charges, no paid adoption without approval. https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits and https://docs.github.com/en/billing/concepts/product-billing/git-lfs. Rights-restricted material remains local only if lawfully acquired. No public private corpus, credentials or user data.

Durability and handoff: current chat has no access to the user's SSD and no guaranteed persistence of a temporary execution filesystem across sessions. A future local CLI/PowerShell importer (.NET 11 or existing Python build tooling) runs on an explicitly available machine; GitHub portable manifests and permitted source shards are the fallback accessible by current connected sessions. Before work, resolve exact source IDs and cache status; fetch only needed shards, reserve nonoverlapping ranges, persist checkpoint and accepted overlay atomically, write readback evidence. Recovery tests: missing shard, corrupt hash, interrupted download, duplicate edition, offline complete-work replay, conflict-safe parallel read. Target 100% offline replay for admitted works and zero source-network reads on cache hits, not a claim already achieved. Record storage actual bytes, number of acquisitions and cache hits. No new R4.5 development or bulk downloads before activation; existing R4.1 duties unchanged.

## 8. Branch-aware amendment (2026-12-17)
The [55-proposal review](BRANCH-DELTA-REVIEW.md) supersedes overlapping earlier proposals. LIT-01–04 extend existing PGK local recovery, bounded translation packets, source backlog, glossaries, replay and export; HELLENIKA already has pinned offline packs, translation deltas and editorial overlays. Do not implement new duplicate pipeline, database owner or R260 recovery. Current R260 manifest lists 322,818,484 bytes and 549 files, including already present Holmes, Verne, Dumas openings/preface and other existing works. Existing incomplete titles belong to R4.1, not R4.5 new credit. All suggested author cycles are candidate scope only after final catalogue subtraction and full legal source admission; Austen/Zola not proven absent. Existing cinematic batch.py, recipes and scenes remain production foundation; count only 24 truly new scenes after exact gallery inventory, not R4.1 rebuilds or duplicate weather/seasonal assets. No code, download, render or publishing started. 51 candidates/gates, four retired aliases; inactive until R4.1 closure.

## 9. Final cross-platform amendment
All content/production pipelines must remain portable across Windows x64 and Linux x64, using existing source owners and free tools, portable paths and deterministic hashes. Native Linux reader/desktop acceptance and OS-specific capability limits are governed by [LINUX-COMPATIBILITY.md](LINUX-COMPATIBILITY.md). 65 final-plan records; no execution before R4.1 closure. Earlier counts describe historical planning revisions only.


---

## ΠΑΡΑΡΤΗΜΑ — LINUX-COMPATIBILITY.md

# R4.5 FINAL — Native Linux compatibility strategy

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.


**FINAL PLAN / INACTIVE — 2026-12-17.** Owner requires Windows x64 AND broad Linux distribution compatibility for all active applications. This is a mandatory future delivery target, not a claim of existing compatibility. No R4.5 source implementation, builds, downloads, CI dispatch or releases until R4.1 fully closed and owner approval. Do not shift existing R4.1 obligations. All 51 retained candidates/gates plus 14 Linux packages = 65; four retired aliases remain historical. Linux port packages must reuse shared functionality and verify exact final R4.1 branch heads before any work.

## Exact source evidence
- [Opsis/Opsis.csproj @ 20d7d6a](https://github.com/gs-applabs/Opsis/blob/20d7d6a3fdcbb8eccb49db5da1727437a2ef33d1/Opsis.csproj): net11.0-windows10.0.19041.0; win-x64; WinForms/WPF, SkiaSharp.NativeAssets.Win32.
- [GearWin/wpf/OptimizerWpf/OptimizerWpf.csproj @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/wpf/OptimizerWpf/OptimizerWpf.csproj): net11.0-windows; WPF/WinForms, System.Management, LibreHardwareMonitor, TraceEvent.
- [GearWin/migration/GearWin.Migration.Cli/GearWin.Migration.Cli.csproj @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/migration/GearWin.Migration.Cli/GearWin.Migration.Cli.csproj): net11.0 portable migration CLI.
- [GearWin/.github/workflows/linux-distros.yml @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/.github/workflows/linux-distros.yml): existing Debian 12/13, Fedora 42, Arch, openSUSE Tumbleweed, Alpine 3.21 containers; not native GUI certification.
- [GearWin/tools/ci/distro-test.sh @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/tools/ci/distro-test.sh): actual package-manager and loop-device/Partclone test commands; no CI run verified here.
- [OpsisMediaSuite/package.json @ 04053b4](https://github.com/gs-applabs/OpsisMediaSuite/blob/04053b4685f27fdbbec587513080a2ca58559506/package.json): Electron dist script --win.
- [OpsisMediaSuite/native-player/Opsis.NativePlayer.csproj @ 04053b4](https://github.com/gs-applabs/OpsisMediaSuite/blob/04053b4685f27fdbbec587513080a2ca58559506/native-player/Opsis.NativePlayer.csproj): net10.0-windows, WinForms, DirectShow, VideoLAN.LibVLC.Windows; reconcile .NET11 in R4.1 if required.
- [Kombos/Kombos.csproj @ 05e6616](https://github.com/gs-applabs/Kombos/blob/05e6616daea85bf5dda17f63528f13e5f9b4c4a3/Kombos.csproj): net11.0-windows WPF/WinForms/System.Speech.
- [OpsisNewsCrawler/src/OpsisNewsCrawler.Core/OpsisNewsCrawler.Core.csproj @ 2119170](https://github.com/gs-applabs/OpsisNewsCrawler/blob/2119170739ea392196003b1b9bbec6cf19877e4c/src/OpsisNewsCrawler.Core/OpsisNewsCrawler.Core.csproj): net11.0 portable core.
- [OpsisNewsCrawler/src/OpsisNewsCrawler.App/OpsisNewsCrawler.App.csproj @ 2119170](https://github.com/gs-applabs/OpsisNewsCrawler/blob/2119170739ea392196003b1b9bbec6cf19877e4c/src/OpsisNewsCrawler.App/OpsisNewsCrawler.App.csproj): net11.0-windows; WinForms.
- [san-shmera/src/Chronikologio.Core/Chronikologio.Core.csproj @ b2bad60](https://github.com/gs-applabs/san-shmera/blob/b2bad60173baada2065bcb06a6e8c84c42fc8a7b/src/Chronikologio.Core/Chronikologio.Core.csproj): portable net$(ChronNet) core; AstronomyEngine.
- [san-shmera/src/Chronikologio.Wpf/Chronikologio.Wpf.csproj @ b2bad60](https://github.com/gs-applabs/san-shmera/blob/b2bad60173baada2065bcb06a6e8c84c42fc8a7b/src/Chronikologio.Wpf/Chronikologio.Wpf.csproj): Windows WPF host, separate core and ICS.
- [EnfiaPro/EnfiaPro.csproj @ 65a8c62](https://github.com/gs-applabs/EnfiaPro/blob/65a8c628805f065a68fc02cc71b0082b9f277d6f/EnfiaPro.csproj): net11.0-windows WPF; ClosedXML, Docnet.Core.
- [HELLENIKA/Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj @ 0df1fc1](https://github.com/gs-applabs/HELLENIKA/blob/0df1fc10e89c525b3cdd3363bb43fea1860b8865/Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj): net11.0-windows WPF; Imazen.WebP.NativeRuntime.win-x64.
- [Pagkosmia-Logotechnia-App/PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj @ 0610be1](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/blob/0610be1909dd153d62911c41c3f7b51ebe487e3d/PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj): net11.0-windows WPF; win-x64, WebView2.
- [Opsis.UI-public/src/Opsis.UI.Wpf/Opsis.UI.Wpf.csproj @ 0d8b077](https://github.com/gs-applabs/Opsis.UI-public/blob/0d8b077a347b5f3ef2e53f4a1c97de925e229646/src/Opsis.UI.Wpf/Opsis.UI.Wpf.csproj): net11.0-windows WPF.

The preceding 541 branch inventory and 22 tree reads were targeted, not exhaustive; HELLENIKA tree truncated. No current Linux build/GUI/CI status claimed. Existing GearWin Linux workflow is migration and recovery coverage, not Linux desktop support. No unlocated product exempted.

## Architecture
One portable core per product plus platform adapters; keep existing Windows x64 host and frozen ABI. Prefer net11.0 for portable .NET code; reconcile existing exceptions via R4.1. Use open-source Avalonia (not mandatory commercial XPF) for Linux front ends where WPF/WinForms currently used; reuse semantic OPSIS.UI tokens, styles, assets and controls contracts, not WPF binaries. Existing Electron Media Suite stays Electron. Pin stable supported versions and check native dependencies, license, package CVEs, X11/Wayland and accessibility. No compulsory cloud, Wine, remote Windows VM, proprietary runtime or paid subscription. Linux functionality uses actual platform capabilities: Windows-specific features cannot be falsely presented as Linux equivalents. Preserve app identity, data schema, offline corpus, update integrity and local-first user consent. Distinguish Linux-specific feature equivalents vs unsupported vendor/OS APIs. ARM64 is optional separate architecture target after x86_64; no assumption that all distros support all CPU architectures.

## Distribution and certification matrix
| Family | Representative target distros (supported versions pinned at activation) | Delivery / test |
|---|---|---|
| Debian | Debian, Ubuntu LTS, Linux Mint, Pop!_OS, Kali | Flatpak, AppImage/portable, DEB where useful; real desktop test |
| RPM | Fedora, Rocky/AlmaLinux, RHEL-compatible | Flatpak, AppImage/portable, RPM where useful |
| Arch | Arch, Manjaro, EndeavourOS | Flatpak, AppImage/portable, admitted package recipe |
| SUSE | openSUSE Leap/Tumbleweed | Flatpak, portable/RPM where compatible |
| musl | Alpine | Native linux-musl-x64 only with all native dependencies; otherwise verified Flatpak or explicit blocked capability |
| Immutable/Nix | Fedora Silverblue/Kinoite, NixOS, SteamOS | Flatpak or verified Nix/system-native packaging; system helper only via approved native mechanism |
| Other | Gentoo, Void, Slackware, other derivatives | capability-based portable builds and explicit best-effort until tested |

Flatpak primary for ordinary sandboxable apps; AppImage and portable archive fallback on compatible distro/ABI; no disabling sandbox. Privileged system operations or shell integration require distro-native, separately consented minimal helper with policy, audit and rollback, not broad root execution inside Flatpak. AppImage/Flatpak do not guarantee every distribution/version, architecture or compositor. Use XDG base dirs, portals, MIME/desktop integration, Secret Service or safe fallback; keep per-platform artifacts, SHA256 and signed release manifests. No unsafe permission bypass. Test current supported releases, X11/Wayland, GNOME/KDE, Xfce/Cinnamon, additionally admitted desktops. Distinguish container userland tests from real GUI/VM and physical GPU/audio/monitor tests. Every release has per-app per-version matrix with states tested-pass / tested-fail / blocked / untested / OS-specific. Universal compatibility is an engineering target across supported modern Linux families, not mathematically provable all past, future or arbitrary custom distributions. Retain all supported Windows functionality and test regressions. Free CI quotas and actual VM/GPU availability must be established before scheduling. No paid infrastructure without approval.

## Work packages (14)
### R45-LNX-01 — Cross-platform architecture and capability contract
Extract only portable logic into net11.0 libraries, preserve Windows UI and APIs behind explicit OS providers. Inventory all native dependencies, architecture, filesystem, privileges, licenses, and existing Linux paths. Define capability matrix per product/desktop/distro; every feature must be native equivalent, portable, explicitly OS-specific, or blocked. Native Linux desktop apps, no mandatory Wine/VM or paid service.

Acceptance: Build and run shared-core tests on Windows and Linux; no Windows API reachable on Linux; existing Windows API/ABI and data preserved. Exact baseline source and capability inventory approved before ports.

Dependencies: R45-GOV-01, R45-GOV-04.

### R45-LNX-02 — OPSIS.UI Linux design adapter
Add open-source Avalonia adapter on existing shared semantic tokens/assets; preserve WPF/WinForms ABI and Electron CSS. X11 and Wayland capability gates, typography, polytonic Greek, keyboard, accessibility, DPI, reduced motion and themes. No paid XPF dependency; pin compatible stable Avalonia and verify package licenses.

Acceptance: Real Linux controls/host and shared design tests, accessible keyboard/screen-reader smoke, mixed DPI and Wayland/X11 tests. No second design owner.

Dependencies: R45-LNX-01.

### R45-LNX-03 — Cross-distro packaging, updates and local integration
Flatpak primary for ordinary sandboxable desktop apps, AppImage and portable tar.zst fallback where compatible; DEB/RPM where useful, Arch/Nix recipes as admitted. Self-contained .NET linux-x64 and native matching libraries; musl/Alpine native targets only if dependencies support them, otherwise verified Flatpak or documented alternative. XDG dirs, desktop entries, portals, MIME, secrets, signed manifests and rollback. Privileged shell/system agents installed separately, not privileged Flatpaks; no sandbox disabling.

Acceptance: Real packages installed, launched, updated, rolled back and uninstalled on tested target families. Secure offline/portable path, dependency and license checks, no unapproved network/privilege; truthful per-platform catalog.

Dependencies: R45-LNX-01.

### R45-LNX-04 — Linux compatibility and Windows regression matrix
Use existing GearWin distro test workflow as evidence and reuse compatible patterns, not desktop certification. Container tests for cores/package managers, VM or actual desktop tests for GNOME/KDE/Xfce/Cinnamon and Wayland/X11. Current supported x86_64 versions of Debian/Ubuntu, Mint/Pop!_OS, Fedora/RHEL-family, Arch/Manjaro/EndeavourOS, openSUSE, Alpine, NixOS and immutable systems. Gentoo, Void, Slackware and derivatives via capability-based tests and community tier. ARM64 optional follow-on only after dependency audit; no x86_64 package claim on ARM. Free CI limits and local VM capacity verified.

Acceptance: Versioned public compatibility table per app/distro/desktop/architecture; actual results with exact SHA and artifact. Windows full regression, Linux native install/run/core functionality, accessibility, permissions, offline, update and rollback. Untested listed separately; no blanket claim all distributions certified. No privileged tests on personal disks.

Dependencies: R45-LNX-01, R45-LNX-03.

### R45-LNX-05 — OPSIS Linux personalization and desktop adapters
Reuse gallery, wallpapers, widgets, layouts, themes, portable preferences and scene assets. Native adapters for GNOME/KDE and Xfce/Cinnamon; support desktop APIs, XDG portals, D-Bus and compositor-approved protocols. X11 window operations only where permitted; Wayland capability checks, no arbitrary global input interception. Windows-only Aero/DWM, Explorer shell replacement, Windhawk, Windows Start/taskbar stay Windows; equivalent Linux launcher, desktop widgets, file collections and native appearance where supported. No replacing Linux compositor or desktop shell by default.

Acceptance: Install actual Linux desktop app, apply/revert wallpapers/themes and widgets on admitted desktops; verified differences for live wallpaper/tiling/shortcuts; no breakage of compositor, session or native settings. Existing R4.1 shell work unchanged.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-06 — GearWin Linux system care
Extend existing portable migration CLI and recovery tooling plus existing linux-distros workflow. Linux provider for health via procfs/sysfs/hwmon/SMART when available, logs via journald or distro equivalent, package updates via apt/dnf/pacman/zypper/apk and admitted others, disk usage, cleanup, process and backup management. Polkit/explicit elevation, distro-native package manager locks and rollback capability. Registry, ViVeTool, Windows Defender and Windows drivers remain Windows-only; equivalent Linux functions where feasible, no unsafe kernel or package writes.

Acceptance: Real Linux GUI and read-only diagnostics in all admitted families; privileged actions isolated, consented, tested in disposable VM/loop disks, safe failure when unsupported. No false backup/restore or performance claims; existing migration/recovery functionality reused.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-07 — Media Suite native Linux packaging and audio/video providers
Retain Electron renderer, Node portable modules and creative tools. Add Linux build targets, Linux FFmpeg and LibVLC/portable playback provider, PipeWire/PulseAudio routing, device detection, MPRIS, native file dialogs and audio permissions. DirectShow, Equalizer APO and Windows native player remain Windows; no mandatory system-wide DSP or codec without rights/availability. Keep existing session owner.

Acceptance: Play real local audio/video, convert formats, sync subtitles, photo edits, collage and export on tested Linux systems, verify codecs and audio endpoints; package sandbox preserved. Windows native playback regression.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-08 — Kombos Linux agent workspace
Extract portable gateway, projects, presets and usage logic; Avalonia front end. Replace DPAPI with Secret Service/KWallet when available or user-controlled encrypted store, System.Speech with admitted local speech provider, Windows shell/Office integration with capability-based equivalents. Respect plugin platform and consent; no mandatory cloud.

Acceptance: Local/remote approved model workflows, projects, secure storage, plugin failure handling and explicit permissions tested; no cross-OS secret leakage.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-09 — News Crawler Linux reader and desktop integration
Reuse existing net11.0 core, providers, archive, caches and feed contracts. Avalonia desktop and optional ticker/notification/tray adapters via desktop-approved APIs; portable HTTP, storage and WebView alternative only if needed. No Windows taskbar emulation claim.

Acceptance: Actual feed/weather/markets using admitted free sources, archive, refresh, notification and offline fallback across tested desktops; no invented provider data.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-10 — Chronikologio Linux cultural calendar
Reuse existing portable core, ICS, cultural atlas and museum data. Avalonia desktop, portable fonts/render/export, native notification and calendar integration where supported; Linux plugin adapter shares feed contract.

Acceptance: Real offline calendar, Greek/Cyprus holidays, historical content, atlas/museum, ICS, timezone and locale on Linux, existing data integrity and rights preserved.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-11 — HELLENIKA / ancient Greek literature Linux reader
Reuse existing canonical corpus and translation/editorial tooling. Extract portable reader/services, Avalonia and Linux-compatible WebP/PDF/font rendering, polytonic search, parallel text, annotations, A5 export and installer content packages. If Ancient Greek Literature is a distinct product/repo, locate exact owner under LNX-14; do not assume or duplicate it.

Acceptance: Actual full rights-cleared corpus offline, Greek/polytonic typography, search, translation alignment, notes, exports and installed content gauges match Windows, no missing works or placeholder data.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-12 — World Literature Linux reader
Reuse canonical public reader corpus, exact R260 recovery and existing publication/translation tooling; share portable reader infrastructure with HELLENIKA where already compatible. Avalonia/Linux rendering, portable alternative to WebView2, annotations, complete collection updates and offline A5/EPUB where already approved. No second private/public corpus owner.

Acceptance: Actual rights-cleared corpus and complete collections readable/exportable offline, source and translation hashes, bookmarks round trip, fonts and pagination validated against Windows.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-13 — ENFIA Pro Linux desktop
Extract existing tax/E9 rules, calculator, legal source library and project model; Avalonia UI, Linux-compatible PDF/OCR/Excel paths and secure local file handling. No separate calculator, no invented rules, no automatic AADE submission; owner publication gate preserved.

Acceptance: Identical deterministic tax results for same reviewed rule versions/input, actual E9 imports/exports and document reading with Greek text; legal and owner approval still required.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-14 — Remaining application discovery and Linux scope
Locate exact repository, ownership and current product scope without assuming it is absent or complete. Windows-specific ERP desktop automation cannot be mirrored natively if vendor lacks Linux client/API: deliver approved portable scheduling/import preparation, supported vendor API or Windows bridge as applicable, explicitly mark remote Windows dependency; no fake native SoftOne runtime. MotionDesk reuse existing cinematic owner where appropriate. Apply same universal Linux admission to any recovered active product, no archive reactivation.

Acceptance: Exact source and vendor/platform evidence, owner-approved product-specific Linux capability and acceptance matrix; if unlocated or vendor-restricted, explicit blocked state, not silent exemption or completion. No new product without owner approval.

Dependencies: R45-GOV-01, R45-GOV-04.

## Delivery sequence
After R4.1 acceptance: GOV-01/GOV-04 and LNX-01/LNX-14 baseline & feasibility; LIT-01–04 editorial throughput remain first content priority (portable Python/.NET tooling can run independently). LNX-02/03/04 shared platform & test infrastructure. Parallel low-dependency ports: News Crawler, Chronikologio and Media Suite; HELLENIKA and PGK reuse shared reader and preserve all corpus work; Kombos and ENFIA; OPSIS and GearWin require deepest OS adaptation. All product ports mandatory, no partial feature disguised as parity. Existing 51 tasks acquire platform disposition. Final acceptance per app includes Windows regression and native Linux artifact evidence; existing R4.1 owner and legal/corpus rights gates preserved. No promised duration or certification percentage before implementation.

## Technical references (free public documentation)
- https://docs.avaloniaui.net/docs/supported-platforms
- https://docs.avaloniaui.net/docs/platform-specific-guides/linux
- https://learn.microsoft.com/dotnet/core/install/linux
- https://github.com/dotnet/core/blob/main/linux.md
- https://www.electron.build/docs/targets/
- https://docs.flatpak.org/en/latest/available-runtimes.html
- https://docs.flathub.org/docs/for-app-authors/runtimes

No claim that any framework by itself covers all Linux systems; verify exact versions, licenses and dependencies at activation. Unlocated SoftOne/MotionDesk and any distinct Ancient Greek Literature repository remain explicit discovery blockers.

## Native capability coexistence amendment (2026-12-17)
The [common native OS owner contract](NATIVE-OS-COEXISTENCE.md) applies equally to Linux. Prefer verified desktop/compositor-native capability or explicit GS alternative, never simultaneous conflicting owners. Native package manager, audio stack, portals and desktop session remain authoritative where applicable. Disjoint ownership must be proven, not assumed; Wayland fallback is documented and safe. Respect current user preference and third-party components; no forced takeover. Actual distro/desktop tests, crash recovery and matched resource budgets mandatory. No change to 65-package count or inactive status.


---

## ΠΑΡΑΡΤΗΜΑ — NATIVE-OS-COEXISTENCE.md

# R4.5 — Native OS integration, ownership and conflict prevention

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.

**Mandatory owner amendment, 2026-12-17. FINAL_PLAN_INACTIVE.** Applies to all 65 records; no added executable packages, no R4.1 work moved or delayed, no runtime changes/CI dispatch. No auto activation. Native Windows and native Linux capabilities must coexist with GS features using explicit resource ownership, not two engines on the same resource. At activation and before every feature release, reassess new stable/preview OS features and relevant upstream incidents. Future native functionality may require redesign, delegation, optional extension, or retirement of redundant GS backend only after tested parity and explicit decision. Preserve unique GS content, customization and alternative provider.

## Source and maturity ledger
| Capability | Evidence as of 2026-12-17 | Classification / decision |
|---|---|---|
| Video/live wallpaper | [Windows Central 2025-09-20 report](https://www.windowscentral.com/microsoft/windows-11/microsoft-is-finally-bringing-native-video-wallpapers-to-windows-11-15-years-after-windows-vistas-dreamscenes), [TechPowerUp report](https://www.techpowerup.com/341222/windows-11-revives-dreamscene-with-live-video-wallpapers-returning), reported flag 57645315 on specific preview builds 26120.6690/26220.6690 | Reported experimental; exact build/rollout unknown on user machine. Do not enable flag automatically, no production dependency. |
| Video wallpaper flag not working despite success | [Microsoft Community Hub 2026-01-27](https://techcommunity.microsoft.com/discussions/windowsinsiderprogram/issue-with-enabling-dynamic-wallpaperfeature-in-windows11-canary-build/4489948) | Community observation, not official API/support. |
| Store motion wallpapers, DayNightWallpaper/VideoWallpaper theme sections | [Windows Latest 2026-12-12](https://www.windowslatest.com/2026/12/12/windows-11-is-quietly-getting-a-vista-feature-back-and-its-not-gadgets-as-animated-versions-of-its-new-wallpapers-just-showed-up-in-the-microsoft-store/) reports Store sightings 10–12 Dec and undocumented INI sections | Observed/reported only; public theme documentation does not establish support. No general stable availability or supported integration API established. |
| Static wallpaper position/color/slideshow | [IDesktopWallpaper](https://learn.microsoft.com/en-us/windows/win32/api/shobjidl_core/nn-shobjidl_core-idesktopwallpaper), [theme file format](https://learn.microsoft.com/en-us/windows/win32/Controls/themesfileformat-overview) | Documented capabilities; never interpret static SetWallpaper success as video support. |
| Start/taskbar | [Microsoft 2026-05-15](https://blogs.windows.com/windows-insider/2026/05/15/improving-windows-quality-making-taskbar-and-start-more-personal/) position and Start settings, [2026-12-04](https://blogs.windows.com/windows-insider/2026/12/04/announcing-new-builds-for-4-december-2026/) improved autohide rollout | Official preview announcements; verify actual stable availability, functional scope and API per installed build. |
| Native shell/Widgets/Run/File Explorer | [Microsoft 2026-07-31](https://blogs.windows.com/windows-insider/2026/07/31/windows-quality-an-update-on-the-commitment-we-made-in-march/) and [2026-12-14](https://blogs.windows.com/windows-insider/2026/12/14/announcing-new-builds-for-11-december-2026/), [2026-12-16](https://blogs.windows.com/windows-insider/2026/12/16/announcing-experimental-build-for-16-december-2026/) | Watchlist; no presumed API or general deployment. |
| Feature flags | [Microsoft Insider 2026-04-10](https://blogs.windows.com/windows-insider/2026/04/10/improving-your-windows-insider-experience/), [ViVe project wiki](https://github.com/thebookisclosed/ViVe/wiki/Which-features-can-ViVeTool-toggle%3F/e55ddf89d2fc504520d07bfebada363bacb63866) | Official experimental settings preferable where available; successful ViVeTool request != actual feature. No new flag writes, no automatic resets of others' flags. |
| WorkerW compatibility risk | [Lively #2695](https://github.com/rocksdanister/lively/issues/2695), [#3193](https://github.com/lively-community/lively/issues/3193) | Third-party reports of refresh/crash and icons obscured; regression test scenarios, not claims OPSIS has same bug. |
| Platform probes and update holds | [Windows version-adaptive apps](https://learn.microsoft.com/en-us/windows/apps/develop/testing/version-adaptive-apps), [API-set availability](https://learn.microsoft.com/en-us/windows/win32/apiindex/detect-api-set-availability), [Release Health](https://learn.microsoft.com/en-us/windows/release-health), [safeguard holds](https://learn.microsoft.com/en-us/windows/deployment/update/safeguard-holds) | Probe documented APIs and actual functionality; build alone insufficient; never bypass holds. |

## Existing code owners — extend, don't replace
OPSIS observed develop/3.6.0.3800 head 9433508c981209199fa3024c066df03f531898af:
- [ShellAuthorityManager.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Services/ShellAuthorityManager.cs) blob e1965d8615c63cc65145f98cad9c2ee5fe7177cc: alternate native styling/companion taskbar admission, persisted pending journal, update guard, generation release.
- [DesktopWallpaperReader.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Services/DesktopWallpaperReader.cs) 46782d9c: native position/color with reviewed expected-state changes.
- [WallpaperInterop.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Widgets/WallpaperInterop.cs) aebaa344: WorkerW attachment and liveness, classic/raised desktop handling; private shell behavior is fragile.
- [WallpaperWindow.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Widgets/WallpaperWindow.cs) a1fd40c: wallpaper bridge, audio/GPU/pointer subscriptions, disposal.
- [NativeShellThemeBridge.Typed.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Services/NativeShellThemeBridge.Typed.cs) 630daea0: serialized reviewed writes and backup.
- [HotkeyManager.cs](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/src/Widgets/HotkeyManager.cs) 448b0c38: registration failure, conflict history, probe. Success does not establish no foreground Office shortcut conflict.
- [NATIVE-SHELL-PARITY.md](https://github.com/gs-applabs/Opsis/blob/9433508c981209199fa3024c066df03f531898af/docs/NATIVE-SHELL-PARITY.md) explicitly leaves native compile/owner handoff/runtime/physical acceptance open; remains R4.1.
GearWin claude/gearwin-7.5-sync01 head 998ab9c0d77f864d15d935cbef4f1b2183691ef9:
- [ViveToolService.cs](https://github.com/gs-applabs/GearWin/blob/998ab9c0d77f864d15d935cbef4f1b2183691ef9/wpf/OptimizerWpf/Services/ViveToolService.cs) 10eca5bd: build-bound read-only observations, unknown/mixed states, transaction outcomes.
- [ViveFeatureDependencies.cs](https://github.com/gs-applabs/GearWin/blob/998ab9c0d77f864d15d935cbef4f1b2183691ef9/wpf/OptimizerWpf/Services/ViveFeatureDependencies.cs) 4e54245a: do not automatically disable shared IDs.
Reuse these owners and existing WindowsUpdateGuard, recovery journals, audio ownership gate and shared platform contract. A shared versioned capability/ownership *contract* is not a new resident daemon or rival controller. Final baseline audit required; source presence not runtime certification.

## Capability and owner contract
Persist per capability: stable capability ID; native/GS/third-party provider IDs; exact OS edition/build/UBR/arch/channel, shell generation, relevant policy, device/driver/runtime and desktop session; evidence source/date and maturity (documented stable, documented preview, observed experimental, unsupported, unknown); actual probe result; current owner and requested preference; scope (user/session/display/device or system-wide); whether disjoint scopes are actually supported; limitations, dependencies, known issues; resource budgets; recovery state; reassessment trigger and redesign disposition. Use documented read-only APIs and non-invasive observation first. Build/flag/store presence alone is not functional proof; do not treat lack of detectable evidence as absence. No private API integration or undocumented theme writes in production. Preview experiments are explicit separate isolated VM opt-in, not prerequisite for regular users. No forced reboot/Explorer restart or automatic Insider enrollment.

User modes: Auto (respect existing owner and explicit saved preference; native preferred for new configuration only after verified supported parity), Windows/native, GS App Labs, Off (stop GS contribution, preserve unmanaged OS state). Optional third-party owner read-only observation. If native available only through Windows UI, offer open Settings and user-performed handoff, no fabricated programmatic toggle. No automatic migration to newly detected feature or forced disabling of native/third-party components; show differences, request consent if a takeover changes state. Unknown/conflicting owner => hold GS overlay, release GS resources and preserve actual user state; fallback to static only with authorized safe path. No default automatic re-enable of failed engine.

Per exclusive resource, serialize transitions across participating GS processes with authenticated scope-specific lease/IPC, bounded wait, crash-safe journal, generation/version compare and idempotent release. Cooperative leases do not control Windows/third-party processes; re-observe actual resource, avoid taking over if owner cannot be verified. Snapshot relevant settings only, compare before mutation; stop old GS owner, confirm released timers/processes/handles/audio/GPU/subscriptions, then request native/GS admission, apply verified setting and re-read actual state. If native cannot relinquish or is externally changed, do not start GS owner. Never kill unrelated processes or clear unknown flags. Rollback only transaction-owned changes if current state still matches transaction output; if not, preserve external changes and hold with actionable recovery. Do not restart-loop after a crash. Safe startup with pending/corrupt journal; static/native user desktop remains accessible. Per-monitor coexistence only if proven disjoint and no shared global compositor/resource conflict; default one owner for wallpaper session.

## Wallpaper example
Content production (Cinematic Engine, 2K/4K assets, gallery, previews) stays independent of playback. Native mode: only verified supported OS playback, or user-driven native Settings, GS renderer/WorkerW/video decoder/WebView/audio and wallpaper refresh timers for that resource are stopped/released; gallery can be opened on demand, no second background player. GS mode: existing owner provides unique realtime weather/3D/audio-reactive features when authorized and native playback has been safely relinquished. Do not assume native can render interactive scenes or support all codecs/multi-monitor/pause policies. Static mode: documented native still-image provider and no live GS renderer. Hybrid content-authoring/export allowed while Windows plays, but not simultaneous renderers on same resource. If native feature matures, compare codec/HDR, monitor/virtual desktop behavior, battery/fullscreen, recovery, actual idle/active power. Delegate common video playback when safe; retain GS advanced scene engine and user choice. Reuse existing asset IDs and compatible export rather than regenerate gallery. Preserve previous user wallpaper on failure where transaction still owns state.

## Overlap inventory (apply per relevant capability, no assumed support)
| Scope | Native/GS collision prevention and redesign review |
|---|---|
| OPSIS Start/taskbar/dock/Explorer/tabs/context menus/virtual desktops/tiling | Existing shell authority; if native adds exact feature, delegate or isolate GS unique functionality. One hook/styler per surface; do not stack Windhawk/Rainmeter/GS replacements on same target. Respect user-installed tools. |
| Themes, Aero/materials, day-night, accessibility | OS owns documented effects when selected; no double compositing/styling, no repeated registry changes. Respect high contrast/reduced motion. Aero restoration remains app-specific when native parity absent. |
| Widgets/weather/notifications/search | One data/cache owner per feed among GS apps; native widgets can coexist only as distinct surfaces without redundant GS polling or duplicate alerts. OS-provided alerts/notification transport where supported. No assumption native feeds expose data APIs. |
| GearWin updates/drivers/cleanup/security/power/schedules | Native servicing, security and scheduler remain OS owners; GS orchestrates supported actions, never two mutation engines, no competing power policies or repeated writes. ViVeTool single GearWin owner; no security/safeguard bypass. |
| Media Suite audio/video/codec/DSP | One chosen output/DSP path for overlapping effects; do not stack identical processing with Windows or third party. Reuse existing media audio ownership contract; native decode may be selected if actual support and quality. |
| All shortcuts, clipboard, OCR, capture, speech, search, backup | Prefer explicit feature-level selection or complement native UI; app-local shortcuts by default, avoid Windows/Office365 reserved/common foreground shortcuts even if global registration succeeds, check installed app conflicts where feasible, user remap/unregister. No broad key hooks, duplicate clipboard watchers, automatic native changes or duplicate backup schedules. |
| Linux | Equivalent native desktop/compositor/package/audio/portal ownership; Wayland no undocumented workaround, distro native package manager remains owner. Linux capability matrix updated independently. |

## Monitoring and acceptance
Release-cycle research checklist: official Windows release health, Insider Blog/Learn, SDK/API and feature flags docs; ViVe project, build-specific community evidence (Windows Latest/Central, Microsoft Community, GitHub issues, relevant forums); record date/actual event, precise build/channel and source URL, corroborate rumors separately. Trigger review on new feature/KB/driver/shell/desktop release or incident; do not promise unattended monitoring without configured task. Offline app consumes versioned reviewed capability manifest; no mandatory continuous polling or new cloud backend. Re-probe after relevant OS build/UBR, feature/setting change, Explorer restart, logon/resume, display/GPU topology change; debounce event-driven; cache immutable evidence only, invalidate stale facts. Quarantine incompatible paths until reviewed. Do not bypass safeguard holds.

Test native-only / GS-only / Off / Auto / third-party conflict / unknown owner; concurrent GS launches and requests; external Windows Settings change mid-transaction, failed release/admission, crash at each journal stage, rollback with external mutation, upgrade/downgrade/feature rollback, Insider vs stable, sleep/resume, Explorer restart, GPU driver reset, multi-monitor/DPI/virtual desktops, full-screen game/battery saver, accessibility and shortcut conflict with Windows/Office. Measure matched baseline CPU, GPU decode/render, RAM/VRAM, process/handle/thread count, energy when instrumented, frame pacing and crash logs. No overlapping active GS engine, leaked timer/subscription/decoder or repeated native writes in relevant scopes. Native energy/performance advantage must be measured, not presumed. Do not claim universal zero crashes; block regression/repeated crash loop and unresolved ownership conflicts. Actual Windows VM and physical GPU where needed; equivalent Linux test matrix; screenshots and runtime/process evidence, exact SHA/build and documented limitations. Stable admission only after actual proof. Every affected task records redesign decision: retain, delegate, extend, isolate, retire redundant backend after approved migration, or defer. Unaffected task records not applicable with rationale. No count inflation.


---

## ΠΑΡΑΡΤΗΜΑ — PGK-MIGRATION-AUDIT-20261221.md

# Παγκόσμια Λογοτεχνία — Final branch-tip migration audit, 2026-12-21

## Scope and verdict

Retain public `gs-applabs/Pagkosmia-Logotechnia-App` (repository ID 1476362580). Retire private `gs-applabs/Pagkosmia-Logotechnia` (ID 1473506651) only after the remaining preservation/disposition gate. No deletion performed.

- Old main commit: `b60e40500cc3e5ed6bed8c72f4a096b294b7b2f3`; public main was inspected directly through the GitHub tree API.
- Old main: 828/833 file entries match a Git blob hash in public main (99.40%). Four of the five exceptions are old translation-candidate variants preserved exactly on public archive/migration branches. Consequently 832/833 old main file entries are preserved exactly on at least one visible public branch tip (99.88%).
- Historical migration ledger dated 2026-12-15: all 286 previously identified residual hashes now exist on public main.
- All 11 old and 13 public visible branch-tip trees examined, with no truncation reported. The old branch-tip hashes absent from public main were checked against all remaining public tip trees. This is branch-tip content coverage, not a proof of complete Git commit ancestry, tags, LFS object payloads, release attachments, runtime equivalence or editorial certification.
- Seven distinct old blob versions at six paths remain unmatched across public branch tips: two versions of an old private recovery workflow; one persistent-cache workflow; four private R260/R80 recovery/index metadata files. No unmatched translation-candidate hashes remain. These historical operational records require preservation in an owner-controlled private/offline backup, not automatic publication. Their runtime necessity is not established by this hash audit.

## Release retention gate

The private repository still lists 11 releases and 45 assets totaling 3,939,235,657 bytes (~3.94 GB decimal); the public repository lists zero GitHub releases at observation. The assets may overlap content or exist in local backups, but no verified binary copy/restore has been established. A file inventory or JSON manifest is not a binary backup.

## Required final disposition

1. Preserve and verify an authenticated mirror of all old refs and history, plus LFS payloads if used, all release attachments and metadata, and relevant issue/PR material. Verify archive checksums and test restoration.
2. Preserve the seven unmatched historical blobs privately; only move lawful, necessary material to the public repository after review. Do not copy private records or overwrite current code merely to force identical hashes.
3. Recheck current public branch, release/download references and build compatibility; record any explicitly approved obsolete asset disposition.
4. Delete ONLY repository ID 1473506651 after backup/disposition verification, retain public ID 1476362580 and verify its accessibility afterward. The current connector has no repository-delete or binary-release-transfer operation, so the deletion and archive transfer remain blocked.

The branch-tip audit is complete for the visible snapshot. Repository-retirement certification is not complete. No claim of 100% migration of historical Git objects or release binaries.

