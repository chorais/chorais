ADR-0106
Chord Query Surfaces & Collection Semantics

Status: Ratified
 Date: 2026-10-27
 Category: Plugin Architecture
 Depends On: ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105
 Blocks: Plugin Architecture Open Questions Review

1. Status

Ratified.

Ratified by authority disposition AD-ADR-0106-RATIFICATION-01 (Authority Date: 2026-10-28).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. ADR-0106 is the final planned ADR in the Plugin Architecture Programme; the Plugin Architecture Open Questions Review is the next programme activity. Successor work shall consume ADR-0106 as foundational guidance and shall not re-litigate Language, Expression Architecture, Query Surfaces, Collection Semantics, Grammar Ownership, Operator Ownership, Traversal Semantics, Aggregation Semantics or Projection Semantics except where explicitly authorised by future authority disposition.

Blocks-field note: ADR‑0106 is the final planned ADR in the Plugin Architecture Programme. The header Blocks field references the Plugin Architecture Open Questions Review intentionally. The blocked artefact is a programme review activity, not a successor ADR.

2. Context

ADR‑0101 established:

Identity


ADR‑0102 established:

Capability

Trait

Capability Matching


ADR‑0103 established:

Resource

Observation

Filtering


ADR‑0104 established:

Candidate

Candidate Set

Selection

Resolution

Admission


ADR‑0105 established:

Provenance

Trust

Integrity

Governance Consequences


The architecture now owns all major operational concepts required by the Plugin Architecture Programme.

However, the architecture does not yet define:

How concepts are expressed.

How concepts are queried.

How collections behave.

How traversal operates.

How aggregation operates.

How language-level operators interact
with architectural concepts.


This ADR establishes those concerns.

3. Problem Statement

The architecture requires a common language model governing:

Query Surfaces

Collections

Collection Traversal

Aggregation

Projection

Operators

Grammar


while preserving ownership already established elsewhere.

ADR‑0106 must provide:

A common expression model


without redefining:

Identity

Capability

Resource

Candidate Sets

Trust

Governance


The architecture must distinguish:

Collection
        ≠
Candidate Set

Traversal
        ≠
Selection

Query
        ≠
Resolution

Filtering
        ≠
Resource Filtering

3A. Illustrative Syntax

Any syntax appearing within this ADR is illustrative.

No concrete grammar is ratified unless explicitly stated.

Examples are explanatory only.

4. Decision

The architecture adopts:

Query Surface

Collection

Collection Semantic

Operator

Traversal

Aggregation


as first-class architectural concepts.

ADR‑0106 owns:

Language-Level Collection Semantics

Operator Semantics

Traversal Semantics

Aggregation Semantics

Query Surface Semantics


ADR‑0106 does not own:

The concepts being queried.

4A. Normative Requirements
NR-1

Architectural concepts SHALL remain owned by their governing ADR.

ADR‑0106 SHALL define expression.

ADR‑0106 SHALL NOT redefine ownership.

NR-2

Collections SHALL be first-class architectural concepts.

NR-3

Collection semantics SHALL be independent of implementation.

NR-4

Deterministic ordered traversal SHALL be available and SHALL be used where ordering matters.

Unordered traversal remains a legitimate, distinct model (§8.4).

Traversal determinism is a property of the ordered model. It is not a prohibition on the unordered model.

NR-5

Operator meanings SHALL remain stable.

NR-6

Language surfaces SHALL compose with ADR‑0099 vocabulary.

ADR‑0106 SHALL NOT create parallel vocabulary.

NR-7

Query evaluation SHALL NOT redefine:

Matching

Filtering

Selection

Resolution

Trust Evaluation

NR-8

Aggregation SHALL consume collections.

Aggregation SHALL NOT alter collection membership.

5. Architectural Positions
P-1

Collection is not Candidate Set.

ADR‑0104 owns Candidate Sets.

ADR‑0106 owns collection semantics.

P-2

Traversal is not Selection.

Traversal explores.

Selection decides.

P-3

Filtering is not Resource Filtering.

Language filtering consumes resource-filtered outputs.

ADR‑0103 remains authoritative.

P-4

Query is not Resolution.

Query evaluates information.

Resolution produces outcomes.

P-5

Grammar is not Architecture.

Grammar expresses architecture.

6. Query Surfaces
6.1 Ownership

ADR‑0106 owns query surfaces.

A query surface is the architectural entry point through which concepts may be expressed, inspected or traversed.

