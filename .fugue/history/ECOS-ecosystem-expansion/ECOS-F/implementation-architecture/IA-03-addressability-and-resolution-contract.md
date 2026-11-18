# ECOS-F Shared Understanding

# IA-03 - Addressability & Resolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how artefacts are addressed, resolved and discovered throughout ECOS-F.

This contract establishes:

- Address semantics
- Reference semantics
- Resolution boundaries
- RegistryHub responsibilities
- Local versus distributed resolution
- Registry ownership boundaries
- Address resolution outcomes
- Registry namespace behaviour

This contract intentionally does not define:

- Query Grammar
- Discovery Language Syntax
- Wildcard Semantics
- Mesh Routing
- Federation Protocols
- Locator Formats
- Candidate Selection
- Registry Family Federation

These remain later architecture concerns.

---

# 1. Foundational Principles

## 1.1 Four Distinct Concepts

ECOS-F distinguishes four separate concepts:

```text
Record
    ↓
Reference
    ↓
Address
    ↓
Discovery Expression
```

They are not interchangeable.

---

## 1.2 Record

A Record is the authoritative persisted artefact.

Examples:

```text
Assertion
Relationship
Perspective
Collection
Engram
Lens
Governance Artefact
```

Records are governed by IA-01.

---

## 1.3 Reference

A Reference is a fully-qualified identifier of a specific intended artefact.

A Reference is deterministic.

A Reference may be persisted.

A Reference must resolve to zero or one artefact.

References are governed by IA-02.

---

## 1.4 Address

An Address is a human-readable lookup expression.

An Address is not authoritative.

An Address requires resolution before becoming a Reference.

Addresses must not be persisted where deterministic references are required.

---

## 1.5 Discovery Expression

A Discovery Expression is an expansion expression.

Discovery Expressions are evaluated rather than resolved.

Discovery Expressions may return:

```text
0..n
```

results.

A Discovery Expression is neither a Reference nor an Address.

---

# 2. Addressability Principles

## 2.1 Reference Principle

A Reference identifies a thing.

---

## 2.2 Address Principle

An Address identifies a lookup path.

---

## 2.3 Discovery Principle

A Discovery Expression identifies a search space.

---

## 2.4 Resolution Principle

The canonical resolution chain is:

```text
Address
    ↓
Reference
    ↓
Record
```

---

## 2.5 Determinism Principle

Stored References must always be deterministic.

Discovery behaviour must never be embedded into persisted References.

---

# 3. Canonical Address Forms

## 3.1 Address Examples

Examples:

```text
perspective://finance

perspective://customer/finance

engram://security-review

lens://risk-analysis
```

Addresses remain human-readable.

---

## 3.2 Address Characteristics

Addresses:

- are registry-facing
- are human-friendly
- are context-sensitive
- require resolution

Addresses are not authoritative identities.

---

## 3.3 Reference Characteristics

Examples:

```text
local/perspective/finance

local/perspective/customer/finance

lattice-a/perspective/customer/finance
```

References:

- are fully-qualified
- are deterministic
- are persistent
- identify a single intended artefact

---

## 3.4 Conversion Rules

A Reference may always be converted into an Address.

An Address may not always be convertible into a unique Reference.

Address resolution may fail.

---

# 4. Registry Resolution Boundary

## 4.1 Boundary Principle

Address resolution occurs in two phases:

```text
Distributed Resolution

↓

RegistryHub

↓

Object Registry Resolution
```

---

## 4.2 Distributed Resolution Space

Distributed resolution is responsible for locating:

```text
Application Type
Node
Sub Node
Registry Boundary
RegistryHub
```

Distributed resolution is hierarchical.

Examples:

```text
chorais

lattice

lattice/a

lattice/a/x
```

Distributed resolution ends once a RegistryHub boundary is located.

---

## 4.3 RegistryHub Resolution Boundary

RegistryHub represents the transition point between:

```text
Topology Resolution
```

and

```text
Object Resolution
```

RegistryHub is therefore the Addressability Boundary.

---

## 4.4 Architectural Consequence

Hierarchy exists only until a RegistryHub is reached.

Hierarchy does not extend into object registries.

---

## 4.5 RegistryHub Evolution Rule

Lattice shall not create an independent registry implementation model.

Lattice shall consume and extend the RegistryHub pattern already established within Chorais.

RegistryHub shall therefore become an ecosystem capability rather than a Chorais-specific implementation concern.

Implementations may refactor RegistryHub to support:

- Multi-topology resolution
- Registry Family ownership
- Distributed registry routing
- Cross-system consumption

provided existing RegistryHub obligations remain satisfied.

---

# 5. Object Registry Model

## 5.1 Flat Registry Principle

Object registries are flat keyed collections.

Examples:

```text
Perspective Registry
Lens Registry
Collection Registry
Persona Registry
```

---

## 5.2 No Internal Tree Requirement

Object registries shall not require hierarchical storage structures.

Example:

```text
customer/finance
```

is a key.

Not a tree.

---

## 5.3 Namespace Interpretation

Namespace separators are part of the key.

Examples:

```text
finance

customer/finance

customer/europe/finance
```

The registry stores all entries as keys.

The registry is not required to understand namespace semantics.

---

## 5.4 Discovery Responsibility

Namespace traversal belongs to discovery.

Namespace traversal does not belong to registry storage.

---

# 6. Registry Key Contract

## 6.1 Key Principle

Registry entries are registered against keys.

