# REGISTRY-ARCHITECTURE — Programme Charter

> Authoritative programme record. Created by `programme-open` Phase 8 on
> 2026-11-25. Status: OPEN · INTER-TRANCHE.
> Authority basis: **AD-REGISTRY-ARCHITECTURE-OPEN-01** (APPROVED TO OPEN)
> as amended by **AD-REGISTRY-ARCHITECTURE-A1** (APPROVED · EFFECTUAL UPON
> ISSUE). Verbatim receipts:
> `programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md`,
> `programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md`.

---

## 1. Programme Identity

```text
Programme:      REGISTRY-ARCHITECTURE
State domain:   .fugue/state/REGISTRY-ARCHITECTURE/
History root:   .fugue/history/REGISTRY-ARCHITECTURE/
Type:           Architecture specification programme — no implementation
Opened:         2026-11-25
State:          OPEN · INTER-TRANCHE (no tranche opened)
Next authority event: RA-1 COMMISSION (per AD-REGISTRY-ARCHITECTURE-A1)
```

## 2. Guiding Statement

Recorded per AD-REGISTRY-ARCHITECTURE-A1 (PROGRAMME GUIDING STATEMENT).
This statement is the north star for every tranche that follows:

```text
REGISTRY-ARCHITECTURE defines:

The Registry

not

A Registry.

The programme's purpose is to
specify a registry architecture
capable of presenting a single
logical registry surface across
many implementations and
many nodes while preserving
authority, lineage, evidence,
discovery and federation.
```

## 3. Purpose

From AD-REGISTRY-ARCHITECTURE-OPEN-01 §3 — REGISTRY-ARCHITECTURE exists to:

```text
Recover

Extract

Formalise

Specify
```

the canonical registry architecture independent of language, runtime,
platform, or implementation. The programme shall define:

```text
The Model

The Taxonomy

The Contracts

The Relationships

The Federation Rules

The Compliance Rules
```

required for future registry implementations.

## 4. Mission

```text
To define the canonical registry
architecture shared by Chorais,
Lattice, Multi-Lattice, and future
registry implementations.
```

## 5. Success Definition — Governing Design Objective

Programme success shall not be defined as `One Registry Model · Many
Implementations` alone. Instead success is defined as:

```text
One Registry Model

Many Implementations

capable of being

One Logical Registry Surface

Composed of Many Implementations

Across Many Nodes
```

The Authority considers this the governing design objective of the
programme (AD-REGISTRY-ARCHITECTURE-OPEN-01 §5).

## 6. Architecture Principles

| ID | Principle |
|---|---|
| RA-P1 | RegistryHub is the reference implementation. RegistryHub is not the specification. |
| RA-P2 | Specification precedes implementation. |
| RA-P3 | Federation is a first-class architectural concern. |
| RA-P4 | The logical registry surface takes precedence over any single implementation. |
| RA-P5 | Implementation language is not architecture. |

## 7. Programme Structure — Tranche Topology

Tranche designators adopted per AD-REGISTRY-ARCHITECTURE-A1 (TRANCHE
DESIGNATORS) — architecture-centric identifiers, sequentially compatible;
they supersede the determination's generic `RA:1..RA:5` labels as the
recorded tranche identity (the underlying tranche scope and sequence is
unchanged).

| Tranche | Name | Outputs | Acceptance focus | Status |
|---|---|---|---|---|
| RA-CORE:1 | Registry Core | `registry-core-v1.md` · `registry-object-v1.md` · `registry-identity-v1.md` · `registry-architecture-corpus-review-v1.md` (A5) | Registry exists independent of any implementation | NOT OPENED |
| RA-TAX:2 | Registry Taxonomy | `registry-taxonomy-v1.md` · `registry-family-v1.md` · `registry-type-v1.md` | Registry families, types and allocation rules fully defined | NOT OPENED |
| RA-REL:3 | Registry Relationships | `registry-relationships-v1.md` | Relationship model stable and internally coherent | NOT OPENED |
| RA-API:4 | Registry APIs | `registry-api-v1.md` | Implementation-neutral contract established | NOT OPENED |
| RA-FED:5 | Registry Federation | `registry-federation-v1.md` · `registry-convergence-v1.md` · `registry-compliance-v1.md` | One Logical Registry Surface · Across Many Nodes · Across Many Implementations | NOT OPENED |

