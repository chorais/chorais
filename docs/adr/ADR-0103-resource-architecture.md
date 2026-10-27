# ADR-0103
# Resource Architecture

**Status:** Ratified  
**Date:** 2026-10-27  
**Category:** Plugin Architecture  
**Depends On:** ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102  
**Blocks:** ADR-0104, ADR-0105, ADR-0106

---

# 1. Status

Ratified.

Ratified by authority disposition AD-ADR-0103-RATIFICATION-01 (Authority Date: 2026-10-27).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. Successor ADRs shall consume ADR-0103 as foundational guidance.

---

# 2. Context

ADR-0101 established:

```text
Plugin

Distribution

Manifest

Registrations

Registry Objects
```

and the architecture of Plugin identity.

ADR-0102 established:

```text
Capability

Trait

Capability Dependency

Capability Matching
```

and formally separated:

```text
Capability

Trait

Resource
```

into distinct architectural dimensions.

The architecture still lacks a formal model for:

```text
Resources

Observation

Measurement

Availability

Federation

Freshness

Resource Filtering
```

The current estate contains resource-like concepts spread across:

```text
Nodes

Providers

Execution Environments

Runtime Surfaces

Infrastructure
```

but no formal architectural definition exists.

This ADR establishes the Resource model.

---

# 3. Problem Statement

The architecture requires a mechanism for expressing:

```text
What environment exists

What is currently available

What has been observed

What can be verified

What may participate in filtering
```

without conflating those concerns with:

```text
Identity

Capability

Trait

Selection

Trust
```

The architecture must support:

```text
Dynamic environments

Distributed environments

Node-local observations

Federated environments

Changing resource availability
```

while remaining grounded in observable facts.

---

# 3A. Illustrative Syntax

Any examples contained within this ADR are illustrative.

Examples describe concepts.

Examples do not establish:

```text
Query Syntax

API Syntax

Data Structures

Grammar

Naming Conventions
```

Those concerns remain outside the scope of this ADR.

---

# 4. Decision

The architecture adopts Resources as a distinct architectural concept.

Resources describe:

```text
Observed environmental attributes.
```

Resources are:

```text
Observed

Measured

Potentially changing
```

and are separate from:

```text
Capability

Trait

Identity
```

Resources may participate in filtering.

Resources shall not perform selection.

---

# 4A. Normative Requirements

## NR-1 Resource Independence

Resources SHALL remain distinct from:

```text
Capability

Trait

Identity
```

Resources SHALL NOT define any of these concepts.

---

## NR-2 Observation Requirement

Resources SHALL originate from observation.

Resources SHALL NOT originate from assumption.

Unobserved state SHALL NOT be represented as observed state.

---

## NR-3 Measurement Requirement

Resources SHALL be representable as measurable observations.

Resource observations SHOULD be attributable to an observation source.

---

## NR-4 Freshness Awareness

Resources SHALL support freshness evaluation.

Resources SHALL NOT be assumed current indefinitely.

---

## NR-5 Federation Constraint

Federation SHALL federate observations.

Federation SHALL NOT transform observations into architectural truth.

---

## NR-6 Filtering Ownership

Resources MAY participate in filtering.

Resources SHALL NOT perform selection.

Resources SHALL NOT determine execution winners.

---

## NR-7 Identity Separation

Resources SHALL NOT alter:

```text
Plugin Identity

Registry Identity

Capability Identity
```

---

## NR-8 Trust Separation

Resources SHALL NOT imply:

```text
Trust

Integrity

Governance Consequence
```

Trust ownership remains with ADR-0105.

---

# 5. Resource Definition

## 5.1 Resource

A Resource is an observed characteristic of an execution environment.

Resources answer:

```text
What environment exists?
```

Examples:

```text
gpu_vram

free_memory

cpu_count

reachable

command_runtime

network_bandwidth
```

Resources are observations.

Resources are not promises.

---

## 5.2 Capability Comparison

Capability answers:

```text
What can it do?
```

Resource answers:

```text
What environment exists?
```

Example:

```text
Capability
    text-generation

Resource
    48GB RAM
```

These describe different concerns.

---

## 5.3 Trait Comparison

Trait answers:

```text
How does it do it?
```

Resource answers:

```text
What environment exists?
```

Example:

```text
Trait
    local

Resource
    8 CPU cores
```

These describe different concerns.

---

## 5.4 Externally Reachable Resources

The Topic 3 Shared Understanding defines a resource as:

