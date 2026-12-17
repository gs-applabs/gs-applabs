# OPSIS 3800 — GIGA 40–42 cumulative source delta

Date: 2026-12-17. Branch: `develop/3.6.0.3800`.

- PASS 40: 728dedf5e0212b2c74f5a5ae443a106cbf02ddf0
- PASS 41: 0d13d43a0ec98968a27974e966ed3ecb330c3379
- PASS 42: dfb1dbe9b3e23e7564de3064bc747a9f0cab7eb2

PASS40: native-to-companion preference preparation and three visual profiles now share one durable Recovery Hub batch of up to four files; original Start JSON unknown fields preserved. Runtime suspension and ShellAuthority activation remain independent of file transaction. PASS41: explicit native Windows Shell directory recycling on fixed drives and cross-volume directory moves, bounded inventory preflight off UI thread, linked-path rejection, recheck root/collision before STA command, destination inventory readback for names/types/lengths. No automatic permanent delete fallback or guaranteed race-proof sandbox; native dialogs retain user control. PASS42: independent EPIFANEIA own custom window Peek policy using documented set-only DWMWA_DISALLOW_PEEK and DWMWA_EXCLUDED_FROM_PEEK, per-window bookkeeping and default reset, Windows performance options link. No third-party HWND mutation, no global desktop hover Peek or original glass/refraction. No builds, tests, real filesystem operations, external provider execution or certification.

## Claude handoff — source inspection and physical acceptance (not executed)

- Build exact latest integrated Windows x64 .NET 11 branch, reconcile all cumulative passes and parallel changes before editing. Check actual code contracts and schema casing.
- Shell Picker: validate four-file batch, native owner suspension, stale observed data, digest conflicts, startup rollback, unknown Start fields, EPIFANEIA preservation, external provider changes and post-commit settings event ordering. The durable file transaction is not atomic with the runtime suspension or separate ShellAuthority activation. Verify interrupted runtime handoff and explicit recovery.
- Explorer: review IFileOperation ABI and STA continuation, owner HWND lifetime, cancellation, fixed volume recycle warnings, folder inventory limits and reparse rejection, shell collision prompts, destination inventory and source absence readback. Preflight cannot prevent concurrent filesystem races; native user prompts may permit replacement or permanent delete, and folder inventory does not establish full ACL/metadata fidelity. No actual user file operations performed.
- EPIFANEIA: verify DWM attribute 11/12 set-only semantics on supported host, handle recreation, opt-in mode changes and default reset, gate changes, logged HRESULT, native taskbar behavior, and Windows performance options. Only OPSIS custom frames participate; no original desktop hover Peek or compositor implementation. See Microsoft DWMWINDOWATTRIBUTE and IFileOperation SetOperationFlags documentation.
- Remaining production source work: genuine Aero glass/refraction, desktop hover Peek, exact historical fidelity, full native file-operation parity, general conditional Windhawk settings editor, cross-stage runtime shell recovery. No new criterion credit.
