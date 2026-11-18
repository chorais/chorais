# ECOS-E:13 — Runtime Integration Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-6 Runtime Integration. Integration of capability consumption into the
memory runtime — a single coherent executable chain:

```
Capability Declaration (provider capabilities())
  → Capability Projection (E:12)
  → Capability Selection (E13-2)
  → Provider Resolution (E13-3)
  → Condition Evaluation (E13-5)
  → Capability Consumption (E13-4)
  → Runtime Behaviour (boundary flows: persist / recover / replay)
```

Replay, recovery and identity continuity remain Memory Boundary
responsibilities (ADR-0110, ADR-0111, ADR-0113) — capability awareness wraps
them, it never replaces them.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `CapabilityAwareMemoryRuntime(registry, *, boundary=None)` — the runtime
  façade wiring the E:12 surfaces, the E:13 machinery and the E:11
  `MemoryBoundary`:
  - `project_catalogue()` / `descriptor_for()` — read-only E:12 projection
    and per-provider descriptors (unknown providers loud, `E13-RES-001`).
  - `select(...)` — capability-aware selection over the live catalogue or
    an explicit snapshot.
  - `resolve(...)` — full resolution (identity → kind → capabilities →
    conditions).
  - `consumption_pipeline(provider_id)` — builds a gated pipeline against
    the resolved adapter and descriptor; a provider without a capability
    declaration surface fails loudly (`E13-CON-000`).
  - `persist(provider_id, write, identity, ...)` — resolve → consume_write
    → boundary `promote` (identity carriage) → boundary `persist` through
    the write pipeline; returns resolution, consumption and persistence
    facts.
  - `recover(provider_id, ...)` — capability-gated retrieval → boundary
    `recover`; returns consumption, recovery facts and records.
  - `replay(provider_id, *, correlation_id, ...)` — capability-gated
    retrieval → boundary capture/select/validate; returns plan, validation
    and `identity_continuous`. **Replay support is never consumed as a
    provider capability** — the boundary owns it.
  - `capability_chain(provider_id, ...)` — inspectable chain view: the
    declaration, the projection, the selection and resolution explanations
    and the runtime stamp, demonstrating the full executable chain
    end to end.
- The runtime reads the registry only; it never registers, admits or
  certifies providers (ADR-0093).

## Test evidence (E-T, E-R)

`tests/memory/test_capability_runtime.py` — `TestRuntimeIntegration`, using
the deterministic file-based persistent test provider from E:11:

| ID | Requirement | Evidence |
|----|-------------|----------|
| INT-1 | Boundary integration complete | `test_int_1_capability_chain_inspectable` — the seven-stage chain asserted; declaration, projection, selection and resolution all resolved against the live registry and boundary. |
| INT-2 | Provider integration complete | `test_int_2_projection_catalogue_read_only`; `test_int_3_persist_routes_through_resolution_and_consumption` — persist returns resolution/consumption/persistence facts (`lifecycle_state: persistent`, execution id stamped); unmet required capabilities fail persistence loudly. |
| INT-3 | Replay integration verified | `test_int_4_recover_and_replay_under_capability_aware_selection` — persist → process termination → recreate → capability-gated recover (recovered=2, rejected=0) → capability-gated replay with `identity_continuous=True`. |
| INT-4 | Recovery integration verified | Same test — recovery facts and records restored from persisted state only. |
| INT-5 | End-to-end runtime tests pass | `test_int_5_special_assessment_replay_capability_validation` and `test_int_5_runtime_surfaces_available` — 61/61 E:13 tests pass. |

## Special Assessment — replay capability validation (commission requirement)

The commission requires demonstrating that capability-aware execution does
not invalidate the E:11 outcomes. `test_int_5_special_assessment_replay_capability_validation`
executes the full sequence through the capability-aware runtime:

```
resolve(kind="durable", requirements=[supports_write (REQUIRED)],
        condition_requirements=[continuity_class=restart-survivable])
  → persist 3 boundary-promoted entries (identity carriage stamped)
  → process termination (all Execution A objects discarded)
  → process recreated from persisted state only
  → capability_chain() inspected in the recreated process
  → capability-gated recover
  → capability-gated replay (plan selected_ids = memory:1..3)
  → identity continuity verified (identity_continuous=True,
    execution_id_match=True, correlation_id_match=True)
```

**Conclusion:** capability-aware selection, resolution, condition evaluation
and consumption compose with the E:11 Memory Core without invalidating
persistence, recovery, replay or identity continuity. Replay remains
boundary-owned; the runtime consumes only retrieval and write capabilities
on those paths.

## Determinations

1. Capability consumption is now a first-class runtime concern, wired into
   persistence, recovery and replay flows.
2. The architectural chain declared by the commission is executable and
   inspectable end to end via `capability_chain()`.
3. Governance surfaces (facts) flow through the runtime; no governance
   verdicts are computed anywhere on these paths.
