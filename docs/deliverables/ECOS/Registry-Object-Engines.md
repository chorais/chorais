# Registry Object Engine Pattern (ROE-P)

## Pre-ADR Design Note

### Derived from ADR-0093: Engine Boundary Architecture and Protocol (EBA-P)

---

## Status

This design note captures an architectural observation discovered during post-M.4 EBA-P analysis.

It is not an ADR.

It does not authorise implementation.

It exists to preserve architectural intent and prevent future drift prior to a formal ECOS architecture tranche.

---

# Problem Statement

ADR-0093 establishes:

```text
Host owns authority.

Boundary owns translation.

Engine owns capability.
```

A natural interpretation of this model is that every registry object category should become its own specialised engine.

Examples:

```text
Tool Engine

Memory Engine

Provider Engine

Capability Engine

Plugin Engine
```

This creates two risks:

```text
Engine proliferation

Duplicate lifecycle implementation
```

Each engine would independently implement:

```text
Governance

Admission

Validation

Lifecycle

Result handling

Telemetry

Error handling

Schema handling
```

despite those concerns being nearly identical across many registry-governed capabilities.

This suggests a reusable execution pattern is required.

---

# Architectural Observation

The Cognition Engine is a specialised capability engine.

Most future registry categories are not.

Examples:

```text
Tool

Provider

Plugin

Capability
```

all share broadly identical lifecycle concerns.

This suggests a common engine abstraction sitting beneath future ECOS capability execution.

---

# Registry Object Engine Pattern (ROE-P)

The Registry Object Engine Pattern proposes:

```text
RuntimeEngine<T>

        ↓

RegistryObjectEngine<T>

        ↓

ToolEngine

ProviderEngine

PluginEngine

CapabilityEngine
```

where:

```text
RuntimeEngine<T>
```

implements common EBA-P lifecycle concerns:

```text
Admission

Governance

Validation

Activation

Execution Authority

Result Interpretation

Telemetry

Error Handling
```

Specialised implementations provide only the capability-specific behaviour.

---

# Authority Separation

A critical distinction:

```text
Execution Authority

≠

Execution Implementation
```

---

## Tool Execution Example

Incorrect interpretation:

```text
ToolEngine executes tools.
```

Preferred interpretation:

```text
ToolEngine owns tool execution authority.

The tool owns tool execution.
```

The ToolEngine determines:

```text
Can execution occur?

Is execution authorised?

Does governance permit activation?

Are inputs valid?

Are outputs valid?
```

The tool itself performs:

```text
Execution.
```

---

# Tool Lifecycle

Requested capability:

```text
abc@latest
```

Processing model:

```text
Chorais

    ↓

RegistryHub

    discovery

    precedence

    permissions

    governance

    lifecycle

    admission

    ↓

Tool Artefact

    ↓

ToolEngine

    admission

    governance

    activation

    execution authority

    ↓

Tool Implementation

    execution

    ↓

Result

    ↓

ToolEngine

    interpretation

    validation

    output normalisation

    ↓

Chorais
```

---

# Ownership Boundaries

## Chorais

Chorais owns:

```text
Resource Discovery

Resource Retrieval

Resource Governance

Resource Admission

Resource Provenance

Resource Lifecycle

Resource Routing
```

Chorais answers:

```text
What exists?

Where does it exist?

Which version wins?

May it be used?

What does the reference mean?

Who may access it?
```

---

## RegistryHub

RegistryHub operates as the authoritative resource authority within Chorais.

Registry ownership includes:

```text
Local Registry

Distributed Registry

Reference Ownership

Entity Lookup and Discovery

Entity Precedence

Capability Registry

Capability Discovery

Capability Admission
```

RegistryHub answers:

```text
What does this reference mean?

What resource should be returned?

Which candidate wins?

Is the resource admissible?
```

RegistryHub does not execute capability.

---

## Registry Object Engine

Registry Object Engines answer:

```text
Can this resource be activated?

Does it satisfy runtime governance?

Can execution proceed?

Did execution succeed?

How should outputs be interpreted?
```

Registry Object Engines do not answer:

