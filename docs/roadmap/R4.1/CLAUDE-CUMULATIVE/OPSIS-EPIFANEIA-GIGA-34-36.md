# OPSIS 3800 — GIGA 34–36 cumulative source delta

Date: 2026-12-17. Branch: `develop/3.6.0.3800`.

- PASS 34: 2743c2a580840910a91604c7373bfc8b38c542cf
- PASS 35: 115e6a2efa25122221e3e664484c53b365d41b38
- PASS 36: bd9d3e2f2aeba4723a3a9d13ddbb8d015828a1f6
- Parallel source preserved: fc7ae2f736f9cfa9f591018a204a9fa8146177b7.

PASS34: explicit native Windows IFileOperation single-file Recycle Bin requests on fixed volumes and cross-volume single-file moves, STA/owner dialog, undo and recycling flags, cancellation/result readback, no automatic permanent delete fallback; native Windows may offer permanent deletion or collision choices, user is told to cancel these. Folder recycling and cross-volume folder moves remain delegated to Explorer. PASS35: common own-window DWM composition/backdrop readback/frame-extension helper, real Acrylic/Mica/Solid comparison with adjustable DPI-scaled extent, fallback; retains parallel commit fc7ae2f accessibility and DPI/contrast changes, merged overlapping EraChromeWindow and sample rather than overwriting whole files. The actual glass reserve may still be opaque, and no original compositor/refraction or desktop hover Peek is implemented. PASS36: explicit Ctrl+V/local single-item clipboard copy including bounded folder copy, no cut semantics or overwrite, era paste icon; multi-item and unsupported paths delegated to native Explorer. No builds, tests, real filesystem operations, provider calls, or certification.

## Claude handoff — not executed

- Build exact integrated Windows x64 .NET 11 head; inspect ABI and UI source contracts, not only documentation. Reconcile all cumulative passes and parallel branches.
- Native file operations: verify IFileOperation ABI, HWND ownership, STA, ShellItem pointer lifetimes, recycle and undo flags, GetAnyOperationsAborted even on failure, actual source/target readback, collision and permanent-delete warnings, focus, cancellation and reentrant shell UI. No automatic permanent delete fallback; native UI choices are not a guaranteed recycle-only/no-overwrite sandbox. Verify fixed volume restriction, cross-volume single-file move and delegation for directories.
- EPIFANEIA: verify shared composition/material readback/frame request, failure fallback, live Acrylic/Mica/Solid comparison, DPI scaling, high contrast and preserved keyboard accessibility; visual refraction/actual compositing remain unimplemented or unverified. No claim of authentic Vista/7 Aero Glass.
- Clipboard: verify only explicit local FileDrop single-item copy, source syntax before filesystem queries, no cut semantics, reparse exclusion, staging and conflict handling; multiple items delegated to Explorer.
- Remaining production work: authentic Aero glass/refraction and hover Peek, exact historic fidelity, full native folder operation parity, typed/conditional Windhawk writer, complete crash-atomic native handoff. No new criterion credit.
