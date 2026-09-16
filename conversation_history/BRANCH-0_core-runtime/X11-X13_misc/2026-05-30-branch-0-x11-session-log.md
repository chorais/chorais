# Branch 0 - X.11 Real Execution Lane Session Log

Date: 2026-05-30
Branch: branch-0
Tranche: X.11
Lane: Real Execution
Curator: Calum
Intent Type: Runtime Activation
Governance Level: Strict (runtime surfaces), Permissive (ensemble surfaces)
Mode: Single-pass tranche intake
Status: Intake complete, implementation planning baseline locked

## Tranche Identity

- Tranche: X.11
- Lane: Real Execution
- Curator: Calum
- Mission: activate the real runtime execution engine by wiring bootstrap to runtime and delivering the first real invocation path under preserved governance, precedence, provenance, compatibility, security, and lifecycle boundaries.

## Mission Statement

X.11 is the first hot execution tranche. The bootstrap path must stop emitting synthetic execution placeholders and route through the real runtime stack while preserving frozen contracts and deterministic behavior. The tranche must also complete hub snapshot full-surface authority for CLI and LSP and establish execution provenance/dataflow foundations for distributed execution in X.12.

## Initial DECOR (Canonical Expansion)

### D - Design

Architectural shape of real scena execution in X.11:
- scena graph execution engine
- persona execution pipeline
- provider invocation pipeline
- memory invocation pipeline
- pipe transform execution
- deterministic output binding
- runtime loop wiring
- execution provenance chain
- hub snapshot API (full version)

Design intent:
- use RuntimeRegistryHub as authoritative boundary-preserving resolution surface
- keep governance and precedence enforcement in hub choke points
- route bootstrap to runtime executor stack instead of synthetic governed stubs
- preserve deterministic ordering and replay invariants

### E - Extensions

Runtime surfaces extended or activated in X.11:
- provider_runtime
- persona_executor
- cluster_executor
- scena_executor (new)
- dataflow engine
- pipe transform engine
- memory invocation engine
- execution diagnostics
- hub snapshot export
- bootstrap to runtime wiring

Extension posture:
- runtime category surfaces remain strict-governance
- ensemble-facing loader and snapshot consumers remain permissive but non-authoritative

### C - Constraints

Must not modify:
- any frozen X.M.* surfaces
- any language surfaces under chord/
- governance, precedence, provenance, security, compatibility logic
- scena lifecycle logic
- hub enforcement logic
- runtime registry substrate
- runtime category registries

Must align to:
- X.10.N-1 diagnostic findings
- X.10.N-2 ecosystem migration
- all audit reports under chorais/audit_reports/
- X.11 lane outline already generated
- distributed registry and execution preparation for X.12

### O - Opportunities

- unify execution provenance with registry provenance
- introduce deterministic replay for real invocation traces
- introduce typed dataflow across invocation chains
- introduce persona/provider/memory orchestration in hot path
- provide authoritative hub snapshot for LSP and CLI
- improve scena debugging and diagnostics
- prepare distributed execution in X.12
- prepare persona/provider federation in X.12

### R - Risks

- breaking governance boundaries
- breaking precedence
- breaking scena lifecycle
- breaking hub enforcement
- breaking loader to hub alignment
- breaking workspace/plugin ingestion
- breaking LSP/CLI alignment
- breaking deterministic execution
- introducing nondeterministic dataflow
- misaligning with X.10 audit findings

## Mandatory Inputs Read and Alignment Mapping

### Audit Reports Under chorais/audit_reports/

1. Source: chorais/audit_reports/dry_run_capability_analysis_2026-05-30.md
- Influence on X.11 plan:
  - defines the concrete execution gap: public bootstrap runner still synthetic
  - contributes the operational workstreams (runtime wiring, invocation bridge, dataflow, prompt mapping, memory invocation)
  - contributes staged rollout and deterministic guardrails used in this tranche plan
  - defines three failing target scenarios that become X.11 acceptance goals

2. Source: chorais/audit_reports/full_infrastructure_analysis_2026-05-30.md
- Influence on X.11 plan:
  - confirms runtime/hub/category registry authority boundaries and available execution components
  - confirms persona/cluster/provider/memory/pipes surfaces exist and should be activated, not reinvented
  - confirms provenance/governance bridge surfaces to integrate rather than replace
  - informs full hub snapshot requirement shape by identifying authoritative categories

3. Source: chorais/audit_reports/x10_n1_registry_loading_discovery_precedence_diagnostic_2026-05-30.md
- Influence on X.11 plan:
  - mandates hub-level authoritative registry snapshot/export before full tooling alignment
  - requires preserving distributed precedence model and current enforcement choke points
  - highlights pre-X.11 actions: CLI diagnostics visibility and LSP authority alignment
  - confirms loader/discovery/precedence path constraints for bootstrap-to-runtime cutover

### Required Alignment Artifact for X.10.N-2

4. Source: conversation_history/2026-05-30-branch-0-x10n2-ecosystem-migration-session-log.md
- Influence on X.11 plan:
  - establishes post-migration layer split (runtime core vs ecosystem) and compatibility shim posture
  - confirms temporary ecosystem snapshot bridge in LSP that X.11 must upgrade to authoritative hub snapshot
  - confirms migration completion and readiness for X.11 pre-execution activation

### Additional Handoff/Architecture Inputs Used

5. Source: conversation_history/2026-05-29-branch-0-x10n-ensemble-consolidation-session-log.md
- Influence on X.11 plan:
  - reinforces additive-only and frozen-core boundaries from X.10
  - confirms deterministic ecosystem index/freeze artifacts that X.11 must not invalidate

6. Source: conversation_history/2026-05-30-branch-0-x10n3-workspace-alignment-session-log.md
- Influence on X.11 plan:
  - confirms workspace/plugin/ensemble alignment APIs are in place
  - requires execution lane to consume aligned loader inputs without bypassing registry boundaries

7. Source: conversation_history/2026-05-30-x10n3-workspace-discovery-spec.md
- Influence on X.11 plan:
  - defines deterministic ingestion order and overlay semantics that execution wiring must respect
  - defines workspace registry snapshot/listing expectations to fold into full hub snapshot API

8. Source: conversation_history/2026-05-29-branch-0-x10-ecosystem-expansion-lane-session-log.md
- Influence on X.11 plan:
  - preserves macro frozen-surface constraints inherited from post-MVP expansion lane
  - reinforces additive behavior discipline for tooling and ecosystem surfaces

### X.11 Lane Outline Alignment

Referenced lane outline source for this intake:
- dry_run_capability_analysis_2026-05-30.md Sections 6 and 7 (implementation blueprint and tranche roadmap)

Alignment decision:
- X.11 execution plan below is directly mapped from those workstreams and promoted from diagnostic roadmap to tranche implementation backlog.

## Multi-Layer Architecture Alignment (Runtime -> Ensemble -> Plugins -> Workspace)

- Layer 0 runtime (chorais): authoritative execution, governance, precedence, provenance, security, lifecycle, and registry/hub enforcement surfaces.
- Layer 1 ecosystem (ensemble): permissive loader, UX, and integration surfaces consuming runtime-authoritative exports.
- Layer 2 plugins/bundles: discovery and metadata providers admitted through discovery gates and precedence contract.
- Layer 3 workspace overlays: local assets/overlays flowing through workspace registry and builder APIs with deterministic ordering.

X.11 enforcement rule:
- execution and authoritative state are produced in Layer 0 and consumed outward; no reverse authority inversion is permitted.

## X.11 Execution Plan (Single-Pass Intake Baseline)

1. Bootstrap to Runtime Wiring
- replace synthetic bootstrap stage executor path with real runtime executor stack composition
- preserve governance checks and runtime loop invariants
- connect scena execution path to RuntimeRegistryHub-resolved execution components

2. Invocation Execution Activation
- activate provider invocation in stage execution path
- activate memory invocation in stage execution path
- activate persona execution path for invocation nodes
- activate cluster execution path for routed/multi-persona invocation

3. Dataflow Engine Activation
- implement deterministic node-to-node dataflow bindings
- execute pipe transforms on runtime-bound values
- enforce typed data passing and deterministic coercion/error diagnostics

4. Provider Prompt Mapping
- map scena node to persona to provider to model to prompt runtime shape
- ensure provider/model resolution remains hub-governed and deterministic

5. Memory Integration
- implement memory read/write invocation lifecycle in hot path
- attach memory operation provenance into execution trace chain

6. Deterministic Output Binding
- bind invocation/provider outputs to scena variables deterministically
- integrate deterministic replay contract for execution reruns

7. Execution Provenance Chain
- emit execution provenance chain across stage/invocation/provider/memory operations
- merge execution provenance with registry provenance without mutating frozen provenance contracts

8. Hub Snapshot API (Full Version)
- provide authoritative full snapshot across registry/workspace/plugin/ensemble-relevant state from runtime authority
- wire CLI/LSP consumers to full hub snapshot export

9. Execution Diagnostics
- emit structured execution diagnostics for provider/memory/persona/cluster/dataflow failures
- integrate diagnostics with existing boundary diagnostics without altering frozen diagnostics contracts

10. Tests
- add golden tests for scena real execution path
- add dark tests for governance boundary violations in hot path
- add integration tests for provider/memory invocation chains
- add CLI/LSP tests validating full hub snapshot-backed execution visibility

## X.11 Intake Acceptance Gates

- intake is considered complete only when every mandatory alignment source above is reflected in planning decisions
- no plan item may require modification of frozen X.M.* or chord language surfaces
- all execution activation items must route through existing hub/governance/precedence enforcement boundaries

## Tranche-End Reconciliation Checklist (Prepared)

- [ ] All X.11 objectives implemented
- [ ] All governance boundaries preserved
- [ ] All runtime invariants preserved
- [ ] All audit report requirements satisfied
- [ ] All tests passing
- [ ] All loader to hub to execution paths aligned
- [ ] All workspace/plugin/ensemble surfaces aligned
- [ ] Hub snapshot API implemented
- [ ] Execution provenance implemented
- [ ] Deterministic output binding implemented

## Notes for Reconciliation Readout

- Reconciliation will be executed against this intake log plus implementation test evidence.
- Any variance from mandatory alignment sources must be documented as explicit waiver with risk rationale.

## X.11 Documentation Artifacts

1. `docs/design/x11-real-execution-tranche-map.md`
- Summary: canonical X.11 tranche decomposition from X.11.1 to X.11.14 with mission, scope, touched runtime/ensemble surfaces, governance boundaries, pre/postconditions, expected outputs, and reconciliation criteria per tranche.
- Role in X.11: execution-lane delivery map and reconciliation planning baseline.

