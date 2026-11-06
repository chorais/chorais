# Shared Understanding
## Provider Family Model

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
Classification

Not:
Architecture Ratification

Not:
ADR
```

---

# Purpose

This document establishes a common understanding of:

```text
Provider Families
```

within the ECOS ecosystem.

It exists to support:

```text
Provider Expansion

Capability Discovery

Trait Discovery

Provider Implementation

Engine Specialisation
```

without requiring architectural changes to the accepted ECOS platform.

This document does not:

```text
Ratify Architecture

Amend ADR-0101…0106

Define Final Provider Contracts

Define Governance Policy
```

Those remain governed by their existing authorities.

---

# Relationship To ECOS-CORE

ECOS-CORE established:

```text
Identity

Capabilities

Traits

Resources

Resolution

Trust

Governance

Queries
```

for admissible registry objects.

Provider families consume that platform.

Provider families do not redefine it.

---

# Definition

A provider family is:

```text
A class of registry object
which supplies a specific type
of operational capability
to the wider system.
```

Examples:

```text
AI inference

Memory

Database access

Tool execution

MCP integration
```

A provider family is not:

```text
An implementation

A product

An engine

A transport
```

---

# Provider Families

The following provider families are recognised for ecosystem expansion.

---

## AI

Purpose:

```text
Inference

Generation

Embeddings

Reasoning

Modality Processing
```

Examples:

```text
Ollama

llama.cpp

vLLM

OpenAI-Compatible

Exo

Unsloth
```

Classification of individual implementations remains subject to discovery.

---

### Candidate AI Capabilities

Examples only:

```text
generate

chat

reason

embed

vision

tool-calling

streaming
```

Final capability definitions remain implementation-discovery concerns.

---

### Candidate AI Traits

Examples only:

```text
local

remote

distributed

streaming

fine-tunable

openai-compatible
```

---

# Memory

Purpose:

```text
State Retention

Persistence

Replay Support

Context Storage
```

Memory providers are expected to participate in:

```text
Read

Write

Append

Exists

Delete

List
```

or a justified subset.

---

### Candidate Memory Traits

Persistence:

```text
ephemeral

restart-persistent

durable
```

Visibility:

```text
local

shared

mesh-available
```

Replay posture:

```text
reconstructable

requires-persistence
```

Scope:

```text
invocation

session

persona

workflow

system
```

---

# Databases

Purpose:

```text
Structured Storage

Query

Transaction Processing
```

Examples:

```text
SQLite

PostgreSQL

MySQL

Future Structured Stores
```

Database providers remain distinct from Memory providers.

Databases are storage systems.

Memory is a behavioural concept.

One implementation may satisfy both families.

The families remain separate.

---

# Tools

Purpose:

```text
Execution Surfaces
```

Examples:

```text
Shell Execution

Filesystem Operations

Python Execution

Future Local Capabilities
```

Tool providers expose actions.

They do not supply cognition.

---

# MCP

Purpose:

```text
Model Context Protocol
```

Examples:

```text
MCP Clients

MCP Servers

MCP Gateway Integrations
```

MCP providers expose MCP capability through the accepted platform.

---

# Non-Provider Families

The following remain recognised object families but are not provider families.

---

## Personas

Purpose:

```text
Cognitive Behaviour

Prompt Behaviour

Interaction Behaviour
```

Examples:

```text
Standard Library Personas

Workspace Personas
```

Personas consume providers.

Personas are not providers.

---

## Clusters

Purpose:

```text
Multi-Persona Coordination

Consensus

Exploration

Mediation

Synthesis
```

Examples:

```text
arbiter

divergent_explorer

mediator

outcome_reviewer

synthesiser
```

Clusters consume providers.

Clusters are not providers.

---

# Standard Library Topology

The current working model for provider-family distribution is:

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

This topology is a discovery baseline.

Directory placement alone does not determine capability,
identity or admissibility.

Directory placement may participate in governance,
trust, provenance and integrity posture.

For example:

- INTERNAL
- STANDARD_LIBRARY
- WORKSPACE
- PLUGIN

may be subject to differing governance requirements
while remaining architecturally compatible registry
objects.

Those remain governed by registry-object metadata and governance rules.

---

# Engines And Provider Families

Provider families are not engines.

Examples:

```text
AI Provider Family
```

is distinct from:

```text
AI Provider Engine
```

Likewise:

```text
Memory Provider Family
```

is distinct from:

```text
Memory Provider Engine
```

The provider family defines:

```text
What kinds of objects exist.
```

The engine defines:

```text
How those objects are discovered,
filtered,
selected,
evaluated,
and admitted.
```

Provider execution remains the responsibility of the selected provider.

---

### Engine Boundary Compliance

Engines should make reasonable effort to remain compliant with the
Engine Boundary Architecture and Protocol (EBA-P) defined by ADR-0093.

Provider-family expansion is expected to specialise existing engine
responsibilities rather than replace them.

Where an engine cannot satisfy EBA-P requirements, or where EBA-P is
determined to be insufficient for a provider family under evaluation,
the limitation shall be recorded explicitly.

Such findings should be surfaced during:

- Discovery
- Design
- Implementation
- Validation

and routed as programme evidence for future architectural review.

Provider-family expansion shall not silently redefine EBA-P behaviour.

Architectural deficiencies discovered through implementation are inputs
to future architectural consideration rather than implicit authority to
amend the architecture.

---

# Discovery Position

The following questions remain open and are expected ECOS-E discovery topics.

---

## AI

```text
What metadata is required?

What capabilities are mandatory?

What traits are mandatory?

What protocol contract is required?
```

---

## Memory

```text
What operations are mandatory?

What persistence semantics exist?

What replay semantics exist?

What scope model is required?
```

---

## Databases

```text
What constitutes a database provider?

How does it differ from memory?

How should structured query capability be represented?
```

---

## Tools

```text
How should executable actions
be represented as provider objects?
```

---

## MCP

```text
What MCP abstractions belong in
the provider object model?
```

---

# Relationship To Future Tranches

Expected primary ownership:

```text
ECOS-E
    AI
    Memory

ECOS-F
    Knowledge
    Content

ECOS-G
    Data
    Flow

ECOS-H
    Identity
    Trust

ECOS-I
    Architectural Reassessment
    Based On Evidence
```

This document establishes classification terminology only.

It does not mandate implementation sequencing.

---

# Success Condition

This document is successful if future tranches can answer:

```text
What type of provider is this?
```

before answering:

```text
How is this provider implemented?
```

The classification model must precede implementation.

Provider families are intended to be stable.

Implementations are expected to evolve.
```
