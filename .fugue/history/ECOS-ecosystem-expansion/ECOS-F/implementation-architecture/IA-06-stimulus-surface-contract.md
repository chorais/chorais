# ECOS-F Shared Understanding

# IA-06 - Stimulus Surface Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how observations enter, traverse and are exposed within the Lattice ecosystem.

This contract establishes:

- Stimulus Events
- Stimulus Event hierarchy
- Stimulus emission
- Stimulus observation
- Stimulus sources
- Stimulus categories
- Stimulus delivery expectations

This contract explicitly excludes:

- Aggregation
- Evolution State
- Evolution Evidence
- Evolution Candidates
- Pattern Analysis

This contract intentionally does not define:

- Knowledge Evolution
- Confidence mutation
- Trust mutation
- Relationship strengthening policies
- Decay policies
- Maturity policies
- Governance decisions
- Knowledge mutation

These concerns belong to IA-07 Knowledge Evolution.

---

# 1. Foundational Principles

## 1.1 Observation Principle

Stimulus records that something occurred.

Stimulus does not determine what that occurrence means.

---

## 1.2 Observation Before Meaning

Stimulus owns:

```text
What happened
```

Stimulus does not own:

```text
Why it matters
```

---

## 1.3 Lattice Scope Principle

This contract defines Stimulus behaviour for Lattice only.

It does not define:

```text
Chorais Event Models
Scena Event Models
Platform Event Convergence
```

Future convergence remains an explicit future concern.

---

# 2. Stimulus Surface

## 2.1 Purpose

The Stimulus Surface provides an observation layer over Lattice activity.

---

## 2.2 Responsibilities

The Stimulus Surface is responsible for:

```text
Event Acceptance
Event Observation
Event Publication
Event Exposure
```


Aggregation and evolution-oriented state
management belong to Knowledge Evolution
(IA-07) and are explicitly outside the
scope of the Stimulus Surface. 

---

## 2.3 Non-Responsibilities

The Stimulus Surface does not perform:

```text
Knowledge Mutation
Confidence Evaluation
Trust Evaluation
Decay Evaluation
Governance Evaluation
```

---

# 3. Stimulus Event Principles

## 3.1 Stimulus Event

A Stimulus Event is an immutable observation.

---

## 3.2 Immutability Principle

Stimulus Events shall not be modified after emission.

Additional information shall be represented as:

```text
New Stimulus Events
Derived Stimulus Events
```

rather than mutation of existing events.

---

## 3.3 Observation Principle

Stimulus Events record:

```text
The occurrence of an observation
```

They do not represent:

```text
Knowledge
Truth
Authority
Governance
```

---

# 4. Stimulus Event Contract

## 4.1 Canonical Structure

```text
Stimulus Event

├─ Event Id
├─ Event Type
├─ Event Category
├─ Source
├─ Subjects[]
├─ Timestamp
├─ Context
├─ Magnitude (Optional)
├─ Metadata
└─ Provenance
```

---

## 4.2 Subjects

Stimulus Events may reference one or more subjects.

Examples:

```text
Assertion

Relationship

Relationship Assertion

Engram
```

---

## 4.3 Multiple Subject Support

Multiple subjects are first-class behaviour.

Example:

```text
CoOccurrenceObserved

Subjects:
    Assertion A
    Assertion B
```

---

## 4.4 Magnitude

Stimulus Events may optionally carry:

```text
Magnitude
```

representing:

```text
Contribution
Prominence
Intensity
Weight
```

as observed by the emitter.

Magnitude shall not be interpreted by the Stimulus Surface.

---

# 5. Stimulus Categories

## 5.1 Purpose

Stimulus Categories group related event families.

---

## 5.2 Usage Category

Examples:

```text
AssertionUsed
AssertionRetrieved
RelationshipReferenced
EngramReferenced
```

---

## 5.3 Interpretation Category

Examples:

```text
AssertionSelected
AssertionCentralToInterpretation
RelationshipCentralToInterpretation
InterpretationSupport
CoOccurrenceObserved
```

