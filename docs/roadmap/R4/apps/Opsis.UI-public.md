# OPSIS.UI public — canonical

Verified 16/18 (88.89%), implemented additional 1, unassessed 1.

## Existing / evidence
Private Opsis.UI archived; only public 86e34e3. Unified 0.7 candidate and WPF assembly ABI 0.6.1.0; 3/3 exact producer CI and permanent delivery 55271412f29883642949f5391263da029aaf33c5 recorded. WPF SHA256 7dba792bc8721780ef1f405ce485a4e7798d7ae316d3dfbfe58b5049a9c086ab. Combined aliases 16/18 (88.89%), 17/18 including implementation; public-only 5/6 not an additional producer.

## Remaining Claude nonvisual
Nonvisual ABI/manifest/reproducibility and resource lifetime/fallback; current consumer compatibility incl GearWin 7.5 and private PGK, exact native/physical and approval before stable. No second producer or mandatory Electron WPF DLL. Cinematic separate planning 55/75 implemented, not physical/art approval.

## ChatGPT exclusively
All shared visuals, Composition/Glass, WinForms/WPF skins/tokens, DPI/responsive/theme/a11y design and consumer visual parity.

## Source refs
- gs-applabs/Opsis.UI-public · main · https://github.com/gs-applabs/Opsis.UI-public/commit/86e34e326175d818b8e9de756c2bc2a84fe741b6 · sole producer
- gs-applabs/Opsis.UI · master · https://github.com/gs-applabs/Opsis.UI/commit/563151d41b96ed77256617da9e4927fb402fc636 · archived private
- Local roadmap: docs/cinematic-engine/PROGRESS.json

## Reconciled package scope and criteria

### GS2-U01 — Συμφιλίωση WinForms 0.6.0/0.6.1
Public source only; preserve compatible assembly ABI and exact frozen DLL; historical private master archived.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-U01.1 | verified | Inventory common WinForms UI ABI and canonical assembly source |
| GS2-U01.2 | verified | Verify exact shared DLL and host load context |
| GS2-U01.3 | verified | Exercise existing consumer contract regression |

### GS2-U02 — Ανεξάρτητη παραγωγή WPF 0.6.1
Build .NET11 independently; exact ZIP/DLL/hash and assembly 0.6.1.0; recover prior failures.
Dependencies: GS2-G04; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-U02.1 | verified | Build reproducible public WPF package |
| GS2-U02.2 | verified | Verify DLL identity and package hashes |
| GS2-U02.3 | verified | Complete independent WPF producer acceptance |

### GS2-U07 — Καθολική consumer matrix
GearWin/Kombos/Chronikologio/HELLENIKA/public PGK/private PGK/ENFIA, independent producer, stable only after gates.
Dependencies: GS2-U01, GS2-U02, GS2-U03, GS2-U04, GS2-U05, GS2-U06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-U07.1 | verified | Verify one canonical WPF producer and consumer pins |
| GS2-U07.2 | verified | Remove redundant producer dependencies |
| GS2-U07.3 | verified | Pass all five consumer integration gates |

### GS2-U08 — 0.7 design system
Separate common 0.6.1 tokens from advanced Shell 0.7 APIs; compatibility and optional adapter.
Dependencies: GS2-U01, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-U08.1 | verified | Inventory common UI composition API |
| GS2-U08.2 | verified | Verify versioned ABI and compatibility with existing apps |
| GS2-U08.3 | verified | Test reduced-motion and fallback |

### GS3-U09 — Composition/Glass
Existing Composition, native DLL/Glass, one primitive owner, tokens/DPI/reduced motion/accessibility/lifecycle/fallback; WinForms compatibility; Electron CSS/JSON not WPF DLL.
Dependencies: GS2-U08, GS3-G09, GS3-G08; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-U09.1 | verified | Verify canonical composition and glass source |
| GS3-U09.2 | verified | Run reduced-motion high-contrast and fallback smoke |
| GS3-U09.3 | implemented | Complete exact 0.7 package and physical compatibility |

