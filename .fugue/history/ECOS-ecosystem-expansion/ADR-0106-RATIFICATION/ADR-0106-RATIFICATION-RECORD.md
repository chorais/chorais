# ADR-0106 Ratification Record
# Chord Query Surfaces & Collection Semantics

**Record status:** COMPLETED — ratification enacted
**Prepared:** 2026-10-28
**Enacted:** 2026-10-28 by AD-ADR-0106-RATIFICATION-01 (figurativelycthulhu, Technical Lead; Status: ENACTED)
**Commission:** ADR-0106 Ratification Package Commission
**Precedent:** ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105 ratification records

This record was prepared as determination text only and has since been ENACTED.
Authority disposition AD-ADR-0106-RATIFICATION-01 was filed 2026-10-28 with
Status: ENACTED. ADR-0106 is ratified effective 2026-10-28.

---

# 1. Identification

| Field | Value |
|---|---|
| ADR Number | ADR-0106 |
| ADR Title | Chord Query Surfaces & Collection Semantics |
| Authority | figurativelycthulhu (Tech Lead) |
| Prepared Date | 2026-10-28 |
| Ratification Date | 2026-10-28 (ENACTED: AD-ADR-0106-RATIFICATION-01) |
| Status Change | Draft → Ratified (performed under AD-ADR-0106-RATIFICATION-01 §15) |
| ADR File | docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md |
| ADR Status At Preparation | Draft (1,542 lines post-amendment; uncommitted working tree) |

At time of preparation (ADR-0106 is now Ratified):

- ADR-0106 Status: Draft at preparation (single occurrence, §header L4) → Ratified at enactment
- Not ratified
- Not approved
- Not implementation authority
- Depends On (§header L7): ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105
- Blocks (§header L8): Plugin Architecture Open Questions Review — recorded as intentional (§1 Blocks-field note, L18); the blocked artefact is a programme review activity, not a successor ADR

---

# 2. Inputs Considered

## Commission Record

ADR-0106 Commission Record — final planned ADR of the Plugin Architecture Programme.

## Commission Acceptance Record

ADR-0106-DRAFTING/00-COMMISSION-ACCEPTANCE-RECORD.md
— commission ACCEPTED 2026-10-27 following AD-ADR-0105-RATIFICATION-01 (commit 3d33833). Verified: no 0106 draft existed at acceptance, no numbering collision, baseline intact.

## Topic 6 Shared Understanding

CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md
— including All()/AllInOrder() traversal models (SU §7), runtime-first posture (SU §11), A/B/C classification (SU §13), and SU OQ-1…OQ-5 (SU §16), all dispositioned in ADR-0106 §22A.

## Draft Review

ADR-0106-DRAFTING/ADR-0106-DRAFT-REVIEW.md
Verdict: PASS WITH AMENDMENTS
(5 ratification-material amendments A-1…A-5; 5 clarification amendments A-6…A-10)

## Amendment Review

ADR-0106-DRAFTING/ADR-0106-AMENDMENT-REVIEW.md
Verdict: PASS
All 10 amendments applied. Zero missing. Zero partial applications.
Zero contradictions. All boundaries confirmed preserved.

## Programme Record

PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md

## Evidence Inputs

- D1 Executive Summary
- D2 Topic 6 Review (and Part II)
- D3 Blast Radius Matrix
- D4 Chord Impact Matrix
- D5 ADR Recommendation Matrix
- D6 Implementation Sequence Proposal
- D7 Readiness Assessment

## Ratified Dependencies

Predecessor ratification records and authority acts:

- AD-ADR-0101-RATIFICATION-01 (ADR-0101 Ratified)
- AD-ADR-0102-RATIFICATION-01 (ADR-0102 Ratified)
- AD-ADR-0103-RATIFICATION-01 (ADR-0103 Ratified)
- AD-ADR-0104-RATIFICATION-01 (ADR-0104 Ratified)
- AD-ADR-0105-RATIFICATION-01 (ADR-0105 Ratified, commit 3d33833)

## Ratified Baseline Consumed

