# ADR-0012: Provenance Serialization Format

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.1 Deterministic Provenance Replay Compatibility
Related: ADR-0010

---

## Decision

Use replay-contract-compatible canonical JSON serialization for registry provenance payloads, and compute provenance hashes from canonical payloads with provenance_hash excluded.

## Rationale

- single canonicalization standard avoids drift between registry and runtime replay
- stable hashes are required for deterministic replay and audit checks

## Consequences

Positive:
- cross-surface consistency with replay contract
- deterministic hash reproducibility

Trade-offs:
- stricter payload normalization requirements

## Validation

Normative rules documented in:
- docs/specs/registry/canonical-registry-provenance-serialization.md
