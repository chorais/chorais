# ADR-0102
# Capability & Trait Architecture

**Status:** Ratified  
**Date:** 2026-10-27  
**Category:** Plugin Architecture  
**Depends On:** ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101  
**Supersedes:** None  
**Blocks:** ADR-0103, ADR-0104, ADR-0105, ADR-0106

---

# 1. Status

Ratified.

Ratified by authority disposition AD-ADR-0102-RATIFICATION-01 (Authority Date: 2026-10-27).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. Successor ADRs shall consume ADR-0102 as foundational guidance.

---

# 2. Context

ADR-0101 established:

```text
Plugin
    ↓
Distribution
    ↓
Manifest
    ↓
Registrations
    ↓
Registry Objects
```

and ratified the identity substrate upon which future Plugin Architecture work builds.

However the architecture does not yet formally define:

```text
Capabilities

Traits

Capability Dependencies

Capability Matching

Capability Registration

Capability Ownership
```

The current estate contains capability-adjacent enforcement mechanisms and capability-related fields, but no architectural definition of:

```text
What a Capability is

What a Trait is

How the two relate

How matching occurs

How dependencies should be expressed
```

Without a formal architecture:

```text
Capability Authoring

Capability Discovery

Capability Dependencies

Candidate Production
```

remain implementation-specific concepts rather than architectural concepts.

This ADR establishes the capability and trait model.

---

# 3. Problem Statement

The architecture requires a mechanism for expressing:

```text
What functionality is required

What functionality is available

How compatibility is evaluated

How candidate providers are identified
```

while preserving separation between:

```text
Capability

Trait

Resource

Identity
```

The architecture must support:

```text
Implementation substitution

Provider evolution

Plugin evolution

Future matching systems

Future candidate-set systems
```

without coupling consumers to specific implementations.

---

# 3A. Illustrative Syntax

All example syntax in this ADR — including `Requires:` blocks, capability names such as `vector-storage`, and trait names such as `qdrant` — is illustrative only.

Example syntax is not normative grammar and does not ratify capability naming conventions.

The capability identifier naming convention remains an open question (OQ-4). The estate currently contains multiple capability-vocabulary and capability-identifier conventions; successor work reconciles them rather than inheriting any example spelling from this ADR.

---

# 4. Decision

The architecture adopts Capability and Trait as distinct concepts.

Capabilities describe:

```text
What functionality exists.
```

Traits describe:

```text
How that functionality is realised.
```

Capabilities and Traits shall remain separate architectural dimensions.

Resources remain a separate dimension governed by ADR-0103.

---

# 4A. Normative Requirements

The following requirements are binding.

## NR-1 Capability Independence

A Capability SHALL describe functional outcomes.

A Capability SHALL NOT identify a specific implementation.

---

## NR-2 Trait Independence

A Trait SHALL describe implementation characteristics.

A Trait SHALL NOT define Capability identity.

A Trait SHALL NOT constitute Capability fulfilment in isolation.

---

## NR-3 Resource Separation

Resources SHALL remain architecturally distinct from Capabilities and Traits.

Capability evaluation SHALL NOT redefine Resource semantics.

Resource ownership remains with ADR-0103.

---

## NR-4 Capability Registration

Capability declarations SHALL originate from Plugin-originated declarations governed by ADR-0101 or equivalent future registration mechanisms.

Capability declarations SHALL be attributable to an identifiable source.

---

## NR-5 Capability Dependencies

Capability dependencies SHALL be expressible without reference to specific implementations.

Dependencies MAY be satisfied by multiple implementations.

---

## NR-6 Matching Output

Capability Matching SHALL produce candidate possibilities.

Capability Matching SHALL NOT perform Selection.

Capability Matching SHALL NOT perform Resolution.

Capability Matching SHALL NOT perform Admission.

---

## NR-7 Capability Hydration

Hydration SHALL preserve Capability identity.

Hydration SHALL NOT create new Capabilities implicitly.

---

## NR-8 Compatibility Ownership

Capability architecture SHALL NOT define version compatibility semantics.

Compatibility ownership remains with ADR-0006.

---

# 5. Core Concepts

## 5.1 Capability

A Capability describes a functional outcome.

A Capability answers:

```text
What can it do?
```

Examples:

```text
vector-storage

text-generation

embedding-generation

document-search

memory-persistence
```

Capabilities are implementation-independent.

---

## 5.2 Trait

A Trait describes the characteristics of an implementation.

A Trait answers:

