# ECOS-F Shared Understanding

# IA-09 - Registry Federation & Mesh Resolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Registry Artefacts, Knowledge Artefacts and Evolution Artefacts participate within a distributed Lattice Fabric.

This contract establishes:

- Mesh Consistency Principles
- Registry Federation
- Registry Stewardship
- Mesh Authority
- Distributed Stewardship
- Mesh Re-Evaluation
- Re-Evaluation Sessions
- Impact Analysis
- Degree-Based Traversal
- Re-Evaluation Guardrails
- Evolution Artefacts As Mesh Artefacts
- Fabric Consistency Rules

This contract intentionally does not define:

- Identity Semantics
- Reference Semantics
- Address Semantics
- Address Resolution
- Query Semantics
- Discovery Semantics
- Discovery Expressions
- Registry Key Structures
- Federation Protocol Implementations
- Network Topologies

These concerns remain owned by:

```text
IA-02 Reference Contract
IA-03 Addressability & Resolution
IA-04 Query & Discovery
```

---

# 1. Foundational Principles

## 1.1 Single Fabric Principle

The Lattice Fabric shall behave as a single logical system regardless of physical deployment topology.

Examples:

```text
Single Node

Multi-Node

Single Database

Partitioned Storage

Geo-Distributed Deployment
```

shall remain semantically equivalent.

---

## 1.2 Logical Unity Principle

Consumers interact with:

```text
One Logical Fabric
```

rather than:

```text
Individual Nodes
```

Physical placement remains an operational concern.

---

## 1.3 Topology Neutrality Principle

Topology shall not alter:

```text
Knowledge Semantics

Understanding Semantics

Evolution Semantics

Governance Semantics

Registry Semantics
```

---

## 1.4 Mesh Authority Principle

Authority belongs to the Fabric.

Authority does not belong to individual nodes.

Nodes participate in stewardship.

The Mesh remains authoritative.

---

# 2. Mesh Artefacts

## 2.1 Purpose

Multiple categories of artefacts participate within the Mesh.

---

## 2.2 Knowledge Artefacts

Examples:

```text
Assertions

Relationships

Engrams

Collections
```

---

## 2.3 Registry Artefacts

Examples:

```text
Perspectives

Lenses

Goals

Strategies

Policies

Capabilities
```

---

## 2.4 Evolution Artefacts

Examples:

```text
Evolution State

Evolution Evidence

Evolution Candidates

Maturity Evidence

Maturity Candidates

Dissonance Evidence

Dissonance Candidates
```

---

## 2.5 First-Class Artefact Principle

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts are first-class Mesh Artefacts.

---

## 2.6 Distribution Principle

Mesh Artefacts may be:

```text
Hydrated

Replicated

Cached

Relocated

Stewarded
```

according to policy.

---

# 3. Registry Federation

## 3.1 Purpose

Registry Federation enables Registry Families to operate as a unified ecosystem capability.

---

## 3.2 Ownership Principle

Registry ownership remains explicit.

Registry Federation does not alter ownership.

> **Ownership assignment (ACA-07 D-6, 2026-11-18).** Authority Determination ACA-07 D-6 assigns ownership of
> **Locator Schemas, Locator Resolution Boundaries and Mesh Location Semantics** to IA-09 (this contract).
> This assignment does not modify the ownership boundaries of IA-02 (Reference Semantics), IA-03
> (Addressability) or IA-04 (Discovery). The deferred IA-03 decisions IA-03-O4 and IA-03-O5 are therefore
> owned here.

---

## 3.3 Meaning Principle

Registry Federation does not alter meaning.

Registry ownership remains authoritative for the semantics of registry entries.

---

## 3.4 Distribution Principle

Registry Artefacts participate in:

```text
Hydration

Caching

Replication

Placement
```

using the same fabric disciplines as other mesh artefacts.

---

# 4. Stewardship

## 4.1 Purpose

Stewardship and authority are separate concerns.

---

## 4.2 Authority

Authority belongs to:

```text
The Mesh
```

---

## 4.3 Stewardship

Stewardship may be performed by:

```text
Nodes

Services

Capabilities

Replication Groups
```

acting on behalf of the Mesh.

