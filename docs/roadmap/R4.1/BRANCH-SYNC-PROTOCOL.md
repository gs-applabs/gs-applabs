# R4.1 — mandatory source reconciliation / SYNC01

Owner decision 2026-12-17: all branches must be reconciled, all parallel work scanned to avoid conflicts and repeated implementation. Applies to every ChatGPT/Claude/Codex lane, every application, source, visual and permitted editorial work. Source-first policy and no release without approval remain.

## Preflight, before every pass

1. Read latest MASTER-ROADMAP, TASKS, owner handoff and this protocol. Enumerate **all pages** of visible repository branches and open PRs, including forks' head SHA and target. Compare with preceding snapshot; inspect changed heads and relevant source. Missing access, truncated inventory, unrelated history or unpinned sources are blockers, not success.
2. Select one agreed integration candidate per application/version, never assume default branch is the newest development source. Pin exact target and every contributing head. Compare common ancestors, complete tree/path changes and intended scope, including content already equivalent despite different commits. For GitHub compare caps use complete trees or local Git exact diff. A branch name or commit count is not evidence.
3. Record per-file/criterion owner and intended paths in existing task/handoff record. Reuse tools/roadmap/file_scope_lease.py for cooperating local processes using the same registry; acquire across the actual edit transaction. Remote sessions require shared ownership records and SHA rechecks; the local lease is not a distributed lock. No parallel writes to overlapping paths without explicit reconciliation.
4. For each branch disposition: already included (ancestry and exact evidence), integrate exact nonoverlapping deltas, resolve overlapping hunks with both source intents retained, superseded by demonstrably stronger current implementation, historical/recovery-only (retain provenance), or blocked/unresolved. Never mark an entire branch merged merely by copying a few files. No fake merge parent, arbitrary ours/theirs, force push, deleting/archiving branches, reverting release identity, or merging future R4.5 into R4.1.
5. Immediately before publishing, re-read target, source refs, affected blob SHAs, open PR/ownership changes. If any relevant head moves, re-evaluate. Publish only expected-SHA/nonforce updates. Read back merge parents, tree, refs and current source. Record exact commits and unresolved files in central handoff. No automatic release or certification; tests/builds remain separate. Full source completion requires disposition for every visible branch and exact current source coverage, not just snapshot counts.

## SYNC01 initial result

16 visible repositories: 13 nonarchived (510 branch refs, 188 open PRs) and 3 archived predecessors (31 refs, 12 open PRs, read-only). Snapshots A/B/ARCHIVED under audit/ are time-of-read receipts, not live locks. Private Pagkosmia-Logotechnia is recovery-only; archived repositories remain read-only; unlocated repositories remain blockers.

GearWin: c202a0d58af2ef8000e0354f307c0923a30445f4 real two-parent source merge, both active 7.5 development refs advanced, 19 changed second-parent paths reconciled, 11 overlaps reviewed. Keep both histories and continue from common head; default master untouched.
Chronikologio: b2bad60173baada2065bcb06a6e8c84c42fc8a7b real two-parent candidate merge, five exact nonoverlapping paths and DST-aware scheduler hunks incorporated; default main untouched.
OPSIS: current develop head advanced during inventory to 20d7d6a3fdcbb8eccb49db5da1727437a2ef33d1; Claude head 449808396c60bca78ca2c08abddc6fa018bc7d0c, common b183c178; 41 identical changed paths, 1 nonoverlapping document, 12 overlapping source paths require review. No blind merge.
OPSIS.UI/Cinematic: UI nonvisual delta 7 paths including 5 overlaps, R134 divergent comparison capped at 300 files, requires complete-tree reconciliation. Media Suite, Kombos, Crawler and remaining legacy/reader branches not fully reconciled. Kombos active-vs-master 5 nonoverlapping and 3 overlapping paths, not merged. Actual code/visual/corpus source completion remains unmeasured.

## Local exact preflight helper

Run `python tools/roadmap/branch_preflight.py --repo gs-applabs/GearWin --clone PATH --target feature/gearwin-7.3-ux-quick-wins --path wpf/OptimizerWpf/Services/UpdateSelection.cs --output NEW-RECEIPT.json`.
Requires Git and authenticated GitHub CLI, a full clone, and explicit intended paths. Fetches local tracking refs only; never pushes, checks out, merges, edits user files or creates remote branches. Reports per distinct head exact ancestor relation and changed paths intersecting intended scope, open PRs and snapshot drift. Exit 2 means review/blocker; no automatic conflict resolution or cross-session lock. Re-run before commit; use existing lease around local edits. New script not executed in this session.
