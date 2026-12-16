# R41-CROSSAPP-SOURCE-03 — 2026-12-16

Three source commits in two repositories, including separate OPSIS.UI development and cinematic branches. HELLENIKA and both Pagkosmia repositories excluded. No tests, builds, deliberate CI dispatch, release approval or new certification. Source closure remains false.

| Application | Branch | Exact source commit |
|---|---|---|
| GearWin | feature/gearwin-7.3-ux-quick-wins | [1f4a1ad](https://github.com/gs-applabs/GearWin/commit/1f4a1adbe9acebdd763679add9e2f806d98fe471) |
| Cinematic R178 | chatgpt/cinematic-code-first-r135 | [739bc3d](https://github.com/gs-applabs/Opsis.UI-public/commit/739bc3da990eb9517d677ad5968fd28149dc2dbb) |
| OPSIS.UI | chatgpt/ui070-version-parity | [489f33d](https://github.com/gs-applabs/Opsis.UI-public/commit/489f33db36cee8ad1daf14a1fb28e5b53068011e) |

## Independent acceptance
- GearWin: saved/retry driver selection keys now use exact Windows Update revision or Catalog device/package offer, not titles. Unknown and duplicate offer rows are not restored automatically. Existing title-only saved driver keys deliberately ignored; user must select again. App update keys retained. Verify persistence/retry UI callers, duplicate titles/offers, rescan, and exact install confirmation. No new provider or OEM support claimed.
- Cinematic R178: existing plate/texture/sprite path validates bounded compressed bytes and header before decode, exact SHA256 of decoded bytes, 8-bit PNG/JPEG/WebP, 8192 side / 32 Mi-pixel / 64 MiB image limit. Stream-hash general asset with 256 MiB budget. Existing HDR environment path remains separate. Verify EXIF/mask alignment, grayscale sprite rejection, malformed/oversize input, old recipe compatibility and memory. This does not close external mesh/HDR admission or all TOCTOU races. R165 preset field schema inspected and matches current authored reactive-fire field names; actual numeric/render acceptance not run.
- OPSIS.UI: source-only WinForms FlatSlider changes on parity development branch, not frozen candidate ea692b7edb730419dc8449c4c36ed752fab73baa. Saturating long arithmetic, extreme range and tiny width, mouse capture and disabled/lost capture handling. No WPF parity or production binary promotion claimed. Verify min/max, RTL, wheel/key/drag, event reentry and all consuming apps. Keep producer hash pin unchanged pending certification.

Prior deltas: R41-CROSSAPP-SOURCE-01.md, R41-CROSSAPP-SOURCE-02.md. Scope remains nine active repositories plus governance; no full branch semantic audit or current overall code completion percentage. Reconcile this delta without overwriting parallel lanes.
