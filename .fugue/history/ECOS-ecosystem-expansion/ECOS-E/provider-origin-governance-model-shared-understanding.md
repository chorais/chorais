# Shared Understanding
## Provider Origin & Governance Model

```text
Status:
Shared Understanding

Programme:
ECOS

Intended Consumers:
ECOS-E
ECOS-F
ECOS-G
ECOS-H
ECOS-I

Authority:
Programme Shared Understanding

Purpose:
Origin Classification
Governance Classification
Trust Classification

Not:
Security Policy

Not:
Architecture Ratification

Not:
ADR
```

---

# Purpose

This document establishes a shared understanding of:

```text
Provider Origins

Trust Positions

Governance Postures

Integrity Expectations
```

within the ECOS ecosystem.

The objective is to ensure that:

```text
Identity

Capabilities

Traits

Admission

Resolution

Provenance
```

remain architecturally consistent while allowing different governance treatments for different origins.

---

# Relationship To Provider Families

Provider origin and provider family are different concepts.

Provider family answers:

```text
What does this provider do?
```

Examples:

```text
AI

Memory

Database

Tool

MCP
```

Provider origin answers:

```text
Where did this provider come from?
```

Examples:

```text
INTERNAL

STANDARD_LIBRARY

WORKSPACE

PLUGIN
```

A provider always belongs to both:

```text
One Family

and

One Origin
```

---

# Fundamental Principle

Provider origin affects:

```text
Trust

Integrity

Governance

Audit

Operational Expectations
```

Provider origin does not inherently affect:

```text
Identity

Manifest Structure

Admission Model

Registry Presence

Resolution Model

Provider Contract Shape
```

---

# Origin Classes

The following origins are recognised.

---

# INTERNAL

Definition:

```text
A provider implemented directly
inside the Chorais codebase.
```

Examples:

```text
Runtime-owned internal objects

Framework-owned internal objects

Implementation-owned adapters
```

Expected ownership:

```text
Project-owned
```

Expected provenance:

```text
Repository provenance
```

Expected governance posture:

```text
Highest trust by default
```

Integrity posture:

```text
Source controlled

Repository governed

Subject to repository integrity controls
```

---

# STANDARD_LIBRARY

Definition:

```text
A provider distributed as part
of the Chorais standard library.
```

Location:

```text
standard_library/
```

Examples:

```text
standard_library/ai/ollama

standard_library/memory/ephemeral

standard_library/tools/*
```

Expected provenance:

```text
Distribution provenance
```

Expected governance posture:

```text
Trusted Distribution
```

Integrity posture:

```text
Integrity verification expected

Tamper detection encouraged

Production enforcement may be required
by governance policy
```

The exact enforcement model remains a governance concern.

---

# WORKSPACE

Definition:

```text
A provider created or maintained inside a local workspace, development area, sandbox, prototype area, or other work-in-progress location.

Considered to have a high degree of mutability and frequent edit-run-debug cycles.

Primarily intended for developers working with Chorais and Chord.
```

Expected characteristics:

```text
Rapid Iteration
Frequent Modification
Incomplete Implementations
Experimental Capability Sets
Debug Instrumentation
```

Expected provenance:

```text
Workspace provenance
Developer provenance
Optional workspace identity provenance
```

Expected governance posture:

```text
Developer controlled
```

Integrity posture:

```text
Validation desirable
Tamper detection optional
Modification expected
```

The WORKSPACE origin should not be treated as suspicious.

It should be treated as intentionally mutable.


```

Workspace-origin objects may optionally inherit provenance from a local Chorais developer identity.

A developer identity is conceptually similar to a local SSH identity:

    ~/.chorais/

and may be used to establish:

    Creator Identity
    Development Ownership
    Signing Identity
    Workspace Provenance

This provenance supplements a provider's identity.

It does not replace a provider's identity.

It does not alter provider resolution, admission or architectural participation.

Examples:

```text
Repository-local providers
Organisation-local providers
Development providers
```

Expected provenance:

```text
Workspace provenance

