# CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01

**Status:** Shared Understanding Reached  
**Discussion Area:** Topic 6 - Candidate Sets, Query Surfaces & Chord Integration  
**Participants:** Authority Discussion Session  
**Purpose:** Establish a shared architectural understanding regarding Candidate Sets, query-based discovery, selection workflows and potential Chord-language impacts prior to ADR commissioning and codebase-alignment review.

---

# 1. Scope

This artefact captures the shared understanding derived during Topic 6 discussions.

It is:

```text
Pre-ADR

Non-ratified

Authority-discussion output
```

It is intended to become an evidential input to:

```text
Codebase-alignment review

ADR commissioning

Chord impact assessment

ECOS-E planning
```

This artefact focuses on:

```text
Candidate Sets

Query Surfaces

Selection Interaction

Chord Visibility

Runtime Representation

Grammar Impact
```

---

# 2. Core Determination

A new architectural concept has emerged:

```text
Candidate Set
```

Candidate Sets are the bridge between:

```text
Capability Queries

Resource Queries

Registry Discovery

Selection Policies

Runtime Resolution
```

Current shared understanding:

```text
Capability Engine
        ↓
Candidate Set
        ↓
Selection Policy
        ↓
Selected Candidate
        ↓
Resolution
        ↓
Lowered IR
```

---

# 3. Candidate Set Definition

## 3.1 Candidate Set

A Candidate Set is understood as:

```text
A collection of valid candidates
produced by a query.
```

Candidates may include:

```text
Providers

Resources

Personas

Clusters

Nodes

Future Registry Objects
```

---

## 3.2 Candidate Sets Are Not Queries

A Candidate Set is not the query itself.

A Candidate Set is:

```text
The result of executing a query.
```

Example:

```text
Query:
    capability = vector-storage

Result:
    Qdrant
    Chroma
    FutureStore
```

The resulting collection forms a Candidate Set.

---

## 3.3 Candidate Sets Are Not Selections

A Candidate Set may have many members.

Selection has not yet occurred.

Example:

```text
Candidate Set

    Qdrant
    Chroma
    FutureStore

↓

Selection Policy

↓

Qdrant
```

The selected object is distinct from the Candidate Set.

---

# 4. Candidate Set Lifecycle

## 4.1 Unrealised

A Candidate Set may exist as:

```text
Query Definition
```

without results having been obtained.

Illustrative state:

```text
Candidate Set
    Query Present
    Results Absent
```

---

## 4.2 Realised Empty

A query may execute successfully and return:

```text
No Results
```

Illustrative state:

```text
Candidate Set
    Query Present
    Results = []
```

---

## 4.3 Realised

A query executes and returns:

```text
One Or More Results
```

Illustrative state:

```text
Candidate Set
    Query Present
    Results = [A,B,C]
```

---

# 5. Rehydration

## 5.1 Rehydratable Behaviour

Current shared understanding:

Candidate Sets should be considered rehydratable artefacts.

The defining element is the query definition.

Not merely the realised members.

---

## 5.2 Query Preservation

Illustrative model:

```text
Query Definition
        ↓
Candidate Set
        ↓
Realisation
```

The query definition should remain recoverable.

This enables:

```text
Refresh

Rehydration

Federated Discovery

Replay Analysis

Runtime Evaluation
```

---

## 5.3 Historical Considerations

Current discussion recognises an important distinction between:

```text
Query Definition

and

Realised Results
```

The query may remain deterministic.

The resulting references may vary over time.

---

# 6. Candidate Sets As Runtime Variables

## 6.1 First-Class Runtime Concept

Current leaning:

Candidate Sets should be recognised as a first-class runtime concept.

---

## 6.2 Runtime Behaviour

Potential operations include:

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

No complete runtime contract is adopted.

---

## 6.3 Persistence

Current position:

Candidate Sets may be persisted.

Candidate Sets may also remain transient.

No mandatory persistence requirement is adopted.

---

# 7. Deterministic And Non-Deterministic Traversal

## 7.1 All()

Current discussion introduced:

```text
All()
```

Semantics:

```text
Traverse all realised candidates.

Ordering not guaranteed.
```

Illustrative use cases:

```text
Fan-Out

Parallel Execution

Benchmarking

Model Comparison
```

---

## 7.2 AllInOrder()

Current discussion introduced:

```text
AllInOrder()
```

Semantics:

```text
Traverse all realised candidates
using deterministic ordering.
```

Illustrative ordering sources:

```text
Namespace

Plugin Identity

Registry Identity

Resolved Reference
```

---

## 7.3 Purpose

Deterministic traversal provides:

```text
Testing

Repeatability

Replay Stability

Regression Validation
```

---

# 8. Selection Interaction

## 8.1 Candidate Sets And Selection

A Candidate Set does not imply a selected object.

Selection remains separate.

Example:

```text
Candidate Set
    ↓
Selection Policy
    ↓
Selected Candidate
```

---

## 8.2 Selection Policies

Previously established selection policies remain applicable.

Examples:

