# Post-Convergence Pipeline Map — ECOS-A WU-3D

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Date | 2026-10-16 (head `842f75e2`) · §4/§5 revised post-WU-7 |
| Companion record | `WU3D-CONVERGENCE-IMPLEMENTATION.md` · tool-family revision: `WU7-TOOL-INVOCATION-CONVERGENCE.md` |

---

## 1. Entry-Point Statement (explicit)

**There is exactly one executable entry point into the Chorais execution stack, and it was not changed by WU-3D:**

```
run_chord_source (chord/bootstrap/run_chord.py:583–593)
```

Every production caller reaches execution through it (`chorais/cli/chord_runner.py`, `chorais/cli/debug_cli.py`, `chord_executor.py`, `runtime_adapter.py`, and all goldens — WU-3A F1). `RuntimeLoopV2` and the rest of the runtime v2 family remain **importable dormant surfaces with zero production callers**; they are not entry points into the executed path, and WU-3D neither added nor removed any entry point. No feature flag, fallback, adapter, or conditional selects between pipelines — there is no second pipeline wired anywhere.

---

## 2. Authoritative Execution Spine (unchanged by WU-3D, now single-sourced internally)

```
chord source
  └─► chord_to_scena (chord/bootstrap/chord_to_scena.py)
        └─► CanonicalScena (chorais/scena/canonical.py)
              └─► ExecutablePlanBuilder (chorais/runtime/executable_plan.py)
                    └─► DefaultRuntimeLoop (chorais/runtime/runtime_loop.py)
                          ├─► DefaultTransitionRouter (transition_router.py)
                          │     └─ ExecutableTransition + PredicateIR{always,conditional,error,never} + priority
                          ├─► DefaultStageExecutor (stage_executor.py)
                          │     ├─► DefaultToolInvoker / governance / provider+memory adapters
                          │     └─ RuntimeState · RuntimeTraceEvent · StageResult (runtime_classes.py)
                          ├─► admissibility.py — RuntimeFailureSemanticsEngine (+ authoritative recovery vocabulary, D3)
                          ├─► attestation.py (Ed25519, X.5.9.20) · deterministic_merge.py · replay_contract.py (golden-pinned)
                          └─► RuntimeResult
```

Spine error/trace canonicalisation is now served by **one** implementation: `runtime_classes.canonical_payload` / `canonical_error` (D1).

## 3. Authoritative Lowering Path

```
chord IR (chord/ir/builder.py, effective_builder.py)
  └─► ScenaMerger (chord/lowering/scena_merge.py — the live merger)
        └─► ExecutablePlan
```

`chord/pipeline_v2/lowering.py` remains a dormant compiler-lane surface; its canonical helpers now come from the authoritative family (D1). The v2 compile entry `compile_scena_ir_v2` remains broken-at-input (WU-3A F4, `lowering.py:104`) — retire-or-repair is an open authority decision, not altered by WU-3D.

## 4. Concept Authority Table (post-WU-3D)

| Concept family | Single authoritative implementation | Former duplicates retired |
|---|---|---|
| Compact canonical JSON / digests | `chorais/runtime/canonical.py` | `errors_v2`, `state_transition_v2`, `invocation_executor_v2`, `runtime_loop_v2`, `chord/pipeline_v2/ordering` (module deleted) |
| Spine payload/error canonicalisation | `runtime_classes.canonical_payload` / `canonical_error` | 3 spine method pairs (deleted) |
| Error-code → family registry | `chorais/runtime/error_registry.py` | `chord/pipeline_v2/errors.py` local dict |
| Recoverability classification | `chorais/runtime/error_registry.classify_recoverability` | `errors_v2` local classifier |
| Recovery-action ladder vocabulary | `admissibility.RECOVERY_ACTION_*` + `RECOVERY_ACTION_LADDER` | 9 literals across `recovery_v2` / `invocation_executor_v2` / `routing_v2` |
| Digest-chain state transitions (lossless) | `chorais/runtime/state_transition.py` | `state_transition_v2` (lossy route-key model — retirement candidate) |
| Envelope sealing | v1 admissibility envelopes + ADR-0094 snapshot authority | — |
| Route freeze semantics | `ExecutablePlan` frozen forms + `MappingProxyType` | — |
| Persona gate | v1 `ChorusGovernance*` enforcement | — |
| Planner attestation | `ProviderSelectionRecord` + `attestation.py` | — |
| Diagnostic metadata | `GovernanceDiagnostic` | — |
| Tool dispatch route (T1, WU-7) | `run_chord_source → DefaultRuntimeLoop → DefaultStageExecutor → DefaultToolInvoker` (conformance-pinned single route) | — (route was already singular; competing surfaces correctly scoped: provider-kind = Batch-M S8 authority, v2 family dormant, transport surface = D1 Option 3) |
| Recoverability projection binding (T2, WU-7) | `error_registry.classify_recoverability` bound additively into `DefaultStageExecutor._invoke_tool` failure metadata | — (evidence only; no enforcement on the hot path) |
| Provider binding construction (T3, WU-7) | `DefaultProviderAdapter._unbound_target` / `_bound_target` (consolidated intrinsic/MCP/registry branches) | verbatim intrinsic duplicate (deleted); duplicated MCP/registry binding tail (deleted) |
| Registry entry authority type (T6, WU-7) | `ProviderRegistryEntry` = frozen re-export of `ProviderRegistryRecordV1` | — |
| Call-kind vocabulary (T8, WU-7) | Pinned `call_kind {model, tool, workspace}` + §5.3 mapping (conformance-checked; provider selection = binding context, not a semantic kind) | — |

