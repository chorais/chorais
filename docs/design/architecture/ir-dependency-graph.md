# IR Dependency Graph

Category: [Architecture](README.md)
Related: [Diagrams](../diagrams/README.md) | [Specifications](../../spec/README.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Define the authoritative IR dependency graph used by governance propagation, failure propagation, dependency resolution, and runtime admissibility planning.

## Mermaid Diagram
```mermaid
graph TD

    subgraph Entities
        P[Persona]
        C[Cluster]
        A[Assembly]
        H[Chorus]
        S[Scena]
    end

    P --> A
    C --> A
    A --> H
    H --> S
```

## Required Notes
- There is no persona to cluster dependency in IR.
- Assemblies are the first join point for persona and cluster references.
- Governance propagation follows the IR graph exactly:
  - persona -> assembly -> chorus -> scena
  - cluster -> assembly -> chorus -> scena

## Runtime Propagation Section (X.5.8.0-X.5.8.2)

Runtime admissibility is evaluated at scena entry using the full transitive dependency chain represented by this graph and includes ceiling enforcement (X.5.8.2).

Interpretation for runtime planning:
- Persona and Cluster requirements propagate to Assembly.
- Assembly requirements propagate to Chorus.
- Chorus requirements propagate to Scena.
- Scena admission checks:
  1. All transitive governance envelope requirements (X.5.8.1)
  2. All execution ceiling constraints (X.5.8.2)
- Scena execution is denied if any governance or ceiling violation occurs.

## Runtime Identity Propagation (X.5.8.4)

Runtime identity follows dependency edges and is attached to execution audit records and trace overlays.

Identity propagation contract:
- persona identity flows to assembly, chorus, then scena
- cluster identity flows to assembly, chorus, then scena
- operator identity (when present) is attached at execution root and persists through all events

## Identity Propagation on Restart (X.5.8.5)

Restart inherits identity chain with strict continuity:
- initiator_identity remains unchanged
- owner_identity may have changed via audited ownership transfer
- effective_execution_identity may be reconfigured but must remain admissible
- restart fails with RESTART_AUTHORIZATION_LEVEL_CHANGED when identity chain is no longer admissible

## Mermaid Diagram: Runtime Identity Propagation
```mermaid
flowchart TD
  P[Persona]
  C[Cluster]
  A[Assembly]
  H[Chorus]
  S[Scena]

  P --> A
  C --> A
  A --> H
  H --> S

  classDef id fill:#dff,stroke:#333,stroke-width:1px;
  class P,C,A,H,S id;
```

## Mermaid Diagram: Runtime Admissibility & Ceiling Propagation
```mermaid
flowchart TD
    P[Persona EffectiveIR] --> A[Assembly EffectiveIR]
    C[Cluster EffectiveIR] --> A
    A --> H[Chorus EffectiveIR]
    H --> S[Scena EffectiveIR]
    S --> R[Runtime Admissibility Check<br/>(7 steps including ceilings)]
    R -->|all pass| X[Execution]
    R -->|any violation| Y[Hard-stop<br/>Governance or Ceiling]
```

## Gate-1 Validation Scope

Gate-1 (load-time preflight) applies only to registrable entities:
- In scope: Persona, Cluster
- Out of scope: Assembly, Chorus, Scena

Assemblies, choruses, and scena are validated at EffectiveIR build time (Gate-2).

## Implementation Reference (X.5.8.1)

**Python Module**: `chorais.runtime.admissibility`
- Runtime propagation evaluation happens at scena entry via `ExecutionContextEnvelope`
- Full transitive dependency chain checked during `evaluate_admissibility()`

## Cross-Links
- Effective IR spec: [docs/specs/chord/chord-effective-ir.md](../specs/chord/chord-effective-ir.md)
- Runtime governance envelope: [docs/specs/runtime/governance-runtime-envelope.md](../specs/runtime/governance-runtime-envelope.md)
- Runtime admissibility: [docs/specs/runtime/runtime-admissibility.md](../specs/runtime/runtime-admissibility.md)
- Governance failure semantics: [docs/specs/chorais/chorais-governance-failure-semantics.md](../specs/chorais/chorais-governance-failure-semantics.md)

## Acceptance Criteria

- Runtime propagation section is defined.
- Runtime admissibility propagation diagram is present.
- Scena admission dependency on transitive requirements is explicit.
- Gate scope remains aligned with X.5.7.9 tightening.

## X.5.8.8 Reconciliation Notes

- Runtime admissibility behavior is covered by execution-driven golden tests.
- Concurrency determinism checks now validate stable outcomes for admissibility, ceiling, provider, and restart flows under parallel evaluation.