```text
Round Robin

Hash-Based

Least Loaded

Local First

Mesh First

Governance Directed
```

No new policy is introduced.

---

# 9. Candidate Sets And Chord

## 9.1 Visibility

Current discussion establishes:

```text
Candidate Sets may become visible
within Chord.
```

because they provide meaningful functionality rather than exposing runtime internals.

Illustrative examples include:

```text
Provider Discovery

Fan-Out Calls

Model Comparison

Aggregation Workflows

AB Testing
```

---

## 9.2 Developer Utility

Current position:

A visible Candidate Set must provide practical developer value.

It must not merely expose runtime implementation details.

---

## 9.3 Collection Semantics

Candidate Sets appear more closely aligned with:

```text
Collections

Lists

Maps

Result Sets
```

than with singular references.

---

# 10. Query Surfaces

## 10.1 Emerging Requirement

Discussion identified a likely need for query-style discovery operations.

Illustrative examples include:

```text
Provider Discovery

Capability Discovery

Resource Discovery

Node Discovery
```

---

## 10.2 Illustrative Pseudocode

Example discussion pattern:

```text
Find

↓

Candidate Set

↓

Map

↓

Output Set

↓

Aggregate
```

No language syntax is adopted.

The example is conceptual only.

---

# 11. Chord Surface Area

## 11.1 Architectural Principle

Current preference order:

```text
1. Runtime-only implementation

2. Existing Chord extension

3. New Chord syntax
```

---

## 11.2 Runtime First

Preference:

```text
Candidate Set functionality
should first be evaluated
as runtime behaviour.
```

before introducing language features.

---

## 11.3 Existing Constructs

Potential integration points include:

```text
uses

with

with all

aggregate

parallel

resources
```

No conclusion is adopted.

---

## 11.4 New Syntax

Potential future syntax such as:

```text
find

map

filter

query
```

remains an implementation-review concern.

No language additions are adopted by this artefact.

---

# 12. Runtime vs Language Separation

## 12.1 Candidate Set

Current leaning:

```text
Candidate Set
```

should remain the architectural and runtime term.

---

## 12.2 Chord Terminology

Current discussion recognises that:

```text
Candidate Set
```

may not ultimately become the Chord-visible keyword.

Language naming may evolve independently.

---

## 12.3 Future Renaming

Current shared understanding:

If Chord requires a more expressive or domain-aligned term:

```text
Runtime Concept:
    Candidate Set

Chord Surface:
    Future Concern
```

is an acceptable model.

No naming decision is frozen.

---

# 13. ADR Review Requirement

Before implementation work proceeds:

```text
Zed Review Required
```

---

## 13.1 Review Objectives

Each proposed capability shall be classified as:

### A

```text
Runtime Only
```

### B

```text
Existing Chord Extension
```

### C

```text
New Chord Syntax
```

---

## 13.2 Required Outputs

The review should provide:

```text
Blast Radius Assessment

Complexity Assessment

Grammar Impact Assessment

Migration Impact Assessment

Implementation Surface Assessment
```

---

# 14. Relationship To ECOS-E

## 14.1 Prerequisite Understanding

Current position:

The Topics 1–6 shared-understanding artefacts should be reviewed before significant ECOS-E implementation work proceeds.

---

## 14.2 Rationale

These discussions establish foundations for:

```text
Plugin System

Capability System

Resource System

Trust System

Resolution System

Selection System
```

which collectively define the execution plane used by later engine work.

---

# 15. Rejected Positions

## R1

```text
Candidate Set
=
Selected Candidate
```

Rejected.

---

## R2

```text
Candidate Set
=
Query Definition
```

Rejected.

---

## R3

```text
Selection occurs during matching
```

Rejected.

Matching and selection remain distinct concerns.

---

## R4

```text
Every Candidate Set
must be persisted
```

Rejected.

---

## R5

```text
New Chord syntax
is assumed necessary
```

Rejected.

Runtime-first analysis remains preferred.

---

# 16. Open Questions

## OQ-1

Should Candidate Sets become a formal runtime type?

---

## OQ-2

Minimum Candidate Set runtime API.

Examples:

```text
Select()

All()

AllInOrder()

Count()

Empty()

Refresh()
```

---

## OQ-3

Relationship between Candidate Sets and execution state persistence.

---

## OQ-4

Future Chord syntax for discovery and query operations.

---

## OQ-5

Whether query definitions themselves become first-class Chord entities.

---

# 17. Outcome

Shared understanding reached.

Current assessment:

```text
Candidate Set
=
Result Of Query

Candidate Set
≠
Query

Candidate Set
≠
Selection

Candidate Sets are
rehydratable artefacts

Candidate Sets may become
first-class runtime concepts

Selection remains separate

All() and AllInOrder()
represent useful traversal models

Runtime-first implementation
remains preferred

Chord impact requires
explicit blast-radius review
before implementation
```

**Status:** COMPLETE

**Ready for:** Zed Evidence Review, Blast Radius Assessment & ADR Commissioning