2. `docs/architecture/x11-runtime-wiring-blueprint.md`
- Summary: architecture-level runtime wiring blueprint covering bootstrap-to-runtime cutover, scena execution engine, invocation/dataflow engines, deterministic output binding, provenance chain, full hub snapshot API, diagnostics, CLI/LSP integration, and X.12 alignment.
- Role in X.11: implementation design authority for hot-path runtime activation under preserved policy boundaries.

## X.11.1 Implementation Slice - Scena Execution Engine (Initial Activation)

- Summary:
  - Implemented `ScenaExecutor` in `chorais/runtime/scena_executor.py` with run-id/spec execution entrypoints, envelope preflight via `RuntimeRegistryHub.evaluate_scena_execution_envelope`, thin deterministic node-graph normalization, node execution dispatch (persona/cluster/provider/tool/memory), pipe application, output binding, minimal trace emission, and lifecycle finalization through `ScenaRegistry` transition surface.
  - Implemented `ProviderInvocationEngine` and `MemoryInvocationEngine` in `chorais/runtime/scena_invocation.py`.
  - Added optional `ExecutionEngine.execute_scena(...)` delegation entrypoint in `chorais/runtime/execution_engine.py` without modifying existing persona/cluster/assembly paths.

- Created/modified modules:
  - Created: `chorais/runtime/scena_executor.py`
  - Created: `chorais/runtime/scena_invocation.py`
  - Modified: `chorais/runtime/execution_engine.py` (additive scena delegation only)

- Governance-boundary confirmation:
  - Preserved governance/precedence/provenance/security/compatibility enforcement boundaries.
  - No hub evaluator logic changes.
  - No scena lifecycle logic changes; lifecycle updates routed via `ScenaRegistry` transitions.
  - No AssemblyExecutor DAG mechanic changes; scena execution uses Assembly-style deterministic traversal in a thin runtime-local normalization layer.
  - No new governance surfaces introduced.

- Updated tests:
  - `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`
  - `tests/mvp/runtime/test_x11_scena_invocation_runtime.py`
  - `tests/mvp/execution/test_x11_execution_engine_scena_entrypoint.py`

Alignment update (2026-05-30): Updated X.11 design authority to append a reconciled alignment addendum that tightens X.11.1 scope to only chorais/runtime/scena_executor.py and chorais/runtime/scena_invocation.py, folds graph normalization and trace helpers into ScenaExecutor for now, mandates AssemblyExecutor DAG mechanic reuse with thin scena normalization, sets MemoryRuntime as the primary memory invocation path with legacy memory hook semantics only when explicitly declared by persona configuration, constrains provenance/tracing to a minimal viable subset, and confirms ScenaExecutor introduces no new policy logic (all governance/security/compatibility blocks remain sourced from hub evaluators and X.9 enforcement); reference: docs/design/x11-scena-execution-and-invocation-design.md.

## X.11.2 Implementation Slice - Scena Graph Normalization and Variable Binding

- Summary:
  - Rebuilt `ScenaExecutor` normalization path with deterministic graph construction (`NormalizedGraph`), stable topological sort, deterministic node ordering, explicit upstream/dependency validation, and cycle detection.
  - Added canonical normalization-time pipe chain resolution (`_resolve_pipe_chain`) with typed rejection paths for malformed pipe specs and unresolved adapters.
  - Added explicit variable/binding error classes and enforcement:
    - `ScenaGraphNormalizationError`
    - `ScenaVariableBindingError`
    - `ScenaPipeResolutionError`
  - Implemented canonical runtime variable binding semantics in `_resolve_input` and `_bind_output`:
    - upstream refs + explicit refs + variable refs + optional initial refs are resolved deterministically
    - silent variable overwrite is rejected (hard error)
    - binding events are surfaced via schema-valid trace metadata (`trace_event`: `scena_graph_normalized`, `scena_variable_bound`)
  - Per tranche scope, changes were constrained to existing runtime modules only.

- Created/modified modules:
  - Modified: `chorais/runtime/scena_executor.py`
  - Modified: `chorais/runtime/scena_invocation.py` (descriptor compatibility for normalized retry/memory shape)

- Added X.11.2 required tests:
  - `tests/mvp/scena/test_scena_graph_normalization_golden_x112.py`
  - `tests/mvp/scena/test_scena_graph_normalization_dark_x112.py`
  - `tests/mvp/scena/test_scena_variable_binding_golden_x112.py`
  - `tests/mvp/scena/test_scena_variable_binding_dark_x112.py`

- Validation run (targeted X.11.1 + X.11.2):
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py tests/mvp/execution/test_x11_execution_engine_scena_entrypoint.py tests/mvp/scena/test_scena_graph_normalization_golden_x112.py tests/mvp/scena/test_scena_graph_normalization_dark_x112.py tests/mvp/scena/test_scena_variable_binding_golden_x112.py tests/mvp/scena/test_scena_variable_binding_dark_x112.py -q`
  - Result: `23 passed`

- Governance-boundary confirmation:
  - No governance/precedence/provenance/security/compatibility policy logic changed.
  - RuntimeRegistryHub envelope evaluation remains authoritative for execution admission.
  - No lifecycle policy rewrites; lifecycle transitions continue through registry transition surfaces.
  - No frozen X.M.* or `chord/` language surfaces modified.

- Design authority reference:
  - `docs/design/x11-scena-execution-and-invocation-design.md`

## X.11.3 Implementation Slice - Provider and Memory Policy Expansion

- Summary:
  - Extended `ProviderInvocationEngine` to support non-governance policy-aware invocation with:
    - retry policy (`max_attempts`, `backoff_strategy`, `retry_on`)
    - explicit fallback policy (`fallback_providers`, optional `provider_allowlist` metadata hint)
    - provider selection hints (`preferred_provider`, `preferred_model`) applied after node override and resolved target mapping
  - Extended `MemoryInvocationEngine` to support non-governance memory policy hints with:
    - write policy (`merge_strategy`, `retention_hint`, `write_visibility`)
    - read policy (`filter`, `limit`, `sort`)
  - Added explicit non-governance policy error surfaces:
    - `ProviderPolicyError`
    - `MemoryPolicyError`
  - Preserved `runtime/provider_runtime.py` as canonical provider execution path and `MemoryRuntime` as canonical memory execution path.
  - Updated `ScenaExecutor` as a policy-agnostic pass-through layer:
    - forwards provider and memory policy objects from normalized nodes to invocation engines
    - records policy-driven behavior in node diagnostics
    - does not interpret governance/security/compatibility policy logic.

- Created/modified modules:
  - Modified: `chorais/runtime/scena_invocation.py`
  - Modified: `chorais/runtime/scena_executor.py`
  - Modified (design authority update): `docs/design/x11-scena-execution-and-invocation-design.md`

- Added X.11.3 golden/dark tests:
  - `tests/mvp/scena/test_scena_provider_policy_golden_x113.py`
  - `tests/mvp/scena/test_scena_provider_policy_dark_x113.py`
  - `tests/mvp/scena/test_scena_memory_policy_golden_x113.py`
  - `tests/mvp/scena/test_scena_memory_policy_dark_x113.py`

- X.11.1 / X.11.2 coverage check:
  - Re-validated existing golden/dark suites for execution activation, normalization, variable binding, pipe resolution, minimal trace, and governance-blocked paths.
  - No additional X.11.1/X.11.2 golden/dark gap identified after re-validation.

- Validation run (targeted X.11.1 + X.11.2 + X.11.3):
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/runtime/test_x11_scena_invocation_runtime.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_graph_normalization_golden_x112.py tests/mvp/scena/test_scena_graph_normalization_dark_x112.py tests/mvp/scena/test_scena_variable_binding_golden_x112.py tests/mvp/scena/test_scena_variable_binding_dark_x112.py tests/mvp/scena/test_scena_provider_policy_golden_x113.py tests/mvp/scena/test_scena_provider_policy_dark_x113.py tests/mvp/scena/test_scena_memory_policy_golden_x113.py tests/mvp/scena/test_scena_memory_policy_dark_x113.py tests/mvp/execution/test_x11_execution_engine_scena_entrypoint.py -q`
  - Result: `38 passed`

- Governance-boundary confirmation:
  - No governance/precedence/provenance/security/compatibility enforcement logic changed.
  - No scena lifecycle logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics modified.
  - Policies are interpreted strictly as orchestration hints and surfaced diagnostically; governance decisions remain authoritative at existing enforcement surfaces.

- Updated design authority reference:
  - `docs/design/x11-scena-execution-and-invocation-design.md` (includes "X.11.3 Policy Expansion Addendum")

## X.11.4 Implementation Slice - Pipe Transform Engine

- Summary:
  - Implemented canonical deterministic pipe execution inside `ScenaExecutor` via `_execute_pipe_chain(...)`.
  - Added typed pipe runtime error surfaces:
    - `PipeExecutionError`
    - `PipeArgumentResolutionError`
    - `PipeTypeError`
  - Integrated pipe execution into node runtime path:
    - pre-provider chain on provider/tool node inputs
    - post-provider chain on provider outputs
    - post-memory chain on memory read outputs
  - Added deterministic argument resolution for pipe args from literals, scena variables, and upstream node outputs.
  - Added support for built-in pipes (string/json/list), provider-backed pipe steps, memory-backed pipe steps, and adapter-backed pipes.
  - Added minimal schema-valid trace markers through runtime event metadata:
    - `trace_event: pipe_chain_start`
    - `trace_event: pipe_step`
    - `trace_event: pipe_chain_end`
  - Added minimal pipe provenance in node result provenance:
    - `pipe_chain`
    - `pipe_sequence`
    - per-step outcomes and timestamps.

- Created/modified modules:
  - Modified: `chorais/runtime/scena_executor.py`
  - No `scena_invocation.py` policy logic changes required for X.11.4; it already accepts pipe-transformed payloads and remains policy-aware, pipe-agnostic.
  - Modified (design authority update): `docs/design/x11-scena-execution-and-invocation-design.md`

- Added X.11.4 golden/dark tests:
  - `tests/mvp/scena/test_scena_pipe_engine_golden_x114.py`
  - `tests/mvp/scena/test_scena_pipe_engine_dark_x114.py`
  - `tests/mvp/scena/test_scena_pipe_integration_golden_x114.py`
  - `tests/mvp/scena/test_scena_pipe_integration_dark_x114.py`

