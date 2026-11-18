# ECOS-E:11 — Identity Carriage Realisation Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Deliverable for commission area **E11-1 (Identity Carriage Realisation)**: implement end-to-end identity carriage per ADR-0111 such that execution-unique and replay-deterministic identity survive write, read, persistence, recovery and replay paths.

## Dual identity model

`ExecutionIdentity` (`chorais/memory/boundary.py:274`) carries the ADR-0111 dual identity:

- **Execution-unique identity** — `execution_id`. Distinguishes distinct runs; drives isolation, attribution and reclamation semantics.
- **Replay-deterministic identity** — `correlation_id`. Derived deterministically from seed material by the runtime's context builder; collisions across equivalent executions are *by design* and are what make deterministic replay selection possible.
- **Scoping labels** — `persona`, `scena`, recorded for attribution.

### Structural adaptation, not family coupling

`ExecutionIdentity.from_context()` adapts a runtime context object structurally (`getattr`) so the dependency stays one-way (runtime → boundary; the boundary never imports `chorais.runtime`) (`boundary.py:302-325`). A context without `request_id` is rejected loudly — execution-unique identity is mandatory for carriage (`boundary.py:311-315`).

## Where carriage happens

Carriage is stamped **at promotion** — the boundary's outbound crossing point — inside `MemoryBoundary.promote()` (`boundary.py:710-797`), via `ExecutionIdentity.to_metadata()` (`boundary.py:327-342`). Stamps land under the reserved `chorais.` namespace: `chorais.execution_id`, `chorais.correlation_id`, `chorais.persona`, `chorais.scena` (`boundary.py:70-73`). Spoofing is structurally prevented: callers cannot supply reserved-prefixed metadata (`boundary.py:742-749`).

## Carriage survival across all five paths

| Path | Mechanism | Evidence |
|---|---|---|
| Write | `promote()` stamps reserved keys into `MemoryEntry.metadata` | `boundary.py:710-797` |
| Read | `read_carriage()` extracts the reserved-key subset | `boundary.py:349-353` |
| Persistence | Provider stores `MemoryEntry` metadata untouched; reserved keys ride in the payload | `tests/memory/file_persistent_memory_provider.py:171-180` |
| Recovery | `recover()` / `restore()` validate carriage loudly; carriage-less records are rejected, never silently dropped | `boundary.py:874-976` |
| Replay | `select_for_replay()` keys on `chorais.correlation_id` | `boundary.py:1012-1038` |

## Loud-failure discipline

Carriage failure is loud by design (ADR-0111; ADR-0114 loud-failure rule applied to carriage):

- `restore()` on a carriage-less entry → `MemoryCarriageError` ("Carriage violation", `boundary.py:502-509`).
- `persist()` on a carriage-less entry → `MemoryCarriageError` ("promote through the boundary first", `boundary.py:827-832`).
- `recover()` reports rejected records in recovery facts rather than dropping them (`boundary.py:942-946`).

## Evidence

- **E-S** `chorais/memory/boundary.py:274-353` (identity), `boundary.py:710-797` (promotion carriage), `boundary.py:487-540` (inbound validation).
- **E-T** `tests/memory/test_memory_boundary_identity_carriage.py` — 8 tests, all pass: dual-identity stamping (`:39`), five-path round-trip through a fresh provider instance (`:60`), loud restore/persist rejection (`:85`), structural context adaptation (`:107`), reserved-key spoof prevention (`:121`), user-metadata coexistence (`:132`).
- **E-T** `tests/memory/test_memory_boundary_replay_survivability.py:62` — principal sequence verifies execution-unique and replay-deterministic identity continuity across a simulated process termination.
