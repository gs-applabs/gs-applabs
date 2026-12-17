# Opsis.UI-public

Priority: P0

## Selected branch refs (live observation, not acceptance)
- candidate/ui-0.7.0: https://github.com/gs-applabs/Opsis.UI-public/commit/ea692b7edb730419dc8449c4c36ed752fab73baa
- chatgpt/cinematic-code-first-r135: https://github.com/gs-applabs/Opsis.UI-public/commit/2f0e12c6930adeaca5556bbda8910def4786ec8e
- chatgpt/ui070-version-parity: https://github.com/gs-applabs/Opsis.UI-public/commit/1596abc36e18fc0bbe296df9abebb090013308a5
- main: https://github.com/gs-applabs/Opsis.UI-public/commit/ec1377dd58874c9fd7746adc90274d555b3c5e42

## Existing implementation (historical roadmap evidence, reconcile exact head)
Unified 0.7 producer, WinForms/WPF shared controls, high contrast/motion fixes, current consumer workflows; 55/75 cinematic milestones (separate).

## Source residuals
Close actual consumer admission differences without changing frozen DLLs; specialized control parity only where missing; cinematic open shader/glTF or wave functionality only if reproducible source gap and permitted assets, otherwise external gate.

## Claude acceptance
Current WPF matrix, mixed DPI/GPU, cinematic rights/physical/model approval; no second producer.

## Workstreams
- UI-PRODUCER: One canonical OPSIS.UI 0.7.0 producer and distribution — 0.7.0 producer and consumer remediation; latest full acceptance pending; source=unmeasured, acceptance=unmeasured
- CINEMATIC: Cinematic engine and OPSIS wallpaper integration — source-first; R174–R176 source increment, residual implementation open; Claude QA deferred; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-13 — OPSIS.UI PASS 06/12 — 2026-12-17

[2f97efb](https://github.com/gs-applabs/Opsis.UI-public/commit/2f97efb8800a459d5b9b1dc0ac6d40a18eeff178) on candidate/ui-0.7.0 (parent 89844d9); 3 source files (+89/-10). Prior saturating slider arithmetic and capture lifecycle on parity branch 489f33d already byte-identical to candidate; not replayed. WinForms FlatSlider uses existing shared Tween for hover, distinct drag state, high contrast system colors, focus ring, tiny-size rendering guards and visibility/handle/disposal lifecycle. WPF opt-in horizontal determinate progress template uses native PART_Track/PART_Indicator contract, existing theme tokens and disabled appearance; vertical and indeterminate retain native templates. Existing Tween.To restarts finite transition from actual visible loop value even when target matches. No new timer or second producer, no change to csproj, assembly ABI, consumer DLL pins or delivery assets. Remaining shared control parity, native composition and consumer adoption; no builds/tests/CI dispatch performed, no certification credit, source closure false.

## R41-CROSSAPP-SOURCE-14 — Cinematic Engine PASS 07/12 — 2026-12-17

[R181–R182 5c47427](https://github.com/gs-applabs/Opsis.UI-public/commit/5c47427678eebe531ad6f2a6b19301358af86bb9) on chatgpt/cinematic-code-first-r135, parent R180 432303d; 3 source files (+137/-17). Existing glTF channels accept the bounded KHR_animation_pointer whole-node TRS/weights and material base color/alpha, metallic, roughness, emissive and alpha cutoff subset, float accessors, existing interpolation; immutable per-frame PBR replacements, no arbitrary JSON mutation. Unsupported pointers fail closed. Existing Vulkan immutable resource cache gains pressure-triggered LRU eviction only at synchronous frame boundaries, exact byte matching and logical eviction counters. [Staged handoff](https://github.com/gs-applabs/Opsis.UI-public/blob/e98a13fe32ce51fa6549dac08f1a2b980504e76c/docs/cinematic-engine/CLAUDE-HANDOFF-R152.md). Main/candidate/R134 branch comparisons performed, no blind merge. No tests/builds/renders/CI dispatch performed; Claude owns verification and final correction. No full extension conformance, physical VRAM measurement, native parity or certification credit; source closure false. Remaining scalar array elements, integer output, additional material/camera/light/texture properties, other glTF extensions, native parity, production models/assets and installer acceptance.

## R41-CROSSAPP-SOURCE-15 — Cinematic Engine PASS 08/12 — 2026-12-17

[R183–R185 725f2aa](https://github.com/gs-applabs/Opsis.UI-public/commit/725f2aac72f699dd1767576fe47b71a8b500906b) and [R186 01cf5cb](https://github.com/gs-applabs/Opsis.UI-public/commit/01cf5cb69431f6b25334f2d111694c88d176aff9) on chatgpt/cinematic-code-first-r135; five source files (+172/-16). Shared PBR wave_mesh gains bounded finite-depth parametric Gerstner surface, analytic normals and velocity; no Eulerian hull/wake binding or foam. Authored reactive fire supports periodic wind gusts and pulsed ventilation with peak admission and species-mass audit. Masked natural phenomena support ground fog and low clouds with periodic advected fields. Vehicle rigs optionally integrate each wheel-centre path distance with independent periodic rotation and 5% loop-admission policy; no tire/terrain dynamics. Defaults preserved. [Staged handoff](https://github.com/gs-applabs/Opsis.UI-public/blob/5c633eb595c6fa857b1427c0c6a8a046209ce425/docs/cinematic-engine/CLAUDE-HANDOFF-R152.md). No tests, builds, renders, deliberate CI dispatch, certification or release. Full 3D fluid/rigid coupling, physically simulated breaking waves, atmosphere, character assets, reviewed model inference, shader parity, production recipe/installer and GPU/visual acceptance remain open. Historical 55/75 unchanged; source closure false.