```text
How does it do it?
```

Examples:

```text
qdrant

chroma

llama

gemma

local

remote

federated
```

Traits are descriptive.

Traits do not define capability identity.

---

## 5.3 Resource

Resources remain distinct from Capabilities and Traits.

Resources answer:

```text
What environment exists?
```

Examples:

```text
gpu_vram

core_count

free_memory

reachable

command_runtime
```

Resource examples are declarative descriptions of environment.

Probing or observing whether a resource exists is Resource Observation and remains owned by ADR-0103 (BC-1).

Resources are governed by ADR-0103.

This ADR neither defines nor modifies resource architecture.

---

# 6. Architectural Separation

The architecture adopts the following distinction:

```text
Capability
=
What can be done?

Trait
=
How is it done?

Resource
=
What environment is available?
```

These concerns shall not be collapsed.

---

## Example

```text
Capability
    vector-storage

Trait
    qdrant

Resource
    16GB free memory
```

Each describes a different architectural concern.

---

# 7. Capability Vocabulary

## 7.1 First-Class Architectural Concept

Capabilities are first-class architectural concepts.

Capabilities are not implementation names.

Capabilities are not registry identities.

Capabilities are not plugin identities.

---

## 7.2 Stable Vocabulary

Capabilities should be stable across implementations.

Examples:

```text
vector-storage

text-generation

document-search
```

rather than:

```text
qdrant

llama

gemma
```

which are implementation-specific concerns.

Capability names constitute controlled vocabulary.

Capability names SHALL NOT become uncontrolled free-form strings.

The vocabulary is expected to operate as a core vocabulary plus an extensible vocabulary (Topic 2 Shared Understanding §6.2).

Vocabulary governance mechanics — ownership, review, and extension procedures — remain deferred (OQ-3, OQ-4).

---

## 7.3 Ownership

Capability declarations originate from Plugin declarations defined by ADR-0101.

Capability ownership is therefore traceable through:

```text
Plugin
    ↓
Distribution
    ↓
Manifest
    ↓
Capability Declaration
```

while remaining implementation-independent once declared.

Manifest-level capability declaration fields do not currently exist in the estate: the manifest surface defined by ADR-0101 carries no capability or dependency fields today, and no manifest-declared capability declarations exist.

The manifest capability-declaration surface is successor implementation work and a prerequisite for the declaration chain described here.

This is recorded as an estate gap, not an ADR defect.

---

# 8. Capability Registration

Capabilities become associated with Registry Objects through registration.

Conceptually:

```text
Plugin
    ↓
Manifest
    ↓
Capability Declaration
    ↓
Hydration
    ↓
Registry Object
```

Within the model defined by this ADR, Capabilities themselves are not Registry Objects.

Capabilities describe Registry Objects.

**PD-1 Disposition.** The Topic 2 Shared Understanding superseded its OQ-1 with PD-1 (Preliminary Direction):

```text
Capabilities are expected to become
a dedicated RegistryHub registry category.

Final ratification remains an ADR concern.
```

PD-1 is explicitly acknowledged and remains open.

This ADR records the current-architecture posture — Capabilities are architectural concepts that describe Registry Objects — and neither adopts nor rejects PD-1.

Whether Capabilities should additionally exist as Registry Objects in their own right, as a dedicated RegistryHub registry category, is carried as OQ-1 and remains subject to authority ratification.

No silent divergence from PD-1 is intended.

---

# 9. Traits

## 9.1 Purpose

Traits provide descriptive qualification.

Traits enable architectural distinction between multiple implementations of the same Capability.

Example:

```text
Capability
    vector-storage
```

may be accompanied by:

```text
Trait
    qdrant
```

or:

```text
Trait
    chroma
```

while preserving the same Capability identity.

Traits are expected to participate in matching as filters (§11.4), consistent with the Topic 2 Shared Understanding.

---

## 9.2 Non-Identity

Traits do not define:

```text
Identity

Capability Identity

Plugin Identity

Registry Identity
```

Traits are descriptive only.

---

## 9.3 Extensibility

Multiple Traits may describe a single Registry Object.

The architecture imposes no fixed Trait hierarchy.

Future ADRs may define governance around Trait authoring.

---

# 10. Capability Dependencies

## 10.1 Principle

Dependencies should be expressed through Capabilities rather than implementations.

Preferred:

```text
Requires:
    vector-storage
```

Not Preferred:

```text
Requires:
    qdrant-provider
```

---

## 10.2 Benefits