```text
A measurable, observable,
or externally reachable thing.
```

This ADR adopts that breadth.

Externally reachable things are in scope as Resources where they are observation subjects:

```text
Services

Endpoints

Accounts

Remote Systems
```

Illustrative examples from the Shared Understanding:

```text
RabbitMQ

Qdrant Endpoint

AWS Account

S3 Bucket

ImageMagick
```

Observations of external things remain observations. NR-2 applies to the class:

```text
Endpoint reachable = true

Command runtime present
```

External Resources are observed by the environments that reach them.

External Resources are not Capabilities. External Resources are not Traits. External Resources are not Identity.

---

# 6. Resource Ownership

Resources belong primarily to execution environments.

Examples may include:

```text
Nodes

Runtime Environments

Infrastructure

Execution Targets
```

Resources do not belong to:

```text
Capabilities

Traits

Plugin Identity
```

although those concepts may reference them.

---

# 7. Observation

## 7.1 Principle

Resource architecture is observation-based.

Preferred:

```text
Observed:
    24GB available VRAM
```

Not preferred:

```text
Assumed:
    GPU probably available
```

---

## 7.2 Sources

A Resource observation SHOULD identify:

```text
Observation Source

Observation Time

Observed Value
```

where practical.

---

## 7.3 Unknown State

Unknown state is distinct from observed state.

Examples:

```text
Observed

Unknown

Unavailable
```

These states shall not be collapsed.

---

## 7.4 Measurement Surfaces And Availability Surfaces

Resources expose:

```text
Measurement Surfaces

and/or

Availability Surfaces
```

Measurement Surfaces expose measurable data.

Illustrative examples:

```text
GPU
    free_vram

CPU
    core_count

Memory
    free_memory

Filesystem
    free_space
```

Availability Surfaces expose availability information.

Illustrative examples:

```text
ImageMagick
    hasCmd(ImageMagick)

RabbitMQ
    reachable == true

Qdrant
    endpoint_reachable == true
```

The two surface classes are explicitly distinguished.

Measurement Surfaces describe what the environment exhibits.

Availability Surfaces describe whether something can currently be reached or used.

Observation surfaces and availability surfaces remain separate concerns (§7, §9).

---

# 8. Resource Representation

## 8.1 Principle

Resources represent observations.

Resources do not represent architectural intent.

---

## 8.2 Resource Categories

Examples include:

```text
Compute

Memory

Storage

Network

Reachability

Runtime Availability
```

These categories are illustrative.

This ADR does not define a complete taxonomy.

---

## 8.3 Extensibility

The architecture permits additional resource categories.

Resource expansion does not require modification of core architectural concepts.

---

## 8.4 Declared Resources Are Not Observed Resources

The current estate already contains a declared `resources` grammar block within Chord/Scena program syntax.

That block represents:

```text
Declared resource requirements
```

Declared requirements express what a program claims it needs.

Declared requirements are not observed Resources.

Observed Resources (this ADR) express what the environment actually exhibits (§5.1, §7).

The declared block currently carries canonical categories including:

```text
compute

memory

gpu

npu

network

tokens

concurrency

time
```

and is currently decorative at runtime: no runtime consumer reads it today.

Grammar ownership remains with ADR-0106 (§16).

Runtime consumption of declared resources is successor implementation work.

Any future wiring of declared requirements against observed Resources shall preserve the declared-versus-observed distinction recorded here.

---

# 9. Availability

## 9.1 Principle

Availability describes whether an observed Resource may currently be used.

Availability is not identical to existence.

Example:

```text
Resource Exists
        ≠
Currently Available
```

---

## 9.2 Availability States

Illustrative examples include:

```text
Available

Unavailable

Unknown

Degraded
```

This ADR does not mandate specific state names.

---

## 9.3 Registry Object Runtime States

Resource availability states (§9.2) are distinct from resource-sensitive Registry Object runtime states.

The Shared Understanding records that resource-sensitive Registry Objects may eventually support runtime states such as:

```text
Available

Busy

Paused

Waiting

Backoff

Unavailable
```

Runtime state management remains deferred (Topic 5 concern; no architecture adopted by this ADR).

The two vocabularies shall not be conflated:

```text
Resource Availability States
    = observed availability of a Resource

Registry Object Runtime States
    = operational state of a Registry Object
```

---

# 10. Resource Freshness

## 10.1 Principle

Resources change.

Therefore observations have age.

---

## 10.2 Freshness

