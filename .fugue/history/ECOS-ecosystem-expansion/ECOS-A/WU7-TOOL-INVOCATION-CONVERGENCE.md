# WU-7 — Tool Invocation Convergence — ECOS-A Implementation Record

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-7 — Tool Invocation Convergence (commissioned 2026-10-16, checkpoint D5) |
| Status | COMPLETE — checkpoint to authority |
| Date | 2026-10-16 |
| Authority basis | ADR-0094 §5.3 · ADR-0078 C1–C5 · AO-1…AO-5 · WU-2 contract §5.3 · checkpoint rulings D1–D6 · WU-4 spec §3 register v2 + §4.1 re-bindings · WU-1 §3 T-rows |

---

## 1. Executive Summary

WU-7 converged the tool-invocation family (T1–T8) onto the ratified authority chain. The executed dispatch route is confirmed singular and now conformance-pinned; the canonical recoverability classifier is bound into the executed failure projection as additive evidence; the provider-adapter binding branches are consolidated to a single construction authority with behaviour pinned by characterisation tests before and after the refactor; policy layering, registry authority and the call-kind mapping are conformance-checked. No compatibility architecture, no new entry points, no new execution paths, no retirement actions. Full suite: 18,910 executed · 18,908 passed · 2 failed files (both known-red) · 0 timeouts.

Companion scope (S3 runtime-half) was consumed only where the T-family required it: the T2 projection lives in `DefaultStageExecutor._invoke_tool` (runtime half); no other runtime-half alignment was necessary.

## 2. Commissioned Scope (D5) & Execution Posture

| Item | Disposition |
|---|---|
| Primary — T1–T8 convergence | Executed (per-family dispositions in §4) |
| Policy layering | Conformance-evidenced (T4) |
| Recoverability alignment | Landed: additive classifier binding (T2) |
| Registry authority | Conformance-evidenced (T6) |
| Call-kind mapping | Conformance-evidenced, test-only (T8 — pinned surface) |
| MCP homing | Landed: adapter branch consolidation (T3) |
| Dispatch-route convergence | Evidence + conformance pin; no code merge required (T1) |
| Companion — S3 runtime-half | Consumed only via T2 (stage executor); no other runtime-half work required |
| Exclusions (D5) | Retirement execution, XM8 remediation, E-series absorption, distributed substrate, RuntimeLoopV2/pipeline_v2 activation, envelope-evidence enhancement — all observed |

## 3. Files Modified

| File | Pin status | Change |
|---|---|---|
| `chorais/runtime/stage_executor.py` | Pinned (already drifted since WU-3D) | T2: import `classify_recoverability`; additive `recoverability_class` key in the `_invoke_tool` failure projection metadata. No behavioural change. |
| `chorais/runtime/provider_adapter.py` | Pinned (clean through WU-6 — **new** E3 drift entry) | T3: `bind_target` branch consolidation — extracted `_unbound_target` (intrinsic + unknown-tool fallback, previously duplicated verbatim) and `_bound_target` (MCP + registry binding tails); control flow, route strings, model policies and metadata keys preserved exactly. |
| `tests/unit/test_tool_invocation_convergence_x7t.py` | New | 48 conformance/characterisation tests covering T1/T2/T3/T4/T6/T8. |

No goldens regenerated, no pins regenerated (xm8 re-freeze prohibited), no exports changed (x140/x141 green), no other files touched.

## 4. Fork Coverage — T1–T8 Dispositions

### T1 — Dispatch route (evidence + conformance pin; no code merge)

The executed tool route is singular and was already converged: `run_chord.py:678–685` constructs exactly one `DefaultStageExecutor` wired to `DefaultToolInvoker(provider_adapter=DefaultProviderAdapter(...), governance_enforcer=DefaultToolGovernanceEnforcer(...))` inside the single `DefaultRuntimeLoop`. Other invocation surfaces are correctly scoped per recorded authority: `provider_runtime.invoke_provider` = Batch-M S8 authority for *provider-kind* invocation; `ProviderInvokerV2` = dormant v2 family (E6); `ProviderRuntime` = X.4 orchestrator layer; `ProviderInvocationEngine`/`MemoryInvocationEngine` = D1-ruled transport surface. Conformance tests assert: exactly one `DefaultStageExecutor(` construction in the bootstrap, `DefaultToolInvoker` wiring present, no `RuntimeLoopV2`/`pipeline_v2` reference in the executed bootstrap, and `runtime_pkg.DefaultStageExecutor`/`DefaultToolInvoker` export identity. **AO-3 holds; D1 classification respected (no dict→L2 entry, no replacement lowering).**

### T2 — Recoverability alignment (landed)

