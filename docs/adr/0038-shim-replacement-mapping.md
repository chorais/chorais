# ADR-0038: Shim Replacement Mapping

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Shim-to-Canonical Mapping
Related: ADR-0035, ADR-0037

---

## Decision

Adopt explicit shim replacement mapping contract:
Shim -> Canonical Replacement Surface

## Rationale

- each shim requires a deterministic replacement path
- mapping must include migration and validation semantics

## Consequences

Positive:
- transparent migration planning
- direct traceability from shim usage to canonical surface

Trade-offs:
- mapping inventory maintenance overhead

## Validation

Mapping model and baseline mappings defined by:
- RegistryShimReplacementMapping
- build_default_shim_replacement_mappings()
