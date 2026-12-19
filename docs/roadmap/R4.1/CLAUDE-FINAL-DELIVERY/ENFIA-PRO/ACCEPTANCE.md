# Closure gates

## E-01 — P0
Synchronize current main and every branch; recheck previously observed four non-main branches contained, no open PR; preserve refs. Use exact source+rule pack identity; review later changes before modifying.

Evidence: Branch matrix, exact source lock and rule pack SHA256.

Status: open/reconcile first.

## E-02 — P0
Re-run 975/975 baseline and exact WPF 0.7 producer acceptance; production pin remains independently controlled. Verify packaged/executable hashes, clean install, version-changing upgrade, explicit previous-package reinstall, profile integrity.

Evidence: Fresh exact CI and installed evidence; no transfer of older test results.

Status: open/reconcile first.

## E-03 — P0
Complete automatic failed-install rollback, crash-safe recovery and restore journal behavior; inject failures, test recovery from interrupted staging, validate mutex and path protections. Explicit prior-package reinstall is not automatic rollback.

Evidence: Failure-injection tests and rollback evidence; retain staging if rollback fails.

Status: open/reconcile first.

## E-04 — P0
Audit official FEK intake, provenance, SHA256, missing PDFs, sparse numbering, review/stale approval, rule publication, recovery and update authenticity. Keep supported years and known E9 limitations. No rate changes without primary legal evidence.

Evidence: Exact official sources + independent human review, or blocked; tests alone not legal acceptance.

Status: open/reconcile first.

## E-05 — P1
Visual review: five themes, E9 editable grid, customer and property views, yearly comparisons, charts, report/print/A5 as applicable, settings, keyboard/focus, high contrast, 100–200% DPI, accessibility and reduced motion. Reuse shared components; compare existing 55 screenshot evidence and fresh native captures.

Evidence: Per-screen screenshot matrix, visual defect disposition, no claimed human review without evidence.

Status: open/reconcile first.

## E-06 — P0
Reconcile B3 historical forms and B6/B8 authoritative data coverage, GS3-E07 original extension scope and official assessment comparison. Unsupported years must fail closed; projections labelled. Independent tax-law accuracy cannot be inferred.

Evidence: Source/legal gate separate, exact blockers and reviewer decision.

Status: open/reconcile first.

## E-07 — P0
Map all historical criteria and reconcile central audit against current head; verify installer, signing/hosting/release authority; update master roadmap only with scoped evidence.

Evidence: Final closure report, test/visual/legal statuses separated, no production release.

Status: open/reconcile first.

## Release boundary
All actionable source and UI work must be dispositioned; separate software, visual, physical, and legal gates. Do not declare 100% without scoped proof. No public release authorized.


## Owner requirement — R41-INSTALL-REPAIR (2026-12-19)
- [ ] Reconcile the existing installer/update owner with the central `docs/roadmap/R4.1/INSTALLATION-REPAIR.md` contract. Exact-version Repair must preserve private data, settings and startup, restore verified owned payload, and pass native disposable repair, negative, and recovery tests independently of upgrade. No duplicate setup engine or release promotion. Kombos pilot remains pending full repair E2E.
