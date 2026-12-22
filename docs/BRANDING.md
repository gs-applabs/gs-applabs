# GS App Labs Adaptive Branding Kit

Light and dark SVGs use the same structure, but distinct contrast-aware palettes. Product identity marks are presentation pictograms, not replacements for installed app icons. Use actual icons only when a public or authorized source and rights are verified.

| Token | Light | Dark |
|---|---|---|
| Background | #F5F9FF | #101B30 |
| Text | #182A45 | #F8FAFC |
| Secondary text | #455B77 | #BDCCE0 |
| Spectrum accent | #08769C | #67E8F9 |
| Violet accent | #6945A7 | #C4B5FD |

Fonts: Segoe UI, Arial, system sans-serif; no downloaded font files. GitHub renders native text/table backgrounds in its own theme. Use picture with prefers-color-scheme sources and a meaningful img fallback. No custom CSS or JS in README.

## Product identity

- OPSIS: light #08758b, dark #67e8f9; [light](../assets/projects/opsis-light.svg) · [dark](../assets/projects/opsis-dark.svg)
- GearWin: light #245da1, dark #60a5fa; [light](../assets/projects/gearwin-light.svg) · [dark](../assets/projects/gearwin-dark.svg)
- OPSIS Media Suite: light #6742a2, dark #c4b5fd; [light](../assets/projects/media-light.svg) · [dark](../assets/projects/media-dark.svg)
- OPSIS News Crawler: light #08766b, dark #5eead4; [light](../assets/projects/crawler-light.svg) · [dark](../assets/projects/crawler-dark.svg)
- Kombos AI: light #a22b6b, dark #f9a8d4; [light](../assets/projects/kombos-light.svg) · [dark](../assets/projects/kombos-dark.svg)
- Chronikologio: light #91620b, dark #fcd34d; [light](../assets/projects/chronikologio-light.svg) · [dark](../assets/projects/chronikologio-dark.svg)
- HELLENIKA: light #83601a, dark #e5c785; [light](../assets/projects/hellenika-light.svg) · [dark](../assets/projects/hellenika-dark.svg)
- World Literature: light #704096, dark #c4b5fd; [light](../assets/projects/world-literature-light.svg) · [dark](../assets/projects/world-literature-dark.svg)

## Policy

Keep screenshots real and unmodified. Match theme only with a verified counterpart; otherwise use the same original. Never copy private artwork, corpus, links or metadata into public media. Keep beta notices and release links distinct. No invented user counts or translation metrics. Maintain original licenses and attribution. Refresh previews after a finalized release.

[README template](templates/PRODUCT-README.md) · [Seasonal artwork](../assets/seasonal/README.md)

## Validation and icon provenance

