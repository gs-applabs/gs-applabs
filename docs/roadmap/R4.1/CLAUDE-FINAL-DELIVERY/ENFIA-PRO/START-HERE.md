# ENFIA Pro — CLAUDE FINAL CLOSURE R4.1

Read CLAUDE.md, LOCK.json, TASKS.json, CI-EVIDENCE.json and ACCEPTANCE.md. Use the existing repo, not a reconstruction. Pinned candidate: fa8e76d0b00aee6c50873d44fc699153dd38f743 (main). Historical roadmap source: 71264eb44c0fb4e3f1ac362c23ef55befcc4a7f5. Run fetch-handoff.py from an authenticated git environment to create a detached checkout; recheck live branches, commits, PRs and CI before touching code. Reuse existing work; reconcile real residuals. Do not start R4.5. No release authorization.

## Existing documentation at the locked source
- [ROADMAP.md](https://github.com/gs-applabs/EnfiaPro/blob/fa8e76d0b00aee6c50873d44fc699153dd38f743/ROADMAP.md)
- [docs/R41-TAX-YEAR-INPUT-AUDIT.md](https://github.com/gs-applabs/EnfiaPro/blob/fa8e76d0b00aee6c50873d44fc699153dd38f743/docs/R41-TAX-YEAR-INPUT-AUDIT.md)
- [Cumulative app handoff](https://github.com/gs-applabs/gs-applabs/blob/71264eb44c0fb4e3f1ac362c23ef55befcc4a7f5/docs/roadmap/R4.1/CLAUDE-CUMULATIVE/apps/EnfiaPro.md)
- [Central residual audit](https://github.com/gs-applabs/gs-applabs/blob/71264eb44c0fb4e3f1ac362c23ef55befcc4a7f5/docs/roadmap/R4.1/ENFIA-APPLICATION-CLOSURE-AUDIT.md)

## Start
1. Authenticate with existing access; no credentials in files.
2. Record all branch tips/PRs; compare against the lock. Preserve historical refs; do not force-push/delete.
3. Run exact baseline tests; investigate failures, not bypasses.
4. Execute TASKS.json in priority order, record evidence, then reconcile central roadmap. Report percentages for implementation and verification separately. Unknown stays unknown.
