# ECOS-F Shared Understanding

# IA-05 - Understanding & Evaluation Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the runtime execution model used to transform Knowledge into Understanding.

This contract establishes:

- Understanding execution flow
- Understanding Working Sets
- Perspective participation
- Lens participation
- Knowledge reattribution
- Understanding Provider responsibilities
- Understanding Result contracts
- Engram construction boundaries
- Multi-result understanding
- Understanding Signals
- Non-mutation rules

This contract does not define:

- Perspective definitions
- Lens definitions
- Assertion structure
- Engram structure
- Registry storage
- Persistence
- Governance disposition
- Stimulus policy evaluation

These remain owned by existing Shared Understanding documents and later implementation contracts.

---

# 1. Foundational Principles

## 1.1 Understanding Principle

Understanding is a process.

Understanding is not:

- Knowledge
- A Record
- An Assertion
- A Relationship
- An Engram

Understanding is a governed execution process operating over existing Knowledge.

---

## 1.2 Architectural Triad

The architecture distinguishes:

```text
Assertions
    =
    What is known

Perspective
    =
    Why understanding occurs

Lens
    =
    How understanding occurs

Engram
    =
    What is understood
```

---

## 1.3 Understanding Output Principle

Understanding never produces Knowledge directly.

Understanding produces:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

from which Engrams may subsequently be constructed.

---

# 2. Understanding Runtime Model

## 2.1 Understanding Flow

```text
Knowledge Inputs

↓

Perspective

↓

Initial Working Set

↓

Lens Chain

↓

Reattribution

↓

Selection Strategy

↓

Provider Input Package

↓

Understanding Provider

↓

Understanding Result

↓

Engram Construction

↓

Engram Candidate

↓

Lattice Core

↓

Persistence / Governance
```

---

## 2.2 Understanding Event

An Understanding Event represents a specific execution instance of Understanding.

It combines:

```text
Inputs
Perspective
Lens Chain
Reasoning Goal
Strategy
Provider
```

and produces:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

---

## 2.3 Understanding Event Identity

An Understanding Event is an execution artefact.

It is not:

```text
Registry Artefact
Knowledge Artefact
Governance Artefact
```

---

# 3. Perspective Participation

## 3.1 Perspective Role

Perspective defines:

```text
Why understanding occurs.
```

---

## 3.2 Selection Role

Perspective primarily influences:

```text
Knowledge Selection
```

rather than Understanding execution itself.

---

## 3.3 Perspective Behaviour

A Perspective may:

- Include knowledge
- Exclude knowledge
- Prioritise domains
- Establish understanding intent

A Perspective does not directly modify Assertions, Relationships or Engrams.

---

# 4. Lens Participation

## 4.1 Lens Role

Lenses define:

```text
How understanding occurs.
```

---

## 4.2 Lens Chain

A Perspective assembles one or more Lenses into an ordered Lens Chain.

Order forms part of understanding behaviour.

Examples:

```text
Family → Travel
```

and

```text
Travel → Family
```

are valid but distinct understandings.

---

## 4.3 Lens Behaviour

A Lens receives:

```text
Understanding Working Set
```

and emits:

```text
Reattributed Understanding Working Set
```

---

## 4.4 Lens Output

Lenses may adjust:

```text
Relevance
Visibility
Priority
Interpretive Weight
Narrative Importance
Relationship Interest
```

within the Understanding Working Set.

---

# 5. Knowledge Reattribution Principle

## 5.1 Core Principle

Lenses do not mutate Knowledge.

Lenses create a temporary interpretive context.

---

## 5.2 Interpretive Context Principle

Understanding operates by creating a temporary viewpoint over Knowledge Artefacts.

Knowledge Artefacts remain unchanged.

Perspective and Lens Chains affect:

```text
How Knowledge is viewed
```

not:

```text
What Knowledge is
```

---

## 5.3 Lens Analogy

A Lens behaves similarly to:

```text
Colour Filters
Prisms
Fish-Eye Lenses
```

which alter observation without altering reality.

---

# 6. Understanding Working Set

## 6.1 Purpose

The Understanding Working Set is the execution surface over which Lenses operate.

---

## 6.2 Working Set Characteristics

The Understanding Working Set:

