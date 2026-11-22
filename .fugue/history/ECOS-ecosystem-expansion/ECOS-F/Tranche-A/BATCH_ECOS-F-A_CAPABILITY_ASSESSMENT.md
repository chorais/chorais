# BATCH_ECOS-F-A — Capability Assessment Recommendation

## Status

Reconciliation Output — Recommendation Only

This document recommends capability areas for evaluation. It generates **no
capability conclusions**. Evaluation belongs to a subsequent capability
assessment or to successor-tranche work performed under explicit authority.

## Basis

- ECOS-F:1 is an operational-capability tranche (TA-01 D-3: first
  production-quality single-node implementation of Lattice).
- Reconciliation identified one charter-promised capability dimension that is
  INFERRED rather than demonstrated: restart re-read (charter §3; exit
  expectation SC-2; reconciliation-report.md disposition row 19).
- M-01 demonstrated the contract → persistence → retrieval → validation chain
  within a single process context.

## Recommended Capability Areas For Evaluation

### CA-1 Restart Re-read Durability (priority: HIGH)

Demonstrate: persist → process/store close → fresh `fs.Open` on the same root
→ retrieve → revalidate → byte-identical record. The mechanism appears
supported (`internal/store/fs/fs.go` Retrieve reads from disk per call; no
record cache), but no test in the corpus proves it and no WP record addresses
it. Charter §3 and SC-2 promised this explicitly. Recommended home: successor
integration-test work (also the natural WP-08-disposition surface).

### CA-2 Filesystem Durability Semantics (priority: MEDIUM)

Characterise durability guarantees of the atomic temp+rename write path
(WP-05) under process crash and (if in scope) power-loss semantics of the
target filesystems. TSD-3 durability posture was not exercised by any
recorded test. Recommended for evaluation before any provider is trusted
beyond best-effort use.

### CA-3 Concurrency Posture (priority: LOW-MEDIUM)

The implementation is single-node; recorded tests are serial. Concurrent
persist/retrieve behaviour of the fs provider is uncharacterised. Evaluate
before any multi-client or CLI-service surface (currently excluded surfaces).

### CA-4 ULID Issuance Boundary (priority: INFORMATIONAL)

Identity issuance is out of scope per IA-01 §15; fixture identities are
conformance placeholders (WP-06 AQ-1). Any successor capability that admits
real records must first evaluate issuance and admission interplay.

## Non-Recommended

No area above authorises implementation. TA-09 D-6: no implementation
activity is authorised; future direction requires separate authority.

## End Of Capability Assessment Recommendation
