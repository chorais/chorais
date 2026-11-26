# REGISTRY-ARCHITECTURE — Programme Map

> Authoritative programme record. Created by `programme-open` Phase 8 on
> 2026-11-25.

---

## Programme

```text
REGISTRY-ARCHITECTURE
```

## Status

```text
OPEN · INTER-TRANCHE
```

No tranche is opened. The next constitutional decision is reserved to the
programme authority: **RA-1 COMMISSION** (per AD-REGISTRY-ARCHITECTURE-A1).

## Identity and Topology

```text
Type:              Architecture specification programme — no implementation
Opened:            2026-11-25
State domain:      .fugue/state/REGISTRY-ARCHITECTURE/
History root:      .fugue/history/REGISTRY-ARCHITECTURE/
Guiding statement: The Registry — not A Registry (charter §2)
```

## Authority Acts

| Act | Date | Effect |
|---|---|---|
| AD-REGISTRY-ARCHITECTURE-OPEN-01 | 2026-11-25 | Programme OPEN (APPROVED TO OPEN) — verbatim: `programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md` |
| AD-REGISTRY-ARCHITECTURE-A1 | 2026-11-25 | Opening amendments A1–A6 approved (EFFECTUAL UPON ISSUE); tranche designators, tranche artefacts, revised completion model, guiding statement — verbatim: `programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md` |

## Expected Tranches

| Tranche | Name | Outputs | Acceptance focus | Status |
|---|---|---|---|---|
| RA-CORE:1 | Registry Core | `registry-core-v1.md` · `registry-object-v1.md` · `registry-identity-v1.md` · `registry-architecture-corpus-review-v1.md` | Registry exists independent of any implementation | NOT OPENED |
| RA-TAX:2 | Registry Taxonomy | `registry-taxonomy-v1.md` · `registry-family-v1.md` · `registry-type-v1.md` | Registry families, types and allocation rules fully defined | NOT OPENED |
| RA-REL:3 | Registry Relationships | `registry-relationships-v1.md` | Relationship model stable and internally coherent | NOT OPENED |
| RA-API:4 | Registry APIs | `registry-api-v1.md` | Implementation-neutral contract established | NOT OPENED |
| RA-FED:5 | Registry Federation | `registry-federation-v1.md` · `registry-convergence-v1.md` · `registry-compliance-v1.md` | One Logical Registry Surface · Across Many Nodes · Across Many Implementations | NOT OPENED |

Designators supersede the determination's generic `RA:1..RA:5` labels;
sequence and scope unchanged (AD-REGISTRY-ARCHITECTURE-A1, TRANCHE
DESIGNATORS).

## Governing Design Objective

```text
One Registry Model

Many Implementations

capable of being

One Logical Registry Surface

Composed of Many Implementations

Across Many Nodes
```

## Architecture Principles

RA-P1..RA-P5 — see `programme-charter.md` §6.

## Explicit Non-Goals

```text
Implement a Go registry

Implement Lattice

Implement Multi-Lattice

Replace RegistryHub

Perform Runtime Migration
```

Implementation authority remains reserved to successor programmes.

## Successor Posture

Per Amendment A4: the outputs of this programme are expected to become
authoritative inputs to:

```text
ECOS-F

Registry Fabric

Lattice Runtime

Multi-Lattice

Future Registry Implementations
```

Commissioning any successor remains a separate authority act.

## Related Records

- `programme-charter.md` — purpose, principles, corpus, constraints
- `programme-completion-model.md` — CC-1..CC-7 (REVISED COMPLETION MODEL)
- `programme-debt-register.md` — A6 clarification; adjacent items; B-family
- `.fugue/state/REGISTRY-ARCHITECTURE/tranche-map.md` — operational topology
- `.fugue/state/REGISTRY-ARCHITECTURE/programme-open-report.md` — open report
- `.fugue/state/REGISTRY-ARCHITECTURE/programme-inputs.md` — discovery inputs

*End of programme map.*
