# No duplicated work

Check exact live HEAD, dirty worktrees, paginated PR/branches, merge base, changed files, git log --left-right --cherry-pick BASE...HEAD and git patch-id --stable. Semantic comparison required; titles alone not proof. For corpus use canonical work/passage/source SHA and compare all overlays/prior corrections. Preserve previous successful unchanged evidence; only repeat targeted changed/failed/uncovered scope.

Private coordination lease keys: repo, branch, semantic owner, exact file paths or passage IDs+hash. Record task_id, actor, observed_head, nonce, claimed_at, expires_at, state. Claim/update with CAS on previous revision; release only own nonce. Stale lease: inspect PR/worktree/commit first. If shared lock unavailable, disallow simultaneous same-scope writers; sequential exclusive work or blocked. Protocol supplied, not deployed distributed lock.

Unassessed → audit owner; source present → validate; implemented → verified only complete scoped exact acceptance. Reconcile before advancing; record evidence IDs/history and actual blockers. Do not count lane splits, test counts, reports, visual previews or synthetic corpus as full features. Do not silently drop old IDs. Old original requirement scope not byte-verified; recover and compare. Update central record and app-local roadmap with expected SHA; on conflict refresh and reconcile.
