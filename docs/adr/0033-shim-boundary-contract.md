# ADR-0033: Shim Boundary Contract

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Shim Boundary and Migration Contract
Related: ADR-0009

---

## Decision

Adopt a canonical shim boundary contract with explicit allowed/prohibited behavior and integration constraints across governance, precedence, provenance, security, and version compatibility.

## Rationale

- legacy shim paths can create bypass ambiguity
- explicit boundary contract is required before staged removal

## Consequences

Positive:
- clear limits for shim behavior
- reduced drift and bypass risk

Trade-offs:
- stronger validation burden during shim usage period

## Validation

Boundary contract defined in:
- chorais/execution/registry_shim_boundary_migration_contract.py
