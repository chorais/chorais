# Canonical Registry Provenance Invariants (X.6.1)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.1
Date: 2026-04-13
Status: Contract

---

## Structural Invariants

P-INV-1: source is non-empty.

P-INV-2: source_type is non-empty.

P-INV-3: schema_version is semantic version string.

P-INV-4: provenance_version is semantic version string.

---

## Determinism Invariants

P-INV-5: canonical payload is stable for equal logical provenance.

P-INV-6: canonical_hash excludes provenance_hash field.

P-INV-7: replay equivalence is symmetric.

P-INV-8: replay equivalence is reflexive.

---

## Security-State Invariants

P-INV-9: signature_status=invalid is rejecting state.

P-INV-10: tamper_status=detected is rejecting state.

P-INV-11: tamper_status must be consumed by downstream security gate.

---

## Lineage Invariants

P-INV-12: import_chain is append-only across overlays.

P-INV-13: transformation_chain is append-only across transforms.

P-INV-14: chain merge is deterministic and de-duplicated in encounter order.

---

## Boundary Invariants

P-INV-15: provenance is mandatory at loader boundary.

P-INV-16: provenance is preserved across discovery boundary.

P-INV-17: provenance is immutable after hub acceptance.

P-INV-18: migration from provenance-less entries must append x6.1_contract_migration marker.

---

## Governance Invariants

P-INV-19: governance envelope consumes trust_level and tamper_status.

P-INV-20: admissibility evaluation can reference source/source_type.

P-INV-21: capability governance can bind to provenance constraints.

P-INV-22: precedence resolution preserves lineage when selecting overlay winner.

---

## Replay and Audit Invariants

P-INV-23: replay mismatch is represented as PROVENANCE_REPLAY_MISMATCH.

P-INV-24: canonical serialization is compatible with replay contract canonical JSON semantics.

P-INV-25: provenance payload remains hashable and serializable without side effects.