6.2 Scope

Query surfaces may expose:

Identity

Capability

Trait

Resource

Candidate

Trust

Integrity

Governance


ADR‑0106 does not own those concepts.

6.3 Surface Independence

Concept ownership remains unchanged regardless of query access.

6A. Runtime-First Surface Evaluation

Topic 6 authority determination. Future query-surface capabilities shall be evaluated in this order:

Runtime Only

Existing Chord Extension

New Chord Syntax


Every future language capability shall be classified before implementation:

A

Runtime Only


B

Existing Chord Extension


C

New Chord Syntax


ADR‑0106 adopts no Chord syntax.

ADR‑0106 ratifies no Chord grammar extensions.

Future syntax adoption requires separate authority disposition.

7. Collections
7.1 Ownership

ADR‑0106 owns collection semantics.

7.2 Collection Purpose

Collections provide a language-level model for:

Traversal

Aggregation

Projection

Grouping

7.3 Collection Is Not Candidate Set

Candidate Sets remain owned by ADR‑0104.

Collections may contain Candidate Sets.

Collections are not Candidate Sets.

7.4 Collection Operations

Illustrative operations include:

Count

Map

Transform

Group

Aggregate

Traverse


No syntax is ratified.

8. Traversal Semantics
8.1 Ownership

ADR‑0106 owns traversal semantics.

8.2 Traversal Purpose

Traversal describes movement through collections.

8.3 Traversal Is Not Selection

Traversal determines:

What is visited


Selection determines:

What proceeds

8.4 Traversal Models

Two traversal models are recorded as accepted inputs (Topic 6 Shared Understanding; ADR‑0104 §7.5):

All()

Unordered traversal model. Traverses all realised candidates. Ordering not guaranteed.

AllInOrder()

Ordered traversal model. Traverses all realised candidates using deterministic ordering.

Both models are legitimate.

Both models are accepted inputs.

Neither model is mandated.

Traversal determinism applies to the ordered model.

Ordering shall use stable identity components consistent with ADR‑0100 and ADR‑0101.

AllInOrder() shall evaluate using a defined ordering policy.

An explicit ordering policy may be supplied.

If no ordering policy is supplied, the runtime ordering policy applies.

Ordering policies are runtime, deployment, and configuration concerns.

ADR‑0106 does not ratify specific ordering policies.

Ordered traversal is not frozen results.

Ordered traversal is not replay.

Ordered traversal is not historical reconstruction.

Query definitions may be frozen.

Collections are not frozen by virtue of ordered traversal.

9. Aggregation Semantics
9.1 Ownership

ADR‑0106 owns aggregation semantics.

9.2 Aggregation Purpose

Aggregation derives information from collections.

9.3 Aggregation Is Not Governance

Aggregation produces information.

Governance produces consequences.

10. Operators
10.1 Ownership

ADR‑0106 owns operator semantics.

10.2 Operator Stability

Operator meanings must remain stable.

Equivalent inputs shall produce equivalent interpretation.

10.3 Operator Independence

Operators do not redefine architectural concepts.

11. Accepted Handoffs From ADR‑0104

ADR‑0104 explicitly deferred language concerns.

ADR‑0106 accepts ownership of:

Candidate Set Interface Posture

Collection Traversal Concepts

Language Surface Concerns

Aggregation Concerns

11.1 Candidate Set Interfaces

ADR‑0104 §7.5 defined:

anticipated-not-ratified


interface posture.

ADR‑0106 accepts ownership.

11.2 Collection Semantics

ADR‑0104 deferred collection semantics.

ADR‑0106 accepts ownership.

11.3 Traversal Semantics

ADR‑0104 deferred traversal semantics.

ADR‑0106 accepts ownership.

11A. Accepted Handoffs From ADR‑0102 And ADR‑0103

11A.1 From ADR‑0102

ADR‑0102 BC-4 routed to ADR‑0106 exclusively:

Query Syntax

Chord Grammar

Query Operators

Collection Syntax


ADR‑0102 routed trait-filter query and operator syntax to ADR‑0106.

ADR‑0102 §19 permitted language-level query surfaces over Capabilities and Traits.

ADR‑0106 accepts ownership of expression.

ADR‑0102 retains ownership of Capability, Trait, Matching and Dependencies.

11A.2 From ADR‑0103

ADR‑0103 routed grammar ownership to ADR‑0106.