---

## 4.4 Stewardship Principle

Stewardship does not imply ownership.

Stewardship does not imply authority.

---

# 5. Mesh Re-Evaluation

## 5.1 Purpose

Mesh Re-Evaluation evaluates the impact of fabric changes upon Mesh Artefacts.

---

## 5.2 Scope

Mesh Re-Evaluation may operate on:

```text
Knowledge

Understanding

Evolution

Governance

Relationships
```

---

## 5.3 Re-Evaluation Principle

Mesh Re-Evaluation performs impact assessment.

Mesh Re-Evaluation may initiate one or more specialised re-evaluations.

---

# 6. Re-Evaluation Modes

## 6.1 Assertion Re-Evaluation

Examples:

```text
Confidence Review

Evidence Review

Contradiction Review

Status Review
```

---

## 6.2 Relationship Re-Evaluation

Examples:

```text
Strength Review

Confidence Review

Decay Review

Relationship Lifecycle Review
```

---

## 6.3 Evolution Re-Evaluation

Examples:

```text
Evolution State Review

Evolution Evidence Review

Candidate Review
```

---

## 6.4 Maturity Re-Evaluation

Examples:

```text
Maturity Assessment Review

Maturity Evidence Review

Maturity Transition Review
```

---

## 6.5 Dissonance Re-Evaluation

Examples:

```text
Conflict Review

Contradiction Review

Competing Understanding Review
```

---

## 6.6 Engram Re-Evaluation

Examples:

```text
Understanding Review

Status Review

Maturity Review

Dissonance Review

Lifecycle Review
```

---

# Re-Evaluation Outcomes

## Purpose

Re-Evaluation identifies impact and may propose change.

---

## Permitted Outcomes

Examples include:

```text
No Action

New Evidence

New Candidate

Status Review

Maturity Review

Dissonance Review

Governance Escalation

Relationship Review

Engram Review

Lifecycle Review
```

---

## Non-Permitted Outcome

Re-Evaluation shall not directly mutate authoritative artefacts.

All mutations shall occur through
existing governance and lifecycle
processes.

---

# 7. Mesh Re-Evaluation Triggers

## 7.1 Examples

Examples include:

```text
Assertion Creation

Assertion Mutation

Relationship Creation

Relationship Mutation

Knowledge Import

Knowledge Exchange

Engram Challenge

Governance Decision

Evolution Candidate Acceptance

Maturity Candidate Acceptance

Dissonance Candidate Acceptance
```

---

## 7.2 Trigger Principle

A trigger does not imply immediate re-evaluation.

Triggers may schedule future re-evaluation activity.

---

# 8. Re-Evaluation Sessions

## 8.1 Purpose

Mesh Re-Evaluation operates using Re-Evaluation Sessions.

---

## 8.2 Purpose Of Session State

Session State exists to provide:

```text
Auditability

Repeatability

Cycle Prevention

Impact Tracking
```

---

## 8.3 Example Structure

```yaml
sessionId:

triggerArtefact:

startedAt:

maxDegree:

visitedArtefacts:

impactedArtefacts:

generatedCandidates:

completedAt:
```

---

# 9. Impact Analysis

## 9.1 Purpose

Mesh Re-Evaluation determines the impact of changes throughout the Fabric.

---

## 9.2 Impact Principle

Changes may affect:

```text
Knowledge

Relationships

Engrams

Evolution Artefacts
```

---

## 9.3 Separation Principle

Impact identification does not imply re-evaluation.

Impacted artefacts may be:

```text
Scheduled

Queued

Deferred

Ignored
```

according to policy.

---

# 10. Degrees Of Separation

## 10.1 Purpose

Impact propagation is measured through Degrees Of Separation.

---

## 10.2 Degree 0

The initiating artefact.

Example:

```text
Assertion A
```

---

## 10.3 Degree 1

Directly connected artefacts.

Examples:

```text
Relationships

Engrams

Evolution Artefacts
```

referencing the initiating artefact.

---

## 10.4 Degree N

Artefacts reachable through N relationship traversals.

---

## 10.5 Degree Principle

Impact propagation shall be measured using Degrees Of Separation.

---

## 10.6 Bounded Traversal Principle