Freshness describes how recently a Resource was observed.

Freshness does not describe trustworthiness.

---

## 10.3 Staleness

A stale Resource remains an observation.

A stale Resource does not automatically become invalid.

The architecture records staleness rather than assuming correctness.

In distributed topologies, staleness is an expected property rather than a failure condition (§11.5).

---

# 11. Resource Federation

## 11.1 Principle

Resources may be observed across multiple environments.

Federation permits those observations to be surfaced together.

---

## 11.2 Federation Scope

Federation distributes observations.

Federation does not create architectural truth.

Federation does not imply correctness.

---

## 11.3 Conflicting Observations

Conflicting observations may legitimately exist.

Example:

```text
Node A reports X

Node B reports Y
```

The architecture records observations.

Which observation is authoritative remains an open question (OQ-8).

Resolution of conflicting observations remains a separate concern.

---

## 11.4 Federation Ownership

Resource Federation owns:

```text
Observation Exchange

Observation Visibility
```

Resource Federation does not own:

```text
Trust

Selection

Identity
```

---

## 11.5 Evaluation Topology

The Shared Understanding establishes an evaluation topology model. This ADR adopts it.

Local evaluation:

```text
Always Just-In-Time.
```

When evaluating local Resources, a node obtains current information directly whenever possible.

Federated evaluation:

```text
Use latest advertised observations.
```

Federated decisions necessarily operate with some degree of staleness.

Federated resource information therefore represents:

```text
Most Recently Known State
```

rather than:

```text
Guaranteed Current State
```

This distinction is considered fundamental to federated execution.

The topology relates to freshness states as follows:

```text
Current
    ← local Just-In-Time observation

Recent
    ← latest advertised observation
      (Most Recently Known State)

Unknown
    ← no observation available (§7.3)

Unavailable
    ← observed and reported unavailable
      (§7.3, §9.2)
```

Most Recently Known State is not a guarantee.

Most Recently Known State is the honest description of what federated evaluation possesses.

---

## 11.6 Transport Integrity Boundary

Resource Federation owns observation exchange and visibility (§11.4).

Resource Federation does not own transport integrity.

Transport integrity — including signature verification, message authentication, and tamper evidence — remains owned by ADR-0105.

Boundary consideration: Resource observations are designed to feed trust-relevant decisions downstream (§14, §15). Observation transport must not silently inherit integrity-weakening postures from existing estate transport machinery.

The current estate registry-object sync engine operates with signature verification disabled (`verify_signatures=False`). That posture is a recorded estate fact and a boundary hazard.

Observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance.

What resource information may be exposed across trust boundaries remains an open question (OQ-6).

---

# 12. Resource Filtering

## 12.1 Purpose

Resource Filtering narrows candidate possibilities based on Resource observations.

Resource Filtering answers:

```text
Which candidates remain plausible?
```

Candidates whose set semantics are consumed here are owned by ADR-0104 (§14).

This ADR does not define candidate sets (§12.4).

---

## 12.2 Example

```text
Requirement:
    >= 24GB VRAM

Observed Resources:
    Node A = 48GB
    Node B = 16GB

Filtering Result:
    Node B excluded
```

---

## 12.3 Boundary

Resource Filtering is not Selection.

Resource Filtering is not Resolution.

Resource Filtering is not Admission.

Resource Filtering is not Scheduling.

These concerns belong to ADR-0104.

---

## 12.4 Output

Resource Filtering produces reduced candidate possibilities.

Resource Filtering does not choose execution destinations.

Candidate-set semantics — unrealised sets, realised sets, rehydration, collection semantics — remain owned by ADR-0104.

"Reduced candidate possibilities" in this ADR shall not be read as ADR-0103 defining candidate sets.

---

## 12.5 Estate Alignment Posture

The current estate contains requirement-versus-environment gating that is directionally aligned with Resource Filtering:

```text
X7CP25
    requires_gpu gated against an
    execution-environment gpu_available flag

X7CP26
    required execution-context capabilities
    gated against an execution-environment
    capabilities list
```

(chorais/execution/evaluators/compatibility.py)

These gates currently consume unattributed environment attributes: no observation source, no observation time, no freshness.

Read as Resources, such attributes would violate NR-2 and NR-3.

Migration posture:

```text
Future environment attributes feeding
such gates

    become observed Resources with
    source and time attribution
    (NR-2, NR-3)

or remain explicitly

    non-Resource compatibility inputs
```