ADR‑0103 §16 permitted language-surface exposure of Resource concepts.

ADR‑0106 accepts ownership of expression.

ADR‑0103 retains ownership of Resource, Observation, Filtering, Freshness and Federation.

12. Accepted Handoffs From ADR‑0105

ADR‑0105 explicitly routed language concerns to ADR‑0106.

ADR‑0106 accepts ownership.

12.1 Trust Query Surfaces

ADR‑0106 owns language-level access to trust findings.

ADR‑0105 remains owner of trust.

12.2 Governance Query Surfaces

ADR‑0106 owns language-level access to governance records.

ADR‑0105 remains owner of governance.

12.3 Provenance Query Surfaces

ADR‑0106 owns language-level access to provenance information.

ADR‑0105 remains owner of provenance.

13. Collection Semantics
13.1 Principle

Collection semantics govern:

Membership

Traversal

Grouping

Aggregation

Projection

13.2 Membership

ADR‑0106 defines collection membership semantics.

ADR‑0106 does not create members.

Collections do not create architectural objects.

Queries do not create architectural objects.

Collections are expressive views over existing concepts.

Membership semantics govern expression.

Membership semantics do not govern existence.

13.3 Projection

Projection determines:

What information is exposed


not:

What exists

14. Grammar
14.1 Ownership

ADR‑0106 owns grammar.

14.2 Grammar Purpose

Grammar provides consistent expression.

14.3 Grammar Is Not Vocabulary

Vocabulary ownership remains ADR‑0099.

14.4 Vocabulary Reconciliation

Language-level filtering expressions express ADR‑0099 Filtering.

ADR‑0106 does not create a second Filtering concept.

Filtering ownership remains ADR‑0103.

Expression ownership remains ADR‑0106.

ADR‑0099 Discovery includes query surfaces.

ADR‑0106 owns expression.

ADR‑0106 does not own discovery mechanisms.

Vocabulary entry: Collection, Traversal, Aggregation, Operator, Grammar and Query Surface enter the resolution vocabulary through ADR‑0106, consistent with ADR‑0099 binding rule 3.

15. Relationship To ADR‑0101

ADR‑0101 owns Identity.

ADR‑0106 defines expression over identity.

16. Relationship To ADR‑0102

ADR‑0102 owns Capability and Trait.

ADR‑0106 defines expression over capability and trait.

17. Relationship To ADR‑0103

ADR‑0103 owns Resource, Observation and Filtering.

ADR‑0106 defines expression over those concepts.

18. Relationship To ADR‑0104

ADR‑0104 owns:

Candidate

Candidate Set

Selection

Resolution

Admission


ADR‑0106 owns collection semantics over those concepts.

ADR‑0106 does not redefine them.

19. Relationship To ADR‑0105

ADR‑0105 owns:

Provenance

Trust

Integrity

Governance Consequences


ADR‑0106 owns language-level access.

ADR‑0106 does not redefine trust architecture.

19A. Relationship To ADR‑0095 Through ADR‑0100
ADR‑0095

ADR‑0106 introduces no new semantic domain.

ADR‑0096

Traversal and query evaluation SHALL compose with deterministic behaviour.

ADR‑0097

Query surfaces operate within the RegistryHub model.

ADR‑0098

Query participation operates through existing participation mechanisms.

ADR‑0099

ADR‑0106 consumes ADR‑0099 vocabulary.

No duplicate vocabulary is introduced.

ADR‑0100

Identity remains identity.

ADR‑0106 introduces no identity-resolution mechanism.

19B. Estate And Earlier-Baseline Relationships

The following relationships are recorded per the established amendment precedent. ADR‑0106 introduces no implementation authority over any estate surface.

ADR‑0005 Registry Provenance Model — Consumed. Provenance information may be surfaced through query surfaces; provenance architecture ownership is unchanged (see ADR‑0105).

ADR‑0006 Registry Version Compatibility Model — Consumed. Compatibility remains ADR‑0006-owned. Compatibility state may be expressible; compatibility is not redefined.

ADR‑0007 Registry Security Model — Consumed. Security architecture is consumed; query surfaces do not alter security semantics.

ADR‑0010 Registry Provenance Contract — Consumed.

ADR‑0011 Provenance Invariants — Consumed.

ADR‑0012 Provenance Serialization Format — Consumed.

ADR‑0013 Provenance Governance Semantics — Consumed.

ADR‑0018 Loader Discovery Security Gate — Consumed. Discovery security gating constrains query surfaces; it is not redefined by expression.

