# CAPABILITY-VOCABULARY-AND-DEPENDENCIES-SHARED-UNDERSTANDING-01

**Status:** Shared Understanding Reached  
**Discussion Area:** Topic 2 - Capability Vocabulary & Dependencies  
**Participants:** Authority Discussion Session  
**Purpose:** Establish a shared architectural understanding prior to ADR commissioning and codebase-alignment review.

---

# 1. Scope

This artefact captures the shared understanding derived during Topic 2 discussions.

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

Plugin Architecture ADR drafting
```

This is not ADR wording.

This is not ratified architecture.

---

# 2. Core Determination

The primary architectural unit is not:

```text
Capability
```

in isolation.

Current shared understanding is:

```text
Capability
+
Trait
+
Resource
```

These are distinct concepts and should not be collapsed into a single concept.

They may however participate in a common matching and selection architecture.

---

# 3. Capability Definition

## 3.1 Capability

A capability is understood as:

```text
A behavioural contract.
```

A capability answers:

```text
What can this object do?
```

Examples:

```text
vector-storage

embedding-generation

semantic-search

persona-orchestration

argumentation
```

Capabilities are not:

```text
Implementations

Deployments

Resources

Service Instances
```

A capability may be satisfied by multiple implementations.

---

## 3.2 Capabilities Are Not Resolution

A capability does not select an implementation.

Example:

```text
Capability:
vector-storage
```

may be satisfied by:

```text
Qdrant

Chroma

FutureStore

OpenSearch
```

A capability participates in matching.

A capability does not inherently perform resolution.

---

# 4. Trait Definition

## 4.1 Trait

A trait is understood as:

```text
A qualifier.
```

A trait answers:

```text
How does it do it?
```

Examples:

```text
persistent

ephemeral

local

remote

federated

qdrant

chroma

high-throughput
```

Traits are expected to be used as filters during matching.

---

## 4.2 Trait Categories

Current discussion identifies two broad categories.

### Strong Traits

Traits which influence runtime behaviour or are implementation-defined.

Examples:

```text
persistent

ephemeral

local

remote
```

These may be runtime-significant.

---

### Weak Traits

Traits operating more like searchable tags.

Examples:

```text
experimental

marketing

preferred
```

These are discoverability aids and may have no runtime meaning.

No final position is adopted regarding the exact distinction.

---

# 5. Resource Definition

Resource discussion has been intentionally limited within Topic 2.

Current shared understanding:

```text
Resources are environmental
or runtime concerns.
```

A resource answers:

```text
What exists?

What is available?

What is required?
```

Examples:

```text
CPU

GPU

Memory

Filesystem

Network

RabbitMQ

Database Endpoint
```

Resources appear materially different from both:

```text
Capabilities

Traits
```

because resources may be quantifiable and consumable.

The majority of resource architecture is deferred to Topic 3.

---

# 6. Capability Registry

## 6.1 Registry Object Type

Current leaning:

Capabilities should be considered as candidates for a dedicated registry object type.

Illustrative examples:

```text
Capability:
vector-storage

Capability:
embedding-generation

Capability:
semantic-search
```

This would permit:

```text
Discovery

Governance

Versioning

Ownership

Documentation

Vocabulary Control
```

using common RegistryHub mechanisms.

No ratified position yet exists.

---

## 6.2 Capability Vocabulary

Current direction:

```text
Core Vocabulary

+

Extensible Vocabulary
```

The capability system must support extension.

However:

```text
Capability Names
```

should not become uncontrolled free-form strings.

Vocabulary ownership remains an ADR concern.

---

# 7. Capability Advertisement

## 7.1 Ownership

Current shared understanding:

Capabilities belong primarily to:

```text
Registry Objects
```

not:

```text
Plugin Distributions
```

A plugin may advertise shared capabilities which are hydrated into contributed registry objects.

Example:

```yaml
Plugin:
  capabilities:
    - vector-storage

Registrations:

  qdrant:
    traits:
      - qdrant

  chroma:
    traits:
      - chroma
```

After hydration:

```text
qdrant
```

advertises:

```text
vector-storage
+
qdrant
```

while:

```text
chroma
```

advertises:

```text
vector-storage
+
chroma
```

without duplicating declarations.

---

# 8. Capability Matching

## 8.1 Unified Query Model

Current shared understanding favours:

```text
One Query Language
```

rather than:

```text
Independent Matching Systems
```

for:

```text
Capabilities

Traits

Resources
```

Internally these may be processed through multiple stages.

Externally they should appear as a single matching surface.

---

## 8.2 Example

Illustrative query:

```yaml
uses:
  capability: vector-storage

  traits:
    - qdrant
