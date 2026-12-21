# Παγκόσμια Λογοτεχνία — Final branch-tip migration audit, 2026-12-21

## Scope and verdict

Retain public `gs-applabs/Pagkosmia-Logotechnia-App` (repository ID 1476362580). Retire private `gs-applabs/Pagkosmia-Logotechnia` (ID 1473506651) only after the remaining preservation/disposition gate. No deletion performed.

- Old main commit: `b60e40500cc3e5ed6bed8c72f4a096b294b7b2f3`; public main was inspected directly through the GitHub tree API.
- Old main: 828/833 file entries match a Git blob hash in public main (99.40%). Four of the five exceptions are old translation-candidate variants preserved exactly on public archive/migration branches. Consequently 832/833 old main file entries are preserved exactly on at least one visible public branch tip (99.88%).
- Historical migration ledger dated 2026-12-15: all 286 previously identified residual hashes now exist on public main.
- All 11 old and 13 public visible branch-tip trees examined, with no truncation reported. The old branch-tip hashes absent from public main were checked against all remaining public tip trees. This is branch-tip content coverage, not a proof of complete Git commit ancestry, tags, LFS object payloads, release attachments, runtime equivalence or editorial certification.
- Seven distinct old blob versions at six paths remain unmatched across public branch tips: two versions of an old private recovery workflow; one persistent-cache workflow; four private R260/R80 recovery/index metadata files. No unmatched translation-candidate hashes remain. These historical operational records require preservation in an owner-controlled private/offline backup, not automatic publication. Their runtime necessity is not established by this hash audit.

## Release retention gate

The private repository still lists 11 releases and 45 assets totaling 3,939,235,657 bytes (~3.94 GB decimal); the public repository lists zero GitHub releases at observation. The assets may overlap content or exist in local backups, but no verified binary copy/restore has been established. A file inventory or JSON manifest is not a binary backup.

## Required final disposition

1. Preserve and verify an authenticated mirror of all old refs and history, plus LFS payloads if used, all release attachments and metadata, and relevant issue/PR material. Verify archive checksums and test restoration.
2. Preserve the seven unmatched historical blobs privately; only move lawful, necessary material to the public repository after review. Do not copy private records or overwrite current code merely to force identical hashes.
3. Recheck current public branch, release/download references and build compatibility; record any explicitly approved obsolete asset disposition.
4. Delete ONLY repository ID 1473506651 after backup/disposition verification, retain public ID 1476362580 and verify its accessibility afterward. The current connector has no repository-delete or binary-release-transfer operation, so the deletion and archive transfer remain blocked.

The branch-tip audit is complete for the visible snapshot. Repository-retirement certification is not complete. No claim of 100% migration of historical Git objects or release binaries.