- Media Suite development artwork: [authoritative SVG](https://github.com/gs-applabs/OpsisMediaSuite/blob/feat/r16-26-numbered-copies/icon.svg), Git blob `b7ce3537a469478af5917a49b874cdd22fc936de`, identical to [the profile copy](../assets/projects/media-official-icon.svg). The master/RC1 purple icon differs; do not describe the new blue mark as the icon in every released installer.
- All six released-product site galleries use WebP paths. Social preview metadata also uses WebP; platform-specific rendering is not guaranteed until tested.
- Preserve SVG artwork as vectors and retain any PNG required by installers, compatibility or historical links until its consumers have been audited.

Run from repository root:

```sh
python3 -m unittest discover -s tools -p 'test_seasonal_banner.py' -v
python3 tools/check_branding.py
python3 tools/select_seasonal_banner.py --check
```

The check command reports stale seasonal artwork without writing. The scheduled workflow runs the tests before changing the README. A passing static audit does not certify external link availability, live browser rendering, social preview support or installed application icons.

## Final media cleanup

The seven obsolete social-preview PNGs were removed from the current public branding tree after migration to pixel-identical WebP and review of the public profile, website and product README references. Historical originals remain available at commit `fd20de6ac0a8e4aea0eee9faf679bdf7a58b8105`. Old external URLs pointing to `main` and the deleted filenames may cease to resolve. The branding check now rejects PNG assets in the profile repository. This policy does not alter application installer assets or temporary browser-test captures.

## Universal intro branding — INTRO-BRAND-01

**Mandatory owner instruction — 2026-12-22.** Applies to all ten existing products (OPSIS Spectrum, GearWin, OPSIS Media Suite, OPSIS News Crawler, Kombos, Chronikologio, HELLENIKA, World Literature, ENFIA Pro, EnterSoftOne) and all future GS App Labs applications, in all languages and intro variants. Whenever the corporate identity appears in opening, closing, title/end card, footer, overlay or associated poster, use the authentic current owner-approved **elongated horizontal GS App Labs logo** (original lockup). Plain typeset “GS App Labs” and the standalone square mark are not acceptable substitutes. Do not invent, stretch, crop or reconstruct the horizontal mark. Keep the original aspect ratio, adequate clear space, visible contrast and readable sizing. App-specific icons and titles are distinct; retain their exact latest approved sources.

Source-first gate: the three central `assets/logo*.svg` files at baseline `3a36c2deab98a0547c87685e9257eb6d6c75bec2` are square; the actual `logos/s1/GS-App-Labs-logo-transparent.png` within recovered R7 source ZIP (Git blob `508a8ad2ccc88e11177ffd8248afca808894c508`) is also square, 1200×1200. These are **not** the requested lockup. Owner-supplied exact horizontal lockup (2026-12-22): `assets/GS-App-Labs-logo-horizontal.webp`, Git blob `dff319e73b7417eda10150dc59c15a634dd0221a`, SHA-256 `735abe69ce69ca8a22a3f408bdc3698d4ff46d1d45403a46c4748241292ab78e`, 29,376 bytes, 1892×578 RGBA WebP. This is the canonical source for all applications. Use the original unmodified asset, scale proportionally and composite onto the video; do not reconstruct, stretch, crop, or substitute it. The square marks remain separate assets for other contexts. Verify the exact source before rendering. If missing or altered, block new branding acceptance rather than substituting. Reuse the existing source renderer and player; preserve exact originals and active approved runtime pins. No change to release acceptance or historical archives. Require actual rendered frames, player playback, skip/mute/static reduced-motion and relevant installed acceptance for each application. See [R5 registry](roadmap/R5.0/TASKS.json), amendment INTRO-BRAND-01.

### Mandatory media format and visible branding

All new accepted intros must be MP4 at constant 30 FPS (Full HD 1920×1080 baseline, H.264 video / AAC audio where audio is present). The authentic elongated corporate logo must actually be visible; omitting it is not acceptable. A motion study without it is review-only and fails branding acceptance. Preserve archived masters without destructive conversion; validate actual decoded frame cadence, frame count, duration and playback before any runtime promotion.

### Protected logo placement and real product-scene motion

The horizontal corporate mark must not cover any content or visual effect at any rendered frame. Reserve a clear layout region or reduce its proportional size as needed; preserve legibility and never substitute or distort the mark. The application-specific emblem/title scene must have genuinely time-varying background effects (moving particles, light trajectories, animated waves or product-appropriate equivalents), not merely translation, zoom or pan of a static card. Keep product icon and text readable, respect reduced motion, and verify actual decoded frames at scene boundaries and during animation.

### Proposed 20-second version (not yet approved)

| Time | Scene | Motion / purpose |
|---|---|---|
| 0–2 s | Authentic horizontal corporate logo | Soft reveal and restrained light sweep |
| 2–7 s | Shared R7 orbit of verified product icons | Controlled parallax and orbit; preserve family identity |
| 7–10 s | Selected app icon comes forward | Smooth camera approach and focus, no strobing |
| 10–15 s | Three real feature highlights from that product | Actual native UI captures or lawful real content, gentle pan/zoom and short readable labels |
| 15–18 s | Product title and one-line purpose | Settle into stable title card |
| 18–20 s | Horizontal corporate logo and product final hold | Clean fade into existing app UI; static poster counterpart |

Proposed output: 1920×1080 at 30 FPS, 600 frames, native motion where generated. The opening and final marks are source images, not text substitutes. Use product-specific verified feature evidence, not fictional UI. Audio extension needs separate approved edit/rights and verification; do not claim identity to 15-second packet sequence. Respect skip/mute/reduced motion and avoid forcing a 20-second startup wait. This storyboard and the duration change remain unapproved; current 15-second originals and runtime pins are preserved.
