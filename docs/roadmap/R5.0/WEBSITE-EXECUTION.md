# R5.0 — Website execution and acceptance ledger

## R5 WEB PASS 01 — support and trust center (2026-12-21)

Scope: website only. WEB-01 and WEB-02 retain their existing product/release and support owners. R45-WEB-02 remains conditional on actual rights-cleared content; no private corpus, new dependency, alternate download catalogue or desktop application change.

### Source-first reconciliation

- Active TASKS.json blob 01df7f05e523a39a7756f70c8da8d81a4b24d14a and R41-CARRY-FORWARD.json blob f34014460cd7eae485318f8ea9336dca8391553e identify WEB-01 / gs-applabs-D01 (GS2-D01.1–3) and WEB-02 / gs-applabs-ACCEPT (GS2-D02.1–3, GS3-D03.1–3). R45-WEB-01 and R45-WEB-03 map to those owners; R45-WEB-02 separate conditional.
- Reviewed complete archived roadmap 29a850e6385b15bca3e38d232fd6be076df70c1f for website obligations and relevant current main source: support.html, site.js, site.css, catalogue, exact release snapshot, preflight, package/SEO/static validation, offline generator/runtime, browser tests, gate and prior website evidence. Main at start e5b6a9ee35f693f1c2c7274641cce216866b4f42.
- Branch inventory returned main, docs/gearwin-updater-standard @ d95e27f723ddfc798dd43ab4312f13233b614ebe, roadmap/r4.5-draft @ 11d216699df813577473f4593c5f4a8f253901ed, roadmap/r5.0-draft @ f4910f414184f0a005e129b97a71bfa97178119f. Nine branch/path reads of support.html/site.js/site.css; no gs-support-builder in those three branch versions; R5 draft same three baseline blobs as inspected pre-change main. Older branches have differing source; not a full semantic tree/ancestry review. Open PR search returned no matches, not proof of complete history. No branch merging or disposal. Full source-first inventory/production admission remains open.
- Baseline is reuse, not new R5 credit: 109 documented feature groups and clips, ten educational labs, existing 9-app catalogue plus shared UI, six exact release records, platform/download policy, offline guide and CI. Do not equate illustrative walkthroughs with actual released behavior.

### Certified historical website evidence

