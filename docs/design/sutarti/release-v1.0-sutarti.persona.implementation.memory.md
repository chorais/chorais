# Release v1.0 sutarti.persona.implementation.memory

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.persona.implementation.memory
Theme: implementation
Semantic Name: persona.implementation.memory
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Persona Contract
- Sutarti Persona Safety Contract
- Sutarti Persona Verification Contract
- Sutarti Engine Execution Contract
- Sutarti Engine Telemetry Contract
- Sutarti Engine Implementation Integration
- Sutarti Engine Implementation Telemetry
- Sutarti Persona Implementation Bootstrap
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview

## 1. Scope and Non-Goals

This tranche implements deterministic persona memory schema, store, safety, verification, and adapter layers, then integrates persona memory into persona-aware execution and engine bootstrap.

This tranche implements:
- deterministic persona memory failure envelopes
- immutable persona memory entry schema with canonical hash validation
- deterministic in-memory persona memory store and backend protocol
- persona memory safety policy for type, visibility, size, and forbidden token enforcement
- persona memory verification hooks for entries and operations
- persona memory adapter with telemetry emission
- persona execution adapter integration for pre-execution and post-execution memory operations
- engine bootstrap/runtime integration for persona memory loading and routing
- Golden/Dark/Fastlane persona memory tests

This tranche does not implement:
- nondeterministic memory eviction or compaction
- cross-persona memory sharing outside explicit stored visibility metadata
- external persistence backends beyond the deterministic in-memory backend

## 2. Persona Memory Schema

Implemented in:
- sutarti/persona/memory_schema.py

Behavior:
- defines immutable `PersonaMemoryEntry`
- requires `memory_id`, `persona_id`, `memory_type`, `memory_visibility`, `memory_payload`, and `logical_time`
- canonicalizes and freezes payload data into deterministic immutable structures
- computes deterministic `memory_hash`
- rejects malformed payloads, unsupported value types, invalid visibility/type values, and hash mismatches

## 3. Persona Memory Store

Implemented in:
- sutarti/persona/memory_store.py

Behavior:
- defines `PersonaMemoryBackend` protocol
- provides `InMemoryPersonaMemoryBackend`
- provides deterministic `PersonaMemoryStore` operations for `write`, `read`, `update`, `delete`, `iterate`, and `filter_by_persona`
- preserves sorted iteration order and fail-closed operation errors

## 4. Persona Memory Safety and Verification

Implemented in:
- sutarti/persona/memory_safety.py
- sutarti/persona/memory_verification.py

Behavior:
- enforces allowed memory types and visibility modes
- enforces bounded payload shape and string sizes
- rejects forbidden privacy-sensitive tokens in keys and string values
- verifies entry structure and operation shape before store mutation
- preserves deterministic operation-level error codes

## 5. Persona Memory Adapter

Implemented in:
- sutarti/persona/memory_adapter.py

Behavior:
- exposes `write`, `read`, `update`, `delete`, `list_for_persona`, `apply_operations`, and `memory_state`
- validates each operation through verification and safety before mutating store state
- emits telemetry log events for memory operations when telemetry runtime is present
- rejects unsupported operations fail-closed

## 6. Persona Execution Integration

Integrated in:
- sutarti/persona/execution_adapter.py

Behavior:
- persona execution adapter accepts optional `memory_operations`
- supports deterministic `before` and `after` memory phases
- applies `before` memory operations prior to executor execution
- applies `after` memory operations after executor execution and before envelope adaptation
- injects final persona memory state and operation results into execution envelope metadata
- recomputes envelope id, claim hash, and signature after persona and memory metadata mutation
- fails closed on malformed memory operation payloads

## 7. Engine Integration

Integrated in:
- sutarti/engine/runtime/state.py
- sutarti/engine/runtime/engine.py

Behavior:
- engine state now stores `persona_memory`
- engine bootstrap loads persona memory adapter alongside persona registry and persona execution adapter
- persona-aware execution routing accepts `persona_memory_operations`
- execution routes preserve deterministic envelope identity while exposing persona memory state in the adapted envelope

## 8. Persona Memory Failure Envelopes

Implemented in:
- sutarti/persona/memory_errors.py

Failure envelopes provided:
- `PersonaMemorySchemaError`
- `PersonaMemorySafetyError`
- `PersonaMemoryVerificationError`
- `PersonaMemoryOperationError`

Behavior:
- deterministic code/message/details structure
- reproducible across repeated failing inputs
- scoped to schema, safety, verification, and operation failure surfaces

## 9. Tests

Implemented tests:
- tests/golden/test_sutarti_persona_memory_golden.py
- tests/unit/test_sutarti_persona_memory_dark.py
- tests/fastlane/test_sutarti_persona_memory_fastlane.py

Golden coverage:
- deterministic memory adapter state
- deterministic persona memory engine execution
- deterministic persona memory failure envelopes

Dark coverage:
- tampered memory hash rejection
- forbidden memory payload rejection
- unsupported memory operation rejection
- malformed execution memory operation rejection

Fastlane coverage:
- minimal memory write/read
- minimal persona execution with memory
- engine bootstrap memory handle presence

## 10. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_persona_memory_golden.py tests/unit/test_sutarti_persona_memory_dark.py tests/fastlane/test_sutarti_persona_memory_fastlane.py`
- Result: 10 passed

## 11. Determinism and Safety Notes

- persona memory payloads are canonicalized before hashing and storage
- store iteration order is stable by `memory_id`
- execution envelope mutation is followed by deterministic claim-hash recomputation
- unsupported memory operations fail closed instead of being ignored
- `before` and `after` memory phases avoid ambiguous execution ordering while preserving deterministic final envelope state