Implementations shall enforce maximum traversal degrees.

Traversal shall not continue indefinitely.

---

## 10.7 Configurability Principle

Maximum degree policies remain implementation-defined.

---

# 11. Relationship Traversal Policy

## 11.1 Purpose

Not every relationship participates equally in impact analysis.

---

## 11.2 Traversable Relationships

Examples may include:

```text
DerivedFrom

Refines

Supersedes

Supports

Contradicts
```

---

## 11.3 Non-Traversable Relationships

Implementations may define relationships which do not participate in Mesh Re-Evaluation.

---

## 11.4 Policy Principle

Traversal behaviour is determined by policy.

Relationship definitions remain authoritative.

---

# 12. Cycle Detection

## 12.1 Purpose

Cycles are valid relationship structures.

Cycles must not create infinite re-evaluation.

---

## 12.2 Example

```text
Engram A

↓

Refines

↓

Engram B

↓

Supports

↓

Engram A
```

---

## 12.3 Detection Principle

Re-Evaluation Sessions shall track previously visited artefacts.

---

## 12.4 Prevention Principle

Previously visited artefacts shall not be re-processed within the same session.

---

## 12.5 Cycle Outcome

Cycle identification shall terminate the traversal branch while preserving audit information.

---

# 13. Evolution Artefacts In The Mesh

## 13.1 Principle

Evolution Artefacts are Mesh Artefacts.

---

## 13.2 Examples

Examples include:

```text
Evolution State

Evolution Evidence

Evolution Candidates

Maturity Evidence

Maturity Candidates

Dissonance Evidence

Dissonance Candidates
```

---

## 13.3 Visibility Principle

Evolution Artefacts shall be globally addressable within the Fabric.

---

## 13.4 Stewardship Principle

Evolution Artefacts participate in replication, hydration and stewardship in the same manner as other Mesh Artefacts.

---

# 14. Understanding Independence

## 14.1 Principle

Derived Understandings remain independent.

---

## 14.2 Example

```text
Engram A

↓

Source Material

↓

Engram B
```

---

## 14.3 Non-Cascading Principle

Changes to:

```text
Status

Maturity

Dissonance
```

shall not automatically propagate to derived Engrams.

---

## 14.4 Inherited Characteristics

Lineage may transfer:

```text
Source References

Provenance

Lineage Metadata
```

Only.

---

# 15. Placement Independence

## 15.1 Principle

Placement shall not influence meaning.

---

## 15.2 Valid Placements

Examples:

```text
Local Storage

Hydrated Replica

Cache

Distributed Storage
```

---

## 15.3 Consistency Principle

Artefact semantics remain identical regardless of placement.

---

# 16. Fabric Consistency

## 16.1 Purpose

The Fabric should remain logically consistent regardless of deployment model.

---

## 16.2 Consistency Principle

A single-node deployment and a distributed deployment shall expose equivalent behaviour.

---

## 16.3 Examples

Equivalent deployments include:

```text
Single Machine

Single Cluster

Multi-Cluster

Multi-Region
```

---

## 16.4 Behaviour Principle

Consumers should observe:

```text
One Fabric

One Knowledge Estate

One Registry Estate

One Evolution Estate
```

regardless of topology.

---

# Current Position Summary

```text
Authority
    =
    Mesh

Stewardship
    =
    Distributed

Knowledge Artefacts
    =
    Mesh Artefacts

Registry Artefacts
    =
    Mesh Artefacts

Evolution Artefacts
    =
    Mesh Artefacts

Mesh Re-Evaluation
    =
    Fabric-Wide Impact Assessment

Engram Re-Evaluation
    =
    Understanding-Specific Review

Topology
    =
    Operational Concern

Fabric
    =
    Logical Unity
```

# IA-09 Findings

### IA-09.1

The Lattice Fabric operates as a single logical system regardless of deployment topology.

### IA-09.2

Authority belongs to the Mesh rather than individual nodes.

### IA-09.3

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts are first-class Mesh Artefacts.

### IA-09.4

Registry Federation preserves ownership while enabling distributed participation.

### IA-09.5

Stewardship and authority are independent concerns.

### IA-09.6

