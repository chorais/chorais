# REGISTRY-ARCHITECTURE — Programme Completion Model

> Authoritative programme record. Created by `programme-open` Phase 5/8 on
> 2026-11-25. The completion conditions below reproduce the Authority's
> REVISED COMPLETION MODEL verbatim (AD-REGISTRY-ARCHITECTURE-A1), which
> incorporates Amendments A1–A3 and supersedes the opening draft.

---

## 1. Programme Objective

Define the canonical registry architecture — the Model, Taxonomy, Contracts,
Relationships, Federation Rules, and Compliance Rules — independent of
language, runtime, platform, or implementation, such that many
implementations across many nodes can participate in one logical registry
surface. RegistryHub is the reference implementation, not the specification
(RA-P1). Specification precedes implementation (RA-P2).

## 2. Programme Outcomes

Twelve versioned specification artefacts across five tranches
(AD-REGISTRY-ARCHITECTURE-A1 TRANCHE ARTEFACTS):

| Tranche | Outputs | Acceptance focus |
|---|---|---|
| RA-CORE:1 | `registry-core-v1.md` · `registry-object-v1.md` · `registry-identity-v1.md` · `registry-architecture-corpus-review-v1.md` | Registry exists independent of any implementation |
| RA-TAX:2 | `registry-taxonomy-v1.md` · `registry-family-v1.md` · `registry-type-v1.md` | Registry families, types and allocation rules fully defined |
| RA-REL:3 | `registry-relationships-v1.md` | Relationship model stable and internally coherent |
| RA-API:4 | `registry-api-v1.md` | Implementation-neutral contract established |
| RA-FED:5 | `registry-federation-v1.md` · `registry-convergence-v1.md` · `registry-compliance-v1.md` | One Logical Registry Surface · Across Many Nodes · Across Many Implementations |

## 3. Programme Acceptance Criteria

High-level evidence requirements (Programme Determine evaluates these, not
implementation details):

- AC-1 — Capability demonstrated: the specification set exists as
  implementation-neutral architecture documents, each ratifiable through
  its tranche closure.
- AC-2 — Corpus integrated: prior registry analysis (SAC-1..SAC-5) is
  reused, re-evaluated, or explicitly dispositioned — never ignored without
  reason (Architecture Reuse Principle).
- AC-3 — Governance integrated: all tranche closures, reconciliations and
  ratifications recorded per the Fugue Governance Core.
- AC-4 — Readiness evaluated: successor programmes can assess whether
  Registry Architecture v1 is fit as an authoritative input (Amendment A4).

## 4. Completion Conditions

Status at programme opening: **UNSATISFIED** for all conditions.
Verbatim from the Authority's REVISED COMPLETION MODEL
(AD-REGISTRY-ARCHITECTURE-A1).

### CC-1 — Corpus Review Complete

```text
The architecture corpus review exists,
has been reviewed,
and has been accepted as the single
authoritative input set.
```

Status: UNSATISFIED

### CC-2 — Tranche Outputs Complete

```text
All tranche output artefacts have been
produced and ratified.

Required artefact count:

registry-core-v1
registry-object-v1
registry-identity-v1
registry-architecture-corpus-review-v1
registry-taxonomy-v1
registry-family-v1
registry-type-v1
registry-relationships-v1
registry-api-v1
registry-federation-v1
registry-convergence-v1
registry-compliance-v1
```

Status: UNSATISFIED

### CC-3 — Logical Registry Surface (Amendment A1)

```text
The specification defines:

Identity
Discovery
Query
Authority
Lineage
Federation
Convergence

sufficient to support:

One Registry Model
Many Implementations
One Logical Registry Surface
Across Many Nodes
```

Rationale (A1): `One Logical Registry Surface` is the governing
architectural objective.

Status: UNSATISFIED

### CC-4 — No Undispositioned Obligations

```text
No obligation attributable to
REGISTRY-ARCHITECTURE remains
undispositioned.
```

Status: UNSATISFIED

### CC-5 — Self-Contained Authority Record

```text
The programme may be reviewed,
understood,
and determined without requiring
historical reconstruction.
```

Status: UNSATISFIED

### CC-6 — Registry Families Defined (Amendment A2)

```text
Top-level families are:

Defined
Justified
Related
Ratified

and family-allocation rules exist.
```

Rationale (A2): Registry families are considered a first-class architecture
output. A2's definition additionally requires cross-family relationship
rules to exist; the revised CC-6 wording's "Related" subsumes this, and the
relationship rules belong to RA-REL:3's relationship model. Tranche
chartering for RA-TAX:2 and RA-REL:3 should carry both requirements.

Status: UNSATISFIED

### CC-7 — Compliance Model Exists (Amendment A3)

```text
An implementation-neutral compliance
model exists and can determine whether
an implementation conforms to
Registry Architecture v1.
```

Rationale (A3): The architecture must be independently implementable and
testable.

Status: UNSATISFIED

## 5. Completion Evaluation Notes

- CC-4 scope note (Amendment A6): FCQR concerns are not inherited debt and
  remain FCQR concerns; obligations "attributable to REGISTRY-ARCHITECTURE"
  are those this programme itself creates or accepts. See
  `programme-debt-register.md`.
- CC-1 and CC-2 are satisfied through tranche closure evidence (RA-CORE:1
  and each subsequent tranche respectively).
- CC-3, CC-6, CC-7 are specification-content conditions evaluated against
  the ratified artefact set at programme determination.

*End of completion model.*
