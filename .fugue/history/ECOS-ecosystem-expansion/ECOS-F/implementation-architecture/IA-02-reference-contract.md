# ECOS-F Shared Understanding

# IA-02 - Reference Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the canonical reference model used throughout Lattice.

This contract establishes:

- Reference structure
- Reference identity semantics
- Locator semantics
- Resolution behaviour
- Resolution state handling
- Decay interactions
- Canonical serialisation
- Reference lifecycle requirements

This contract does not:

- Define discovery expressions
- Define candidate selection
- Define mesh routing
- Define federation protocols
- Define locator implementations
- Define storage implementations
- Define query semantics

The purpose of this contract is to establish a stable and implementation-independent reference model that all ECOS-F implementations must support.

---

# 1. Foundational Principles

## 1.1 Reference Principle

A Reference identifies an artefact.

A Reference does not:

- Discover artefacts
- Query artefacts
- Select artefacts
- Execute retrieval strategies

The purpose of a Reference is identification.

---

## 1.2 Separation Principle

The following concepts are distinct:

```text
Identity
≠
Locator
≠
Discovery Expression
```

References identify.

Locators locate.

Discovery Expressions discover.

These concepts must not be conflated.

---

## 1.3 Persistence Independence

References remain valid regardless of:

- Storage technology
- Storage location
- Storage backend
- Shard placement

References identify artefacts independently of their physical storage representation.

---

## 1.4 Availability Independence

Availability and existence are separate concerns.

Failure to resolve a Reference does not imply that the referenced artefact does not exist.

Examples include:

- Archive storage
- Mesh unavailability
- Network partition
- Authorisation failure
- Temporary operational issues

---

# 2. Reference Structure

## 2.1 Canonical Structure

Every Reference shall conform to the following structure:

```text
Reference

├─ Id
├─ Type
└─ Locator
```

---

## 2.2 Id

Id identifies the referenced artefact.

The identifier shall correspond to the artefact's RecordId.

Current preferred identity model:

```text
ULID
```

Identity remains stable throughout the artefact lifecycle.

---

## 2.3 Type

Type identifies the referenced artefact class.

Examples:

```text
assertion
relationship
engram
collection
perspective
lens
governance-act
```

Type values shall always be represented using canonical lower-case identifiers.

---

## 2.4 Locator

Locator is optional.

Locator provides location information used to locate the referenced artefact.

Examples may include:

- Local lattice location
- Registry location
- Remote lattice location
- Mesh location

Locator does not define identity.

Locator may change without affecting the validity of the Reference.

---

# 3. Reference Behaviour

## 3.1 Stable Identity

References shall remain stable.

Changes to:

- Governance state
- Lifecycle state
- Visibility state
- Confidence state
- Storage location

shall not invalidate an existing Reference.

---

## 3.2 Historical Correctness

References preserve historical correctness.

Example:

An Engram created using:

```text
Perspective V1
```

continues to reference that Perspective after:

```text
Perspective V7
```

becomes available.

The meaning of the Engram remains historically correct.

---

## 3.3 Traversability Independence

Reference validity and reference traversability are separate concerns.

A Reference may remain valid when:

- The target is archived
- The target is retired
- The target is unavailable

---

# 4. Canonical Reference JSON Representation

## 4.1 Canonical Reference Schema

```json
{
  "id": "01KABC123XYZ456DEF789GHIJK",
  "type": "perspective",
  "locator": null
}
```

---

## 4.2 Required Fields

Required:

```json
{
  "id": "...",
  "type": "..."
}
```

---

## 4.3 Optional Fields

Optional:

```json
{
  "locator": null
}
```

Locator may contain implementation-specific location information.

---

## 4.4 Canonical Type Rules

All reference type identifiers:

- MUST be lower case
- MUST be stable
- MUST be serialisable
- MUST be language independent

Examples:

```json
{
  "type": "assertion"
}
```

```json
{
  "type": "engram"
}
```

```json
{
  "type": "perspective"
}
```

---

# 5. Canonical Record JSON Structure

## 5.1 Canonical Envelope

Payload is intentionally represented as a composable schema component.

```json
{
  "id": "01KABC123XYZ456DEF789GHIJK",
  "type": "assertion",
  "schemaVersion": 1,
  "recordVersion": 42,
  "lifecycleState": "active",
  "storageClass": "inline",
  "createdAt": "2026-11-17T10:00:00Z",
  "lastModifiedAt": "2026-11-17T11:00:00Z",
  "metadata": {},
  "payload": {}
}
```

---

## 5.2 Payload Composition

Payload contracts are defined by the artefact-specific model.

