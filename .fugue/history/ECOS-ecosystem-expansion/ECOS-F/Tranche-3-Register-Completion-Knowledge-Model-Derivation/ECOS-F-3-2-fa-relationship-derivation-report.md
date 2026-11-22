# ECOS-F:3:2
# D-1 — FA Relationship Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:2
F-A Knowledge Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for:

```text
FA-RELATIONSHIP        (CCR-STAGE-1)
FA-RELATIONSHIP-AGGREGATE
                       (CCR-STAGE-2)
```

Register location:

```text
lattice/contracts/families/fa-knowledge.yaml
```

---

# FA-RELATIONSHIP (CCR-STAGE-1)

## Owning Record

```text
ADR-0118 — Relationship Model
chorais/docs/adr/ADR-0118-relationship-model.md
```

Owning table: **D-8 responsibility table** (16 responsibilities, L556-573).
D-8 closes: "No implementation representation is ratified. Field-level
storage and serialisation belong to CAND-0121." The derivation transcribes
responsibilities as contract fields; it ratifies no storage representation.

## Derived Field Surface (16 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | ADR-0118 D-8 (Id) | Identifier; IR-1. |
| 2 | Type | ADR-0118 D-8 (Type) | VocabularyReference, reference-carrying; values resolve to CAND-0120; Registry Owns Meaning (ADR-0119). |
| 3 | Participants | ADR-0118 D-8 (Participants, Determination 2); D-1 L94-96 | RecordReferenceSet, two-or-more; typed [FA-ASSERTION, FA-ENGRAM] — participants connect Assertion↔Assertion, Assertion↔Engram, Engram↔Engram; openness to further fabric structures (F:5.8) recorded, not enumerated. |
| 4 | Relationship Acceptance State | ADR-0118 D-8 acceptance ladder (L500-512) | LadderPosition, value-carrying; enum [Proposed, Supposed, Accepted, Evidenced, Authorised, Incontrovertible] — authored-semantics grade, refinable by CAND-0126; base rung Proposed has no Fact Status analogue; explicit boundary table vs Fact Status (owner Synaptic) transcribed as notes. |
| 5 | Confidence | ADR-0118 D-8 (Confidence); D-4 | ConfidenceValue; D-4 — Confidence never alters Fact Status. |
| 6 | Strength | ADR-0118 D-8 (Strength); D-5 | Magnitude; D-5 — Strength is structural, separate from epistemic Confidence (authored-semantics; refinement CAND-0126). |
| 7 | Evidence | ADR-0118 D-8 (Evidence); D-10 Evidence L664-671 | RecordReferenceSet, zero-or-more, may-be-empty; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM] — supporting Assertions, Relationships or Engrams. |
| 8 | Provenance | ADR-0118 D-8 (Provenance); D-10 L648-655 | StructuredRecord; D-10 vocabularies recorded-not-enumerated — Origin class (Content Derived · Understanding Derived · Synaptic Derived · User Created); Classification actor (Human Classified · AI Classified); record structure/serialisation successor concerns (CAND-0121). |
| 9 | Authority | ADR-0118 D-8 (Authority) | StructuredRecord; System / Governance / User / External Authority; Synaptic recorded, Governance accepted-by; authored-semantics, refinement CAND-0126. |
| 10 | Behaviour | ADR-0118 D-8 (Behaviour); Follow-On L848-854 | StructuredRecord; NOT enumerated — Static / Governed / Adaptive / Experiential is a working model distinct from ADR-0117 profiles; alignment owned by CAND-0126; never value-carried. |
| 11 | Lifecycle | ADR-0118 D-8 lifecycle stages (L446-452) | ClosedEnumValue, value-carrying; enum [Proposed, Accepted, Evolving, Decay, Retirement]; full stage model (Proposed (Candidate) → Accepted (Active) → Evolving (Strengthen/Weaken/Re-Evaluation) → Decay → Retirement (Superseded/Archived/Expired); Merge/Split/Supersede at any active stage) recorded in value_rule. |
| 12 | Classification | ADR-0118 D-8 (Classification); ECOS-F:3 §10 | ClosedEnumValue, value-carrying; enum [Automatic, Human Reviewed, Governed, Ratified]. |
| 13 | Perspective Context | ADR-0118 D-8 (Perspective Context); F3-D8 | RecordReferenceSet, zero-or-more; typed [FA-PERSPECTIVE]; contributed-never-owned. |
| 14 | Derived From | ADR-0118 D-9 L611-615 | RecordReferenceSet; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM] — Assertions, Relationships or Engrams. |
| 15 | Contradictions | ADR-0118 D-8 (Contradictions); D-6 | RecordReferenceSet; typed [FA-RELATIONSHIP] — contradiction recorded as typed relationships. |
| 16 | Metadata | ADR-0118 D-8 (Metadata); ADR-0140 D-2 Metadata rule | Metadata; operational and carrying only, never semantic. |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | References never embed — Participants, Evidence, Perspective Context, Derived From and Contradictions carry references only | ADR-0118 D-2 (referenced-never-embedded); IR-3 |
| INV-2 | No Fact Status on relationships — Relationship Acceptance State is distinct from Fact Status | ADR-0118 D-8 boundary table; D-4 |
| INV-3 | Single canonical identity | IR-1 |
| INV-4 | Lifecycle independence | ADR-0118 D-3 |

