# Canonical Registry Provenance Serialization (X.6.1)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.1
Date: 2026-04-13
Status: Contract

---

## Purpose

Define deterministic serialization and hash rules for registry provenance payloads.

---

## Canonical Field Order

Canonical payload keys:
1. discovery_context
2. import_chain
3. loader_context
4. provenance_hash (forced null during hash computation)
5. provenance_version
6. schema_version
7. signature_status
8. source
9. source_type
10. source_uri
11. tamper_status
12. timestamp
13. transformation_chain
14. trust_level

The canonical JSON emitter also applies key sorting to nested objects.

---

## Normalization Rules

- timestamps convert to UTC and render as RFC3339 with Z suffix
- enum values serialize to value strings
- tuples/lists normalize to deterministic JSON arrays
- mapping keys are sorted lexicographically
- null values are preserved

---

## Canonical Serialization

Algorithm:
1. Convert dataclass to dict.
2. Normalize timestamp and enum values.
3. Set provenance_hash to null.
4. Recursively normalize nested structures.
5. Serialize via replay contract canonical JSON.

Reference API:
- RegistryProvenance.canonical_payload()
- RegistryProvenance.canonical_serialization()
- RegistryProvenance.canonical_hash()

---

## Replay Rules

Replay equivalence requires canonical payload equality.

Equivalent condition:
- payload_a == payload_b

Hash condition:
- hash_a == hash_b where each hash is sha256(canonical_json(payload_without_hash_field))

Replay mismatch should be surfaced as PROVENANCE_REPLAY_MISMATCH.

---

## Compatibility Notes

This contract is intentionally aligned with:
- chorais/runtime/replay_contract.py canonical_json and canonical_hash
- docs/specs/runtime/replay-contract.md deterministic replay invariants

Any future field additions must preserve deterministic canonicalization.
