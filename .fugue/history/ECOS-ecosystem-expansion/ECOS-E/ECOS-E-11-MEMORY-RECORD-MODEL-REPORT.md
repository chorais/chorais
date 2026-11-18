# ECOS-E:11 — Memory Record Model Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Deliverable for commission area **E11-2 (Memory Record Canonicalisation)**: implement and stabilise the Canonical Memory Record containing identity fields, lifecycle fields, replay fields, boundary metadata, persistence metadata and provider metadata, as required by ADR-0110 through ADR-0114.

## The Canonical Memory Record

Implemented as `CanonicalMemoryRecord` — a frozen dataclass in the boundary module that is the single shape the Memory Boundary reasons about (`chorais/memory/boundary.py:356`).

Field groups (per commission):

| Field group | Fields | Authority |
|---|---|---|
| Identity | `execution_id` (execution-unique), `correlation_id` (replay-deterministic), `persona`, `scena` | ADR-0111 |
| Lifecycle | `lifecycle_state`, `transitions` (recorded transition events) | ADR-0113 P1 |
| Replay | `replay_sequence`, `replay_input` | ADR-0113 P3 |
| Boundary | `boundary_version` | ADR-0110 |
| Persistence | `persisted_at`, `restored_at`, `continuity_class`, `retention_hint` | ADR-0113 P2/P5/P9 |
| Provider payload | `text`, `source`, `timestamp`, `embedding`, `entry_id`, `metadata` (user/provider keys) | ADR-0109 |

### Structural invariants enforced at construction

- `execution_id` is mandatory — carriage violation raises `MemoryCarriageError` (ADR-0111) (`boundary.py:375-379`).
- `HIBERNATED` is rejected on canonical records: it is an Execution Memory facility state and never crosses to Provider Memory (ADR-0113 P1) (`boundary.py:380-386`).
- `DELETED` records are valid only as tombstones carrying deletion-fact provenance; plain construction is rejected so the provenance invariant is structural, not conventional (ADR-0113 P7) (`boundary.py:387-397`).

### Translation is Boundary-owned

- Outbound: `CanonicalMemoryRecord.to_entry()` produces the context-free `MemoryEntry` the provider family receives (`boundary.py:464-485`).
- Inbound: `CanonicalMemoryRecord.from_entry()` validates carriage loudly — an entry without `chorais.execution_id` raises `MemoryCarriageError` and cannot re-enter execution (`boundary.py:487-540`).
- Unrecognised stored lifecycle or continuity values raise `MemoryLifecycleError` rather than being coerced or silently defaulted (`boundary.py:512-533`).

## Reserved metadata namespace

All boundary-carried keys live under the namespaced prefix `chorais.` (ADR-0111 risk note on reserved keys) — `META_PREFIX` at `boundary.py:65`, with 13 reserved keys enumerated in `RESERVED_METADATA_KEYS` (`boundary.py:114-129`): execution identity, correlation identity, lifecycle state, lifecycle transitions, persona/scena scoping, replay sequence, replay-input marker, boundary version, persisted-at, restored-at, retention hint, deletion provenance. Callers cannot supply reserved-prefixed metadata through `promote` (rejected with `MemoryCarriageError`, `boundary.py:742-749`).

## Evidence

- **E-S** `chorais/memory/boundary.py:356-540` (record + translation), `boundary.py:65-129` (reserved namespace).
- **E-T** `tests/memory/test_memory_boundary_identity_carriage.py` (8 tests, pass); `tests/memory/test_memory_boundary_lifecycle.py:58` (hibernation exclusion); `tests/memory/test_memory_boundary_lifecycle.py:241` (transition-not-state).
- **E-T result** `python -m pytest tests/memory/ -q` → 23 passed.