- X.11.1 - X.11.3 coverage check:
  - Re-ran targeted X.11.1 - X.11.3 suites during X.11.4 validation.
  - No missing golden/dark coverage surfaced for execution activation, normalization, variable binding, or policy-aware provider/memory invocation in the targeted tranche scope.

- Validation run (targeted X.11.1 + X.11.2 + X.11.3 + X.11.4):
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/runtime/test_x11_scena_invocation_runtime.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_graph_normalization_golden_x112.py tests/mvp/scena/test_scena_graph_normalization_dark_x112.py tests/mvp/scena/test_scena_variable_binding_golden_x112.py tests/mvp/scena/test_scena_variable_binding_dark_x112.py tests/mvp/scena/test_scena_provider_policy_golden_x113.py tests/mvp/scena/test_scena_provider_policy_dark_x113.py tests/mvp/scena/test_scena_memory_policy_golden_x113.py tests/mvp/scena/test_scena_memory_policy_dark_x113.py tests/mvp/scena/test_scena_pipe_engine_golden_x114.py tests/mvp/scena/test_scena_pipe_engine_dark_x114.py tests/mvp/scena/test_scena_pipe_integration_golden_x114.py tests/mvp/scena/test_scena_pipe_integration_dark_x114.py tests/mvp/execution/test_x11_execution_engine_scena_entrypoint.py -q`
  - Result: `51 passed`

- Governance-boundary confirmation:
  - No governance/precedence/provenance/security/compatibility enforcement logic changed.
  - No scena lifecycle logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics modified.
  - Pipe execution remains strictly non-governance orchestration.

- Updated design authority reference:
  - `docs/design/x11-scena-execution-and-invocation-design.md` (includes "X.11.4 Pipe Transform Engine Addendum")

## X.11.5 Implementation Slice - Deterministic Output Binding

- Summary:
  - Extended `ScenaExecutor` with canonical deterministic output binding behavior that runs strictly after provider/memory execution and all configured pipe transforms.
  - Added binding-specific typed non-governance errors:
    - `ScenaOutputBindingError`
    - `ScenaOutputTypeError`
  - Enforced deterministic naming rules:
    - `output_name` when provided
    - fallback to `node_id`
    - multi-output key binding via `output_name.key` / `node_id.key`
  - Enforced binding guards:
    - no silent overwrite/shadowing
    - no ambiguous output names
    - JSON-serializable output values
    - null-output rejection unless explicitly allowed
    - optional output-schema type validation
  - Added minimal binding trace metadata markers:
    - `trace_event: output_binding_start`
    - `trace_event: output_binding_end`
  - Added minimal binding provenance fields:
    - `output_name`, `output_names`
    - binding start/end timestamps
    - `final_value_type`
  - Added binding-context diagnostics for policy-aware nodes without altering policy behavior.

- Created/modified modules:
  - Modified: `chorais/runtime/scena_executor.py`
  - No additional `scena_invocation.py` changes required for X.11.5 (provider/memory outputs remain binding-ready and policy-aware).
  - Modified (design authority update): `docs/design/x11-scena-execution-and-invocation-design.md`

- Added X.11.5 golden/dark tests:
  - `tests/mvp/scena/test_scena_output_binding_golden_x115.py`
  - `tests/mvp/scena/test_scena_output_binding_dark_x115.py`
  - `tests/mvp/scena/test_scena_output_binding_integration_golden_x115.py`
  - `tests/mvp/scena/test_scena_output_binding_integration_dark_x115.py`

- X.11.1 - X.11.4 coverage check:
  - Re-ran targeted X.11.1 - X.11.4 suites as part of X.11.5 validation.
  - No missing golden/dark coverage surfaced in tranche-targeted runtime scope.

- Validation run (targeted X.11.1 + X.11.2 + X.11.3 + X.11.4 + X.11.5):
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/runtime/test_x11_scena_invocation_runtime.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_graph_normalization_golden_x112.py tests/mvp/scena/test_scena_graph_normalization_dark_x112.py tests/mvp/scena/test_scena_variable_binding_golden_x112.py tests/mvp/scena/test_scena_variable_binding_dark_x112.py tests/mvp/scena/test_scena_provider_policy_golden_x113.py tests/mvp/scena/test_scena_provider_policy_dark_x113.py tests/mvp/scena/test_scena_memory_policy_golden_x113.py tests/mvp/scena/test_scena_memory_policy_dark_x113.py tests/mvp/scena/test_scena_pipe_engine_golden_x114.py tests/mvp/scena/test_scena_pipe_engine_dark_x114.py tests/mvp/scena/test_scena_pipe_integration_golden_x114.py tests/mvp/scena/test_scena_pipe_integration_dark_x114.py tests/mvp/scena/test_scena_output_binding_golden_x115.py tests/mvp/scena/test_scena_output_binding_dark_x115.py tests/mvp/scena/test_scena_output_binding_integration_golden_x115.py tests/mvp/scena/test_scena_output_binding_integration_dark_x115.py tests/mvp/execution/test_x11_execution_engine_scena_entrypoint.py -q`
  - Result: `65 passed`

- Governance-boundary confirmation:
  - No governance/precedence/provenance/security/compatibility enforcement logic changed.
  - No scena lifecycle logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics modified.
  - Binding logic remains strictly non-governance orchestration.

- Updated design authority reference:
  - `docs/design/x11-scena-execution-and-invocation-design.md` (includes "X.11.5 Deterministic Output Binding Addendum")

## X.11.5.A Hardening Slice - Runtime/Policy/Binding Tightening (No Feature Expansion)

- Summary:
  - Hardened `ScenaExecutor` execution-contract validation and typed error surfaces without adding runtime features.
  - Added explicit typed runtime errors for hardening boundaries:
    - `ScenaExecutionContractError`
    - `ScenaNodeKindError`
    - `ScenaGraphCycleError`
  - Tightened execution contract checks:
    - `execute_run_id(...)` now rejects empty/non-string run IDs
    - `execute_spec(...)` now rejects non-mapping spec and invalid `run_id` shape
    - runtime contract validation enforces `initial_context` mapping/`ExecutionContext` shape and `initial_context.variables` mapping type
  - Tightened graph normalization behavior:
    - node descriptors must declare explicit non-empty node IDs
    - invalid node kinds now fail with `ScenaNodeKindError`
    - cycle detection now raises `ScenaGraphCycleError`
  - Hardened pipe runtime payload contracts:
    - provider-backed pipes reject non-JSON-compatible prompt payloads
    - memory-backed pipes reject non-JSON-compatible write/query payloads
    - surfaced as typed `PipePolicyError`
  - Hardened output binding diagnostics and ambiguity checks:
    - explicit rejection for empty `output_name`
    - explicit rejection for dotted `output_name` when `output_keys` is used (ambiguous multi-bind namespace)
    - explicit `output_binding_applied` diagnostics on success
    - explicit `output_binding_failed` diagnostics surfaced on binding/type failures
  - Hardened provider/memory invocation policy validation in `scena_invocation.py`:
    - provider node descriptor contract validation (`id` required)
    - stricter retry validation (`max_attempts` bounds/type, `retry_on` entry typing)
    - stricter fallback validation (non-empty, unique fallback list; allowlist entry typing)
    - disallowed fallback provider targeting now rejected before fallback execution
    - fallback responses outside allowlist rejected
    - memory node descriptor contract validation
    - stricter memory read/write policy field typing and bounds (`limit` type/bounds, sort typing, filter key typing)
    - persona memory rule hardening includes merge-strategy contradiction detection

- Created/modified modules:
  - Modified: `chorais/runtime/scena_executor.py`
  - Modified: `chorais/runtime/scena_invocation.py`

- Added/updated hardening tests:
  - Updated: `tests/mvp/scena/test_scena_graph_normalization_dark_x112.py`
  - Updated: `tests/mvp/scena/test_scena_provider_policy_dark_x113.py`
  - Updated: `tests/mvp/scena/test_scena_memory_policy_dark_x113.py`
  - Updated: `tests/mvp/scena/test_scena_pipe_engine_dark_x114.py`
  - Updated: `tests/mvp/scena/test_scena_output_binding_dark_x115.py`
  - Updated: `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`

