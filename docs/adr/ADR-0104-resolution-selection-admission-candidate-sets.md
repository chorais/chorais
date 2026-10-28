# ADR-0104
# Resolution, Selection, Admission & Candidate Sets

**Status:** Ratified  
**Date:** 2026-10-27  
**Category:** Plugin Architecture  
**Depends On:** ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103  
**Blocks:** ADR-0105, ADR-0106

---

# 1. Status

Ratified.

Ratified by authority disposition AD-ADR-0104-RATIFICATION-01 (Authority Date: 2026-10-27).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. Successor ADRs shall consume ADR-0104 as foundational guidance.

---

# 2. Context

ADR-0101 established:

```text
Plugin

Distribution

Manifest

Identity

Registration
```

ADR-0102 established:

```text
Capability

Trait

Capability Matching

Capability Dependencies
```

ADR-0103 established:

```text
Resource

Resource Observation

Resource Filtering

Resource Federation
```

The architecture now possesses mechanisms that answer:

```text
What is it?

What can it do?

How does it do it?

What environment exists?
```

The architecture does not yet define:

```text
How possibilities become decisions.

How decisions become outcomes.

How outcomes become replayable.

How failure outcomes are represented.
```

This ADR defines those concerns.

---

# 3. Problem Statement

The architecture requires a formal model governing:

```text
Candidate Formation

Candidate Evaluation

Selection

Resolution

Admission

Outcome Production

Failure Behaviour

Replay Determinism
```

without redefining:

```text
Identity

Capability

Trait

Resource

Trust

Query Language
```

The architecture must support:

```text
Determinism

Replayability

Auditability

Outcome Classification

Future Trust Participation

Future Governance Participation
```

while preserving architectural ownership boundaries.

---

# 3A. Illustrative Syntax

Examples appearing within this ADR are illustrative.

They are not normative syntax.

Language ownership remains with ADR-0106.

---

# 4. Decision

The architecture adopts:

```text
Candidate

Candidate Set

Selection

Resolution

Admission

Outcome
```

as first-class architectural concepts.

Resolution is distinct from Selection.

Selection is distinct from Matching.

Admission is distinct from Resolution.

Failure outcomes are first-class outcomes.

---

# 4A. Normative Requirements

## NR-1

Candidate Sets SHALL be architectural concepts.

Candidate Sets SHALL NOT be implementation details.

---

## NR-2

Selection SHALL consume Candidate Sets.

Selection SHALL NOT redefine Candidate production.

---

## NR-3

Resolution SHALL consume Selection outcomes.

Resolution SHALL NOT redefine Matching.

Resolution SHALL NOT redefine Resource Filtering.

---

## NR-4

Admission SHALL follow Resolution.

Admission SHALL be represented explicitly.

---

## NR-5

Failure outcomes SHALL be represented explicitly.

Failure outcomes SHALL NOT be treated as implicit behaviour.

---

## NR-6

Equivalent inputs SHALL produce equivalent outcomes.

ADR-0096 remains authoritative.

---

## NR-7

Replayability SHALL be preserved.

Resolution decisions SHALL be reconstructable.

---

## NR-8

Trust participation SHALL remain external.

Trust ownership remains ADR-0105.

---

# 5. Core Concepts

## 5.1 Candidate

A Candidate is a possibility remaining after applicable matching and filtering stages.

A Candidate is neither:

```text
Selected

Resolved

Admitted
```

A Candidate is merely eligible for consideration.

---

## 5.2 Candidate Set

A Candidate Set is the collection of Candidates available for Selection.

Candidate Sets are formal architectural concepts.

Candidate Sets are not implementation artefacts.

---

## 5.3 Selection

Selection determines:

```text
Which Candidate proceeds.
```

Selection chooses.

Selection does not execute.

Selection does not admit.

Selection does not establish trust.

---

## 5.4 Resolution

Resolution transforms Selection into a concrete outcome.

Resolution answers:

```text
What decision has been made?
```

Resolution may succeed or fail.

---

## 5.5 Admission

Admission answers:

```text
May the resolved outcome proceed?
```

Admission follows Resolution.

Admission does not redefine Resolution.

---

## 5.6 Outcome

An Outcome is the final result produced by Resolution and Admission.

Outcomes may be successful or unsuccessful.

---

# 6. Candidate Production Relationship

Candidate production originates outside ADR-0104.

ADR-0102 produces:

```text
Capability Matches

Trait Filters
```

ADR-0103 produces:

```text
Resource Filters

Freshness Inputs
```

