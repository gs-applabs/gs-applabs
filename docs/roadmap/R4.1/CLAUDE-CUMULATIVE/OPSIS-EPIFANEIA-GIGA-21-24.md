# OPSIS 3800 — EPIFANEIA GIGA 21–24 cumulative source delta

Date: 2026-12-17. Branch: `develop/3.6.0.3800`.

- PASS 21: 3b9bf4ebaf4537ce05cd41e51c8aa09aa9f05214
- PASS 22: 2b0ffe80993584f581733b5bf1a6f101ad78866d
- PASS 23: 6548f96370bc72995fbbcf907e1c81039f8e7649
- PASS 24: d3d157d66d69dc00375127dbabe60ac422ba165e

PASS21: previously proposed EPIFANEIA identity recovered from prior conversation (original proposal for desktop customization), now module branding at user request; retains descriptive Restore Windows Aero features / Επαναφορά δυνατοτήτων Windows Aero and all serialized setting keys. Not a shell, provider executable or third-party integration. PASS22: reuse existing RecoveryHub owned-settings durable journal and flushed snapshots for three Shell Picker visual files, before/after digest checks, no duplicate recovery engine, taskbar cache invalidation; owner activation remains separate through ShellAuthorityManager and a committed visual profile is retained if activation fails. PASS23: up to 16 local read-only Explorer tabs, per-tab navigation history, filter, sort, view, hidden files, named session save/open-all via existing ExplorerSessionStore, shared era caption button art in Shell Picker preview. PASS24: existing optional Windhawk signed CLI bridge with on-demand version, target configuration, conflict/owner admission diagnostics; fail closed on missing, disabled or contradictory discovered mod configuration and isolated sessions. No generic typed metadata editor or stable CLI runtime parity claim; no external execution performed. Existing source baseline and other sessions preserved.

## Claude handoff (not executed)

- Build exact integrated head on Windows x64 .NET 11; review source and prior cumulative Aero handoffs.
- Verify original saved setting migration, EPIFANEIA label and localization, independent shell and native visual settings; no brand migration of internal keys.
- Verify recovery journal refactor for ordinary owned-settings restore and Shell Picker visual batches, missing files, digest conflicts, interrupted writes, snapshot integrity, startup recovery and taskbar cache invalidation. Visual commit and owner admission remain separate; no atomicity claim spanning both journals. Check unexpected activation/refresh failure message and retained profile.
- Verify browser tabs, rapid keyboard navigation, large/removed folders, switch/close behavior, saved sessions and duplicate folder handling, DPI and era rendering. Browser still delegates file mutation/execution to native Explorer; no unsafe shell replacement.
- Verify actual installed signed Windhawk CLI and host, disabled/ambiguous mods and per-scope conflicts, target key/type readback and receipts. Stable 1.7.3 and 2.0 beta provider parity remain unverified. No provider installs, enablement, third-party writes, generic settings execution or elevation performed by ChatGPT.
- Residual production work remains: genuine compositor refraction and Desktop Peek hover, complete Explorer operations and historic fidelity, typed conditional Windhawk settings, full native owner handoff/cross-journal crash atomicity. No new certification credit.
