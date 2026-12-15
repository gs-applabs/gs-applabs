# OPSIS News Crawler

Verified 8/21 (38.10%), implemented additional 1, unassessed 12.

## Existing / evidence
2c4b34f saved article reload and cross-session protection; disk lease and atomic writes source-only. Scoped hosted/standalone, provider budgets/dormant classification, economics/alerts evidence retained.

## Remaining Claude nonvisual
Canonical RSS/news/weather/financial data owner, yfinance 15-minute cadence as configured/available, source timestamps, rate limits/offline/backoff; persist after install; calendar/alert dedup, economics/dividends and optional KOMBO/Chronikologio integration, existing 0.7 adapter and one ticker per surface. Current exact functional/host test then installer.

## ChatGPT exclusively
Ticker/widget/card layouts, themes, icons, live previews and UI languages.

## Source refs
- gs-applabs/OpsisNewsCrawler · main · https://github.com/gs-applabs/OpsisNewsCrawler/commit/2c4b34fcd816450f2f973881f0320ae73d1481b3 · active

## Reconciled package scope and criteria

### GS2-N01 — 0.31 host/UI compatibility
0.31 standalone and exact 0.6.1 host pin; legacy 2.8 via 0.30.1; no hash bypass.
Dependencies: GS2-G04, GS2-U01, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-N01.1 | verified | Verify single Crawler integration identity and package contract |
| GS2-N01.2 | verified | Exercise hosted and standalone modes independently |
| GS2-N01.3 | unassessed | Pass exact current provider integration matrix |

### GS2-N02 — Canonical news/weather/economy provider
One provider owner, cache TTL/source timestamps and attribution, failure handling.
Dependencies: GS2-N01, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-N02.1 | verified | Enforce shared provider request budgets across parallel refreshes |
| GS2-N02.2 | verified | Track first failure and dormant classification across retries |
| GS2-N02.3 | implemented | Verify real provider cadence and cancellation matrix |

### GS2-N03 — Calendar/alert feed
Feed contract, cross-app dedup and bounded notification dispatch.
Dependencies: GS2-N02, GS2-C02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-N03.1 | unassessed | Verify calendar feed contract and alert lifecycle |
| GS2-N03.2 | unassessed | Exercise duplicate alert prevention and settings persistence |
| GS2-N03.3 | unassessed | Run actual cross-app feed test |

### GS2-N04 — Optional AI gateway
Use Kombos optional gateway; no new credential store/mandatory paid API; local fallback.
Dependencies: GS2-N02, GS2-K02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-N04.1 | unassessed | Recover exact cross-app provider requirements |
| GS2-N04.2 | unassessed | Implement approved permission and fallback bridge |
| GS2-N04.3 | unassessed | Test host and gateway interoperability |

### GS2-N05 — Standalone/plugin acceptance
Supported host compatibility, security/feed and exact installer; 3.6 adapter separate.
Dependencies: GS2-N01, GS2-N02, GS2-N03, GS3-N07, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-N05.1 | verified | Verify standalone and integrated installer payloads |
| GS2-N05.2 | verified | Test update helper and rollback |
| GS2-N05.3 | verified | Pass final packaging gate without publication |

### GS3-N06 — 0.7 ticker/widgets/taskbar adapter
Existing plugin/WidgetStudio/TaskbarWindow and COEXISTENCE; one ticker per surface, host reservations; lifecycle, DPI/theme/permission/fallback, compatible separate legacy artifact.
Dependencies: GS2-N01, GS3-U10, GS3-O23, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-N06.1 | unassessed | Recover exact SDK/UI extension requirement |
| GS3-N06.2 | unassessed | Integrate Crawler capability using existing host contract |
| GS3-N06.3 | unassessed | Verify provider acceptance without parallel engine |

