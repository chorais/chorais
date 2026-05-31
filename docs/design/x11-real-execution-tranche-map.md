# X.11 Real Execution - Tranche Map (X.11.1 -> X.11.N)

Version: X.11.0
Date: 2026-05-30
Status: Planning Baseline
Lane: Real Execution

## Overview

X.11 activates hot runtime execution for Chorais. The tranche map below decomposes runtime activation into deterministic, governance-preserving increments from bootstrap wiring through reconciliation freeze.

Real-execution posture:
- runtime authority remains in chorais runtime and execution hub surfaces
- ensemble remains a permissive consumer of runtime-authoritative snapshots and diagnostics
- plugin and workspace assets remain admitted through existing discovery, security, governance, precedence, and provenance gates

Core objective:
- replace synthetic bootstrap execution with real execution path across scena, provider, memory, pipe, dataflow, deterministic binding, provenance, diagnostics, CLI, and LSP.

## Alignment with X.10.N-1 and X.10.N-2

### X.10.N-1 diagnostic alignment

X.10.N-1 requires:
- authoritative hub snapshot/export for tooling alignment
- preservation of distributed precedence enforcement through existing hub choke points
- no bypass around governance/security/provenance checks

X.11 map response:
- X.11.9 defines full hub snapshot API as runtime-authoritative export
- X.11.10, X.11.11, X.11.12 align diagnostics and consumers to hub-authoritative state
- all runtime activation tranches route through existing runtime hub/admission boundaries

### X.10.N-2 migration alignment

X.10.N-2 established:
- runtime versus ecosystem layer split
- compatibility shims and temporary snapshot bridges
- migration readiness for execution activation

X.11 map response:
- runtime execution remains in chorais surfaces
- ensemble CLI/LSP integrations consume full runtime snapshot after X.11.9
- compatibility bridge behavior is preserved until cutover is complete

## Multi-layer architecture context

Execution authority and data movement:

```text
Layer 0 Runtime   : chorais/runtime + chorais/execution (authoritative)
Layer 1 Ensemble  : ensemble/cli + ensemble/lsp + loaders (consumer/orchestration)
Layer 2 Plugins   : bundle metadata/adapters admitted through discovery gates
Layer 3 Workspace : local overlays/assets admitted through workspace registry

Runtime decisions -> Hub enforcement -> Snapshot export -> CLI/LSP projections
```

Boundary rule:
- layer 0 emits authoritative execution state
- outer layers consume but do not override runtime authority

## Cross-Reference Baseline

- [x6-canonical-registry-architecture-governance-diagrams.md](../architecture/x6-canonical-registry-architecture-governance-diagrams.md)
- [scena-creation-ingestion-materialization-spec.md](../specs/runtime/scena-creation-ingestion-materialization-spec.md)
- [0058-scena-lifecycle-contract.md](../adr/0058-scena-lifecycle-contract.md)
- [x6-registry-governance-metadata-policy.md](../governance/x6-registry-governance-metadata-policy.md)
- [x6-registry-precedence-policy.md](../governance/x6-registry-precedence-policy.md)
- [x6-registry-provenance-policy.md](../governance/x6-registry-provenance-policy.md)
- [x6-registry-security-policy.md](../governance/x6-registry-security-policy.md)

## Full Tranche Map

## X.11.1 - Bootstrap -> Runtime Wiring

| Field | Details |
|---|---|
| Mission | Replace synthetic bootstrap stage execution with real runtime loop and stage executor stack. |
| Scope | `run_chord_source`/`run_chord_file` wiring, runtime context threading, governed runtime composition. |
| Runtime surfaces touched | `chord/bootstrap/run_chord.py`, `chorais/runtime/runtime_loop.py`, `chorais/runtime/stage_executor.py`, `chorais/runtime/context_builder.py`, `chorais/runtime/executable_plan.py`, `chorais/execution/hub.py`. |
| Ensemble surfaces touched | None mandatory in this tranche; consumers unchanged. |
| Governance boundaries | Keep hub-governed retrieval and enforcement unchanged; preserve X.M.* frozen contracts and `chord/` language surfaces. |
| Expected outputs | Real runtime stack assembly in bootstrap path; deterministic runtime result contract preserved. |
| Preconditions | X.10.N-1/N-2 complete; hub/discovery path stable; existing tests green. |
| Postconditions | Bootstrap execution reaches real stage execution path under governance checks. |
| Reconciliation criteria | No synthetic placeholder stage outputs on hot path; deterministic ordering and replay invariants unchanged. |

## X.11.2 - Scena Execution Engine