`error_registry.classify_recoverability` (WU-4 §4.1 classification authority) is now bound into the executed failure projection: `DefaultStageExecutor._invoke_tool` adds `recoverability_class` to the projected canonical-error metadata, computed from the projected code. Evidence-only — **no recovery enforcement was added to the hot path** (SC2 boundary; hot path remains single-shot fail-stop with `on_error` plan-policy handling unchanged). Verified properties: prefix table (`E-PROVIDER-`/`E-ROUTE-` → RECOVERABLE_FALLBACK; `E-REPLAY-`/`E-PERSONA-`/`E-DETERMINISM-` → FAIL_STOP; `E-DIST-` → COMPENSATING_ACTION_REQUIRED; default/`runtime.*` → FAIL_STOP); classification never returns `RETRYABLE_DETERMINISTIC`; vocabulary is exactly the four canonical classes; prior metadata keys (`tool_id`, `provider_id`, `error`, `upstream_metadata`) preserved with exactly one additive key. Golden blast radius pre-verified as zero (`upstream_metadata`/`recoverability` absent from `tests/golden` and `tests/mvp`) and confirmed empirically by the green full suite.

### T3 — MCP homing (landed)

All MCP envelope/wrapping/error semantics remain in `rt/mcp/` (`MCPToolProviderV1` wraps the hot path inbound; the adapter MCP branch resolves binding only) — **R10 remains satisfied, unchanged**. The adapter consolidation removed the two duplication sites WU-1/WU-3D recorded: the intrinsic path (previously duplicated verbatim between the `intrinsic` branch and the unknown-tool KeyError fallback) and the bound-path tail (shared by MCP and registry branches). Preserved exactly, per characterisation: MCP route `mcp://{bound_provider}/{tool}/{call_kind}`, `model_id=None`, supported-tools validation skipped, `mcp_provider: True` metadata flag, strict `capability_for_tool_id` (unknown MCP tool ids propagate `KeyError`); registry route `{bound_provider}:{tool}:{call_kind}`, model resolution, supported-tools validation on the bound provider, `provider_binding` envelope metadata (with `provider_parameters` passthrough). Note: the WU-3D-catalogued `_canonical_error` spine-pattern instances in `provider_adapter.py` remain untouched (D1-extension, separate authority scope).

### T4 — Policy layering (evidence + conformance)

`DefaultStageExecutor._request_policies` reads only `plan.stage_policies` / `plan.tool_policies` — conformance tests assert the plan-layer source (including a source-introspection check that no context/config layer is consulted), `StagePolicy`/`ToolPolicy` canonicalisation, mapping passthrough and empty-plan behaviour. Capability layer was wired in WU-6 (R9/T5); recovery layer = `on_error` plan policy + T2 classification evidence. Layering authority is single: the plan.

### T5 — Envelope wiring

Completed in WU-6 (R9/T5 hub-resolved scena subjects). No WU-7 action; regression protection via x541b/x546a/x6s7 suites (green).

### T6 — Registry authority (evidence + conformance)

`ProviderRegistryEntry is ProviderRegistryRecordV1` (M-R3 re-export) asserted directly; both names present on the frozen `chorais.runtime` export surface (x140/x141); every built-in `ProviderBackedWorkspaceAdapter` registry entry is an instance of the single authority type. The intrinsic catalogue remains a tool-spec catalogue, not provider records — no conflated surface.

### T7 — Join rule (evidence)

`DefaultToolInvoker.invoke` always performs schema validation → `resolve_capabilities` → `governance_enforcer.validate_request` → `bind_target` before any execution — no invocation path bypasses capability resolution and governance. Covered by existing x1355/x544a suites (green). Compile-input repair remains design material under the providers-dialect ruling (ECOS-D scope; not attempted).

### T8 — Call-kind mapping (conformance, test-only)

The pinned `call_kind: Literal["model","tool","workspace"]` vocabulary (`runtime_classes.py:496`) is asserted via resolved type hints (frozen surface untouched). WU-2 contract §5.3 mapping is encoded as a conformance constant: `model`→(persona, cluster), `tool`→(tool, custom), `workspace`→(memory, provider-binding); all semantic contexts stay inside the G3 closed invocation-kind vocabulary `{tool, persona, cluster, memory, custom}`, and `provider-binding` is asserted to be a **binding context, not a semantic invocation kind** (G3 · ADR-0094 Open Item 2 · provider-dialect ruling).

## 5. Tests

| Suite | Count | Result |
|---|---|---|
| `tests/unit/test_tool_invocation_convergence_x7t.py` (new) | 48 | ✓ |
| Direct-path unit suites (x544b adapter, x544a/x1355 invoker, x542a/b executor+policies, x1355 backed-tools/binding/intrinsic, x546a/c runtime loop, x140 export freeze) + 2 fastlane suites | 168 incl. x7t | ✓ |
| MCP suites (x1360 invoker-integration, provider, wrappers) | 13 | ✓ |
| Full suite (`chord_test_runner --json --only-failures`) | 18,910 executed | see §6 |

## 6. Evidence