ADR-0104 consumes these outputs.

ADR-0104 does not redefine them.

---

## 6.1 Canonical Stage Model

The canonical resolution pipeline comprises:

```text
Discovery
        ↓

Matching (ADR-0102)
        ↓

Filtering (ADR-0102 Trait Filtering, ADR-0103 Resource Filtering)
        ↓

Candidate Set (ADR-0104)
        ↓

Selection (ADR-0104)
        ↓

Resolution (ADR-0104)
        ↓

Admission (ADR-0104)
```

Discovery is an upstream stage.

Discovery surfaces possibilities from registry and participation machinery and is not owned by this ADR.

Scheduling follows Admission.

Scheduling ownership is received by this ADR with the model deferred (§15).

Execution is outside stage ownership.

---

# 7. Candidate Sets

## 7.1 Purpose

Candidate Sets provide the formal input to Selection.

Conceptually:

```text
Matching (ADR-0102)
        ↓

Trait Filtering (ADR-0102)
        ↓

Resource Filtering (ADR-0103)
        ↓

Candidate Set
        ↓

Selection
```

Filtering is split by producer.

Trait Filtering is owned by ADR-0102 (ADR-0102 §11.4).

Resource Filtering is owned by ADR-0103 (ADR-0103 §13).

This ADR consumes both outputs and owns neither.

---

## 7.2 Ownership

Candidate Set ownership belongs to ADR-0104.

Candidate production ownership remains external.

---

## 7.3 Lifecycle

A Candidate Set exists in one of three lifecycle states:

```text
Unrealised
    defined by a query, requirement or evaluation context
    not yet realised against the registry

Realised Empty
    realised
    contains no candidates

Realised
    realised
    contains candidates
```

The lifecycle is an architectural concept.

Realisation mechanics remain implementation concerns.

---

## 7.4 Frozen-At-Selection

Candidate ordering is frozen at Selection.

```text
Candidate Set Realised
        ↓

Selection consumes the realised set
        ↓

Candidate ordering frozen for the deterministic stage
```

A Candidate Set is never refreshed mid-deterministic-stage.

A changed set is a new execution input.

It is not a mutation of the frozen one.

Frozen candidate ordering is a replay input (§13).

Persistence posture:

```text
Realised-snapshot persistence is the first-class persistence form

Unrealised-set persistence is deferred until query objects exist

Rehydration under changed trust or governance
    constitutes a new execution under current governance
```

---

## 7.5 Interface Posture

Candidate-set operations anticipated by the Shared Understanding:

```text
Realise

Refresh

Count

Select

Iterate

Aggregate

Map

Transform
```

Traversal semantics anticipated:

```text
Unordered fan-out

Deterministic ordered traversal
```

These are recorded as anticipated.

They are not ratified by this ADR.

No API surface is mandated.

Where deterministic ordered traversal is adopted, ordering shall use stable identity components consistent with ADR-0100 and ADR-0101.

Illustrative runtime names for these semantics appear in the Shared Understanding.

Naming is not ratified (§3A).

Query and language-level surfaces remain owned by ADR-0106 (§20).

---

# 8. Selection

## 8.1 Purpose

Selection determines which Candidate proceeds toward Resolution.

---

## 8.2 Scope

Selection owns:

```text
Choice
```

Selection does not own:

```text
Trust

Governance

Capability Matching

Resource Observation
```

---

## 8.3 Determinism

Selection shall compose with ADR-0096.

Equivalent inputs must yield equivalent outputs.

---

## 8.4 Determinism Boundary

Determinism begins at Selection.

Matching, Filtering and Candidate Production generate possibilities.

They are not deterministic stages and do not participate in the ADR-0096 determinism chain.

From Selection onward, equivalent inputs shall produce equivalent outcomes (NR-6), including frozen candidate ordering (§7.4) and recorded tie-breaks (OQ-6).

---

## 8.5 Selection Policy Layers

The Shared Understanding records selection policy layering:

```text
Scena Intent

Governance Constraints

Node Defaults

Runtime Fallback
```

The layers are received as a participation model.

No precedence order between layers is mandated by this ADR.

Exact precedence remains subject to future review (OQ-7).

Candidate ties within a layer are governed by OQ-6.

---

# 9. Resolution

## 9.1 Purpose

Resolution converts Selection into a concrete architectural outcome.

---

## 9.2 Separation

Resolution is not Matching.

Resolution is not Filtering.

Resolution is not Selection.

---

## 9.3 Resolution Inputs

Resolution may consume:

