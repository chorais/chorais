# F18-5-D4 — Registry Integrity, Authenticity and Synchronisation Evidence

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D4 of 12 (workstream F18-5-C)
Status: COMPLETE

Scope: F18-4 registry publication, synchronisation, discovery, conflict and revocation exercised within the integrated environment. Harness: `internal/f18integration/registry_integrity_test.go` plus the corrective store-level population `internal/distregistry/duplicate_correction_test.go`.

## Population and disposition

| Case | Test of record | Result | Observed behaviour |
|---|---|---|---|
| RI5-01 | TestRI501GovernedPublicationSucceeds | PASS | Governed publication succeeds behind RegistryPolicy |
| RI5-02 | TestRI502UnauthorisedPublicationRefused | PASS | Unauthorised publication refused |
| RI5-03 | TestRI503DigestIsNotAuthenticity | PASS | MANDATORY NEGATIVE: a structurally valid, correctly digested record from an unauthorised publisher is REFUSED — valid SHA-256 record integrity is never treated as publisher authenticity |
| RI5-04 | TestRI504InvalidDigestRefused | PASS | Invalid digest refused |
| RI5-05 | TestRI505ExpiredRecordExcludedFromResolution | PASS | Expired record excluded from active resolution |
| RI5-06 | TestRI506RevokedRecordExcludedFromResolution | PASS | Revoked record excluded from active resolution |
| RI5-07 | TestRI507DuplicatePublicationDeterministic | PASS | CONVERTED from captured observation to a genuine acceptance assertion during the bounded corrective implementation (below) |
| RI5-08 | TestRI508StaleRevisionRejected | PASS | Stale revision rejected (anti-rollback) |
| RI5-09 | TestRI509EqualRevisionConflictQuarantined | PASS | Equal-revision conflicting content quarantined; excluded from active resolution; conflict evidence preserved |
| RI5-10 | TestRI510RevokedRecordCannotResurrect | PASS | Revoked record cannot be resurrected by stale replay |
| RI5-11 | TestRI511DiscoveryConfersNoAuthority | PASS | Registry discovery cannot create execution authority |
| RI5-12 | TestRI512UnknownPublisherFailsClosed | PASS | Unknown publisher fails closed |

12/12 PASS. Population: 12 cases = commission matrix §10 exactly.

## Critical authenticity requirement discharged

RI5-03 demonstrates the distinction the F18-4 review made binding on F18-5: the registry SHA-256 digest provides record-integrity checking only; publisher cryptographic authenticity depends on the surrounding authenticated transport, peer identity binding, trust evaluation and governance controls. A correctly digested record from an unauthorised publisher is refused. No production authenticity guarantee is inferred from the digest alone.

## Bounded corrective reconciliation (SEC-013)

The original F18-5 execution captured a material correctness defect at RI5-07: duplicate same-revision republication was not idempotent under the process clock (`Publish` re-stamped `PublishedAt` and recomputed the digest; `admitLocked` quarantined the digest difference). The Authority accepted the material-conflict STOP and issued `AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01` (recorded chorais `b678213e`), authorising a bounded Option B correction.

- Correction: `internal/distregistry/store.go` only — `Publish` now dispositions semantic-identical equal-revision duplicates BEFORE the `PublishedAt` re-stamp and digest recompute, returning the existing record unchanged (original PublishedAt/digest/revision preserved; one suppression audit event; no conflict; no write). Semantic identity evaluated over every governed field excluding only server-generated `PublishedAt` and derived `Digest`. `sync.go` untouched. Stale rejection, conflict quarantine and terminal revocation/withdrawal protections preserved.
- Corrective gates: DUP-COR-01..12 — 12/12 PASS (DUP-COR-12 = risk-register reconciliation, `LATTICE-F18-SEC-013` → LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE, NOT closed).
- Corrective test matrix: DUPX-01..12 — 12/12 PASS (`TestDUPX01...` through `TestDUPX12...`), covering fixed-clock and advancing-clock idempotency, preservation of PublishedAt/digest/revision, no conflict record, no duplicate publication side effect, different content at equal revision still conflicts, lower revision rejected, revoked record not resurrected, withdrawn record not republished, synchronisation idempotent after duplicate publication.
- RI5-07 conversion: the test now asserts genuine idempotent behaviour through the real node boundary under an advancing clock — returns the stored record unchanged, NOT quarantined; peer exchange remains `IngestDuplicate`/no-op. Not deleted, bypassed or weakened.
- REG4-07 and SYNC-04 re-executed: PASS.
- Corrective commit of record: lattice `e41f5ad` (lineage `f6c1663` ← `9d370b0` ← `e41f5ad`).

## Preservation

Registry record schema unchanged; `internal/distregistry/sync.go` unchanged; governance meaning register and Registry Seam preserved. No registry redesign. No authority semantics change.

*End of F18-5-D4.*