## Newly-Surfaced Reference Dependency (Recorded, Not Amended)

The ECOS-F:3:1 intra-F-A dependency map (D-3 of ECOS-F:3:1) recorded
derivation-ordering edges D1-D4 and the framework edge D12. Execution
surfaced an additional **reference-typed** dependency not present in that
map:

```text
FA-RELATIONSHIP → FA-PERSPECTIVE
    via Perspective Context field
    evidence: ADR-0118 D-8 (Perspective Context row);
              ADR-0120 D-2; ADR-0121 D-5 pos 1
```

This is a field-reference edge, not a derivation-ordering edge
(FA-PERSPECTIVE was derivable without FA-RELATIONSHIP and vice versa), which
is why it did not appear in the 3:1 ordering map. Per governance discipline,
the ECOS-F:3:1 dependency-map artefact is NOT amended; this report records
the edge explicitly. The same class of edge also appears in:

```text
FA-ENGRAM → FA-PERSPECTIVE, FA-UNDERSTANDING-EVENT
    (Perspective Identity; Understanding Event)
FA-UNDERSTANDING-EVENT → FA-PERSPECTIVE, FA-ENGRAM
    (Driving Perspective; Output Engram; Candidate Outputs)
```

recorded in D-2 of this work unit.

## FA-RELATIONSHIP-AGGREGATE (CCR-STAGE-2)

## Owning Record

```text
ADR-0139 — Derived Operational Records
D-3 responsibility table (L465-546), six responsibilities
"ratified at architectural grade"
Bound by ADR-0120 D-7/D-8 derived-record and reference discipline
```

## Derived Field Surface (6 fields, ADR-0139 D-3 names verbatim)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Aggregate Identity | ADR-0139 D-3 (Aggregate Identity); D-1 L332-403 | Identifier; operational identity, derived-from/bound-to linked artefact identity, no semantic authority; ASSERT-01-REL naming is operational convention, not semantic rule (D-1). |
| 2 | Linked Artefact Reference | ADR-0139 D-3 (Linked Artefact Reference); ADR-0120 D-8.2 | RecordReference, exactly-one, untyped — participant classes per ADR-0118 D-1 (Assertions and Engrams) recorded, not enumerated as a closed set. |
| 3 | Outgoing Relationship References | ADR-0139 D-3 | RecordReferenceSet, typed [FA-RELATIONSHIP]; references never embedded; direction explicit and distinguished. |
| 4 | Incoming Relationship References | ADR-0139 D-3 | RecordReferenceSet, typed [FA-RELATIONSHIP]; direction explicit and distinguished from outgoing. |
| 5 | Aggregate Metadata | ADR-0139 D-3 (Aggregate Metadata); ADR-0119 D-7 via ADR-0120 D-8.5 | Metadata; estate-local operational only — caching hints, rebuild bookkeeping, counters; never semantic. |
| 6 | Last Rebuilt | ADR-0139 D-3; ADR-0120 D-7.3 | TemporalInstant; staleness marker, mandatory where persisted. |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | References never embedded (AR-5 prohibition) | ADR-0139 D-3 / ADR-0120 |
| INV-2 | No completeness claim | ADR-0139 D-3 |
| INV-3 | Metadata inert | ADR-0139 D-3; ADR-0120 D-7.5, D-9.5 |
| INV-4 | Derived material — discardable, reconstructable, never knowledge/canonical/authoritative | ADR-0139 D-1 |

## Classification Grade Recording

FA-RELATIONSHIP: `grade: full` — basis cites ADR-0118 D-8
authored-semantics ratification of the 16-row responsibility table.

FA-RELATIONSHIP-AGGREGATE: retains `grade: retained-operational` — basis
updated from "staged at class level" to cite ADR-0139 D-3 architectural
grade with D2-4 derived-class character preserved.

## No Synthetic Derivation

No field was introduced without an owning-record locator. The only
non-enumerated value surfaces (Type, Provenance, Authority, Behaviour) are
recorded as reference-carrying or StructuredRecord with their owning
refinement records named (CAND-0120, CAND-0121, CAND-0126) — no value set
was fabricated.

## End Of D-1