Capability dependencies permit:

```text
Implementation substitution

Vendor substitution

Future implementations

Candidate generation
```

without changing dependent artefacts.

---

## 10.3 Satisfaction

A dependency is satisfied when one or more candidates provide the required Capability.

Selection of a specific candidate is outside the scope of this ADR.

---

## 10.4 Declaration Location

The primary location of Capability dependency declarations — Registry Objects or Plugin distributions — is unresolved (OQ-7).

The Topic 2 Shared Understanding recorded a leaning towards Registry Objects: capabilities belong to Registry Objects, and dependencies therefore likely belong to Registry Objects.

No declaration location is adopted by this ADR.

---

# 11. Capability Matching

## 11.1 Purpose

Capability Matching determines which Registry Objects satisfy a stated Capability requirement.

Matching answers:

```text
What could satisfy this requirement?
```

---

## 11.2 Output

Matching produces candidates.

Matching does not select candidates.

Matching does not resolve candidates.

Matching does not execute candidates.

---

## 11.3 Separation

The architecture formally separates:

```text
Requirement
    ↓
Matching
    ↓
Candidate Production
```

from:

```text
Selection
    ↓
Resolution
    ↓
Admission
    ↓
Execution
```

The latter sequence belongs to ADR-0104.

---

## 11.4 Trait Filtering

Trait filtering participates in the matching stage.

A matching flow may proceed:

```text
Capability Match
    ↓
Trait Filter
    ↓
Candidate Production
```

Trait filtering narrows candidates by property tests without scoring or ranking, consistent with the ADR-0099 definition of Filtering.

Trait filtering does not select, resolve, or admit candidates.

Query and operator syntax for trait filters remains owned by ADR-0106.

---

# 12. Candidate Relationship

Capability Matching is expected to become a primary producer of Candidate Sets.

Conceptually:

```text
Capability Requirement
    ↓
Matching
    ↓
Candidate Production
    ↓
Candidate Set
```

Candidate Sets remain governed by ADR-0104.

This ADR defines only the matching relationship.

Outcome ownership is likewise deferred to ADR-0104.

Outcomes such as No Candidate, Unsatisfied Dependency, and Prerequisite Failure are selection-stage concerns; this ADR adopts no outcome taxonomy for them.

The Topic 2 Shared Understanding recorded a leaning towards lowering-time failure with a `Prerequisites Unsatisfied` style error, and against late runtime discovery failure, for capability satisfaction; that leaning remains input to ADR-0104 and is not a decision of this ADR.

---

# 13. Hydration

## 13.1 Principle

Capabilities may be declared at Plugin level and hydrated into Registry Objects.

This follows the ADR-0101 hydration model.

---

## 13.2 Architecture

Conceptually:

```text
Plugin Manifest
    ↓
Capability Declaration
    ↓
Hydration
    ↓
Registry Object Metadata
```

Hydration does not alter Capability identity.

---

## 13.3 Enforcement Surfaces

Existing capability-enforcement mechanisms should be preferred where practical.

The architecture favours:

```text
Extending Existing Mechanisms
```

rather than:

```text
Creating Parallel Mechanisms
```

for capability enforcement.

## Consumption Principle

Where existing capability enforcement surfaces exist, ADR-0102 prefers their extension and population.

Successor implementation work SHOULD consume existing capability-enforcement mechanisms before introducing new capability-enforcement mechanisms.

Parallel capability subsystems require explicit architectural justification.

Successor implementation work SHALL inventory existing capability-enforcement surfaces before extending them, and SHALL record a per-surface disposition (consume or supersede).

Known surfaces include the provider-capability admissibility envelope path (currently exercised only in test fixtures), the evaluator required and provided capability compatibility contract, governance principal and authority capability-class checks, persona routing capability gates, and tool and provider invocation capability gates.

This inventory requirement is architectural governance only; it does not itself mandate implementation.

Successor implementation work SHALL additionally disposition ADR-0068 (Provider Capability Catalogue) — by consuming or superseding it — before introducing any new capability register or catalogue, so that parallel capability catalogues do not proliferate.

This ADR performs no such disposition itself.

---

# 14. Compatibility

Compatibility is distinct from Capability identity.

Capability identity answers:

```text
What functionality exists?
```

Compatibility answers:

```text
Can two things interoperate?
```

Compatibility ownership remains with:

```text
ADR-0006
Registry Version Compatibility Model
```

This ADR introduces no compatibility model.