| Field | Details |
|---|---|
| Mission | Introduce explicit scena graph execution path under runtime loop. |
| Scope | Graph/node scheduling, stage-kind dispatch, scena lifecycle-safe execution envelope integration. |
| Runtime surfaces touched | `chorais/runtime/scena_runtime.py`, `chorais/runtime/assembly_executor.py`, `chorais/runtime/runtime_loop.py`, `chorais/scena/registry.py`. |
| Ensemble surfaces touched | None required; optional observer hooks only. |
| Governance boundaries | Lifecycle contract from ADR-0058 remains authoritative; no scena lifecycle semantic rewrite. |
| Expected outputs | Deterministic node execution ordering and clear stage dispatch boundaries. |
| Preconditions | X.11.1 complete; executable plan supplies required stage metadata. |
| Postconditions | Scena nodes execute through canonical runtime engine with lifecycle-compatible state handling. |
| Reconciliation criteria | Graph execution traces deterministic and replayable; lifecycle states remain contract-compliant. |

## X.11.3 - Provider Invocation Engine

| Field | Details |
|---|---|
| Mission | Activate real provider invocation from scena/runtime stages. |
| Scope | Provider resolution, model resolution, prompt shaping, provider adapter invocation and fallback handling. |
| Runtime surfaces touched | `chorais/runtime/provider_runtime.py`, `chorais/runtime/provider_adapter.py`, `chorais/runtime/persona_executor.py`, `chorais/providers/registry.py`, `chorais/provider/backend/interface.py`. |
| Ensemble surfaces touched | None directly; diagnostics/snapshot consumption later. |
| Governance boundaries | Provider admissibility must pass governance/security/precedence/provenance checks in hub path. |
| Expected outputs | Real provider responses bound into runtime outputs; deterministic fallback chain where configured. |
| Preconditions | X.11.1 and X.11.2 complete; provider entries available in runtime hub. |
| Postconditions | Provider calls execute in hot path with typed request/response boundaries. |
| Reconciliation criteria | Provider invocation traces and outputs stable across replay with deterministic fixtures. |

## X.11.4 - Memory Invocation Engine

| Field | Details |
|---|---|
| Mission | Activate memory read/write/search/delete operations in stage invocation flow. |
| Scope | Invocation dispatch to memory adapter, memory delta capture, bindable outputs. |
| Runtime surfaces touched | `chorais/runtime/memory_adapter.py`, `chorais/runtime/stage_executor.py`, `chorais/memory/registry.py`, `chorais/runtime/persona_executor.py`. |
| Ensemble surfaces touched | None directly. |
| Governance boundaries | Memory backends must resolve through hub-enforced registry entries and policy checks. |
| Expected outputs | Deterministic memory operations and invocation-level bindings for downstream nodes. |
| Preconditions | X.11.1 and X.11.2 complete; memory backends registered and admissible. |
| Postconditions | Memory invocation becomes first-class operation in hot path. |
| Reconciliation criteria | Memory deltas and outputs replay deterministically; governance violations fail closed. |

## X.11.5 - Pipe Transform Engine

| Field | Details |
|---|---|
| Mission | Execute runtime pipe transforms on dynamic invocation data. |
| Scope | Pipe-chain application, type checks/coercion boundaries, transform diagnostics. |
| Runtime surfaces touched | `chorais/runtime/stage_executor.py`, `chorais/pipes/registry.py`, optional `chorais/runtime/pipe_transform.py`. |
| Ensemble surfaces touched | None directly. |
| Governance boundaries | Pipe resolution and compatibility checks remain hub-governed; no bypass around policy gates. |
| Expected outputs | Deterministic transform outcomes for runtime values across node boundaries. |
| Preconditions | X.11.3 and X.11.4 produce bindable runtime values. |
| Postconditions | Pipe chains execute in-order with deterministic results. |
| Reconciliation criteria | Transform output matches golden fixtures; type and policy failures produce structured diagnostics. |

## X.11.6 - Dataflow Engine

| Field | Details |
|---|---|
| Mission | Implement typed node-to-node and invocation-to-invocation dataflow. |
| Scope | Binding contract, output aliases, value lookup rules, deterministic ordering of dependency resolution. |
| Runtime surfaces touched | `chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chorais/runtime/executable_plan.py`, `chorais/runtime/stage_executor.py`. |
| Ensemble surfaces touched | None directly. |
| Governance boundaries | No language grammar/semantic contract break; deterministic and policy-safe data movement only. |
| Expected outputs | Typed dataflow graph with explicit bindable outputs and deterministic resolution. |
| Preconditions | X.11.2 through X.11.5 complete. |
| Postconditions | Multi-step scena flows can consume prior stage/provider/memory outputs safely. |
| Reconciliation criteria | Scenario-chain execution passes with stable bindings and no nondeterministic leakage. |