ADR‑0019 Registry Trust Model — Clarified. Trust architecture is clarified by ADR‑0105; ADR‑0106 consumes the clarified posture and owns language-level access only.

ADR‑0020 Registry Signature Verification Model — Consumed.

ADR‑0021 Registry Tamper Detection Model — Consumed.

ADR‑0022 Security Governance Semantics — Consumed.

ADR‑0048 Federation Trust Model — Clarified. Federated trust is clarified by ADR‑0105; federated trust records may be surfaced through query surfaces without redefinition.

ADR‑0054 Canonical Governance Policy Set — Consumed. Governance policy is consumed; governance consequences remain ADR‑0105-owned.

19C. Consumption-Inventory Guardrail

The following existing estate surfaces are acknowledged as observed facts. They are consumed, not redefined. No implementation authority is granted by this ADR.

Registry query CLI surfaces — trait-shaped filters over registry entries (cli/main.py; cli/registry_loader.py RegistryLoader.query()).

RegistryLoader query surfaces — hardcoded field matching with sorted deterministic output (cli/registry_loader.py).

Distributed registry listing surfaces — coarse equality-only filters over remote registries (distributed/endpoints/registry.py).

Registry inspection surfaces — local, distributed, entry, consistency, trust-rank and governance-posture inspection (cli/registry_inspector.py).

Identity-keyed runtime surfaces — per-registry capabilities() verbs and RegistryHub enumeration (execution/runtime_registry.py; execution/hub.py).

Query-vs-mutate RBAC distinction — viewer-level query authorisation versus operator-level mutation (distributed/endpoints/rbac.py).

Deterministic output precedents — stable tie-break ordering and sorted-key serialisation observed in the estate.

Absence of canonical query grammar — no query-expression grammar exists in the estate.

Absence of canonical operator model — no comparison or boolean operator semantics exist in the estate.

These surfaces are estate facts. ADR‑0106 owns their future language model. Their current implementation remains untouched. The trait-shaped versus identity-keyed asymmetry is acknowledged as migration pressure and is not resolved by this ADR.

19D. Determinism Composition And Replay Safety

Query evaluation consumes recorded inputs.

Traversal evaluation consumes recorded inputs.

Aggregation evaluation consumes recorded inputs.

Operator evaluation consumes recorded inputs.

Inputs are frozen at point of consumption.

Replay identity remains ADR‑0096-owned.

Frozen Selection ownership remains ADR‑0104-owned.

Trust replay posture remains ADR‑0105-owned.

ADR‑0106 introduces no alternate replay logic.

Query definitions are replay-relevant artefacts.

Replay of query evaluation remains a new evaluation.

Replay is not historical result reconstruction.

20. Consequences
Positive

Establishes ownership for:

Query Surfaces

Collections

Traversal

Aggregation

Grammar

Operators


Closes the language and collection-semantics gap left intentionally open by ADR‑0104 and ADR‑0105.

Negative

Introduces future concerns regarding:

Canonical Grammar

Operator Set

Query Evaluation Model

Collection Optimisation


which remain unresolved.

21. Rejected Alternatives
RA-1

Collection = Candidate Set

Rejected.

RA-2

Traversal = Selection

Rejected.

RA-3

Query = Resolution

Rejected.

RA-4

Filtering = Resource Filtering

Rejected.

RA-5

Grammar = Vocabulary

Rejected.

RA-6

Operators redefine architecture

Rejected.

RA-7

Traversal owns Candidate Sets

Rejected.

RA-8

Query ownership implies concept ownership

Rejected.

22. Open Questions
OQ-1

What concrete grammar should become canonical?

Deferred.

OQ-2

What operator set should become canonical?

Deferred.

OQ-3

How should collection traversal be represented?

Deferred.

OQ-4

How should aggregation semantics be standardised?

Deferred.

OQ-5

What projection model should become canonical?

Deferred.

OQ-6

How should query evaluation compose with distributed operation?

Deferred.

OQ-7

How should future collection optimisations be governed?

Deferred.

22A. Topic 6 Shared Understanding Open Question Disposition

The Topic 6 Shared Understanding recorded five open questions. Their disposition is recorded explicitly:

SU OQ-1 — Should Candidate Sets become a formal runtime type?

Runtime-type concern. Outside ADR‑0106 language ownership. Remains with ADR‑0104 runtime estate concerns.

