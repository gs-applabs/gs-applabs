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