```

Expected behaviour:

```text
Capability Match

↓

Trait Filter

↓

Candidate Set
```

---

# 9. Matching vs Resolution

## 9.1 Matching

Matching builds a candidate set.

Matching does not choose a winner.

Example:

```text
Capability:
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

## 9.2 Selection

Selection chooses from a candidate set.

Selection is distinct from capability matching.

Examples of possible selection policies:

```text
Round Robin

Hash Based

Random Bag

Governance Directed

Local First
```

No specific algorithm is selected.

---

## 9.3 Resolution

Resolution produces a concrete object identity.

Example:

```text
vector-storage

↓

example.chorais.vectordbs.qdrantdb@2.0
```

After resolution:

```text
IR Freeze

↓

Trace

↓

Replay
```

operate on the concrete identity.

---

# 10. Selection Policy

Current shared understanding:

Selection policy may be influenced by multiple layers.

Examples:

```text
Scena Preferences

Governance Rules

Node Configuration

Runtime Defaults
```

Current leaning:

```text
All participate
with precedence rules.
```

Exact precedence remains unresolved.

---

# 11. Capability Dependencies

## 11.1 Reconsideration

Discussion identified uncertainty around whether:

```text
Plugin Distributions
```

should declare capability dependencies at all.

Current leaning:

```text
Capabilities belong to
Registry Objects.

Dependencies therefore likely belong
to Registry Objects.
```

rather than plugin distributions.

---

## 11.2 Illustrative Example

Potential future shape:

```yaml
persona:
  devils-advocate:

    requires:
      capability:
        vector-storage
```

rather than:

```yaml
plugin:

  requires:
    vector-storage
```

No final position is adopted.

---

# 12. Missing Capability Behaviour

If a capability-based match produces:

```text
No Candidates
```

then current leaning is:

```text
Scena Lowering Failure
```

with an appropriate:

```text
Prerequisites Unsatisfied
```

style error.

Current direction rejects:

```text
Late Runtime Discovery Failure
```

for capability satisfaction.

---

# 13. Capability Versions

Current leaning:

Capabilities may themselves require:

```text
Identity

Version

Namespace

Governance

Trust

Provenance
```

if capabilities become registry objects.

Examples:

```text
vector-storage@1.0

vector-storage@2.0
```

However:

```text
Capability Versioning
```

appears conceptually different from:

```text
Plugin Versioning
```

and requires further ADR discussion.

No final position is adopted.

---

# 14. Emerging Capability Engine Concept

A new architectural concept emerged during discussion.

Working name:

```text
Capability Engine
```

Potential responsibilities:

```text
Capability Vocabulary

Trait Vocabulary

Matching

Filtering

Selection

Resolution

Operator Evaluation
```

No adoption occurs through this artefact.

The concept remains subject to further review.

---

# 15. Rejected Positions

## R1

```text
Capability
=
Implementation
```

Rejected.

---

## R2

```text
Capability
=
Provider Identity
```

Rejected.

---

## R3

```text
Capabilities
resolve directly to implementations
```

Rejected.

Capability matching and implementation resolution are separate concerns.

---

## R4

```text
Every implementation requires
a unique capability name
```

Rejected.

This would lead to uncontrolled vocabulary growth.

---

# 16. Open Questions

## OQ-1

Should capabilities become a dedicated RegistryHub registry category?

THis has been superceded after discution to the following:
## PD-1

Preliminary Direction

Capabilities are expected to become
a dedicated RegistryHub registry category.

Rationale:

Capability identity, versioning,
governance, provenance and vocabulary
ownership all become substantially
easier when capabilities are first-class
registry objects.

Final ratification remains an ADR concern.

---

## OQ-2

Should traits operate under:

```text
Controlled Vocabulary

or

Mixed Vocabulary
```

?

---

## OQ-3

Exact ownership model for dependencies.

Current leaning:

```text
Registry Objects
```

but unresolved.

---

## OQ-4

Selection-policy precedence:

```text
Scena

Governance

Node

Runtime
```

ordering remains unresolved.

---

## OQ-5

Capability version semantics.

Relationship between:

```text
Capability Identity

Capability Version

Capability Evolution
```

remains unresolved.

---

# 17. Outcome

Shared understanding reached.

Current assessment:

```text
Capability
=
Behavioural Contract

Trait
=
Qualifier

Resource
=
Environmental Concern

Capabilities belong primarily
to Registry Objects

Capability Matching
=
Separate from Resolution

Selection
=
Independent Architectural Concern

Resolution
=
Produces Concrete Identity

Capability + Trait + Resource
=
Unified Query Surface
```

**Status:** COMPLETE

**Ready for:** Topic 3 - Resources & Exposure