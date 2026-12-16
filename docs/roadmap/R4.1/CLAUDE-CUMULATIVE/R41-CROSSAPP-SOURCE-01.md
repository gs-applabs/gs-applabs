# R41-CROSSAPP-SOURCE-01 — 2026-12-16

Five actual source increments. Reader lanes HELLENIKA and Pagkosmia-Logotechnia (public and private) excluded. No tests, builds, deliberate CI dispatch, new certification credit or release approval. Global source closure remains false. This delta supplements START-HERE and TASKS-SCOPE.

| Application | Branch | Exact source commit | Workstreams |
|---|---|---|---|
| Kombos | master | [80544a4](https://github.com/gs-applabs/Kombos/commit/80544a4d9af6cff727ebbb0d3bd4ec654bde9007) | K01/K02/K05 |
| News Crawler | main | [60b1c87](https://github.com/gs-applabs/OpsisNewsCrawler/commit/60b1c872ba032b8b3e0575da1bcafc6db418c854) | N03/N07 |
| GearWin | feature/gearwin-7.3-ux-quick-wins | [98280f5](https://github.com/gs-applabs/GearWin/commit/98280f5330196d9902de0ca69b6705f56d37e493) | W01/W05 |
| OPSIS | develop/3.6.0.3800 | [5e24b07](https://github.com/gs-applabs/Opsis/commit/5e24b076e9997cd0f7a42bb7240844872294ff81) | O03/O05/O26 |
| Website/distribution | main | [5568e30](https://github.com/gs-applabs/gs-applabs/commit/5568e30702a8a0d7bd476684d66ada0e7ff840c7) | D01/GOV-DISTRIBUTION |

## Independent review
- Kombos: reject unsupported completion options, message fields and named routes before paid provider calls. Legacy omitted model and kombos-auto remain. Test auth/fallback and client compatibility (optional defaults now rejected). No complete token budget or tool permission implementation claimed.
- News Crawler: equal-timestamp conflicting accepted quote values no longer flip session-local alert latch; reject unknown metrics. Test clone and actual settings state-copy paths, hysteresis, older observations; restart persistence remains open.
- GearWin: elevated unprotected tool consent tied to resolved file identity and SHA256, rechecked after prompt. Missing/unreadable/empty/over-256-MiB fail closed; existing mock tests with nonexistent files need review. Check timestamp-preserving replacement, links, prompt mutation, UI latency. Not atomic execute-by-handle or a complete TOCTOU defense.
- OPSIS: atomic in-process Shell Picker reentry admission, existing compatibility checks repeated before persistence and activation, native preference readback and refresh. Check rollback and simultaneous owner transitions in disposable Windows VM; no process-wide ownership proof.
- Website: exact reviewed release/asset identity gate and atomic catalogue update. Empty approval file retains previous entries, not newly approved. Verify duplicate keys, mismatches, unchanged metadata, real downloaded bytes, native acceptance. No promotion or deployment requested.

Selected active refs audited; exhaustive all-branch source audit not completed. Parallel central changes caused optimistic update attempts to fail; preserve all other lanes and reconcile this delta into the next master roadmap snapshot. Do not mark any workstream complete based solely on these increments.
