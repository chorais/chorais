# ECOS-E:13 — Capability Consumption Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-4 Capability Consumption Realisation. Capability-gated consumption of
provider operations (delete, vector search, filtering, embeddings,
persistence, future capabilities) with absence expressible, observable and
loud. Deletion *meaning* remains boundary-owned; only deletion *mechanics*
are consumed as a capability. Silent degradation is prohibited.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `CapabilityConsumptionPipeline(backend, *, provider_id, descriptor)` —
  every operation is gated on the provider's declaration (via the E:12
  projection of `capabilities()` — single source of truth):
  - `consume_write(entry)` — gated on truthy `supports_write`; executes
    `MemoryBackend.write` (the write pipeline remains the sole other
    caller, through the boundary).
  - `consume_embedding(text)` — gated on truthy `supports_embedding`.
  - `consume_retrieval(query, top_k, filters)` — **filters are
    capability-gated**: non-empty filters against a provider that does not
    honour `supports_filters` raise `E13-CON-003` — filters are never
    silently discarded (INV-9-10 discipline).
  - `consume_delete(namespace, key)` — gated on truthy `supports_delete`;
    requires callable `delete_json` mechanics; returns explicit, observable
    `deleted=True/False` facts. A missing declaration fails loudly
    (`E13-CON-001`) — silent delete success is prohibited (INV-9-12;
    ADR-0114 Determination 5).
  - `consume_vector_search(namespace, query, top_k)` — gated on truthy
    `supports_vector_search` plus callable `search_json` mechanics.
  - `consume_operation(capability, method, ...)` — generic gate for
    **future capabilities**: gate on the declared key, invoke the named
    method; either side missing fails loudly.
  - `consume_replay_support()` — **always raises** `E13-CON-004`: replay
    support is boundary-owned (ADR-0110) and replay-survivability is a
    derived property (ADR-0114 Determination 6); it is never consumed as a
    provider capability. Callers are directed to `MemoryBoundary`.
- Declared-but-mechanics-less (or mechanics-without-declaration) is a loud
  capability conflict (`E13-CON-002`).
- Every successful consumption returns `ConsumptionFacts` — provider id,
  operation, capability, capability class, mechanics, outcome, result,
  diagnostics — stamped `fact_class: facts-not-verdicts`.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestCapabilityConsumption`
(test-only dummy providers plus the E:11 file-based persistent provider):

| ID | Requirement | Evidence |
|----|-------------|----------|
| CON-1 | Capability consumption implemented | Write/embedding/retrieval consumption with class facts (`test_con_1_write_embedding_retrieval_consumed`); absent declaration loud (`E13-CON-001` on undeclared `supports_delete`); falsy declaration loud (`supports_vector_search: False`). |
| CON-2 | Capability absence handled | Absent and falsy declarations raise `E13-CON-001` with capability details in failure facts; declared-without-mechanics conflicts raise `E13-CON-002`. |
| CON-3 | Capability mismatch handled | Filters without `supports_filters` raise `E13-CON-003` (`test_con_3_filters_without_declaration_fail_loudly`); delete success is explicit and observable (`test_con_3_delete_success_explicit_and_observable` — `deleted=True` then `deleted=False`, content gone). |
| CON-4 | Consumption diagnostics produced | `ConsumptionFacts.to_dict()` carries operation/capability/class/mechanics/outcome and `fact_class: facts-not-verdicts`. |
| CON-5 | Consumption tests pass | Future-capability generic gate (`test_con_5_future_capability_consumption`); descriptor exposure (`test_con_5_descriptor_exposed_for_inspection`); replay-consumption prohibited (`test_con_4_replay_support_never_consumed`, `E13-CON-004`). |

## Determinations

1. Capability absence is expressible, observable and loud — both an absent
   declaration and a falsy declaration fail consumption with the exact
   declaration state recorded.
2. The INV-9-12 silent no-op delete hazard is closed at the consumption
   gate: delete cannot execute without a truthy `supports_delete`
   declaration plus mechanics, and its outcome is always explicit.
3. The INV-9-10 silent filter discard hazard is closed: filters either
   execute against a provider that honours `supports_filters` or fail
   loudly (`E13-CON-003`).
4. Replay remains boundary-owned: consumption of replay support is
   structurally impossible (`E13-CON-004`).
