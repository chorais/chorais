# ED-29 — Registry Family Federation Model

## Registered Future Concern

---

# Document Metadata

| Field | Value |
|---------|---------|
| Concern ID | ED-29 |
| Concern Name | Registry Family Federation Model |
| Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Programme Classification | ECOS-F Part Two |
| Origin | PSU-005 Governance And Core Boundary |
| Registered By | ECOS-F Architecture Authority — Future Concern registration request, 2026-11-16 |
| Content Provenance | **Concern document below is Authority-verbatim** (issued with the registration request). The metadata table and cross-reference note are executor recording apparatus |
| Source Analyses | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/registry-families-pre-concern-analysis-2026-11.md`; `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/registryhub-topology-node-vs-implementation-analysis-2026-11.md`; `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/nested-lattice-registry-hierarchy-analysis-2026-11.md` |
| Placement Note | Held alongside the ED register (`future-concern-register.md`) as a programme-level concern document, following the FM-M6-CANDIDATE placement precedent. It is not an ED evidence-disposition record in the source-finding lineage sense and does not fully adopt that register's record contract; the register entry records it under the next available ED number (ED-29) per the Authority's direction |
| Cross-References | F10-OQ1, F10-FC8 and F10-FC3 — Future Concerns Register, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md`; F11-FC12 — Future Concerns Register, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md`. This concern supplements those concerns and does not replace them |
| Record Date | 2026-11-16 |

# Recording Note

No programme or tranche is opened by this record. This is a recorded
concern only: not a programme, not a tranche, not scheduled work. Per
the concern's own terms, it is not architecture, ADR, authority or
implementation selection until explicitly scheduled and investigated
through the normal programme process.

---

# Concern Document (Authority-Verbatim)

# ECOS-F Future Concern

# ED-29

## Registry Family Federation Model

### Status

```text
Future Concern

Unresolved

Not Scheduled
```

---

# Origin

Raised during:

```text
PSU-005 Governance And Core Boundary
```

following analysis of:

```text
Registry Families

Registry Federation

RegistryHub Ownership

Registry Locality

Sub-Lattice Composition
```

This concern consolidates findings from:

```text
registry-families-pre-concern-analysis-2026-11

registryhub-topology-node-vs-implementation-analysis-2026-11

nested-lattice-registry-hierarchy-analysis-2026-11
```

without superseding existing preserved concerns.

---

# Concern Summary

Emerging platform understanding suggests that:

```text
RegistryHub
```

should evolve from:

```text
Singular Registry Surface
```

to:

```text
Reusable Registry Entrypoint
Implementation
```

operating inside independently owned:

```text
Registry Families.
```

Examples may include:

```text
Chorais

Lattice

Synaptic

Discovery

Future First-Class Systems
```

The long-term federation model remains unresolved.

---

# Current Observation

Pre-concern analysis indicates that:

```text
RegistryHub
```

behaves more like:

```text
Implementation
```

than:

```text
Topology
```

and that federation hierarchies should expose:

```text
Ownership Domains

Runtime Boundaries

Registry Categories
```

rather than registry implementation details.

---

# Example Candidate Topology

```text
Federated Registry

├─ Chorais
│   ├─ Personas
│   ├─ Providers
│   └─ Interpolators
│
├─ Lattice
│   ├─ Lattice A
│   │   ├─ Perspectives
│   │   ├─ Lenses
│   │   └─ Collections
│   │
│   ├─ Lattice B
│   │   └─ ...
│   │
│   └─ Bridge Lattice
│       └─ ...
│
├─ Synaptic
│   ├─ Models
│   ├─ Correlators
│   └─ Heuristics
│
└─ Future Families
```

Under this model:

```text
RegistryHub
```

remains the implementation used to realise
registry-entrypoint responsibilities.

RegistryHub itself is not necessarily exposed
within federation topology.

---

# Problem Statement

The platform currently lacks a resolved position regarding:

```text
Registry Family Ownership

Registry Family Advertisement

Federated Registry Responsibilities

Federated Discovery

Registry Locality

Cross-Family Discovery