---

## 5.4 Lifecycle Category

Examples:

```text
EngramMaterialised
EngramRehydrated
EngramArchived
KnowledgeReviewed
```

---

## 5.5 Review Category

Examples:

```text
Challenged
Corroborated
Reviewed
```

---

## 5.6 Evolution Category

Reserved for future Knowledge Evolution integration.

Ownership remains IA-07.

---

# 6. Stimulus Event Hierarchy

## 6.1 Base Event

All stimulus events derive from:

```text
StimulusEvent
```

---

## 6.2 Derived Event Families

Examples:

```text
UsageStimulusEvent

InterpretationStimulusEvent

LifecycleStimulusEvent

ReviewStimulusEvent
```

---

## 6.3 Extensibility

Additional event families may be introduced without modification of the base contract.

---

# 7. Stimulus Sources

## 7.1 Source Principle

Stimulus Sources emit observations.

Stimulus Sources should not depend upon the existence of the Stimulus Surface.

---

## 7.2 Decoupling Principle

Emitters describe observations.

The Stimulus Surface consumes observations.

Neither side shall require intimate knowledge of the other.

---

## 7.3 Typical Sources

Examples include:

```text
Understanding Runtime

Query Runtime

Discovery Runtime

Lifecycle Runtime

Relationship Runtime

Engram Runtime
```

---

# 8. Understanding Runtime Integration

## 8.1 Purpose

Understanding is a major producer of Stimulus Events.

---

## 8.2 Understanding Emitters

Examples:

```text
AssertionSelected

AssertionCentralToInterpretation

RelationshipUsed

RelationshipCentralToInterpretation

InterpretationSupport

CoOccurrenceObserved
```

---

## 8.3 IA-05 Connection

Understanding Signals defined in IA-05 are emitted through the Stimulus Surface.

---

# 9. Event Delivery Model

## 9.1 Advisory Observation Principle

Stimulus Events represent observations.

They do not represent authoritative state transitions.

---

## 9.2 Reliability Principle

The architecture shall not assume guaranteed delivery of Stimulus Events.

---

## 9.3 Loss Tolerance Principle

Stimulus processing shall tolerate:

```text
Missed Events
Delayed Events
Duplicated Events
```

without compromising Knowledge correctness.

---

## 9.4 Knowledge Independence

Knowledge validity shall never depend upon successful Stimulus delivery.


---

## 9.5 Durability Principle

The Stimulus Surface provides no architectural guarantee regarding retention or persistence of Stimulus Events.

Stimulus Events may be transient.

Consumers requiring durability are responsible for their own persistence strategies.

Examples include:

```text
Evolution State
Evolution Evidence
Evolution Candidates
```

which remain outside the ownership of the Stimulus Surface.

---

# 10. Evolution Boundary

## 10.1 Purpose

Stimulus Events may be consumed by Knowledge Evolution.

The Stimulus Surface does not perform aggregation, persistence or pattern evaluation.

---

## 10.2 Consumption Principle

Consumers may observe, retain, aggregate or discard Stimulus Events according to their own requirements.

The Stimulus Surface remains agnostic to these behaviours.

---

## 10.3 Ownership Boundary

Examples of concerns owned by Knowledge Evolution include:

```text
Aggregation
Usage Tracking
Challenge Tracking
Corroboration Tracking
Evolution State
Evolution Evidence
Evolution Candidates
```

---

## 10.4 Separation Principle

The Stimulus Surface records observations.

Knowledge Evolution interprets observations.

---

# 11. Observation vs Evolution Boundary

## 11.1 Core Principle

The Stimulus Surface stops at observation.

---

## 11.2 Ownership Boundary

Stimulus owns:

```text
Observation
Publication
Exposure
```

Knowledge Evolution owns:

Aggregation
Interpretation
Reinforcement
Decay
Maturity
Confidence Evolution
Trust Evolution
Evolution State
Evolution Evidence
Evolution Candidates

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity appears in the list above under
> Knowledge Evolution, but per Authority Determination ACA-07 D-2, Maturity is owned by Engram
> Lifecycle & Maturity (IA-08), which is authoritative for Maturity and Dissonance. Knowledge
> Evolution may provide Evidence, Signals and Inputs to Maturity evaluation only, and shall not own
> Maturity. IA-07 has been reconciled accordingly; this note records the correction here.

---

## 11.3 Explicit Separation

Stimulus Events shall not directly modify:

```text
Assertions
Relationships
Engrams
Confidence
Trust
Maturity
```

---

# 12. Future Compatibility

## 12.1 Extensibility Principle

Additional Stimulus Categories and Event Families may be introduced without revising the base event contract.

---

## 12.2 Cross-System Considerations

Potential future platform-wide event convergence remains explicitly outside the scope of IA-06.

---

# Current Position Summary

```text
Stimulus
    =
    Observation

Stimulus Event
    =
    Immutable Observation

Stimulus Source
    =
    Observation Producer

Stimulus Surface
    =
    Observation Layer

Aggregation
    =
    Evolution Concern

Stimulus Surface
    =
    Observation Only
    
Meaning
    =
    Not Owned By Stimulus

Knowledge Evolution
    =
    Separate Concern
```

# IA-06 Findings

### IA-06.1

Stimulus Events are immutable observations.

### IA-06.2

Stimulus Events may reference one or more subjects.

### IA-06.3

Stimulus Events may optionally contain Magnitude information.

### IA-06.4

Stimulus Categories organise event families without affecting event semantics.

### IA-06.5

Understanding Runtime is a first-class Stimulus emitter.

### IA-06.6

Stimulus delivery is advisory and loss tolerant.

### IA-06.7

Aggregation, correlation and pattern analysis are owned by Knowledge Evolution and not the Stimulus Surface.

### IA-06.8

Knowledge correctness does not depend upon Stimulus delivery.

### IA-06.9

Stimulus ownership ends at observation.

### IA-06.10

Interpretation of Stimulus Events belongs to Knowledge Evolution and not the Stimulus Surface.

### IA-06.11

The Stimulus Surface makes no durability guarantees regarding Stimulus Events.

### IA-06.12

Consumers requiring durable behavioural state are responsible for their own persistence.


### IA-06.13

Stimulus Events are transient observations and are not intended to function as durable behavioural history.

### IA-06.14

Persistence of behavioural history, aggregates or evolution evidence is the responsibility of Knowledge Evolution consumers.

# Open Questions

### IA-06-O1

Formal event family schemas remain implementation-defined.

### IA-06-O2

Stimulus source registration and discovery mechanisms remain implementation-defined.


### IA-06-O3

Stimulus persistence and retention strategies remain implementation-defined.

### IA-06-FC1

Potential future convergence of Lattice Stimulus Events with Chorais and Scena event systems remains an explicit future concern.

# Acceptance Criteria

## IA-06-AC1 - Stimulus Surface Availability

The implementation shall provide a Stimulus Surface capable of accepting and exposing Stimulus Events emitted by Lattice subsystems.

---

## IA-06-AC2 - Immutable Event Contract

Stimulus Events shall be immutable after emission.

Implementations shall demonstrate that additional information is represented through:

- New Events
- Derived Events
- Aggregated Events

rather than mutation of existing events.

---

## IA-06-AC3 - Canonical Event Structure

All Stimulus Events shall expose:

```text
Event Id
Event Type
Event Category
Source
Subjects
Timestamp
```

Optional fields may include:

```text
Magnitude
Context
Metadata
Provenance
```

---

## IA-06-AC4 - Multiple Subject Support

Stimulus Events shall support one or more subjects.

Implementations shall demonstrate support for observations involving:

- Single artefacts
- Multiple Assertions
- Multiple Relationships
- Mixed Knowledge Artefact references

within a single Stimulus Event.

---

## IA-06-AC5 - Event Family Hierarchy

Implementations shall support inheritance or equivalent composition from the base:

```text
StimulusEvent
```

