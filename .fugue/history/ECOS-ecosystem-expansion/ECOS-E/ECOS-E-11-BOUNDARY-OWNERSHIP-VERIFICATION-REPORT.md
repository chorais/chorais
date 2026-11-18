# ECOS-E:11 — Boundary Ownership Verification Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Verify that the responsibilities assigned to the Memory Boundary by ADR-0110 (and confirmed by the ECOS-E:8EA audit as owned-but-unrealised) are now correctly resident in the boundary implementation, with no responsibility leaking to either family.

## Ownership matrix — realised

| Responsibility (ADR-0110) | E:8EA audit finding | E:11 realisation | Evidence |
|---|---|---|---|
| Promotion | Boundary-owned, unrealised | `MemoryBoundary.promote()` — sole promotion path; stamps carriage before crossing | `boundary.py:710-797` |
| Persistence orchestration | Boundary requests; provider stores | `MemoryBoundary.persist()` — semantics stamped at boundary; mechanics via `MemoryWritePipeline` only | `boundary.py:799-872` |
| Restoration | Provider supplies; boundary restores | `restore()` / `recover()` — provider records are sole input; loud carriage validation | `boundary.py:874-976` |
| Translation | Boundary-owned, unrealised | `CanonicalMemoryRecord.to_entry()` / `from_entry()` — the only shape conversion in the memory subsystem | `boundary.py:464-540` |
| Identity carriage | Boundary-owned, unrealised | `ExecutionIdentity` + reserved `chorais.*` namespace, stamped at promotion | `boundary.py:274-353, 710-797` |
| Replay support | Boundary selects | `capture_replay_inputs()` / `select_for_replay()` — selection keyed on correlation identity at the boundary | `boundary.py:978-1038` |
| Lifecycle semantics | Boundary-owned | States, transitions, revocation/deletion/expiration distinction, deletion-fact provenance | `boundary.py:172-236, 1097-1176` |
| Attribution | Boundary-owned | Transition events, recovery facts, deletion facts, persistence facts all carry initiator + timestamps | `boundary.py:239-264, 615-672` |

## Family separation verification

**Execution family stays private.** The boundary absorbs execution context at `promote()`; `ExecutionIdentity.from_context()` reads context structurally (`getattr`) without importing the runtime family (`boundary.py:302-325`), preserving the one-way runtime → memory dependency. No execution state crosses: the persisted store is verified to contain no context artefacts (`tests/memory/test_memory_boundary_replay_survivability.py:145-174`).

**Provider family stays context-free.** Providers receive only `MemoryEntry` payloads; the E:11 test provider's persisted on-disk format is asserted to be pure `MemoryEntry` shape (`:153-163`). The existing provider protocol (`chorais/memory/backend.py`) is untouched by E:11. Providers never derive identity — carriage is read-only from their perspective (`read_carriage()`, `boundary.py:349-353`).

**Nothing crosses except through the boundary.** `persist()` routes exclusively through `MemoryWritePipeline` (the sole runtime caller of `backend.write`), and recovery re-enters only via `restore()`/`recover()` with loud validation.

## Architecture protection (AR-1…AR-5)

- **AR-1** ADR-0110 preserved — boundary is a distinct module (`chorais/memory/boundary.py`), neither family's internals; one-way dependency runtime → memory → boundary is respected.
- **AR-2** ADR-0111 preserved — dual identity via namespaced metadata keys; execution-unique vs replay-deterministic semantics enforced structurally.
- **AR-3** ADR-0113 preserved — canonical states only on canonical records; HIBERNATED rejected; transitions are events; revocation ≠ deletion ≠ expiration; deletion-fact provenance structural.
- **AR-4** ADR-0114 preserved — test-provider capability declarations are honest and evidence-scoped; replay-survivability reported as derived property, never declared; loud failure on carriage/capability gaps.
- **AR-5** No authority violations — no GOV implementation, no capability trust/verification/compliance/maturity assignment, no provider admission decisions anywhere in the E:11 code.

## Out of scope (unchanged, per commission)

The F-8A-1 defect family in `chorais/memory/runtime.py` (positional-context retrieval call, persistent-queue payload divergence) is **not repaired in E:11** — that repair is E:8E roadmap Phase 1 scope routed through the boundary. The boundary module is now in place as the routing surface that repair will use.

## Evidence

- **E-S** all `boundary.py` citations above; `tests/memory/file_persistent_memory_provider.py`.
- **E-T** `python -m pytest tests/memory/ -q` → 23 passed; existing memory unit suite `tests/unit -k memory` → 699 passed (no regressions).
