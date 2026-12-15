# OPSIS Media Suite 3.0

Verified 15/24 (62.50%), implemented additional 2, unassessed 7.

## Existing / evidence
Exact 867c5fb 571/571 core + 15/15 plugin PASS. Real photo ratings backup, converter preference restore and stale-write barrier, normal shutdown and active FFmpeg cancellation, live plugin locator/launch. Native SMTC/DSP/conversion/Collage A3 scoped evidence retained. Master 074d875 deterministic plugin packaging; old 2.4.2 published asset trace finding remains; no repeat.

## Remaining Claude nonvisual
Master vs development diverged +413/−2 (210 files returned); reconcile existing PRs/R14/R16/MPP/A3, no blind merge or release. Unified audio/video player mixed queue, real LibVLC track readback/metadata/playlists/bookmarks/chapters/HLS/URL/outputs/delay; audio DSP/export, subtitles timing and authorized providers; converters FFmpeg batch/resume/cancel, codecs/frame/poster/contact sheet/A-B/filters; Photo ICC/metadata/ratings/recipes/undo/print; Collage geometry/rotation/multi-text/template model/undo/export. Validate existing function before coding; shared config and IPC, actual OPSIS host, physical audio/device/print, then installer.

## ChatGPT exclusively
Player skins/visualizers, photo/collage design/tools/templates, icons, shared CSS tokens and all 20-language UI layouts. Separate functional model from visual editor. No independent Audio/Video/Photo/Collage/Converter repo denominator.

## Source refs
- gs-applabs/OpsisMediaSuite · master · https://github.com/gs-applabs/OpsisMediaSuite/commit/074d875e5e4c5eac7ea314c6b113e0191086513c · maintenance 2.4.2
- gs-applabs/OpsisMediaSuite · integration/collage-advanced-a3 · https://github.com/gs-applabs/OpsisMediaSuite/commit/867c5fb24fdffb3d5612036f779c0e614971d1ae · 3.0 active
- Local roadmap: docs/MEDIA-SUITE-3.0-MASTER-ROADMAP-EL.md
- Local roadmap: WAVEFRAME_ROADMAP.md
- Local roadmap: docs/MPP-MIGRATION-LEDGER.md

## Reconciled package scope and criteria

### GS2-M01 — Συμφιλίωση PR/native candidate
Compare PRs 45/48/49 and actual candidate; preserve A3/taskbar fixes, no blind merges.
Dependencies: GS2-G02; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M01.1 | verified | Inventory unified player and converter ownership |
| GS2-M01.2 | unassessed | Verify single lifecycle and configuration path |
| GS2-M01.3 | verified | Exercise unified startup and shutdown |

### GS2-M02 — Media transport/session
One session owner, real state, shared audio capture policy, media keys arbitration and cleanup.
Dependencies: GS2-M01, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M02.1 | verified | Verify shared media transport contract |
| GS2-M02.2 | verified | Test host commands and identity checks |
| GS2-M02.3 | verified | Run native SMTC integration |

### GS2-M03 — Native DSP/converters/subtitles
Native audio/video, DSP, conversion/subtitles/track readback, lifecycle and quality.
Dependencies: GS2-M01; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M03.1 | verified | Run real FFmpeg conversion fixtures |
| GS2-M03.2 | verified | Verify DSP and native playback behavior |
| GS2-M03.3 | unassessed | Verify physical audio output and device changes |

### GS2-M04 — Creative/Collage A3
Free canvas, shape rotation, fonts/colors, titles, templates, effects, undo/redo, export/print and unsaved edits.
Dependencies: GS2-M01; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M04.1 | verified | Verify unified Collage A3 document persistence |
| GS2-M04.2 | verified | Test export dimensions and failure recovery |
| GS2-M04.3 | unassessed | Run real print and creative output acceptance |

### GS2-M05 — Electron security
Lockfile/support, secure preload/IPC, codec licences, native package and installer last.
Dependencies: GS2-M01, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M05.1 | implemented | Audit renderer IPC and navigation privileges |
| GS2-M05.2 | verified | Run dependency and local-path security tests |
| GS2-M05.3 | verified | Resolve remaining confirmed security findings |

