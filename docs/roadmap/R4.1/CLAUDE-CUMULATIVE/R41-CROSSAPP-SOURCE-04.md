# R41-CROSSAPP-SOURCE-04 — 2026-12-16

Three source commits, source-first. HELLENIKA and both Pagkosmia repositories excluded. No tests, builds, deliberate CI dispatch, certification or release approval. Source closure remains false.

| Application | Branch | Exact source commit |
|---|---|---|
| Cinematic R179 | chatgpt/cinematic-code-first-r135 | [929f776](https://github.com/gs-applabs/Opsis.UI-public/commit/929f7761e8bc917291809ed45383649f08990398) |
| OPSIS | develop/3.6.0.3800 | [284a230](https://github.com/gs-applabs/Opsis/commit/284a230e23a02acbaad4a7b8e2fdda2f3a81fe1b) |
| Media Suite | chatgpt/r4-collage-visual-closure | [20f9faa](https://github.com/gs-applabs/OpsisMediaSuite/commit/20f9faa78066303bfbb3f779cffa554cf98fed6b) |

## Independent acceptance and limitations
- R179: inspected actual Bore2D._state/_coords/_interp/sample/shoreline.velocities and plate transform; signatures match existing flow coupling. Added cached depth accessor and dry shoreline admission for floating drift, source transform and matching pingpong duration checks, actual authored camera near threshold, equal focal/near for water-bound sprites as well as meshes. Existing mesh world-to-camera axes preserved. Forward water playback rejected for drift; still one-way sampled artistic trajectory, not full fluid coupling or proof of continuous wet clearance. Claude: test wet/dry boundaries, forward rejection, mismatched camera, transformed source, periodic endpoint, invalid offsets, hull subclass and native rendering.
- OPSIS: Explorer view recovery snapshots use bounded held-handle read, reparse checks, required exact JSON field names, duplicate-field rejection through existing manifest validator, legacy optional RestoreOnReset retained. Same existing transaction/restore owner. No native registry modification executed. Verify legacy backup shape, malformed/oversize and reparse, compatibility hold and restore in disposable VM. Path checks are not a complete race-proof filesystem boundary.
- Media Suite: EXIF capture-date validation rejects impossible Gregorian dates, year zero, non-ASCII date bytes and duplicate relevant TIFF tags. No new metadata preservation claims or timezone conversion. Verify leap centuries, existing JPEG/PNG/WebP round-trip, duplicate pointer/date tags, corrupt input and untouched compressed payload.

Prior deltas SOURCE-01 through SOURCE-03 remain applicable. No new overall code-completion measurement. Reconcile this delta with latest master roadmap and preserve concurrent reader-lane changes.
