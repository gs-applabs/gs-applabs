# R41-CROSSAPP-SOURCE-06 — 2026-12-16

Implementation-only; tests, builds, certification, final improvements and corrections delegated to Claude. HELLENIKA and both Pagkosmia repositories excluded. Source closure remains open.

| Application | Branch | Exact source commit |
|---|---|---|
| Shared governance | main | [b261ae3](https://github.com/gs-applabs/gs-applabs/commit/b261ae33bdb9f23ec64e4baddc8ab750478bb72c) |
| Kombos | master | [a5402b2](https://github.com/gs-applabs/Kombos/commit/a5402b2b4492da5843a59f4b0b066e8d44e80eb4) |

- GOV-OWNERSHIP: cooperative per-file OS-handle lock registry; ordered acquisition of overlapping canonical scopes, bounded wait, automatic release on process death without deleting stale lock files. Optional integration around the existing UI adoption staging read/preflight operation, not a distributed GitHub lock and not enforced across noncooperating workers. Registry must be trusted, local and shared. Does not lock the subsequent preview publication step or change production pins. Claude owns Windows/Linux lock semantics, process-death and conflict testing, integration with other writers.
- Kombos K02/K05: opt-in local model name in persisted settings; explicit kombos-local virtual model discovery and request route, fixed loopback Ollama-compatible endpoint, no proxy/redirect/API key, bounded response, existing request deadline/attempt budget. No fallback to paid providers for this route, no automatic model download or installation. Auto route unchanged. Local HTTP service and model must exist and be trusted; code cannot guarantee local service internals do not call remote services. Claude owns integration/build/localization and live local provider checks.

## Scope-specific historical coverage (not current code completion)
Registry baseline 59cd0b203a5c570e001beab170d63b3d38685f75. Active historical 303 criteria minus HELLENIKA 18 and Pagkosmia 21 = 264. 104 historically verified, 13 implemented, 147 unassessed. Historical observed coverage 117/264 = 44.32%; verification 104/264 = 39.39%. Cinematic 55/75 tracked separately, never added or averaged. All 73 in-scope workstreams have codeComplete=null at this baseline. Current source-only completion cannot be calculated from these fields; unknown does not equal absent. No promotion of criteria by commit count.

Six cumulative passes: 20 source increments (5+4+3+3+3+2). Preserve exact prior deltas; no tests/builds/CI dispatch/release here. No new certification credit. Remaining source reconciliation, scope classification and external input dependencies stay open.
