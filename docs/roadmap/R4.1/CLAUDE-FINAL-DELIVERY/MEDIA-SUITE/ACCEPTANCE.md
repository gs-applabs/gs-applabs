# Closure gates

## M-01 — P0
Synchronize all branch tips and PRs 55/45/3/51/47; inspect three historic divergent installer/flyout branches and any newer changes. Reconcile functional deltas (external session control, taskbar placement, global lock toast, Greek ID3) without restoring unsafe hooks or stale dependencies. No ancestry-only merge.

Evidence: Compare matrix with per-path disposition, preserved branches, exact candidate SHA.

Status: open/reconcile first.

## M-02 — P0
Complete installer lifecycle 50297869070 (cancelled). Verify install/upgrade/uninstall, exact payload/ASAR SHA256, preserved profile, prior installer identity, rollback, Defender freshness/retry. Do not waive security or mark cancelled as PASS.

Evidence: Fresh exact installer workflow and independent logs; no unsigned production release.

Status: open/reconcile first.

## M-03 — P0
Complete single configuration path, remaining IPC authorization audit, bounded preference read/write, path/media-ticket identity, async command gate and cancellation; run malicious input and stale sender tests.

Evidence: Criterion-level M01.2/M05.1 evidence; no blanket IPC approval.

Status: open/reconcile first.

## M-04 — P0
Complete real OPSIS host contract: shared UI 0.7 candidate after producer promotion, exact ABI/AUMID, multiple player isolation, restart, pause/resume, fallback and disposal; preserve production pins until verified.

Evidence: Installed host/plugin matrix with source+DLL hashes, GS3-M07.1/.2/.3.

Status: open/reconcile first.

## M-05 — P1
Visual matrix: all 20 skins/languages, Player, Flyout, Equalizer, Photo, Collage A3, Converter, Help, 100/125/150/175/200% DPI, narrow screens, RTL where supported, keyboard focus, contrast and reduced motion. Compare actual screenshots; preserve approved branding.

Evidence: Native screenshot evidence linked to exact revision; no fabricated screenshots.

Status: open/reconcile first.

## M-06 — P1
Reconcile R7 30fps authentic intro asset, first run/skip/mute/reduced motion and splash. Current historic R6 20fps evidence does not establish R7. Do not invent logo or substitute asset; block missing source.

Evidence: Asset identity, exact media hash and runtime test, or named blocker.

Status: open/reconcile first.

## M-07 — P1
Validate real codecs, subtitle round-trip/HTTPS/RAR, DSP, native transport, Collage A3 print/export and resource soak. Physical audio output explicitly optional per owner 18 Dec: NOT_TESTED if unavailable; real output errors remain failures. Real print and physical DPI remain separate.

Evidence: Exact workflow logs; distinguish software tests from physical acceptance.

Status: open/reconcile first.

## M-08 — P0
Map every historical requirement in TASKS.json; verify fresh exact consolidated candidate; no branch deletion or production promotion before authorization.

Evidence: Final report, updated central ledger, rollback plan and release candidate evidence.

Status: open/reconcile first.

## Release boundary
All actionable source and UI work must be dispositioned; separate software, visual, physical, and legal gates. Do not declare 100% without scoped proof. No public release authorized.


## Owner requirement — R41-INSTALL-REPAIR (2026-12-19)
- [ ] Reconcile the existing installer/update owner with the central `docs/roadmap/R4.1/INSTALLATION-REPAIR.md` contract. Exact-version Repair must preserve private data, settings and startup, restore verified owned payload, and pass native disposable repair, negative, and recovery tests independently of upgrade. No duplicate setup engine or release promotion. Kombos pilot remains pending full repair E2E.