## 8. Explicit Non-Goals

This programme shall not:

```text
Implement a Go registry

Implement Lattice

Implement Multi-Lattice

Replace RegistryHub

Perform Runtime Migration
```

Implementation authority remains reserved to successor programmes.

## 9. Supporting Architecture Corpus (SAC)

The programme treats the following bodies of work as supporting
architecture sources (AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A). The purpose
is to extract, reconcile, validate, formalise, and where necessary extend
prior work — not to rediscover it.

| Corpus | Scope |
|---|---|
| SAC-1 | Historical Fugue records — ALPHA-DEMO, DEMO-ALIGNMENT, FCQR, ADR-GOV, prior RegistryHub discussions and registry-related reviews |
| SAC-2 | ADR corpus — registry structure, federation, authority, runtime topology, knowledge organisation, identity, lineage; catalogued as Still Valid / Superseded / Open / Requires Reassessment |
| SAC-3 | ECOS-F platform decisions — `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/` (primary supporting corpus) |
| SAC-4 | Lattice foundation analysis — registry, fabric, federation, convergence, topology, node relationship discussions from ECOS-F, Lattice Foundations, RegistryHub Expansion, Multi-Lattice exploration |
| SAC-5 | Registry design corpus — prior conclusions on Registry Hub, Families, Taxonomies, Relationships, Authority, Discovery, Federation, Fabric; classified Accepted / Modified / Rejected / Deferred |

**Architecture Reuse Principle:**

```text
Prior analysis shall be
reused wherever valid.

Prior conclusions shall be
re-evaluated where necessary.

Prior work shall not be
ignored without reason.
```

**RA-CORE:1 required deliverable:** `registry-architecture-corpus-review-v1.md`
(A5 designator; determination §9A names it `registry-architecture-corpus-review.md`)
containing Historical Sources Reviewed · Key Conclusions Recovered ·
Applicable Decisions · Outdated Decisions · Architecture Inputs Accepted —
establishing a single authoritative input set for the remainder of the
programme. Success condition: no second historical deep-dive unless new
evidence materially contradicts the recovered corpus.

## 10. Constraints and Standing Inheritance

Recorded in full in `programme-debt-register.md`. Summary:

- The B1–B9 standing-constraint family remains in force (FCQR Stream E
  §B-1..9; underlying register `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md`
  §B). Most directly binding here: B7 (protected areas — `docs/adr/`,
  `docs/design/`, `docs/architecture/` approval-gated) and B9 (additive
  baseline discipline). Applicability of any item to specific tranche work
  is determined at tranche open.
- No inherited debt: FCQR concerns are not inherited debt (Amendment A6).
- Programme principles RA-P1..P5 and the §8 non-goals bind all tranche work.

## 11. Successor Expectations

Per Amendment A4 (superseding determination §9's "may enable"):

```text
The outputs of this programme
are expected to become
authoritative inputs to:

ECOS-F

Registry Fabric

Lattice Runtime

Multi-Lattice

Future Registry Implementations
```

Commissioning any successor remains a separate authority act. Implementation
authority remains reserved to successor programmes (determination §8).

## 12. Amendment Provenance

| Amendment | Subject | Applied to |
|---|---|---|
| A1 | Logical Registry Surface completion condition (new CC-3) | `programme-completion-model.md` |
| A2 | Registry Families completion condition (CC-6) | `programme-completion-model.md` |
| A3 | Compliance completion condition (CC-7) | `programme-completion-model.md` |
| A4 | Successor expectations wording | §11; `programme-map.md`; `programme-open-report.md` |
| A5 | RA-CORE:1 deliverable expansion (`registry-architecture-corpus-review-v1.md`) | §7; `programme-map.md`; `tranche-map.md` |
| A6 | Debt register clarification (FCQR concerns not inherited) | `programme-debt-register.md` |
| (A1 message) | Tranche designators RA-CORE:1..RA-FED:5 | §7; `programme-map.md`; `tranche-map.md` |
| (A1 message) | Programme guiding statement | §2 |

The A1 disposition's REVISED COMPLETION MODEL is the authoritative
completion-condition text (reproduced verbatim in
`programme-completion-model.md`).

*End of charter.*
