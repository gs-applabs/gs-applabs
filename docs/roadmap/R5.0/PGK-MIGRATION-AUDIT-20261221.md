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


### 2026-12-22 owner-approved asset disposition (supersedes prior requirement to retain these three assets only)
Owner explicitly resumed retirement work and accepted permanent non-retention of the three security-blocked obsolete installer archives below. The earlier pause for another computer no longer prevents verification work; destructive deletion remains gated.

- ID 799002160: `PGK-artifact-PGK-R68-FULL-PAYLOAD-SETUP-15026640108.zip`, 1544835 bytes, SHA-256 `cb90647283579d1129a999ccdc6df3072bafe88d065adc53180edbb9902ce70b` (GitHub-reported metadata only).
- ID 799002193: `PGK-artifact-PGK-R75-FULL-PAYLOAD-SETUP-15139044846.zip`, 1544854 bytes, SHA-256 `8069049cf23c5176e27d5f91db4cb0aea74519dc2d4814d1103243881efd87c0` (GitHub-reported metadata only).
- ID 797088755: `PGK-artifact-PGK-R75-FULL-PAYLOAD-SETUP-15140725952.zip`, 1544854 bytes, SHA-256 `a3a6e3a972b564e723cb1459b41e094171921a415589654f7427b452889dd25e` (GitHub-reported metadata only).

Owner-supplied SafeResume output reports 42/45 release assets SHA-256 verified, three security-blocked, zero other failed; Git mirror and restored bundle fsck 6,305 objects. This satisfies release disposition count 45/45 (42 verified per owner log + 3 approved exclusions), not 45/45 binary recovery. Public main at 5bba1e08cf0ce0f77b8adebf99548c6cc14317c4 preserves 832/833 private main file entries by exact blob. Remaining operational history is private-backup material. Local partial-report JSON, LFS/metadata and exact ref/restore evidence still require readback; public runtime/build/replay dependency independence remains unverified. No security bypass, deletion, or unconditional retirement certification. No automatic exclusion of any other assets.


### 2026-12-22 local backup report readback and dependency closure evidence
Owner supplied actual PGK-backup-partial-report.json (2026-12-22T11:41:54.621858+00:00). Source ID 1473506651 and main b60e40500cc3e5ed6bed8c72f4a096b294b7b2f3 match the live source. Retained public ID 1476362580. Report: 72 refs, 11 releases, 42 locally hash-verified assets (3,934,601,114 bytes), three owner-approved excluded assets (4,634,543 bytes), no other failures; 45/45 IDs, sizes and SHA-256 metadata agree with live GitHub release inventory. 0 LFS objects, LFS verification true, 3 issues including PRs and 3 PRs exported, Git restore verified true; bundle SHA-256 aeb8f0865c80e293534d70123e298d78cd0ce085093821aaa67f40eefbf1d636. Report readback is verified, not a second direct local byte read. The partial flag remains correct for binary retention, not disposition. Keep private backup offline. The report itself requires validated independent storage before deletion; that copy has not been demonstrated.
Public main 70c8634ac2219263aba253df2dd4bf17c1d150c5 and reader lane 0ed52431c96cec8137b531fa1bb36e197e4d1f6d removed historical private network recovery and publishing paths; reader CI six jobs passed, main editorial and exact WPF jobs passed, main Windows job pending at observation. Both original continuity jobs failed due to array-typed evidence field; failures retained. Follow-up commits main 7e0cbf6dd19396caaa86f17cc0722e9c2d74ecfc and reader 282eccf5b1ecaf44fb965320b4461dfb02c958ba repin identical intro icon source to public Git and append corrected evidence. New CI pending. No claim of complete real corpus replay, independent storage verification, full runtime dependency certification or repository deletion. No further release downloads required. Delete only source ID 1473506651 after remaining gates; public ID 1476362580 must survive.


### 2026-12-22 owner amendment — public-only permanent PGK storage (LATEST)
Owner explicitly rejects permanent local backups and requires the canonical public gs-applabs/Pagkosmia-Logotechnia-App (ID 1476362580) to be self-contained. Supersedes earlier local/second-disk permanent retention instructions for this retirement. Existing local archive is temporary migration staging only; do not remove it or the old private repository until public readback and required disposition are complete. Preserve all legally redistributable source, translations, artwork, metadata, recoverable sanitized history and necessary binary assets in public Git or public Releases, with exact inventory and hashes; no Git history mirror or private metadata dump without review. The existing per-file rights gate (docs/CORPUS-DISTRIBUTION-EL.md, tools/verify_distribution_rights.py) and secret/privacy/security checks remain mandatory. Three previously excluded security-blocked installers remain excluded. Any further non-redistributable or sensitive residual needs explicit disposition; never publish restricted data merely to meet a retention target. Current public release inventory: zero releases observed, 42 locally verified assets are not yet remote copies; distinguish lawful replacement from exact byte retention. R260 full/text bases are priority for rights review, upload and public unauthenticated readback; use canonical public source with pinned hashes for future replay, no permanent local archive dependency. Temporary working/cache copies are not permanent backups. Retirement gate now requires verified public completeness and independent public replay, not a second local disk. Connector has no binary release upload action; authenticated CLI transfer or approved workflow required. No deletion performed.


### 2026-12-22 — public migration readback
11 public releases, 33 exact published asset sizes and SHA-256 confirmed by live GitHub API; owner CLI reports anonymous byte readback and eight exact public Git manifests (41/42 retained assets). 3 excluded installers unchanged. Sole held historical asset: Opsis.UI-ci-pgk-wpf11-r67-29a91b5.bundle (702137 bytes, includes private Opsis.UI ancestor history). Public snapshot exists; no blind publication. S182B seed on other computer remains separate. Public-only real R260 full/text recovery CI added in PGK commit 070b0509d63e42b4d043e16e775fe4ac09824e84; pending result. No deletion performed; no legal or full security certification claimed.
