# Τελική τοπική πιστοποίηση — Claude Desktop

Owner decision 2026-12-11 / ROLLING08: continue implementation; perform physical and local-PC acceptance at final stage, with user's explicit local permission. This file is a handoff, not proof of tests or instruction to run unattended. No physical criterion earns credit until documented. GearWin and Chronikologio remain excluded from this roadmap until explicit resumption. OPSIS 3.0 remains untouched.

## Prerequisites

- Freeze exact final candidates, record repository, branch, full source SHA, CI run IDs, binary/installer SHA256. Use only matching artifacts from successful applicable build, lifecycle and security checks. Never certify a new SHA with old binary results.
- Use isolated Windows Sandbox for installation and redirected audio smoke, if available. If automated Sandbox startup is not working, record blocker; do not treat an opened Explorer as a successful test. No network or microphone unless specifically required and approved. Do not disable Defender/SmartScreen; use ordinary permissions.
- Physical device/driver and desktop shell acceptance must also run on the actual Windows session when necessary. Use low safe master volume; preserve and restore user settings, use synthetic fixture only, no personal file capture or automatic uploads.

## Media Suite

- Existing authoritative procedure: [PHYSICAL-AUDIO-ACCEPTANCE-EL.md](https://github.com/gs-applabs/OpsisMediaSuite/blob/integration/collage-advanced-a3/docs/PHYSICAL-AUDIO-ACCEPTANCE-EL.md).
- Existing strict command: installed resources/native-player/Opsis.NativePlayer.exe --audio-endpoints, then --selftest-audio-control <approved fixture> --audio-output auto; repeat mmdevice, directsound and waveout if available, capture stdout JSON and exit status; no dummy endpoint. A valid readback is not proof of audible sound. Record actual acoustic confirmation separately. No microphone recording required.
- Chromium, embedded and external LibVLC, track change, volume, mute/unmute, initial mute during handoff, seek/pause, device switch and FxSound only if already installed. No added driver. Save each backend outcome independently.
- Creative output: actual photo and collage export and print layout/print acceptance, with test media only. Report exact scope and printer availability. Physical print requires permission and a test page; no output if not authorized.

## OPSIS 3750 and other active candidates

- Validate physical display/DPI/theme transitions, multiple monitors if available, actual Explorer and taskbar handoff, native Start fallback, recovery on Explorer restart, tray and real long-running resource measurements. Use existing recovery procedures; do not test unsafe unsupported shell takeover.
- Kombos: real global hotkey conflict, Anywhere visibility, close/host shutdown, explicit permission and real cross-app fallback. NewsCrawler: actual provider coverage and cadence/cancellation where service access is authorized. No new paid external service calls without permission.
- Review installer lifecycle on exact build, distribution acceptance, security and all remaining criteria marked blocked/unassessed in authoritative R3-ACCELERATION-CRITERIA.json. Do not close original packages from scoped CI alone.

## Evidence contract

Per criterion: repository + exact SHA, artifact SHA256, environment, test steps, observed output and PASS / FAIL / BLOCKED / NOT TESTED. Record device type rather than personal device name, no secrets. Attach local logs only after review. Explicitly identify Sandbox redirection vs physical host. Keep failed tests and blockers visible. Update central ledger once, after evidence is reviewed; no duplicate credits and no automatic publication.

## ROLLING10 — additional final regression

- Exact integration native run 48748140692, job 149856866081: strict gate failed because no active Windows render endpoint. Keep this failure visible; do not replace it with a dummy endpoint or claim sound acceptance.
- After final merge of Media Suite PR 54 or its reviewed successor, exercise actual close during consent, release/checksum fetch, partial installer download and conversion. Confirm shutdown drain and no orphan processes, no stale notification or Explorer launch, no partial download and preservation of pre-existing destination. Check custom audio sleep and per-video bookmark navigation/clear; use approved test media only. Record exact final SHA and actual results.

## Exact CI reconciliation — 2026-12-13

- PR 54 merged into integration/collage-advanced-a3 at 2026-12-11 10:27:28 UTC after initial soak 48748140637 completed successfully at 09:51:12 UTC. Merged SHA: 7f9938de53f5cacc766dfa4f8cad20900810030e. New exact integration soak 48763814582 PASS; native run 48763814568 job 149910274336 FAIL at Real LibVLC audio output control (strict endpoint gate): no active Windows render endpoint. Keep the physical test and evidence contract unchanged.
- OPSIS 3750 exact scoped CI 48768743229, 48768743186, 48768743205, 48769015922, 48769016051, 48769015842 all PASS. Validate reviewed multi-monitor DeskZones application, combined DeskStrip launch groups and Rainmeter batch native import on final physical candidate; scoped CI is not full package certification.

## ROLLING15 final physical regression additions

- OPSIS 3750: review official and local themes with exact appearance/scene settings, open graphical preview, cancel and confirm install-only; close Gallery during download and confirm no late dialog/install. Verify installed-version review and edited-receipt rejection on final SHA. Test display at multiple DPI; no automatic application.
- Media Suite: rename and clear a video bookmark label, navigate between media during edit, reject stale input, restart and restore a backup with legacy and labelled rows; verify exact final SHA. Native audio endpoint gate remains open.
- NewsCrawler: source and 7/30-day filters, title ordering, reset, visible-only check/copy/export/remove semantics; Greek and English layout at supported DPIs.
- Kombos: explicit Send and Enter share one request, stop and retry, select and copy part of reply, append only completed reply; actual global hotkey/host shutdown remains physical QA.

## OPSIS 3750 — core module gallery and Spectrum focus (2026-12-13)

- Validate all 48 canonical module cards, search/category selection, selection-preserving preview, actual adapter states, six genuine switches, existing settings navigation and compatibility read-only behavior. The intended-effect cards are not exact screenshots; complete feature-specific visual previews and all-skins/DPI/accessibility matrix before full UI certification.
- Compare 18 Start designs including seven Spectrum derivatives on light/dark taskbars, small icons, multiple DPIs; cancel must preserve prior style; confirm applies only to admitted Opsis taskbar. Validate real registered shortcut, supported keyboard invocation, per-monitor placement, native Start fallback and Explorer restart. Do not claim unsupported Win-key takeover.
- Single/batch Rainmeter review renders converted native layout with sample data, never starts a live widget or samples system monitor, never installs before confirmation. Compare parent MeterStyle fixture against native preview, preserve parent row and override order, reject nested/active styles and check disposal/handles under repeated selection.
- Windhawk passive inventory shows disabled/configured/unknown local rows separately from guard findings. Verify registry/portable discovery and no writes to external tools. Missing local data does not establish compatibility.
- Full acceptance of all four planned/partial core modules remains open. Retain the Media Suite no-active-render-endpoint strict gate.

## ULTRA-GIGA-CORE-COMPLETION-02 (2026-12-13)

- Check all 48 graphical module diagrams, native sample rendering, selection, specialist links, narrow windows and high contrast/DPI. CI drawing test is not a real Windows screenshot or full visual certification.
- Rainmeter %1 CPU/RAM and temporal labels: compare actual preview and runtime; reject unsupported substitutions; older layouts retain fallback. Check Greek/English.
- Explorer seven preference before/after, cancel, check subset, exact stale observed snapshot rejection, actual native changes and original-user restoration.
- Audio Visualizer 21 effects: explicitly preview without saving, synthetic data and hidden metadata, switch selected effect, close/cancel/expiry, no new microphone capture from preview, explicit apply only; actual device and display changes, suspension, privacy, host shutdown. Verify exact fixed f88bced2 or newer approved candidate.
- Contribution tiles: preview without activation, explicit online download and digest, change selection/close during download, discard stale image, separate install action, no automatic changes.

## OPSIS.UI ULTRA CLOSURE 09 — exact unified candidate

- Source `86e34e326175d818b8e9de756c2bc2a84fe741b6` (`candidate/ui-0.7.0`). All three exact workflows PASS: [WinForms](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215998), [WPF](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215909), [Composition and distribution](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215915). GearWin pinned tests 1971/1971, zero skipped on retry; retain first-attempt lease timeout as unresolved intermittent consumer risk.
- [Unified development artifact](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215915/artifacts/16721696544) ID 16721696544, outer GitHub archive digest `sha256:ab22fe21b35aecb16f4319b89fc811ca635be4e40204b8b66248e84066e370f2`. Verify archive digest and then the included inner ZIP `.sha256` and each manifest member hash. Use exact tested DLLs only; WinForms 0.7.0, WPF 0.6.1 and optional Composition companions. Do not replace production DLLs or install on the active host without explicit permission.
- Follow [canonical acceptance procedure](https://github.com/gs-applabs/Opsis.UI-public/blob/86e34e326175d818b8e9de756c2bc2a84fe741b6/docs/UI-CLOSURE-03-ACCEPTANCE.md) and [host preview artifact](https://github.com/gs-applabs/Opsis.UI-public/actions/runs/49213215915/artifacts/16717877781). Test mixed-DPI/multi-monitor, actual GPU/render fallback, reduced motion/high contrast, keyboard focus and accessibility, window lifecycle, device recovery, resource behavior and actual visual quality. Record PASS/FAIL/BLOCKED per gate. No physical certification or publication is implied by CI.
- Retain the old private producer until all active consumer provenance is established; no stable release or repin without accepted evidence and owner approval.

## OPSIS.UI CLOSURE 10 — frozen provider and publication handoff

- Use [canonical provider lock](OPSIS-UI-CANONICAL-PROVIDER-LOCK.json) and [release handoff](OPSIS-UI-FINAL-RELEASE-HANDOFF.md). Exact CI and artifact unchanged; no public reruns. Preserve archive before 2027-03-14 05:46:32 UTC expiry. Legacy private master export is manual opt-in; historical branches remain for recovery. No production repin or publication before physical acceptance and explicit approval.