Mesh Re-Evaluation evaluates fabric-wide impact rather than individual artefacts.

### IA-09.7

Engram Re-Evaluation is a specialised form of Mesh Re-Evaluation.

### IA-09.8

Impact propagation is measured through Degrees Of Separation.

### IA-09.9

Mesh Re-Evaluation shall remain bounded through traversal limits.

### IA-09.10

Cycles are valid structures but shall not produce recursive re-evaluation loops.

### IA-09.11

Relationship traversal behaviour is policy-controlled.

### IA-09.12

Evolution State, Evidence and Candidates participate within the Mesh as stewarded artefacts.

### IA-09.13

Changes to Engram Status, Maturity and Dissonance do not automatically cascade through Engram lineage.

### IA-09.14

Placement, replication and hydration influence availability but not semantics.

### IA-09.15

Consumers interact with one logical Fabric regardless of how the Fabric is physically deployed.

### IA-09.16

Mesh Re-Evaluation is an impact assessment capability rather than a mutation capability.

Mesh Re-Evaluation produces:

```text
Evidence
Candidates
Impact Assessments
Review Recommendations
```

and does not directly mutate authoritative artefacts.

Authoritative changes continue through existing Governance, Evolution and Lifecycle processes.

# Open Questions

### IA-09-O1

Canonical Relationship Traversal Policies remain implementation-defined.

### IA-09-O2

Default Degree Of Separation limits remain implementation-defined.

### IA-09-O3

Re-Evaluation scheduling and prioritisation policies remain implementation-defined.

### IA-09-O4

Cross-Lattice Mesh Re-Evaluation behaviour remains outside the scope of IA-09.

### IA-09-O5

Future autonomous re-evaluation optimisation strategies remain implementation-defined.

# IA-09 Addendum A - Normative Requirements

## IA-09-N1 Fabric Consistency Requirement

Implementations SHALL expose a single logical Lattice Fabric regardless of physical deployment topology.

Consumers MUST NOT be required to understand:

```text
Node Placement

Replica Placement

Hydration Boundaries

Storage Partitioning

Replication Topology
```

to interact with the Fabric.

---

## IA-09-N2 Authority Requirement

Authority SHALL belong to the Mesh.

Individual nodes MUST NOT be treated as authoritative sources of knowledge solely due to placement or stewardship responsibilities.

---

## IA-09-N3 Mesh Artefact Requirement

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts SHALL be treated as first-class Mesh Artefacts.

Implementations MUST support these artefacts participating in:

```text
Placement

Hydration

Replication

Stewardship

Re-Evaluation
```

according to policy.

---

## IA-09-N4 Evolution Artefact Requirement

Evolution State, Evolution Evidence and Evolution Candidates SHALL be globally addressable within the Fabric.

Implementations MUST permit these artefacts to participate in Fabric-wide evolution workflows.

---

## IA-09-N5 Re-Evaluation Requirement

Mesh Re-Evaluation SHALL occur through a Re-Evaluation Session.

All Re-Evaluation activities MUST be traceable to a session origin.

---

## IA-09-N6 Explainability Requirement

Re-Evaluation outcomes SHALL remain reviewable.

Implementations MUST preserve sufficient state to explain:

```text
Why an artefact was reviewed

Why an artefact was impacted

Why a candidate was generated

Why a traversal path was followed
```

---

## IA-09-N7 Bounded Traversal Requirement

Mesh Re-Evaluation SHALL operate within a bounded impact scope.

Implementations MUST enforce configurable maximum Degrees Of Separation.

Traversal MUST terminate when the configured limit is reached.

---

## IA-09-N8 Cycle Protection Requirement

Implementations SHALL detect cyclical traversal.

Previously visited artefacts MUST NOT be processed more than once within the same Re-Evaluation Session.

---

## IA-09-N9 Placement Neutrality Requirement

Hydration, caching, replication and placement MUST NOT alter:

```text
Knowledge Meaning

Registry Meaning

Understanding Meaning

Evolution Meaning
```

---

## IA-09-N10 Understanding Independence Requirement

Status, Maturity and Dissonance changes SHALL NOT automatically cascade through Engram lineage.

Only:

