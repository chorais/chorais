# WS2-D1 — Current-State Inventory and Original-vs-Current §D3 Findings Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Programme:** CHORAIS-MVP-ER-01 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Assessment HEAD:** `e3feade3` (branch `main`; assessment is read-only, no product changes)
**Deliverable:** WS2-D1 of WS2-D1..D7 · Status: EVIDENCE COMPLETE

## 1. Current-state execution-path inventory

Two execution stacks exist and remain structurally disconnected (reconciling the original assessment §0 two-stacks finding — still accurate at HEAD):

| Stack | Entry chain | Cluster/persona dispatch | Authored-identity carriage |
|---|---|---|---|
| **Canonical Chord runtime** (WS5-A/WS6-A, accepted) | `build_runtime_steps_from_plan` (`chorais/runtime/runtime_classes.py:890`) → `DefaultRuntimeLoop` (`chorais/runtime/runtime_loop.py:191`) → `DefaultStageExecutor` (`chorais/runtime/stage_executor.py`) | `_execute_persona_stage` (line 1117) / `_execute_cluster_stage` (line 6971) | `__authored_persona__` / `__authored_cluster__` carriage arguments attached at lowering (`chord/ir/effective_builder.py:~4000`); cluster carriage deep-copies the full authored `cognition` map |
| **Chorais managed path** (pre-Chord plan/spec route) | `ExecutionEngine.execute_scena` (`chorais/runtime/execution_engine.py:366`) → `ScenaExecutor` (`chorais/runtime/scena_executor.py`) | `scena_executor.py:775` (persona) / `:784` (cluster) stage dispatch; `cluster_executor.py` / `assembly_executor.py` | None — `PersonaIR`/`ClusterIR` rebuilt from bare `target_ref` with `cognition={}, config={}` |

`ScenaExecutor` remains a frozen runtime API surface (x140 list: `tests/unit/test_runtime_api_surface_freeze_x140.py:64`) and is reachable via the web/API engine, so the managed path is a governed live surface, not dead code.

Additional structural facts:

- Context bindings channel: `metadata["persona_irs"]` (`cluster_executor.py:228`) is the first routing source; its **only writers are tests** (`tests/unit/test_execution_cluster.py`, `test_cluster_executor.py`, `test_runtime_context.py`, HITL-3 batch M S3 golden/integration). No production writer exists.
- `clusters/alpha-personas.json` (declared cognition `purpose`, `cluster_type: deliberation`, weights `base: 1.0`, three persona refs) has **zero non-test/non-archive code consumers** (verified by grep at HEAD).
- Effective builder merges cognition/config (`chord/ir/effective_builder.py:1431` `merge_cognition_and_config`; config overrides on collision).

## 2. Original §D3 finding classification (original assessment line numbers re-rooted to HEAD)

