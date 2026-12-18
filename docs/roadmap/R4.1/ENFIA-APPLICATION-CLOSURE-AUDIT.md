# ENFIA Pro — application-first residual criteria audit, 2026-12-18

Current source head at audit: 3b336508e7910e4ebf7a33299d5b1eda462e0198. Final CI pending. This maps the existing recovered criteria, not a new task list. Historical 9/24 verified; 15 unassessed. Do not equate lack of assessment with missing code.

| Criterion | Existing evidence / remaining gate |
|---|---|
| GS2-U05.3 | Exact WPF candidate 0.7.0 basic + consumer CI passed on 80b3f03. Actual upgrade and rollback acceptance remains. |
| GS2-E01.2 | Existing year-aware rules and calculation fixtures; audit supported years, documented source gaps and inputs. |
| GS2-E01.3 | Legal vs software acceptance documented separately; independently review criteria and evidence. |
| GS2-E02.1 | Existing official FEK intake; review actual official provenance, metadata and hash. |
| GS2-E02.2 | Existing missing PDF and gap recovery fixtures; verify exact current pipeline. |
| GS2-E02.3 | Existing editorial queue; exact automated workflow and evidence review. |
| GS2-E03.2 | Cross-check official primary legal sources; no inferred rates. |
| GS2-E03.3 | Human-reviewed tax-year acceptance, official assessment comparison. |
| GS2-E05.1 | All rule and E9 prerequisites; B3 historical forms, B6/B8 authoritative data gaps. |
| GS2-E05.2 | Exact final candidate build and installer; no production promotion without authorization. |
| GS2-E05.3 | Legal and release acceptance remain separate; explicit approval. |
| GS3-E06.3 | Review/install/backup implemented; latest stale review guard, independent editorial/legal signoff and hosting pending. |
| GS3-E07.1 | Recover exact original approved calculation extension scope, reconcile current requirements. |
| GS3-E07.2 | Implement legally verified rules/UI only; historical specimens and primary sources required for missing coverage. |
| GS3-E07.3 | Reviewed tax-year acceptance and actual accessibility/visual checks. |

## Recent source changes
- 5801343ce0a087987a039c65e6b1907d92f384ae — Reject ambiguous updater manifest fields, URI credentials, malformed versions and direct hashes; isolate each download; validate length and flush; numeric year.sequence.uN rule ordering; staged ZIP restore with rollback and preserved staging on rollback failure.
- ba392f24ac6b82182c96255a2ad48a3ead839ca8 — Shared E9 historical-form warning for both current and archived exports; strict year admission, snapshot-only declaration header; three tests; no invented historical layout.
- 3b336508e7910e4ebf7a33299d5b1eda462e0198 — AI active install uses shared update lease, rejects stale reviewed rules, atomic backup and install; rollback test accepts IOException/UnauthorizedAccessException while asserting preserved original files.

Intermediate CI 948/949 (50281123093); only failure reported was rollback test exception type. Corrected in 3b33650; current runs 50281247381 and 50281247348 pending. No new requirement credit.

## Blocker/resumption policy
If latest software checks pass, prioritize source evidence reconciliation over repeated unrelated enhancements. Remaining legal coverage needs authoritative historical forms/law and real assessment evidence; deployment/signature decisions and actual physical/installer acceptance remain explicit gates. Switch to next application if no actionable unblocked implementation remains. No R4.5 or production release.

## Final exact CI follow-up
- 50281247381: PASS, 950/950 tests, verified publish payload and installer artifact on canonical production pin.
- 50281247348: PASS, 950/950 tests on admitted WPF 0.7.0 producer artifact. Not a production pin promotion.
- Existing source audit: Data/rules.json 2026.64, ENFIA starts 2014, historical era ranges 2014–15, 2016–17, 2018, 2019–21; 2022+ uses current regime logic; E9 layout implemented 2023+ and older layout explicitly unsupported. No external legal validation inferred.
- LawWatchRepoTests covers sparse numbering, tree API fallback, official ET full text and missing FEK PDF recovery. FekDownloadTests checks official URL, import dedup and rejection of missing/non-PDF response. SourceCoverageTests checks indexed local sources and justified exceptions; LawAnalyzerTests and RuleDraftPersistenceTests cover review proposals and draft isolation. These files are present in exact successful test-suite head; independent live official provenance and complete editorial/legal acceptance remain distinct.
- Next resumption: exact source requirement reconciliation and official source evidence where available, installer upgrade/rollback and physical acceptance. No new historical requirement credit; no release.

