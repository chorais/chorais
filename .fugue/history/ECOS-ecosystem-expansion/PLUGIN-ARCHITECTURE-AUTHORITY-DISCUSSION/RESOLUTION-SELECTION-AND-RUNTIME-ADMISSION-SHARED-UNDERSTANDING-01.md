# RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01

**Status:** Shared Understanding Reached  
**Discussion Area:** Topic 5 - Resolution, Selection, Runtime Admission & Scheduling  
**Participants:** Authority Discussion Session  
**Purpose:** Establish a shared architectural understanding regarding capability resolution, candidate selection, runtime admission, scheduling and federated execution behaviour prior to ADR commissioning and codebase-alignment review.

---

# 1. Scope

This artefact captures the shared understanding derived during Topic 5 discussions.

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

Runtime architecture review

Candidate Set review

ECOS-E planning
```

This artefact focuses on:

```text
Matching

Selection

Resolution

Runtime Admission

Scheduling

Federation

Execution Readiness
```

This artefact intentionally does not define:

```text
Candidate Sets

Query Language

Chord Grammar Extensions
```

These concerns are addressed by Topic 6.

---

# 2. Core Determination

Current shared understanding:

```text
Discovery

↓

Matching

↓

Candidate Set

↓

Selection

↓

Resolution

↓

Runtime Admission

↓

Scheduling

↓

Execution
```

These are distinct architectural concerns.

They should not be collapsed into a single operation.

---

# 3. Architectural Pipeline

## 3.1 Canonical Flow

Current direction:

```text
Capability Query

↓

Capability Matching

↓

Trait Filtering

↓

Resource Filtering

↓

Candidate Set

↓

Selection Policy

↓

Selected Candidate

↓

Registry Resolution

↓

Runtime Admission

↓

Scheduling

↓

Execution
```

No implementation model is mandated.

The stages represent logical responsibilities.

---

## 3.2 Separation Principle

Current shared understanding:

```text
Matching
≠
Selection

Selection
≠
Resolution

Resolution
≠
Runtime Admission

Runtime Admission
≠
Scheduling
```

Each stage solves a separate problem.

---

# 4. Matching

## 4.1 Purpose

Matching answers:

```text
What could satisfy this request?
```

Matching produces:

```text
Candidate Set
```

rather than:

```text
Selected Object
```

---

## 4.2 Capability Matching

Capabilities participate in matching.

Example:

```text
vector-storage
```

may match:

```text
Qdrant

Chroma

FutureStore
```

simultaneously.

---

## 4.3 Trait Filtering

Traits constrain matching.

Example:

```text
vector-storage

+

trait:qdrant
```

may reduce candidate count.

---

## 4.4 Resource Filtering

Resources may participate in filtering.

Example:

```text
gpu_vram >= 8GB
```

may further reduce candidate count.

---

# 5. Selection

## 5.1 Purpose

Selection answers:

```text
Which candidate should be used?
```

Selection consumes:

```text
Candidate Sets
```

and produces:

```text
Selected Candidates
```

---

## 5.2 Selection Is Not Resolution

Selection chooses an object.

Selection does not guarantee that execution is possible.

Additional validation still occurs through:

```text
Resolution

Runtime Admission

Scheduling
```

---

# 6. Selection Policy

## 6.1 Selection Ownership

Current shared understanding:

Selection may be influenced by:

```text
Chord / Scena

Governance

Node Configuration

Runtime Defaults
```

---

## 6.2 Policy Hierarchy

Current leaning:

```text
Scena expresses intent

Governance constrains behaviour

Node provides local defaults

Runtime provides fallback behaviour
```

Exact precedence remains subject to future review.

---

## 6.3 Example Policies

Illustrative examples:

```text
Round Robin

Hash Based

Least Loaded

Local First

Mesh First

Trust First

Governance Directed
```

No policy is mandated.

---

# 7. Determinism

## 7.1 Determinism Boundary

Current shared understanding:

Determinism begins at:

```text
Selection
```

rather than:

```text
Matching
```

---

## 7.2 Rationale

A capability query may legitimately produce:

```text
Multiple Valid Candidates
```

Example:

```text
Qdrant A

Qdrant B

Qdrant C
```

All candidates may satisfy the request.

Selection determines which candidate participates.

---

## 7.3 Freeze Point

Once selection and resolution complete:

```text
Resolved Identity

↓

Lowered IR

↓

Execution
```

becomes deterministic.

---

# 8. Resolution

## 8.1 Purpose

Resolution answers:

```text
Can this selected object
resolve to a valid executable reference?
```

---

## 8.2 Resolution Inputs

Illustrative examples:

```text
Plugin Identity

Registry Object Identity

Version

Namespace

Trust Context
```

---

## 8.3 Resolution Outcome

Resolution produces:

```text
Resolved Registry Object
```

suitable for execution.

---

# 9. Runtime Admission

## 9.1 Purpose

Runtime Admission answers:

```text
Can execution begin now?
```

---

## 9.2 Admission Concerns

Illustrative concerns include:

```text
Object Reachability