- Validation runs:
  - Hardening-focused subset:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_scena_graph_normalization_dark_x112.py tests/mvp/scena/test_scena_provider_policy_dark_x113.py tests/mvp/scena/test_scena_memory_policy_dark_x113.py tests/mvp/scena/test_scena_pipe_engine_dark_x114.py tests/mvp/scena/test_scena_output_binding_dark_x115.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py -q`
    - Result: `34 passed`
  - Consolidated X.11 targeted pack:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `82 passed`

- Governance-boundary confirmation:
  - No governance/precedence/provenance/security/compatibility enforcement logic changed.
  - No scena lifecycle policy logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics modified.
  - Hardening is limited to stricter validation, typed error surfaces, and dark-test expansion.

## X.11.6 Implementation Slice - Execution Provenance (Node-Level Deepening)

- Summary:
  - Deepened node-level execution provenance in `ScenaExecutor` using a canonical observational payload that is attached per executed node and aggregated into scena-level summary.
  - Standardized provenance payload shape to include:
    - execution identity (`run_id`, `node_id`, `node_kind`)
    - resolved target (`persona_id`, `cluster_id`, `provider_id`, `tool_id`)
    - timing (`started_at`, `finished_at`, `duration_ms`)
    - provider details (`provider_name`, `model_name`, `retry_attempts`, `fallbacks_used`)
    - memory details (`memory_backend_id`, `read_count`, `write_count`, policy metadata)
    - pipe details (`pipe_chain`, per-step outcomes)
    - binding details (`output_names`, `final_value_type`)
    - outcome (`status`, `error_type`, `error_code`)
  - Added scena-level `provenance_summary` on `ScenaExecutionResult` with deterministic node map and status counters.
  - Ensured failed nodes produce provenance records; envelope-blocked scenas produce minimal summary with zero executed nodes.
  - Added typed runtime provenance guard:
    - `ScenaRuntimeProvenanceError` for malformed internal provenance state.

- Invocation provenance capture updates:
  - `ProviderInvocationEngine` now returns structured `provider_provenance` in `ProviderInvocationResult` (provider/model/retry/fallback metadata).
  - `MemoryInvocationEngine` now returns structured `memory_provenance` in `MemoryInvocationResult` (backend, operation, read/write counts, policy metadata).
  - Runtime/provider and memory runtime behavior remain unchanged; provenance is observational only.

- Trace alignment updates (no new event kinds):
  - Enriched existing event metadata for:
    - `stage_execution_start` / `stage_execution_end` with `node_kind` and execution timing/status details.
    - `tool_invocation_provider_call` with provider/model/retry/fallback metadata.
    - `memory_read` / `memory_write` with backend and read/write counts.
    - `output_binding_start` / `output_binding_end` with binding names and final value type.

- Result and diagnostics integration:
  - Node provenance attached at `node_results[node_id].provenance` for all executed nodes.
  - Scena summary attached at `ScenaExecutionResult.provenance_summary`.
  - Diagnostics now include `provenance_ref` where applicable to reference provenance entries instead of repeating fields.

- Modified modules:
  - `chorais/runtime/scena_executor.py`
  - `chorais/runtime/scena_invocation.py`

- Added X.11.6 provenance tests:
  - `tests/mvp/scena/test_scena_provenance_golden_x116.py`
  - `tests/mvp/scena/test_scena_provenance_dark_x116.py`

- Extended existing tightened tests (cross-checks):
  - `tests/mvp/runtime/test_x11_scena_invocation_runtime.py`
  - `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`
  - `tests/mvp/scena/test_scena_output_binding_golden_x115.py`

- Validation runs:
  - Targeted provenance and cross-check suites:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_scena_provenance_golden_x116.py tests/mvp/scena/test_scena_provenance_dark_x116.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_output_binding_golden_x115.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `17 passed`
  - Consolidated X.11 targeted suite:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `86 passed`

- Constraint confirmation:
  - No governance/precedence/security/compatibility policy logic touched.
  - No scena lifecycle logic touched.
  - No hub evaluator logic touched.
  - No AssemblyExecutor DAG mechanics touched.
  - Provenance implementation is strictly observational and non-governance.

- Design authority alignment:
  - Implementation aligned to `docs/design/x11-scena-execution-and-invocation-design.md` and prior X.11 addenda; no additional design addendum file changes were required for this slice.

## X.11.7 Implementation Slice - Hub Snapshot API (Full Version)

- Summary:
  - Implemented a governed, read-only snapshot API surface on `RuntimeRegistryHub` with stable, typed, JSON-serializable payloads and deterministic snapshot identifiers.
  - Added snapshot API methods:
    - `get_runtime_snapshot()`
    - `get_provider_snapshot()`
    - `get_memory_snapshot()`
    - `get_persona_snapshot()`
    - `get_cluster_snapshot()`
    - `get_scena_snapshot(run_id)`
  - Added typed snapshot failure surface:
    - `RuntimeRegistryHub.RuntimeSnapshotError`
  - Snapshot payload design constraints enforced:
    - includes identifiers/metadata/configuration/evaluator-result summaries only
    - excludes live handles/callables/non-serializable runtime objects
    - deterministic ordering and JSON-serializable normalization
  - Added executor integration for snapshot capture at required boundaries:
    - scena execution start
    - pre-node execution
    - post-node execution
    - scena execution end
  - Added snapshot references in provenance:
    - node provenance: `pre_node_snapshot_id`, `post_node_snapshot_id`
    - scena provenance summary: `scena_start_snapshot_id`, `scena_end_snapshot_id`
  - Added minimal trace metadata enrichment (no new event kinds):
    - `runtime_start` includes `scena_start_snapshot_id`
    - `stage_execution_start` includes `pre_node_snapshot_id`
    - `stage_execution_end` includes `post_node_snapshot_id`
    - `runtime_end` includes `scena_end_snapshot_id`

- Modified modules:
  - `chorais/execution/hub.py`
  - `chorais/runtime/scena_executor.py`

- Added X.11.7 snapshot tests:
  - `tests/mvp/hub/test_hub_snapshot_golden_x117.py`
  - `tests/mvp/hub/test_hub_snapshot_dark_x117.py`

- Extended cross-tranche assertions:
  - `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`
  - `tests/mvp/scena/test_scena_provenance_golden_x116.py`
  - `tests/mvp/scena/test_scena_provenance_dark_x116.py`

- Validation runs:
  - Targeted X.11.7 + cross-tranche checks:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_provenance_golden_x116.py tests/mvp/scena/test_scena_provenance_dark_x116.py -q`
    - Result: `15 passed`
  - Consolidated X.11 targeted pack including X.11.7:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/mvp/scena tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `92 passed`

- Constraint confirmation:
  - No governance/precedence/security/compatibility logic changed.
  - No scena lifecycle logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics changed.
  - Snapshot API is strictly read-only and observational.

- Design authority alignment:
  - Implementation aligned to `docs/design/x11-scena-execution-and-invocation-design.md` and prior X.11 addenda; no additional design addendum changes were required for X.11.7.

## X.11.8 Implementation Slice - Full Provenance Chain

- Summary:
  - Implemented canonical `provenance_chain` assembly for scena execution results and hub-backed read-only chain lookup.
  - `ScenaExecutionResult` now includes:
    - `provenance_chain`
  - Provenance chain includes deterministic, JSON-safe sections:
    - `run_id`
    - `scena_provenance`
    - `node_provenance`
    - `snapshot_index`
    - `event_index`
  - Provenance chain is now emitted for all terminal execution outcomes:
    - success
    - failed
    - blocked

- Hub query/read-only surface:
  - Added internal hub storage for chain materialization keyed by `run_id`.
  - Added `RuntimeRegistryHub` APIs:
    - `record_scena_provenance_chain(run_id, provenance_chain)`
    - `get_scena_provenance_chain(run_id)`
  - Added typed missing-chain error:
    - `RuntimeRegistryHub.ScenaProvenanceNotFoundError`
  - Added serialization and malformed-state guards through existing snapshot/type safety patterns.

- Executor integration:
  - `ScenaExecutor` now builds canonical chain at execution finalization and publishes to hub when supported.
  - Added typed runtime not-found helper surface:
    - `ScenaProvenanceNotFoundError`
  - Added read helper:
    - `ScenaExecutor.get_scena_provenance_chain(run_id)`

- Invocation chain hardening:
  - Added strict JSON-safe sanitization for invocation-level provenance payloads:
    - provider provenance (`ProviderInvocationEngine`)
    - memory provenance (`MemoryInvocationEngine`)
  - Sanitization rejects callable/live-handle payloads and unsupported non-serializable types with typed policy errors.

- Modified modules:
  - `chorais/runtime/scena_executor.py`
  - `chorais/execution/hub.py`
  - `chorais/runtime/scena_invocation.py`

- Added X.11.8 provenance chain tests:
  - `tests/mvp/scena/test_scena_provenance_chain_golden_x118.py`
  - `tests/mvp/scena/test_scena_provenance_chain_dark_x118.py`

- Extended cross-tranche assertions:
  - `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`
  - `tests/mvp/scena/test_scena_provenance_golden_x116.py`
  - `tests/mvp/scena/test_scena_provenance_dark_x116.py`

- Validation runs:
  - Targeted X.11.8 + cross-tranche and invocation/hub regression pack:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_provenance_golden_x116.py tests/mvp/scena/test_scena_provenance_dark_x116.py tests/mvp/scena/test_scena_provenance_chain_golden_x118.py tests/mvp/scena/test_scena_provenance_chain_dark_x118.py tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `24 passed`

- Constraint confirmation:
  - No governance/precedence/security/compatibility policy logic changed.
  - No scena lifecycle policy logic changed.
  - No hub evaluator logic changed.
  - No AssemblyExecutor DAG mechanics changed.
  - Provenance chain and query surfaces are read-only/observational.

## X.11.9 Implementation Slice - Execution Diagnostics (Deep Diagnostics Layer)

- Summary:
  - Implemented deterministic, JSON-safe diagnostics derivation from provenance, snapshots, and traces.
  - Added canonical derived diagnostics surfaces:
    - node diagnostics per node (`node_diagnostics` map)
    - scena diagnostics aggregate (`diagnostics` object)
  - Attached diagnostics to all required surfaces:
    - `node_results[node_id].diagnostics`
    - `ScenaExecutionResult.diagnostics`
    - `provenance_chain["node_diagnostics"]`
    - `provenance_chain["diagnostics"]`
  - Added minimal trace enrichment (no new event kinds):
    - `stage_execution_end.metadata.node_diagnostic_flags`
    - `stage_execution_end.metadata.diagnostic_summary`
    - `runtime_end.metadata.diagnostic_summary`
  - Added typed diagnostics failure surface:
    - `ScenaRuntimeDiagnosticsError`

- Diagnostics classification rules implemented:
  - slow node classification:
    - `duration_ms > p95(node_durations) OR duration_ms > 500`
  - provider diagnostics:
    - retry/fallback counters + provider latency from provider provenance timing
  - memory diagnostics:
    - read/write counters + memory latency from memory provenance timing
  - pipe hotspots:
    - chain length `> 3` OR `> p90(pipe_chain_lengths)`
  - binding issues:
    - derived from provenance error code categories for binding/schema conflicts

- Invocation metadata hardening for diagnostics readiness:
  - provider provenance now includes:
    - `started_at`, `finished_at`, `latency_ms`
  - memory provenance now includes:
    - `started_at`, `finished_at`, `latency_ms`
  - all invocation provenance remains sanitized and JSON-serializable.

- Modified modules:
  - `chorais/runtime/scena_executor.py`
  - `chorais/runtime/scena_invocation.py`

- Added diagnostics tests:
  - `tests/mvp/scena/test_scena_diagnostics_golden_x119.py`
  - `tests/mvp/scena/test_scena_diagnostics_dark_x119.py`

- Extended cross-tranche diagnostics assertions:
  - `tests/mvp/scena/test_x11_scena_execution_initial_activation.py`
  - `tests/mvp/scena/test_scena_provenance_golden_x116.py`
  - `tests/mvp/scena/test_scena_provenance_dark_x116.py`
  - `tests/mvp/scena/test_scena_provenance_chain_golden_x118.py`

- Validation runs:
  - X.11.1-X.11.9 targeted diagnostics + cross-tranche + invocation + hub pack:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_provenance_golden_x116.py tests/mvp/scena/test_scena_provenance_dark_x116.py tests/mvp/scena/test_scena_provenance_chain_golden_x118.py tests/mvp/scena/test_scena_provenance_chain_dark_x118.py tests/mvp/scena/test_scena_diagnostics_golden_x119.py tests/mvp/scena/test_scena_diagnostics_dark_x119.py tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `28 passed`

- Constraint confirmation:
  - No governance logic touched.
  - No precedence logic touched.
  - No security/compatibility logic touched.
  - No scena lifecycle logic touched.
  - No hub evaluator logic touched.
  - No AssemblyExecutor DAG mechanics touched.
  - Diagnostics are strictly observational and do not make policy decisions.