[PASS 25 run 50722444193](https://github.com/gs-applabs/gs-applabs/actions/runs/50722444193), source 20bb2c5ec7242d47339f6aa556ed3eef73df7be8: verify success; publication_ready=true, failures=[]; 27 gate fixture tests, 4 keyboard cases, 48 axe cases no violations, 51 incomplete records, 1,040/1,040 sampled contrast ratios within threshold, 18/18 exact rechecks measured and within threshold; Lighthouse raw home mobile 98/98/98, other nine 100; four medians average 99.5. Deployment job success is not a public URL: actual Pages publish step remained skipped in recorded historical evidence. This evidence does not certify the new source or native apps.

### Actual changes on main

| Area | Source | Status |
|---|---|---|
| Trust center, historical quality cards, explicit limitations, catalogue/verification links, correct Spectrum name and capture disclaimer | ab1662e734cface006dd6c03fcc1f87a3d4b39c1 | source implemented |
| Guided support integrated with existing releaseRecord/platformRules, exact or unknown self-reported version, four issue choices, known OS categories, locally reviewed JSON with explicit consent and fail-closed export; no free text, device inspection, log collection or upload | 787605e1a768dae3ad5a6fb7aa92dbe85208f12e | source implemented |
| Responsive bilingual cards, fields, report and existing dark/light/glass tokens | b6bc2ccadb5a9afffe30ca944941752f79eaab86 | source implemented |
| Desktop/mobile browser regression: exact release, Linux disclaimer, unknown beta, consent invalidation, actual downloaded JSON, localization, reset and overflow | 2cb2756230efc051f80fa757c6164b0cbc950794 | test source implemented |
| Bilingual offline troubleshooting within existing 109-feature manual; no installer links or JS; actual stopped-origin regression | c8db35c7fca9470917b8e4e01b3d093612d89cf9 / 51a5deff04edb452030ba865b050b9efb41e41f2 | source implemented |

Readback 8/8 paths, site.js parse PASS, catalogue regression 28/28. Release-data.js blob b0f1de25c36c2d4ba481232cb996c4964ea3ffdb unchanged. New [website CI 50858976399](https://github.com/gs-applabs/gs-applabs/actions/runs/50858976399) pending and [R5 continuity 50858976224](https://github.com/gs-applabs/gs-applabs/actions/runs/50858976224) queued at inspection. No new browser, downloaded report, offline or visual acceptance claimed before exact CI. The JSON is deliberately a selection-only checklist, not a redactor of arbitrary native logs or a system diagnostic. No external costs or provider setup.

### Remaining / acceptance disposition

- WEB-01: partial reuse. Latest real screenshots and version-specific real walkthrough evidence, exact changelog/capability differences, approved R7 lineup, actual physical devices and full manual accessibility remain open. No unapproved installer or native Linux claim.
- WEB-02: partial implementation. New trust/support code requires exact runtime evidence, broader actual native-version troubleshooting/reproducibility, manual WCAG/screen readers/physical device review, verified current release digest/architecture and complete installer acceptance. SourceForge authorization and GitHub Pages configuration/public deployment remain open.
- R45-WEB-02: blocked/unadmitted pending actual rights-cleared published content, hashes and source evidence; no simulated inventory.
- Full workstreams certified: 0/2 WEB-01 and WEB-02 (both partial), separate conditional content package not counted as complete. Nine historical criteria retained open/unverified until individually certified. No inferred percentage for entire R5 or transfer of historical evidence into new SHA certification.

## R5 WEB PASS 02 — registers, version history, platform matrix (2026-12-24)

Scope: the nine `gs-applabs/gs-applabs` workstreams only. Applications stay with their owners. No merge to main, Pages publication, release, certification dispatch or new artwork.

### Status of the nine workstreams

| ID | State | Evidence | Open |
|---|---|---|---|
| WEB-01 / gs-applabs-D01 | partial | 109 feature groups and clips, exact per-OS download gate, mobile and keyboard checks in CI; added: version history of catalogued releases | Clips are generated walkthroughs, not recordings of the released builds. Physical devices and full manual accessibility NOT VERIFIED. Catalogue is behind published releases (below) |
| WEB-02 / gs-applabs-ACCEPT | partial | Trust center and guided local report (PASS 01; [run 50858976399](https://github.com/gs-applabs/gs-applabs/actions/runs/50858976399) succeeded); added: installer SHA-256 as reported by GitHub and Linux status table | Installer acceptance, upgrade, rollback, signing, screen readers NOT VERIFIED. Public site answered HTTP 404 on 2026-12-24: Pages is not configured |
| R45-WEB-02 | blocked | No published rights-cleared content pack to list | Needs real packs, hashes and rights evidence from the content owners |
| R45-GOV-01 / GOV-AUDIT | partial | `BASELINE-HEADS.json`: every branch head with ahead/behind and open PR numbers for 10 repositories | Semantic reconciliation of divergent branches and PRs; owner approval. Opsis-O01 and O16 belong to the Opsis owner |
| R45-GOV-04 / GOV-OWNERSHIP | partial | Content-first contract exists; local toolchain recorded below | No source, rights or feasibility admission for any feature; all `contentAdmission` records stay pending. Owner gate |
| R45-LNX-01 | partial | `SOURCE-INVENTORY.json` and `PLATFORM-MATRIX.json` (draft) | No shared-core build or test on Linux (NOT VERIFIED). Owner approval of the inventory is required before ports |
| R45-LNX-03 | missing | Contract only: a package needs a state for install, launch, update, rollback, uninstall | No Linux package exists. Packaging belongs to each application after LNX-01 approval |
| R45-LNX-04 | partial | Public table with every combination untested; a tested result is rejected without source commit, artifact digest and evidence | No distribution, desktop or session test was run (NOT VERIFIED) |
| R45-LNX-14 | partial | MotionDesk Studio located (predecessor of OPSIS Spectrum) | SoftOne Scheduled Importer unlocated; separate Ancient Greek Literature product unconfirmed. Owner answer needed |

No workstream is certified.

### Published releases newer than the catalogue (observed 2026-12-24)

Opsis v3.0.1.3645 (catalogue v2.8.0.2511), GearWin v7.1.1 (v7.0.0), OPSIS Media Suite v3.1.1 (v2.4.2), OPSIS News Crawler v0.31.0 (v0.30.0). `distribution/catalogue-approvals.json` is empty; moving the catalogue is an owner approval and was not done. After an approval, refresh `distribution/release-history.json` with `tools/build_release_history.py --from` in the same change, or `tools/test_registers.py` fails.

### Local toolchain seen on the build machine

.NET SDK 8.0.428, 10.0.405, 11.0.101; FFmpeg 9.0.2; Node 26; WSL Ubuntu 26.04 without .NET. Python here has no Pillow or Playwright, so feature media, browser, axe and Lighthouse suites were not run locally; they remain CI gates.
