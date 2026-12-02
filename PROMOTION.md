# Promotion and distribution readiness — GS App Labs

No paid services or new software center. Authenticode signing is deferred. No private projects are included in this public plan.

## GitHub repository settings — owner action required

The content and media are committed; the GitHub settings interface must be used to set these fields. Do not change visibility.

| Repository | Suggested topics | Social preview file in profile repository |
|---|---|---|
| Opsis | windows, desktop-customization, live-wallpaper, widgets, windows-11, dotnet | assets/showcase/opsis-social.webp |
| GearWin | windows, system-tools, backup, diagnostics, system-maintenance, wpf | assets/showcase/gearwin-social.webp |
| OpsisMediaSuite | media-player, audio, equalizer, video-player, electron, visualizer | assets/showcase/media-social.webp |
| OpsisNewsCrawler | rss, news, ticker, weather, desktop, dotnet | assets/showcase/crawler-social.webp |
| Kombos | ai, ai-agents, productivity, wpf, ai-tools, windows | assets/showcase/kombos-social.webp |
| san-shmera | history, calendar, namedays, greece, windows, dotnet | assets/showcase/chronikologio-social.webp |

- Profile: pin the six public applications, without private or archived repositories.
- Repository Settings > General: upload the corresponding social preview image, review description and enable Discussions if desired. About > Topics: add relevant tags.
- GitHub Pages: Settings > Pages > Source: GitHub Actions. Run the existing **GS App Labs site - validate and publish** workflow. Add the verified URL to the public profile and repository About fields after deployment succeeds.

## Distribution gates

- GitHub Releases: existing public releases and their SHA-256 files remain official. Verify each new asset, version, architecture, installer/uninstaller and upgrade behavior before publishing it. Preserve publisher metadata and third-party notices.
- WinGet: create and validate manifests against actual installer hashes and metadata; test unattended install/uninstall and upgrade in clean Windows VMs; submit to microsoft/winget-pkgs only after passing. Do not represent a draft as accepted.
- Chocolatey: prepare packages and check the community repository requirements; no submission or approval claimed.
- Microsoft Store: defer until free, compatible packaging and identity/signing requirements are verified. No registration fees or paid certificates are authorized. Do not alter app capabilities just to pass packaging.
- No fabricated reviews, stars, download counters, benchmarks, compatibility claims or competitor comparisons.

Official resources: https://learn.microsoft.com/windows/package-manager/package/ ; https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options ; https://docs.chocolatey.org/en-us/community-repository/.

## Suggested launch copy (draft only)

**EN:** Discover GS App Labs: six independent Windows applications for desktop personalization, system care, multimedia, news, AI workflows and history. Explore real screenshots, official downloads and transparent release notes on https://github.com/gs-applabs .

**EL:** Ανακάλυψε το GS App Labs: έξι ανεξάρτητες εφαρμογές Windows για εξατομίκευση, συντήρηση, πολυμέσα, ενημέρωση, τεχνητή νοημοσύνη και ιστορία. Πραγματικά στιγμιότυπα, επίσημες λήψεις και σημειώσεις εκδόσεων στο https://github.com/gs-applabs .

Publish only through accounts controlled by the developer, without spam or claims about reviews or endorsements. Social accounts have not been created or posted to.