```text
What exists?

Which registry is authoritative?

Which version should win?

How should discovery occur?

Whether capability should be admitted
to the system.
```

Those remain Host concerns.

---

# Registry versus Resolution

A key distinction.

## Registry

Registry provides:

```text
Reference Interpretation
```

Example:

```text
tool://abc@latest
```

Registry determines:

```text
Which tool.

Which source.

Which version.

Which precedence chain.
```

Registry answers:

```text
What does this reference mean?
```

---

## Resolution

Resolution provides:

```text
Capability Activation
```

Resolution determines:

```text
How the resolved artefact becomes
executable capability.
```

Resolution answers:

```text
How do I activate it?
```

---

# Resource Pattern Generalisation

The same model applies beyond tools.

---

## Memory

Chorais:

```text
Discovery

Retrieval

Persistence

Governance

Admission

Location
```

Engine:

```text
Acceptance

Activation

Interpretation
```

Memory persistence remains Host-owned.

---

## Providers

Chorais:

```text
Discovery

Selection

Governance

Admission
```

Engine:

```text
Provider activation

Request processing

Output interpretation
```

---

## Plugins

Chorais:

```text
Discovery

Installation

Admission

Governance
```

Engine:

```text
Activation

Execution Authority

Result Interpretation
```

---

# Capability Objects versus Authority Objects

An emerging architectural distinction.

## Authority Objects

Owned by Chorais.

Examples:

```text
Identity

Governance

Registry

Persistence

Replay

Admission
```

These determine:

```text
Whether capability may occur.
```

---

## Capability Objects

Activated by Engines.

Examples:

```text
Tools

Providers

Plugins

Reasoning Systems

Capabilities
```

These determine:

```text
How capability occurs.
```

---

# Cognition as a Specialised Engine

The Cognition Engine remains a specialised implementation.

It owns:

```text
Reasoning

Prompt Construction

Behaviour

Epistemic Operations

Consensus

Arbitration

Cognitive Governance
```

Its complexity exceeds that of most registry object categories.

Therefore Cognition should not be regarded as the template for future engines.

Instead:

```text
EBA-P Runtime Engine

        ↓

Registry Object Engines

        ↓

Specialised Cognition Engine
```

is likely the cleaner architecture.

---

# Relationship to ADR-0093

This note does not modify ADR-0093.

ADR-0093 defines:

```text
Host

Boundary

Engine
```

ROE-P proposes a possible internal implementation pattern for capability-bearing registry objects operating within the EBA-P architecture.

Therefore:

```text
ADR-0093
    is a dependency of ROE-P

ROE-P
    is not a dependency of ADR-0093
```

---

# Future ADR Candidate

Potential future ADR:

```text
Registry Object Engine Architecture

(ROEA)

or

Registry Object Engine Pattern

(ROE-P)
```

to be considered during future ECOS capability execution and activation architecture work.

---

# Key Principles

## Principle 1

```text
Host owns resource authority.
```

Includes:

```text
Discovery

Retrieval

Admission

Governance

Precedence

Lifecycle
```

---

## Principle 2

```text
Engine owns resource activation.
```

Includes:

```text
Acceptance

Governance

Activation

Execution Authority

Interpretation
```

---

## Principle 3

```text
Capability implementation remains
owned by the resource itself.
```

Examples:

```text
Tool executes Tool logic

Provider executes Provider logic

Plugin executes Plugin logic
```

---

## Principle 4

```text
Execution Authority ≠ Execution
Implementation.
```

Engines may authorise execution.

Resources perform execution.

---

## Principle 5

```text
Registry determines meaning.

Resolution determines activation.
```

Registry answers:

```text
What is this?
```

Resolution answers:

```text
How do I activate it?
```

---

# Architectural Outcome

ROE-P provides:

```text
Consistent Governance

Consistent Admission

Consistent Validation

Consistent Lifecycle

Consistent Result Handling
```

without requiring every registry category to implement a bespoke execution engine.

The result is:

```text
Fewer Engines

Cleaner Ownership

Stronger EBA-P Compliance

Reduced Architectural Drift
```

while preserving the specialised nature of Cognition as a true capability engine.