Registry Governance Boundaries
```

Future architectural work will require a
clear federation model.

---

# Questions Requiring Resolution

## FFM-01

Registry Family Definition

Determine:

```text
What qualifies as a Registry Family?

How are families created?

Who owns families?

How are families retired?
```

---

## FFM-02

Allowed Top-Level Families

Determine whether the federated registry
operates through a governed schema of
permitted top-level families.

Candidate examples include:

```text
Chorais

Lattice

Synaptic

Discovery

Future Systems
```

Determine:

```text
Who defines family types?

How family types evolve?

Whether arbitrary families are allowed.
```

---

## FFM-03

Family Advertisement

Determine:

```text
What a Registry Family advertises.

How family capability disclosure occurs.

How discovery interacts with advertisements.
```

---

## FFM-04

Federated Registry Responsibilities

Determine whether the federated registry owns:

```text
Discovery

Location

Reachability

Capability Advertisement

Lifecycle Information
```

or additional concerns.

---

## FFM-05

Registry Locality

Determine visibility rules for:

```text
Discovery

Candidate Selection

Scena Execution

Traversal

Placement
```

---

## FFM-06

Sub-Lattice Integration

Determine how nested lattices participate.

Examples:

```text
Lattice
    └─ Lattice A
         └─ Sub-Lattice X
```

Evaluate:

```text
Ownership Domains

Runtime Boundaries

Deployment Boundaries

Discovery Behaviour
```

---

## FFM-07

Flattening Behaviour

Determine whether:

```text
Federation maintains topology

while

Consumers receive flattened views
```

and at what layers flattening is allowed.

---

## FFM-08

Replication And Delegation

Determine appropriate models for:

```text
Replication

Caching

Delegation

Mirroring

Exchange
```

across registry families.

---

# Explicit Non-Scope

This concern does not define:

```text
Identifier Formats

URI Schemes

Addressability Rules

Canonical References
```

These belong to separate future work.

---

# Dependencies

Related concerns:

```text
F10-OQ1

F10-FC8

F11-FC12

F10-FC3
```

This concern supplements those concerns and
does not replace them.

---

# Trigger Conditions

Activate when:

```text
Federated Discovery

Registry Exchange

Cross-System Discovery

Service Mesh Federation

Registry Family Participation
```

become implementation-relevant.

---

# Potential Programme

```text
ECOS-F Part Two
```

---

# Expected Outcomes

Potential future outputs may include:

```text
Registry Family Model

Federated Registry Model

Registry Advertisement Model

Cross-Family Discovery Model

Registry Lifecycle Model
```

No architectural decisions are implied by
this concern.

---

# Security-Risk Register Cross-Reference (Executor Recording, 2026-12-24)

Added additively per ADDENDUM 01 — AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01 (ISSUED / BINDING / OPERATIVE). This note does not alter the concern document above, its status, or its constraint. No programme, tranche or scheduling is enacted by this note.

The ECOS-F:18 security-risk register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` identifies this concern as the destination for the following carried security risks, whose subject matter (registry family federation, registry lifecycle, distributed registry/Mesh behaviour) falls within this concern's scope:

- **LATTICE-F18-SEC-001** — TM4-08 Cross-node principal confusion (MEDIUM / CARRIED)
- **LATTICE-F18-SEC-002** — TM4-10 Partition-induced stale trust (MEDIUM / CARRIED)
- **LATTICE-F18-SEC-006** — Registry anti-entropy and reconciliation scheduling (DEFERRED)
- **LATTICE-F18-SEC-007** — Registry conflict-resolution expansion beyond deterministic quarantine (DEFERRED)

Any future scheduling or investigation of this concern through the normal programme process must carry the inherited security obligations recorded for these Risk IDs in the register, including required mitigation, positive/negative test obligations, residual-risk reassessment and closure evidence. Commission silence does not constitute risk acceptance or waiver.

---

# Constraint

This concern shall not be interpreted as:

```text
Architecture

ADR

Authority

Implementation Selection
```

until explicitly scheduled and investigated
through the normal programme process.
