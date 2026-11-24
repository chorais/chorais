# AL3-WP2-TRUTHFULNESS-CORRECTIONS.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 Runtime Alignment Corrections — Track B (Runtime Truthfulness Corrections)
**Authority basis:** AL3-WP2-COMMISSION-01 Track B (R-08, R-11, R-12, R-13); DA-P1 Truthfulness
**Constraint honoured:** no fabricated producer introduced; Unknown preferred over invention (AL3-P14: Unknown > Incorrect, but Unknown ≠ Permanent)

---

## B-1/R-12 — Presence hardcoded values → runtime value or truthful unknown

Corrected surfaces in `sutarti/web/api.py`:

| Surface | Before | After | Evidence |
|---|---|---|---|
| `GET /api/presence/nodes` (`get_presence_nodes`, ~`:989`) | fabricated `healthy` values, invented timestamps | `node_health` = `peer.health_status` verbatim (RuntimePresence field; `join_mesh` records `"unknown"`); `last_heartbeat` = `peer.last_heartbeat` (None until produced); absent fields render `None` | `sutarti/runtime/core.py:339-373` (`join_mesh` truthful-unknown producer) |
| `GET /api/presence/nodes/{node_id}` (`get_presence_node`, ~`:1016`) | local node presented without real state | local node reports `runtime.health_status.value`, real `runtime.presence.last_heartbeat`, and real state summaries (`runtime_mode`, `active_executions`, sorted `distributed_families`, `event_count`); peer branch same verbatim treatment | same |
| `GET /api/presence/health` (`get_presence_health`, ~`:1068`) | nodes folded into `unhealthy` regardless of real value | bucketing by real health value: `healthy` / `degraded` / `unhealthy` counted from `runtime.health_status.value`; values outside those three (e.g. `unknown`, `initializing`) counted in a new `unknown_nodes` key — never mislabelled | health enum at `sutarti/runtime/core.py:31-37` |

Test reconciliation: `tests/unit/test_alpha_demo_02_operator_live.py::test_presence_health_derived_from_real_state` updated to assert the new bucketing (expected bucket from the runtime's real health value plus `unknown_nodes` arithmetic).

Net capability: IMPROVED — operators now see recorded state, including
truthful `unknown`, where previously they saw invented values.

## B-2/R-11 — Presence GET ceases mutation-on-read

| Item | Record |
|---|---|
| Defect | `get_presence` wrote `runtime.presence.last_heartbeat` during a GET — a read route silently mutating runtime state |
| Correction | `sutarti/web/api.py:768` — the mutation line removed; GET is read-only |
| Producer preserved | `sutarti/runtime/core.py::_initialize_presence` legitimately sets `last_heartbeat` at startup (a real producer). Only the API read-path mutation was removed |
| Net capability | UNCHANGED (presentation); runtime state integrity IMPROVED |

## B-3/R-08 — Registry convergence aligned with actual evidence

` sutarti/registry/distributed.py`:

| Item | Before | After | Evidence |
|---|---|---|---|
| `peer_sync_state` content | stored peer snapshot *timestamps* and compared them against the local content hash — never a meaningful comparison | stores `peer_snapshot.content_hash` at merge; `converged` compares recorded peer hash to current local hash | `:126`, `:253`, `:275` (AL3-WP-2 comment blocks) |
| `last_sync_timestamp` | declared, never written | written at merge | `:253` region |
| `get_convergence_status` (empty state) | vacuously `converged: True` | `converged: None` (truthful unknown) when no peer sync state is recorded | `:275` region |

Consumer compatibility verified before the change:

| Consumer | Behaviour with corrected model |
|---|---|
| `sutarti/web/topology.py::_registry_convergence` | passes dict through; fabric test compares rendered vs live (None == None) |
| `sutarti/web/performance.py::_convergence_freshness` | reads `last_sync` (None → "unknown"); perf suite passes |
| `sutarti/runtime/core.py::get_health`, api diagnostics | pass dict through unchanged |

Net capability: IMPROVED — convergence now reflects real recorded evidence;
absence is shown as Unknown rather than asserted success.

### Recorded residual (not edited)

`sutarti/mesh/clustering.py::MeshPropagation` carries its own separate
vacuous-true convergence (empty → `converged: True, reason: no_peers`). The
module is **unwired** (no importers in the live tree). It was deliberately
NOT edited: no consumer exists to benefit, and editing unwired estates adds
no truthfulness. Recorded here per AL3-P7 spirit; available for archive
routing under a successor disposition if desired.

## B-4/R-13 — Error surfaces preserve intended response fidelity

| Item | Record |
|---|---|
| Defect | the `proxy_request` blanket `except Exception` rewrapped deliberate `HTTPException` (404 unknown peer, 400 validation) as 500, destroying response fidelity |
| Correction | `sutarti/web/api.py:920-923` — `except HTTPException: raise` re-raises deliberate 4xx verbatim before the blanket 500 handler |
| Net capability | IMPROVED — clients can now distinguish denial/validation/not-found from genuine server faults |

## Acceptance evidence

```text
tests/unit/test_alpha_demo_02_operator_live.py        PASS (bucketing assertions updated)
tests/unit/test_sutarti_fabric_surface_al4wp4.py      PASS (unaffected)
tests/unit/test_sutarti_performance_surface_al4wp5.py PASS (unaffected)
tests/unit/test_sutarti_p6_surface_truthfulness_x146.py PASS (invariant intact)
Evidence file: verify-truthfulness-fabric-perf-test-output.txt (80 passed)
```

No fabricated producer was introduced anywhere in Track B. All rendered
values trace to recorded runtime state or render as `None`/`unknown`.