| # | Original §D3 finding | Classification at HEAD | Evidence |
|---|---|---|---|
| F1 | `cluster_executor.py:159` registry-route `PersonaIR(cognition={})` loss | **STILL LIVE** (managed path) | `cluster_executor.py:159` builds routed personas with `cognition={}`; only provider/model reach config via `_payload_to_persona_config`. No WS-3/4/LE remediation touched this route. |
| F2 | `assembly_executor.py:463` node-route cognition loss | **STILL LIVE** (managed path; qualified) | `_build_persona_ir` passes `cognition={}`. NodeIR has no cognition field, so for assembly *nodes* the loss is of declared node cognition only — structurally consistent for nodes, but declared cognition on the referenced entity is not carried. |
| F3 | `assembly_executor.py:486` cluster-reconstruction cognition loss | **STILL LIVE** (managed path) | `_build_cluster_ir` passes `cognition={}` when a cluster is invoked as an assembly node; declared cluster cognition is dropped. |
| **F4 (new)** | — | **STILL LIVE (managed path) — consequence REPRODUCED** | `scena_executor.py:776-796`: BOTH `PersonaIR(cognition={}, config={})` and `ClusterIR(cognition={}, config={})` built from bare `target_ref` in stage dispatch. Reproduced consequence: `ClusterRoutingError: Cluster routing resolved zero personas` (narrow repro, §D2). The scena cluster stage route is **unexecutable in production** without test-injected bindings; the x1111 e2e golden test masks this with a fake `_E2EClusterExecutor`. |
| F5 | `cluster_executor.py:172` `fields.update(cluster_ir.cognition)` | **CONFIRMED ref-extraction, NOT preservation** | `_extract_persona_refs` reads cognition/config solely to harvest `personas` refs. Original concern that this was misread as preservation: confirmed correct — no cognition values survive into execution. |
| F6 | first_non_empty arbitration; no strategy/weight consumption | **PARTIAL** — path-dependent | Managed path: `_arbitrate` (`cluster_executor.py:254`) returns first non-empty output in sorted persona order; arbitration metadata records strategy/selected/attempted/successful/failed but no declared strategy/weights. Canonical path: default remains `first_non_empty`, **but** WS6-C M6 (accepted, implemented) validates an authored agreement contract (`consensus_behaviour { agreement { ... } }` in cluster config, `stage_executor.py:4337` `_ws6c_authored_agreement_source`) fail-closed and drives governed collective agreement incl. `explicit_member_weights` weighted procedures (WS6-D). Declared *cognition* weights (alpha-personas.json style) are still not consumed — the agreement evaluator requires explicit member weights in the agreement contract. Cognition `purpose`/`cluster_type` are carried in the canonical carriage but not consumed for routing/arbitration. |
| F7 | confidence=0.5 fan-out; record-only cluster semantics | **PARTIAL** | alpha-personas.json remains record-only (zero consumers). On the canonical path, authored agreement (WS6-C M6) and WS6-D weighted validation supersede record-only semantics *for authored agreement in config*; declared cognition weights remain record-only. |
| F8 | sequential fan-out; no concurrency | **PARTIAL — path-dependent** | Managed path: sequential `for persona_key in sorted(...)` still live. Canonical path: `_parallel_persona_work` + WS-4 `ParallelCoordinator().join(...)` (`stage_executor.py:3888/3912`) — bounded parallel dispatch with deadline enforcement (`STATUS_TIMEOUT`, `runtime.join.participant_timeout`) and deferred cancellation with bounded drain. |
| F9 | absent stage timeout/cancellation | **PARTIAL — path-dependent** | Canonical path: ParallelCoordinator deadline/cancellation (above). Managed path: no timeout/cancellation in `cluster_executor.py` (287 lines) or `assembly_executor.py` (604 lines; topological sort, assembly-level `_propagate` only). |
| F10 | in-cluster communication absent | **STILL LIVE / UNVERIFIED at depth** | No in-cluster member-to-member communication mechanism found in either stack. Canonical path joins member results via ParallelCoordinator; no member cross-communication. Classified on code inspection; not exhaustively traced. |
| F11 | cognition={} config loss (smallest coherent slice a) | **STILL LIVE (managed path) / RESOLVED (canonical path)** | Canonical path preserves authored cognition end-to-end via carriage (effective_builder deep-copy). Managed path losses F1–F4 all live. |

## 3. Test-estate residuals (33-red-test re-rooting — full detail in D2)

- Root `chord-test-all-failures.json` (tracked, read-only): WS3-C-era run, 18,523 executed, **39 failed + 1 error** across 40 files — matches WS3-C D11. Post-WS-3 triage was directed but **never commissioned** (no instrument exists).
- Targeted re-checks at HEAD (commission §6 authorises tightly scoped tests): batch O cluster tests 63 passed; admission/registry/M5s3 34 passed; safety x442 26 passed. XM8 lockdown: 32 failed subtests / 379 passed subtests — exactly the standing attributed DS18 stale-manifest qualification.
- Two whole-test failures found OUTSIDE the LE-M5 sweep population: roundtrip g26 (2) and fastlane diagnostics (1) — both attributed (D2 §2), neither a product drift, neither an LE-M5 record discrepancy.

## 4. Inventory summary

The original §D3 cognitive-orchestration concern set survives in **reduced but still real form**: it is confined to the **Chorais managed path** (four cognition-loss points, sequential fan-out, no timeout/cancellation, first_non_empty-only arbitration, record-only cognition), while the **canonical Chord path** has remediated identity carriage, parallel bounded fan-out with deadline/cancellation, and governed agreement procedures. WS-2's rebased scope must therefore be defined against the managed path's defects and against any residual canonical-path semantic gaps (cognition consumption, cluster communication), not against the historical whole-stack picture.

— WS2-D1 END —
