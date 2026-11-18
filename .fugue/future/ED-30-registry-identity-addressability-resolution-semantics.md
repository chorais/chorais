# ED-30 — Registry Identity, Addressability And Resolution Semantics

## Registered Future Concern

---

# Document Metadata

| Field | Value |
|---------|---------|
| Concern ID | ED-30 |
| Concern Name | Registry Identity, Addressability And Resolution Semantics |
| Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Programme Classification | ECOS-F Part Two |
| Origin | Registry Identity, Addressability And Resolution Semantics Pre-Future Concern Analysis; subsequent Platform Shared Understanding work on Registry Families, Registry Federation, RegistryHub Evolution, Lattice Registry Participation, Sub-Lattice Ownership and Cross-System Discovery |
| Registered By | ECOS-F Architecture Authority — Future Concern registration request, 2026-11-16 |
| Content Provenance | **Concern document below is Authority-verbatim** (issued with the registration request). The metadata table and cross-reference note are executor recording apparatus |
| Source Analyses | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/registry-identity-addressability-pre-concern-analysis-2026-11.md` |
| Placement Note | Held alongside the ED register (`future-concern-register.md`) as a programme-level concern document, following the ED-29 placement precedent. It is not an ED evidence-disposition record in the source-finding lineage sense and does not fully adopt that register's record contract; the register entry records it under the next available ED number (ED-30) per the Authority's direction |
| Cross-References | **ED-29** — `.fugue/future/ED-29-registry-family-federation-model.md`; F10-OQ1 and F10-FC8 — Future Concerns Register, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md`; F11-FC12 — Future Concerns Register, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md`. **This concern supplements ED-29 and does not supersede it.** It likewise supplements F10-OQ1, F10-FC8 and F11-FC12 without replacing them |
| Record Date | 2026-11-16 |

# Recording Note

No programme or tranche is opened by this record. This is a recorded
concern only: not a programme, not a tranche, not scheduled work. Per
the concern's own terms, it is not architecture, ADR, authority,
implementation selection or technology selection until formally
scheduled and investigated through normal programme processes.

---

# Concern Document (Authority-Verbatim)

# ECOS Ecosystem Development

# ED-30

## Registry Identity, Addressability And Resolution Semantics

### Status

```text
Future Concern

Unresolved

Not Scheduled
```

---

# Origin

Raised following completion of:

```text
Registry Identity, Addressability And Resolution
Semantics Pre-Future Concern Analysis
```

and subsequent Platform Shared Understanding work
covering:

```text
Registry Families

Registry Federation

RegistryHub Evolution

Lattice Registry Participation

Sub-Lattice Ownership

Cross-System Discovery
```

This concern is distinct from:

```text
ED-29
Registry Family Federation Model
```

and concerns:

```text
Identity

Addressability

Resolution

Reference Semantics
```

rather than federation itself.

---

# Concern Summary

Current platform doctrine contains
independent positions covering:

```text
Identity

Discovery

Location

References
```

however no authoritative position currently exists
for the boundary between:

```text
Identifier

Locator

Discovery Expression
```

as concepts.

The emergence of:

```text
Registry Families

Federated Discovery

Cross-System Registries

Cross-Family References
```

has exposed unresolved concern space regarding
identity ownership, addressability and resolution.

---

# Current Observation

Analysis indicates that:

```text
Identifier
```

and:

```text
Locator
```

and:

```text
Discovery Expression
```

are distinct concepts already implied by
existing doctrine.

Current examples encountered include:

```text
persona://planner

chorais://persona/planner

lattice://a/perspective/finance

lattice://a/x/perspective/finance

lattice://a/*/perspective/finance
```

No agreed interpretation currently exists.

---

# Problem Statement

The platform currently lacks a stable position
regarding:

```text
What uniquely identifies something.

What locates something.

What searches for something.
```

This ambiguity becomes increasingly important
as registry federation evolves.

---

# Current Architectural Tension

The following questions remain unresolved:

```text
Is persona://planner an identifier?

