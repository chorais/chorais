# Shared Understanding
## Core Provider Philosophy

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
Provider Design Principles

Not:
Architecture Ratification

Not:
Security Policy

Not:
ADR
```

---

# Purpose

This document establishes the philosophical and architectural principles governing:

```text
Core Providers

Workspace Providers

Plugin Providers
```

within the ECOS ecosystem.

Its purpose is to prevent the emergence of multiple competing provider models while allowing different governance and trust postures to exist.

The document answers:

```text
What makes a provider?

What makes a core provider different?

What is allowed to vary?

What must remain consistent?
```

---

# Fundamental Principle

A provider is defined by:

```text
Identity

Manifest

Capabilities

Traits

Protocol Contract

Provenance

Admission

Registry Presence

Resolution Participation
```

These elements constitute provider identity.

Provider origin does not alter provider identity.

Provider family does not alter provider identity.

Provider location does not alter provider identity.

---

# Primary Rule

```text
A core provider and a plugin provider
must remain architecturally compatible.
```

The distinction between:

```text
INTERNAL

STANDARD_LIBRARY

WORKSPACE

PLUGIN
```

is primarily a governance distinction.

It is not permission to create multiple provider architectures.

---

# Architectural Equality Principle

The system should strive to ensure that all providers participate through the same architectural lifecycle.

---

## Identity

All providers should possess:

```text
Identity

Origin

Version

Namespace
```

---

## Manifest

All providers should possess:

```text
Provider Manifest

Capability Declarations

Trait Declarations

Protocol Metadata
```

---

## Admission

All providers should participate in:

```text
Discovery

Admission

Validation

Registration
```

---

## Resolution

All providers should participate in:

```text
Selection

Governance

Resolution

Execution Preparation
```

---

## Provenance

All providers should expose:

```text
Producer

Origin

Version

Lineage
```

through the same provenance model.

---

# One Provider Model

The ecosystem should strive to avoid:

```text
Special Provider Paths

Hardcoded Provider Types

Provider Exceptions

Provider-Only Frameworks
```

for one origin but not another.

For example:

```text
standard_library/ai/ollama
```

should not require a fundamentally different lifecycle from:

```text
workspace/ai/my-provider
```

or:

```text
plugins/vendor/provider
```

The objective is:

```text
One Provider Model

Multiple Origins
```

not:

```text
Multiple Provider Models
```

---

# Distribution Is Not Architecture

The existence of a provider inside:

```text
standard_library/
```

does not automatically grant it a separate provider architecture.

The existence of a provider inside:

```text
workspace/
```

does not automatically reduce its capabilities.

The existence of a provider inside:

```text
plugins/
```

does not automatically require different contracts.

Provider architecture should remain consistent.

---

# Governance Is Allowed To Differ

Architectural compatibility does not imply governance equivalence.

Different origins may reasonably have different expectations regarding:

```text
Trust

Integrity

Approval

Audit

Tamper Resistance

Operational Permissions
```

For example:

```text
INTERNAL

STANDARD_LIBRARY

WORKSPACE

PLUGIN
```

may operate under different governance postures.

This is expected.

---

# Standard Library Providers

The standard library occupies a special role.

It represents functionality distributed with Chorais itself.

Examples:

```text
standard_library/ai

standard_library/memory

standard_library/tools

standard_library/mcp
```

Users and administrators are expected to place greater trust in these providers than arbitrary external providers.

As a consequence:

```text
Trust assumptions should be
demonstrable when possible.
```

---

# Integrity Principle

Core providers should not rely exclusively upon:

```text
Assumed Trust
```

where:

```text
Demonstrated Trust
```

is achievable.

The ecosystem recognises value in:

```text
Integrity Validation

Origin Validation

Anti-Tamper Detection

Distribution Verification
```

particularly for:

```text
INTERNAL

STANDARD_LIBRARY
```

origins.

The exact enforcement policy remains a governance concern.

---

# Workspace Principle

Workspace providers are intentionally mutable.

They exist to support:

```text
Development

Experimentation

Debugging

Iteration

Validation
```

The ecosystem should not assume workspace immutability.

High change frequency is an expected characteristic.

---

# Plugin Principle

Plugins should be capable of participating as first-class providers.

The plugin origin should not automatically imply:

```text
Reduced Capability

Reduced Functionality

Reduced Architectural Participation
```

Plugins may be governed differently.

They should not be architecturally diminished.

---

# Engine Compatibility Principle

Provider design should remain compatible with the Engine Boundary Architecture and Protocol (EBA-P) established by ADR-0093.

Provider-family expansion should preferentially specialise existing engine responsibilities rather than replace them.

---

## Engine Responsibilities

Engines remain responsible for:

```text
Discovery

Filtering

Capability Evaluation

Trait Evaluation

Admissibility

Governance

Selection

Resolution
```

---

## Provider Responsibilities

Providers remain responsible for:

```text
Protocol Compliance

Operational Behaviour

Execution

External Integration
```

---

## Discovery Rule

Where an engine:

```text
Cannot satisfy EBA-P

Cannot remain compliant

Requires architectural exception
```

the issue should be recorded explicitly.

Such findings should be surfaced during:

```text
Discovery

Design

Implementation

Validation
```

and routed as programme evidence.

Provider expansion must not silently redefine EBA-P.

---

# Future Provider Families

The following provider families are expected to inherit this philosophy:

```text
AI

Memory

Database

Tool

MCP
```

Additional provider families should default to this model unless deliberate authority directs otherwise.

---

# Anti-Pattern Guidance

The ecosystem should be cautious of introducing:

```text
Core-Only Features

Core-Only Admission

Core-Only Resolution

Core-Only Protocols

Core-Only Registry Objects
```

without explicit justification.

Such decisions should be treated as architecture concerns.

---

# Success Condition

This document is successful if future tranches can state:

```text
This provider is different
because of where it came from.
```

without having to state:

```text
This provider is different
because it follows different rules.
```

Origins may differ.

Governance may differ.

Trust may differ.

Provider architecture should strive to remain consistent.
```