### GS3-U10 — 0.7 producer gate
Independent compile/test/package, target/ABI/hash; OPSIS/Crawler/Media/Calendar fixtures; candidate freeze, stable only after GS3-O28, keep 0.6.1 independent.
Dependencies: GS3-U09, GS2-U01, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-U10.1 | verified | Build and hash single public 0.7 provider |
| GS3-U10.2 | verified | Test consumer compatibility without duplicate UI engine |
| GS3-U10.3 | unassessed | Publish only after approved acceptance |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).

## R4 — visual parity and accessibility closure, passes 01–02 · 2026-12-15

Canonical public main synchronized at ffdcc576 (latest shared WPF combo improvements), then advanced without force to [2af5a13](https://github.com/gs-applabs/Opsis.UI-public/commit/2af5a130cf93b6f169b28784991ec1899dad9d9a) and [5f29b16](https://github.com/gs-applabs/Opsis.UI-public/commit/5f29b162de8e61b3de7ad0bfe28d923fbd4b59d1). Exact live head and two-commit ancestry verified; 11 changed files. No frozen producer, delivery, private archived UI or consumer pin changed.

- WinForms: contrast-aware button/menu foregrounds and DPI-scaled focus outlines, closed-combo text and chevron contrast, actual Windows system-color High Contrast surfaces for button and combo/menu, bounded hover lifecycle on disable/hide/handle destruction. WPF: descendant keyboard focus visibility; dropdown highlight uses background and focus outline rather than replacing custom explicit text colors; native editable IME template retained. Existing theme identities unchanged; no global restyle.
- DirectComposition: DPI-change sync event with matching disposal; common admission checks for current visibility, host consent, tier, live High Contrast and transparency setting before backdrop upload, not just after upload. Existing native device lifecycle and fallback retained. No cinematic scene, approved media, new rendering backend or physical GPU certification.
- Regression additions: WinForms contrast across seven named/default palettes, system-color raster probes, disabled/hidden hover cleanup, policy-change finite and looping animation settling; WPF native editable/noneditable template and no-popup-animation checks across nine existing palettes; actual Composition fixture stale active snapshot and backdrop release after policy change. Source only, not passed tests. Existing WPF raster audit includes 45 palette/DPI captures (not physical multi-monitor DPI).
- Existing three CI workflows now also run on public main, previously restricted to candidate branches. Candidate release conditions unchanged; no new workflow or publication. Exact final SHA runs: [WinForms 49542130095](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130095) queued, [WPF 49542130103](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130103) pending, [Composition 49542130109](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130109) pending at inspection. Consumer jobs use existing historical pinned fixtures, not a proof of latest all-app visual parity. Current all-consumer native visual audit, real OS accessibility toggles, physical mixed DPI/AMD and final approval still open. No installer or shared binary redistribution.
- R4 operational baseline unchanged 16/18 certified (88.89%), 17/18 including implementation (94.44%). Cinematic separate ledger remains 55/75 implemented (73.33%): remaining actual production scene/rights/physical render/model/installer gates and conformance; no invented new milestone or cinematic completion. Global last recorded baseline 112/312 certified (35.90%), 125/312 including implementation (40.06%), not recalculated across parallel projects.

## R4 — visual closure 03, current-consumer reconciliation · 2026-12-15

Exact previous provider 5f29b162: WinForms library job [49542130095](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130095) success, historical host/plugin job still in progress at inspection; native DirectComposition job [49542130109](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130109) success (host and bundle skipped by branch rule); WPF [49542130103](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542130103) pending, no jobs returned. No new operational criterion credit yet.

[ab8b195](https://github.com/gs-applabs/Opsis.UI-public/commit/ab8b195c3d43fb9bcf06a4009dfaf33c3b75ff40) advances canonical public main non-forced, exact head and 3 workflow-only changed files verified. Existing workflow paths now use exact observed current revisions on main only: OPSIS 3800 7a3ae78d83dadf8e4c223757dca3f047c09b09d0, Crawler 54974368fa06c7240112d518d349fe32b308fa29, Chronikologio b1c8fe2a92694e5328b6bf022312e9e2f817441e (plugin ABI blob matches all three); Composition existing real 3800 host lifecycle job now also eligible on main. Existing WPF matrix on main: GearWin 7.5 visual ed78dc982525e5faf12954ed22e5a86239d3c87b, Kombos ed56316c2f0cd2f0c7ef3e112c0dfd449a173b7b, HELLENIKA 1.5 1a6c91e5e3e7857ce02bcd25cb792ee57604f1fd, PGK 1.5 d896ef9301f416e9e415139fa414d86e18274e0a, EnfiaPro 6aa91f561ea856671e19276a598a3abf3052d356. Current projects, test paths and existing candidate admission contracts inspected. Frozen historical branch matrix/refs and historic 1971-test count remain; current GearWin full suite not filtered and collection isolation retained. No consumer source edits, pins changed, new workflow, or release publication. Existing synthetic corpus preparation is not real book acceptance.

Exact current runs observed [Composition 49542869662](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542869662) queued and [WPF 49542869636](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49542869636) pending; no exact new WinForms run returned yet at inspection. No current consumer pass claimed. Standalone Chronikologio WPF project currently requires a fixed certified hash (no candidate override); do not bypass, separate authorized admission gate needed. Media Suite Electron visual CSS/token parity, current private PGK where applicable, actual app visual matrix, physical mixed DPI/AMD and cinematic approvals remain separate. R4 operational baseline unchanged 16/18 (88.89%), 17/18 including implementation (94.44%); cinematic 55/75 (73.33%); global last recorded 112/312 (35.90%) and 125/312 (40.06%), no global recalculation.

## R4 — source-first cross-application visual GIGA PASS · 2026-12-15

[Source 880aca1](https://github.com/gs-applabs/Opsis.UI-public/commit/880aca1a5177ac31121df523d2146e6494fa07f7) — Monitor-aware WinForms dropdown width/height bounds and native scroll sizing; system-color menu surface. Remaining cross-framework live visual review, cinematic residuals and final adoption. No dependency repinning.

User directs visual implementation first, all certification last. All new source commits carry [skip ci]; no new CI requested, no installer/release/intro or approved-media changes. Source diff readback only, not compile/native/visual approval. 16 source commits, 26 branch-file changes (includes 14 locale files and independent Media branches), +250/−53 lines across 10/11 active visual objects; GearWin existing 8/8 source packages unchanged, no duplicate work. 10/11 (90.91%) is pass coverage only, not visual backlog completion. No operational criteria credited: R4 112/312 verified (35.90%), 125/312 including implementation (40.06%); app metrics retained. OPSIS.UI 16/18, 17/18 including implementation; Cinematic 55/75 implemented unchanged. R4.1 prior estimates retained (77% HELLENIKA, 82% PGK, 79% roadmap, 20/20 partial, 0 certified weighted points).

## R4 — source-first visual GIGA PASS 03 · 2026-12-15

[Source ec1377d](https://github.com/gs-applabs/Opsis.UI-public/commit/ec1377dd58874c9fd7746adc90274d555b3c5e42) — Existing export generator, not another design system: share readable muted and on-accent calculation with WPF, export focus tokens, selected tile and disabled states, forced-colors. Seven canonical palettes: exact CSS on-accent and readable-muted values match existing WPF exported XAML (source comparison only). No palette identity, WPF assembly, frozen package or consumer DLL changed. Existing ThemeScope opt-in contract unchanged; physical high-contrast transitions and final all-consumer visual acceptance remain open.

User's standing rule: inspect current branch heads, relevant source and earlier implementations before every change; reuse partial/complete implementations and edit only residual gaps. Source first, certification last. Eight new implementation commits across seven active visual objects (Media CSS synced on two existing branches), nine branch-file changes; no new CI requested, all source commits [skip ci]. No builds, live visual tests, installer, intro, binary pin or release changes. Central R4 snapshot remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); no new operational criterion credit. Cinematic ledger remains 55/75 implemented (73.33%); R4.1 previous estimates are not recalculated, 20 partial tasks, no new certified weighted points.