### GS2-M06 — Media Suite 3.0 acceptance
Standalone exact 3.0 candidate, physical audio/render endpoint, CI and installer last.
Dependencies: GS2-M02, GS2-M03, GS2-M04, GS2-M05, GS3-M08, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-M06.1 | verified | Verify RC package and exact installer payload |
| GS2-M06.2 | verified | Exercise install upgrade uninstall and rollback |
| GS2-M06.3 | unassessed | Complete physical audio and native release gates |

### GS3-M07 — 0.7 taskbar/media/widget adapter
Existing taskbar-policy/plugin, not WPF rewrite; real state/registration/ownership, mini-player work area/thumbnails/Jump List/media keys/fullscreen; no host/crash/multi-session/legacy.
Dependencies: GS2-M02, GS3-U10, GS3-O23, GS3-G09; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-M07.1 | unassessed | Verify media transport under shared host contract |
| GS3-M07.2 | unassessed | Integrate certified 0.7 extension when available |
| GS3-M07.3 | implemented | Test suite coexistence and fallback |

### GS3-M08 — Native media/creative/physical
Native audio/DSP, subtitle timing/tracks/converter errors/cancel/licensing; A3 canvas/rotation/text/templates/undo/export; Photo unsaved edits, ICC/metadata/print; physical audio and soak not VM.
Dependencies: GS2-M03, GS2-M04, GS2-M05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-M08.1 | verified | Verify real native playback and frame advancement |
| GS3-M08.2 | unassessed | Verify strict physical audio output evidence |
| GS3-M08.3 | verified | Run creative and codec regression matrix |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).

## R4 — source-first cross-application visual GIGA PASS · 2026-12-15

