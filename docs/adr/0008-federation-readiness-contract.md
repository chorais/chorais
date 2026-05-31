# ADR-0008: Federation Readiness Contract — Multi-Source Registry Support

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002  
**Note**: Contract only; implementation deferred to X.7

---

## Decision

**Define federation readiness contract enabling multi-source, multi-tenant registries without implementing federation in X.6.**

Federation contract specifies:

**RegistrySource**:
- `source_id`: Where entry came from ("stdlib", "workspace", "scena", "remote:tenant-x", "federation:id")
- `source_type`: How sourced ("local", "remote", "federated")
- `trust_level`: How much to trust ("trusted", "authorized", "guest")
- `conflict_resolution`: What if local and remote define same entry? ("local_wins", "remote_wins", "merge", "manual")

**Conflict Arbitration Policies**:
- **"local_wins"** (default): Use local entry, shadow remote
- **"remote_wins"**: Use remote entry, override local
- **"merge"**: Merge configurations (requires merge policy)
- **"manual"**: Flag conflict, require human decision

## Rationale

- **Future-Proof**: X.6 contract enables X.7 federation without modification
- **Gradual Adoption**: Start with "local_wins" (current local-only behavior), add federation later
- **No Breaking Changes**: X.6 contract doesn't change; federation adds features on top
- **Trust Negotiation**: Trust levels support zero-trust federation scenarios

## Consequences (X.6)

- **No Implementation**: Contract only; federation protocol deferred to X.7
- **Data Model**: RegistrySource added to provenance (storage overhead minimal)
- **Readiness**: System is ready for federation protocol design
- **Backward Compat**: "local_wins" policy preserves current behavior

## Design Constraints (for X.7)

X.7 federation must:
- Preserve all X.6 invariants
- Not break existing local-only registries
- Support gradual adoption (feature-flag federation)
- Define federation protocol separately from registry contract

## Validation

- X.7 team confirms contract enables federation protocol design without modification
- Federation readiness tests validate contract structure (not implementation)

---

*Specification in X.6.8 (Federation Readiness Spec) | Implementation in X.7 (Distributed Registry & Federation)*