Example:

```text
customer/finance
```

---

## 6.2 Uniqueness

The full key must be unique.

Examples:

Valid:

```text
customer/finance

consumer/finance
```

Invalid:

```text
customer/finance

customer/finance
```

---

## 6.3 Unnamespaced Entries

Registries may contain unnamespaced entries.

Example:

```text
finance
```

This remains a valid key.

---

## 6.4 Namespace Depth

Namespace depth is unrestricted.

Examples:

```text
finance

customer/finance

customer/europe/finance

customer/europe/uk/finance
```

All remain valid registry keys.

---

# 7. Address Resolution

## 7.1 Resolution Input

Resolution accepts:

```text
Address
```

and attempts to produce:

```text
Reference
```

---

## 7.2 Resolution Output

Resolution produces one of:

```text
Resolved
NotFound
Unavailable
AccessDenied
Ambiguous
```

---

## 7.3 Resolved

The Address resolved to a single deterministic Reference.

---

## 7.4 NotFound

No matching key exists.

---

## 7.5 Unavailable

The target registry or node cannot currently be reached.

---

## 7.6 AccessDenied

Resolution is prohibited by policy.

---

## 7.7 Ambiguous

Multiple candidate References were identified.

Resolution cannot continue safely.

Implementations must fail closed.

---

# 8. Registry Resolution Strategy

## 8.1 Strategy Principle

Resolution strategy is Registry configuration.

Resolution strategy is not embedded into the Address.

---

## 8.2 Candidate Examples

Possible strategies include:

```text
LocalOnly

LocalPreferred

MeshPreferred

MeshRequired
```

These are implementation policies.

The strategy contract remains intentionally open.

---

# 9. Relationship To Discovery

## 9.1 Discovery Separation

Address resolution and Discovery evaluation are separate operations.

---

## 9.2 Address Cardinality

Addresses expect:

```text
0..1
```

results.

---

## 9.3 Discovery Cardinality

Discovery Expressions expect:

```text
0..n
```

results.

---

## 9.4 Storage Rule

Discovery Expressions shall not be persisted where deterministic References are required.

References remain the canonical persisted form.

---

# 10. Open Decisions Deferred From IA-03

The following decisions are intentionally deferred.

---

## IA-03-O1 Query Grammar

The formal syntax for:

```text
*
**
@
[]
()
```

and other operators.

Future Contract:

```text
IA-04 Query & Discovery Language
```

---

## IA-03-O2 Discovery Evaluation Rules

Formal interpretation of:

```text
Wildcards
Version Selectors
Namespace Traversal
Predicate Filters
```

Future Contract:

```text
IA-04 Query & Discovery Language
```

---

## IA-03-O3 Candidate Selection

Behaviour when discovery returns multiple valid candidates.

Future Contract:

```text
IA-04 Discovery
```

---

## IA-03-O4 Registry Family Federation

Cross-family routing.

Cross-family ownership.

Cross-family visibility.

Future Contract:

```text
IA-05 Registry Federation
```

> **Reconciliation note (ACA-07 D-6, 2026-11-18).** The "Future Contract: IA-05 Registry Federation"
> reference above is stale — the actual IA-05 is Understanding & Evaluation, and registry federation
> was delivered as **IA-09 Registry Federation & Mesh Resolution**. The deferred decision IA-03-O4 is
> owned by IA-09.

---

## IA-03-O5 Locator Schemas

The canonical representation of:

```text
Node
Sub-Node
Mesh
Remote Registry
```

Future Contract:

```text
IA-05 Registry Federation
```

> **Reconciliation note (ACA-07 D-6, 2026-11-18).** The "Future Contract: IA-05 Registry Federation"
> reference above is stale — the actual IA-05 is Understanding & Evaluation. Per Authority Determination
> ACA-07 D-6, ownership of **Locator Schemas, Locator Resolution Boundaries and Mesh Location Semantics**
> is assigned to **IA-09 Registry Federation & Mesh Resolution**. This assignment does not modify the
> ownership boundaries of IA-02 (Reference Semantics), IA-03 (Addressability) or IA-04 (Discovery).

---

# Current Position Summary

```text
Record
    =
    Authoritative State

Reference
    =
    Fully Qualified Identity

Address
    =
    Human Readable Lookup

Discovery Expression
    =
    Search Space Expansion

Hierarchy
    =
    Ends At RegistryHub

RegistryHub
    =
    Addressability Boundary

Object Registries
    =
    Flat Keyed Collections

Namespaces
    =
    Key Convention

Resolution
    =
    Address → Reference → Record
```

## IA-03 Findings

### IA-03.1

Records, References, Addresses and Discovery Expressions are distinct architectural concepts.

### IA-03.2

References are canonical, deterministic and persistent.

### IA-03.3

Addresses are human-readable lookup constructs requiring resolution.

### IA-03.4

Discovery Expressions are evaluated rather than resolved.

### IA-03.5

RegistryHub forms the architectural boundary between distributed topology resolution and local object resolution.

### IA-03.6

Hierarchy exists only until a RegistryHub boundary is reached.

### IA-03.7

Object registries are flat keyed collections and do not require internal tree structures.

### IA-03.8

Namespace semantics belong to discovery and query evaluation rather than registry storage.

### IA-03.9

Lattice shall consume and evolve the RegistryHub model rather than create an independent registry architecture.

### IA-03.10

Future registry federation concerns consume IA-03 addressability semantics rather than define them.
