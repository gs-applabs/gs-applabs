# OpsisMediaSuite

Priority: P1

## Selected branch refs (live observation, not acceptance)
- chatgpt/r4-collage-visual-closure: https://github.com/gs-applabs/OpsisMediaSuite/commit/0ae3910a22e9455377010347baf51916a096594c
- chatgpt/r4-visual-closure: https://github.com/gs-applabs/OpsisMediaSuite/commit/e8f2e6b492360948302102b005f5ddb459a3b354
- integration/collage-advanced-a3: https://github.com/gs-applabs/OpsisMediaSuite/commit/0ccefcd6811504efebdb62c6c95c60ed5da246ae
- master: https://github.com/gs-applabs/OpsisMediaSuite/commit/4d0ef3233e3dd13d379835fbe7ee3424c3bdb875

## Existing implementation (historical roadmap evidence, reconcile exact head)
Shared 20 themes across main window, flyout and Help. Localized tab navigation in 20 languages, keyboard search and 340 px layout checked in Chromium. DSP preset validation, subtitle round-trip and batch copy planning updated. Node 588 passed, four skipped, zero failures. Verified 35 renderer files against local ASAR fixtures including changed and missing CSS. Full Windows installer lifecycle and installed host acceptance remain open. Earlier c93540f evidence: Partial passes 02-04: theme switches, live seek and volume feedback, Equalizer APO gain handling and adjacent numbered SRT cues. 584 Node tests passed, four skipped, zero failures. Chromium checks passed across 20 skins. Installed host and physical acceptance remain open. Earlier b1ed975 evidence: Merged A3 into chatgpt/r4-collage-visual-closure with UI 0.7.0 CSS. Added session-aware page and widget controls with host pause and stop. Node 581 passed, 4 skipped, 0 failed. Windows plugin tests 20/20 passed. Package identity and ZIP SHA-256 verified (484635044b60185fb3eef5bfb03236c3bf29c8096c0ffa36e69a7f93f3803acd). https://github.com/gs-applabs/OpsisMediaSuite/actions/runs/49636705411

## Source residuals
Check master packaging and configuration deltas, finish shared UI adapter alignment and verify installed AUMID, multiple players, restart and disposal in Opsis. Photo TIFF gallery/batch already exists; local R16.31 explicitly excludes RAW/HEIC/high-bit-depth/ICC parity and drag/drop, implement approved missing scope only after latest source check. Do not recode transport or Collage from scratch.

## Claude acceptance
Real audio endpoints/print/codecs, Electron security, host integration and installer.

## Workstreams
- OpsisMediaSuite-M01: Συμφιλίωση PR/native candidate — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-M02: Media transport/session — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-M03: Native DSP/converters/subtitles — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-M04: Creative/Collage A3 — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-M05: Electron security — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-ACCEPT: Product release and acceptance — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-UI-ADOPTION: Canonical shared UI/host integration — reconcile-current-source; source=unmeasured, acceptance=unmeasured
- OpsisMediaSuite-M08: Native media/creative/physical — reconcile-current-source; source=unmeasured, acceptance=unmeasured

No new certification; no release approval.

## R41-CROSSAPP-SOURCE-16

[Media PASS 09 56bdb32](https://github.com/gs-applabs/OpsisMediaSuite/commit/56bdb3267784f3e084f59f3ea404c4e398c5a6fb) on chatgpt/r4-collage-visual-closure, parent 20f9faa. Four source files (+29/-8). Existing season subtitle batch now catches individual audit/save exceptions and provider exceptions, preserves bounded progress/stop logic; rejects known multi-episode subtitle candidates in single-episode ranking. Existing installer intro has locale/RTL semantics, explicit skip accessible name, dynamic reduced motion still mode and forced-colors/logical positioning styles. Existing intro media bytes unchanged. No builds/tests or certification; native subtitle, packaging, photo, host and actual intro/visual asset residuals open. Master and other parallel candidates diverge; no blind merge.

## R4.1 — 18/12/2026 exact CI handoff

Media Suite exact 8d51ee7f5c473e4319ed2435e80cdeeb242c66aa: 12/13 CI workflows PASS, general 50122143873 job 154546829884 606/606 tests with no skips, packaged 50122143893 PASS, installer 50122144070 lifecycle + rc-security PASS, including actual TIFF byte decode and legacy registry migration refusal with unchanged installed ASAR/profile. Native 50122143849 job 154546828099 BLOCKED: no active Windows render endpoint; strict gate retained. New 048a1be46374bfa3db28c755ba697243a3ada039 adds actual renderer synthetic File/DataTransfer drop acceptance including invalid input preservation, no pathname grant; new exact CI pending. No physical drag input or audio certification. Collage visual/A3 ancestry already contained, no duplicate merge. Draft PR 55 retained; master untouched.


### Owner decision — 18/12/2026 — physical audio scope

Media Suite [374a558](https://github.com/gs-applabs/OpsisMediaSuite/commit/374a5585bb5659642f8ee96436340a19b4ab56cb): owner explicitly waives mandatory physical audio output acceptance. Absent active render endpoint is recorded as NOT_TESTED with audioVerified=false and physicalOutputVerified=false, non-blocking for software CI; real output-control errors on available endpoints still fail. No dependency, decoding, transport, installer or security test relaxed. This supersedes earlier mandatory physical audio wording only, not other acceptance requirements. No retroactive certification or production release. K-Lite 50211209903 failed at .NET download, not codec execution; new exact CI pending.
