# OPSIS Media Suite — CLAUDE FINAL CLOSURE R4.1

Read CLAUDE.md, LOCK.json, TASKS.json, CI-EVIDENCE.json and ACCEPTANCE.md. Use the existing repo, not a reconstruction. Pinned candidate: d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf (chatgpt/r4-visual-closure). Historical roadmap source: 71264eb44c0fb4e3f1ac362c23ef55befcc4a7f5. Run fetch-handoff.py from an authenticated git environment to create a detached checkout; recheck live branches, commits, PRs and CI before touching code. Reuse existing work; reconcile real residuals. Do not start R4.5. No release authorization.

## Existing documentation at the locked source
- [docs/START-HERE-HANDOFF-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/START-HERE-HANDOFF-EL.md)
- [docs/CLAUDE-CODE-RC1-HANDOFF-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/CLAUDE-CODE-RC1-HANDOFF-EL.md)
- [docs/RC1-ACCEPTANCE.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/RC1-ACCEPTANCE.md)
- [docs/RC1-FUNCTIONAL-ACCEPTANCE.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/RC1-FUNCTIONAL-ACCEPTANCE.md)
- [docs/RC1-CONTROL-AUDIT.csv](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/RC1-CONTROL-AUDIT.csv)
- [docs/MEDIA-SUITE-3.0-MASTER-ROADMAP-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/MEDIA-SUITE-3.0-MASTER-ROADMAP-EL.md)
- [docs/R41-SYNC02-VISUAL-MERGE.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/R41-SYNC02-VISUAL-MERGE.md)
- [docs/PHYSICAL-AUDIO-ACCEPTANCE-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/PHYSICAL-AUDIO-ACCEPTANCE-EL.md)
- [docs/OPSIS-INTRO-ICON-HANDOFF-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/d9dbaae2a751a8f51f3d9d96e3f10675cc6d8ecf/docs/OPSIS-INTRO-ICON-HANDOFF-EL.md)
- [Cumulative app handoff](https://github.com/gs-applabs/gs-applabs/blob/71264eb44c0fb4e3f1ac362c23ef55befcc4a7f5/docs/roadmap/R4.1/CLAUDE-CUMULATIVE/apps/OpsisMediaSuite.md)

## Start
1. Authenticate with existing access; no credentials in files.
2. Record all branch tips/PRs; compare against the lock. Preserve historical refs; do not force-push/delete.
3. Run exact baseline tests; investigate failures, not bypasses.
4. Execute TASKS.json in priority order, record evidence, then reconcile central roadmap. Report percentages for implementation and verification separately. Unknown stays unknown.