Guardrail: successor implementation work shall inventory existing environment-attribute and resource-like estate surfaces before extending them.

This guardrail is architectural governance only. It defines no implementation.

---

# 13. Relationship To ADR-0102

ADR-0102 owns:

```text
Capability

Trait

Capability Dependencies

Capability Matching
```

ADR-0103 consumes these concepts but does not redefine them.

---

## 13.1 Architectural Model

The architecture adopts:

```text
Capability
    =
    What can it do?

Trait
    =
    How does it do it?

Resource
    =
    What environment exists?
```

as distinct concerns.

---

# 13A. Relationship To ADR-0095 Through ADR-0100

ADR-0095 formalises four independent architectural domains — Capability, Trait, Constraint, Identity — and binds their canonical definitions into ADR-0099.

ADR-0102 ratified Capability and Trait within that baseline and pre-anchored Resource as a separate dimension governed by this ADR (ADR-0102 §4, §4A NR-3, §16).

ADR-0103 relates to the baseline as follows.

## Posture

ADR-0103 establishes Resource as a distinct architectural dimension.

Resource is a new dimension additional to the four ratified ADR-0095 domains. It is not a fifth collapse into any of them, and it does not merge, rename, or re-scope any ADR-0095 domain.

ADR-0103 is not a ratifying ADR of an ADR-0095 domain. It establishes the dimension that ADR-0102 carried as separate and pre-anchored to this ADR.

## Domain Definitions

ADR-0095 records:

```text
Capability  =  What can this thing do?
Trait       =  What properties does this thing possess?
Constraint  =  What requirements are imposed?
Identity    =  What thing was selected?
```

This ADR expresses the Resource question as:

```text
Resource  =  What environment exists?
```

That question is not answered by any ADR-0095 domain.

## Constraint Relationship

Resource Filtering's narrowing (§12) is candidate reduction based on observed environmental facts.

That narrowing is not the ADR-0095 Constraint domain's "narrow and gate" role: constraints are consumer-imposed instruments evaluated against declarations, whereas Resource Filtering evaluates requirements against observations.

Requirements that express environmental need (illustratively, ">= 24GB VRAM") correspond instrument-wise to the Constraint role, but evaluate against observed Resources rather than capability declarations.

The Constraint domain remains owned by ADR-0095. Resource Filtering is not a redefinition of it.

Capability Matching (ADR-0102) and Resource Filtering (this ADR) remain separate narrowing concerns (§13).

## Relationship To ADR-0096

ADR-0096 ratified deterministic selection.

Resource observations participate only as observed inputs. What enters frozen selection composition is owned by ADR-0104 (§14). This ADR defines no frozen-selection composition and no replay-evidence contribution.

## Relationship To ADR-0097

ADR-0097 defines the RegistryHub role model.

OQ-1 (a dedicated Resource registry category) would operate within ADR-0097's role model if adopted (§19, OQ-1).

This ADR introduces no registry category.

## Relationship To ADR-0098

ADR-0098 defines the participation model.

Resource participation in observation, filtering, and downstream flows proceeds through existing participation machinery. This ADR does not redefine participation.

## Relationship To ADR-0099

ADR-0099 binds the canonical resolution vocabulary.

Resource is a new vocabulary addition originating from the Topic 3 Shared Understanding and this ADR.

ADR-0099 canonical definitions #8 Capability, #9 Trait, and #10 Constraint remain untouched.

---

# 14. Relationship To ADR-0104

ADR-0103 owns:

```text
Resource Observation

Resource Freshness

Resource Federation

Resource Filtering
```

ADR-0104 owns:

```text
Selection

Resolution

Admission

Scheduling

Candidate Sets
```

Resource information may participate in later stages.

ADR-0103 does not define those stages.

---

## 14.1 Resolution Pipeline Acknowledgement

The Shared Understanding records an illustrative future resolution pipeline:

```text
Registry Query

↓

Candidate Set

↓

Trust Evaluation

↓

Governance Evaluation

↓

Resolution Outcome
```

Resource Filtering output is an input to that pipeline.

The surface required by the Shared Understanding ("Plugin Architecture should establish the surface") is satisfied by the filtering output and the candidate-set seam.

Trust, governance, and admissibility evaluation within the pipeline remain owned by ADR-0104 (pipeline ownership) and ADR-0105 (trust and governance-consequence ownership).

This ADR defines no resolution hooks and no resolution outcomes.

---

## 14.2 Determinism Posture

