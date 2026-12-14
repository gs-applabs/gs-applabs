# OPSIS.UI final release handoff — CLOSURE 10

**Status: automated unified package PASS, production release blocked.** The one canonical development provider is gs-applabs/Opsis.UI-public at `86e34e326175d818b8e9de756c2bc2a84fe741b6`. The [provider lock](OPSIS-UI-CANONICAL-PROVIDER-LOCK.json) is the authoritative scoped provenance inventory, not evidence that every consumer has adopted the candidate.

## Exact accepted package

- [Artifact 16721696544](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215915/artifacts/16721696544), outer SHA-256 `sha256:ab22fe21b35aecb16f4319b89fc811ca635be4e40204b8b66248e84066e370f2`. Retention expires 2027-03-14 05:46:32 UTC; preserve the exact archive before expiry, not a rebuilt or re-signed binary.
- WinForms 0.7.0 ABI 0.1.0.0, WPF 0.6.1 ABI 0.6.1.0, optional Composition ABI 0.1.0.0. All three CI passed at the exact source. No new CI, tag, release, or production pin on public UI in this closure.
- Validate outer SHA-256 before extraction; verify the included inner ZIP checksum and manifest source, run IDs and file hashes; compare external and internal manifest. Never use a latest URL or another build as a substitute. Retain the original immutable artifact and acceptance logs.

## Retirement and consumer promotion

- Private master commit `563151d41b96ed77256617da9e4927fb402fc636`: legacy CI is manual-only; historical DLL export requires explicit opt-in. No original source, past CI artifact, or frozen compatibility branch deleted. The historical 0.6.1 recovered workflow itself depends on private run 46830766213; preserve it. Remaining private branches are not certified retired.
- Media Suite active adoption documentation now references the public source; its vendored resource did not change. The automatic documentation-push CI is 49223737688, not a rerun of certified public UI.
- Local production DLL hashes and existing release pins remain unchanged. Candidate WPF certification overrides must never bypass the existing publish guard. Token-only apps need no binary dependency.
- After physical acceptance and explicit owner approval, publish only the exact accepted package; use immutable release asset hashes and source, preserve previous approved artifact and consumer pins for rollback. Promote each consumer at its current reviewed head, verify exact deployed DLL identity/hash, preserve distinct WPF/WinForms ABI, and run only its required affected checks. Do not copy the candidate blindly into every repository, do not claim pinned historical gates cover newer heads, and do not touch paused applications without owner authorization.

## Physical and approval gate

Use [FINAL-PHYSICAL-QA-CLAUDE-DESKTOP.md](FINAL-PHYSICAL-QA-CLAUDE-DESKTOP.md), exact host preview, mixed DPI/multiple monitors, actual GPU and fallback, accessibility, input/z-order, resource churn and device/lifecycle recovery. Record exact archive and inner hashes, environment and per-gate results. If any gate fails or no physical device is available, retain NOT_TESTED/FAIL/BLOCKED as appropriate. Owner approval is a separate explicit action; no automatic publication or promotion.

Prior GearWin retry passed 1971/1971 but the intermittent diagnostic lease contention remains recorded and must not be called permanently fixed. No GearWin source change here.

## CLOSURE 11 — actual archive readback and consumer preflight

The actual downloaded outer archive and inner ZIP were independently verified against locked SHA-256 and exact manifest/member identities. Use `tools/roadmap/verify-unified-adoption.py` with `--archive <original Actions archive> --lock docs/roadmap/OPSIS-UI-CANONICAL-PROVIDER-LOCK.json`; add `--plan docs/roadmap/OPSIS-UI-ADOPTION-PLAN.json --consumer <id> --checkout <local checkout>` for read-only baseline preflight. No extraction, build, installation, publication or changes. The 14-row plan is not evidence that consumers have adopted the candidate. Historical branch workflows remain recoverable, not technically disabled. All three exact public CI remain successful; no reruns. Physical acceptance and approval remain mandatory.

## CLOSURE 12 — verified consumer baselines and WPF candidate lock preview

14 exact remote trees and 11 actual committed DLL hashes verified; two current heads refreshed with identical baseline blobs. The standalone WPF artifact [16716909385](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215909/artifacts/16716909385) was downloaded and cross-verified against the unified package. Add `--wpf-archive <original WPF Actions archive>` to the read-only verifier to emit the exact proposed lock; this is not a production pin change. Do not mix the separate WPF artifact ZIP checksum with the unified ZIP checksum. Historical private repository workflows remain technically enabled on some branches: repository-level retirement requires an authorized settings operation not available through the current connector. Preserve history and existing recovery artifacts; no new publication.

## CLOSURE 13 — final actionable handoff

The accepted provider and its three successful CI remain unchanged. `tools/roadmap/stage-ui-adoption.py` creates review-only proposed primary dependency files and matching rollback originals outside a clean, exact consumer checkout. Run it with `--archive <original Actions archive> --wpf-archive <original WPF Actions archive> --lock docs/roadmap/OPSIS-UI-CANONICAL-PROVIDER-LOCK.json --plan docs/roadmap/OPSIS-UI-ADOPTION-PLAN.json --consumer <id> --checkout <local checkout> --output <new directory outside checkout>`. Exact primary project pin source verified for 11/11 binary rows; actual archives and synthetic checkout tests 9/9. This does not constitute consumer staging on a real checkout, integration/build, physical acceptance, or publication. For WinForms, the preview is the core DLL and primary pin only; host/plugin/installer coordination and optional Composition remain subject to affected checks. For WPF, original publish guards remain as-is; old adoption branches without candidate guards require review before promotion. No automatic apply or publish path exists.

Repository-wide retirement is an owner settings operation: [private Opsis.UI Actions settings](https://github.com/gs-applabs/Opsis.UI/settings/actions), Actions permissions > Disable actions > Save, if historical CI recovery is no longer needed by default. Preserve all history and artifacts. The connector cannot perform that setting change. Do not disable Actions in the public repository. No further identical provider closure pass is warranted without new evidence, owner action, or an actual failed gate.

## CLOSURE 14 — Chronikologio 2.0.0 published

Owner resumes scoped UI adoption preparation. Public [v2.0.0](https://github.com/gs-applabs/san-shmera/releases/tag/v2.0.0) tag `28110ef970f07f13cf4d10c69a45168abb2b1f3c`; installer and plugin SHA-256 from release API. Tag commit unsigned. Two separate review-only primary dependency rows (WinForms and WPF) at `ffeab23d21eef6f13e5099ee7b37489adc610afb` verified against exact Git tree and SHA pin source; 16 rows, 13 binary rows (identical previously verified blobs), 13 exact pin checks. Run both staging previews independently, review and coordinate rollback and affected host/standalone tests before any production change. No physical acceptance, no candidate release, no production pins changed. Main plugin E2E 49199472858 failed because it read the legacy 1.2.1 version; corrected to WPF project in `ffeab23d21eef6f13e5099ee7b37489adc610afb`, replacement CI not yet verified. GearWin remains paused; no changes to published tag or assets.
