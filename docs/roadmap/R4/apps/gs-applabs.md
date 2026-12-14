# GS App Labs / distribution

Verified 0/9 (0.00%), implemented additional 0, unassessed 9.

## Existing / evidence
104 IDs/312 scoped criteria coordination record; historical catalog/manifest/WinGet draft evidence, not current full product certification.

## Remaining Claude nonvisual
Approved catalog/version/source/assets/checksum/architecture/runtime/channel, privacy allowlist, unified family discovery and updater contract; functional+visual complete then exact Windows/native/installer and release approval. No third-party publisher; unsigned if owner approves, no fake signature.

## ChatGPT exclusively
Central website identity, icons, screenshots, logos/intros and visual catalog design.

## Source refs
- gs-applabs/gs-applabs · main · https://github.com/gs-applabs/gs-applabs/commit/c6e58c8b79c33660a934657e234def5103a70b46 · coordination

## Reconciled package scope and criteria

### GS2-D01 — Published catalog
Approved public releases only, no private content, exact versions and checksum links.
Dependencies: GS2-G04, GS2-G05; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-D01.1 | unassessed | Verify stable public product catalog and identities |
| GS2-D01.2 | unassessed | Expand verified catalog to approved applications |
| GS2-D01.3 | unassessed | Audit asset and manifest consistency |

### GS2-D02 — Distribution acceptance
Links, artifact hashes, installer and website smoke; no stale metadata.
Dependencies: GS2-D01, GS3-D03, GS2-G07, GS2-G06; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS2-D02.1 | unassessed | Verify clean public installer lifecycle |
| GS2-D02.2 | unassessed | Test upgrade rollback and tampered package rejection |
| GS2-D02.3 | unassessed | Complete approved distribution matrix |

### GS3-D03 — Catalog/final package sync
Catalog from verified manifests/channels; approved screenshots, exact installer link/hash/architecture/runtime; independent releases not gated by unrelated products.
Dependencies: GS2-D01, GS2-G07; original acceptance not fully certified.
| Criterion | State | Scope |
|---|---|---|
| GS3-D03.1 | unassessed | Recover exact distribution extension requirement |
| GS3-D03.2 | unassessed | Implement approved release manifest and updater policy |
| GS3-D03.3 | unassessed | Verify final cross-app distribution acceptance |

Full criterion evidence, history, next actions and route: [TASKS.json](../TASKS.json).