## ULTRA GIGA CLOSURE 05 — 2026-12-18
- Branch reconciliation at 3b33650: all four non-main branches are ancestors (0 ahead, 46/61/102/55 behind); no open pull requests.
- e7f80b35fa9263879e4677a308ef55ffb0d81cfb: persistent restore journal, durable payload/original staging, per-write intent, startup replay before settings, completed-transaction marker, session-scoped backup mutex, path validation and fail-closed startup. Four new regression tests simulate interrupted/committed recovery, missing originals and traversal. No physical power-loss or cross-session/concurrent app-writer certification.
- 50282613107: PASS 954/954, zero skipped/failed, verified publish and installer checksum. 50282613066: candidate WPF acceptance not yet confirmed at this checkpoint.
- 5a6b098750a05b3e4ef913525bf26a129f32f660: installed baseline/candidate/prior-package reinstall gate using exact pinned baseline source, SHA-256 of packaged/installed payload and synthetic user profile sentinel, logs/JSON evidence. Same-version replacement only; not automatic failed-install rollback or production release. Runs 50282920314 and 50282920357 pending at checkpoint.
- No official tax rules changed; historical criterion count remains 9/24 until mapped acceptance, including authoritative source and legal gates. Next: verify current CI, distinguish explicit prior-package reinstall from failure rollback, resume official source reconciliation. No R4.5 or production release.

## ULTRA GIGA CLOSURE 06 — 2026-12-18
- Prior gates 50282613066, 50282920314 and 50282920357 all PASS; job logs confirm 954/954 for each, no failures or skips. 50282920314 additionally confirms installed baseline/candidate/explicit prior-package reinstall, exact binary SHA-256 and synthetic user sentinel. This is not automatic failed-install rollback, true version upgrade, or physical power-loss acceptance.
- e1e6597df0e0c981416511983b1e65079d85a025: four historical E9 research references indexed in the offline library, with explicit reference kind, provenance URL and non-certified label; historical export still disabled as a certified layout. 2012 POL 1061 (gazette copy, page 15033), 2013 POL 1175 B1850 (third-party copy), 2014 POL 1052 B389 (corroborated by AADE official POL1224/13.10.2014 B2853), POL1200/2014 B2444 (post-2014 research lead, not verified per-year coverage). No original PDFs newly embedded, no legal signoff, no tax rate changes. New regression test; runs 50283819448 and 50283819363 pending at checkpoint.
- Official E9 catalogue: https://www.aade.gr/exypiretisi-enimerosi/katalogos-entypon lists A1035/2023. Historical specimens still require field-by-field reconstruction and visual acceptance; older than 2012 not resolved. Historical criterion credit remains 9/24. Next: review current CI and authoritative source availability; do not duplicate branch work or promote production artifacts.

## ULTRA GIGA CLOSURE 07 — 2026-12-18
- Prior gates 50283819448 and 50283819363 completed PASS; logs confirm 955/955 on both, no failures or skips, and explicit previous-package reinstall passed. No new parallel branch changes/open PRs.
- f83e22dcd4e43b9bdbb700e8e258a6ab86a81bce: preserve research reference kind and URL on copy, reject verification even for stale caller kind, suppress draft action for references and unsaved edits, show source in tooltip, exclude references from rule source coverage, detect duplicate index entries, atomic index writes. Two new tests. WPF run 50285372699 PASS; canonical installer run 50285372770 still in progress at checkpoint.
- 2e849b6e4e1beee5581c0ab3a902931c6d12532f: seven additional research references for E9 2005–2011, total 102 catalog records (11 references). POL1026/2005, POL1160/2005 (2006 form), POL1044/2007, POL1013/2008, POL1019/2009, POL1038/2010, POL1021/2011. Government-hosted 2007 gazette B380 appendix E located at printed page 8435 onward; screenshot unavailable, no full field-by-field visual check. Other links are secondary reproductions; no original PDF newly embedded and no historical layout activated. Current CI 50285597755 / 50285597708 pending at checkpoint.
- No rules or tax rates changed. Criterion count 9/24 remains unchanged. Pending official specimens, real assessment/legal acceptance, version-changing upgrade and failed-installer rollback, physical visual checks and production hosting/signing. Switch to next application if no actionable unblocked implementation remains; no R4.5 or production release.