```text
Lineage

Provenance

Source References
```

may transfer automatically.

# IA-09 Addendum B - Re-Evaluation Mode Transitions

## Purpose

Mesh Re-Evaluation may initiate one or more specialised re-evaluation modes.

Specialised modes may generate additional review activity.

---

## Assertion Re-Evaluation

```text
Trigger

↓

Assertion Review

↓

Confidence Review
Governance Review
Evidence Review

↓

Candidate Generation
```

### Possible Outcomes

```text
No Action

Confidence Candidate

Governance Review Candidate

Relationship Re-Evaluation
```

---

## Relationship Re-Evaluation

```text
Trigger

↓

Relationship Review

↓

Strength Review
Confidence Review
Decay Review

↓

Candidate Generation
```

### Possible Outcomes

```text
No Action

Strength Change Candidate

Decay Candidate

Engram Impact Review
```

---

## Evolution Re-Evaluation

```text
Trigger

↓

Evolution Review

↓

State Review
Evidence Review
Candidate Review

↓

Candidate Generation
```

### Possible Outcomes

```text
New Evolution Evidence

New Evolution Candidate

Maturity Review

Dissonance Review
```

---

## Maturity Re-Evaluation

```text
Trigger

↓

Maturity Review

↓

Evidence Review

↓

Assessment Change Candidate
```

### Possible Outcomes

```text
Increase

Decrease

No Change
```

---

## Dissonance Re-Evaluation

```text
Trigger

↓

Dissonance Review

↓

Conflict Analysis

↓

Assessment Change Candidate
```

### Possible Outcomes

```text
Increase

Decrease

No Change
```

---

## Engram Re-Evaluation

```text
Trigger

↓

Engram Review

↓

Status Review
Maturity Review
Dissonance Review
Lifecycle Review

↓

Candidate Generation
```

### Possible Outcomes

```text
Status Candidate

Maturity Candidate

Dissonance Candidate

Lifecycle Candidate

No Action
```

---

## Mesh Re-Evaluation Principle

Mesh Re-Evaluation may initiate:

```text
One Re-Evaluation

Many Re-Evaluations

No Re-Evaluation
```

depending upon observed impact.

Specialised re-evaluations do not automatically trigger unlimited further propagation.

# IA-09 Addendum C - Relationship Traversal Policy Examples

## Purpose

Relationship traversal determines how impact propagates through the Fabric.

Traversal behaviour is policy controlled.

The following examples are illustrative.

---

## Example Policy A - Direct Understanding Impact

Traversable:

```text
DerivedFrom

Refines

Supersedes
```

Non-Traversable:

```text
RelatedTo

MentionedWith
```

Maximum Degree:

```text
2
```

Purpose:

```text
Localised Understanding Review
```

---

## Example Policy B - Governance Impact

Traversable:

```text
Supports

Challenges

Contradicts

Corroborates
```

Maximum Degree:

```text
3
```

Purpose:

```text
Governance Assessment
```

---

## Example Policy C - Evolution Impact

Traversable:

```text
DerivedFrom

Refines

Supports
```

Maximum Degree:

```text
5
```

Purpose:

```text
Evolution Candidate Analysis
```

---

## Example Policy D - Mesh Import Review

Traversable:

```text
DerivedFrom

Refines

Challenges

Contradicts

Corroborates

Supersedes
```

Maximum Degree:

```text
Policy Defined
```

Purpose:

```text
Knowledge Import Assessment
```

---

## Policy Selection Principle

Implementations MAY maintain multiple traversal policies.

Selection may depend upon:

```text
Trigger Type

Artefact Type

Governance Rules

Operational Policies
```

---

## Traversal Cost Principle

Traversal cost increases with:

```text
Degree

Relationship Density

Candidate Volume
```

Implementations SHOULD favour narrowly scoped traversal whenever practical.

---

## Fail-Safe Principle

If traversal budgets, resource limits or policy constraints are exceeded:

```text
Traversal MUST Stop

Impact MAY Be Deferred

Review MAY Be Scheduled
```

rather than continuing indefinitely.


# IA-09 Acceptance Criteria

## IA-09-AC1 - Single Fabric Behaviour

