# GS App Labs static website

No build dependencies; serve this repository root as static files. GitHub Pages: Settings → Pages → Source: GitHub Actions, then run the workflow GS App Labs site - validate and publish. The website presents nine applications and the shared developer library; only the six existing catalogue repositories have download controls. The other four product pages are development-only, without installers. Static download links point to exact catalogue snapshot releases, and the live catalogue uses explicit repository/tag/asset identity. The workflow refreshes release data in the deployed artifact, validates local links and tests the actual browser experience before publication. The committed release-data.js remains the initial fallback catalogue. No paid services, account forms or tracking scripts are required. The screenshot gallery depicts real Windows CI renders, not proof of comprehensive testing.

## R4.1 identity reconciliation

The product name is OPSIS Spectrum (the existing Opsis repository and release identity remain unchanged). Spectrum and HELLENIKA pages use text-only identity pending verification of current development artwork. The Media Suite development icon uses the provenance documented in docs/BRANDING.md; its appearance is not a claim about released installer artwork. Existing capture evidence and exact release links are unchanged. Studio-style treatments apply only to verified icon assets, not to the underlying logo geometry. Browser and deployment validation remain separate from this source change.

### Ecosystem showcase

The home hero links to all nine existing product pages, with six available app marks and three text-only identities (Spectrum, HELLENIKA, ENFIA Pro) until the desired artwork is verified. GearWin, News Crawler and Kombos use their documented repository icon paths. The hero changes no release URLs, product slugs or feature data. The six catalogue products retain their exact-release download controls. The intro recovery package is not published as website media until its shared lineup and artwork are approved. No paid services added.

### Feature-first presentation

Inspired by the product-tour structure of https://pecofence.jiang.jp/ (original GS App Labs design and content, not copied media or code). The homepage showcases six documented functions linked to their existing product-tour anchors. Shared product tours use compact topic links and larger screenshots/visual sequences with a highlighted active topic. The existing per-feature WebM controls, image zoom, bilingual content, source links, development labels, and reduced-motion behavior are retained. The catalogue currently contains 109 feature entries across nine apps and the shared library; 51 have screenshot references. This is a source inventory, not proof of video availability or current build acceptance. Native recordings and actual video coverage require a separate asset audit.

### Smartphone and tablet support (R4.1)

Shared header progressively enhances the existing navigation into a bilingual disclosure menu at widths up to 760px; without JavaScript, the links remain visible. Escape, outside pointer, link activation and breakpoint changes close the menu. Desktop navigation stays expanded. Small-screen cards and product tours use single-column content, accessible 44px touch targets, responsive screenshots/video, a scrollable keyboard-focusable download table, and safe-area-aware spacing. At 380px and below, the ecosystem grid uses two columns. Light/dark/glass and Greek/English remain available in the header. No mobile app installers are implied: the website supports phones; existing Windows product requirements remain unchanged.

Acceptance matrix (not yet executed): 320, 360, 390, 430, 768 and 1024 CSS px; portrait/landscape, English/Greek, all three themes; Android Chrome and iOS Safari; menu keyboard and touch, screenshots/lightbox, video controls, filters, download table scrolling, and no document-level horizontal overflow. Test real devices separately from browser emulation.

### R4.1 universal discovery and feature spotlight

The shared navigation adds a local search dialog for product names, bilingual feature records, validated published release records, and four support sections. Feature metadata is loaded on demand from the existing product-features.js (no second index or paid service). Search is accent-insensitive in Greek, has a standard link fallback, and uses explicit links rather than a global keyboard shortcut. The breadcrumb reflects existing routes. The home hero provides manually selectable real development screenshots from the existing six feature cards, not an autoplay video or newly generated branding. No installer identity, release policy, or native application status is changed. Browser, actual mobile device, and visual acceptance remain separate.