```text
is temporary
is execution-scoped
is non-authoritative
is reconstructable
```

---

## 6.3 Working Set Contents

The Working Set contains references to:

```text
Assertions
Relationships
Engrams
Relationship Assertions
```

alongside Understanding attribution state.

---

## 6.4 Working Set State

Examples include:

```text
Relevance
Priority
Visibility
Interpretive Weight
Narrative Importance
Selection Eligibility
```

---

## 6.5 Non-Knowledge Rule

The Understanding Working Set shall not modify:

```text
Assertions
Relationships
Engrams
Confidence
Trust
```

directly.

---

# 7. Selection Strategy

## 7.1 Purpose

Selection Strategy determines which knowledge enters Provider execution.

---

## 7.2 Runtime Ownership

Selection Strategy is owned by the runtime.

Selection Strategy is not owned by the Understanding Provider.

---

## 7.3 Selection Behaviour

Selection may use:

```text
Top N
Weighted Selection
Priority Selection
Window Selection
```

or other future strategies.

---

## 7.4 Provider Boundary

The Understanding Provider receives only the selected subset.

It does not determine selection.

---

# 8. Understanding Provider Contract

## 8.1 Purpose

The Understanding Provider performs synthesis.

---

## 8.2 Provider Input Package

The Provider receives:

```text
Reasoning Goal
Understanding Strategy
Perspective
Lens Chain Identity
Selected Knowledge
Understanding Context
System Prompt
```

---

## 8.3 Provider Scope

The Provider may:

```text
Interpret
Explain
Connect
Summarise
Synthesize
```

knowledge.

---

## 8.4 Provider Restrictions

The Provider shall not:

```text
Persist Knowledge
Persist Engrams
Mutate Lattice
Mutate Assertions
Mutate Relationships
```

---

# 9. Understanding Result

## 9.1 Purpose

The Understanding Result is the output of Provider execution.

---

## 9.2 Structured Result Requirement

Understanding Results must be structured.

Narrative-only results are insufficient.

The result must be ingestible by the Understanding Runtime.

---

## 9.3 Understanding Result Structure

```text
Understanding Result

├─ Interpretation
├─ Explanation

├─ Understanding Candidates
│    ├─ Assertion Candidates
│    ├─ Relationship Candidates
│    └─ Metadata Candidates

├─ Understanding Signals

├─ Attribution References

└─ Provider Metadata
```

---

## 9.4 Interpretation

Interpretation contains the Understanding narrative produced by synthesis.

---

## 9.5 Explanation

Explanation contains supporting reasoning and explanatory context.

---

## 9.6 Attribution References

Understanding Results should identify:

```text
Supporting Assertions
Supporting Relationships
Supporting Engrams
```

used during synthesis.

---

# 10. Understanding Candidates

## 10.1 Purpose

Candidates represent possible future knowledge.

---

## 10.2 Candidate Types

Examples include:

```text
Assertion Candidates
Relationship Candidates
Metadata Candidates
Classification Candidates
```

---

## 10.3 Candidate Behaviour

Candidates are proposals.

Candidates do not automatically become Knowledge.

---

# 11. Understanding Signals

## 11.1 Purpose

Signals describe observations about understanding execution.

---

## 11.2 Signal Principle

Signals describe utilisation.

Signals do not directly modify Knowledge.

---

## 11.3 Example Signals

Examples include:

```text
AssertionSelected
AssertionUsed
AssertionCentralToInterpretation

RelationshipUsed
RelationshipCentralToInterpretation

EngramReferenced
EngramExpanded

CoOccurrenceObserved

InterpretationSupport
```

---

## 11.4 Signal Semantics

Signals express:

```text
Usage
Prominence
Reference
Co-occurrence
Attribution
```

not:

```text
Mutation
```

---

# 12. Understanding Non-Mutation Principle

## 12.1 Core Principle

Understanding never directly mutates:

```text
Assertions
Relationships
Engrams
Confidence
Trust
Decay
Relationship Strength
Preference Values
```

---

## 12.2 Signal Boundary

Understanding emits Signals.

Signals may subsequently be evaluated by external policy systems.

---

## 12.3 Stimulus Boundary

Interpretation of Signals belongs to:

```text
Stimulus surfaces
Policy engines
Governance processes
```

not Understanding.

