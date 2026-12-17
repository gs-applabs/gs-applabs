# OpsisNewsCrawler

Priority: P1

## Selected branch refs (live observation, not acceptance)
- main: https://github.com/gs-applabs/OpsisNewsCrawler/commit/d15a2aaebf49a1edf519e3939d1fb7d1d4264b43

## Existing implementation (historical roadmap evidence, reconcile exact head)
Standalone/plugin, saved articles cross-session atomic recovery, UI and provider foundations.

## Source residuals
Implement missing approved optional KOMBO bridge and 0.7 ticker/widget capability in existing plugin; close actual calendar/alert dedup persistence and provider backoff gaps after owner check. Do not rebuild existing RSS/financial provider.

## Claude acceptance
Live provider cadence/coverage and cross-app feed/host, installer.

## Workstreams
- OpsisNewsCrawler-N01: 0.31 host/UI compatibility — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-N02: Canonical news/weather/economy provider — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-N03: Calendar/alert feed — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-N04: Optional AI gateway — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-ACCEPT: Product release and acceptance — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-UI-ADOPTION: Canonical shared UI/host integration — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisNewsCrawler-N07: Feed quality/economy/alerts — reconcile-current-source; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-17

[Crawler 0a4a5b3](https://github.com/gs-applabs/OpsisNewsCrawler/commit/0a4a5b315e70df623c4ef77dd1d6b7987d06413b), main, parent f5b9a86: existing authenticated KombosAssistant validates nullable token, system/history and presence of user turn; local-only response requires returned model kombos-local, all completion responses require assistant role. One source file +15/-4. This is response-contract validation, not proof of actual model execution.

No new certification; tests deferred. Remaining widget and provider/calendar reconciliation open.