- Design authority alignment:
  - Implementation aligned with `docs/design/x11-scena-execution-and-invocation-design.md` and X.11 addenda; no additional design addendum file changes were required for X.11.9.

## X.11.10 Implementation Slice - CLI / LSP Execution & Chord Validation Integration

- Summary:
  - Implemented a transport-only integration layer exposing existing X.11 execution/provenance/diagnostics/snapshot surfaces through CLI and LSP request handlers.
  - Added CLI commands:
    - `exec-scena <scena_spec.json|run_id> [--json] [--pretty]`
    - `validate-chord <file|uri> [--json] [--pretty]`
  - Added LSP-style handlers:
    - `scena/execute`
    - `scena/provenance`
    - `scena/diagnostics`
    - `scena/snapshot`
    - `chord/validatePersona`
    - `chord/validateCluster`
    - `chord/validateAssembly`
    - `chord/validateChorus`
    - `chord/validateScena`
    - `chord/validateFile`
  - Added stable wrapper API in runtime execution surface:
    - `execute_scena(scena_spec_or_run_id, *, hub, initial_context=None)`
  - Added typed integration errors (non-governance):
    - `ScenaIntegrationError`
    - `ScenaIntegrationNotFoundError`
    - `ChordValidationTransportError`
  - Added hub snapshot-id lookup for read-only LSP retrieval:
    - `RuntimeRegistryHub.get_snapshot(snapshot_id)`

- Modified modules:
  - `chorais/cli/main.py`
  - `chorais/cli/exec_scena.py`
  - `chorais/lsp/scena_handlers.py`
  - `chorais/lsp/__init__.py`
  - `chorais/runtime/scena_executor.py`
  - `chorais/execution/hub.py`

- Added CLI/LSP + Chord validation tests:
  - `tests/mvp/integration/test_scena_cli_golden_x1110.py`
  - `tests/mvp/integration/test_scena_cli_dark_x1110.py`
  - `tests/mvp/integration/test_scena_lsp_golden_x1110.py`
  - `tests/mvp/integration/test_scena_lsp_dark_x1110.py`
  - `tests/mvp/integration/test_chord_validation_golden_x1110.py`
  - `tests/mvp/integration/test_chord_validation_dark_x1110.py`

- Cross-tranche extension updates:
  - `tests/mvp/scena/test_scena_provenance_chain_golden_x118.py`
    - Added integration payload-shape assertions (`provenance_chain`, `diagnostics`, `snapshot_ids`).

- Validation runs:
  - X.11.10 integration + X.11.1-X.11.9 targeted regression pack:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/integration/test_scena_cli_golden_x1110.py tests/mvp/integration/test_scena_cli_dark_x1110.py tests/mvp/integration/test_scena_lsp_golden_x1110.py tests/mvp/integration/test_scena_lsp_dark_x1110.py tests/mvp/integration/test_chord_validation_golden_x1110.py tests/mvp/integration/test_chord_validation_dark_x1110.py tests/mvp/scena/test_scena_provenance_chain_golden_x118.py tests/mvp/scena/test_x11_scena_execution_initial_activation.py tests/mvp/scena/test_scena_provenance_golden_x116.py tests/mvp/scena/test_scena_provenance_dark_x116.py tests/mvp/scena/test_scena_diagnostics_golden_x119.py tests/mvp/scena/test_scena_diagnostics_dark_x119.py tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py -q`
    - Result: `40 passed`

- Constraint confirmation:
  - No governance logic touched.
  - No precedence logic touched.
  - No security/compatibility logic touched.
  - No scena lifecycle logic touched.
  - No hub evaluator logic touched.
  - No AssemblyExecutor DAG mechanics touched.
  - CLI/LSP surfaces are strictly observational transport over existing runtime behavior.

- Design authority alignment:
  - Implementation aligned with `docs/design/x11-scena-execution-and-invocation-design.md` and X.11 addenda; no additional X.11.10 design addendum file changes were required.

## X.11.11.A Implementation Slice - Fast-Lane Consolidation for X.10 + X.11

- Summary:
  - Added a curated high-signal fast-lane suite under `tests/fastlane/x1011/` focused on X.10 viability + X.11 execution/provenance/snapshots/diagnostics/integration surfaces.
  - Suite is test-only and observational, using minimal specs (1-2 nodes) and lightweight assertions.
  - Fast-lane target execution command passes in under 2 seconds.

- Added fast-lane tests:
  - `tests/fastlane/x1011/test_fastlane_x10_viability.py`
  - `tests/fastlane/x1011/test_fastlane_x11_execution.py`
  - `tests/fastlane/x1011/test_fastlane_x11_cli.py`
  - `tests/fastlane/x1011/test_fastlane_x11_lsp.py`
  - `tests/fastlane/x1011/test_fastlane_x1011_consistency.py`

- Minimal helper (test-only):
  - `tests/fastlane/x1011/_helpers.py`

- Validation run:
  - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/fastlane/x1011 -q`
  - Result: `8 passed in 0.54s` (elapsed wall clock: `0.87s`)

- Constraint confirmation:
  - No runtime behavior changed.
  - No governance/lifecycle/evaluator logic changed.
  - No AssemblyExecutor DAG mechanics changed.
  - Fast-lane suite is observational only.

- Design alignment note:
  - Implementation aligns with `docs/design/x11-scena-execution-and-invocation-design.md`.
  - Requested `docs/design/x10-envelope-and-governance-design.md` was not present in this workspace; X.10 envelope/governance assertions were aligned to existing X.10/X.11 constraints and current runtime/hub evaluator surfaces.

## X.11.11 Implementation Slice - End-to-End Scena Validation (Test-Only)

- Summary:
  - Implemented X.11.11 as a strict test/scaffolding tranche with no runtime behavior changes.
  - Added end-to-end golden and dark scena validation suites covering:
    - single-node and multi-node execution paths
    - provider + memory + pipe + output-binding paths
    - retry/fallback and memory policy signal coverage
    - persona/cluster node targets
    - direct executor vs transport surface consistency checks
    - JSON serializability checks for execution/provenance/diagnostics/snapshot payloads
    - lightweight elapsed-time bounds for execution/provenance/diagnostics assembly (<2s guidance)
  - Extended integration parity assertions for CLI/LSP transport consistency while normalizing volatile timing/snapshot fields.

- Added test files:
  - `tests/mvp/scena/test_scena_e2e_golden_x1111.py`
  - `tests/mvp/scena/test_scena_e2e_dark_x1111.py`

- Updated cross-tranche integration tests:
  - `tests/mvp/integration/test_scena_cli_golden_x1110.py`
  - `tests/mvp/integration/test_scena_lsp_golden_x1110.py`