Per ADR-0106 §19B estate relationships (Observed):

- ADR-0005, ADR-0006, ADR-0007 — Consumed
- ADR-0010, ADR-0011, ADR-0012, ADR-0013 — Consumed
- ADR-0018 — Consumed
- ADR-0019 — Clarified (by ADR-0105)
- ADR-0020, ADR-0021, ADR-0022 — Consumed
- ADR-0048 — Clarified (by ADR-0105)
- ADR-0054 — Consumed

Plugin Architecture ratified baseline:

- ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100
- ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105

---

# 3. Ratification Basis

## Language Ownership

ADR-0106 establishes Language as first-class architecture: expression,
query surfaces, grammar, operators and collection semantics are owned by
ADR-0106 while every architectural concept queried through them remains
owned by its governing ADR (NR-1; §4 ownership set; §11A; §14.4). The
addenda are informational and subordinate to the body (§24).

## Meaning ≠ Expression

The central boundary is established and verified: collections and queries
create no architectural objects; collections are expressive views over
existing concepts; membership semantics govern expression, not existence
(§13.2, amended per A-9). Filtering expressions express ADR-0099 Filtering
without creating a second Filtering concept; Filtering ownership remains
ADR-0103, expression ownership remains ADR-0106 (§14.4, per A-5).

## Query Surfaces

Query surfaces are owned by ADR-0106 as expression mechanisms over
predecessor-owned concepts: Identity (§15, ADR-0101), Capabilities/Traits
(§11A.1, ADR-0102), Resources (§11A.2, ADR-0103), trust/governance/
provenance (§12, ADR-0105). Discovery mechanisms are NOT owned — ADR-0099
Discovery includes query surfaces, but ADR-0106 owns expression only (§14.4).

## Collection Semantics

Collections are first-class architectural concepts (NR-2) with
implementation-independent semantics (NR-3). Collection semantics cover
membership (§13.2), projection (§13.3), traversal (§8) and aggregation (§9).
Aggregation SHALL NOT alter collection membership (§9, L245). Collection is
not Candidate Set (§7.3); collection semantics do not redefine ADR-0104
ownership.

## Grammar Ownership

Grammar ownership is accepted from ADR-0102 BC-4 and ADR-0103 §16 routing
(§11A, per A-6). ADR-0106 owns the grammar architecture (ADDENDUM-A
ownership register) but ratifies no concrete Chord syntax or grammar
extensions (§6A, per A-4). Canonical grammar remains open under OQ-1;
future syntax adoption requires separate authority disposition.

## Operator Ownership

Operator semantics are owned by ADR-0106 (§10; §19D operator evaluation).
Operator evaluation consumes recorded inputs frozen at point of
consumption (§19D, per A-3). No concrete operator syntax is ratified;
operator semantics remain open under OQ-2. No canonical operator model
exists in the estate (§19C observed fact).

## Traversal Models

Two traversal models are recorded as accepted inputs (§8.4, per A-2):

- `All()` — unordered traversal model. Ordering not guaranteed.
- `AllInOrder()` — ordered traversal model. Deterministic ordering.

Both models are legitimate. Both models are accepted inputs. Neither model
is mandated. Traversal determinism applies to the ordered model only
(NR-4, rewritten per A-2: deterministic ordered traversal SHALL be
available and SHALL be used where ordering matters; it is not a
prohibition on the unordered model).

## Ordering Policy Model

Ordering uses stable identity components consistent with ADR-0100 and
ADR-0101 (§8.4). `AllInOrder()` evaluates using a defined ordering policy:
explicit if supplied, otherwise the runtime ordering policy applies.
Ordering policies are runtime, deployment and configuration concerns;
ADR-0106 does not ratify specific ordering policies (§8.4).

## Determinism Composition

§19D (per A-3) records the compositional posture following ADR-0104 and
ADR-0105 §18B: query, traversal, aggregation and operator evaluation all
consume recorded inputs, frozen at point of consumption. Replay identity
remains ADR-0096-owned. Frozen Selection ownership remains ADR-0104-owned.
Trust replay posture remains ADR-0105-owned. ADR-0106 introduces no
alternate replay logic.