Is persona://planner a query?

Is persona://planner context-sensitive?
```

Likewise:

```text
Does ownership form part of identity?

Does hierarchy form part of identity?

Does topology form part of identity?

Can identifiers survive ownership reorganisation?
```

---

# Investigation Areas

## RIA-01

Identifier Definition

Determine what constitutes:

```text
Canonical Identity
```

within registry systems.

Examples:

```text
Persona

Perspective

Lens

Provider

Collection

Contract
```

---

## RIA-02

Identifier vs Locator

Determine the separation between:

```text
Identity

Location
```

and whether identity may exist independently
of physical, runtime or ownership location.

---

## RIA-03

Identifier vs Discovery

Determine whether expressions such as:

```text
persona://planner

lattice://a/*/perspective/finance
```

represent:

```text
Identity

Discovery

Traversal

Search
```

or a combination thereof.

---

## RIA-04

Taxonomy Ownership

Determine whether registry taxonomies are:

```text
Family-Owned

Shared

Delegated

Federated
```

Examples:

```text
Persona

Perspective

Lens

Interpolator

Provider
```

---

## RIA-05

Ownership-Aware Addressing

Determine how ownership influences addresses.

Examples:

```text
chorais://persona/planner

lattice://a/perspective/finance

lattice://a/x/perspective/finance
```

without defining final standards.

---

## RIA-06

Nested Ownership

Determine implications of:

```text
Sub-Lattices

Nested Ownership Domains

Hierarchical Registries
```

on address structure and identity stability.

---

## RIA-07

Cross-Family References

Determine semantics when artefacts reference
objects owned by different Registry Families.

Examples:

```text
Persona -> Perspective

Perspective -> Collection

Lens -> Persona
```

---

## RIA-08

Resolution Responsibility

Determine where resolution belongs.

Examples:

```text
Registry Family

Federated Registry

Discovery Layer

Registry Entrypoint

Candidate Selection
```

---

## RIA-09

Contextual Resolution

Determine whether identifiers may resolve:

```text
Locally

Mesh-Wide

Federated

Contextually
```

without explicit ownership information.

---

## RIA-10

Identity Stability

Determine behaviour under:

```text
Family Renaming

Ownership Migration

Hierarchy Reorganisation

Registry Evolution

Sub-Lattice Reorganisation
```

---

# Key Questions

## KQ-01

What is an identifier?

---

## KQ-02

What is a locator?

---

## KQ-03

What is a discovery expression?

---

## KQ-04

How should those concepts interact?

---

## KQ-05

Can ownership participate in identity
without coupling identity to topology?

---

# Architectural Boundaries

This concern shall respect:

```text
ADR-0140

ADR-0142

ADR-0143

ADR-0144

ADR-0119

ADR-0126
```

and shall not reopen settled doctrine.

---

# Explicit Non-Scope

This concern does not define:

```text
URI Formats

URI Schemes

Address Specifications

Technology Standards

Database Schemas

Networking Protocols
```

The concern exists to determine
architectural principles only.

---

# Relationships

This concern supplements:

```text
ED-29

F10-OQ1

F10-FC8

F11-FC12
```

and does not replace or supersede them.

---

# Trigger Conditions

Activate when:

```text
Registry Federation

Cross-Family References

Registry Exchange

Mesh Discovery

Identity Resolution
```

become implementation-relevant.

---

# Potential Programme

```text
ECOS-F Part Two
```

---

# Expected Outcomes

Potential future outputs include:

```text
Registry Identity Model

Registry Addressability Model

Resolution Semantics Model

Cross-Family Reference Model

Identity Stability Model
```

No architectural decision is implied by
this concern.

---

# Constraint

This concern shall not be interpreted as:

```text
Architecture

Authority

ADR

Implementation Selection

Technology Selection
```

until formally scheduled and investigated
through normal programme processes.