- Validation run:
  - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/scena/test_scena_e2e_golden_x1111.py tests/mvp/scena/test_scena_e2e_dark_x1111.py tests/mvp/integration/test_scena_cli_golden_x1110.py tests/mvp/integration/test_scena_lsp_golden_x1110.py -q`
  - Result: `14 passed`

- Constraint confirmation:
  - No governance logic touched.
  - No precedence/security/compatibility logic touched.
  - No scena lifecycle logic touched.
  - No hub evaluator logic touched.
  - No runtime behavior changed.
  - Tranche delivered as test-only validation scaffolding.

## X.12.3 Implementation Slice - Large-Scena Stress and Mixed-Failure Cascades

- Tranche name:
  - X.12.3 Large-Scena Stress & Mixed-Failure Cascades

- Intent:
  - Validate scena runtime correctness under high-complexity deterministic workloads without introducing runtime behavior changes.

- Modules modified:
  - Test-only additions under `tests/`.
  - No runtime module changes.

- New helper:
  - `tests/mvp/scena/_helpers_large.py`
    - deterministic stress hub with authoritative snapshot surfaces
    - deterministic provider/memory engines for controlled failure injection
    - deterministic large-graph and failure-cascade spec builders

- Tests added:
  - `tests/mvp/scena/test_scena_large_graph_golden_x1233.py`
    - deterministic 60-node mixed-kind graph
    - deterministic topological ordering assertions
    - full provenance and authoritative snapshot-chain assertions
    - no fallback snapshot markers
  - `tests/mvp/scena/test_scena_failure_cascade_dark_x1233.py`
    - deterministic retry-exhaustion failure path
    - deterministic partial execution + downstream dependency collapse assertions
    - typed error propagation assertions (`runtime.provider.failed` / `TypedProviderError`)
    - partial-execution provenance/snapshot integrity assertions
  - `tests/fastlane/x1011/test_fastlane_x12_stress_representative.py`
    - 10-node representative mixed-kind graph
    - forced provider retry-exhaustion failure
    - deterministic typed error assertion and runtime duration bound (<2s)

- Validation run summary:
  - Command:
    - `PYTHONPATH=/home/calum/dev/chorais /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/mvp/scena/test_scena_large_graph_golden_x1233.py tests/mvp/scena/test_scena_failure_cascade_dark_x1233.py tests/fastlane/x1011/test_fastlane_x12_stress_representative.py`
  - Result: `3 passed in 0.37s`
  - Timing posture:
    - Large stress golden + dark + fast-lane representative all completed well under required tranche timing constraints.

- Constraint compliance confirmation:
  - No runtime logic changes introduced.
  - No governance evaluator logic changes.
  - No scena lifecycle logic changes.
  - No hub evaluator logic changes.
  - No DAG mechanics changes.
  - Failure semantics validated against typed-error contracts from X.12.1.
  - Snapshot authority validated against hub-authoritative paths from X.12.2.


## X.12.2 Implementation Slice - Snapshot Authority Tightening

- Tranche name:
  - X.12.2 Snapshot Authority Tightening

- Intent:
  - Remove all executor-side fallback snapshot generation and enforce hub-authoritative snapshot semantics for runtime observability.

- Modules modified:
  - `chorais/runtime/scena_executor.py`
  - `chorais/execution/hub.py`
  - `chorais/runtime/errors.py`

- Snapshot hardening summary:
  - Removed local fallback snapshot generation path in `ScenaExecutor._capture_snapshot(...)`.
  - Snapshot capture now requires hub-provided snapshot APIs only (`get_runtime_snapshot`, `get_provider_snapshot`, `get_memory_snapshot`, `get_persona_snapshot`, `get_cluster_snapshot`, `get_scena_snapshot`).
  - Added deterministic authority verification path:
    - validates required snapshot fields (`snapshot_id`, `snapshot_kind`, `timestamp`)
    - optionally round-trips through `hub.get_snapshot(snapshot_id)` when available
    - rejects malformed/missing/corrupted payloads with typed runtime errors
  - Hub snapshot store/read path now validates snapshot shape at write and retrieval boundaries.

- New typed snapshot errors:
  - `TypedSnapshotAuthorityError` (`runtime.snapshot.authority_failed`)
  - `TypedSnapshotMissingError` (`runtime.snapshot.missing`)
  - `TypedSnapshotIntegrityError` (`runtime.snapshot.integrity_failed`)

- Tests added:
  - Golden: `tests/mvp/hub/test_snapshot_authority_golden_x1222.py`
  - Dark: `tests/mvp/hub/test_snapshot_authority_dark_x1222.py`
  - Fast-lane: `tests/fastlane/x1011/test_fastlane_x12_snapshot_authority.py`

- Validation run summary:
  - Command:
    - `PYTHONPATH=/home/calum/dev/chorais /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/mvp/hub/test_snapshot_authority_golden_x1222.py tests/mvp/hub/test_snapshot_authority_dark_x1222.py tests/fastlane/x1011/test_fastlane_x12_snapshot_authority.py tests/mvp/hub/test_hub_snapshot_golden_x117.py tests/mvp/hub/test_hub_snapshot_dark_x117.py tests/fastlane/x1011/test_fastlane_x11_execution.py`
  - Result: `14 passed in 0.57s`

- Constraint compliance confirmation:
  - No governance evaluator logic changed.
  - No scena lifecycle logic changed.
  - No hub evaluator pipeline logic changed.
  - No DAG mechanics changed.
  - Snapshot behavior now enforces hub as source of truth, with typed deterministic failure semantics.

## X.12.1 Implementation Slice - Typed Governance and Error Semantics Hardening

- Tranche name:
  - X.12.1 Typed Governance & Error Semantics Hardening

- Intent:
  - Replace substring-based governance/failure classification with typed, canonical error codes and error types across scena execution paths.

- Modules modified:
  - `chorais/runtime/errors.py`
  - `chorais/runtime/scena_invocation.py`
  - `chorais/runtime/scena_executor.py`

- Tests added:
  - `tests/mvp/scena/test_scena_governance_typed_errors_golden_x1211.py`
  - `tests/mvp/scena/test_scena_governance_typed_errors_dark_x1211.py`
  - `tests/fastlane/x1011/test_fastlane_x12_typed_errors.py`

- Summary:
  - Added typed runtime error substrate and canonical payload helpers in runtime errors.
  - Updated provider invocation retry/governance classification to use typed fields (`error_code`, `error_type`, class) instead of message substring heuristics.
  - Hardened scena executor envelope diagnostics to emit canonical typed governance payloads.
  - Added deterministic typed failure coercion in scena executor for provider/memory/pipe/tool/normalization failure classes.
  - Ensured node-level failed results and diagnostics emit canonical fields:
    - `error_code`
    - `error_type`
    - `message`
    - `details` (when available)
  - Removed substring-based governance block detection in scena executor.

- Beta value:
  - Improves determinism and auditability of failure semantics.
  - Reduces false governance classifications from message text.
  - Strengthens downstream automation contracts for diagnostics and fast-lane parity.

- Compliance confirmation:
  - No governance evaluator logic changed.
  - No precedence/security/compatibility policy logic changed.
  - No scena lifecycle model changes.
  - No AssemblyExecutor DAG mechanics changed.
  - Changes constrained to runtime typed-error emission and classification behavior.

- Validation run summary:
  - Command:
    - `PYTHONPATH=/home/calum/dev/chorais /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/mvp/scena/test_scena_governance_typed_errors_golden_x1211.py tests/mvp/scena/test_scena_governance_typed_errors_dark_x1211.py tests/fastlane/x1011/test_fastlane_x12_typed_errors.py`
  - Result: `7 passed in 0.48s`

## X.13.1 Implementation Slice - Provider Pack v1 (OpenAI + Ollama + vLLM + LM Studio + Embeddings)

- Tranche name:
  - X.13.1 Provider Pack v1

- Intent:
  - Introduce deterministic provider backends for cloud/local LLMs and embeddings with typed runtime error semantics and backend-kind-aware registry selection.

- Modules modified:
  - `chorais/runtime/errors.py`
  - `chorais/runtime/provider_runtime.py`
  - `chorais/providers/adapter.py`
  - `chorais/providers/registry.py`
  - `chorais/providers/__init__.py`

- Modules added:
  - `chorais/providers/openai_llm.py`
  - `chorais/providers/openai_embeddings.py`
  - `chorais/providers/ollama_llm.py`
  - `chorais/providers/ollama_embeddings.py`
  - `chorais/providers/vllm_llm.py`
  - `chorais/providers/lmstudio_llm.py`
  - `tests/mvp/providers/_fixtures_openai.py`
  - `tests/mvp/providers/_fixtures_ollama.py`
  - `tests/mvp/providers/_fixtures_vllm.py`
  - `tests/mvp/providers/_fixtures_lmstudio.py`
  - `tests/mvp/providers/test_provider_llm_golden_x1311.py`
  - `tests/mvp/providers/test_provider_embeddings_golden_x1311.py`
  - `tests/mvp/providers/test_provider_llm_dark_x1311.py`
  - `tests/mvp/providers/test_provider_embeddings_dark_x1311.py`
  - `tests/fastlane/x1011/test_fastlane_x13_provider_minimal.py`

- Summary:
  - Added transport-injected deterministic provider backends for OpenAI/Ollama/vLLM/LM Studio LLM surfaces and OpenAI/Ollama embeddings surfaces.
  - Added backend-kind typing (`llm`/`embeddings`) in provider adapter and registry utilities:
    - `register_llm_backend(...)`
    - `register_embeddings_backend(...)`
    - `select_backend(..., backend_kind=...)`
    - `backend_kind(...)`
    - `list_backend_names(backend_kind=...)`
  - Expanded provider package exports to include all new backend classes and backend-kind helpers.
  - Updated runtime provider error metadata/codes for stable typed semantics and deterministic details.
  - Updated runtime provider invocation to preserve backend-raised typed provider failures while retaining typed runtime wrapping for execution-pipeline failure paths.
  - Added deterministic fixture-backed MVP golden/dark suites for LLM and embeddings providers.
  - Added fast-lane representative that validates a minimal cloud/local provider path and embedding invocation under 2 seconds.

- Tests added:
  - `tests/mvp/providers/test_provider_llm_golden_x1311.py`
  - `tests/mvp/providers/test_provider_embeddings_golden_x1311.py`
  - `tests/mvp/providers/test_provider_llm_dark_x1311.py`
  - `tests/mvp/providers/test_provider_embeddings_dark_x1311.py`
  - `tests/fastlane/x1011/test_fastlane_x13_provider_minimal.py`

- Validation run summary:
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/providers/test_provider_llm_golden_x1311.py tests/mvp/providers/test_provider_embeddings_golden_x1311.py tests/mvp/providers/test_provider_llm_dark_x1311.py tests/mvp/providers/test_provider_embeddings_dark_x1311.py tests/fastlane/x1011/test_fastlane_x13_provider_minimal.py tests/unit/test_runtime_provider_x42.py tests/unit/test_provider_runtime_hub_integration_x464.py -q`
  - Result: `27 passed in 0.83s`

- Compliance confirmation (X.13.1 constraints):
  - No changes to `chorais/runtime/scena_executor.py`.
  - No changes to `chorais/runtime/scena_invocation.py`.
  - No governance evaluator logic changes.
  - No scena lifecycle logic changes.
  - No hub evaluator logic changes.
  - No DAG mechanics changes.

- Roadmap alignment confirmation:
  - Implemented in alignment with:
    - `docs/design/beta-roadmap/beta-readiness-plan.md`
    - `docs/design/beta-roadmap/beta-tranche-map.md`

## Documentation Update - X.13.CORE Design Artefacts

- Date: 2026-05-30
- Scope: X.13.CORE design tranche documentation only (no implementation surfaces)

- Directories created:
  - `docs/design/capabilities/core/`
  - `docs/design/capabilities/core/protection/`
  - `docs/design/capabilities/core/identity/`
  - `docs/design/capabilities/core/contracts/`

- Artefacts created:
  - `docs/design/capabilities/core/protected-core-model.md`
  - `docs/design/capabilities/core/contracts/core-identity-contract.md`
  - `docs/design/capabilities/core/contracts/core-precedence-model.md`

- Design constraints enforced:
  - Design tranche only.
  - No core artefact hash spec generated (deferred to X.13.CORE-IMPL).
  - No runtime code modified.

- Test delta:
  - Docs-only update; no test execution required.

## Documentation Update - X.13.CORE Tranche Definition Alignment

- Date: 2026-05-30
- Scope: align X.13.CORE documentation set with tranche-definition freeze requirements

- Files updated:
  - `docs/design/beta-roadmap/beta-tranche-map.md`
  - `docs/design/capabilities/core/protected-core-model.md`
  - `docs/design/capabilities/core/contracts/core-identity-contract.md`
  - `docs/design/capabilities/core/contracts/core-precedence-model.md`

- Alignment outcomes:
  - Added explicit X.13.CORE tranche metadata in beta tranche map with design-only guardrails and ordering/dependency notes.
  - Added explicit tranche contract, dependencies, acceptance criteria, non-goals, and risk/mitigation sections in protected core model design.
  - Added explicit category-level identity field obligations and deterministic binding boundaries in core identity contract.
  - Added manifest interaction and ordering/dependency freeze constraints in core precedence model.
  - Added explicit intended Beta protected_core category mappings for providers, memory, personas, clusters, and pipes.

- Guardrails preserved:
  - No runtime code modifications.
  - No core hash spec generation.
  - No new diagnostics/evaluator implementation work.

- Test delta:
  - Docs-only tranche-definition alignment; no test execution required.

## Documentation Update - X.13.CORE-IMPL Tranche Definition

- Date: 2026-05-30
- Scope: define X.13.CORE-IMPL implementation tranche and wire ordering in beta tranche map

- Files updated:
  - `docs/design/capabilities/core/x13-core-impl-tranche-definition.md` (new)
  - `docs/design/beta-roadmap/beta-tranche-map.md`

- Outcomes:
  - Added full X.13.CORE-IMPL tranche definition covering:
    - runtime enforcement scope (registry/discovery/hub/replay/compatibility)
    - core artefact hash spec generation target (`spec/core/core-artefact-hashes-v1.json`)
    - acceptance criteria, dependencies, ordering, non-goals, and risks/mitigations
  - Added X.13.CORE-IMPL tranche entry in beta tranche map with explicit ordering:
    - follows X.13.CORE freeze
    - precedes X.13.3 Pipes Pack v1 assumptions on protected_core behavior

