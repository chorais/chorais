# Chorais Governance Failure Semantics

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Architecture](../../design/architecture/README.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Define fail-fast governance failure behavior, non-admissibility, no-partial-output rules, and deterministic diagnostics for both compile-time and runtime gates.

## Mermaid Diagram: Governance Failure Propagation
```mermaid
flowchart TD
    A[Persona fails governance] --> B[Assembly referencing persona fails]
    C[Cluster fails governance] --> B
    B --> D[Chorus referencing assembly fails]
    D --> E[Scena referencing chorus fails]
```

## Runtime Extension Section (X.5.8.0)

Runtime failure surfaces introduced by admissibility contract:
- admissibility_failure: EffectiveIR governance exceeds runtime envelope
- provider_capability_violation: required capability disallowed by runtime envelope
- runtime_ceiling_violation: runtime exceeds resolved ceiling (enforcement details in X.5.8.2)
- operator_override_violation: override request outside allowed override policy

Baseline semantics:
- deterministic
- auditable
- hard-stop (no runtime fallback)

X.5.8.8 invariant split:
- Governance failures -> hard-stop (fatal, non-retryable)
- Operational failures -> bounded stasis/retry (non-fatal)
- Restart must re-run admissibility before execution resumes

## Mermaid Diagram: Runtime Admissibility Denial Path
```mermaid
flowchart LR
    A[Execution Context Envelope] --> B[Admissibility Check]
    B -->|allowed| C[Runtime Execution]
    B -->|denied| D[Emit Governance Diagnostics]
    D --> E[Stop Execution]
```

## Cross-Links
- IR dependency graph: [docs/architecture/ir-dependency-graph.md](../../architecture/ir-dependency-graph.md)
- Governance model: [docs/specs/chorais/chorais-governance-model.md](chorais-governance-model.md)
- Runtime governance envelope: [docs/specs/runtime/governance-runtime-envelope.md](../runtime/governance-runtime-envelope.md)
- Runtime admissibility: [docs/specs/runtime/runtime-admissibility.md](../runtime/runtime-admissibility.md)

## Acceptance Criteria

- Runtime governance failure classes are enumerated.
- Hard-stop runtime deny semantics are explicit.
- Runtime denial flow diagram is present.
- Cross-links to runtime envelope and admissibility are in place.
- Operational stasis/retry boundary is explicitly separated from governance hard-stop semantics.