---

# 13. Engram Construction

## 13.1 Purpose

Engram Construction transforms Understanding Results into Engram Candidates.

---

## 13.2 Engram Inputs

Engram construction consumes:

```text
Understanding Results
Understanding Event
Source Knowledge
Perspective Information
Lens Information
```

---

## 13.3 Engram Construction Responsibilities

Examples include:

```text
Provenance Generation
Attribution Generation
Lineage Generation
Source Knowledge Recording
Provider Recording
```

---

## 13.4 Ownership

Engram construction is distinct from Understanding synthesis.

---

# 14. Understanding Result Is Not Engram

## 14.1 Core Principle

An Understanding Result is not an Engram.

---

## 14.2 Distinction

Understanding Result:

```text
Transient
Execution Scoped
Synthesis Output
```

Engram:

```text
Persistent
Understanding Artefact
Knowledge Referencing
```

---

# 15. Multi-Result Understanding

## 15.1 Future Compatibility Principle

The architecture explicitly permits Engrams constructed from multiple Understanding Results.

---

## 15.2 Example

```text
Understanding Result A
    Family Perspective

+

Understanding Result B
    Finance Perspective

+

Understanding Result C
    Governance Perspective

↓

Single Engram
```

---

## 15.3 Architectural Consequence

Understanding synthesis remains unchanged.

Aggregation occurs during Engram construction.

---

# 16. Provider Provenance

## 16.1 Provider Recording

Provider metadata should be captured.

Examples include:

```text
Provider
Model
Version
Timestamp
Execution Characteristics
```

---

## 16.2 Purpose

Provider provenance supports:

```text
Audit
Explanation
Historical Reconstruction
```

---

## 16.3 Non-Dependency Principle

Provider availability is not required for future reconstruction.

Provider metadata is informative rather than authoritative.

---

# 17. Relationship To Lattice Core

## 17.1 Ownership Boundary

Understanding creates:

```text
Understanding Results
Candidates
Signals
Engram Candidates
```

---

## 17.2 Lattice Core Responsibilities

Lattice Core owns:

```text
Validation
Persistence
Governance
Materialisation
Lifecycle
Reference Resolution
```

---

## 17.3 Persistence Principle

Understanding generates.

Lattice persists.

---

# Current Position Summary

```text
Perspective
    =
    Why Understanding Occurs

Lens
    =
    How Understanding Occurs

Working Set
    =
    Temporary Interpretive Context

Understanding
    =
    Synthesis Process

Understanding Result
    =
    Structured Synthesis Output

Engram
    =
    Persistent Understanding Artefact

Signals
    =
    Observations

Candidates
    =
    Proposed Knowledge

Understanding
    =
    Non-Mutating
```

# IA-05 Findings

### IA-05.1

Understanding operates on an Understanding Working Set rather than directly modifying Knowledge Artefacts.

### IA-05.2

Perspective influences Knowledge selection.

### IA-05.3

Lens Chains perform temporary Knowledge reattribution.

### IA-05.4

Knowledge remains unchanged throughout Understanding execution.

### IA-05.5

The Understanding Provider consumes selected knowledge and context supplied by the runtime.

### IA-05.6

Understanding Results are structured execution artefacts.

### IA-05.7

Understanding Results and Engrams are distinct architectural concepts.

### IA-05.8

Understanding may generate Candidates and Signals but does not directly mutate Knowledge.

### IA-05.9

Signals describe utilisation and attribution rather than mutations.

### IA-05.10

Engram construction is an architectural stage separate from Understanding synthesis.

### IA-05.11

The architecture explicitly permits future multi-result Understanding and Engram aggregation.

### IA-05-O1

Formal Understanding Result schema remains implementation-defined.

### IA-05-O2

The full Understanding Signal catalogue remains open.

### IA-05-O3

Engram Builder implementation structure remains open.

### IA-05-O4

Provider-specific execution characteristics remain implementation-defined.


# Acceptance Criteria

## IA-05-AC1 - Understanding Working Set

The implementation shall provide an Understanding Working Set capable of:

- Referencing Assertions
- Referencing Relationships
- Referencing Relationship Assertions
- Referencing Engrams
- Storing temporary understanding attribution state

The Working Set shall be execution-scoped and non-persistent.

