# OPSIS Spectrum — upstream reference and cinematic quality audit (2026-12-22)

Status: research and source inspection; not implementation or release certification. Follow existing R5 source-first policy, without creating duplicate engines, products or roadmap credit. Scope: Opsis main 6f318ddd236e61659e25c85bdfc408225a2bab78 (714 tree entries), develop/3.6.0.3800 04816965d52e71d4f79da5208412cbb9ae0b2448 (1384), canonical Opsis.UI-public ec1377dd58874c9fd7746adc90274d555b3c5e42 (532). Earlier 163-branch inventory and 117/278 documentation-blob retrieval evidence remain separate; not a new complete semantic audit.

## Reference registry and regression candidates

The following 25 documented reference families are not a claim that every reference is a linked dependency. Reuse existing owners and check open/merged PRs before admission.

| Reference | Audit finding / regression candidate |
|---|---|
| Sucrose | [GPL-3 player](https://github.com/Taiizor/Sucrose); inspect portrait scaling [#188](https://github.com/Taiizor/Sucrose/issues/188), duplicate black display [#81](https://github.com/Taiizor/Sucrose/issues/81), black screen [#101](https://github.com/Taiizor/Sucrose/issues/101), and vulnerable driver alert [#139](https://github.com/Taiizor/Sucrose/issues/139). No driver or GPL source import. |
| Lively | Existing WallpaperInterop references WorkerW/negative origin; retest shell restart and multi-monitor offset; [URI loop #3088](https://github.com/rocksdanister/lively/issues/3088), [GPU decode #3228](https://github.com/rocksdanister/lively/issues/3228). |
| Wallpaper Engine | Hardware-decoding stutter/artifacts: test same scene, driver, codec and frame cadence; no proprietary code/assets. |
| DeskScapes | Persist monitor/stretch settings after topology change; do not copy Explorer restart mechanisms. |
| PowerToys (FancyZones, Workspaces, Command Palette) | [Sleep/topology #19193](https://github.com/microsoft/PowerToys/issues/19193), [zone/workspace #34683](https://github.com/microsoft/PowerToys/issues/34683), [duplicate reopen #34571](https://github.com/microsoft/PowerToys/issues/34571). Existing DeskZones/workspace/launcher owners only. |
| AquaSnap | Mixed-DPI, snap bounds and window state. |
| GlazeWM | [Maximized moves #1259](https://github.com/glzr-io/glazewm/issues/1259); sleep/wake topology. |
| DisplayFusion | Profile geometry and scaling restoration, monitor IDs and timeout. |
| Fences | Recover offscreen containers after resolution change; retain safe Undo and original files. |
| PecoFence | Reference for containers/portals and visual organization; current issue-by-issue review not completed. |
| Groupy | Group move/resize and docking flicker; verify existing scope. |
| Start11 | Native taskbar/Explorer lifecycle, monitor-correct flyout. |
| Seelen UI | [Native taskbar hiding #1968](https://github.com/eythaann/Seelen-UI/issues/1968); bounded crash recovery, native fallback. |
| TranslucentTB | [Secondary monitor #1321](https://github.com/TranslucentTB/TranslucentTB/issues/1321), [Explorer #1369](https://github.com/TranslucentTB/TranslucentTB/issues/1369); single owner. |
| RoundedTB | Secondary taskbar visibility, DPI and restore. |
| Mica For Everyone | [Compatibility #408](https://github.com/MicaForEveryone/MicaForEveryone/issues/408); supported DWM attributes only. |
| WindowBlinds | Glass repaint/appearance state recovery; no injection. |
| Rainmeter | [Official releases](https://github.com/rainmeter/rainmeter/releases): high-DPI and scaling regression candidates; preserve bounded declarative importer, no unrestricted Lua or plugins. Existing Opsis PR #57 for hex colors must be reconciled first. |
| Flow Launcher | [Responsiveness #4281](https://github.com/Flow-Launcher/Flow.Launcher/issues/4281), [crash #3120](https://github.com/Flow-Launcher/Flow.Launcher/issues/3120); cancellation, stable selection; existing Opsis PR #58 first. |
| FluentFlyout | [Duplicate sessions #973](https://github.com/unchihugo/FluentFlyout/issues/973), stale state/position #1086/#720; preserve single shared DSP/capture owner. GPL clean-room behavior only. |
| Rainbow Music Visualizer Wallpaper | Existing historical mapping, unverified fonts; do not distribute reference assets; current issue-level audit incomplete. |
| WinDynamicDesktop | [Theme change #463](https://github.com/t1m0thyj/WinDynamicDesktop/issues/463); timezone/DST and astronomical boundary testing. MPL file-level obligations if reuse ever admitted. |
| Equinox | [Solar ordering #36](https://github.com/rlxone/Equinox/issues/36); time-based wallpaper transitions. macOS design reference only. |
| LockscreenGif | Still-image/cache behavior; no privileged helper, cache modification or elevation automatically. |
| tool-animated-wallpapers | Reference named in WallpaperInterop; upstream issue-level audit incomplete; no new dependency. |

SecureUxTheme remains rejected; Windhawk/ExplorerBlurMica/TaskbarX historical references are not approved implementations. Archived OpsisAppearance and Opsis.UI remain archived, MotionDesk is historical Spectrum. No global keyboard hooks, retired WebView2 process-tree freezing, unsafe executable/HTML package imports, new renderer or capture path. Relevant existing Opsis PRs #55, #56, #57, #58, #61 must be reconciled to avoid double work.

## Concrete Spectrum source finding
At develop/3.6.0.3800, src/Widgets/WallpaperInterop.cs lines 228–231 and 275–277 return success after void RepositionRelativeToParent. At lines 309–331 GetWindowRect(parent) can fail without notifying caller; MoveWindow and SetWindowPos return values are not propagated. This is a static false-success path, not a reproduced customer failure. Candidate P0 regression: propagate positioning outcome, validate parent/bounds/z-order, clear stale attachment state, retry boundedly and preserve native desktop/poster fallback; test normal, portrait, negative origin, mixed DPI, missing WorkerW and Explorer recovery. Raised-desktop fallback at line 205 calls classic attachment to Progman; verify before modification. Existing first-frame readiness, watchdog, per-screen pause and demand-driven sensors in WallpaperWindow.cs and AppActivity.cs remain in use. WallpaperPackages.cs already implements quota/path/reparse/collision validation and transactional import/export. WallpaperGalleryCatalog.cs already performs inert discovery, IDs and deduplication. No claim these are absent. Tests and Windows reproduction still pending.

## Sucrose Store evidence
Player: Taiizor/Sucrose develop daaa61921210bdfdb9da3cbade171c749d2b24c9 (4299 tree entries). Store [Taiizor/Store](https://github.com/Taiizor/Store): whole recursive request failed; four category trees inspected completely: Landscape 88 manifest occurrences (425 blobs), Enchanted Forests 7 (28), Science Fiction 47 (181), Nature 29 (142), totaling 171 occurrences / 776 blobs. Ten store manifests read in detail, all Type 3 MP4, License:null. Credits are provider attribution, not proof of original author or technique.
| Entry | Manifest credit | MP4 bytes |
|---|---|---:|
| Aesthetic Orange Autumn Forest | DesktopHut | 41051363 |
| Aurora Forest | MoeWalls | 36031744 |
| Autumn Hilltop Castle | DesktopHut | 40834856 |
| Fireflies Forest | MoeWalls | 44057877 |
| Moonlight Magical Tree | MoeWalls | 25073011 |
| Bedroom Dystopian Cyberpunk City | MoeWalls | 97036253 |
| Cyber Dreams | DesktopHut | 77240340 |
| Crashing Waves Pier | MyLiveWallpapers | 28150440 |
| Forest Stream | Live Wallpaper YouTube channel | 4048082 |
| Green Forest | MoeWalls | 92052184 |

DesktopHut provider page for [Aesthetic Forest](https://www.desktophut.com/aesthetic-forest) reports 3840x2160 HEVC and remastered 4K. That is provider metadata, not decoded/native resolution evidence. The Store's repository license is not blanket redistribution permission for individual third-party videos. Do not copy these assets.

Six showcase manifests examined: Living Room (Dani John, HTML/Three.js and GLB model, post-process lighting), Rainy (Dani John, HTML/fragment shader), Fluid Simulation (Dani John, HTML/JS), Media Parallax (Dani John, HTML/JS/CSS), Sky Series (HTML date/time scene), Spirit Tree (VISUALDON, external YouTube source). These demonstrate distinct runtime formats, not a universal video generation method. VISUALDON publicly describes Cinema 4D/Redshift and seamless animation workflows; his exact project for Spirit Tree and other third-party source projects were not obtained. No original MP4 downloaded/decoded or visual side-by-side assessment performed.

## Production quality route, existing owner only
Reuse Opsis.UI-public cinematic engine (existing plate.py, PBR/Cycles, Vulkan, render_parallel.py, ncnn/RIFE/Real-ESRGAN paths, quality and safe_runner). No paid API or model download/adoption by default. Three suggested benchmarks drawn from already approved scene scope, without new gallery IDs or changing exclusions: (1) water-wheel discharge/water flow using PR #61 and physical scene motion, (2) layered forest with volumetric light/independent foliage and particles, (3) real-time rainy/parallax scene with pointer and wind response. Use original/licensed material (Poly Haven WRI-01 already known), scene lighting/camera, physically plausible motion, seamless temporal loops; do not substitute ordinary landscape recordings or a photo with trivial pan. Render frames then encode WebM using compatible VP9/AV1 as measured on the host. FHD minimum, native 4K preferred, 60fps 30–60s (1800–3600 frames); document native/rendered versus interpolated/upscaled. Real-time interactive scenes are distinct from prerecorded clips. Validate complete decode, frame cadence, start/end motion and luminance continuity, frozen/black frames, compression artifacts, visual review, GPU/CPU/RAM/VRAM, restart, pause/resume, mixed-DPI/multi-monitor and actual installation. AMD physical GPU, actual AI inference and new finished clips not certified in this audit. Technical feasibility is supported by existing tools; matching visual quality remains unproven until real render and comparison. Existing 30 Studio scenes and R5 target of 24 truly new distinct scenes unchanged; preserve all rejected/approved IDs.

Disposition: scoped upstream research and one static source issue; no new workstream or certification count, code change, binary import, release, actual native testing or new cinematic output. Complete remaining source/issue investigation before admitting fixes.


## Lite Wallpaper 4.0.2 — supplemental reference (2026-12-26)

Research only; no admission of new feature scope, no new renderer or dependency, no binary or asset import. Upstream tag v4.0.2 resolves to [7f84b5cb67a569fe6f879c9085c6f361f27d6ff9](https://github.com/HM-dev3/lite-wallpaper/commit/7f84b5cb67a569fe6f879c9085c6f361f27d6ff9). Workspace Cargo.toml blob 304dbe85114563cdcc2d8a6579b49d95c2d874f4 specifies 4.0.2/Rust 1.85; README blob e6a26e3c64a3fb1ed0154d598f9f28ac4cf2fbb7. LICENSE, LICENSE.md and LICENSE.txt requests returned 404; inspected Cargo workspace and media manifest lack a license field. Public visibility and README assertions are not sufficient permission. No upstream source, shaders, cursor packs, media or artwork may be imported without verified file-specific rights.

Inspected source and QA (all at the exact tag):
- `crates/litewall-media/src/d3d.rs` blob 376819ffdf134144cb8edae4f7b09cf251374be9, lines 4596–4638: WARP shader initialization, bounded monotonic crossfade, legacy WDDM budget errors, truncated/padded NV12 validation.
- `crates/litewall-runtime/src/controller.rs` blob 73dde12b223a6f0ffe250727c9ea2e1bb062bacc, lines 8010–8074: bounded recovery and memory-pressure retries, transient GPU classification. Hibernation and verified-poster tests identified but not fully reviewed.
- `.github/workflows/ci.yml` blob b1235614ede194bff583e6b1c31614b20286d439: windows-2022 Clippy, workspace tests, release build, package identity and embedded installer verification. Workflow definition is not a successful run.
- `KNOWN_LIMITATIONS.md` blob da20b32aa4df1f124e33227ea33a8b6d03e97a6d: two SDR displays max at 4K, static fallback for HDR/ACM, cloning, adapter mismatch and >2 outputs; secure Winlogon desktop not replaced. `SECURITY.md` blob ae56e5173c62e95ee792fc5c174a6dca9fdda002: unsigned releases, hash/commit verification and no security bypass.

Residual candidates to compare against existing source/tests before implementation (not confirmed Spectrum defects):
1. Existing wallpaper renderer: stride/buffer overflow rejection, bounded monotonic transition and frame cadence, D3D/WARP capability fallback and device-loss circuit breaker, per-output occlusion ignoring shell/click-through overlays, valid current poster before releasing GPU, sleep/Explorer/hotplug recovery; issues #31/#34/#37/#42 from changelog.
2. Existing OPSIS.UI/EPIFANEIA and Spectrum/Crawler controls: no idle deadline spin, no hidden telemetry polling, shell restoration and bounds after taskbar changes, per-monitor fullscreen preemption; #35/#39/#43 and 4.0.1 changelog. Do not import injection/subclass mechanisms or revive retired global hooks.
3. Existing updater/installer across products: trusted release URL, verified package SHA and build identity, Authenticode status, safe rollback, no security bypass; #27/#40. Retain all approved installer assets and scripts where needed; no blanket removal.
4. Existing widget/media providers: explicit consent for location, no hardcoded geographic fallback, audio device change and actual transport result, existing shared widgets only; #41 and historical #22. Preserve Crawler/Spectrum placement and shared notification rules.

Final serial Windows benchmark plan (not executed): same hardware, OS/driver, media hash/codec/resolution/FPS, monitor topology, power profile and enabled widget workload; compare native playback, 60s idle, covered/fullscreen, resume, loop transition and recovery. Record per-process and aggregate CPU, private bytes, working set, GPU engine utilization, dedicated/shared VRAM, frame pacing/drops, handles/threads, recovery latency, actual displayed frame and poster correctness. Repeated trials, report median and range, preserve raw logs and exact SHAs. Separate optional web workloads and unequal features; unsupported cases must be marked unsupported, not excluded silently. Physical HDR/AMD/mixed DPI and multi-display require native hardware evidence; no simulated PASS. Upstream published 156.7→23.59 MB hibernation Private Bytes is author-reported, not GS App Labs measurement. Linux study only, current Spectrum/Crawler implementation hold unchanged.

Disposition: partial upstream inspection, source-specific license unresolved, no full issue/PR/discussion/security-advisory review or own-code delta verification, no tests executed and no GitVM dispatch. Use existing R5 requirement owners and source-first reconciliation before implementation.


### Lite Wallpaper — deeper source and issue comparison (2026-12-26)

Second-stage inspection pinned to v4.0.2 / 7f84b5cb67a569fe6f879c9085c6f361f27d6ff9. GitHub searches returned 39 closed issues, zero open issues and four closed PRs; this is returned inventory, not proof of no outstanding defects. Read issue bodies and comments for #31, #34, #35, #37, #39, #40, #41, #42, #43 and PR #38. Important counterevidence: [#42 follow-up](https://github.com/HM-dev3/lite-wallpaper/issues/42#issuecomment-8097006625) reports Windows 10 taskbar still grey in 4.0.2 despite closure. Do not equate closed with verified. #35 reports native taskbar leakage persisting after process termination; maintainer describes cleanup in 4.0.0, not independent proof. #31 describes GPU reset/restart crash; #40 Defender report and maintainer's script-removal explanation are not proof of binary safety. #34/PR36 confirms live transition setting and video loop handling; #37/PR38 addresses widget visibility with Win+D. #39/43 document accidental hover and delayed dismissal; #41 replaces hardcoded Kabul with auto/manual location; do not adopt unsolicited location acquisition.

Additional exact source:
- adaptive.rs 7cde451a058687463c65dc7b8341a3d3f1fd882d, full source including four test functions: tier/capability classification, bounded profile and user FPS cap, hysteresis, coverage and lock gates. Modern Auto retains native resolution/FPS at level 0/1; escalation at >=20% or >=35% CPU, recovery after three calm samples. Fixed CPU thresholds are not portable performance targets, and 85% coverage can still leave visible wallpaper; preserve Spectrum's quality/no visible freeze defaults. Compare invalid/NaN samples, sample interval, dropped-frame rate normalized by time, thermal/power/VRAM pressure, sustained load versus single spike.
- coverage.rs e2748456a3cc0d18a4e1b76b3285e64fa04e446a: clipped rectangle union, uncertain metadata classification, bounded 256 rectangles/4096 windows, positive certificate age 2s and generation-checked coalescer. Source reviewed; no native event-hook adoption authorized. Existing no-global-hook rule unchanged. Evaluate union of opaque windows independently only if exact visible desktop and transparent taskbar/glass constraints remain satisfied.
- controller.rs 73dde12b223a6f0ffe250727c9ea2e1bb062bacc lines 2232–2395 and 8377–8466: hibernation verifies posters before release on visible-desktop path; tests for unverified poster, true fullscreen, mixed active/covered targets, linked preset migration. Compare trigger change during pending grace and poster identity after wallpaper change.
- Linux CI 28b0b5de5b2bdf7b8a857fe75874f2ec89499f45: Qt6/libmpv plugin build, Rust tests, desktop-entry/AppStream validation and Debian/tarball packaging on Ubuntu 24.04; no native compositor proof or Linux implementation scope expansion.

Own source comparison: Spectrum develop/3.6.0.3800 04816965d52e71d4f79da5208412cbb9ae0b2448, AppActivity.cs 3465e7fed4258c4bb7aa3c5bee59b4377ef60880, DesktopCoverage.cs 5df162356a958f083f909ede4e282037e3194fac, WallpaperWindow.cs 666dd87303c1ee9e00de1dd6dfd4b7ec25f69ee8, WallpaperInterop.cs aebaa344445fcd6a9298c0613f08db9f66efc6b1, TrayApplicationContext.cs b2ca66c3c29e7c5e8e772617b67a76cad0b9c5dc. AppActivity and DesktopCoverage blobs matched on claude/r5-serial-fixes caea77029a042ac075d95509a4ee7177c604a7bb, chatgpt/r5-shared-media-visualizers 9895d38d2ea2215173ccc21f027e92fca74da70e, staged/r5-pass36-recovery-footer 088565ef1f8e310ac77655e958144219ac6ee9f6; main 6f318ddd236e61659e25c85bdfc408225a2bab78 has older AppActivity blob 4c798dcd840bc223abb6712ce7907b72b8142470 and same DesktopCoverage. Not exhaustive branch reconciliation.

Verified overlap: AppActivity already has demand-driven sampling, coverage debounce, load hysteresis, lock/RDP/battery/screen saver holds; DesktopCoverage excludes own PID, shell, cloaked, minimized, layered, tool and click-through windows; WallpaperWindow.PerfObject uses existing PerformanceProfile/PerformanceGovernor, explicit override, reduced motion and per-monitor JS adaptive budget; WallpaperInterop already supports shell recovery and raised desktop. No duplicate engines. Residual discrepancy: AppActivity foreground-only fullscreen detection uses raw GetWindowRect and limited shell-class exclusions whereas DesktopCoverage uses DWM extended frame bounds and full enumeration. Candidate regressions: borderless maximized window with auto-hidden taskbar, secondary fullscreen losing foreground to another display, click-through/shell overlay, negative coordinates, invalid DWM bounds, stale screen identity, taskbar transparency and explicit user pause. Preserve shell exclusive/presentation signal, per-monitor intent and known safety gates. Actual native impact not reproduced. Existing coverage deliberately pauses only on one opaque covering work-area window; multi-window union may be useful but not equivalent to physical occlusion, especially for custom glass/taskbar. Do not adopt blindly.

No source/license import. No product implementation commit or test run. Additional missing coverage: complete historical issue bodies/comments, all PR patches and discussions/advisories, actual workflow runs, full existing PerformanceGovernor owner file (guessed src/Services/PerformanceGovernor.cs returned 404), actual own test catalog and newer branch heads; retain these as open checks before admission. No new GitVM dispatch.


## 2027-01-02 — GlassDrift and additional desktop-shell references
Owner requests broader integration research. Existing R5 owners only; no new workstream or duplicate feature credit. Spectrum stable v3.0.1.3645/e9a95ead9b0f088e4e20d019809abf9779fd1a02 and development 507f1c071b3316f485e3341f0abe690ecf353742; see APPLICATION-CAPABILITIES OPS-C03. Prior 25-family audit and Lite Wallpaper findings remain in force.

| Reference | GitHub reported license | Proposed integration study |
|---|---|---|
| [GlassDrift](https://github.com/Rajsitaula/glassdrift-oss/tree/ef6043ffbfe3cd9069f7019da18a1bf78e2cbf98) | GPL-3.0-only | DeskStrip pin stacks, motion, existing GPU glass |
| [Atelier](https://github.com/polichdev/Atelier) | Apache-2.0 | optional island layout, collision constraints, existing material/animation owner |
| [WNotch](https://github.com/Brick-Bread/WNotch) | MIT | island state, plugins and contextual media; no external agent approvals or hooks |
| [WinNotch](https://github.com/N3uralCreativity/WinNotch) | NOASSERTION | position-aware island and multi-monitor; no code import |
| [Windows Dynamic Notch](https://github.com/nabildzr/windows-dynamic-notch) | MIT | bounded spring time step, rest detection, native GPU comparison |
| [Venu](https://github.com/imnakul/venu---Dynamic-Notch-for-Windows) | MIT | event peeks, drag suppression and dock preview visual quality |
| [Notch](https://github.com/DenoFury/notch) | MIT | shelf of user-selected file references; no automatic move/delete |
| [GlintBar](https://github.com/candiesdoodle/glintbar) | MIT | monitor fit, keyboard navigation, layout and tile host |
| [Winlestia](https://github.com/lilidoxdev/winlestia) | GPL-3.0 | wallpaper palette, OCR, file tools; behavioral reference only |
| [Zebar](https://github.com/glzr-io/zebar) | GPL-3.0 | provider subscriptions, widget packs; no parallel web renderer |
| [YASB](https://github.com/amnweb/yasb) | NOASSERTION | theme/configuration and per-widget refresh cadence |
| [GlassDesk](https://github.com/SpladlesRUs/glassdesk) | not established | WinUI design only |
| [JaxCore](https://github.com/Jax-Core/JaxCore) | not verified; archived | Rainmeter widget design reference only |
| [Droptop Four](https://github.com/Droptop-Four) | not verified | folder-based launcher/menu organization |

Source inspection (exact blobs, retrieved from upstream main; repository license metadata is not file-specific permission): Atelier crates/ui/src/desktop_island.rs 59c44428cc97de38c373413709b022667ff0490f validates bounded geometry and layout item dimensions; Windows Dynamic Notch src/animation/spring.rs d838ec5a8c24e98cd0bcb9f45e642bf07ab6c077 includes time-step bounds and rest position/velocity; WinNotch src/WinNotch/Helpers/SpringAnimation.cs 7528b10c6c19759a9d8b7e6f5c2fab20e50a6bdd analytic spring with velocity; GlintBar src/dock/fit.ts cd4b9e4382b8191686e4fb2ff40be0260b591c7f screen-fit/rebase and size clamps; Notch src/services/shelf.rs 9b195e05560c02e7800a874b308e0bbe5a5bb485 OLE file drag-in/out and persisted path list. Other references are metadata/tree/README-level only; verify full source, dependencies, licenses, issues and native behavior before admission.

Own source at 507f1c0 DeskStripWindow.cs lines 22–39: existing canonical pins, per-monitor order, launch groups, auto-hide, magnification and previews. Lines 530–565 compute target bounds and reserve swept shell rectangle. Lines 577–605 use per-tick increments, Gaussian neighbor scaling and unconditional Invalidate; line 597 stops only if no animation AND mouse is null. Thus stationary hover retains a timer and repaint even at rest; this is a static candidate for a measurable idle/animation improvement, not a reproduced bug. Inspect all StartAnim callers, layered repaint, existing shared OpsisMotion and outstanding branches before modifying. No additional timer, renderer, global hooks or shell authority. Screen-fit study must preserve pin access, monitor DPI and reserved taskbar geometry; do not silently shrink below accessible targets. Dynamic Island optional, off by default, uses existing providers/notification dedup, existing storage and shared settings; never replaces DeskStrip/Start/Taskbar. File shelf references only, permission-aware, no original file mutation, no new filesystem engine. Existing DeskContainers/QuickLook/SpotSearch, widget catalog, GlassService, DeskZones and volume flyout must be reconciled before new code. No new code/assets imported, release or GitVM queue. Research is scoped, not full portfolio evaluation or implementation acceptance.