| Evidence | Result |
|---|---|
| Full suite | `tests/results/ECOS/ECOS-A/WU-7-full-testrun.json`: **18,910 executed · 18,908 passed · 2 failed files · 0 timeouts · 17 skipped · 0 errors · 250.59s** (discovery 1254 files = WU-6's 1253 + the new x7t suite) |
| Failure triage | Both failures are the known-red baseline: `tests/mvp/test_xm8_lockdown.py` (E3, below) and `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` (FC-E1 stale pin). Nothing else failed. |
| Timeouts | m5s4a/x4914 did not reproduce — consistent with the E2 environment-sensitive classification; 0 timeouts recorded |
| xm8 drift attribution | Per-path manifest check: 55 drifted entries. `stage_executor.py` was already drift-counted since WU-3D (WU3D §6). `provider_adapter.py` was explicitly *catalogued-not-modified* in WU-3D (§6 "left in place") and clean through WU-5/WU-6 — the 54 → 55 growth is exactly the WU-7 T3 consolidation. |
| Behaviour preservation | T2: additive metadata key only — prior key set + event shape asserted unchanged. T3: 10 characterisation tests written and green **before** the refactor, re-verified green **after**; exact `ProviderTarget` equality, route strings, model policies, metadata key sets and error messages pinned. Full suite green beyond known-red. |
| Determinism | No ordering, digest, seed or clock surface touched; `created_at` posture (D4) respected — no timestamp source modified |

## 7. SC Record

No SC1–SC8 stop conditions triggered:

- **SC1** semantic fidelity — no Stage/Invocation/Transition/Dependency/Provider-binding/Routing semantics altered; T2 is additive evidence, T8 is test-only.
- **SC2** behavioural divergence — none: additive metadata (proven key-set preserved) + characterisation-proven consolidation; goldens untouched and green.
- **SC3** hidden dual pipeline — none: single dispatch route conformance-pinned; no feature flags, fallbacks or adapters introduced.
- **SC4** compatibility architecture — none: the consolidation *removed* duplication rather than wrapping it; no v2 wrapper/bridge/forwarder exists.
- **SC5** distributed impact — none: no distributed substrate, sealing or mesh surface touched.
- **SC6** test regression — failures are the documented known-red baseline (xm8 E3, S7 FC-E1); no reinterpretation.
- **SC7** contract authority conflict — none encountered; ADR-0078/ADR-0094/WU-2 assumptions held.
- **SC8** blast radius — two runtime files + one new test file, all within commissioned scope.

## 8. XM8 / E3 Position

Drift trajectory 6 → 33 → 44 → 54 → **55**. The WU-7 increment is the `provider_adapter.py` T3 consolidation (new drift entry) plus in-place modification of the already-drifted `stage_executor.py`. Classification: **Expected Freeze Event (FC-E3 / AD-11)** — an active convergence programme modifies pinned sources within commissioned scope. No re-freeze, no hash updates, no manifest modification; programme-close owns reconciliation (and must also drop the deleted `scena/expanded.py` manifest entry, per WU-5).

## 9. Open Items for Authority

1. **WU-8+ commissioning** — reserved to authority. Envelope-evidence surfacing (D3) remains a Future Enhancement Candidate; no ECOS-A dependency.
2. **T2 surfacing scope** — `recoverability_class` currently surfaces on the executed tool failure projection. If authority wants the classifier bound into other executed projections (memory-operation errors, stage-level errors), that is a bounded follow-on; not attempted (scope discipline).
3. **D1-extension spine consolidation** — the `_canonical_error` spine-pattern instances catalogued by WU-3D (`tool_invoker.py` ×19, `provider_adapter.py`, `predicate_evaluator.py`, `runtime_loop_observability.py`, `run_chord.py:282`) remain untouched; WU-7's T3 consolidated `bind_target` only. Still candidates for a future authority-approved scope.
4. **D6 retirement candidates** — unchanged and unacted: transport-spec lowering (D1 Option 3), executor DAG surface, `_build_execution_graph` shim, dormant routing/provider paths (E6/G6).
5. **T7 compile-input repair** — design material only per the providers-dialect ruling; ECOS-D scope.

## 10. Constraint Compliance

| Constraint | Status |
|---|---|
| D5 exclusions | All observed (no retirement execution, no XM8 remediation, no E-series absorption, no distributed substrate, no v2 activation, no envelope-evidence enhancement) |
| D6 / AD-15 | Encountered R/G6 surfaces recorded only — no enactment |
| AO-1…AO-5 | Preserved: single semantic (chord/ir/types.py + ADR-0094), lowering (chord/lowering/), execution (run_chord_source → DefaultRuntimeLoop) authority; no hidden compatibility architecture |
| x140/x141 | Export surface unchanged and asserted green |
| Pinned surfaces | Modified only within commissioned scope; drift recorded as E3; no refreeze |
| New entry points / compat layers | None (conformance-pinned) |
| Commit | Deferred to tranche-close |