# ECOS-E:11 — Replay Enablement Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Deliverable for commission area **E11-5 (Replay Enablement)**: implement replay input capture, replay reconstruction, replay validation and replay execution using persisted state, demonstrating identity continuity, boundary compliance and lifecycle compliance.

## Replay semantics

Replay is **deterministic reconstruction by selection** (ADR-0113, Principle 3). The boundary implements exactly this and nothing else:

- Replay is **not** private-state resume — no execution-private state is read or reconstructed (`ReplayPlan` carries only correlation identity, selected ids, capture timestamp, determinism flag; `chorais/memory/boundary.py:566-590`).
- Replay is **not** checkpoint resurrection — the replayed view is assembled from provider records selected by deterministic identity, never from snapshots of execution internals.
- Replay is **not** execution continuation — a replayed run receives a *selection* of records; it does not inherit the original run's execution-unique identity.

## The four replay stages

| Stage | Method | Location |
|---|---|---|
| Capture | `capture_replay_inputs()` — builds a `ReplayPlan`: all provider records carrying the correlation identity, ordered deterministically by `(replay_sequence, timestamp, id)` | `boundary.py:978-1010` |
| Selection | `select_for_replay()` — deterministic filtering + ordering keyed on `chorais.correlation_id` | `boundary.py:1012-1038` |
| Validation | `validate_replay()` — identity-continuity check against the plan (order + correlation match), with execution-unique comparison reported as a fact | `boundary.py:1040-1095` |
| Execution | Replayed runs consume the selected records; validation is re-run against the plan | principal sequence phase 4 |

### Determinism guarantee

Selection order is fully deterministic: `(replay_sequence, timestamp, id)` (`boundary.py:1030-1037`). Records without matching correlation identity are never selected. Capture fails **loudly** when no records carry the requested correlation identity (`boundary.py:1000-1008`) — silent empty replays are prohibited.

### Validation semantics

`validate_replay()` checks **identity continuity, not content equality** (`boundary.py:1051-1054`): the replayed records must match the plan's selected ids in order and carry the plan's correlation identity. When an expected execution-unique identity is supplied, its comparison is reported as a *fact* (`execution_id_match`) rather than a failure — a replay performed by a different execution legitimately carries a different execution id, and this distinction is the operational expression of the ADR-0111 dual-identity semantics.

## Demonstrated properties

Verified in `tests/memory/test_memory_boundary_replay_survivability.py` and `tests/memory/test_memory_boundary_lifecycle.py`:

- **Identity continuity** — replay-deterministic identity matches across the process boundary; execution-unique identity of the original run is preserved on records (`test_memory_boundary_replay_survivability.py:120-142`).
- **Boundary compliance** — replay selection operates on provider records only, through boundary methods (`test_memory_boundary_lifecycle.py:121-155`).
- **Lifecycle compliance** — replayed records carry their persisted lifecycle state; selection respects lifecycle-stamped metadata.
- **Discontinuity detection** — a partial replay is reported as not identity-continuous (`test_memory_boundary_lifecycle.py:157-184`).
- **Loud failure** — empty replay selections and unmatched correlation identities raise `MemoryReplayError` (`test_memory_boundary_lifecycle.py:180-184`; `test_memory_boundary_replay_survivability.py:241-253`).

## Evidence

- **E-S** `chorais/memory/boundary.py:566-590` (ReplayPlan), `978-1095` (capture/select/validate), `boundary.py:1213-1221` (replay facts in governance surface).
- **E-T** `tests/memory/test_memory_boundary_replay_survivability.py:62-142` (principal sequence, phases 1 and 4), `tests/memory/test_memory_boundary_lifecycle.py:121-184` (selection, determinism, discontinuity).
- **E-R** Replay executed against records recovered from persisted state of a simulated dead process (principal sequence).