Dormant v2 modules now import **from** these authorities; no authority imports from a dormant module.

## 5. Remaining Dormant Surfaces (post-convergence inventory)

| Surface | Status after WU-3D | Disposition |
|---|---|---|
| `runtime_loop_v2`, `invocation_executor_v2`, `invocation_planner_v2`, `state_transition_v2`, `recovery_v2`, `errors_v2`, `routing_v2`, `persona_gate_v2` | Dormant; single-sourced for canonical/classification/vocabulary concepts | Retirement candidates (per-item G6 authority act) |
| `sealing_v2` (incl. distributed machinery `:153–467`) | Dormant; SC5-coupled; x27 dark/golden/integration consumers | Cross-tier disposition event; helper dupes retire with the module |
| `distributed_hooks_v2` | Dormant (WU-3C F5 erratum); v2-named export hazard | Retirement/naming follow-on |
| `chord/pipeline_v2/{types,lowering,projection,semantic_projection,semantic_enforcement,handoff,errors}.py` | Dormant compiler lane; imports authoritative canonical + error registry | Retire-or-repair authority decision (`assembly_lowering` retained — production-soaked) |
| `chord/pipeline_v2/ordering.py`, `chord/pipeline_v2/scena_merge.py` | **Removed** | Dead code (D1/D6) |
| `state_transition.py` (new) | **Wired** — executed state advance folds the canonical lossless digest chain (WU-6 AD-13); surfaced additively on `RuntimeResult.state_transition_snapshot` | ADR-0078 C1–C5 obligations carried by the wired chain |
| Executor DAG surface / `_build_execution_graph` shim (scena_executor transport layer) | Live transport/binding surface — classified **Transport/Binding Surface** (D1 Option 3): owned, visible, documented, non-hidden; not contract/semantic/canonical authority | Retirement-stream candidate (E6/G6) — disposition, not commissioned work |
| Transport-spec lowering (scena_executor) | Same D1 classification — dict→L1 lowering feeding the executor transport surface | Retirement-stream candidate (E6/G6); no dict→L2 entry authorised |
| Dormant routing paths / dormant provider paths (incl. `ProviderInvokerV2` family) | Dormant; zero executed-path participation | Retirement-stream candidates (E6/G6); WU-7 conformance-pinned the executed route instead |
| Spine-pattern helper instances (`tool_invoker` ×19, `provider_adapter`, `predicate_evaluator`, `runtime_loop_observability`, `run_chord:282`) | Untouched (outside WU-3D scope; `bind_target` branches consolidated in WU-7 — the `_canonical_error` instances remain) | D1-extension follow-on candidates |
| Helper dupes (`distributed_determinism_scoring:17`, `distributed_envelope_propagation:26`, `mcp/unified_error_mapping:27`, `sealing_v2:13–26`) | Untouched (distributed/MCP-adjacent, SC5 discipline) | Catalogued in WU3D §9 |

## 6. Pre → Post Delta Summary

| Dimension | Pre-WU-3D | Post-WU-3D |
|---|---|---|
| Executable entry points | 1 (`run_chord_source`) | 1 (unchanged) |
| Canonical JSON/digest implementations | 6 module-local copies + spine trio | 1 (`canonical.py`) + 1 spine pair (`runtime_classes`) |
| Error-family registries | 2 (chord dict, none authoritative in runtime) | 1 (`error_registry.py`) |
| Recoverability classifiers | 1 (dormant `errors_v2`) | 1 (authoritative `error_registry.py`, re-exported for compat) |
| Recovery vocabularies | String literals scattered across 3 dormant modules | 1 constant set in the v1 failure-semantics authority |
| Digest-chain engines | 1 lossy (dormant `state_transition_v2`) | 1 authoritative lossless (`state_transition.py`) + 1 lossy dormant (retirement candidate) |
| `chord/pipeline_v2` modules | 9 (incl. ordering, empty scena_merge) | 7 |
| Export surface (`runtime/__init__.py`) | unchanged | unchanged (x140/x141 green) |
| Golden-pinned surfaces | — | untouched (`replay_contract`, xm8, HITL-3 sentinel) |

A future reader identifies the executed system through §2–§3 alone; governance history (WU-3A/3B/3C) is needed only to understand why dormant surfaces still exist, not to understand how the system works.