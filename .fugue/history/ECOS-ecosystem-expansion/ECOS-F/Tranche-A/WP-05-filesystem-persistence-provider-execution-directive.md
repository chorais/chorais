# ECOS-F Tranche A
# WP-05 Execution Directive
# Filesystem Persistence Provider

## Status

Authorised Work Package

## Authority Basis

Authorised by:

```text
TA-01 D-6

WP-05
Filesystem Persistence Provider
```

and commenced under:

```text
TA-04 D-5
WP-05 Commencement
```

following successful completion of:

```text
WP-01 Repository Bootstrap

WP-02 Contract Strategy

WP-03 Go Module Initialisation

WP-04 ADR-0140 Contract Foundation
```

---

# Purpose

Implement the first operational persistence provider for Lattice.

WP-05 shall prove that the generated contract foundation produced by WP-04 can be:

```text
Persisted

Retrieved

Validated

Recovered
```

without contract reinterpretation and without provider-specific contract variants.

---

# Background

WP-04 established:

```text
ADR-0140

↓

Canonical Contract Register

↓

Generated Types

↓

Generated Validators

↓

Generated Fixtures
```

WP-05 is the first work package that shall consume these artefacts operationally.

The purpose of WP-05 is not storage optimisation.

The purpose of WP-05 is proof of:

```text
Contract

↓

Persistence

↓

Retrieval

↓

Validation
```

using a Filesystem Provider.

---

# Scope

## Included

### Filesystem Storage Provider

Implementation of:

```text
Filesystem Persistence
```

for generated contract artefacts.

---

### Assertion Persistence

Support for:

```text
FA-ASSERTION
```

using generated types.

---

### Envelope Handling

Support for:

```text
Revision

Type

Object
```

contract envelopes defined by WP-04.

---

### Persistence Validation

Validation before admission.

Validation after retrieval.

---

### Error Classification

Implementation of:

```text
ET-1
Structural Non-Conformance

ET-2
Degradation
```

handling consistent with WP-02 and ACA-10.

---

### Filesystem Layout

Implementation of a provider-specific storage structure.

---

## Excluded

WP-05 SHALL NOT implement:

```text
SQLite Provider

PostgreSQL Provider

Discovery

Understanding

Collections

Relationships

Mesh

Federation

Governance Runtime

Lifecycle Automation
```

---

# Objectives

## O-1

Implement Filesystem Provider.

---

## O-2

Persist generated Assertion records.

---

## O-3

Retrieve persisted Assertion records.

---

## O-4

Validate contract integrity on load.

---

## O-5

Establish provider capability pattern.

---

## O-6

Provide complete input path for:

```text
WP-06
Assertion Persistence
```

and:

```text
WP-08
First End-To-End Path
```

---

# Required Activities

## A-1 Provider Interface

Create provider implementation consistent with:

```text
IA-01
```

principles.

---

## A-2 Filesystem Layout

Define storage layout for:

```text
Assertions

Metadata

Provider Data
```

---

## A-3 Admission Validation

Implement:

```text
Generated Validator

↓

Admission Decision
```

before persistence.

---

## A-4 Persistence

Persist valid records.

Reject invalid records.

---

## A-5 Retrieval

Retrieve records through provider APIs.

---

## A-6 Retrieval Validation

Validate loaded records.

---

## A-7 Envelope Support

Support WP-04 document envelopes.

---

## A-8 Error Mapping

Implement:

```text
ET-1 Fail Closed

ET-2 Explicit Degradation
```

handling.

---

## A-9 Positive Fixture Execution

Verify persistence and retrieval using generated positive fixtures.

---

## A-10 Negative Fixture Execution

Verify rejection behaviour using generated negative fixtures.

---

## A-11 Provider Documentation

Document:

```text
Filesystem Layout

Provider Behaviour

Validation Model

Known Limitations
```

---

# Deliverables

## D-1

Filesystem Provider Implementation

---

## D-2

Filesystem Layout Specification

---

## D-3

Persistence API

---

## D-4

Retrieval API

---

## D-5

Validation Integration

---

## D-6

Error Mapping Implementation

---

## D-7

Positive Fixture Execution Results

---

## D-8

Negative Fixture Execution Results

---

## D-9

Provider Behaviour Documentation

---

## D-10

WP-06 Handoff Package

---

# Acceptance Criteria

## WP-05-AC1

A Filesystem Provider exists.

---

## WP-05-AC2

The provider consumes generated contract artefacts without modification.

---

## WP-05-AC3

Valid Assertion records can be persisted.

---

## WP-05-AC4

Persisted Assertion records can be retrieved.

---

## WP-05-AC5

Retrieved records validate successfully.

---

## WP-05-AC6

Invalid Assertion records are rejected.

---

## WP-05-AC7

No negative fixture can be admitted successfully.

---

## WP-05-AC8

All positive fixtures are admitted successfully.

---

## WP-05-AC9

Provider behaviour complies with:

```text
ET-1
Fail Closed
```

requirements.

---

## WP-05-AC10

No ET-2 degradation path is returned as a success-shaped result.

---

## WP-05-AC11

Unknown fields are rejected.

---

## WP-05-AC12

Enumeration violations are rejected.

---

## WP-05-AC13

Reference-typing violations are rejected.

---

## WP-05-AC14

YAML-profile violations are rejected.

---

## WP-05-AC15

Repository builds successfully.

---

## WP-05-AC16

Repository vetting succeeds.

---

## WP-05-AC17

Repository tests succeed.

---

## WP-05-AC18

WP-04 generated artefacts remain unchanged.

---

## WP-05-AC19

No provider-specific contract variant is introduced.

---

## WP-05-AC20

WP-06 may proceed without revisiting persistence-provider decisions.

---

# Success Criteria

## SC-1

Filesystem storage functions correctly.

---

## SC-2

Contract validation gates admission.

---

## SC-3

Persistence is contract-driven.

---

## SC-4

Provider behaviour is deterministic.

---

## SC-5

Generated fixtures execute successfully against the provider.

---

## SC-6

The provider proves the viability of:

```text
Contract

↓

Persistence

↓

Retrieval

↓

Validation
```

for Lattice.

---

# Deliverables Checklist

| Deliverable | Required |
|------------|----------|
| Filesystem Provider | ☐ |
| Filesystem Layout Spec | ☐ |
| Persistence API | ☐ |
| Retrieval API | ☐ |
| Validation Integration | ☐ |
| ET-1 / ET-2 Implementation | ☐ |
| Positive Fixture Results | ☐ |
| Negative Fixture Results | ☐ |
| Provider Documentation | ☐ |
| Build Verification | ☐ |
| Vet Verification | ☐ |
| Test Verification | ☐ |
| WP-06 Handoff Package | ☐ |

---

# Completion Criteria

WP-05 shall be considered complete when:

```text
Filesystem Provider Exists

Assertions Can Be Persisted

Assertions Can Be Retrieved

Positive Fixtures Pass

Negative Fixtures Fail

Build Passes

Vet Passes

Tests Pass
```

and the following statement is true:

```text
A generated Assertion may be
validated, persisted, retrieved,
revalidated and returned without
loss of contract integrity.
```

---

# Expected Outcome

Successful completion of WP-05 shall establish the first operational storage provider within Lattice and prove the first persistence path built from:

```text
ADR-0140

↓

Canonical Contract Register

↓

Generated Types

↓

Filesystem Provider

↓

Persistence

↓

Retrieval

↓

Validation
```

providing the operational foundation for WP-06 and the first end-to-end milestone.

## End Of Work Package Directive
