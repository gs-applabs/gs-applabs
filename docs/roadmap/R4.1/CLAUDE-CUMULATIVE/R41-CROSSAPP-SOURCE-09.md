# R41-CROSSAPP-SOURCE-09 / closure pass 02 of 12

Implementation-only. Two new source commits; cumulative cross-app increments 26. No tests, builds, deliberate CI dispatch, certification or release. Source closure remains open. Reader lanes excluded.

- [686fd38](https://github.com/gs-applabs/GearWin/commit/686fd38d2743db731c7523769898ef7c3b14aa91): Secondary hardware ID discovery via existing Microsoft Catalog cache, ranking, throttle and retry. Up to three alternative IDs per device and 96 secondary attempts per scan. Only if primary ID offers no newer candidate. Secondary suggestions are review-only, browser navigation, excluded from installation and saved selection; install service rejects explicit secondary review flag. Not full Windows PnP ranking or complete all-ID coverage.
- [37ad6ce](https://github.com/gs-applabs/GearWin/commit/37ad6cee6effc165845adef59e19a994e0036886): Extend existing OEM detection and local model display to Dell, Lenovo, HP, ASUS, Acer, MSI; fixed official support destinations via existing shell launcher. Manual provider handoff, no additional vendor-specific package APIs or applicability proof, no transmission of serial/model by GearWin in links. Existing Lenovo count/Dell/SDIO paths retained.

Claude: review exact WPF and driver service integration, cancellation/cache/secondary budget, language strings and OEM classification/native shell handoff. No new automatic installation authority. No new criterion credit. Historical 117/264 implemented-or-verified (44.32%), 104/264 verified (39.39%); current code completion unknown.
