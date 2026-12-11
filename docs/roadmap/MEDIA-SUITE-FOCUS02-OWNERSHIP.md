# Media Suite ownership inventory — FOCUS 02
Source: [exact 53605d2](https://github.com/gs-applabs/OpsisMediaSuite/tree/53605d2b5c7cd5fc8f8274284e197ab0f8657377). Scope: GS2-M01.1, ownership inventory only.
| Area | Existing authority / file | Boundary |
|---|---|---|
| Application startup | package.json main = main.js; app.whenReady, single-instance lock, createWindow | suite.init, converter.init, media.init before createWindow; intro separate |
| Audio playback and shared queue | renderer/app.js, renderer/audiolib.js, renderer/feature-guide.js | currentOsMedia, routeMediaCommand, mediaOwner; common queue, one OS mediaSession |
| Video playback | renderer/videoplayer.js, playback-core.js, renderer/vplib.js | Chromium adapter, native handoff, video mediaState/mediaCommand; audio ownership parks video |
| Native host and file tickets | media-main.js, native-player/ | trusted main frame, wfmedia approved file identity, native session command boundary |
| Audio/video converter | renderer/converter.js, renderer/video.js, conv-main.js | shared FFmpeg resolver injected by main; independent output folder options and grants; pending jobs cancelled on before-quit |
| Photo / Collage | renderer/photo.js, renderer/collage.js, media-main.js | existing gallery grants, project/print/encoder IPC; transient isolated print window |
| Settings | renderer/backup.js, localStorage, suite-main.js suite-state.json | shared backup allowlist, separate scoped stores; not a claim of a single configuration store |
| Lifecycle | main.js window-all-closed => app.quit; conv-main.js before-quit, media-main.js before-quit | converter cancels FFmpeg and waits bounded 4s for busy (including media shutdownBusy), media cancels DSP and subtitle work |
| OS surfaces | main.js, flyout-main.js, renderer/app.js | one media owner, bounded identity-based flyout, no secondary player |
Verified actual 53605d2 CI 48703499793 job 149708685267: shared transport, audio/video parking, OS pause/play, flyout actual seek/stop, 553/553 unit and Electron selftest. Normal shutdown not certified: selftest.js validates exit code, but main selftest and queue restart use app.exit rather than app.quit. Installer 48542380369 verifies synthetic upgrade, uninstall, reinstall, repair/profile preservation, not explicit rollback. Host coexistence previously credited under native SMTC and not double-counted. This source inventory is not final release certification.