contract.

Event families shall be independently extensible.

---

## IA-06-AC6 - Source Decoupling

Stimulus emitters shall not require direct knowledge of:

- Stimulus storage
- Stimulus aggregation
- Evolution policies
- Stimulus consumers

to emit events.

---

## IA-06-AC7 - Understanding Runtime Integration

The Understanding Runtime shall be capable of emitting Stimulus Events.

Implementations shall demonstrate emission of events equivalent to:

```text
AssertionSelected
InterpretationSupport
RelationshipUsed
CoOccurrenceObserved
```

or functionally equivalent observations.

---

## IA-06-AC8 - Advisory Delivery Model

The architecture shall not depend upon guaranteed Stimulus Event delivery.

Implementations shall tolerate:

- Missed events
- Delayed events
- Replayed events
- Duplicate events

without compromising Knowledge correctness.

---

## IA-06-AC9 - Knowledge Independence

Loss of Stimulus Events shall not:

- Corrupt Knowledge
- Corrupt Assertions
- Corrupt Relationships
- Corrupt Engrams

The Knowledge Fabric shall remain valid independently of Stimulus processing.

---

## IA-06-AC10 - Evolution Separation

Implementations shall demonstrate that aggregation, correlation and pattern analysis occur outside the Stimulus Surface.

---

## IA-06-AC11 - Consumer Autonomy

Stimulus consumers shall be able to persist, aggregate or ignore Stimulus Events according to their own requirements.

---

## IA-06-AC12 - Durability Independence

The Stimulus Surface shall operate correctly without any requirement to persist Stimulus Events.

Consumers requiring durable state shall provide their own persistence mechanisms.

---

## IA-06-AC13 - Magnitude Support

The Stimulus Event contract shall support optional Magnitude values.

Implementations shall demonstrate that Magnitude:

- May be provided by emitters
- May be omitted entirely
- Does not alter the immutability of the event

---

## IA-06-AC14 - Observation Boundary

The Stimulus Surface shall stop at observation.

Implementations shall demonstrate that Stimulus processing does not directly:

- Change confidence
- Change trust
- Change maturity
- Change decay state
- Change relationship strength

---

## IA-06-AC15 - IA-07 Separation

Knowledge Evolution behaviour shall not be implemented within the Stimulus Surface.

The Stimulus Surface shall emit observations.

Knowledge Evolution shall consume observations.

---

## IA-06-AC16 - Subject Correlation

Implementations shall support events involving multiple artefacts and their correlation.

Examples include:

```text
CoOccurrenceObserved

Assertion A
Assertion B
```

and

```text
RelationshipUsed

Relationship X
Assertion A
Assertion B
```

---

## IA-06-AC17 - Extensibility

New Stimulus Event Families shall be introducible without modification to the base Stimulus Event contract.

---

## IA-06-AC18 - Stimulus Surface Scope

Implementations shall demonstrate that the Stimulus Surface operates solely as a Lattice concern.

No dependency shall exist on:

```text
Chorais Runtime Events
Scena Execution Events
Cross-System Event Convergence
```

as part of IA-06 implementation.

Future event-model convergence remains outside the scope of this contract.

---

## IA-06-AC19 - Observation Traceability

Every Stimulus Event shall identify:

- The emitting source
- The observed subject(s)
- The observation type
- The observation timestamp

sufficient to support:

- Observation Review
- Traceability
- Consumer Processing

---

## IA-06-AC20 - Observation-Only Principle

Implementations shall demonstrate the architectural distinction:

```text
Stimulus
    = Observation

Knowledge Evolution
    = Interpretation Of Observation
```

No Stimulus Event shall inherently convey meaning, policy or mutation intent.

---

## IA-06-AC21

The Stimulus Surface shall not create, persist or manage Evolution State.

## IA-06-AC22

The Stimulus Surface shall not create, persist or manage Evolution Evidence.

## IA-06-AC23

The Stimulus Surface shall not create, persist or manage Evolution Candidates.

---