Whether Capabilities themselves carry versions is unresolved (OQ-8); no Capability version model is created by this ADR.

---

# 14A. Relationship To ADR-0095 Through ADR-0100

ADR-0095 formalises four independent architectural domains — Capability, Trait, Constraint, Identity — and binds their canonical definitions into ADR-0099.

ADR-0102 relates to that baseline as follows.

## Posture

ADR-0102 formalises and extends the Capability and Trait domains within the plugin architecture.

It does not merge, rename, or re-scope any ADR-0095 domain. This ADR is the dedicated ratifying ADR contemplated by ADR-0095 Decision 4 insofar as it formalises and extends — but does not collapse — those domains (P-1: Capability ≠ Trait ≠ Resource).

## Domain Definitions

ADR-0095 records:

```text
Capability  =  What can this thing do?
Trait       =  What properties does this thing possess?
Constraint  =  What requirements are imposed?
Identity    =  What thing was selected?
```

This ADR expresses the Capability question equivalently ("What can it do?") and expresses the Trait question colloquially as "How does it do it?".

Both expressions describe the ADR-0095 and ADR-0099 Trait domain: a describable property of a participant (NR-2: implementation characteristics).

Where phrasing differs, the ADR-0099 canonical definitions remain the vocabulary baseline; this ADR's phrasing is an architectural elaboration, not a redefinition.

## Vocabulary Binding

The Capability and Trait definitions in this ADR enter the resolution vocabulary consistent with ADR-0099, following the ADR-0101 precedent (ADR-0101 §6.1).

## Constraint Relationship

A Capability Requirement (§11.1, §12) corresponds to the ADR-0095 Constraint role: a consumer-imposed instrument that narrows candidate space or gates outcomes, evaluated by matching against capability declarations.

This ADR does not redefine the Constraint domain and does not collapse requirement expressions into Capabilities (NR-1, RA-1).

## Relationship To ADR-0096

ADR-0096 ratified deterministic selection.

ADR-0102's matching output precedes that selection stage. Matching does not modify, replace, or participate in ADR-0096 selection semantics.

## Relationship To ADR-0097

ADR-0097 defines the RegistryHub role model.

OQ-1 and OQ-2 (dedicated Capability and Trait registry categories) would operate within ADR-0097's role model. This ADR introduces no registry category.

## Relationship To ADR-0098

ADR-0098 defines the participation model.

Capability and Trait participation in admission, selection, and execution flows through existing participation machinery. This ADR does not redefine participation.

## Relationship To ADR-0100

ADR-0100 owns identity architecture, including the prohibition on generic Trait→Identity resolution (RA-5).

This ADR introduces no identity mechanism. Capability and Trait identity is not created by this ADR.

Compatibility remains owned by ADR-0006 (§14, NR-8).

---

# 15. Relationship To ADR-0101

ADR-0101 owns:

```text
Plugin

Distribution

Manifest

Identity

Registration
```

ADR-0102 consumes those concepts.

Capabilities originate from Plugin declarations but do not redefine Plugin architecture.

---

# 16. Relationship To ADR-0103

ADR-0103 owns:

```text
Resources

Observation

Measurement

Availability

Federation
```

Capability Matching may eventually consume Resource information.

This ADR does not define Resource architecture.

---

# 17. Relationship To ADR-0104

ADR-0102 owns:

```text
Capability Matching

Candidate Production
```

ADR-0104 owns:

```text
Selection

Resolution

Admission

Scheduling

Candidate Sets
```

Matching and Selection are separate architectural concerns.

---

# 17A. Boundary Constraints

The following ADR boundaries are binding.

## BC-1 Resource Boundary

ADR-0102 does not define:

- Resource discovery
- Resource collection
- Resource observation
- Resource federation
- Resource freshness
- Resource evaluation

These concerns belong exclusively to ADR-0103.

---

## BC-2 Selection Boundary

ADR-0102 does not define:

- Candidate ordering
- Candidate selection
- Resolution
- Admission
- Scheduling

These concerns belong exclusively to ADR-0104.

---

## BC-3 Trust Boundary

ADR-0102 does not define:

- Trust scoring
- Trust evaluation
- Integrity verification
- Governance consequences

These concerns belong exclusively to ADR-0105.

---

## BC-4 Language Boundary

ADR-0102 defines architectural concepts only.

ADR-0102 does not define:

- Query syntax
- Chord grammar
- Query operators
- Collection syntax

These concerns belong exclusively to ADR-0106.

