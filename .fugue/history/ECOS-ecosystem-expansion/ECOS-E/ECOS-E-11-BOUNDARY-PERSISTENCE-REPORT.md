# ECOS-E:11 — Boundary Persistence Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Deliverable for commission area **E11-3 (Boundary Persistence Realisation)**: implement boundary-owned persistence such that persistence *semantics* remain boundary-owned and persistence *mechanics* remain provider-owned, with the ownership separation explicitly demonstrated.

## Ownership separation

`MemoryBoundary.persist()` (`chorais/memory/boundary.py:799-872`) implements the ADR-0113 Principle 8 split:

**Boundary owns (semantics):**

- Carriage validation before anything crosses (`boundary.py:827-832`) — a record without execution identity cannot be persisted.
- Lifecycle transition to `PERSISTENT` (`boundary.py:838-840`).
- Persistence timestamp stamping (`chorais.persisted_at`) and boundary versioning.
- Continuity-class declaration attachment (ADR-0113 P9).
- Decision of *whether* and *in what shape* a record persists.

**Provider owns (mechanics):**

- Actual storage mechanics, invoked exclusively through `MemoryWritePipeline` — the sole runtime caller of `backend.write()` (`chorais/memory/write_pipeline.py:178-199`), so policy, capability and size governance remain uniform.
- The provider receives only a context-free `MemoryEntry` — no context objects (PF-MEM-003; ADR-0114 context-freedom).

### Explicit demonstration

`tests/memory/test_memory_boundary_replay_survivability.py:145` (`test_provider_receives_only_context_free_entries`) asserts, against the persisted on-disk store itself, that:

- the persisted payload is pure `MemoryEntry` shape (`id`, `text`, `source`, `timestamp`, `embedding`, `metadata`);
- no execution-context artefacts (`memory_state`, context class names) appear anywhere in the persisted store;
- a `FakeContext` object standing in for an `ExecutionContext` is absorbed by the boundary and never reaches the provider.

## Persistence facts (governance surface)

`persist()` returns `PersistenceFacts` (`boundary.py:615-645`): entry id, provider backend name, persisted-at timestamp, resulting lifecycle state, declared continuity class, execution-unique and replay-deterministic identity. These are **governance-facing facts, not verdicts** (ECOS-E:11 commission, "Governance Surface Preparation") — they assert nothing about capability maturity, verification or trust.

## Persistent test provider

The dedicated test-only provider required by the commission is `FilePersistentMemoryProvider` (`tests/memory/file_persistent_memory_provider.py`):

- **Test-only** — lives beneath `tests/`, is not registered as a production provider.
- **Deterministic** — sha256-based embeddings; deterministic retrieve ordering.
- **Human-inspectable** — a single indented JSON store (`memory.json`) per root directory; `store_path()` exposes the location.
- **Persistence across process termination** — store loaded at construction, saved atomically (temp file + `os.replace`) on every mutation, so a *freshly constructed instance pointed at the same directory* observes persisted state. This is the mechanism the principal replay-survivability sequence uses to simulate process death.
- **Honest capability declarations** (ADR-0114 trust-audit discipline): `supports_write`, `supports_filters`, `supports_embedding`, `supports_json_crud` declared true and exercised by the test suite; `supports_vector_search` declared `False`; `continuity_class: "restart-survivable"` with explicit `durability_conditions` scoping the claim to the same test root directory and an explicit "no deployment durability is claimed" statement. Declarations are Class C facts (L1); the tests demonstrate them (L3); nothing claims L4/L5.

## Evidence

- **E-S** `chorais/memory/boundary.py:799-872` (persist), `boundary.py:615-645` (facts), `tests/memory/file_persistent_memory_provider.py` (test provider).
- **E-T** `tests/memory/test_memory_boundary_replay_survivability.py:145,216` — ownership separation and persistence facts; `tests/memory/test_memory_boundary_identity_carriage.py:60` — persistence round-trip.
- **E-R** Principal sequence phase 1/3 (`test_memory_boundary_replay_survivability.py:62-142`): persist → fresh provider instance from disk → identical record set recovered.