## X.11.7 - Deterministic Output Binding

| Field | Details |
|---|---|
| Mission | Guarantee deterministic binding of execution outputs to scena variables and return payloads. |
| Scope | Output key normalization, binding precedence, replay-equivalent emission ordering. |
| Runtime surfaces touched | `chorais/runtime/stage_executor.py`, `chorais/runtime/runtime_result.py` (or equivalent), `chorais/runtime/runtime_loop.py`. |
| Ensemble surfaces touched | CLI/LSP consumers read deterministic outputs via snapshot/results. |
| Governance boundaries | Binding logic cannot bypass governance or precedence decisions made upstream. |
| Expected outputs | Stable output envelopes for runtime APIs and tool consumers. |
| Preconditions | X.11.6 dataflow contract active. |
| Postconditions | Identical inputs + registry state yield identical output binding envelopes. |
| Reconciliation criteria | Replay tests confirm exact output equivalence and ordering invariants. |

## X.11.8 - Execution Provenance Chain

| Field | Details |
|---|---|
| Mission | Emit execution provenance chain and unify with registry provenance context. |
| Scope | Stage/invocation/provider/memory provenance events, merge/attachment strategy, replay validation hooks. |
| Runtime surfaces touched | `chorais/runtime/provenance_chain.py`, `chorais/runtime/provenance_lifecycle.py`, `chorais/registry_provenance_attacher.py`, `chorais/runtime/stage_executor.py`. |
| Ensemble surfaces touched | Snapshot consumers visualize provenance, not author it. |
| Governance boundaries | Provenance policy invariants and merge semantics from X.6.9 remain binding. |
| Expected outputs | Auditable, deterministic provenance chain per execution run. |
| Preconditions | X.11.3 through X.11.7 complete. |
| Postconditions | Runtime outputs include provenance references suitable for replay/audit. |
| Reconciliation criteria | Provenance replay checks pass; no provenance-policy violations. |

## X.11.9 - Hub Snapshot API (Full Version)

| Field | Details |
|---|---|
| Mission | Provide authoritative full runtime snapshot for registry/workspace/plugin-effective state. |
| Scope | Snapshot schema, category coverage, precedence outcomes, diagnostics/provenance attachments. |
| Runtime surfaces touched | `chorais/execution/hub.py`, `chorais/workspace/registry.py`, `chorais/execution/discovery.py`, snapshot export surface (new/extended). |
| Ensemble surfaces touched | `ensemble/lsp/hub_snapshot.py`, `ensemble/cli/*` consumers updated to authoritative export. |
| Governance boundaries | Snapshot must reflect policy outcomes, never bypass policy evaluation. |
| Expected outputs | Canonical hub snapshot contract consumed by CLI and LSP. |
| Preconditions | X.10.N-3 workspace alignment APIs present; X.11.8 provenance chain available. |
| Postconditions | CLI/LSP use runtime-authoritative snapshot, replacing temporary bridge behavior. |
| Reconciliation criteria | Tooling state equals runtime effective state across categories and overlays. |

## X.11.10 - Execution Diagnostics

| Field | Details |
|---|---|
| Mission | Emit structured, actionable execution diagnostics across runtime failures. |
| Scope | Error taxonomy, stage/provider/memory/pipe/dataflow failure payloads, boundary diagnostics integration. |
| Runtime surfaces touched | `chorais/runtime/stage_executor.py`, `chorais/runtime/runtime_loop.py`, `chorais/execution/hub.py`, diagnostics models. |
| Ensemble surfaces touched | `ensemble/cli` and `ensemble/lsp` diagnostics rendering adapters. |
| Governance boundaries | Diagnostics must preserve fail-closed policy and avoid leaking sensitive policy internals. |
| Expected outputs | Deterministic structured diagnostics suitable for CLI, LSP, and test assertions. |
| Preconditions | X.11.1 through X.11.9 in place. |
| Postconditions | Execution failure states are observable with boundary-aware codes and metadata. |
| Reconciliation criteria | Golden/dark tests validate taxonomy stability and failure-mode coverage. |

## X.11.11 - CLI Execution Integration