## ULTRA GIGA CLOSURE 08 — 2026-12-18
- Prior CI 50285372770, 50285597755, 50285597708 all PASS; logs confirm 957/957, no failures or skips; installed replacement/explicit prior-package reinstall passed. No parallel branch changes/open PRs.
- 65bf3189c464a95f85a91a543e6463a810507e70: point cache precision F6 aligned with query (old F4 cache retained on disk but not reused), 7-day positive and 15-minute negative freshness windows, stale positive fallback marked, invalid/truncated response rejection, atomic cache writes and same-process merge, no fabricated 100m square for user value, no unrelated regional minimum, manual review of user/uncertain values, cache reload, corrupted local file preservation. Five regression cases. WPF candidate 50288227890 passed; canonical CI 50288227835 pending at checkpoint.
- b828a2e862f889b071b64afe95afe046c00b7b3d: explicit year/road frontage/uncertainty review; reject delayed result if property, coordinates or year changes; administrative samples do not overwrite fields when coverage is missing or conflicting. Four test cases. 50288478900 / 50288478918 pending at checkpoint.
- 86c17c0180c101924315b5d5d09847408fe53b17: local user WGS84 and fixed field schema independent of external EGSA87 schema; correct dot-decimal vs Greek grouped values, overlap/road frontage confirmation. Five additional test cases. 50288705274 / 50288705299 pending at checkpoint. Total 14 new cases, 971 expected, not a confirmed final test count. 8 unique changed files across three commits.
- No official geographic datasets, legal rules, rates or historical forms changed. User polygon is not official zone geometry; vertex/center sampling is not a full polygon overlay; cache freshness windows are engineering defaults, not legal validity. Existing F4 cache cannot safely be mapped to F6 points. No production release/pin promotion. Historical requirement count remains 9/24 until authoritative criteria mapped and accepted. Next: final exact CI and move to next application if no actionable independent gate remains.


## ULTRA GIGA CLOSURE 09 — 2026-12-18
- All 08 pending gates passed; exact 08C 971/971 Windows and WPF candidate, no failures or skips. Five branches unchanged and no PRs.
- 808fb6930146173725b44f625f73c7995343188f: version-changing synthetic baseline 3.0.99 → actual candidate 3.1.0 → explicit older-package reinstall; all expected files SHA-256, registry and assembly versions and synthetic user sentinel. 50292250948 PASS; WPF 50292250949 PASS (971/971 each); visual 50292250929 all five theme jobs PASS (55 captures, size and digest, not human/physical visual approval). No production pin promotion or automatic failed-install rollback claim.
- aa94da0d090040f3eb5ddcbe9d0e5105f417319a: input-year audit (rules 2026.64 exact blob f2be3478278862c1dc81c61234e95fbac24edea5), no ENFIA result before supported year or >9999, projection warning beyond value coverage, avoid false zero-tax penalty calculation, stale transfer-tax error corrected; four net extra test cases (975 expected), CI 50292812263/50292812262 pending.
- Three criteria independently scoped and recorded in TASKS.json: GS2-E01.2 audit inputs, GS2-E01.3 separate legal/software acceptance, GS2-E02.2 exact mock gap/PDF recovery tests. 12/24 verified (50%). No credit for official source live provenance, full editorial approval, legal rate acceptance, historical forms, official geometry, failed-install rollback, real assessment, release or physical signoff. No new rates. Next application after 09B exact CI and remaining technical gate reconciliation.

- 09B exact CI 50292812263/50292812262: 974/975 each; one outdated exemption sweep expectation for 2012–2013. Corrected in [fa8e76d](https://github.com/gs-applabs/EnfiaPro/commit/fa8e76d0b00aee6c50873d44fc699153dd38f743), retaining unsupported-year rejection and all supported-year coverage. Fresh runs 50293199169 and 50293199147 in progress at checkpoint. No additional criterion credit, final acceptance or production release.


## ULTRA GIGA CLOSURE 10 — ENFIA follow-up
- 09C exact Windows 50293199169 and WPF candidate 50293199147 PASS at fa8e76d0b00aee6c50873d44fc699153dd38f743: 975 passed, zero failed/skipped each. Windows upgrade and explicit earlier test-package reinstall passed with expected payload, registry and user sentinel. No automatic failed-installer rollback, physical acceptance, legal approval, or production pin promotion.
- ENFIA 12/24 scoped historical criteria verified. Pause this lane and advance Chronikologio; remaining source/assessment/official data and release requirements are not closed. No additional criterion credit.