```text
Selected Candidate

Selection Evidence

Resource Inputs

Capability Inputs
```

Resolution does not redefine those inputs.

---

# 10. Admission

## 10.1 Purpose

Admission determines whether a resolved outcome proceeds.

---

## 10.2 Boundary

Admission is not Selection.

Admission is not Trust.

Admission is not Governance.

---

## 10.3 Future Participation

Trust and Governance participation may influence Admission.

Ownership remains external.

---

## 10.4 Admission Concerns

Admission evaluates concerns including:

```text
Reachability

Existence

Resource Availability

Trust

Governance
```

An inexpensive-first evaluation ordering is illustrative and may be efficient.

No mandatory ordering is adopted.

Trust and governance evaluation is unnecessary when a basic check already fails.

Admission concern evaluation is distinct from resolution-time evaluator surfaces (§9, §14).

The two estate surfaces shall not be collapsed (§21).

---

# 11. Failure Behaviour

## 11.1 Principle

Failure outcomes are first-class outcomes.

The architecture shall not assume successful Resolution.

---

## 11.2 Example Outcome Classes

Illustrative classes include:

```text
No Candidate

Prerequisites Unsatisfied

Resolution Failure

Not Admitted
```

These classes are architectural examples.

Outcome taxonomy governance remains open.

---

## 11.3 Loud Failure

The architecture prefers explicit outcome production over silent behaviour.

Failure should be observable.

Failure should be representable.

---

## 11.4 Candidate Failure versus Resolution Failure

Candidate failure is distinct from Resolution failure.

A candidate-level failure means one possibility within the Candidate Set is not viable.

It is not a Resolution failure.

Evaluation may progress to further candidates:

```text
Candidate A
    → Admission Failure

Candidate B
    → Candidate Failure

Candidate C
    → Success
```

Failure is declared only on Candidate Set Exhaustion.

Candidate ordering is frozen at Selection (§7.4) so that progression and its recorded outcomes are replayable.

---

## 11.5 FB-3 Disposition

ADR-0101 §13 routed resolution behaviour to the pipeline architecture.

ADR-0104 records the disposition:

```text
Resolution may fail

Estate fallback synthesis of registry entries
    (source marker runtime_hub_fallback)
    is the FB-3 estate conflict

FB-3 is resolved by successor implementation work
    in favour of loud failure (§11.3)

The ADR-0101 §13.3 outcome taxonomy
    is received as input to the Outcome Model (§12, OQ-2)

Fabricated identities must remain distinguishable
    from resolved identities (ADR-0101 §13.4)
```

No preference between outcome classes is adopted by this ADR.

---

## 11.6 Prerequisites Unsatisfied Placement

ADR-0102 §12 records the Topic 2 leaning:

```text
Lowering-time failure with a Prerequisites Unsatisfied style error

Against late runtime discovery failure
```

That leaning is received as input to the outcome taxonomy (OQ-2).

Final placement of Prerequisites Unsatisfied remains open under OQ-2.

---

# 12. Outcome Model

## 12.1 Successful Outcome

Successful outcomes proceed beyond Admission.

---

## 12.2 Unsuccessful Outcome

Unsuccessful outcomes remain valid architectural outcomes.

Failure is still an outcome.

---

## 12.3 Outcome Traceability

Outcomes should be reconstructable.

Replayability is required.

---

# 13. Replay & Determinism

## 13.1 Determinism

ADR-0096 remains authoritative.

This ADR composes with ADR-0096.

This ADR introduces no competing determinism model.

---

## 13.2 Replay Inputs

Replay shall operate from recorded decision inputs.

Replay shall not require alternate logic paths.

---

## 13.3 Frozen Selection Composition

The exact composition of replay evidence and frozen-selection artefacts shall remain consistent with ADR-0096.

This ADR defines participation.

This ADR does not redefine replay identity.

---

# 14. Trust & Governance Participation

## 14.1 Participation

Trust and Governance participate in Resolution and Admission flows.

---

## 14.2 Ownership

Trust remains owned by ADR-0105.

This ADR defines participation surfaces only.

---

## 14.3 Non-Ownership

ADR-0104 does not define:

```text
Trust Evaluation

Governance Consequences

Integrity Scoring
```

---

# 15. Scheduling

## 15.1 Deferred Concern

Scheduling has been identified as a concern that interacts with:

```text
Selection

Admission

Resource Availability
```

and appears within Topic 5 discussions.

---

## 15.2 Current Position

ADR-0104 acknowledges Scheduling as a related concern.

ADR-0104 does not currently ratify a Scheduling model.