Examples:

```text
Assertion Model
Perspective Model
Collection Model
Engram Model
Governance Model
```

The payload schema is intentionally external to the Record Envelope contract.

---

# 6. Resolution Contract

## 6.1 Resolution Principle

Resolution attempts to locate and retrieve the artefact identified by a Reference.

Resolution does not modify the Reference.

---

## 6.2 Resolution Outcomes

Resolution shall produce one of the following states:

```text
Resolved
ResolvedArchived
ResolvedRetired
Unavailable
AccessDenied
Broken
```

---

## 6.3 Resolved

Definition:

The target artefact was located and is currently active.

Traversal permitted.

Payload retrieval permitted.

---

## 6.4 ResolvedArchived

Definition:

The target artefact was located and is archived.

Reference remains valid.

Traversal permitted subject to policy.

Historical retrieval permitted.

---

## 6.5 ResolvedRetired

Definition:

The target artefact was located and is retired.

Reference remains valid.

Traversal permitted subject to policy.

Historical retrieval permitted.

---

## 6.6 Unavailable

Definition:

The target artefact may exist, but is currently unreachable.

Examples:

- Network outage
- Mesh partition
- Archive delay
- Temporary backend failure

Existence cannot be disproven.

Reference remains valid.

---

## 6.7 AccessDenied

Definition:

The target artefact was identified but access is prohibited.

Reference remains valid.

The target may continue to exist.

---

## 6.8 Broken

Definition:

The target artefact cannot be resolved.

Examples:

- Identifier corruption
- Unrecoverable deletion
- Invalid locator

Broken indicates resolution failure.

Broken shall not be used as evidence that the artefact never existed.

---

# 7. Resolution And Decay

## 7.1 Decay Principle

Resolution state contributes to decay evaluation.

Resolution state does not modify artefact authority.

---

## 7.2 Resolved

```text
Decay Impact:
None
```

Reference remains healthy.

---

## 7.3 ResolvedArchived

```text
Decay Impact:
Archive Awareness
```

Reference remains healthy.

Implementations may reduce traversal frequency.

---

## 7.4 ResolvedRetired

```text
Decay Impact:
Historical Awareness
```

Reference remains healthy.

Implementations may downgrade retrieval priority.

---

## 7.5 Unavailable

```text
Decay Impact:
Transient Decay
```

Implementations should treat this as temporary.

Unavailability alone must not cause reference retirement.

---

## 7.6 AccessDenied

```text
Decay Impact:
Protected
```

No decay action required.

Access restrictions do not imply degradation.

---

## 7.7 Broken

```text
Decay Impact:
Candidate For Decay
```

Broken references may enter review workflows.

Implementations may:

- Flag
- Challenge
- Review
- Reconcile

before further action.

---

# 8. Reference Lifecycle

## 8.1 Lifecycle Principle

References have independent lifecycles.

Target lifecycle changes do not automatically retire References.

---

## 8.2 Historical Preservation

Historical References must be preserved.

Historical artefacts must remain capable of referring to historical dependencies.

This supports:

- Governance
- Audit
- Replay
- Reconstruction
- Understanding Provenance

---

## 8.3 Engram Preservation Rule

Engrams preserve References to the artefacts that contributed to the Understanding Event.

Subsequent evolution of those artefacts does not alter the historical correctness of the Engram.

---

# 9. Explicit Non-Goals

This contract does not define:

- Discovery Expressions
- Candidate Selection
- Fuzzy Matching
- Retrieval Strategies
- Mesh Routing
- Federation Protocols
- Locator Formats
- Resolver Implementations

These concerns belong to future implementation contracts.

---

# Current Position Summary

```text
Reference
        =
Identity
+
Type
+
Optional Locator

Identity
        ≠
Locator

Reference
        ≠
Discovery

Validity
        ≠
Traversability

Availability
        ≠
Existence

Archived
        ≠
Broken

Retired
        ≠
Broken

References
        Preserve History

Resolution States
        Influence Decay
        Do Not Define Authority
```

## IA-02 Findings

### IA-02.1

A Reference is an identity-carrying artefact.

### IA-02.2

Identity, Locator and Discovery Expression are separate concepts.

### IA-02.3

Reference validity is independent of target lifecycle state.

### IA-02.4

Reference availability is independent of artefact existence.

### IA-02.5

References preserve historical correctness and support replay, audit and reconstruction.

### IA-02.6

Resolution outcomes influence decay evaluation but do not alter artefact authority.

### IA-02.7

The canonical serialised form of a Reference consists of Id, Type and optional Locator.