### GS3-N07 — Feed quality/economy/alerts
RSS/news/weather/commodities/currencies/calendar/dividends, timestamps/rate limits/offline/retries/dedup/opt-in; cultural feed contract and optional Kombos.
Dependencies: GS2-N02, GS2-N03; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-N07.1 | verified | Verify economic calendar and price weather alert rules |
| GS3-N07.2 | unassessed | Exercise retry cadence and resource limits |
| GS3-N07.3 | unassessed | Validate live provider coverage |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).

## R4 — source-first cross-application visual GIGA PASS · 2026-12-15

[Source a2a0b54](https://github.com/gs-applabs/OpsisNewsCrawler/commit/a2a0b54d555af02a36905952eca0f244607eb1ac) — Adaptive two-row live preview header/toolbar, DPI sizing, corrected dock order, themed channel picker, accessible play/pause/maximize/restore/channel labels and tooltips, five new localized strings in each of 14 shipped locale files (70). Remaining ticker/widget/finance/weather visual review. No navigation or privacy policy change.

User directs visual implementation first, all certification last. All new source commits carry [skip ci]; no new CI requested, no installer/release/intro or approved-media changes. Source diff readback only, not compile/native/visual approval. 16 source commits, 26 branch-file changes (includes 14 locale files and independent Media branches), +250/−53 lines across 10/11 active visual objects; GearWin existing 8/8 source packages unchanged, no duplicate work. 10/11 (90.91%) is pass coverage only, not visual backlog completion. No operational criteria credited: R4 112/312 verified (35.90%), 125/312 including implementation (40.06%); app metrics retained. OPSIS.UI 16/18, 17/18 including implementation; Cinematic 55/75 implemented unchanged. R4.1 prior estimates retained (77% HELLENIKA, 82% PGK, 79% roadmap, 20/20 partial, 0 certified weighted points).

## R4 — source-first cross-app visual GIGA PASS 02 · 2026-12-15

[Source ddc644a](https://github.com/gs-applabs/OpsisNewsCrawler/commit/ddc644aa4bbde5c1f96532e9fbc46f54bbca9578) — Existing portfolio presentation: wrap toolbar, both-axis grid scrolling, minimum name column width, contrast-adjusted positive/negative data and accessible summary. Earlier ticker visual d14e2618 is ancestor. Existing prices/calculation and timer unchanged.

Pre-edit deduplication: inspect latest branch head, relevant sibling branches, ancestry, actual files and existing partial features. If head advances, re-read and reconcile changed files; preserve parallel work. Extend existing owners only; skip already complete work, do not overwrite approved assets or frozen packages. This is a standing rule for future visual passes. Eight source commits, nine files, +146/−42 lines attributable to this pass after excluding the parallel PGK MainWindow change. Exact commit ancestry/diff readback only, no compile, CI requested, screenshot or native certification. All source commits [skip ci]. No intro, installer, binary repin, new approved media or release. R4 baseline remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); R4.1 previous estimates 77% HELLENIKA, 82% PGK, 79% roadmap, 20 partial, 0 certified; not recalculated.

## R4 — source-first visual GIGA PASS 03 · 2026-12-15

[Source b798a03](https://github.com/gs-applabs/OpsisNewsCrawler/commit/b798a03bb027bf6c99f4b7ff155873bf51a96e75) — Existing WeatherMapForm reused, replace overlay that covered map controls with scrollable semantic readings panel, responsive grid (side by side or stacked), forced colors and full-width data wrapping. Existing encoded readings, map source, security policy and provider code unchanged. No new weather engine or map source.

User's standing rule: inspect current branch heads, relevant source and earlier implementations before every change; reuse partial/complete implementations and edit only residual gaps. Source first, certification last. Eight new implementation commits across seven active visual objects (Media CSS synced on two existing branches), nine branch-file changes; no new CI requested, all source commits [skip ci]. No builds, live visual tests, installer, intro, binary pin or release changes. Central R4 snapshot remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); no new operational criterion credit. Cinematic ledger remains 55/75 implemented (73.33%); R4.1 previous estimates are not recalculated, 20 partial tasks, no new certified weighted points.