[Source ca26e38](https://github.com/gs-applabs/OpsisMediaSuite/commit/ca26e3817d85fcc6532f3a5f39d5eb8fe6831435) — Isolated chatgpt/r4-visual-closure based on R16.31 dd4b46c: compact Video/Photo layouts, transport, selected states, converter grids/status/progress, wrapping, reduced motion and forced colors. Separate Collage A3 visual branch [e0d59cc](https://github.com/gs-applabs/OpsisMediaSuite/commit/e0d59cc6876913196d9de5d1722924efd9b03523) based on 60ea0bf: bounded canvas, compact inspector, focus, selected layers, 20-locale long label wrapping. R16.31 does not contain Collage; no blind merge or unified artifact asserted. Remaining reconciliation of those branches, all player skins/visualizers and actual creative surface review.

User directs visual implementation first, all certification last. All new source commits carry [skip ci]; no new CI requested, no installer/release/intro or approved-media changes. Source diff readback only, not compile/native/visual approval. 16 source commits, 26 branch-file changes (includes 14 locale files and independent Media branches), +250/−53 lines across 10/11 active visual objects; GearWin existing 8/8 source packages unchanged, no duplicate work. 10/11 (90.91%) is pass coverage only, not visual backlog completion. No operational criteria credited: R4 112/312 verified (35.90%), 125/312 including implementation (40.06%); app metrics retained. OPSIS.UI 16/18, 17/18 including implementation; Cinematic 55/75 implemented unchanged. R4.1 prior estimates retained (77% HELLENIKA, 82% PGK, 79% roadmap, 20/20 partial, 0 certified weighted points).

## R4 — source-first cross-app visual GIGA PASS 02 · 2026-12-15

[Source bc22a51](https://github.com/gs-applabs/OpsisMediaSuite/commit/bc22a51dd10eff110c209f6a5f78cebe116ca2cd) — Existing isolated R16.31-derived chatgpt/r4-visual-closure: responsive visualizer mode gallery, aria-pressed synchronized for click and existing mode cycling, disclosure state and Escape focus return, readable skin-dependent selection and forced colors. No new modes or animation scheduler. Collage branch remains separate; no blind merge.

Pre-edit deduplication: inspect latest branch head, relevant sibling branches, ancestry, actual files and existing partial features. If head advances, re-read and reconcile changed files; preserve parallel work. Extend existing owners only; skip already complete work, do not overwrite approved assets or frozen packages. This is a standing rule for future visual passes. Eight source commits, nine files, +146/−42 lines attributable to this pass after excluding the parallel PGK MainWindow change. Exact commit ancestry/diff readback only, no compile, CI requested, screenshot or native certification. All source commits [skip ci]. No intro, installer, binary repin, new approved media or release. R4 baseline remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); R4.1 previous estimates 77% HELLENIKA, 82% PGK, 79% roadmap, 20 partial, 0 certified; not recalculated.

## R4 — source-first visual GIGA PASS 03 · 2026-12-15

[Source e8f2e6b](https://github.com/gs-applabs/OpsisMediaSuite/commit/e8f2e6b492360948302102b005f5ddb459a3b354) — Existing R16.31-derived visual branch had the six older exported palettes and imported renderer/opsis-ui6.css. Exact baseline confirmed, updated to shared current CSS, including SignatureGlass and common contrast states; separately applied same export to existing Collage visual branch [02def59](https://github.com/gs-applabs/OpsisMediaSuite/commit/02def59ffcf70e7884a632b1b0c484c79f23ff4c). Both committed files exactly match ec1377d canonical export. No merge, app skin replacement, theme selector expansion, engine or release change. Local app accent overrides and actual visual state coverage remain to be reviewed.

User's standing rule: inspect current branch heads, relevant source and earlier implementations before every change; reuse partial/complete implementations and edit only residual gaps. Source first, certification last. Eight new implementation commits across seven active visual objects (Media CSS synced on two existing branches), nine branch-file changes; no new CI requested, all source commits [skip ci]. No builds, live visual tests, installer, intro, binary pin or release changes. Central R4 snapshot remains 112/312 verified (35.90%), 125/312 including implementation (40.06%); no new operational criterion credit. Cinematic ledger remains 55/75 implemented (73.33%); R4.1 previous estimates are not recalculated, 20 partial tasks, no new certified weighted points.

## R4 / R4.1 — A3 visual implementation 02–08 · 15/12/2026

[3e2f864](https://github.com/gs-applabs/OpsisMediaSuite/commit/3e2f8649a02abb683053141fcafec908f2a23655) on chatgpt/r4-collage-visual-closure, parent c37c5b2. Reconciled the sibling R16.31 gallery and responsive layout with A3. Added keyboard and selection support, 21 SVG choices with labels in 20 languages, compact flyout and transport states, enhancer, gallery and collage controls, converter progress semantics, help and welcome accessibility. Exact CSS export from Opsis.UI-public 2b96864 (0.7.0) verified by blob. No installer, approved intro, master or frozen package changes.

Chromium component checks passed at three widths for 20 skins and 20 locales separately, with two flyout sizes. Local Node suite 577/578. External subtitle burn-in rejected a Linux path under the Windows-only subtitleFile rule, reproduced on unchanged c37c5b2. Windows/Electron, native composition, full-window DPI and hardware evidence remain pending. Verified whole-app baseline unchanged at 15/24.

## R4.1 · Signature Glass · 15/12/2026

[db7aeec](https://github.com/gs-applabs/OpsisMediaSuite/commit/db7aeec9021e7c7f2242de028122dd0790a84626) adds optional main-window Mica/Acrylic with guarded defaults and backup validation. Chromium selector checks passed at five device scales from 100% to 200%. Simulated native policy and backup tests passed. Local Node run 579/580 with the same Linux subtitleFile incompatibility as the baseline. Physical Windows compositor, whole-window scaling and installer evidence pending. No change to 15/24 certified criteria.

## R4.1 · External SRT regression resolved

[8432c1b](https://github.com/gs-applabs/OpsisMediaSuite/commit/8432c1bdcb394777a0d05b3639b38cb08bf3b62f) closes the Linux subtitleFile failure reproduced at db7aeec. Absolute POSIX paths are accepted in non-Windows Node. The sandboxed renderer and Windows retain drive-based validation. FFmpeg 7.1.6 with libass verified embedded MP4 subtitles and SRT burn-in, including a Greek temporary path. A black test clip verifies text visibility during the cue and absence before and after. Local npm test ran 585 cases with 581 passes, zero failures and four skipped (two native DSP and two Windows updater cases). No Windows certification change.
