# ECOS-F Tranche A
# WP-02 Execution Directive
# Contract Strategy

> **Transcription note.** Recorded verbatim from Authority direction supplied in
> session on 2026-11-18. No wording altered. Directive text follows.

---

## Status

Authorised Work Package

## Authority Basis

Authorised by:

```text
TA-01 D-6

WP-02
Contract Strategy
```

within:

```text
ECOS-F

Tranche A

Implementation Delivery
```

---

# Purpose

Determine the authoritative implementation strategy for:

```text
ADR-0140
Canonical Lattice Object Schema
```

within the Lattice implementation.

The purpose of this work package is to establish:

```text
Contract Authority

Contract Representation

Contract Lifecycle

Contract Generation

Contract Validation

Contract Versioning
```

prior to implementation of any record type.

---

# Background

The architecture corpus establishes:

```text
Contracts Are Authoritative

Implementation Is Derived
```

and the Technology Selection Analysis Report identified:

```text
TS-F-08

Contracts Are Authoritative Artefacts
```

as a core implementation finding.

Before generated types, persistence providers or record implementations can
proceed, the programme requires an agreed contract strategy.

---

# Scope

## Included

### Contract Authority

Determine:

```text
Authoritative Source Of Truth
```

for Lattice contracts.

---

### Contract Representation

Evaluate:

```text
JSON Schema

YAML Schema

Go Structures

Hybrid Approaches
```

---

### Contract Generation

Evaluate:

```text
Type Generation

Validation Generation

Documentation Generation

Fixture Generation
```

---

### Contract Lifecycle

Evaluate:

```text
Authoring

Publication

Versioning

Evolution

Deprecation
```

---

### Provider Compatibility

Verify suitability for:

```text
Filesystem Provider

SQLite Provider

PostgreSQL Provider
```

without contract divergence.

---

## Excluded

This work package SHALL NOT:

```text
Create Providers

Create Persistence Logic

Create Discovery Logic

Create Understanding Logic

Create Federation Logic

Create Governance Runtime
```

---

# Objectives

## O-1

Determine authoritative contract format.

---

## O-2

Determine generation strategy.

---

## O-3

Determine validation strategy.

---

## O-4

Determine versioning strategy.

---

## O-5

Determine fixture strategy.

---

## O-6

Determine compatibility with:

```text
Filesystem

SQLite

PostgreSQL
```

providers.

---

## O-7

Produce implementation recommendation for:

```text
WP-03

WP-04
```

---

# Required Analysis

## A-1 Contract Authority Analysis

Determine whether contracts should be authored as:

```text
JSON Schema

YAML Schema

Go Types

Other
```

and recommend a single authoritative form.

---

## A-2 Generation Analysis

Determine whether generated artefacts should include:

```text
Go Types

Validators

Documentation

Test Fixtures
```

and identify generation approach.

---

## A-3 Validation Analysis

Determine how:

```text
Contract Conformance

Schema Validation

Version Compatibility
```

shall be enforced.

---

## A-4 Versioning Analysis

Determine:

```text
Version Model

Compatibility Model

Migration Expectations
```

for contract evolution.

---

## A-5 Provider Analysis

Confirm that all planned persistence providers can consume the same contract
definitions.

---

## A-6 Testing Analysis

Determine how contracts participate in:

```text
Contract Tests

Integration Tests

Dark Tests

Golden Tests
```

---

# Deliverables

## D-1

Contract Strategy Analysis Report

---

## D-2

Recommended Authoritative Contract Format

---

## D-3

Recommended Generation Strategy

---

## D-4

Recommended Validation Strategy

---

## D-5

Recommended Versioning Strategy

---

## D-6

Recommended Fixture Strategy

---

## D-7

WP-03 Readiness Assessment

---

# Acceptance Criteria

## WP-02-AC1

A single recommended authoritative contract representation shall be
identified.

---

## WP-02-AC2

The recommendation shall explain why alternative representations were not
selected.

---

## WP-02-AC3

A contract generation strategy shall be defined.

---

## WP-02-AC4

A validation strategy shall be defined.

---

## WP-02-AC5

A versioning strategy shall be defined.

---

## WP-02-AC6

The strategy shall support:

```text
Filesystem

SQLite

PostgreSQL
```

without requiring different contract definitions.

---

## WP-02-AC7

The strategy shall support:

```text
Contract Tests

Integration Tests

Dark Tests

Golden Tests
```

as identified in the Technology Selection Analysis Report.

---

## WP-02-AC8

The strategy shall align with:

```text
ADR-0140

TA-01

Technology Selection Analysis
```

without requiring architectural amendment.

---

## WP-02-AC9

No implementation code shall be required to justify the recommendation.

Analysis and design only.

---

## WP-02-AC10

WP-03 readiness shall be explicitly assessed.

---

# Success Criteria

## SC-1

A clear contract-authority model exists.

---

## SC-2

A clear generation model exists.

---

## SC-3

A clear validation model exists.

---

## SC-4

A clear versioning model exists.

---

## SC-5

WP-03 may proceed without revisiting contract-authority decisions.

---

# Completion Criteria

WP-02 shall be considered complete when:

```text
Authoritative Contract Format
Determined

Generation Strategy
Determined

Validation Strategy
Determined

Versioning Strategy
Determined

Provider Compatibility
Confirmed

WP-03 Readiness
Confirmed
```

and a recommendation package exists sufficient to begin:

```text
WP-03
Go Module Initialisation

and

WP-04
ADR-0140 Contract Foundation
```

without additional contract-strategy analysis.

## End Of Work Package Directive
