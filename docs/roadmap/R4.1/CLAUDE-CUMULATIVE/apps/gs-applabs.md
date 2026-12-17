# gs-applabs

Priority: P1

## Selected branch refs (live observation, not acceptance)
- main: https://github.com/gs-applabs/gs-applabs/commit/f33d6d5bf0749fe90165be05ec45280fc4d430ae

## Existing implementation (historical roadmap evidence, reconcile exact head)
9 apps + UI library, 109 tour groups, 51 real screenshot-backed; preview/release separation implemented.

## Source residuals
Complete approved release manifest/updater catalog integration and missing verified metadata/admission; no preview download claims. 58 screenshots and true video recordings are media production, not coding.

## Claude acceptance
Browser, media, links, SHA-256, deploy/release acceptance.

## Workstreams
- gs-applabs-D01: Published catalog — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- gs-applabs-ACCEPT: Product release and acceptance — reconcile-current-source; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-19 — PASS 12/40 (2026-12-17)

[Website PASS 12 110f10f](https://github.com/gs-applabs/gs-applabs/commit/110f10f5b126d8a66081b8e6d5f73b2096316a40), main, parent 452c840: 17 files +54/-19 (13 HTML pages, site.js, tools/refresh_releases.py and two docs). Pinned 64 existing catalogue link fallbacks, including all 60 releases/latest anchors in the six download-enabled product page pairs and four stale homepage links. Client binding now checks exact repository/tag/installer/checksum/portable URL identity and bounded size/count and optional digest format; malformed/missing records disable dynamic links. Refresh rejects duplicate JSON fields and invalid publication timestamps/download counts. Existing approvals file remains empty, retained releases are not newly approved, and static fallbacks require synchronization on subsequent approved catalogue updates. The four development-only product pages and all existing media remain unchanged. No new installer/updater, release promotion, binary verification or deployment.

Checked live branches, no open PR; updater-standard branch is 574 commits behind and has no unique changes. Source commit expected-head guard succeeded; tree construction was split because of tool call limits, then corrected an invalid blob SHA without updating branch until the complete tree was ready. GitHub compare confirms exact file counts. No tests/builds/CI dispatch performed. Remaining: real release identity approvals and downloaded byte verification, manifest hosting/consumer adoption, automatic synchronization of static fallbacks with approved catalogue refresh, browser/media/installer acceptance, remaining screenshot/video assets and application updater parity. Verify no-JS pinned fallbacks, mismatched/missing catalogue records, all six valid historic records, preview no-installer pages, keyboard accessibility and actual deployed package. No source closure or release authorization.