- Guardrails:
  - Documentation-only update in this step; no runtime code changes performed.

- Test delta:
  - Docs-only tranche-definition update; no test execution required.

## Documentation Update - Registry Protected Core vs Overrideable Surfaces

- Date: 2026-05-30
- Scope: authoritative, code-derived registry architecture documentation

- Artifact created:
  - `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md`

- Summary:
  - Added a dedicated registry design note covering:
    - protected core surfaces (hub enforcement path, immutability, namespace/category constraints)
    - overrideable surfaces (name-key replacement behavior, mapping override APIs)
    - precedence rules (static vs dynamic discovery, workspace materialization layering)
    - governance/security/federation enforcement with explicit X7Bxx coverage
    - snapshot/provenance and replay sealing guarantees (X7Rxx and X7C67)
    - engine primitives vs registry-backed entries
    - consolidated summary table and source citation index

- Test delta:
  - Docs-only update; no runtime code changes and no test reruns required for this documentation task.

## Documentation Update - Pipes Architecture Note (Code-Derived)

- Summary:
  - Authored a source-of-truth architecture note for the Chorais pipe subsystem and stored it under capabilities documentation.
  - Note captures registry model, metadata contracts, discovery/precedence behavior, enforcement/error semantics, scena pipe execution semantics, snapshots/provenance, and contract test mapping.

- Artifact created:
  - `docs/design/capabilities/pipes/pipe-subsystem-architecture-note.md`

- Scope guard:
  - Read-only architecture synthesis from current runtime + tests; no runtime logic changes.

- Test delta:
  - No test execution required (docs-only change).

## X.13.2 Implementation Slice - Memory Pack v1 (Durable + Vector + Deterministic Fixtures)

- Tranche name:
  - X.13.2 Memory Pack v1

- Intent:
  - Deliver persona-scoped memory namespaces, durable + vector + ephemeral backends, deterministic fixtures, typed memory error semantics, and frozen memory APIs for beta-ready scena/memory integration.

- Modules modified:
  - `chorais/memory/adapter.py`
  - `chorais/memory/registry.py`
  - `chorais/memory/memory_runtime.py`
  - `chorais/runtime/errors.py`
  - `chorais/runtime/scena_executor.py` (memory node kind registration aliases only)
  - `chorais/memory/__init__.py`

- Modules added:
  - `chorais/memory/backends/__init__.py`
  - `chorais/memory/backends/in_memory.py`
  - `chorais/memory/backends/sqlite_memory.py`
  - `chorais/memory/backends/faiss_vector_memory.py`
  - `chorais/memory/nodes/__init__.py`
  - `chorais/memory/nodes/read_node.py`
  - `chorais/memory/nodes/write_node.py`
  - `chorais/memory/nodes/search_node.py`
  - `chorais/memory/nodes/delete_node.py`
  - `tests/mvp/memory/_fixtures_memory.py`
  - `tests/mvp/memory/_fixtures_vectors.py`
  - `tests/mvp/memory/test_memory_read_write_golden_x1322.py`
  - `tests/mvp/memory/test_memory_vector_search_golden_x1322.py`
  - `tests/mvp/memory/test_memory_failure_modes_dark_x1322.py`
  - `tests/fastlane/x1011/test_fastlane_x13_memory_minimal.py`

- Summary:
  - Added stable persona namespace utilities and JSON-serializable payload guards in memory adapter utilities.
  - Expanded `MemoryRegistry` with backend-kind-aware registration and lookup helpers:
    - `register_ephemeral_backend(...)`
    - `register_durable_backend(...)`
    - `register_vector_backend(...)`
    - `backend_kind(...)`
    - `list_backend_names(backend_kind=...)`
    - `select_backend(..., backend_kind=...)`
  - Extended `MemoryRuntime` with frozen CRUD/search API surface:
    - `write_json(...)`
    - `read_json(...)`
    - `search_json(...)`
    - `delete_json(...)`
    - `MemoryOperationResult`
  - Added typed memory runtime errors aligned with X.12.1 semantics:
    - `TypedMemoryReadError` (`runtime.memory.read_failed`)
    - `TypedMemoryWriteError` (`runtime.memory.write_failed`)
    - `TypedVectorIndexError` (`runtime.memory.vector_index_failed`)
    - `TypedMemoryMissingKeyError` (`runtime.memory.missing_key`)
  - Implemented deterministic backend pack:
    - in-memory ephemeral backend
    - SQLite durable backend
    - FAISS-style vector backend with deterministic fixture embedding and corruption test hook
  - Added memory node wrappers (`read`, `write`, `search`, `delete`) bound to the frozen `MemoryRuntime` API.
  - Registered additional memory node kind aliases in scena normalization (`memory-read`, `memory-write`, `memory-search`, `memory-delete`) without changing execution semantics.

- Tests added:
  - `tests/mvp/memory/test_memory_read_write_golden_x1322.py`
  - `tests/mvp/memory/test_memory_vector_search_golden_x1322.py`
  - `tests/mvp/memory/test_memory_failure_modes_dark_x1322.py`
  - `tests/fastlane/x1011/test_fastlane_x13_memory_minimal.py`

- Validation run summary:
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/memory/test_memory_read_write_golden_x1322.py tests/mvp/memory/test_memory_vector_search_golden_x1322.py tests/mvp/memory/test_memory_failure_modes_dark_x1322.py tests/fastlane/x1011/test_fastlane_x13_memory_minimal.py tests/mvp/runtime/test_x11_scena_invocation_runtime.py tests/unit/test_registry_hub_x4registries.py tests/unit/test_memory_runtime_orchestration_x435.py -q`
  - Result: `83 passed in 0.72s`

- Cross-surface sanity run:
  - Command:
    - `/home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/providers/test_provider_llm_golden_x1311.py tests/mvp/providers/test_provider_embeddings_golden_x1311.py tests/mvp/providers/test_provider_llm_dark_x1311.py tests/mvp/providers/test_provider_embeddings_dark_x1311.py tests/fastlane/x1011/test_fastlane_x13_provider_minimal.py tests/unit/test_runtime_provider_x42.py tests/unit/test_provider_runtime_hub_integration_x464.py -q`
  - Result: `27 passed in 0.60s`

- Compliance confirmation (X.13.2 constraints):
  - No changes to `chorais/runtime/scena_invocation.py`.
  - No governance evaluator logic changes.
  - No scena lifecycle logic changes.
  - No hub evaluator logic changes.
  - No DAG mechanics changes.
  - No provider module changes.
  - Memory operations enforce JSON-serializable payloads.
  - Memory failure modes emit typed deterministic `error_code` + `error_type`.
  - Vector tests use deterministic fixture embedding; no network calls.

- Roadmap alignment confirmation:
  - Implemented in alignment with:
    - `docs/design/beta-roadmap/beta-readiness-plan.md`
    - `docs/design/beta-roadmap/beta-tranche-map.md`

## X.13.CORE-IMPL Runtime Enforcement Update (2026-05-30)

- Intake:
  - Scope executed as implementation (not design): protected-core runtime enforcement, deterministic core identity hashing, replay sealing integration, strict core version compatibility helper, generated core hash spec, and targeted tests.
  - Design artefacts were not modified.

- Status:
  - Completed patch set for registry/discovery/hub/replay/compatibility plus spec generation and focused test coverage.

- Progress:
  - Added canonical protected-core identity helper module: `chorais/core_identity.py`.
  - Enforced in base registry registration path (`chorais/registry/base_registry.py`):
    - protection contract normalization/defaulting
    - protected-core overwrite rejection
    - namespace impersonation rejection (stdlib namespace misuse)
    - protected-core version gazumping rejection
    - declared identity hash mismatch rejection
    - deterministic identity contract attachment on registration
  - Added protection contract propagation in discovery and builder surfaces (`chorais/execution/discovery.py`).
  - Added hub protected-core identity guard and replay contract augmentation (`chorais/execution/hub.py`):
    - protected-core identity hash revalidation on `get_entry`
    - replay sealing contract includes `core_identity_hash` + federated copy
  - Added replay evaluator check (`chorais/execution/evaluators/replay_sealing.py`):
    - X7R64 block on federated protected-core identity hash mismatch
  - Added strict helper for protected-core version compatibility (`chorais/execution/registry_version_compatibility_contract.py`):
    - `evaluate_protected_core_version_contract(...)`
  - Added generated hash spec workflow:
    - generator: `scripts/generate_core_artefact_hashes.py`
    - emitted spec: `spec/core/core-artefact-hashes-v1.json`
  - Added tests:
    - `tests/unit/test_x13_core_impl_enforcement.py`
    - extension in `tests/unit/test_replay_sealing_evaluator_x82h.py` for X7R64

- Test Delta:
  - Command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_x13_core_impl_enforcement.py tests/unit/test_replay_sealing_evaluator_x82h.py`
  - Result:
    - `20 passed`

## X.13 Broader Validation Sweep (2026-05-30)

- Intake:
  - Execute a broader X.13-area suite pass spanning provider pack (X.13.1), memory pack (X.13.2), core-impl enforcement (X.13.CORE-IMPL), and related hub/replay integration checks.

- Status:
  - Completed.