---

## IA-05-AC2 - Knowledge Reattribution

A Lens Chain shall operate over the Understanding Working Set rather than directly modifying Knowledge Artefacts.

A Lens shall be capable of adjusting:

- Relevance
- Priority
- Visibility
- Interpretive Weight
- Narrative Importance

without mutating underlying Assertions, Relationships or Engrams.

---

## IA-05-AC3 - Perspective Driven Selection

A Perspective shall influence initial Knowledge selection.

Implementations shall demonstrate that different Perspectives may legitimately produce different Working Sets from the same underlying Knowledge Fabric.

---

## IA-05-AC4 - Runtime Owned Selection

The runtime shall determine the final Provider Input Package.

The Understanding Provider shall not determine:

- Working Set membership
- Knowledge selection
- Lens execution
- Knowledge prioritisation

---

## IA-05-AC5 - Provider Contract

An Understanding Provider shall accept:

- Selected Knowledge
- Understanding Context
- Perspective
- Reasoning Goal
- Understanding Strategy

and return a structured Understanding Result.

---

## IA-05-AC6 - Structured Understanding Result

Understanding Results shall be machine-readable and suitable for ingestion by Engram Construction.

Narrative-only outputs shall not satisfy this requirement.

The Understanding Result shall support:

- Interpretation
- Explanation
- Understanding Candidates
- Understanding Signals
- Attribution References
- Provider Metadata

---

## IA-05-AC7 - Attribution Preservation

Understanding Results shall preserve references to supporting Knowledge Artefacts.

Implementations shall be able to identify:

- Supporting Assertions
- Supporting Relationships
- Supporting Engrams

for generated interpretations and candidates.

---

## IA-05-AC8 - Engram Construction Boundary

Understanding Results and Engrams shall remain distinct architectural concepts.

Implementations shall demonstrate a separate Engram Construction stage.

The Understanding Provider shall not directly create persisted Engrams.

---

## IA-05-AC9 - Non-Mutation Principle

Understanding execution shall not directly mutate:

- Assertions
- Relationships
- Engrams
- Confidence values
- Trust values
- Relationship strengths
- Decay values
- Preference values

during Understanding execution.

---

## IA-05-AC10 - Signal Generation

An Understanding Event shall emit Understanding Signals describing execution behaviour.

Implementations shall demonstrate emission of signals for:

- Knowledge usage
- Knowledge prominence
- Relationship usage
- Attribution
- Co-occurrence

or equivalent categories.

---

## IA-05-AC11 - Signal Isolation

Understanding Signals shall not directly modify Knowledge Artefacts.

Signal interpretation and mutation decisions shall occur outside the Understanding subsystem.

---

## IA-05-AC12 - Multi-Result Compatibility

The architecture shall support future aggregation of multiple Understanding Results into a single Engram.

Implementations need not provide aggregation initially, but the Understanding Result and Engram Construction contracts shall not prevent this capability.

---

## IA-05-AC13 - Provider Provenance

Provider execution metadata shall be recorded as part of Understanding Result provenance.

Metadata should include:

- Provider identity
- Model identity
- Version information where available
- Execution timestamp

where such information can reasonably be obtained.

---

## IA-05-AC14 - Reconstructability

An Understanding Event shall retain sufficient information to allow:

- Understanding review
- Attribution review
- Provenance inspection
- Engram lineage analysis

without requiring direct mutation of source Knowledge Artefacts.

---

## IA-05-AC15 - Separation of Responsibilities

Implementations shall demonstrate the following responsibility boundaries:

Understanding:
    Creates Understanding Results,
    Candidates and Signals

Engram Construction:
    Creates Engram Candidates

Lattice Core:
    Validates, governs and persists artefacts

No subsystem shall assume responsibilities allocated to another subsystem by this contract.


## IA-05-AC16 - Interpretive Context Principle

Implementations shall demonstrate that Perspectives and Lens Chains alter interpretation rather than underlying Knowledge.

Given the same set of Knowledge Artefacts:

- Different Perspectives may produce different valid Understanding Results.
- Different Lens Chains may produce different valid Understanding Results.
- Source Knowledge shall remain unchanged throughout execution.

This behaviour is considered a fundamental characteristic of Understanding within ECOS-F.lets
