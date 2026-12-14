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