ADR-0104 defines no Scheduling algorithm.

ADR-0104 defines no Scheduling policy.

---

## 15.3 Future Direction

Whether the Scheduling model is developed within ADR-0104 or by a dedicated successor concern remains unresolved.

Ownership is not unresolved (§15.4).

The Scheduling model, policy and algorithm therefore remain deferred.

---

## 15.4 Ownership Receipt

Ratified predecessors assign Scheduling ownership to ADR-0104:

```text
ADR-0102 §17 and §17A BC-2
    Scheduling belongs exclusively to ADR-0104

ADR-0103 §14
    ADR-0104 owns Selection, Resolution, Admission,
    Scheduling and Candidate Sets
```

ADR-0104 records that ownership as received and held.

The deferral in §15.2 applies to the Scheduling model, policy and algorithm.

It does not apply to ownership.

Topic 5 records Scheduling as the "When" concern with policy-driven outcomes:

```text
Execute

Queue

Pause

Backoff

Retry

Federate

Fail
```

Topic 5 rejects Scheduling = Admission.

That definition is received as input, not adopted as a ratified model (OQ-4).

---

# 15A. Ratified Baseline Relationships

This ADR consumes the ratified baseline and does not re-litigate it.

## Relationship To ADR-0095

ADR-0095 ratified the four semantic resolution domains:

```text
Capability

Trait

Constraint

Identity
```

Candidate production consumes outputs of those domains.

Candidate, Candidate Set, Selection, Resolution and Admission are downstream concerns.

They are not a fifth domain and not a collapse of the four domains.

## Relationship To ADR-0096

ADR-0096 ratified deterministic selection and identity freeze:

```text
Selection → Freeze → Audit → Replay → Recovery
```

ADR-0104 composes with that chain.

ADR-0104 introduces no competing determinism model.

ADR-0104 inherits the ADR-0096 freeze requirements, including the deterministic winner with a recorded tie-break.

RegistryHub stage-ownership constraints are inherited unchanged.

## Relationship To ADR-0097

ADR-0097 defines the RegistryHub role model.

Selection, Resolution and Admission are not hub-owned stages.

The hub provides artefacts and evaluation surfaces.

OQ-1 operates within the ADR-0097 role model if adopted.

## Relationship To ADR-0098

ADR-0098 defines the participation model and evaluator layering.

Trust, governance, compatibility and related evaluators participate in Resolution and Admission as surfaces.

Evaluator ownership remains external.

The layered binding combination is consumed, not redefined.

## Relationship To ADR-0099

ADR-0099 binds the canonical resolution vocabulary and requires new terms to enter through their own ADRs.

This ADR admits the following terms:

```text
Candidate

Candidate Set

Admission

Outcome
```

Candidate and Candidate Set are defined at §5.1 and §5.2.

Those definitions are the admitting definitions.

Discovery, Selection, Resolution, Filtering, Freeze and Replay retain their ADR-0099 meanings.

The Resolution defined by this ADR is the pipeline realisation of the ADR-0099 Resolution notion.

No second Resolution concept is introduced.

## Relationship To ADR-0100

ADR-0100 constrains identity architecture.

A5 prohibits a generic Trait-to-Identity resolution mechanism.

ADR-0104 introduces no generic identity-resolution mechanism and no candidate-side identity indirection.

Candidates carry identities formed under ADR-0101 and ADR-0100.

Resolution validates selected identities.

It does not introduce identity-resolution mechanisms.

## Relationship To ADR-0006

ADR-0006 owns registry version compatibility.

Compatibility participates in Selection and Admission as a consumed surface.

ADR-0104 defines no compatibility semantics.

## Positioning

```text
Candidate production       ADR-0102 Matching, ADR-0103 Resource Filtering
Candidate, Candidate Set   this ADR (§5.1, §5.2, §7)
Selection                  this ADR (§5.3, §8)
Resolution                 this ADR (§5.4, §9)
Admission                  this ADR (§5.5, §10)
Outcome                    this ADR (§5.6, §12)
Scheduling                 ownership received by this ADR; model deferred (§15)
```

---

# 16. Relationship To ADR-0101

ADR-0101 owns:

```text
Plugin

Manifest

Distribution

Identity

Registration
```

ADR-0104 consumes these concepts.

ADR-0104 does not redefine them.

ADR-0101 §13 positions are consumed as binding inputs:

```text
Resolution success is not guaranteed (13.1)

No Resolve-or-Fail mandate (13.2)

Outcome classes: Resolved, Fabricated, Deferred, Failed (13.3)

Fabricated identities must remain distinguishable
    from resolved identities (13.4)
```