SU OQ-2 — Minimum Candidate Set runtime API.

Minimum API concern. Outside ADR‑0106 language ownership. Remains with ADR‑0104 runtime estate concerns.

SU OQ-3 — Relationship between Candidate Sets and execution state persistence.

Persistence concern. Outside ADR‑0106 language ownership. Remains with ADR‑0104 runtime estate concerns.

SU OQ-4 — Future Chord syntax for discovery and query operations.

Tracked by ADR‑0106 OQ-1 (canonical grammar). Adoption requires separate authority disposition (§6A).

SU OQ-5 — Whether query definitions become first-class Chord entities.

Forward concern. Recorded, not adopted. Subject to future authority disposition.

23. Outcome

The architecture adopts:

Query Surface

Collection

Traversal

Aggregation

Operator

Grammar


as first-class architectural concepts.

ADR‑0106 accepts the language and collection-semantics handoffs originating in ADR‑0104 and ADR‑0105.

ADR‑0106 owns expression.

ADR‑0106 does not own the concepts being expressed.

With ADR‑0106, the Plugin Architecture Programme attains architectural ownership across:

Identity
Capability
Resource
Resolution
Trust
Language


and establishes the basis for the programme-level Open Questions Review.


24. Informational Appendices

ADDENDUM-A (Language Ownership & Boundary Register), ADDENDUM-B (Collection Semantics Intake Register) and ADDENDUM-C (Successor Handoff Register) are informational appendices to this ADR.

They record accepted inputs and routed concerns. They do not extend ADR‑0106 ownership beyond the body of this ADR. In case of divergence, the ADR body governs.


# ADDENDUM-A
# ADR-0106 Language Ownership & Boundary Register

Status: Informational
Associated ADR: ADR-0106
Authority State: Accepted Input

---

# 1. Purpose

This addendum records language-ownership boundaries already established by
ratified ADRs and confirms the ownership envelope available to ADR-0106.

The purpose of this document is to prevent ADR-0106 from re-litigating
architectural concerns already owned elsewhere.

---

# 2. Language Ownership Granted To ADR-0106

ADR-0106 is expected to own:

```text
Query Surfaces

Collection Semantics

Grammar

Operators

Traversal Semantics

Aggregation Semantics

Language-Level Expressions

Language-Level Collection Behaviour


These entries include expression concerns derived from the body ownership set (§4). In case of divergence, the ADR body governs.
```

---

# 3. Ownership Explicitly Not Granted

ADR-0106 is not granted ownership of:

```text
Identity

Capability

Trait

Resource

Observation

Federation

Filtering

Freshness

Candidate

Candidate Set

Selection

Resolution

Admission

Failure Behaviour

Scheduling

Provenance

Trust

Integrity

Governance Consequences
```

---

# 4. Allowed Behaviour

ADR-0106 may define:

```text
How concepts are expressed
```

ADR-0106 may not redefine:

```text
What concepts mean
```

Examples:

```text
Candidate           → expression allowed
Candidate meaning   → not allowed

Trust query         → expression allowed
Trust architecture  → not allowed

Resource traversal  → expression allowed
Resource ownership  → not allowed
```

---

# 5. Ownership Matrix

<table>
<tr>
<th>Concept</th>
<th>Owner</th>
<th>ADR-0106 Role</th>
</tr>

<tr>
<td>Identity</td>
<td>ADR-0101</td>
<td>Expressible</td>
</tr>

<tr>
<td>Capability</td>
<td>ADR-0102</td>
<td>Expressible</td>
</tr>

<tr>
<td>Resource</td>
<td>ADR-0103</td>
<td>Expressible</td>
</tr>

<tr>
<td>Selection</td>
<td>ADR-0104</td>
<td>Expressible</td>
</tr>

<tr>
<td>Resolution</td>
<td>ADR-0104</td>
<td>Expressible</td>
</tr>

<tr>
<td>Trust</td>
<td>ADR-0105</td>
<td>Expressible</td>
</tr>

<tr>
<td>Integrity</td>
<td>ADR-0105</td>
<td>Expressible</td>
</tr>

<tr>
<td>Governance Consequence</td>
<td>ADR-0105</td>
<td>Expressible</td>
</tr>
</table>

---

# 6. Outcome

ADR-0106 owns language.

ADR-0106 does not own architecture.

ADR-0106 consumes architecture established elsewhere.


--

# ADDENDUM-B
# ADR-0106 Collection Semantics Intake Register

