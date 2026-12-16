# R41-CROSSAPP-SOURCE-07 — 2026-12-16

Implementation-only; final improvements, corrections, tests, builds and certification delegated to Claude. HELLENIKA and both Pagkosmia repositories excluded. Two new functional packages; global source closure remains false.

| Application | Branch | Exact source commit |
|---|---|---|
| News Crawler | main | [f5b9a86](https://github.com/gs-applabs/OpsisNewsCrawler/commit/f5b9a86eb5e057c56b682e778b3dac4253c6b259) |
| GearWin | feature/gearwin-7.3-ux-quick-wins | [2c547ec](https://github.com/gs-applabs/GearWin/commit/2c547ecd119c1c12f0dfe3c396d5b1c940ec3390) |

- N04: optional authenticated Kombos loopback client integrated into the existing analysis assistant. Separate DPAPI-protected gateway token from Anthropic key; explicit kombos-auto and kombos-local routes, configurable loopback port, no redirects/proxy or implicit fallback; 900k request / 2MiB response budgets. Provider changes clear conversation and revoke portfolio sharing. Local route depends on Kombos local model configured in a compatible source candidate (PASS06); auto route may incur charges. Claude owns integration/build, settings persistence, control visibility/layout, actual DPAPI and privacy lifecycle, bilingual wording, and native gateway acceptance. No live request sent.
- W01: six native Windows diagnostic console actions wired to the existing Advanced toolbox, using fixed system paths (DirectX Diagnostic Tool, System Information, Resource Monitor, Performance Monitor, Event Viewer, Reliability Monitor). Existing shell handoff for five actions; Reliability Monitor invokes fixed perfmon.exe /rel directly and inherits the process token. No free-form arguments, no repair or system change performed. Claude owns privilege/UI review, localization (native English labels in this source increment), actual launch behavior and final polish. Existing diagnostic and maintenance owners retained.

Seven cumulative cross-app passes: 22 source increments (5+4+3+3+3+2+2). Historical scope baseline 117/264 implemented-or-verified (44.32%), 104/264 historically verified (39.39%), cinematic 55/75 separately. 73 workstreams had codeComplete=null at PASS06 baseline. Do not equate these historical figures to present code-only completion or promote criteria by commit count. No tests/builds/CI dispatch/release here. Reconcile this delta in current MASTER ROADMAP without overwriting parallel lanes.