The FB-3 disposition is recorded at §11.5.

---

# 17. Relationship To ADR-0102

ADR-0102 owns:

```text
Capability

Trait

Matching
```

ADR-0104 consumes matching outputs.

ADR-0104 does not redefine matching.

---

# 18. Relationship To ADR-0103

ADR-0103 owns:

```text
Resource

Observation

Filtering

Freshness
```

ADR-0104 consumes filtering outputs.

ADR-0104 does not redefine resources.

ADR-0103 §13A, §14, §14.1 and §14.2 grant to ADR-0104:

```text
What enters frozen selection composition

What constitutes replay evidence

Unrealised and realised candidate sets

Rehydration

Collection semantics
```

ADR-0104 accepts those grants.

Pipeline trust and governance-consequence ownership remains with ADR-0105 (ADR-0103 §14.1).

Replay identity remains owned by ADR-0096 (ADR-0103 §14.2).

---

# 19. Relationship To ADR-0105

ADR-0105 owns:

```text
Trust

Integrity

Governance Consequences
```

ADR-0104 provides participation surfaces only.

---

# 20. Relationship To ADR-0106

ADR-0106 owns:

```text
Query Syntax

Collection Semantics

Grammar
```

ADR-0104 defines no language surface.

---

# 21. Consequences

## Positive

Establishes:

```text
Candidate Sets

Selection

Resolution

Admission

Replayable Outcomes
```

Provides a formal consumer for ADR-0102 and ADR-0103 outputs.

---

## Negative

Introduces future governance requirements around:

```text
Outcome Taxonomy

Admission Policy

Participation Surfaces
```

---

## Consumption Inventory Guardrail

Successor implementation work shall inventory existing selection, admission, compatibility, scheduling and outcome-recording surfaces before extending them.

Existing surfaces include:

```text
Selection precedence implementation

Evaluator package and pipeline stop behaviour

Hub evaluator gating during resolution

Compatibility gate shadow mode

Distributed scheduler modules

Replay verify-equality validation

Raise-based failure recording
```

Existing surfaces are consumed or explicitly migrated.

Parallel mechanisms shall not be created.

This requirement is architectural governance only.

---

# 22. Rejected Alternatives

## RA-1

Matching = Selection

Rejected.

---

## RA-2

Selection = Resolution

Rejected.

---

## RA-3

Filtering = Selection

Rejected.

---

## RA-4

Trust Owns Resolution

Rejected.

---

## RA-5

No Candidate is not an Outcome

Rejected.

---

## RA-6

Replay Requires Different Logic

Rejected.

---

## RA-7

Candidate Sets Are Implementation Detail

Rejected.

---

## RA-8

Failure Paths Are Exceptional Architecture

Rejected.

---

# 23. Open Questions

## OQ-1

Should Candidate Sets become RegistryHub artefacts?

Deferred.

---

## OQ-2

What outcome taxonomy should be standardised?

Deferred.

---

## OQ-3

How should Admission policies be represented?

Deferred.

---

## OQ-4

How should Scheduling be governed?

Deferred.

---

## OQ-5

What trust participation interfaces are required?

Deferred.

---

## OQ-6

How should unresolved candidate ties be represented?

Tie behaviour shall compose with the ADR-0096 requirement of a deterministic winner with a recorded tie-break.

Recording the tie-break with the frozen selection is consistent with that requirement.

Deferred.

---

## OQ-7

What precedence ordering governs the selection policy layers (§8.5)?

Precedence must be resolved and frozen before registry-candidate progression is deterministic (§11.4).

Distinct from OQ-6, which concerns ties within a resolved policy.

Deferred.

---

# 24. Outcome

The architecture adopts:

```text
Candidate

Candidate Set

Selection

Resolution

Admission

Outcome
```

as first-class architectural concepts.

Failure outcomes are architectural outcomes.

Determinism and replayability are mandatory.

Trust participation is acknowledged.

Trust ownership remains external.

Scheduling is explicitly recognised and explicitly deferred.

ADR-0104 establishes the architectural foundation for decision production while remaining separate from Identity, Capability, Resource, Trust and Language concerns.

---

**Filed:** Plugin Architecture Programme (ADR-D — Resolution, Selection, Admission & Candidate Sets), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0104-RATIFICATION-01, 2026-10-27. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-15 applied) and amendment review (PASS); added to the architectural baseline. ADR-0105–ADR-0106 shall consume ADR-0104 as foundational guidance.