## Replay Safety

Query definitions are replay-relevant artefacts. Replay of query
evaluation remains a new evaluation. Replay is not historical result
reconstruction (§19D). Ordered traversal is not frozen results, not
replay, not historical reconstruction; query definitions may be frozen
while collections are not frozen by virtue of ordered traversal (§8.4) —
query-freezing without result-freezing.

## Runtime-First Posture

§6A (per A-4) records the Topic 6 authority determination: future
query-surface capabilities shall be evaluated in the order Runtime Only →
Existing Chord Extension → New Chord Syntax. Every future language
capability shall be classified A/B/C before implementation. ADR-0106
adopts no Chord syntax and ratifies no grammar extensions.

## Vocabulary Reconciliation

§14.4 (per A-5): Collection, Traversal, Aggregation, Operator, Grammar and
Query Surface enter the resolution vocabulary through ADR-0106, consistent
with ADR-0099 binding rule 3. Language-level filtering expressions express
ADR-0099 Filtering; no second Filtering concept is created.

## Collection View Model

§13.2 (per A-9): Collections do not create architectural objects. Queries
do not create architectural objects. Collections are expressive views over
existing concepts. Membership semantics govern expression; membership
semantics do not govern existence.

## Estate Consumption Guardrail

§19B records ADR-0005–ADR-0054 relationships (Consumed/Clarified) with no
implementation authority granted. §19C (per A-1) acknowledges six estate
surface groups as observed facts — registry query CLI surfaces,
RegistryLoader query surfaces, distributed registry listing surfaces,
registry inspection surfaces, identity-keyed runtime surfaces, and the
query-vs-mutate RBAC distinction — with direct code references. The
deterministic-output precedents, absence of a canonical query grammar and
absence of a canonical operator model are recorded as estate facts. The
trait-shaped versus identity-keyed asymmetry is acknowledged as migration
pressure, not resolved by this ADR.

---

# 4. Authority Determination

The following determination text is PREPARED ONLY. It is not enacted.
An authority act is required.

---

The authority, having considered the ADR-0106 commission and acceptance
record, the Topic 6 Shared Understanding, the draft review (PASS WITH
AMENDMENTS), the amendment application and the amendment review (PASS;
zero missing, zero partial applications, zero contradictions), determines:

ADR-0106 Chord Query Surfaces & Collection Semantics is faithful to the
Topic 6 authority determinations; establishes Language as first-class
architecture with the Meaning ≠ Expression boundary preserved throughout;
preserves all predecessor ownership; composes with ADR-0096 deterministic
selection, ADR-0104 frozen selection, and ADR-0105 trust replay posture
without introducing alternate logic; adopts the runtime-first evaluation
posture; and records all estate surfaces as consumed without granting
implementation authority.

ADR-0106 is hereby ratified and adopted into the Chorais architectural
baseline as Binding Architecture.

---

# 5. Ratified Ownership

Upon ratification, ADR-0106 owns:

- Language
- Query Surfaces
- Collection Semantics
- Grammar Ownership
- Operator Ownership
- Traversal Semantics
- Aggregation Semantics
- Projection Semantics
- Expression Architecture

---

# 6. Explicit Non-Ownership

ADR-0106 does not own:

## ADR-0101

- Plugin
- Manifest
- Identity
- Distribution
- Registration

## ADR-0102

- Capability
- Trait
- Capability Matching
- Dependencies

## ADR-0103

- Resource
- Observation
- Filtering
- Freshness
- Federation

## ADR-0104

- Candidate
- Candidate Set
- Selection
- Resolution
- Admission
- Failure Behaviour
- Scheduling
- Replay Ownership
- Frozen Selection

## ADR-0105

- Provenance
- Trust
- Integrity
- Governance Consequences
- Trust Evaluation
- Integrity Evaluation
- Governance Evaluation

## ADR-0006

- Compatibility

---

# 7. Accepted Handoffs