```

Expected governance posture:

```text
User controlled
```

Integrity posture:

```text
Environment-specific

Trust determined by the operator
```

Workspace provenance does not imply reduced functionality.

It implies different trust assumptions.

---

# PLUGIN

Definition:

```text
A provider introduced through
an external plugin mechanism.
```

Examples:

```text
Third-party providers

Vendor providers

Community providers
```

Expected provenance:

```text
External provenance
```

Expected governance posture:

```text
Explicitly evaluated
```

Integrity posture:

```text
Origin validation desirable

Trust not assumed
```

The exact governance policy remains implementation-dependent.

---

# Architectural Consistency Rule

All provider origins shall strive to remain architecturally compatible.

A provider should retain:

```text
Identity

Manifest

Capabilities

Traits

Protocol Contract

Admission

Registry Presence

Resolution Participation

Provenance
```

regardless of origin.

Origin changes governance posture.

Origin does not create a second provider architecture.

---

# Governance Distinction Rule

Provider origins may participate in different:

```text
Trust Rules

Integrity Rules

Audit Rules

Approval Rules

Execution Rules
```

Examples:

```text
INTERNAL

STANDARD_LIBRARY

WORKSPACE

PLUGIN
```

may be governed differently even when they expose identical capabilities.

This distinction is expected.

---

# Standard Library Trust Position

The standard library occupies a unique position.

It is:

```text
Part of the distributed product

Expected by users

Expected by administrators

Expected by governance
```

As such:

```text
Trust assertions attached to
standard_library providers
should be demonstrable.
```

Standard-library providers should not rely solely upon:

```text
Assumed trust
```

where:

```text
Demonstrated trust
```

is achievable.

---

# Integrity Validation

The ecosystem recognises the value of:

```text
Integrity Verification

Anti-Tamper Detection

Origin Validation
```

particularly for:

```text
INTERNAL

STANDARD_LIBRARY
```

origins.

The exact enforcement posture remains outside the scope of this document.

Examples of possible governance outcomes:

```text
Development:
Optional Verification

Production:
Mandatory Verification
```

or:

```text
Development:
Warning

Production:
Refusal
```

These remain governance decisions.

---

# Standard Library Layout

The current working standard-library topology is:

```text
standard_library
├── personas
├── clusters
├── ai
├── memory
├── databases
├── tools
└── mcp
```

Provider origin is derived in part from location.

Provider behaviour is not.

A provider inside:

```text
standard_library/ai
```

remains an AI provider.

The directory location informs governance posture.

It does not redefine the provider family.

---

# Relationship To EBA-P

Provider origins do not alter Engine Boundary Architecture and Protocol responsibilities.

Engines should continue to operate through:

```text
Discovery

Filtering

Admissibility

Selection

Governance

Resolution
```

while providers continue to own:

```text
Execution

Protocol Compliance

Operational Behaviour
```

Origin metadata may influence engine decisions.

Origin metadata should not redefine engine responsibilities.

---

# Discovery Position

The following questions remain open.

---

## Governance

```text
What integrity guarantees are required?

What anti-tamper controls are required?

What constitutes acceptable verification?
```

---

## Operations

```text
Should development and production
operate under different postures?

When should execution be refused?

When should warnings be sufficient?
```

---

## Provenance

```text
What provenance assertions are required?

How are distributed providers attested?

How are updates validated?

How should workspace developer identities be represented?

Should workspace-origin objects support signing?

What provenance should be inherited from a developer identity?

How should workspace provenance participate in governance and audit?
```

---

# Success Condition

This document is successful if future tranches can answer:

```text
Where did this provider come from?
```

before answering:

```text
How much should this provider
be trusted?
```

Provider origin and provider trust are related concepts.

They are not the same concept.

This document defines provider origin.

Governance determines trust.
```
