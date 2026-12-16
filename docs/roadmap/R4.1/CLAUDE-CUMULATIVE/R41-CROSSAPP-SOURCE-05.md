# R41-CROSSAPP-SOURCE-05 — 2026-12-16

Implementation-only per user instruction. Final fixes, improvements, tests, builds and certification delegated to Claude; no release or producer binary promotion. HELLENIKA and both Pagkosmia repositories excluded. Three new functional source increments; global source closure remains false.

| Application | Branch | Exact source commit |
|---|---|---|
| Kombos | master | [3cd6bf5](https://github.com/gs-applabs/Kombos/commit/3cd6bf5b2d53897cf0a3207f70f8fc6f4966fb3e) |
| News Crawler | main | [01fd50b](https://github.com/gs-applabs/OpsisNewsCrawler/commit/01fd50b3ea441fa01ea827026574b5542a6402dd) |
| Cinematic R180 | chatgpt/cinematic-code-first-r135 | [432303d](https://github.com/gs-applabs/Opsis.UI-public/commit/432303d1304e5d726313cb69ed5314b78d155313) |

## Functional scope and boundaries

- Kombos K02/K05: persisted settings field and visible settings control for rolling-hour provider-attempt quota, 0 (unlimited, legacy default) to 10,000. Shared process-local monotonic counter persists across gateway restarts/settings recreation; every distinct actual provider attempt, including fallback and failure, consumes capacity before dispatch; HTTP 429 on exhaustion. No monetary or token ceiling, no cross-process persistence; the limit is configurable and resets when the process exits. Existing provider auth and routing remain. Claude owns integration/build/UI localization and boundary/concurrency verification.
- Crawler N03/N07: runtime price-alert checkpoint separate from configuration, keyed by SHA256 of normalized instrument/rule semantics; restores fired latch and last accepted timestamp/value only for unique matching enabled rule on host initialization. Bounded 200 entries/256 KiB; existing SafeFile writer; failures do not block live evaluation. Saved after display or no-hit evaluation. Not exactly-once crash delivery or cross-process coordination; duplicate identical rules are not restored from the checkpoint. Claude owns lifecycle/edit/re-add and persistence verification, failure UX and final refinements.
- Cinematic R180 CE01: EXT_mesh_gpu_instancing rigid TRS subset. Embedded float translation/scale, float or normalized signed-byte/short rotation; cached per-node matrices; expanded through existing shared PBR draw path with existing world pose, normal/tangent and mirrored winding logic. Node and scene selection budget includes expanded 128 draws/600k vertices/200k triangles; document 2048 instance transforms. Reject skinned instance nodes, custom instance attributes and unsupported direct legacy primitive path. This is CPU-side surface expansion, not actual GPU hardware instanced draw submission. No new models or scenes generated. Claude owns validation against glTF fixtures, rendering parity, accessor/scene semantics, performance and final improvements.

Prior deltas SOURCE-01 through SOURCE-04 are retained. No tests, builds, renders or deliberate CI dispatch, no new certification credit. Historical percentages unchanged. Reconcile this append-only delta in MASTER ROADMAP without overwriting parallel lanes.
