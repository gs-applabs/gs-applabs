# Kombos

Priority: P1

## Selected branch refs (live observation, not acceptance)
- master: https://github.com/gs-applabs/Kombos/commit/75b9d543545e32dfc7c6477417958a360b355fd9

## Existing implementation (historical roadmap evidence, reconcile exact head)
Gateway discovery, encrypted settings, fallback and AnywhereBar UI/source exist; prior 200 tests passed.

## Source residuals
Complete authorized per-app gateway client/permission/fallback, opt-in local provider and budget limits, typed tool/command consent, memory/conversation import/export where not already present; close shell negotiation/shutdown wiring only for real gaps.

## Claude acceptance
Cross-app privacy and fallback, physical usability and installer.

## Workstreams
- Kombos-UI-ADOPTION: Canonical shared UI/host integration — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- Kombos-K01: AI provider/privacy/plugin trust — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- Kombos-K02: Shared opt-in gateway — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- Kombos-K03: AnywhereBar/commands — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- Kombos-ACCEPT: Product release and acceptance — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- Kombos-K05: Provider resilience/local AI/tool permissions — reconcile-current-source; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-17

[Kombos 9b0db2a](https://github.com/gs-applabs/Kombos/commit/9b0db2a2a4ad6124ee47e43a727e8484725568c0), master, parent a5402b2: exact existing IsLoopbackHost and request admission from divergent claude/r4-kombos 05e6616d reconciled into newer master (not counted as newly invented functionality); reject whitespace-only local completions; document existing kombos-local discovery, no paid fallback and rolling attempt quota. Two source files +18/-1, one contract document +4.

No new certification; tests deferred. Remaining consent and UI adoption open.
