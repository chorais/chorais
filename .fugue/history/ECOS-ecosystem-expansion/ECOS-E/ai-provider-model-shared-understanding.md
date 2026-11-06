# Shared Understanding
## AI Provider Model

```text
Status:
Shared Understanding

Programme:
ECOS

Primary Consumer:
ECOS-E

Secondary Consumers:
ECOS-F
ECOS-G
ECOS-H
ECOS-I

Authority:
Programme Shared Understanding

Purpose:
AI Provider Classification

AI Provider Metadata

AI Provider Capability Discovery

AI Provider Engine Inputs

Not:
Architecture Ratification

Not:
ADR

Not:
Provider Implementation
```

---

# Purpose

This document establishes a shared understanding of:

```text
AI Providers
```

within the ECOS ecosystem.

Its purpose is to define:

```text
What an AI Provider is

What information an AI Provider
should expose

How AI Providers are expected
to participate in discovery,
admission and selection
```

This document intentionally avoids:

```text
Selecting specific providers

Defining final contracts

Mandating implementation details
```

Those are expected ECOS-E discovery activities.

---

# Definition

An AI Provider is a registry object family responsible for supplying:

```text
Artificial Intelligence

Inference

Generation

Reasoning

Embedding

Modal Processing
```

capability to the wider system.

An AI Provider is not:

```text
A Cognition Engine

A Persona

A Cluster

A Tool

A Memory System
```

---

# Relationship To The Cognition Engine

The Cognition Engine and AI Provider are distinct concerns.

The Cognition Engine remains responsible for:

```text
Cognitive Behaviour

Prompt Construction

Context Assembly

Materialisation

Persona Cognition

Cluster Cognition
```

The AI Provider remains responsible for:

```text
Model Invocation

Inference Execution

Provider Protocol Behaviour

Provider Capability Delivery
```

The Cognition Engine consumes AI Providers.

The Cognition Engine is not expected to become an AI Provider.


ECOS-E expands provider delivery.

ECOS-E does not redefine the Cognition Engine.

---

# Relationship To EBA-P

AI Provider Engines should make reasonable effort to remain compliant with:

```text
ADR-0093

Engine Boundary Architecture
and Protocol (EBA-P)
```

Engine specialisation should prefer:

```text
Filtering

Selection

Capability Evaluation

Trait Evaluation

Governance Evaluation
```

over replacement of accepted engine responsibilities.

Where AI-provider requirements cannot be satisfied through EBA-P:

```text
The limitation should be recorded.

The limitation should be surfaced.

The limitation should become
programme evidence.
```

Architectural deficiencies discovered through provider implementation are inputs to future consideration, not implicit authority to amend architecture.

---

# AI Provider Responsibilities

AI Providers are expected to own:

```text
Protocol Compliance

Execution Behaviour

Model Invocation

Request Translation

Provider-Specific Behaviour
```

Examples:

```text
Ollama Request

vLLM Request

OpenAI Request

llama.cpp Request
```

are provider concerns.

These are not cognition concerns.

---

# AI Provider Engine Responsibilities

The AI Provider Engine is expected to own:

```text
Discovery

Filtering

Capability Validation

Trait Validation

Governance Evaluation

Admissibility

Selection

Resolution
```

The AI Provider Engine is not expected to perform inference itself.

---

# AI Provider Metadata

An AI Provider should expose sufficient metadata for:

```text
Discovery

Selection

Governance

Execution
```

The exact schema remains an ECOS-E discovery concern.

---

## Expected Metadata Areas

Examples:

```text
Identity

Origin

Capabilities

Traits

Protocol

Resources

Constraints

Governance Metadata
```

---

# Candidate Capabilities

The following capabilities are recognised as likely AI-provider concerns.

This list is illustrative, not final.

---

## Generation

```text
generate

complete

chat
```

---

## Reasoning

```text
reason

analyse

plan
```

---

## Embeddings

```text
embed
```

---

## Tools

```text
tool-calling
```

---

## Modalities

```text
vision

audio

multimodal
```

---

## Streaming

```text
streaming
```

---

# Candidate Traits

The following traits are recognised as likely AI-provider traits.

This list is illustrative, not final.

---

## Location

```text
local

remote

hybrid
```

---

## Topology

```text
single-node

distributed

mesh-capable
```

---

## Protocol

```text
openai-compatible

provider-native
```

---

## Runtime

```text
streaming

batch

interactive
```

---

## Capabilities

```text
embedding-capable

tool-capable

vision-capable

reasoning-capable
```

---

# Protocol Principle

Provider protocol is distinct from provider capability.

Examples:

```text
OpenAI-Compatible

Ollama

vLLM

llama.cpp

Exo
```

may expose similar capabilities through different protocols.

Protocol should therefore be represented independently from capability.

---

# Example AI Providers

The following implementations are recognised as relevant ECOS-E discovery targets:

```text
Ollama

llama.cpp

vLLM

OpenAI-Compatible

Exo

Unsloth
```

Their inclusion here does not imply:

```text
Endorsement

Implementation Priority

Architectural Equivalence
```

They are evidence sources for provider modelling.

---

# Embedding Principle

Embeddings are treated as first-class AI-provider concerns.

This is expected to influence future work in:

```text
Memory

Knowledge

Content

Retrieval

Vector Storage
```

ECOS-E should therefore investigate embedding support even where vector-storage implementation remains outside tranche scope.

---

# Selection Principle

An AI Provider should be selected based upon:

```text
Capability

Traits

Resources

Governance

Admissibility
```

not merely:

```text
Provider Name
```

The preferred model is:

```text
Capability Driven Selection
```

rather than:

```text
Implementation Driven Selection
```

---

# Discovery Position

The following questions remain intentionally open.

---

## AI Capability Model

```text
What capabilities are mandatory?

Which capabilities are optional?

How should capabilities be declared?
```

---

## Traits

```text
Which traits affect selection?

Which traits affect governance?

Which traits affect execution?
```

---

## Provider Resources

```text
What resource model should be exposed?

How should context size be represented?

How should throughput be represented?

How should cost be represented?
```

---

## Protocols

```text
Should protocol families be explicit?

How should compatibility be represented?

How should protocol versioning work?
```

---

## Embeddings

```text
How should embeddings be represented?

How should embedding capability
participate in selection?
```

---

# Success Condition

This document is successful if ECOS-E can answer:

```text
What is an AI Provider?
```

before answering:

```text
Which AI Providers should we build?
```

Provider classification should precede provider implementation.

Discovery should precede standardisation.

Evidence should precede architectural change.
```