Resource observations participate only as observed inputs.

What enters frozen selection composition, and what constitutes replay evidence, remains owned by ADR-0104, with replay identity owned by ADR-0096.

---

# 15. Relationship To ADR-0105

ADR-0105 owns:

```text
Trust

Integrity

Governance Consequences
```

Resources provide observations.

Resources do not define trust.

---

# 16. Relationship To ADR-0106

ADR-0106 may expose Resource concepts through language surfaces.

This ADR defines architecture only.

No language syntax is introduced.

---

# 17. Consequences

## Positive

Establishes:

```text
Resource Architecture

Observation Model

Freshness Model

Federation Model

Filtering Model
```

Provides a stable substrate for future admission and selection architecture.

---

## Negative

Introduces:

```text
Observation Requirements

Freshness Responsibilities

Federation Requirements
```

for future implementation work.

---

## Neutral

Does not define:

```text
Selection

Scheduling

Trust

Query Syntax
```

These remain successor concerns.

---

# 18. Rejected Alternatives

## RA-1

Resource = Capability

Rejected.

Resources describe environment.

Capabilities describe functionality.

---

## RA-2

Resource = Trait

Rejected.

Traits and Resources answer different questions.

---

## RA-3

Resource = Identity

Rejected.

Resources do not establish identity.

---

## RA-4

Resource Filtering = Selection

Rejected.

Filtering reduces possibilities.

Selection chooses possibilities.

---

## RA-5

Federated Observation = Federated Truth

Rejected.

Federation distributes observations.

Truth evaluation remains separate.

---

## RA-6

Exposure Surface = Resource

Rejected.

Interfaces expose Resources.

Interfaces are not themselves Resources.

---

## RA-7

Resources May Be Assumed

Rejected.

Resources require observation.

---

# 19. Open Questions

## OQ-1

Should Resources become a dedicated Registry category?

Explicit acknowledgement: the Topic 3 Shared Understanding reached the position that Resources should become a first-class RegistryHub registry category (SU §4.1, §4.3, §10.1, §16), gaining Identity, Version, Namespace, Governance, Trust, and Provenance through existing RegistryHub mechanisms.

The current estate does not contain a Resource registry category: no RESOURCE member exists in the RegistryCategory contract today.

This ADR records that position and defers its adoption. The deferral is a decision, not an omission: category introduction is successor work operating within the ADR-0097 RegistryHub role model, and interacts with Registry Object versioning questions whose compatibility ownership remains with ADR-0006.

Deferred to successor work.

---

## OQ-2

How should Resource freshness thresholds be governed?

Related Shared Understanding question: what federation freshness guarantees should exist?

The evaluation topology (§11.5) answers the structural part — federated information is Most Recently Known State, not Guaranteed Current State. Threshold governance and guarantee semantics remain open.

Deferred.

---

## OQ-3

How should Resource taxonomy governance operate?

Deferred.

---

## OQ-4

How should conflicting federated observations be surfaced?

Deferred.

---

## OQ-5

What relationship should exist between Resource Federation and future provenance systems?

Deferred.

---

## OQ-6

What resource information is safe to expose across trust boundaries?

Raised by the transport-integrity boundary (§11.6). Trust ownership remains ADR-0105.

Deferred.

---

## OQ-7

Should resource observations themselves become first-class artefacts, or remain node-owned transient measurements?

Raised by the Shared Understanding. Interacts with OQ-5 (provenance relationship).

Deferred.

---

## OQ-8

Which observations are authoritative when observations conflict?

§11.3 records conflicting observations without resolving them. Observation authority interacts with trust evaluation (ADR-0105) and selection (ADR-0104).

Deferred.

---

# 20. Outcome

The architecture adopts:

```text
Resource
=
Observed environmental attribute
```

as a first-class architectural concept.

The architecture further adopts:

```text
Observation

Freshness

Federation

Filtering
```

as core Resource concerns.

Resources remain distinct from:

```text
Capability

Trait

Identity

Selection
```

and participate only as observed inputs into future decision-making processes.

ADR-0103 establishes the Resource architecture foundation upon which later admission, selection, trust and query-surface work may build.

---

**Filed:** Plugin Architecture Programme (ADR-C — Resource Architecture), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0103-RATIFICATION-01, 2026-10-27. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-13 applied) and amendment review (PASS); added to the architectural baseline. ADR-0104–ADR-0106 shall consume ADR-0103 as foundational guidance.
