# PASS 16 — OPSIS wallpaper source handoff

Commits: 7a1b2509df28ab9b35d4c1cb0fc88db57c2fa017, 945daba8a35a94de65ac67aed1c57b843c73675a. Parent of PASS 16A: dfb1dbe9b3e23e7564de3064bc747a9f0cab7eb2. Active branch develop/3.6.0.3800, not main. Existing parallel changes preserved.

## Source
- src/UI/MainWindow.WallpaperGallery.cs: shared paginated browse/search and native selection, real local posters where admitted, distinct category and active selection.
- src/Widgets/WallpaperWindow.cs: ActivateWeatherScene, one settings save with unchanged weather location.
- src/Services/WallpaperPackImage.cs: reparse-path rejection before and after thumbnail file open.

## Acceptance and residuals
- Verify compilation on .NET 11, filter, pagination, duplicate suppression, Greek/English search, preview-only photo label, photo absence, thumbnail aspect ratios, active tile and mode/landmark persistence.
- Check external provider changes, settings races, gallery behavior with missing/invalid images, and native scene rendering physically; the source changes have not been tested or compiled.
- Actual 2K/4K artwork, resolution measurements, expanded seasons/astronomical/particle effects, complete add-on transaction/recovery, remaining module owners and intro/installer are not completed. No new criteria counted.
- Preserve all parallel work. PASS 17–19 cover Cinematic Engine; carry actual residuals forward without claiming completion.