| Field | Details |
|---|---|
| Mission | Integrate real execution lane and diagnostics into CLI flows. |
| Scope | command wiring for execution path, snapshot views, diagnostics and reconciliation output. |
| Runtime surfaces touched | runtime execution API and hub snapshot export endpoints. |
| Ensemble surfaces touched | `chorais/cli/main.py`, `ensemble/cli/main.py`, compatibility shims as needed. |
| Governance boundaries | CLI cannot expose execution bypass paths; must respect strict runtime enforcement. |
| Expected outputs | CLI commands execute/inspect real runtime lane deterministically. |
| Preconditions | X.11.9 and X.11.10 complete. |
| Postconditions | CLI visibility and behavior align with runtime-authoritative state. |
| Reconciliation criteria | CLI integration tests pass for golden and dark execution paths. |

## X.11.12 - LSP Execution Integration

| Field | Details |
|---|---|
| Mission | Integrate real execution lane state and diagnostics into LSP server behavior. |
| Scope | snapshot consumption, execution metadata surfaces, diagnostics mapping, completion/symbol alignment. |
| Runtime surfaces touched | hub snapshot full export and execution diagnostics payloads. |
| Ensemble surfaces touched | `ensemble/lsp/server.py`, `ensemble/lsp/hub_snapshot.py`, `ensemble/lsp/metadata_extractors.py`. |
| Governance boundaries | LSP remains read-oriented consumer and must not mutate runtime authoritative state. |
| Expected outputs | editor views reflect true effective runtime state and execution diagnostics. |
| Preconditions | X.11.9 and X.11.10 complete. |
| Postconditions | LSP outputs are aligned with runtime snapshots and execution events. |
| Reconciliation criteria | LSP golden/dark tests validate parity with runtime state. |

## X.11.13 - Golden/Dark Execution Test Suite

| Field | Details |
|---|---|
| Mission | Formalize regression envelope for hot execution lane. |
| Scope | golden execution scenarios, dark governance/security/precedence violations, provider/memory integration tests, CLI/LSP tests. |
| Runtime surfaces touched | runtime loop, stage executor, provider/memory/pipe/dataflow engines, provenance and diagnostics surfaces. |
| Ensemble surfaces touched | CLI/LSP integration test fixtures and assertions. |
| Governance boundaries | dark tests must validate fail-closed behavior for policy violations. |
| Expected outputs | deterministic and policy-safe test corpus proving X.11 behavior. |
| Preconditions | X.11.1 through X.11.12 complete or feature-flagged where needed. |
| Postconditions | full X.11 behavior covered by repeatable automated evidence. |
| Reconciliation criteria | required X.11 test matrix green with deterministic replay assertions. |

## X.11.14 - X.11 Reconciliation and Freeze Manifest

| Field | Details |
|---|---|
| Mission | Reconcile all X.11 objectives and publish freeze manifest for transition to X.12. |
| Scope | objective audit, policy boundary audit, invariants audit, test evidence summary, manifest/hash publication. |
| Runtime surfaces touched | snapshot/provenance/replay evidence exporters and reconciliation tooling. |
| Ensemble surfaces touched | docs/reporting consumers and operational readouts. |
| Governance boundaries | freeze artifact must confirm no forbidden frozen-surface violations. |
| Expected outputs | X.11 closure report and freeze manifest capturing effective runtime execution baseline. |
| Preconditions | X.11.13 complete and all reconciliation gates evaluated. |
| Postconditions | X.11 lane is closure-ready and X.12 dependency contract is explicit. |
| Reconciliation criteria | all checklist gates satisfied and freeze manifest published with deterministic evidence. |

## Reconciliation Matrix (Cross-Tranche)

| Gate | Evidence Source |
|---|---|
| Governance boundaries preserved | Governance dark tests + hub diagnostics |
| Deterministic output/replay preserved | Replay tests + deterministic output fixtures |
| Loader->hub->execution alignment preserved | Hub snapshot parity checks in CLI/LSP tests |
| Provenance chain complete | Provenance chain assertions and replay checks |
| Full X.11 objective coverage | Tranche checklist and closure manifest |

## Code Reference Index (Execution-Facing)

- `chord/bootstrap/run_chord.py`
- `chorais/runtime/runtime_loop.py`
- `chorais/runtime/stage_executor.py`
- `chorais/runtime/executable_plan.py`
- `chorais/runtime/provider_runtime.py`
- `chorais/runtime/persona_executor.py`
- `chorais/runtime/cluster_executor.py`
- `chorais/runtime/memory_adapter.py`
- `chorais/pipes/registry.py`
- `chorais/execution/hub.py`
- `chorais/workspace/registry.py`
- `ensemble/lsp/hub_snapshot.py`
- `ensemble/lsp/server.py`
- `chorais/cli/main.py`
- `ensemble/cli/main.py`