# Appendix A - Stimulus Event Schema Examples

## A.1 Base Stimulus Event

Conceptual schema:

```text
StimulusEvent

├─ EventId
├─ EventType
├─ EventCategory
├─ Source
├─ Subjects[]
├─ Timestamp
├─ Magnitude?
├─ Context?
├─ Metadata?
└─ Provenance?
```

Example:

```yaml
eventId: stm-001

eventType: AssertionUsed

eventCategory: Usage

source: UnderstandingRuntime

subjects:
  - assertion://customer/alice

timestamp: 2026-11-17T09:30:42Z

magnitude: 0.75
```

---

## A.2 Interpretation Stimulus Event

Generated during Understanding execution.

```yaml
eventId: stm-002

eventType: AssertionCentralToInterpretation

eventCategory: Interpretation

source: UnderstandingRuntime

subjects:
  - assertion://family/alice-present
  - assertion://family/holiday-spain

timestamp: 2026-11-17T09:31:01Z

magnitude: 0.93

context:
  understandingEvent: ue-1024
  perspective: family
```

Interpretation:

```text
These assertions were highly influential in the Understanding Result.
```

---

## A.3 Co-Occurrence Event

Demonstrates multi-subject support.

```yaml
eventId: stm-003

eventType: CoOccurrenceObserved

eventCategory: Interpretation

source: UnderstandingRuntime

subjects:
  - assertion://family/alice
  - assertion://family/bob
  - assertion://location/spain

timestamp: 2026-11-17T09:31:05Z

magnitude: 0.81
```

Interpretation:

```text
These artefacts repeatedly appeared together
during understanding execution.
```

---

## A.4 Relationship Usage Event

```yaml
eventId: stm-004

eventType: RelationshipReferenced

eventCategory: Usage

source: QueryRuntime

subjects:
  - relationship://family/parent-of

timestamp: 2026-11-17T10:00:00Z
```

---

## A.5 Review Event

```yaml
eventId: stm-005

eventType: Challenged

eventCategory: Review

source: GovernanceRuntime

subjects:
  - assertion://security/platform-approved

timestamp: 2026-11-17T11:15:00Z

metadata:
  reason: ContradictoryEvidence
```

---

## A.6 Lifecycle Event

```yaml
eventId: stm-006

eventType: EngramRehydrated

eventCategory: Lifecycle

source: LifecycleRuntime

subjects:
  - engram://family/holiday-2026

timestamp: 2026-11-17T14:15:45Z
```

---

### A.7 Consumer Responsibility Example

A Stimulus Event may be consumed by
any number of downstream subsystems.

Example:

```text
AssertionUsed

↓

Knowledge Evolution Consumer

↓

Evolution State
```

The Stimulus Surface neither stores nor
aggregates the event.

Any persistence remains the
responsibility of the consuming subsystem.

---

## A.8 Derived Event Chain Example - Removed



---

## A.9 Magnitude Guidance

Magnitude is optional.

Valid:

```yaml
eventType: AssertionUsed
```

---

Valid:

```yaml
eventType: AssertionUsed

magnitude: 0.82
```

---

Magnitude represents:

```text
Contribution
Prominence
Intensity
Weight
```

as reported by the emitter.

Magnitude does not imply:

```text
Importance
Trust
Confidence
Truth
```

Those interpretations remain outside the scope of IA-06.

---

## A.10 Event Family Examples

```text
StimulusEvent
│
├── UsageStimulusEvent
│    ├── AssertionUsed
│    ├── AssertionRetrieved
│    └── RelationshipReferenced
│
├── InterpretationStimulusEvent
│    ├── AssertionSelected
│    ├── InterpretationSupport
│    └── CoOccurrenceObserved
│
├── LifecycleStimulusEvent
│    ├── EngramArchived
│    ├── EngramMaterialised
│    └── EngramRehydrated
│
└── ReviewStimulusEvent
     ├── Challenged
     ├── Corroborated
     └── Reviewed
```

These examples are illustrative and do not restrict future event families.
