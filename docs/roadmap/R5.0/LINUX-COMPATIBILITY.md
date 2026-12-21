# R4.5 FINAL — Native Linux compatibility strategy

> **Authority update — 2026-12-21:** R5.0 is the sole active development standard. All R4.1 obligations are integrated in [R41-CARRY-FORWARD.json](R41-CARRY-FORWARD.json) and the [active registry](TASKS.json). Older draft/inactive or separate R4.1 activation statements in this annex are historical and superseded; original requirements, technical constraints, owner responsibilities and separate acceptance gates remain in force. No automatic release, admission of unverified features or private PGK deletion.


**FINAL PLAN / INACTIVE — 2026-12-17.** Owner requires Windows x64 AND broad Linux distribution compatibility for all active applications. This is a mandatory future delivery target, not a claim of existing compatibility. No R4.5 source implementation, builds, downloads, CI dispatch or releases until R4.1 fully closed and owner approval. Do not shift existing R4.1 obligations. All 51 retained candidates/gates plus 14 Linux packages = 65; four retired aliases remain historical. Linux port packages must reuse shared functionality and verify exact final R4.1 branch heads before any work.

## Exact source evidence
- [Opsis/Opsis.csproj @ 20d7d6a](https://github.com/gs-applabs/Opsis/blob/20d7d6a3fdcbb8eccb49db5da1727437a2ef33d1/Opsis.csproj): net11.0-windows10.0.19041.0; win-x64; WinForms/WPF, SkiaSharp.NativeAssets.Win32.
- [GearWin/wpf/OptimizerWpf/OptimizerWpf.csproj @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/wpf/OptimizerWpf/OptimizerWpf.csproj): net11.0-windows; WPF/WinForms, System.Management, LibreHardwareMonitor, TraceEvent.
- [GearWin/migration/GearWin.Migration.Cli/GearWin.Migration.Cli.csproj @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/migration/GearWin.Migration.Cli/GearWin.Migration.Cli.csproj): net11.0 portable migration CLI.
- [GearWin/.github/workflows/linux-distros.yml @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/.github/workflows/linux-distros.yml): existing Debian 12/13, Fedora 42, Arch, openSUSE Tumbleweed, Alpine 3.21 containers; not native GUI certification.
- [GearWin/tools/ci/distro-test.sh @ c202a0d](https://github.com/gs-applabs/GearWin/blob/c202a0d58af2ef8000e0354f307c0923a30445f4/tools/ci/distro-test.sh): actual package-manager and loop-device/Partclone test commands; no CI run verified here.
- [OpsisMediaSuite/package.json @ 04053b4](https://github.com/gs-applabs/OpsisMediaSuite/blob/04053b4685f27fdbbec587513080a2ca58559506/package.json): Electron dist script --win.
- [OpsisMediaSuite/native-player/Opsis.NativePlayer.csproj @ 04053b4](https://github.com/gs-applabs/OpsisMediaSuite/blob/04053b4685f27fdbbec587513080a2ca58559506/native-player/Opsis.NativePlayer.csproj): net10.0-windows, WinForms, DirectShow, VideoLAN.LibVLC.Windows; reconcile .NET11 in R4.1 if required.
- [Kombos/Kombos.csproj @ 05e6616](https://github.com/gs-applabs/Kombos/blob/05e6616daea85bf5dda17f63528f13e5f9b4c4a3/Kombos.csproj): net11.0-windows WPF/WinForms/System.Speech.
- [OpsisNewsCrawler/src/OpsisNewsCrawler.Core/OpsisNewsCrawler.Core.csproj @ 2119170](https://github.com/gs-applabs/OpsisNewsCrawler/blob/2119170739ea392196003b1b9bbec6cf19877e4c/src/OpsisNewsCrawler.Core/OpsisNewsCrawler.Core.csproj): net11.0 portable core.
- [OpsisNewsCrawler/src/OpsisNewsCrawler.App/OpsisNewsCrawler.App.csproj @ 2119170](https://github.com/gs-applabs/OpsisNewsCrawler/blob/2119170739ea392196003b1b9bbec6cf19877e4c/src/OpsisNewsCrawler.App/OpsisNewsCrawler.App.csproj): net11.0-windows; WinForms.
- [san-shmera/src/Chronikologio.Core/Chronikologio.Core.csproj @ b2bad60](https://github.com/gs-applabs/san-shmera/blob/b2bad60173baada2065bcb06a6e8c84c42fc8a7b/src/Chronikologio.Core/Chronikologio.Core.csproj): portable net$(ChronNet) core; AstronomyEngine.
- [san-shmera/src/Chronikologio.Wpf/Chronikologio.Wpf.csproj @ b2bad60](https://github.com/gs-applabs/san-shmera/blob/b2bad60173baada2065bcb06a6e8c84c42fc8a7b/src/Chronikologio.Wpf/Chronikologio.Wpf.csproj): Windows WPF host, separate core and ICS.
- [EnfiaPro/EnfiaPro.csproj @ 65a8c62](https://github.com/gs-applabs/EnfiaPro/blob/65a8c628805f065a68fc02cc71b0082b9f277d6f/EnfiaPro.csproj): net11.0-windows WPF; ClosedXML, Docnet.Core.
- [HELLENIKA/Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj @ 0df1fc1](https://github.com/gs-applabs/HELLENIKA/blob/0df1fc10e89c525b3cdd3363bb43fea1860b8865/Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj): net11.0-windows WPF; Imazen.WebP.NativeRuntime.win-x64.
- [Pagkosmia-Logotechnia-App/PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj @ 0610be1](https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/blob/0610be1909dd153d62911c41c3f7b51ebe487e3d/PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj): net11.0-windows WPF; win-x64, WebView2.
- [Opsis.UI-public/src/Opsis.UI.Wpf/Opsis.UI.Wpf.csproj @ 0d8b077](https://github.com/gs-applabs/Opsis.UI-public/blob/0d8b077a347b5f3ef2e53f4a1c97de925e229646/src/Opsis.UI.Wpf/Opsis.UI.Wpf.csproj): net11.0-windows WPF.

The preceding 541 branch inventory and 22 tree reads were targeted, not exhaustive; HELLENIKA tree truncated. No current Linux build/GUI/CI status claimed. Existing GearWin Linux workflow is migration and recovery coverage, not Linux desktop support. No unlocated product exempted.

## Architecture
One portable core per product plus platform adapters; keep existing Windows x64 host and frozen ABI. Prefer net11.0 for portable .NET code; reconcile existing exceptions via R4.1. Use open-source Avalonia (not mandatory commercial XPF) for Linux front ends where WPF/WinForms currently used; reuse semantic OPSIS.UI tokens, styles, assets and controls contracts, not WPF binaries. Existing Electron Media Suite stays Electron. Pin stable supported versions and check native dependencies, license, package CVEs, X11/Wayland and accessibility. No compulsory cloud, Wine, remote Windows VM, proprietary runtime or paid subscription. Linux functionality uses actual platform capabilities: Windows-specific features cannot be falsely presented as Linux equivalents. Preserve app identity, data schema, offline corpus, update integrity and local-first user consent. Distinguish Linux-specific feature equivalents vs unsupported vendor/OS APIs. ARM64 is optional separate architecture target after x86_64; no assumption that all distros support all CPU architectures.

## Distribution and certification matrix
| Family | Representative target distros (supported versions pinned at activation) | Delivery / test |
|---|---|---|
| Debian | Debian, Ubuntu LTS, Linux Mint, Pop!_OS, Kali | Flatpak, AppImage/portable, DEB where useful; real desktop test |
| RPM | Fedora, Rocky/AlmaLinux, RHEL-compatible | Flatpak, AppImage/portable, RPM where useful |
| Arch | Arch, Manjaro, EndeavourOS | Flatpak, AppImage/portable, admitted package recipe |
| SUSE | openSUSE Leap/Tumbleweed | Flatpak, portable/RPM where compatible |
| musl | Alpine | Native linux-musl-x64 only with all native dependencies; otherwise verified Flatpak or explicit blocked capability |
| Immutable/Nix | Fedora Silverblue/Kinoite, NixOS, SteamOS | Flatpak or verified Nix/system-native packaging; system helper only via approved native mechanism |
| Other | Gentoo, Void, Slackware, other derivatives | capability-based portable builds and explicit best-effort until tested |

Flatpak primary for ordinary sandboxable apps; AppImage and portable archive fallback on compatible distro/ABI; no disabling sandbox. Privileged system operations or shell integration require distro-native, separately consented minimal helper with policy, audit and rollback, not broad root execution inside Flatpak. AppImage/Flatpak do not guarantee every distribution/version, architecture or compositor. Use XDG base dirs, portals, MIME/desktop integration, Secret Service or safe fallback; keep per-platform artifacts, SHA256 and signed release manifests. No unsafe permission bypass. Test current supported releases, X11/Wayland, GNOME/KDE, Xfce/Cinnamon, additionally admitted desktops. Distinguish container userland tests from real GUI/VM and physical GPU/audio/monitor tests. Every release has per-app per-version matrix with states tested-pass / tested-fail / blocked / untested / OS-specific. Universal compatibility is an engineering target across supported modern Linux families, not mathematically provable all past, future or arbitrary custom distributions. Retain all supported Windows functionality and test regressions. Free CI quotas and actual VM/GPU availability must be established before scheduling. No paid infrastructure without approval.

## Work packages (14)
### R45-LNX-01 — Cross-platform architecture and capability contract
Extract only portable logic into net11.0 libraries, preserve Windows UI and APIs behind explicit OS providers. Inventory all native dependencies, architecture, filesystem, privileges, licenses, and existing Linux paths. Define capability matrix per product/desktop/distro; every feature must be native equivalent, portable, explicitly OS-specific, or blocked. Native Linux desktop apps, no mandatory Wine/VM or paid service.

Acceptance: Build and run shared-core tests on Windows and Linux; no Windows API reachable on Linux; existing Windows API/ABI and data preserved. Exact baseline source and capability inventory approved before ports.

Dependencies: R45-GOV-01, R45-GOV-04.

### R45-LNX-02 — OPSIS.UI Linux design adapter
Add open-source Avalonia adapter on existing shared semantic tokens/assets; preserve WPF/WinForms ABI and Electron CSS. X11 and Wayland capability gates, typography, polytonic Greek, keyboard, accessibility, DPI, reduced motion and themes. No paid XPF dependency; pin compatible stable Avalonia and verify package licenses.

Acceptance: Real Linux controls/host and shared design tests, accessible keyboard/screen-reader smoke, mixed DPI and Wayland/X11 tests. No second design owner.

Dependencies: R45-LNX-01.

### R45-LNX-03 — Cross-distro packaging, updates and local integration
Flatpak primary for ordinary sandboxable desktop apps, AppImage and portable tar.zst fallback where compatible; DEB/RPM where useful, Arch/Nix recipes as admitted. Self-contained .NET linux-x64 and native matching libraries; musl/Alpine native targets only if dependencies support them, otherwise verified Flatpak or documented alternative. XDG dirs, desktop entries, portals, MIME, secrets, signed manifests and rollback. Privileged shell/system agents installed separately, not privileged Flatpaks; no sandbox disabling.

Acceptance: Real packages installed, launched, updated, rolled back and uninstalled on tested target families. Secure offline/portable path, dependency and license checks, no unapproved network/privilege; truthful per-platform catalog.

Dependencies: R45-LNX-01.

### R45-LNX-04 — Linux compatibility and Windows regression matrix
Use existing GearWin distro test workflow as evidence and reuse compatible patterns, not desktop certification. Container tests for cores/package managers, VM or actual desktop tests for GNOME/KDE/Xfce/Cinnamon and Wayland/X11. Current supported x86_64 versions of Debian/Ubuntu, Mint/Pop!_OS, Fedora/RHEL-family, Arch/Manjaro/EndeavourOS, openSUSE, Alpine, NixOS and immutable systems. Gentoo, Void, Slackware and derivatives via capability-based tests and community tier. ARM64 optional follow-on only after dependency audit; no x86_64 package claim on ARM. Free CI limits and local VM capacity verified.

Acceptance: Versioned public compatibility table per app/distro/desktop/architecture; actual results with exact SHA and artifact. Windows full regression, Linux native install/run/core functionality, accessibility, permissions, offline, update and rollback. Untested listed separately; no blanket claim all distributions certified. No privileged tests on personal disks.

Dependencies: R45-LNX-01, R45-LNX-03.

### R45-LNX-05 — OPSIS Linux personalization and desktop adapters
Reuse gallery, wallpapers, widgets, layouts, themes, portable preferences and scene assets. Native adapters for GNOME/KDE and Xfce/Cinnamon; support desktop APIs, XDG portals, D-Bus and compositor-approved protocols. X11 window operations only where permitted; Wayland capability checks, no arbitrary global input interception. Windows-only Aero/DWM, Explorer shell replacement, Windhawk, Windows Start/taskbar stay Windows; equivalent Linux launcher, desktop widgets, file collections and native appearance where supported. No replacing Linux compositor or desktop shell by default.

Acceptance: Install actual Linux desktop app, apply/revert wallpapers/themes and widgets on admitted desktops; verified differences for live wallpaper/tiling/shortcuts; no breakage of compositor, session or native settings. Existing R4.1 shell work unchanged.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-06 — GearWin Linux system care
Extend existing portable migration CLI and recovery tooling plus existing linux-distros workflow. Linux provider for health via procfs/sysfs/hwmon/SMART when available, logs via journald or distro equivalent, package updates via apt/dnf/pacman/zypper/apk and admitted others, disk usage, cleanup, process and backup management. Polkit/explicit elevation, distro-native package manager locks and rollback capability. Registry, ViVeTool, Windows Defender and Windows drivers remain Windows-only; equivalent Linux functions where feasible, no unsafe kernel or package writes.

Acceptance: Real Linux GUI and read-only diagnostics in all admitted families; privileged actions isolated, consented, tested in disposable VM/loop disks, safe failure when unsupported. No false backup/restore or performance claims; existing migration/recovery functionality reused.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-07 — Media Suite native Linux packaging and audio/video providers
Retain Electron renderer, Node portable modules and creative tools. Add Linux build targets, Linux FFmpeg and LibVLC/portable playback provider, PipeWire/PulseAudio routing, device detection, MPRIS, native file dialogs and audio permissions. DirectShow, Equalizer APO and Windows native player remain Windows; no mandatory system-wide DSP or codec without rights/availability. Keep existing session owner.

Acceptance: Play real local audio/video, convert formats, sync subtitles, photo edits, collage and export on tested Linux systems, verify codecs and audio endpoints; package sandbox preserved. Windows native playback regression.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-08 — Kombos Linux agent workspace
Extract portable gateway, projects, presets and usage logic; Avalonia front end. Replace DPAPI with Secret Service/KWallet when available or user-controlled encrypted store, System.Speech with admitted local speech provider, Windows shell/Office integration with capability-based equivalents. Respect plugin platform and consent; no mandatory cloud.

Acceptance: Local/remote approved model workflows, projects, secure storage, plugin failure handling and explicit permissions tested; no cross-OS secret leakage.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-09 — News Crawler Linux reader and desktop integration
Reuse existing net11.0 core, providers, archive, caches and feed contracts. Avalonia desktop and optional ticker/notification/tray adapters via desktop-approved APIs; portable HTTP, storage and WebView alternative only if needed. No Windows taskbar emulation claim.

Acceptance: Actual feed/weather/markets using admitted free sources, archive, refresh, notification and offline fallback across tested desktops; no invented provider data.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-10 — Chronikologio Linux cultural calendar
Reuse existing portable core, ICS, cultural atlas and museum data. Avalonia desktop, portable fonts/render/export, native notification and calendar integration where supported; Linux plugin adapter shares feed contract.

Acceptance: Real offline calendar, Greek/Cyprus holidays, historical content, atlas/museum, ICS, timezone and locale on Linux, existing data integrity and rights preserved.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-11 — HELLENIKA / ancient Greek literature Linux reader
Reuse existing canonical corpus and translation/editorial tooling. Extract portable reader/services, Avalonia and Linux-compatible WebP/PDF/font rendering, polytonic search, parallel text, annotations, A5 export and installer content packages. If Ancient Greek Literature is a distinct product/repo, locate exact owner under LNX-14; do not assume or duplicate it.

Acceptance: Actual full rights-cleared corpus offline, Greek/polytonic typography, search, translation alignment, notes, exports and installed content gauges match Windows, no missing works or placeholder data.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-12 — World Literature Linux reader
Reuse canonical public reader corpus, exact R260 recovery and existing publication/translation tooling; share portable reader infrastructure with HELLENIKA where already compatible. Avalonia/Linux rendering, portable alternative to WebView2, annotations, complete collection updates and offline A5/EPUB where already approved. No second private/public corpus owner.

Acceptance: Actual rights-cleared corpus and complete collections readable/exportable offline, source and translation hashes, bookmarks round trip, fonts and pagination validated against Windows.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-13 — ENFIA Pro Linux desktop
Extract existing tax/E9 rules, calculator, legal source library and project model; Avalonia UI, Linux-compatible PDF/OCR/Excel paths and secure local file handling. No separate calculator, no invented rules, no automatic AADE submission; owner publication gate preserved.

Acceptance: Identical deterministic tax results for same reviewed rule versions/input, actual E9 imports/exports and document reading with Greek text; legal and owner approval still required.

Dependencies: R45-LNX-01, R45-LNX-02, R45-LNX-03.

### R45-LNX-14 — Remaining application discovery and Linux scope
Locate exact repository, ownership and current product scope without assuming it is absent or complete. Windows-specific ERP desktop automation cannot be mirrored natively if vendor lacks Linux client/API: deliver approved portable scheduling/import preparation, supported vendor API or Windows bridge as applicable, explicitly mark remote Windows dependency; no fake native SoftOne runtime. MotionDesk reuse existing cinematic owner where appropriate. Apply same universal Linux admission to any recovered active product, no archive reactivation.

Acceptance: Exact source and vendor/platform evidence, owner-approved product-specific Linux capability and acceptance matrix; if unlocated or vendor-restricted, explicit blocked state, not silent exemption or completion. No new product without owner approval.

Dependencies: R45-GOV-01, R45-GOV-04.

## Delivery sequence
After R4.1 acceptance: GOV-01/GOV-04 and LNX-01/LNX-14 baseline & feasibility; LIT-01–04 editorial throughput remain first content priority (portable Python/.NET tooling can run independently). LNX-02/03/04 shared platform & test infrastructure. Parallel low-dependency ports: News Crawler, Chronikologio and Media Suite; HELLENIKA and PGK reuse shared reader and preserve all corpus work; Kombos and ENFIA; OPSIS and GearWin require deepest OS adaptation. All product ports mandatory, no partial feature disguised as parity. Existing 51 tasks acquire platform disposition. Final acceptance per app includes Windows regression and native Linux artifact evidence; existing R4.1 owner and legal/corpus rights gates preserved. No promised duration or certification percentage before implementation.

## Technical references (free public documentation)
- https://docs.avaloniaui.net/docs/supported-platforms
- https://docs.avaloniaui.net/docs/platform-specific-guides/linux
- https://learn.microsoft.com/dotnet/core/install/linux
- https://github.com/dotnet/core/blob/main/linux.md
- https://www.electron.build/docs/targets/
- https://docs.flatpak.org/en/latest/available-runtimes.html
- https://docs.flathub.org/docs/for-app-authors/runtimes

No claim that any framework by itself covers all Linux systems; verify exact versions, licenses and dependencies at activation. Unlocated SoftOne/MotionDesk and any distinct Ancient Greek Literature repository remain explicit discovery blockers.

## Native capability coexistence amendment (2026-12-17)
The [common native OS owner contract](NATIVE-OS-COEXISTENCE.md) applies equally to Linux. Prefer verified desktop/compositor-native capability or explicit GS alternative, never simultaneous conflicting owners. Native package manager, audio stack, portals and desktop session remain authoritative where applicable. Disjoint ownership must be proven, not assumed; Wayland fallback is documented and safe. Respect current user preference and third-party components; no forced takeover. Actual distro/desktop tests, crash recovery and matched resource budgets mandatory. No change to 65-package count or inactive status.
