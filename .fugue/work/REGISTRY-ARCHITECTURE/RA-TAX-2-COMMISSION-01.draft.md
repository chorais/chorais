# DRAFT — NOT EFFECTUAL — FOR AUTHORITY ISSUE

```text
Artefact:   RA-TAX-2-COMMISSION-01.draft.md
Status:     DRAFT — awaiting Authority issue. This document creates
            nothing, opens nothing, and grants no authority. It becomes
            effectual only when issued by the Authority as
            RA-TAX-2-COMMISSION-01 and filed verbatim in
            .fugue/history/REGISTRY-ARCHITECTURE/programme-history/.
Basis:      AD-RA-CORE-1-REVIEW-01 §10 ("directs preparation of
            RA-TAX-2-COMMISSION-01"); SUCCESSOR_TRANCHE_CHARTER.md
            (DRAFT / NOT APPROVED — evidence-derived); programme-charter.md
            §7 RA-TAX:2; tranche-map.md; programme-completion-model.md CC-6.
```

---

# AUTHORITY COMMISSION (DRAFT FOR ISSUE)
## RA-TAX-2-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-TAX:2

**Title:** Registry Taxonomy

**Authority Basis:**
- AD-REGISTRY-ARCHITECTURE-OPEN-01
- AD-REGISTRY-ARCHITECTURE-A1 (CC-6)
- AD-RA-CORE-1-REVIEW-01 (§8 READY TO CHARTER; §10 commission direction)
- RA-1-COMMISSION-01 (programme tranche sequence)
- DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1 (closed)
- RA-CORE:1 ratified outputs (TIER-1 provenance)

**Status:** [FOR AUTHORITY TO ASSIGN — APPROVED TO OPEN / amendments / rejection]

---

# 1. Purpose

The Authority commissions:

```text
RA-TAX:2
Registry Taxonomy
```

the second tranche of REGISTRY-ARCHITECTURE.

The purpose of this tranche is to define the registry taxonomy —
families, types, and their allocation rules — as the second layer of the
canonical Registry Architecture, implementation-neutral, such that any
conforming implementation can organise registry objects into families and
types without implementation-specific behaviour.

# 2. Mission

RA-TAX:2 shall answer:

```text
What is a Registry Family?
What is a Registry Type?
How do families and types relate?
Which families exist at the top level,
and why?
How are objects allocated to families?
How do families keep meaning
and authority local?
```

# 3. Authority Questions and Acceptance Framework

## Q-A1

Top-level registry families are defined, justified, and ratified; family
allocation rules exist; cross-family relationship rules exist (CC-6).

## Q-A2

Family and type are defined independently of any implementation,
language, storage, or runtime; the current RegistryHub organisation is not
treated as normative (ACX-2 — Type must not be assumed to be the
highest-level classification without analysis).

## Q-A3

The taxonomy is consistent with the ratified Registry Core: registry-core-v1
C-1..C-6 (the surface it classifies), registry-object-v1 RP/OP/Implementation
separation (category vocabularies are Implementation-class raw material),
and registry-identity-v1 I-1..I-11 (family/type identifiers respect the
identity model and lineage-only continuity).

## Q-A4

Family dual sense is resolved (G-10); family advertisement class is
determined (G-8); cross-family reference semantics are defined (G-7);
category vocabulary and naming divergences are reconciled (T-7/T-10).

## Q-A5

The taxonomy does not foreclose federation or convergence (reserved to
RA-FED:5) and does not design APIs (reserved to RA-API:4).

# 4. Scope

The tranche shall:

```text
Define the family model
Define the type model
Define family-allocation rules
Define cross-family relationship rules
Resolve G-7, G-8, G-10
Reconcile T-7 / T-10 vocabularies
Resolve the taxonomy side of T-8
```

# 5. Non-Goals

RA-TAX:2 shall not:

```text
Develop Go code
Modify RegistryHub
Implement Lattice
Define federation or convergence (RA-FED:5)
Design APIs (RA-API:4)
Define relationship semantics beyond allocation rules (RA-REL:3)
Design identity issuance or retirement
Design the provenance durability mechanism (T-4)
Repair or reconcile ADR status drift (FCQR / GOV-DEBT-1)
```

# 6. Governing Inputs (TIER-1)

```text
Authoritative Input Set v1 (R-7):
  registry-architecture-corpus-review-v1.md

Ratified Registry Core (bind; never re-derive):
  registry-core-v1.md        C-1..C-6
  registry-object-v1.md      RP-1..6 / OP-1..6 / Implementation classes
  registry-identity-v1.md    I-1..I-11

Recovered decisions:
  RD-8 — families keep meaning and authority local

Authority context (non-authoritative):
  ACX-2 — families first-class; type not assumed highest classification

Governing principles:
  RA-P1..RA-P5; WF-6..WF-8; AF-1..AF-4
```

# 7. Deliverables

## D-1

```text
registry-taxonomy-v1.md
```

## D-2

```text
registry-family-v1.md
```

## D-3

```text
registry-type-v1.md
```

# 8. Acceptance Criteria

## AC-1

Families are defined, justified, related, and ratified; family-allocation
rules exist (CC-6 SATISFIED at tranche level).

## AC-2

Types are defined and their relation to families is explicit (ACX-2
honoured — no implementation-shaped assumption survives unspecified).

## AC-3

G-7, G-8, G-10 are resolved; T-7/T-10 vocabularies are reconciled into the
ratified taxonomy.

## AC-4

The taxonomy is implementation-neutral and consistent with the ratified
Registry Core (Q-A3).

## AC-5

Outputs are sufficient to enable RA-REL:3 chartering without additional
historical recovery (Recover Once, Reuse Many Times — R-7).

# 9. Expected Successor

Successful completion is expected to commission:

```text
RA-REL:3
Registry Relationships
```

# 10. Explicit Non-Goals (programme level)

This programme shall not (charter §8): implement a Go registry; implement
Lattice; implement Multi-Lattice; replace RegistryHub; perform runtime
migration. Implementation authority remains reserved to successor
programmes.

# 11. Standing Constraints

B1–B9 in force, none lifted by this commission (B1 — no implementation;
B7 — protected areas approval-gated; B9 — additive baseline discipline).
FCQR concerns are not inherited debt (A6/R-4).

---

**TRANCHE STATUS:** [FOR AUTHORITY TO ASSIGN]

**NEXT AUTHORITY EVENT (if approved):** RA-TAX:2 opening transition
(fugue-tranche-open — Phase 1..8, DECOR activation, opening interview)

---
END OF DRAFT COMMISSION
```