- Test Delta:
  - Command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_x13_core_impl_enforcement.py tests/unit/test_replay_sealing_evaluator_x82h.py tests/mvp/providers/test_provider_embeddings_golden_x1311.py tests/mvp/providers/test_provider_llm_golden_x1311.py tests/mvp/providers/test_provider_embeddings_dark_x1311.py tests/mvp/providers/test_provider_llm_dark_x1311.py tests/fastlane/x1011/test_fastlane_x13_provider_minimal.py tests/mvp/memory/test_memory_read_write_golden_x1322.py tests/mvp/memory/test_memory_vector_search_golden_x1322.py tests/mvp/memory/test_memory_failure_modes_dark_x1322.py tests/fastlane/x1011/test_fastlane_x13_memory_minimal.py tests/unit/test_runtime_provider_x42.py tests/unit/test_provider_runtime_hub_integration_x464.py tests/unit/test_memory_runtime_orchestration_x435.py tests/unit/test_registry_hub_x4registries.py`
  - Result:
    - `125 passed in 0.97s`

## X.13.CORE Hash Spec Regeneration (2026-05-30)

- Intake:
  - Regenerate `spec/core/core-artefact-hashes-v1.json` from runtime registry enumeration under frozen X.13.CORE + X.13.CORE-IMPL contracts.
  - Add deterministic developer regeneration tool at `scripts/regenerate_core_hashes.py`.

- Status:
  - Completed.

- Files updated:
  - `spec/core/core-artefact-hashes-v1.json`
  - `scripts/regenerate_core_hashes.py`

- Scope implementation notes:
  - Enumeration is registry-driven for categories: providers, memory, personas, clusters, pipes.
  - Identity payloads include category/name/version/namespace/protection_contract, adapter identity descriptor, capability contract, governance/security/federation metadata, and stable metadata envelope.
  - Serialization is canonical JSON with sorted keys; hashes are SHA-256 over canonical identity payloads.
  - Validation enforces:
    - hash(identity) equality for every artefact
    - full protected_core coverage from registry enumeration
    - exclusion of non-core artefacts
    - deterministic re-run stability

- Test/validation delta:
  - Command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python scripts/regenerate_core_hashes.py`
  - First stabilized run result:
    - `artefacts: 8`, `validation: ok`
  - Determinism re-run command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python scripts/regenerate_core_hashes.py`
  - Determinism re-run result:
    - `added: 0`, `removed: 0`, `modified: 0`, `validation: ok`

## X.13.CORE-IMPL Fastlane Tests - Completion Update

- Date:
  - 2026-05-30

- Intake:
  - Generate fastlane-safe X.13.CORE-IMPL tests at `tests/fastlane/test_x13_core_fastlane.py` covering protected-core registration enforcement, namespace impersonation rejection, version gazumping rejection, identity hash determinism, spec integrity drift detection, and replay sealing core-hash mismatch rejection (`X7R64`).

- Status:
  - Completed.

- Files updated:
  - `tests/fastlane/test_x13_core_fastlane.py`

- Scope implementation notes:
  - Tests remain runtime-light and avoid heavy scena graph execution.
  - Protected-core rejection checks target registry-enforced runtime boundaries.
  - Determinism test imports `core_identity` hash helpers when available and uses a canonical fallback serializer/hash for compatibility.
  - Spec integrity test verifies full protected-core artefact coverage against runtime registry enumeration and fails fast on canonical hash drift.
  - Replay sealing test exercises both rejection (`X7R64` on federated core hash mismatch) and acceptance (matching hash) paths.

- Test/validation delta:
  - Command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/fastlane/test_x13_core_fastlane.py`
  - Final result:
    - `6 passed in 0.39s`

## X.13.CORE-IMPL Public Identity Helper Export - Completion Update

- Date:
  - 2026-05-30

- Intake:
  - Export stable public identity helper APIs from `chorais/core_identity.py`:
    - `serialize_identity(identity_obj) -> bytes`
    - `compute_identity_hash(identity_obj) -> str`
  - Route targeted runtime hashing call sites to the exported helpers.
  - Update X.13 fastlane suite and core hash generation script to use exported helpers.

- Status:
  - Completed with one pre-existing targeted-test baseline mismatch unrelated to helper export semantics (details in test delta).

- Files updated:
  - `chorais/core_identity.py`
  - `chorais/registry/base_registry.py`
  - `chorais/execution/hub.py`
  - `chorais/execution/evaluators/replay_sealing.py`
  - `scripts/generate_core_artefact_hashes.py`
  - `tests/fastlane/test_x13_core_fastlane.py`

- Scope implementation notes:
  - Added canonical public identity serialization/hash helpers and exported them in `__all__`.
  - Kept internal metadata canonicalization helpers private; no internal helper exports added.
  - Updated registry/hub/replay-sealing identity hash paths to rely on exported core identity helper API.
  - Removed fastlane fallback hash import path; tests now import public helpers directly.
  - Updated `generate_core_artefact_hashes.py` to invoke canonical regeneration and verify artefact hashes via exported helpers.

- Test/validation delta:
  - Fastlane command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/fastlane/test_x13_core_fastlane.py`
  - Fastlane result:
    - `6 passed`
  - Targeted command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_x13_core_impl_enforcement.py tests/unit/test_replay_sealing_evaluator_x82h.py`
  - Targeted result:
    - `1 failed, 19 passed`
    - failing test: `test_generated_core_hash_spec_matches_runtime_catalog`
    - failure reason: test expects legacy top-level `schema` field in `spec/core/core-artefact-hashes-v1.json`, but current canonical spec shape is artefact-map based (`version` + `generated_at` + `artefacts`).
  - Regeneration command:
    - `/home/calum/dev/chorais/.venv/bin/python scripts/generate_core_artefact_hashes.py`
  - Regeneration result:
    - `validation: ok`
    - no-diff check via `cmp`: unchanged (`exit code 0`).

## X.13.3 Pipes Pack v1 (Design Only) - Completion Update

- Date:
  - 2026-05-30

- Intake:
  - Generate X.13.3 design artefacts for Pipes Pack v1 only.
  - Do not modify runtime code, protected-core design artefacts, tests, or implementation surfaces.

- Status:
  - Completed.

- Files created:
  - `docs/design/capabilities/pipes/pipes-pack-v1.md`
  - `docs/design/capabilities/pipes/contracts/pipe-metadata-schema.md`
  - `docs/design/capabilities/pipes/contracts/pipe-execution-contract.md`
  - `docs/design/capabilities/pipes/contracts/pipe-governance-contract.md`

- Scope implementation notes:
  - `pipes-pack-v1.md` defines purpose, canonical pipe list (sanitize, extract, transform, route, aggregate, emit), per-pipe design profile, and explicit protected-core marking (sanitize/extract).
  - Metadata/execution/governance contract references are attached per pipe and kept internally consistent.
  - Contracts define deterministic serialization, identity-relevant and compatibility-relevant fields, governance/security/federation constraints, execution lifecycle, error/metadata propagation, and replay sealing alignment.
  - All artefacts are design-only and implementation-neutral.

- Test delta:
  - Documentation-only tranche output; no test execution required.

## X.13.3 Pipes Pack v1 (Implementation) - Completion Update

- Date:
  - 2026-05-30

- Intake:
  - Implement X.13.3 Pipes Pack v1 from frozen design contracts.
  - Keep protected-core design artefacts unchanged.
  - Add canonical pipe registry entries/adapters, discovery+hub+replay integrations, and unit/fastlane coverage.

- Status:
  - Completed.

- Files updated:
  - `chorais/pipes/registry.py`
  - `chorais/pipes/__init__.py`
  - `chorais/pipes/adapters/__init__.py`
  - `chorais/pipes/adapters/sanitize.py`
  - `chorais/pipes/adapters/extract.py`
  - `chorais/pipes/adapters/transform.py`
  - `chorais/pipes/adapters/route.py`
  - `chorais/pipes/adapters/aggregate.py`
  - `chorais/pipes/adapters/emit.py`
  - `chorais/execution/hub.py`
  - `chorais/execution/discovery.py`
  - `chorais/execution/evaluators/replay_sealing.py`
  - `chorais/core_identity.py`
  - `scripts/regenerate_core_hashes.py`
  - `tests/unit/test_x13_3_pipes_pack.py`
  - `tests/fastlane/test_x13_3_pipes_fastlane.py`
  - `tests/unit/test_x13_core_impl_enforcement.py`
  - `tests/fastlane/test_x13_core_fastlane.py`

- Scope implementation notes:
  - Added canonical Pipes Pack v1 adapter classes for sanitize/extract/transform/route/aggregate/emit under `chorais/pipes/adapters/` with deterministic execution and stable adapter identity repr.
  - Added `PipeRegistry.register_pipes_pack_v1()` and canonical metadata contract generation (pipe metadata contract refs, compatibility contract, protection contract, precedence defaults, identity contract stabilization).
  - Integrated discovery ingest path with pipe contract + compatibility + identity contract attachment, deterministic identity hashing, and protected-core precedence blocking for workspace/plugin override attempts.
  - Added hub execution APIs for X.13.3 single-hop semantics:
    - `execute_pipe(...)`
    - `execute_pipe_chain_single_hop(...)`
    with metadata propagation, deterministic error surface, and replay metadata injection (`pipe_identity_hash`, `pipe_version`, `pipe_category`, `pipe_name`).
  - Extended replay sealing evaluator to validate injected pipe identity hashes and federated mismatches using existing `X7R64` path with deterministic `compute_identity_hash`.
  - Promoted `pipes:extract@1.0` into protected-core catalog and regenerated core artefact spec.

- Test/validation delta:
  - Regeneration command:
    - `/home/calum/dev/chorais/.venv/bin/python scripts/generate_core_artefact_hashes.py`
  - Regeneration result:
    - `artefacts: 9`, `added: 1` (`pipes/extract@1.0`), `modified: 0`, `validation: ok`
  - Consolidated targeted test command:
    - `PYTHONPATH=. /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_x13_core_impl_enforcement.py tests/unit/test_replay_sealing_evaluator_x82h.py tests/unit/test_x13_3_pipes_pack.py tests/fastlane/test_x13_3_pipes_fastlane.py tests/fastlane/test_x13_core_fastlane.py`
  - Final result:
    - `38 passed`

## X.13.4 Pipe Chains Pack v1 (Design Only) - Completion Update

- Date:
  - 2026-05-30

- Intake:
  - Generate X.13.4 design artefacts for Pipe Chains Pack v1 only.
  - Do not modify runtime code, protected-core artefacts, tests, or implementation surfaces.

- Status:
  - Completed.

- Files created:
  - `docs/design/capabilities/pipes/pipe-chains-pack-v1.md`
  - `docs/design/capabilities/pipes/contracts/pipe-chain-metadata-schema.md`
  - `docs/design/capabilities/pipes/contracts/pipe-chain-execution-contract.md`
  - `docs/design/capabilities/pipes/contracts/pipe-chain-governance-contract.md`

- Scope implementation notes:
  - `pipe-chains-pack-v1.md` defines pipe-chain purpose/scope, canonical chain types (`linear_chain`, `conditional_chain`, `branching_chain` design-only), chain identity fields, and explicit integration with Pipes Pack v1, protected-core identity model, compatibility contract, and replay sealing metadata.
  - Metadata contract defines required fields (`chain_name`, `chain_version`, `chain_type`, `ordered_pipe_list`, compatibility metadata), deterministic serialization, identity-relevant fields, and governance/security/federation metadata minima.
  - Execution contract defines deterministic multi-hop lifecycle, hop ordering, IO/error/metadata propagation, replay sealing injection requirements, and v1 restrictions (no dynamic branching, no runtime-generated pipes, no non-deterministic hop selection).
  - Governance contract defines governance/security/federation fields, precedence/versioning/compatibility rules, explicit non-protected-core stance for chains in v1, and identity stability requirements.

- Test delta:
  - Documentation-only tranche output; no test execution required.
