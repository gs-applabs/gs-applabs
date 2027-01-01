# R7 corrected branding — review source, 2027-01-01

Preserves the original archived source and all original R7 media. This overlay is derived from the exact recovered renderer, not a second runtime player. **No newly encoded video has been produced or approved.** The active GearWin R6 and every release remain unchanged.

- The seven unchanged ICO files were compared by actual Git blob identity against the development sources and are reused from the recovered archive.
- World Literature: replace historical pgk.ico 0477968467b1e19a1a0cefe1a297661e21f7cf24 with authentic App15-preview.ico a8c0f6b61d61b8f941490fa7c00db294a429e8c8 (PGK development ea5d23abfa336de0a0941f37bd19b706a5764678).
- OPSIS Spectrum: use actual Glass Spectrum PNG ff6275e2ebe9e30f9b575ef1d34d304c03a558cc from development 507f1c071b3316f485e3341f0abe690ecf353742, not the older clip crop. The first 70 frames use the real icon and original star motion on a neutral blue gradient instead of embedding unverified old video frames; the original audio remains.
- Corporate: use only the authentic horizontal WebP in the common title scene and final title footer. Preserve aspect ratio, separate the mark from the slogan, reserve its area in the star field; no square mark or typeset substitute.
- EnterSoftOne: no authoritative repository/icon resolved. Excluded from the nine-app **review-only** render, not deleted from the historical archive or product roadmap. Full ten-product lineup acceptance remains blocked.
- Original orbit, per-app animated final scenes, original audio, 450 frames, 1920x1080 and 30 FPS retained as source requirements. Actual encoded timing, unobstructed branding and motion require frame/playback inspection.

From a checkout of this central repository:
```sh
python3 tools/r7-branding/prepare.py /path/to/new-review-dir
cd /path/to/new-review-dir
bash produce.sh GearWin  # or: all, sequentially
```

Requires Python, Pillow, NumPy, FFmpeg (libx264/AAC), ffprobe and the original Open Sans/DejaVu system font dependencies. Outputs a distinctly named review ZIP. Do not point an installed player at it before visual acceptance and coordinated hash/publish/installer tests. No automatic CI or release.

The default review scope is GearWin only. The optional `all` scope renders all nine admitted products sequentially. Every output includes exact decoded sample frames, SHA-256 receipts and a technical report; no native playback or visual approval is implied. The final animated background continues until frame 449. A manual-only GitHub Actions workflow provides the same path when local asset transfer is unavailable; it neither publishes nor activates anything.