---

# 18. Relationship To ADR-0105

ADR-0105 owns:

```text
Trust

Integrity

Governance Consequences

Provenance Evaluation
```

Capabilities and Traits do not imply trust.

Trust evaluation is outside the scope of this ADR.

---

# 19. Relationship To ADR-0106

ADR-0106 may introduce language-level query surfaces involving Capabilities and Traits.

This ADR defines the underlying architecture only.

No language syntax is introduced.

---

# 20. Consequences

## Positive

Establishes:

```text
Capability Architecture

Trait Architecture

Matching Architecture

Implementation Independence

Capability Dependencies
```

Provides a foundation for candidate production and future selection architecture.

---

## Negative

Introduces:

```text
Capability Vocabulary Governance

Capability Registration Responsibilities

Hydration Requirements
```

that require future implementation.

---

## Neutral

Does not define:

```text
Resources

Selection

Resolution

Trust

Query Syntax
```

These remain successor concerns.

---

# 21. Rejected Alternatives

## RA-1

Capability = Trait

Rejected.

These answer different questions.

---

## RA-2

Capability = Resource

Rejected.

These represent different architectural dimensions.

---

## RA-3

Matching = Selection

Rejected.

Matching produces candidates.

Selection chooses candidates.

---

## RA-4

Dependencies Must Reference Implementations

Rejected.

Dependencies should prefer Capabilities.

---

## RA-5

Generic Capability Resolver

Rejected.

ADR-0100 constraints apply.

---

## RA-6

Capability Identity Equals Plugin Identity

Rejected.

Capabilities are architectural concepts.

Plugin Identity remains governed by ADR-0101.


## RA-7

Capability Ownership Implies Capability Identity

Rejected.

Capability declarations may originate from specific Plugins.

Capability identity remains implementation-independent.

---

## RA-8

Capability Matching Produces Execution Decisions

Rejected.

Matching identifies possibilities.

Execution decisions belong to later architectural stages.

---

## RA-9

Capabilities Require Resources To Be Capabilities

Rejected.

Resources remain a separate architectural dimension governed by ADR-0103.

---

# 22. Open Questions

## OQ-1

Should Capabilities become a dedicated RegistryHub registry category?

The Topic 2 Shared Understanding superseded its original question with PD-1 (Preliminary Direction): Capabilities are expected to become a dedicated RegistryHub registry category, with final ratification remaining an ADR concern.

PD-1 is recorded and remains open; §8 records the current-architecture posture without adopting or rejecting PD-1.

Deferred.

---

## OQ-2

Should Traits become a dedicated RegistryHub category?

Deferred.

---

## OQ-3

How should Capability governance operate?

Deferred.

---

## OQ-4

How should Capability namespaces be structured?

Deferred.

---

## OQ-5

What matching algorithm(s) should be standardised?

Deferred.

---

## OQ-6

Should strong and weak Traits be formally distinguished?

Deferred.

---

## OQ-7

Where should Capability dependency declarations primarily reside?

Registry Objects or Plugin distributions. The Topic 2 Shared Understanding leaned towards Registry Objects (§10.4). Unresolved.

Deferred.

---

## OQ-8

How do Capability versions relate to Plugin versions and to ADR-0006 compatibility?

The Topic 2 Shared Understanding recorded a leaning towards Capability-level versioning (for example `vector-storage@1.0`) and that Capability versioning appears conceptually distinct from Plugin versioning.

The interaction with ADR-0006 (Registry Version Compatibility Model) and ADR-0101 (version-as-identity) is unrecorded beyond this acknowledgement.

No Capability version model is created by this ADR.

Deferred.

---

# 23. Outcome

The architecture adopts:

```text
Capability
=
What can be done?

Trait
=
How it is done?

Resource
=
What environment exists?
```

as distinct architectural dimensions.

Capabilities become the preferred mechanism for expressing functional dependencies.

Capability Matching becomes the architectural producer of candidate possibilities.

Selection, Resolution and Candidate Set ownership remain deferred to ADR-0104.

ADR-0102 establishes the architectural foundation for capability-driven composition while preserving implementation independence and maintaining separation from identity, resources, trust and execution concerns.

---

**Filed:** Plugin Architecture Programme (ADR-B — Capability & Trait Architecture), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0102-RATIFICATION-01, 2026-10-27. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-12 applied) and amendment review (PASS); added to the architectural baseline. ADR-0103–ADR-0106 shall consume ADR-0102 as foundational guidance.
