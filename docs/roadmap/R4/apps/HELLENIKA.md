# HELLENIKA

Verified 5/18 (27.78%), implemented additional 0, unassessed 13.

## Existing / evidence
Actual P853 f97e13b/001d533b inventory 4,067 works, 735,090 sections: EL 51,705 (7.0338%), EN 51,349 (6.9854%), 1,246 bilingual coverage-complete works; 1,479 two-paragraph synopses, 0 individually rendered-certified. Aristotle EL 5754/5754, EN 3291/5754=57.195%; translated subset 59,928 EL86.2785% EN85.6845% not global. Cleostratus BDQ03 9 EN integrated coverage; Hesiod 90/123 EL,82/123 EN, 8 EN staged (no runtime credit), 24/28 excerpts, 25–27 illegible. EP06 six corrections + nine synopses, 5/6 CI. SHORT-042 historical manual residual 131 without draft; not all SHORTS.

## SYNC01
Current f97e13b includes earlier 2814939 profile snapshot (+24/0). Preserve parallel editorial changes; no duplicate implementation. Compare listing capped at 300 files, not a full semantic audit.

## Remaining Claude nonvisual
P0 actual 49275746319 job151610603462 CS1566 missing data/english-overlays/index.json in isolated stage; include immutable allowlisted index/packages with strict hashes, no weakened check. Reconcile latest canonical passage/source IDs and prior corrections, Hesiod HES-03 integrate eight validated EN refs and complete witness mapping, Cleostratus BDQ04, Herodotus/Thucydides/SHORTS, full works and independent philology. Global 683,385 EL/683,741 EN missing; 2,588 missing summaries. Reader notes/search/offline/print/export, exact actual corpus and per-work certification; no invented lacunae or duplicate overlay credit.

## ChatGPT exclusively
A5 covers/back covers, consistent busts/author portraits and meaningful art, typography/reader layout; actual per-book render approval ChatGPT/user.

## Source refs
- gs-applabs/HELLENIKA · main · https://github.com/gs-applabs/HELLENIKA/commit/f97e13b8106e1e3561aeee8bd1c14cce25b476c6 · inventory after 001d533b
- Local roadmap: data/library-audit/P853/001d533b97f5/summary.json
- Local roadmap: docs/CLEOSTRATUS-EDITORIAL-ROADMAP-EL.md
- Local roadmap: docs/HESIOD-EDITORIAL-ROADMAP-HES-02-EL.md
- Local roadmap: data/translation-reviews/SHORT-042-residual-resolution.json

## Reconciled package scope and criteria

### GS2-L01 — HELLENIKA canonical corpus/leases
Canonical passage IDs, source inventories, active translation leases, no overlap.
Dependencies: GS2-G03; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-L01.1 | unassessed | Inventory canonical works and immutable identifiers |
| GS2-L01.2 | unassessed | Validate corpus references and deduplicate work |
| GS2-L01.3 | unassessed | Verify recovered source and editorial inventory |

### GS2-L02 — Philological completion
Direct translation, corrections, provenance and explicit editorial states.
Dependencies: GS2-L01, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-L02.1 | unassessed | Verify provenance and offline corpus checks |
| GS2-L02.2 | unassessed | Track passage-level translation and editorial review |
| GS2-L02.3 | unassessed | Complete independent philological acceptance |

### GS2-L06 — Shared reader primitives
Compare source; extract only proven generic stateless functionality with adapters, not merged translation engine.
Dependencies: GS2-L01, GS2-U07, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-L06.1 | unassessed | Recover original reader scope and verify WPF contract |
| GS2-L06.2 | unassessed | Implement confirmed reader gaps using existing WPF owner |
| GS2-L06.3 | unassessed | Run privacy and accessibility acceptance |

### GS2-L07 — HELLENIKA offline acceptance
Exact Windows CI/offline corpus/export, canonical audit and editorial scope; installer last.
Dependencies: GS2-L02, GS3-L09, GS3-L10, GS2-U07, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-L07.1 | verified | Verify exact offline reader and installer on actual corpus |
| GS2-L07.2 | verified | Run current translation and editorial acceptance |
| GS2-L07.3 | verified | Verify final export and production corpus identity |

### GS3-L09 — Herodotus/Thucydides/shorts
Exact HEAD/passage leases, next canonical untranslated passage, corrections/philological review; draft/translated/edited/final separate; approved covers/back cover/summary/interiors and offline provenance.
Dependencies: GS2-L01, GS2-L02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-L09.1 | unassessed | Inventory staged reviewed sections and exact refs |
| GS3-L09.2 | unassessed | Verify independent philological review per section |
| GS3-L09.3 | unassessed | Integrate only approved translations |

### GS3-L10 — Reader/search/annotation/export
Typography/bookmarks/notes/search/speech/export shared only if proven; catalogue/delta/WebP/offline, metadata/language/accessibility/actual routes.
Dependencies: GS2-L06, GS2-U07; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-L10.1 | verified | Protect reader profile against stale overwrites and oversized input |
| GS3-L10.2 | verified | Verify current reader print and export behavior |
| GS3-L10.3 | unassessed | Run exact production corpus accessibility acceptance |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).


## HELLENIKA · AES01–AES11 Aeschylus reconciliation · 15 December 2026

- [AES11 source commit](https://github.com/gs-applabs/HELLENIKA/commit/a22684e2a93ebde36f4c0900c9784c081a30e430) includes the parallel head c1c5c301 and completes the 19 remaining Eumenides catalogue records, 2 EL and 11 EN targeted revisions, and one two-paragraph synopsis. [Author roadmap](https://github.com/gs-applabs/HELLENIKA/blob/a22684e2a93ebde36f4c0900c9784c081a30e430/docs/AESCHYLUS-EDITORIAL-ROADMAP-AES01-EL.md). AES01–11 cumulative: 631/631 EL and 631/631 EN translation coverage at the verified AES02 audit (26 EN additions), 341/631 catalogue records compared (54.04%), 7/10 works fully compared, 10/10 synopses present, 7/10 synopses revised. Two repeated catalogue anchors in Eumenides are retained, not counted as distinct ancient passages. Remaining: Choephori 84, Agamemnon 99, Suppliants 107 = 290 catalogue records; three synopses. 11/20 sessions elapsed, not 55% editorial completion of the four-author plan. No new graphics or independent/A5 certification.
- AES09 audit 49457590568, installer 49457590587, snapshot 49457590590 and WPF 49457590441 passed; offline/P0 cancelled. AES10 snapshot 49472636090 passed, Windows 49472635494 failed on two unpinned Actions, P0 49472635473 failed on invalid English draft overlay. AES11 new CI not yet verified. Translation coverage is historical verified inventory, not fresh successful production staging; keep technical blockers separate. No operational criterion credit: HELLENIKA 5/18 (27.78%), R4 baseline unchanged. Do not treat AI source review as independent acceptance. Continue remaining Aeschylus records and reconcile parallel technical fixes before certifying.

- AES11 follow-up: [audit 49474353256](https://github.com/gs-applabs/HELLENIKA/actions/runs/49474353256) succeeded; [immutable work inventory](https://github.com/gs-applabs/HELLENIKA/blob/94743728864f8f07846fe6fdcd5d1e6d102ccbb6/data/library-audit/P860/a22684e2a93e/works.csv) reconfirms Aeschylus 631/631 EL and EN, ten two-paragraph synopses, 26 EN draft markers, 0/10 individually certified. Live source 94743728: all workflow actions pinned, all twelve active EN packages pass draft flag/nonempty/language/blob checks; full Windows/offline/P0 verification still pending. No new operational or independent editorial credit.