Status: Informational
Associated ADR: ADR-0106
Authority State: Accepted Input

---

# 1. Purpose

This addendum records collection-related concerns routed into ADR-0106 by
predecessor ADRs.

No collection semantics are ratified within this addendum.

This document records incoming concerns only.

---

# 2. Inputs From ADR-0104

ADR-0104 recorded:

```text
Candidate Set

Candidate Set Lifecycle

Realisation

Traversal

Aggregation

Transformation

Collection Operations
```

as architectural concepts.

ADR-0104 intentionally deferred:

```text
Language Surface

Operator Syntax

Collection Expression
```

to ADR-0106.

---

# 3. Candidate Set Collection Questions

ADR-0106 is expected to determine:

```text
Traversal Behaviour

Aggregation Behaviour

Mapping Behaviour

Filtering Expression

Collection Composition

Collection Projection
```

without redefining Candidate Sets.

---

# 4. Ownership Constraint

ADR-0104 owns:

```text
Candidate Set Meaning
```

ADR-0106 owns:

```text
Candidate Set Expression
```

---

# 5. Additional Collection Sources

Collection semantics may apply to:

```text
Capabilities

Traits

Resources

Candidates

Observations

Trust Findings

Integrity Findings

Governance Records
```

Ownership remains unchanged.

---

# 6. Deferred Questions

The following concerns are routed into ADR-0106. They are resolved through the ADR's Open Questions (OQ-1 through OQ-7) or future authority decisions, not by ratification of this addendum:

```text
What constitutes traversal?

What constitutes aggregation?

What collection operators exist?

What collection composition rules exist?

What collection evaluation rules exist?
```

---

# 7. Outcome

ADR-0106 receives all collection-surface concerns.

ADR-0106 does not receive collection ownership.

---


# ADDENDUM-C
# ADR-0106 Successor Handoff Register

Status: Informational
Associated ADR: ADR-0106
Authority State: Accepted Input

---

# 1. Purpose

This addendum records all successor handoffs accepted by ADR-0106 commissioning.

The register exists solely to ensure no routed concern is lost during drafting.

---

# 2. ADR-0104 Handoffs

Received:

```text
Candidate Set Interface Posture

Collection Operations

Traversal Concerns

Aggregation Concerns

Language Surface Deferrals
```

Status:

```text
Accepted
```

---

# 3. ADR-0105 Handoffs

Received:

```text
Trust Query Surfaces

Governance Query Surfaces

Provenance Query Surfaces

Language-Level Collection Semantics
```

Status:

```text
Accepted
```

---

# 4. Programme-Derived Handoffs

Source: ADR-0106 Commission Record, Commission Acceptance Record and the Plugin Architecture ADR Programme Record. These handoffs derive from programme commissioning rather than a single predecessor ADR section.

Received:

```text
Query Language

Expression Model

Grammar

Operator Model

Collection Behaviour
```

Status:

```text
Accepted
```

---

# 5. Explicit Non-Handoffs

ADR-0106 does not receive:

```text
Trust Ownership

Integrity Ownership

Governance Ownership

Selection Ownership

Resolution Ownership

Scheduling Ownership

Resource Ownership

Identity Ownership
```

These remain binding architecture elsewhere.

---

# 6. Drafting Expectations

ADR-0106 should establish:

```text
Language Surface

Grammar

Operators

Collection Semantics

Traversal Semantics

Aggregation Semantics
```

while consuming:

```text
Identity

Capability

Resource

Selection

Trust
```

as already-defined concepts.

---

# 7. Programme Completion Impact

Successful ratification of ADR-0106 is expected to complete the planned
Plugin Architecture ADR programme.

The resulting architecture stack becomes:

```text
ADR-0101
Identity

ADR-0102
Capability

ADR-0103
Resource

ADR-0104
Resolution

ADR-0105
Trust

ADR-0106
Language
```

---

# 8. Outcome

All identified language-related successor concerns are formally routed to
ADR-0106.

Drafting may proceed without reopening predecessor architectural decisions.

---

**Filed:** Plugin Architecture Programme (ADR-F — Chord Query Surfaces & Collection Semantics), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0106-RATIFICATION-01, 2026-10-28. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-10 applied) and amendment review (PASS); added to the architectural baseline. ADR-0106 is the final planned ADR in the Plugin Architecture Programme; the Plugin Architecture Open Questions Review is the next programme activity.