Implementations shall demonstrate equivalent semantics across:

```text
Single Node

Multi Node

Distributed Deployments
```

---

## IA-09-AC2 - Mesh Authority

Implementations shall demonstrate that authority belongs to the Fabric rather than individual nodes.

---

## IA-09-AC3 - Registry Federation

Registry Artefacts shall participate within the Fabric without altering ownership semantics.

---

## IA-09-AC4 - Evolution Artefacts

Implementations shall support:

```text
Evolution State

Evolution Evidence

Evolution Candidates
```

as Mesh Artefacts.

---

## IA-09-AC5 - Re-Evaluation Sessions

All Mesh Re-Evaluation activity shall occur within a Re-Evaluation Session.

---

## IA-09-AC6 - Impact Analysis

Implementations shall support impact analysis across connected artefacts.

---

## IA-09-AC7 - Degrees Of Separation

Impact propagation shall support bounded Degrees Of Separation.

---

## IA-09-AC8 - Traversal Limits

Implementations shall demonstrate traversal termination when degree limits are reached.

---

## IA-09-AC9 - Cycle Detection

Implementations shall demonstrate identification and termination of cyclical traversal paths.

---

## IA-09-AC10 - Explainability

All Re-Evaluation outcomes shall be explainable through audit information and traversal history.

---

## IA-09-AC11 - Relationship Policies

Relationship traversal behaviour shall be policy controlled.

---

## IA-09-AC12 - Understanding Independence

Status, Maturity and Dissonance changes shall not automatically cascade through Engram lineage.

---

## IA-09-AC13 - Placement Neutrality

Hydration, placement and replication shall not alter artefact semantics.

---

## IA-09-AC14 - Re-Evaluation Specialisation

Mesh Re-Evaluation shall support specialised review modes including:

```text
Assertion

Relationship

Evolution

Maturity

Dissonance

Engram
```

re-evaluation activities.

---

## IA-09-AC15 - Deferred Impact Handling

Implementations shall support scheduling and deferring impact reviews rather than requiring immediate execution.


# IA-09 Open Questions Register

## IA-09-O1

Formal Relationship Traversal Policy representation remains implementation-defined.

---

## IA-09-O2

Default Degrees Of Separation for each Re-Evaluation Mode remain implementation-defined.

---

## IA-09-O3

Traversal weighting and relationship weighting models remain implementation-defined.

---

## IA-09-O4

Scheduling, prioritisation and throttling of Re-Evaluation Sessions remain implementation-defined.

---

## IA-09-O5

Cross-Lattice Re-Evaluation semantics remain outside the scope of IA-09.

---

## IA-09-O6

Distributed stewardship allocation and reassignment strategies remain implementation-defined.

---

## IA-09-O7

Evolution Artefact replication policies remain implementation-defined.

---

## IA-09-O8

Mesh-wide optimisation strategies for large-scale Re-Evaluation remain implementation-defined.

---

## IA-09-O9

The interaction between Mesh Re-Evaluation and future autonomous fabric capabilities remains undefined.

---

## IA-09-O10

Cross-Registry Family re-evaluation behaviour remains implementation-defined and may require future Registry Federation guidance.


---

### IA-09-O11

### Re-Evaluation Session Persistence

Mesh Re-Evaluation has been established as a first-class Fabric capability operating through Re-Evaluation Sessions.

The persistence characteristics of Re-Evaluation Sessions remain unresolved.

Open questions include:

```text
Transient Session State
Persisted Session State
Recoverable Session State
Replayable Session State
Audit Retention Requirements
```

Additional questions include:

```text
Should a Re-Evaluation Session itself
become a first-class Mesh Artefact?

Should sessions participate in
Governance and Audit workflows?

Should incomplete sessions survive
Node failure and Fabric recovery?

Should completed sessions remain
queryable for historical analysis
and explainability purposes?
```

Current observations suggest that:

```text
Mesh Re-Evaluation already relies upon:

Impact Tracking
Cycle Detection
Degree Accounting
Candidate Generation
Explainability
```

which may benefit from durable session records.

However the architectural responsibility,
lifecycle and persistence model for
Re-Evaluation Sessions remains undefined.

Current Status:

Open
