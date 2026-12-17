# EnfiaPro

Priority: P0

## Selected branch refs (live observation, not acceptance)
- main: https://github.com/gs-applabs/EnfiaPro/commit/b907c5e5c6650cc08a7480c873b3b3526c81c862

## Existing implementation (historical roadmap evidence, reconcile exact head)
E9 all-field comparison, numeric input guards, UI; local A/B/C/D roadmap identifies implemented tax engines, LawAnalyzer, DocLibrary, existing zone lookup/cache.

## Source residuals
B3 full <=2022 E9 column layout (needs official forms); B6 administrative/commerciality mapping (needs authoritative data); B8 value linkage beyond existing KAEK geometry only with lawful source; D4 human-reviewed draft rules completion; D5 manifest server absent, deployment decision required; A8 category D and historical amendments only with primary law. No invented law or duplicate calculator.

## Claude acceptance
Legal acceptance, actual assessments, current WPF and installer; pre-1979 source gap blocked.

## Workstreams
- EnfiaPro-UI-ADOPTION: Canonical shared UI/host integration — candidate integration fixes committed; final exact verification pending; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E01: Legal/WPF baselines — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E02: Official law intake — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E03: Versioned tax rule engine — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E04: E9/accessibility — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E05: ENFIA production — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E06: Legal evidence/review/rollback — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- EnfiaPro-E07: E9/calculation/accessibility — reconcile-current-source; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-18

[EnfiaPro 65a8c62](https://github.com/gs-applabs/EnfiaPro/commit/65a8c628805f065a68fc02cc71b0082b9f277d6f), main, parent fc5f0b5: reconciles parallel E9Draft CSV quoting and Greek numeric formatting from integration/opsis-wpf061-net11 d92bce1; extends shared spreadsheet text neutralization to control/fullwidth formula prefixes, stages explicit CSV export in unique sibling temporary file with flush and final overwrite move, applies existing neutralization and flattens embedded tab/CR/LF to spaces only in clipboard TSV projection. Two files +55/-3. No modification of stored properties, rates, E9 columns or law. CSV remains a draft, not an official submission file.

No new certification; tests deferred. Official inputs, data and rules remain separate.