## From ADR-0102

- BC-4 (exclusive routing to ADR-0106)
- Query Syntax
- Grammar (Chord Grammar)
- Operator Surfaces (Query Operators)
- Collection Syntax
- Trait-Filter Expression Surfaces

Recorded at §11A.1. ADR-0102 retains Capability, Trait, Matching and
Dependencies ownership.

## From ADR-0103

- Grammar Ownership Routing
- Language Surface Exposure (§16)

Recorded at §11A.2. ADR-0103 retains Resource, Observation, Filtering,
Freshness and Federation ownership.

## From ADR-0104

- Candidate Set Interface Posture (anticipated-not-ratified, per commission acceptance)
- Collection Operations
- Traversal Concerns (§7.5)
- Aggregation Concerns
- Language Surface Deferrals

Consumed as expression concerns; ADR-0104 retains Candidate, Candidate
Set, Selection, Resolution, Admission, Failure Behaviour and Scheduling
ownership.

## From ADR-0105

- Trust Query Surfaces (§12.1)
- Governance Query Surfaces (§12.2)
- Provenance Query Surfaces (§12.3)
- Language-Level Collection Semantics

Consumed as language-level access only; ADR-0105 retains Provenance,
Trust, Integrity and Governance Consequences ownership.

---

# 8. Programme Completion Determination

Recorded findings only; no new architecture judgement.

## Observed

ADR-0106 is the final planned ADR within the Plugin Architecture
Programme. Upon ratification, the planned architecture stack is complete:

- Identity — ADR-0101 (ratified)
- Capability — ADR-0102 (ratified)
- Resource — ADR-0103 (ratified)
- Resolution — ADR-0104 (ratified)
- Trust — ADR-0105 (ratified)
- Language — ADR-0106 (this ratification)

## Observed

All five predecessor Plugin Architecture ADRs are ratified and committed
(HEAD 3d33833). ADR-0106 completed amendment review with PASS and zero
missing / zero partial / zero contradictions.

## Observed

ADR-0106 does not resolve all programme open questions. OQ-1 (canonical
grammar) and OQ-2 (operator semantics) remain open by design, consistent
with the runtime-first posture (§6A). SU OQ-1/2/3 are routed to ADR-0104
runtime estate concerns (§22A). Remaining programme open questions and
forward concerns are expected to be collected by the Plugin Architecture
Open Questions Review.

## Observed

No successor ADR is required. No successor ADR has been commissioned.

---

# 9. Successor Relationships

## No planned successor ADR

ADR-0106 is the final planned ADR in the Plugin Architecture Programme.
No successor ADR exists or is planned.

## Plugin Architecture Open Questions Review

The next programme activity is the Plugin Architecture Open Questions
Review, as recorded in the header Blocks field and the §1 Blocks-field
note (per A-10). This is a programme review activity — collecting
remaining OQs, future concerns and governance placeholders — not a
successor ADR. ADR-0106 correctly records that it blocks this review by
design; the review shall not contaminate the foundational ADR set.

---

# 10. Ratification Outcome

```text
ENACTED.
AD-ADR-0106-RATIFICATION-01 filed 2026-10-28, Status: ENACTED.
Authority act completed.
```

The following post-ratification actions have been executed under
AD-ADR-0106-RATIFICATION-01 §15:

1. ADR-0106 Status: Draft → Ratified ✔ executed
2. ADR-0106 §1 records the ratification disposition ✔ executed
3. Filed footer applied (ADR-F convention) ✔ executed
4. This record completed (PREPARED → COMPLETED) ✔ executed
5. Ratification Checklist completed ✔ executed
6. AD-ADR-0106-RATIFICATION-01 filed in ADR-0106-RATIFICATION/ ✔ filed (authority-supplied)
7. docs/adr/README.md updated (entry inserted after the ADR-0105 entry) ✔ executed
8. Ratification commit created ✔ executed

With enactment, the Plugin Architecture ADR Programme is concluded
(disposition §16). The next programme activity is the Plugin Architecture
Open Questions Review.