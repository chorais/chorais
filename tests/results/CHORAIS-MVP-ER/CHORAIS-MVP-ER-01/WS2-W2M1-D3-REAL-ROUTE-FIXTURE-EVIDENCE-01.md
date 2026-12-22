# W2-M1-D3 — Real-Route Golden/Dark/Integration Fixture and Execution Evidence

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `4a4ff049`

## 1. Fixture population (M1.2)

All fixtures live in the new focused suite `tests/unit/test_ws2_w2m1_cognition_carriage.py` (18 tests, all passing). The hub fixture `_W2M1RealRouteHub` exposes **real** `PersonaRegistry`/`ClusterRegistry` instances (not mock-coerced shims, whose `list()` returns `[]` and would silently defeat bare-name resolution), a real provider path (`MockProviderRegistry` + `LegacyProviderRegistryShim`, `"echo"` backend with `model_responses={"model.a": "from-analyst", "model.b": "from-critic"}`), and real empty memory/safety registries.

Declared population: `Analyst@1.0` (provider `echo`, model `model.a`, cognition `{"role": "analyst"}`), `Critic@1.0` (model `model.b`, cognition `{"role": "critic"}`), `ReviewCluster@1.0` (`persona_ids: ["Analyst@1.0", "Critic@1.0"]`, cognition `{"consensus": "none"}`).

## 2. Golden — real cluster stage executes declared members (AC-03)

`TestScenaStageTargetResolution::test_cluster_stage_real_route_executes_declared_members` — **PASSED**

- Scena spec with a `cluster` stage targeting bare name `ReviewCluster`.
- Both declared members execute through the **real** `ScenaExecutor → ClusterExecutor → PersonaExecutor → registry → provider` chain — **no fake/stub executor substitution anywhere in the route**.
- Backend received both declared models: `{"model.a", "model.b"}` (asserted on backend call log).
- Cluster diagnostics carry `cluster_log` entries including `cluster.persona.execute.ok persona=<Name@Version>` for both members.
- `result.status == "success"`; both node outputs present.

## 3. Dark — unresolvable / ambiguous / missing declarations fail typed (AC-04)

All **PASSED**:

| Test | Dark scenario | Typed failure |
|---|---|---|
| `test_cluster_stage_unresolvable_target_typed_failure` | bare cluster name with zero declared payloads | `ClusterRoutingError` wrapped as `TypedScenaExecutionError` (`details["source_error_type"] == "ClusterRoutingError"`), node `provenance["outcome"] == "failed"` |
| `test_persona_stage_unresolvable_target_typed_failure` | bare persona name, no payload | `PersonaExecutionError` → typed wrapper, failed node |
| `test_persona_stage_ambiguous_bare_name_typed_failure` | two declared versions of one bare name | typed "ambiguous" failure naming both registered versions |
| `test_persona_stage_name_version_exact` | `Name@Version` mismatch | typed "not resolvable" failure |

No fabricated success anywhere; failed nodes keep WS-7 typed-error shape (`error_code="runtime.scena.execution_failed"` with `source_error_type` preserved).

## 4. Carriage goldens (M1-A, four loss points)

All **PASSED** (5 cluster-route, 4 assembly, plus scena resolution shape):

- `test_registry_route_carries_declared_cognition` — LP-1; declared scalars convert exactly (`NumberIR(3)`, `BooleanIR(True)`, `NullIR()`), non-declared fields absent (no fabrication).
- `test_registry_route_config_overrides_cognition_on_collision` — consumer merge cognition→config, config wins.
- `test_registry_route_harvests_persona_ids_and_personas_vocabularies` — both member vocabularies route additively (`Analyst`, `Critic`, `Solo`).
- `test_registry_route_skips_non_convertible_declared_values` — nested dict → `MapIR`; unconvertible object skipped, never fabricated.
- `test_registry_route_with_no_refs_resolves_zero` — empty member list resolves zero refs without error (legacy shape).
- `test_persona_node_carries_declared_cognition_and_provider` — LP-2; declared cognition + binding carriage, node-override precedence.
- `test_persona_node_execution_uses_declared_provider` — full assembly execution driven by the declared binding through the real provider.
- `test_cluster_node_carries_declared_members_and_executes` — LP-3; declared `persona_ids` carried and real members execute through the real assembly→cluster→persona route.
- `test_versionless_using_still_rejected` — PC-2 fail-closed rejection now surfaces as canonical `AssemblyNodeError` (see D2 §3).
- `test_stub_executor_fallback_shape_preserved` — stub-executor populations keep the exact pre-W2-M1 fallback IR shape and execute end-to-end.

## 5. Replay/provenance compatibility

Stage provenance, journaling and governance surfaces are untouched by the diff; WS-7 M1–M4 suites (178 tests) and `tests/mvp/scena/` (106 tests, incl. x1111 e2e golden/dark, provenance, governance typed errors, failure cascade) pass unchanged. Detailed typed-failure/provenance evidence is in D4.

— W2-M1-D3 END —
