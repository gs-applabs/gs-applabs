# KOMBO 4.9.10

Verified 10/18 (55.56%), implemented additional 1, unassessed 7.

## Existing / evidence
5853141 exact 200/200 PASS; authorized local kombos-auto discovery without provider call, hashed optional token, bounded fallback/no duplicate charged request, central order, cancellation. AnywhereBar tray fallback/hotkey conflict, encrypted atomic settings. Explicit baseline reinstall recovery passed previously, not interrupted transaction. Installer push gate suspended.

## Remaining Claude nonvisual
Actual per-app permission/auth and external clients, optional local models/budget limits, conversation/memory import-export, typed command/artifact consent, plugin trust/marketplace/provider privacy, actual OPSIS/Crawler integration, AnywhereBar shell negotiation/shutdown visibility and physical usability; legacy token-free loopback unauthenticated. No paid calls by default.

## ChatGPT exclusively
Chat surfaces, AI catalog, AnywhereBar appearance, settings/provider status, onboarding/icons/branding.

## Source refs
- gs-applabs/Kombos · master · https://github.com/gs-applabs/Kombos/commit/5853141beec77cad53aab16e40668488d9f5b446 · active
- Local roadmap: docs/GATEWAY-CLIENT-CONTRACT.md
- Local roadmap: HANDOFF.md

## Reconciled package scope and criteria

### GS2-U04 — Loaded WPF DLL Kombos
Verify exact output/loaded WPF assembly and hash, prior post-test failure evidence; no repeat of passed scope.
Dependencies: GS2-U02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-U04.1 | verified | Pin Kombos WPF dependency and installed hash |
| GS2-U04.2 | verified | Pass exact WPF consumer build and tests |
| GS2-U04.3 | verified | Certify candidate lifecycle without publication |

### GS2-K01 — AI provider/privacy/plugin trust
Existing PluginTrust and GatewayServer; consent, scoped tokens, no paid calls by default.
Dependencies: GS2-G05, GS2-U04; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-K01.1 | verified | Verify plugin trust and loopback request admission |
| GS2-K01.2 | verified | Reject malformed HTTP content and message payloads |
| GS2-K01.3 | verified | Prevent provider error secrets leaking to client or diagnostics |

### GS2-K02 — Shared opt-in gateway
Authenticated local gateway, request limits/cancel/timeout/fallback and typed API.
Dependencies: GS2-K01, GS2-G04; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-K02.1 | verified | Bound gateway cancellation and listener restart |
| GS2-K02.2 | verified | Prevent duplicate paid fallback after response failure |
| GS2-K02.3 | implemented | Run cross-app permission and provider fallback tests |

### GS2-K03 — AnywhereBar/commands
Command palette, conflict-free global shortcuts/overlay, explicit action registration.
Dependencies: GS2-K02, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-K03.1 | unassessed | Verify existing AnywhereBar and shell integration |
| GS2-K03.2 | unassessed | Exercise optional shell negotiation |
| GS2-K03.3 | unassessed | Test visibility and fallback under host shutdown |

### GS2-K04 — Kombos release acceptance
Exact build/tests/privacy, optional provider smoke and WPF acceptance; installer last.
Dependencies: GS2-K02, GS2-K03, GS3-K05, GS2-U07, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-K04.1 | verified | Verify exact WPF installer and update payload |
| GS2-K04.2 | verified | Run clean lifecycle and rollback acceptance |
| GS2-K04.3 | unassessed | Complete physical usability gates |

### GS3-K05 — Provider resilience/local AI/tool permissions
Optional local models/providers, budget/cancel/timeout, conversation/memory import-export, privacy/redaction/plugin permissions; typed commands/artifacts, no arbitrary privileged shell, registered AnywhereBar.
Dependencies: GS2-K01, GS2-K02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-K05.1 | unassessed | Recover exact gateway follow-on requirement |
| GS3-K05.2 | unassessed | Implement approved permission fallback in existing gateway |
| GS3-K05.3 | unassessed | Verify cross-app acceptance |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).

## R4 — source-first cross-application visual GIGA PASS · 2026-12-15

[Source 198bff0](https://github.com/gs-applabs/Kombos/commit/198bff0039c69e3cc6f1aad99e09001810530a91) — Responsive chat/status bar; wrapping task and token information, full status tooltip and polite live progress announcements. Remaining provider/catalog/AnywhereBar visual closure and broader UI review.

User directs visual implementation first, all certification last. All new source commits carry [skip ci]; no new CI requested, no installer/release/intro or approved-media changes. Source diff readback only, not compile/native/visual approval. 16 source commits, 26 branch-file changes (includes 14 locale files and independent Media branches), +250/−53 lines across 10/11 active visual objects; GearWin existing 8/8 source packages unchanged, no duplicate work. 10/11 (90.91%) is pass coverage only, not visual backlog completion. No operational criteria credited: R4 112/312 verified (35.90%), 125/312 including implementation (40.06%); app metrics retained. OPSIS.UI 16/18, 17/18 including implementation; Cinematic 55/75 implemented unchanged. R4.1 prior estimates retained (77% HELLENIKA, 82% PGK, 79% roadmap, 20/20 partial, 0 certified weighted points).

## R4 — source-first cross-app visual GIGA PASS 02 · 2026-12-15

[Source 9e0c05c](https://github.com/gs-applabs/Kombos/commit/9e0c05c858b3996635bcafde4f440f9d414764c1) — Existing AnywhereBar: fixed bottom response actions outside the scrolling response, accessible live result/hint and larger submit target. Existing provider execution, cancellation, copy and append unchanged.

Pre-edit deduplication: inspect latest branch head, relevant sibling branches, ancestry, actual files and existing partial features. If head advances, re-read and reconcile changed files; preserve parallel work. Extend existing owners only; skip already complete work, do not overwrite approved assets or frozen packages. This is a standing rule for future visual passes. Eight source commits, nine files, +146/−42 lines attributable to this pass after excluding the parallel PGK MainWindow change. Exact commit ancestry/diff readback only, no compile, CI requested, screenshot or native certification. All source commits [skip ci]. No intro, installer, binary repin, new approved media or release. R4 baseline remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); R4.1 previous estimates 77% HELLENIKA, 82% PGK, 79% roadmap, 20 partial, 0 certified; not recalculated.

## R4 — source-first visual GIGA PASS 03 · 2026-12-15

[Source 08feb9b](https://github.com/gs-applabs/Kombos/commit/08feb9b174691afc02d85a4f9f1eaab4efb74858) — Existing AgentSettingsWindow expanders and credential controls retained. Label association for agent/API key/presets, readable live central-agent status, consistent control sizes, themed vector clipboard and delete icons. Existing code-behind handlers inspected, no storage/provider/API key behavior change. Remaining non-Greek accessibility string localization and wider catalog review are not claimed complete.

User's standing rule: inspect current branch heads, relevant source and earlier implementations before every change; reuse partial/complete implementations and edit only residual gaps. Source first, certification last. Eight new implementation commits across seven active visual objects (Media CSS synced on two existing branches), nine branch-file changes; no new CI requested, all source commits [skip ci]. No builds, live visual tests, installer, intro, binary pin or release changes. Central R4 snapshot remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); no new operational criterion credit. Cinematic ledger remains 55/75 implemented (73.33%); R4.1 previous estimates are not recalculated, 20 partial tasks, no new certified weighted points.
