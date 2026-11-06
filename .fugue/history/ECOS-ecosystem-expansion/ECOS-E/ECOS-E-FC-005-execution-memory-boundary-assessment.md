# ECOS-E-FC-005 — Execution Memory Boundary Assessment (Commission)

DIRECTIVE ID: ECOS-E-FC-005

Title: Execution Memory Boundary Assessment

Status: COMMISSIONED

Classification: Architecture Assessment / Boundary Assessment / Memory Model Investigation

Authority: figurativelycthulhu

Consumers: ECOS-E:8C, ECOS-E:8D, ECOS-E:8E, ECOS-E:9

Origin: ECOS-E:5, ECOS-E:7, ECOS-E:8A, ECOS-E:8B, F-8A-1, INV-8B-1

---

## Context

ECOS-E:8B established:

- INV-8B-1: **ANSWERED** — Historical Drift for the legacy
  `memory_writeback() → backend.write(entry, context) → MemoryBackend.write(entry)` path.

However the investigation simultaneously revealed a potentially more significant finding:

**Two memory families appear to exist.**

### Family A — Execution Memory

Observed within: Stage Executor, Memory Adapter, Persona Runtime, Execution Runtime.

Characteristics: Context Aware, Scope Aware, Governed, Execution Adjacent, Runtime Resident.

Examples: `short_term`, `long_term`, `persona`, `session`.

### Family B — Provider Memory

Observed within: SQLite, Redis, Qdrant.

Characteristics: Persistent, Provider Backed, Execution Blind, Shared By Default, Storage Oriented.

Examples: `MemoryBackend`, `memory_retrieve`, `memory_write`.

## Concern

It is currently unclear whether:

- These are **Two Independent Memory Systems**, or
- **Two Layers of a Single Memory System**

and whether the platform should intentionally preserve or remove this separation.

## Primary Question

Does Chorais contain:

**One Memory System** — or — **Two Cooperating Memory Systems?**

If two systems exist: should they remain distinct?

## Purpose

Determine the architectural nature of memory within Chorais.

The objective is understanding. The objective is not implementation.

## Assessment Area F-1 — Execution Memory

Determine: what execution memory is; what it owns; what it stores; how it is identified.

Assessment targets: ExecutionContext, PersonaRuntimeContext, MemoryAdapter, Stage Executor, Memory Scopes.

## Assessment Area F-2 — Provider Memory

Determine: what provider memory is; what it owns; what it stores; how it is identified.

Assessment targets: SQLite, Redis, Qdrant, MemoryBackend, Memory Registry.

## Assessment Area F-3 — Boundary Behaviour

Determine how information moves between execution memory and provider memory.

Questions: What is written? Who writes it? Why is it written? What is retrieved? Who retrieves it? Who owns the lifecycle?

## Assessment Area F-4 — Ownership Model

Determine whether ownership currently resides with: Execution, Scena, Persona, Provider, Namespace, Deployment — or some combination thereof.

## Assessment Area F-5 — Duplication Assessment

The previous programme posture discouraged duplicate representations. This concern is explicitly authorised to evaluate whether duplication is justified.

Questions:

- Should execution memory and provider memory contain overlapping data?
- Is duplication required for determinism?
- Is duplication required for replay?
- Is duplication required for isolation?
- Is duplication required for persistence?

No prior programme position constrains this assessment.

## Assessment Area F-6 — Bridge Model

Determine whether a formal bridge exists.

Candidate model:

```
Execution Memory → Writeback → Provider Memory → Retrieval → Execution Memory
```

Questions: Is this bridge real? Is it intentional? Is it partially implemented? Is it sufficient?

## Investigation INV-005-1 — Execution Context Carriage

Determine whether execution identity is already available for persistence.

Assessment targets: request_id, correlation_id, execution metadata, persona identity, runtime handles.

Questions: What identities exist? Which are deterministic? Which are execution unique? Which survive replay? Which reach provider memory?

## Investigation INV-005-2 — Memory Family Separation

Determine whether execution memory and provider memory should be: Merged, Layered, Bridged, Strictly Separated.

Evidence required. Preferences are insufficient.

## Explicit Non-Scope

- Not authorised: Memory Sharing Policy (consumer: ECOS-E:8C)
- Not authorised: Retention, Hibernate, Reclamation, Lifecycle Policy (consumer: ECOS-E:8D)
- Not authorised: Operational Repair, Protocol Changes, Implementation Changes (consumer: ECOS-E:8E)

## Required Deliverables

- Execution Memory Report
- Provider Memory Report
- Memory Boundary Report
- Memory Ownership Report
- Bridge Assessment Report
- Duplication Assessment Report
- FC-005 Findings Report

## Acceptance Matrix

### Memory Identity

| ID | Requirement |
|---|---|
| MEM-1 | Execution memory mapped |
| MEM-2 | Provider memory mapped |
| MEM-3 | Ownership identified |
| MEM-4 | Identity carriers identified |
| MEM-5 | Boundary documented |

### Bridge

| ID | Requirement |
|---|---|
| BR-1 | Write path mapped |
| BR-2 | Retrieval path mapped |
| BR-3 | Persistence path mapped |
| BR-4 | Execution re-entry path mapped |
| BR-5 | Bridge assessment completed |

### Separation

| ID | Requirement |
|---|---|
| SEP-1 | One-system hypothesis evaluated |
| SEP-2 | Two-system hypothesis evaluated |
| SEP-3 | Separation benefits documented |
| SEP-4 | Separation costs documented |
| SEP-5 | Recommendation produced |

### Deliverables

| ID | Requirement |
|---|---|
| DEL-1 | Boundary report produced |
| DEL-2 | Ownership report produced |
| DEL-3 | Bridge report produced |
| DEL-4 | Duplication report produced |
| DEL-5 | Final determination produced |

## Success Criteria

FC-005 is successful when the programme can answer: what execution memory is; what provider memory is; whether they are distinct; whether they should remain distinct; how they interact; whether duplication between them is justified — through evidence.

## Closure Question

Does Chorais possess: **One Memory System** — or — **Two Cooperating Memory Systems?** What architectural relationship should exist between them?

## Authority Intent

E:8B established that memory topology questions exist. FC-005 shall determine whether those questions are occurring inside a single memory system or across a boundary between two different memory systems.

The authority specifically authorises reconsideration of the historical anti-duplication posture if evidence demonstrates that Execution Memory and Provider Memory serve different architectural purposes and require controlled duplication to preserve: Determinism, Replay, Isolation, Persistence.

The burden is architectural understanding, not repair. The result shall become mandatory input to ECOS-E:8C, ECOS-E:8D and ECOS-E:8E.