Object Existence

Resource Availability

Trust Evaluation

Governance Evaluation
```

---

## 9.3 Optimised Evaluation

Current discussion identified a practical preference:

Evaluate inexpensive concerns first.

Illustrative ordering:

```text
Reachability

↓

Existence

↓

Resource Viability

↓

Trust

↓

Governance
```

No mandatory ordering is adopted.

---

## 9.4 Principle

Current shared understanding:

```text
Trust and Governance checks
are unnecessary if execution
cannot occur for more basic reasons.
```

---

# 10. Runtime Scheduling

## 10.1 Purpose

Scheduling answers:

```text
When should execution occur?
```

rather than:

```text
Can execution occur?
```

---

## 10.2 Separation

Current direction:

```text
Runtime Admission

↓

Scheduling

↓

Execution
```

remain separate responsibilities.

---

## 10.3 Scheduling Outcomes

Illustrative examples:

```text
Execute

Queue

Pause

Backoff

Retry

Federate

Fail
```

---

## 10.4 Policy Driven Behaviour

Current shared understanding:

Scheduling behaviour should remain:

```text
Policy Driven
```

rather than hardcoded.

---

# 11. Federation

## 11.1 Architectural Principle

Current direction:

```text
Local

and

Remote
```

should be treated as valid execution locations.

---

## 11.2 Anti-Local-Bias Position

Current discussion identified a risk of:

```text
Federated Islands
```

if local execution is always preferred.

---

## 11.3 Position

Current leaning:

```text
Local First
```

should remain:

```text
A Policy

not

An Architectural Rule
```

---

## 11.4 Alternative Policies

Illustrative examples:

```text
Local First

Mesh First

Least Loaded

Lowest Latency

Most Trusted
```

No default policy adopted.

---

# 12. Candidate Failure Behaviour

## 12.1 Failure Handling

Current shared understanding:

Failure of an individual candidate should not immediately fail resolution.

---

## 12.2 Candidate Progression

Illustrative behaviour:

```text
Candidate A

↓

Admission Failure

↓

Candidate B

↓

Admission Failure

↓

Candidate C

↓

Success
```

---

## 12.3 Exhaustion

Failure should occur only when:

```text
Candidate Set Exhausted
```

and no admissible candidate remains.

---

# 13. Selection Algorithms

## 13.1 Reusability

Current discussion suggests selection strategies may have value across:

```text
Providers

Resources

Federation

Scheduling
```

---

## 13.2 Architectural Consideration

Current leaning:

Selection algorithms may justify recognition as:

```text
Architectural Concepts
```

rather than isolated implementations.

No formal contract is adopted.

---

# 14. Chord Relationship

## 14.1 Runtime Responsibility

Current position:

```text
Selection

Resolution

Admission

Scheduling
```

are primarily runtime concerns.

---

## 14.2 Language Impact

Chord impact remains a separate concern.

Refer to:

```text
Topic 6:
Candidate Sets & Query Surfaces
```

for language-related discussion.

---

# 15. Deferred Concerns

The following concerns are intentionally deferred.

## DQ-1

Candidate Set Runtime API

---

## DQ-2

Query Language Syntax

---

## DQ-3

Candidate Set Persistence

---

## DQ-4

Formal Selection-Policy Contracts

---

## DQ-5

Formal Scheduler Contracts

---

## DQ-6

Resource Arbitration

---

## DQ-7

Global Federation Optimisation

---

## DQ-8

Cross-Mesh Scheduling Semantics

---

# 16. Rejected Positions

## R1

```text
Matching
=
Selection
```

Rejected.

---

## R2

```text
Selection
=
Resolution
```

Rejected.

---

## R3

```text
Candidate Failure
=
Resolution Failure
```

Rejected.

---

## R4

```text
Local First
=
Architectural Requirement
```

Rejected.

---

## R5

```text
Scheduling
=
Admission
```

Rejected.

---

# 17. Open Questions

## OQ-1

Formal precedence model for selection policies.

---

## OQ-2

Formal runtime admission ordering.

---

## OQ-3

Scheduler contract definition.

---

## OQ-4

Federation optimisation and routing strategies.

---

## OQ-5

Selection-policy extensibility model.

---

## OQ-6

Interaction between future GOV architecture and runtime admission.

---

# 18. Outcome

Shared understanding reached.

Current assessment:

```text
Matching
creates candidates.

Selection
chooses candidates.

Resolution
produces executable references.

Runtime Admission
determines whether execution may begin.

Scheduling
determines when execution begins.

Local and Remote execution
are policy concerns.

Local bias should not be
architecturally mandated.

Candidate failure should
not immediately fail execution.

Determinism begins at
selection and resolution.

Selection, Resolution,
Runtime Admission and Scheduling
are distinct architectural concerns.
```

**Status:** COMPLETE

**Ready for:** Topic 6 Review, Zed Evidence Review, Blast Radius Assessment & ADR Commissioning
