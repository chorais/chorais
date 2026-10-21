# Branch 0 - Task X.5.4: Runtime Execution Platform (Session Log)

Date: April 7, 2026
Status: Session active, X.5.3 complete and locked (X.5.3.0 -> X.5.3.11), X.5.4.0 pending

## Log Maintenance Protocol

For every new ticket sent through this session log:
- Update the Ticket Intake Board row on receipt: status, dependencies, and exit criteria.
- Add a Bundle Progress delta on completion: requirement coverage, implementation summary, and validation evidence.
- Record explicit test deltas: newly added tests, focused suite results, and updated cumulative totals.
- Update Decision Log entries when architecture or policy decisions are made.
- Update Gap and Opportunity tracking with baseline comparison tags:
  - Matched baseline assumptions
  - Intentional divergence
  - Unintentional divergence
  - Residual gap and next-action proposal

Cadence:
- Intake update: when ticket is accepted.
- Completion update: immediately after implementation and validation.
- End-of-session reconciliation: before closeout, verify status rows match shipped code and test outcomes.

## Task Purpose

Task X.5.4 defines the runtime substrate that executes a single persona flow from CanonicalScena to RuntimeResult under strict governance and determinism constraints.

X.5.4 is the contract boundary between:
- Canonical scena semantics (X.5.3 output)
- Runtime execution semantics (X.5.4 output)

Primary objective:
- Given CanonicalScena + persona identity + governed runtime inputs, produce deterministic execution effects and canonical runtime trace artifacts.

## Scope Boundaries

In scope for X.5.4:
- Single-persona runtime execution
- Runtime planning and loop control
- Stage execution, transition routing, tool invocation, provider abstraction, memory integration
- Runtime trace and runtime error/termination semantics
- Governance enforcement and determinism guarantees in runtime

Out of scope for X.5.4:
- Multi-persona orchestration
- Horizontal scaling and queue/worker architecture
- Non-canonical input transformation

## Input Status

- X.5.3 is complete and behavior-locked via regression snapshots and matrix gate.
- Canonical compatibility surface is governance-controlled and deterministic.
- Drift guard infrastructure exists in canonicalisation and provides useful patterns for runtime hardening.
- Canonical trace/error schemas and ordering contracts are available for runtime reuse/extension.

## Read-Only Starting Preamble

This section records the agreed baseline for X.5.4.0 before implementation begins.

X.5.4.0 - Runtime Execution Platform
Purpose:
The runtime execution platform transforms a CanonicalScena into executed persona effects by applying governed planning, deterministic stage execution, deterministic routing, governed tool/provider/memory operations, and canonical runtime tracing.

Input:
- CanonicalScena
- persona identifier
- initial runtime input payload + correlation identifiers + memory snapshot handles

Output:
- RuntimeResult
- RuntimeTrace
- terminal error (if unrecoverable)

What X.5.4 must guarantee:
1. Deterministic execution path for fixed inputs and snapshot state.
2. Policy-first external effects: all provider and memory calls pass through governed adapters.
3. Canonical traceability: runtime decisions and external actions are reconstructible from RuntimeTrace.
4. Canonical error semantics: runtime errors map into canonical error model surfaces.
5. Compatibility-safe runtime contracts: context/plan/result/trace shapes are versioned and governable.

## Runtime Pipeline (Baseline)

CanonicalScena -> PersonaRuntimeContext -> ExecutablePlan -> Runtime Loop (StageExecutor + TransitionRouter + ToolInvoker) -> RuntimeResult + RuntimeTrace

Detailed phases:
1. Input acquisition
2. Planning
3. Execution loop
4. Termination
5. Post-processing projection

## Core Runtime Abstractions (Baseline)

- PersonaRuntimeContext
- ExecutablePlan
- StageExecutor
- TransitionRouter
- ToolInvoker
- ProviderAdapter abstraction
- MemoryAdapter abstraction
- RuntimeTrace builder/model

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Keep runtime architecture pass-like but loop-centric.
- X.5.3 used pass pipelines; X.5.4 should keep composability while acknowledging iterative control flow.
- Use explicit interfaces per runtime component to avoid hidden coupling.

2. Make governance policy resolution explicit at runtime bootstrap.
- Resolve governance_profile_id once into immutable runtime policy view.
- Never branch on ad-hoc policy lookups deep in executors.

3. Treat deterministic time as a first-class runtime dependency.
- Runtime clock should be monotonic and logical.
- Avoid wall-clock timestamps in canonical runtime artifacts.

4. Keep routing semantics transparent and explainable.
- TransitionRouter should produce decision records (inputs considered, candidates, selected edge).
- Deterministic tie-breakers must be fixed and documented.

5. Centralize provider and memory effects behind narrow adapters.
- Ban direct provider calls from stage code.
- Ban direct memory calls from stage code.
- Force all side effects through policy-aware gateways.

6. Preserve canonical compatibility with X.5.3 trace and error surfaces.
- RuntimeTrace should remain canonical-event-shaped.
- Runtime error reporting should retain canonical code/severity/message discipline.

7. Bake regression in from first runtime subticket.
- Each X.5.4 sub-ticket should ship focused determinism tests.
- Keep cumulative regression gates green after every sub-ticket.

## Considerations

### Technical Considerations
- Define authoritative schemas/contracts for PersonaRuntimeContext, ExecutablePlan, RuntimeState, RuntimeResult, RuntimeTrace.
- Choose deterministic transition evaluation ordering and persist decision rationale in trace.
- Ensure stage execution cannot mutate CanonicalScena input surfaces.
- Define canonical provider response normalization for heterogeneous backends.
- Define memory consistency model per execution (snapshot + writes, or transactional view).
- Handle policy-violation outcomes consistently (recoverable vs terminal).

### Testing Considerations
- Fixture families for semantically equivalent canonical scenas should produce identical runtime traces/results.
- Add negative tests for policy violations, dead-end routing, invalid tool args, provider failures.
- Add deterministic replay tests for runtime loop outputs.
- Add regression snapshots for runtime traces and runtime results.
- Add matrix strategy (OS + Python versions) mirroring X.5.3 governance expectations.

### Operational Considerations
- Runtime artifacts must be audit-friendly and debuggable without exposing sensitive payloads.
- Policy violations should be observable in logs/trace while respecting redaction policy.
- Runtime contracts should support future multi-persona orchestration without back-compat breaks.

## Risks and Mitigations

1. Risk: nondeterministic runtime timestamps/event ordering.
- Mitigation: logical runtime clock + canonical event ordering + deterministic tie-breakers.

2. Risk: hidden side effects bypass governance.
- Mitigation: strict adapter boundaries + interface-level tests + static grep checks for direct provider/memory calls.

3. Risk: provider-specific response drift leaks into runtime semantics.
- Mitigation: canonical provider result normalization contract + compatibility tests per provider adapter.

4. Risk: routing ambiguity under multiple matching transitions.
- Mitigation: explicit deterministic conflict policy and transition decision trace events.

5. Risk: memory reads differ within a single execution.
- Mitigation: define execution snapshot model and enforce consistency rules in MemoryAdapter.

6. Risk: runtime error shapes diverge from canonical model.
- Mitigation: centralized runtime error mapper and schema-locked regression tests.

7. Risk: policy resolution changes behavior silently across releases.
- Mitigation: governance-profile snapshot tests + compatibility checks tied to profile version.

## Opportunities

1. Deterministic runtime trace can become the single replay/audit substrate for compliance and debugging.
2. ExecutablePlan can enable static runtime linting before execution begins.
3. Policy-resolved runtime contexts can support safer persona-level capability evolution.
4. Adapter contracts can unlock provider portability with less runtime churn.
5. X.5.4 determinism guarantees can reduce flaky integration behavior and CI instability.

## Final Comparison Template

- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Intake Board

Use this section to track upcoming X.5.4 tickets and subtickets.

| Ticket | Title | Status | Scope Notes | Dependencies | Exit Criteria |
|---|---|---|---|---|---|
| X.5.4.0 | Runtime Execution Platform Architecture & Contracts | Completed | Data-model contracts implemented in `chorais/runtime` with deterministic serialization and schema artifacts | X.5.3.0-X.5.3.11 | Runtime contracts and architecture locked with governance annotations |
| X.5.4.1.A | PersonaRuntimeContext Construction | Completed | Added deterministic context construction pipeline with governance/provider/memory bindings and invariant enforcement | X.5.4.0 | Builder constructs valid context, enforces invariants, and passes focused suite |
| X.5.4.1.A.1 | Populate `max_composite_recursion_depth` into `PersonaRuntimeContext.governance_metadata` | Completed | Alignment fix: builder now propagates explicit recursion limit from the governance profile into `governance_metadata`, defaulting deterministically to `32` when absent. | X.5.4.1.A, X.5.4.2.A | Context always exposes `max_composite_recursion_depth`; focused context + StageExecutor slice passes |
| X.5.4.1.B | ExecutablePlan Builder | Completed | `ExecutablePlanBuilder` transforms `CanonicalScena` + `PersonaRuntimeContext` into a deterministic `ExecutablePlan` with pre-computed predicate IR, stage index, transition graph, entry stage resolution, and policy binding. OQ-1 through OQ-5 code changes applied. | X.5.4.1.A | Builder produces valid plan for all AC scenarios; 40 focused tests pass; 1951 cumulative tests pass |
| X.5.4.2.A | StageExecutor Contract & Stage Types | Completed | Added protocol-driven `DefaultStageExecutor` with deterministic stage lifecycle, canonical stage type handling, stage-local lifecycle, grouped memory deltas, trace emission, governance enforcement, and composite recursion guardrail. | X.5.4.1.B | All six canonical stage types execute deterministically; 16 focused tests pass; 1967 cumulative tests pass with only 4 pre-existing unrelated failures |
| X.5.4.2.A.D2 | StageExecutor Alignment for MemoryAdapter + MemoryGovernance | Completed | StageExecutor now orchestrates explicit memory governance preflight/postflight and delegates backend transport through MemoryAdapter for read/write/search/delete with canonical memory trace events and canonical error propagation. | X.5.4.5.A, X.5.4.5.B, X.5.4.2.B.D1, X.5.4.0 | All four memory operations route through governance + adapter layering; focused D2 suite passes; adjacent runtime slice remains green |
| X.5.4.2.B | Stage Execution Policies | Completed | Implemented the D1-aligned policy layer in `DefaultStageExecutor`: max stage count, per-stage tool-call budget, simple retry via `max_retries`, boolean circuit breaker, governance tool/provider/memory enforcement, and recursion policy continuity without schema drift. | X.5.4.2.A, X.5.4.1.A.1 | Policy enforcement uses current runtime surfaces; 8 focused tests pass; 1977 cumulative tests pass with only 4 pre-existing unrelated failures |
| X.5.4.3.A | TransitionRouter Contract | Completed | Added pure deterministic `DefaultTransitionRouter` with ordered error/predicate/decision/unconditional routing, canonical router trace events (`source="router"`), policy/error termination mapping, and terminal-stage short-circuit termination. | X.5.4.1.B, X.5.4.2.A | All router transition and termination paths pass focused suite; adjacent runtime slice remains green |
| X.5.4.3.B | Predicate Evaluation Engine | Completed | Added `DefaultPredicateEvaluator` with deterministic IR interpretation (`and`/`or`/`not`, comparison ops, `value`, `var`, `memory_read`), canonical predicate error mapping, and purity guarantees with no state/context mutation. | X.5.4.1.B, X.5.4.3.A, X.5.4.0 | Focused evaluator and router suites pass; adjacent runtime slice remains green |
| X.5.4.4.A.D1 | ToolInvoker Delegation Alignment | Completed | Refactored `DefaultToolInvoker` into orchestration-only pipeline delegating provider logic to 4.B and governance logic to 4.C; added canonical orchestration trace events and deterministic error/result mapping. | X.5.4.4.B, X.5.4.4.C, X.5.4.2.B | ToolInvoker contains no provider/governance branching and delegation tests pass |
| X.5.4.4.B | Provider Abstraction Layer | Completed | Added `DefaultProviderAdapter` with deterministic capability resolution, provider target binding, backend invocation delegation, and canonical provider/workspace error mapping. | X.5.4.0, X.5.4.1.A, X.5.4.1.B | Provider adapter contract and focused test suite pass |
| X.5.4.4.C | Tool Governance Enforcement | Completed | Added `DefaultToolGovernanceEnforcer` for allow/deny checks, provider allowlist, argument validation, sensitive-data checks, and deterministic pre/post redaction with canonical policy errors. | X.5.4.0, X.5.4.1.A, X.5.4.2.B, X.5.4.4.B | Governance enforcement contract and focused test suite pass |
| X.5.4.5.A | MemoryAdapter Contract | Completed | Added deterministic memory transport boundary with `read`/`write`/`search`/`delete`, backend routing, canonical backend error mapping, and PredicateEvaluator-compatible `memory_read` integration. | X.5.4.0, X.5.4.1.A, X.5.4.2.B, X.5.4.3.B | Memory adapter contract and focused test suite pass |
| X.5.4.5.B | Memory Governance Enforcement | Completed | Added deterministic memory governance layer for scope/operation checks, payload validation, sensitive-data detection, retention/quota checks, and response redaction; integrated under MemoryAdapter. | X.5.4.0, X.5.4.1.A, X.5.4.2.B, X.5.4.5.A | Governance checks applied pre/post memory operations and focused suite passes |
| X.5.4.6.A | Runtime Loop Contract | Completed | Added `DefaultRuntimeLoop` deterministic stage-execution orchestrator integrating StageExecutor + TransitionRouter, loop-level trace emission, termination handling, and `RuntimeResult` contract with canonical outputs/errors. | X.5.4.2.A, X.5.4.3.A, X.5.4.3.B, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.0 | Runtime loop executes deterministically across linear, predicate, decision, and error paths; focused suite passes and adjacent runtime slice remains green |
| X.5.4.6.B | Runtime Loop Observability | Completed | Added deterministic read-only runtime loop observer layer with lifecycle hooks, structured counters/diagnostics report, and loop-level observability trace events; integrated into `DefaultRuntimeLoop` with no control-flow changes. | X.5.4.6.A, X.5.4.2.A, X.5.4.3.A, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.0 | Observability report included in RuntimeResult and deterministic observability suite passes |
| X.5.4.6.C | Runtime Loop Debug Mode | Completed | Added optional deterministic debug mode with stage-level debug snapshots, predicate debug callbacks, governance decision summaries, tool/memory preflight previews, and routing decision overlays. Implemented as metadata-only diagnostics with no runtime behavior or trace event changes. | X.5.4.6.A, X.5.4.6.B, X.5.4.2.A, X.5.4.3.A, X.5.4.3.B, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.7.A, X.5.4.7.B, X.5.4.8.A, X.5.4.8.B | All AC1-AC5 pass; 9 focused tests pass; adjacent runtime slice remains green |
| X.5.4.7.A | Trace Auditing Layer | Completed | Added `DefaultTraceAuditor` post-hoc analyser consuming `RuntimeResult.trace` + `RuntimeObservabilityReport`; produces `AuditReport` with policy violations, tool/memory usage, routing path, termination reason, anomaly detection, and cross-count mismatch detection. Read-only, side-effect-free, deterministic. | X.5.4.6.A, X.5.4.6.B, X.5.4.2.A, X.5.4.3.A, X.5.4.3.B, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.0 | AuditReport correctly summarises policy/tool/memory/routing/termination; mismatch anomalies emitted; 8 tests pass |
| X.5.4.7.B | Trace Governance | Completed | Added `DefaultTraceGovernanceValidator` enforcement layer for structural validity, required/forbidden event rules, source-assignment correctness, logical-time monotonicity, start/end pairing, stage-boundary ordering, routing required-event coverage, stage-error `error_raised` coverage, and policy-error `policy_violation` coverage. 10 violation codes, read-only and deterministic. | X.5.4.7.A, X.5.4.6.A, X.5.4.6.B, X.5.4.2.A, X.5.4.3.A, X.5.4.3.B, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.0 | All AC1–AC6 pass; 22 tests pass; 0 regressions in adjacent slice |
| X.5.4.7.C | Trace Compression / Compaction | Completed | Added deterministic post-processing `DefaultTraceCompactor` that compacts traces by collapsing redundant successful tool wrapper spans (`tool_invocation` -> retained `tool_result` with `span_compaction` metadata), adds stage grouping metadata, and self-validates compacted output with Trace Governance fallback-to-original safety. | X.5.4.7.A, X.5.4.7.B, X.5.4.6.A, X.5.4.6.B, X.5.4.2.A, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B | All AC1-AC5 pass; 7 focused tests pass; adjacent runtime slice remains green |
| X.5.4.8.A | Governance Profile Resolution | Completed | Added `DefaultGovernanceProfileResolver` deterministic profile-resolution/merge layer with precedence application, policy version compatibility checks, conflict detection, required-family validation, and canonical merged governance metadata output; includes immutable context integration via `apply_to_context`. | X.5.4.0, X.5.4.1.A, X.5.4.2.B, X.5.4.4.C, X.5.4.5.B, X.5.4.7.B | All AC1–AC6 pass; 8 tests pass; 0 regressions in adjacent slice |
| X.5.4.8.B | Policy Violation Handling | Completed | Added `DefaultPolicyViolationHandler` deterministic mapping layer that canonicalizes violations, applies policy-driven fatal/warn/escalate handling from `governance_metadata`, and emits consistent `policy_violation` trace events via diagnostics with `source="policy_violation_handler"`. | X.5.4.0, X.5.4.1.A, X.5.4.2.A, X.5.4.3.A, X.5.4.4.C, X.5.4.5.B, X.5.4.6.A, X.5.4.6.B, X.5.4.7.B, X.5.4.8.A | All AC1–AC6 pass; 8 tests pass; 0 regressions in adjacent slice |
| X.5.4.8.C | Governance Profile Introspection | Completed | Added deterministic read-only `DefaultGovernanceProfileIntrospector` for effective policy inspection, precedence-chain reconstruction, override/conflict surfacing, and developer-facing diagnostics. No governance behavior change and no runtime-path integration. | X.5.4.8.A, X.5.4.8.B, X.5.4.0 | All AC1-AC6 pass; 7 focused tests pass; adjacent runtime slice remains green |
| X.5.4.9.A | Determinism Contract | Completed | Added `DefaultDeterminismContractValidator` specification+validator layer for deterministic input, execution, trace, termination, and schema drift guarantees. Integrates Trace Governance and Trace Auditor checks, and emits structured determinism violations (`invalid_input`, `execution_drift`, `trace_drift`, `termination_drift`, `schema_drift`). | X.5.4.0, X.5.4.1.A, X.5.4.1.B, X.5.4.2.A, X.5.4.3.A, X.5.4.3.B, X.5.4.4.A, X.5.4.4.B, X.5.4.4.C, X.5.4.5.A, X.5.4.5.B, X.5.4.6.A, X.5.4.6.B, X.5.4.7.A, X.5.4.7.B, X.5.4.8.A, X.5.4.8.B | All AC1–AC5 pass; 8 tests pass; 0 regressions in adjacent slice |
| X.5.4.9.B | Runtime Validation Suite | Completed | Added runtime validation harness + canonical fixture package for end-to-end replay/governance/trace/determinism checks across real runtime components. Harness resolves governance profile deterministically, executes runtime loop, and aggregates trace governance + audit + determinism reports. | X.5.4.9.A, X.5.4.8.A, X.5.4.8.B, X.5.4.7.A, X.5.4.7.B, X.5.4.6.A, X.5.4.6.B | All AC scenarios covered; 7 focused tests pass; adjacent x547-x549b slice passes |
| X.5.3.7 | Scena Stage Graph IR | Completed | Added `stages` dict and `entry_stage` to `ScenaIR`; deterministic source-order keying, transition target validation, and `EffectiveIRBuilder` stage-graph preservation | X.5.3.6 (X.5.3 series) | `ScenaIR` carries stage graph; deterministic ordering; backward compat for host-style scenas; 5 focused tests pass |
| X.5.3.8 | Parser: Scena Stage Blocks | Completed | Extended ANTLR4/AST parser layer to emit stage blocks with invocations, governance annotations, and goto/when/on_error transitions; `IRBuilder` consumes new AST shape, wires `entry_stage` from stage traversal | X.5.3.7, X.5.3 grammar | Parser recognizes stage sections; source_order preserved; host-style backward compat; 5 focused tests pass |
| X.5.4.10.A.1 | ScenaAST from EffectiveIR | Completed | Added `ScenaAST.from_effective_ir()` classmethod to `chorais/scena/ast.py`; deterministic stage/transition projection, governance metadata preservation, and backward-compatible host-style handling | X.5.3.7, X.5.3.8, X.5.4.10.A | `ScenaAST` constructible from `ScenaEffectiveIR`; 6 focused tests pass; unblocks bridge pipeline |
| X.5.4.10.A | Chord → Scena Semantic Bridge | Completed | Implemented `chord_to_scena()` 8-step pipeline in `chord/bootstrap/chord_to_scena.py`: parse → FileIR → EffectiveIR → ScenaAST → validate → expand → canonicalise; all internal exceptions normalised to canonical error family | X.5.4.10.A.1, X.5.4.10.A2, X.5.3 | Pipeline produces `CanonicalScena` from Chord source; 13 focused tests pass; host-style backward compat preserved |
| X.5.4.10.A2 | Canonical Ingestion Error Normalisation | Completed | Defined `ChordIngestionError` base class and 5 concrete subclasses (`ChordParseError`, `ChordIRError`, `ChordScenaValidationError`, `ChordExpansionError`, `ChordCanonicalisationError`) in `chord/errors.py`; deterministic `format()` and canonical `code` per class | X.5.4.10.A | Error family implemented; no internal exception leaks past bridge; 38 focused tests pass |
| X.5.4.10.B | Deterministic Runtime Context Builder | Completed | Implemented `RuntimeContext` frozen dataclass and `build_runtime_context()` 10-step pipeline in `chorais/runtime/context_builder.py`; no UUIDs/timestamps; same scena always produces same context; provider/tool/memory/governance resolved deterministically | X.5.4.10.A, X.5.4.10.A2 | Builder deterministic across all inputs; `ChordIRError` raised for invalid entries; 49 focused tests pass |
| X.5.4.10.C | Public Bootstrap Entry Point | Completed | Implemented `run_chord_source()` and `run_chord_file()` in `chord/bootstrap/run_chord.py`; wired `_BootstrapStageExecutor`, `_BootstrapTransitionRouter`, and `DefaultRuntimeLoop`; added `ChordRuntimeError` to `chord/errors.py` | X.5.4.10.B, X.5.4.6.A | Full source-to-`RuntimeResult` pipeline; 14 focused tests pass |
| X.5.4.10.D | Source-Driven Golden Tests | Completed | Created 7 fixture directories plus errors golden corpus in `tests/golden/`; generated `canonical_scena.json`, `runtime_context.json`, `executable_plan.json`, `runtime_result.json` per fixture; added `test_golden_ingestion.py`, `test_golden_runtime.py`, `test_golden_errors.py` regression suites | X.5.4.10.C | 12 golden tests + 42 subtests pass; pipeline reproducibility locked as regression contract |
| X.5.4.10.E | CLI: chord run command | Completed | Added `chord/cli.py` with argparse-based `chord run <path> [--encoding]` subcommand; delegates to `run_chord_file()`, prints `RuntimeResult` as canonical JSON, maps errors to exit code 1; `[project.scripts]` entrypoint wired in `pyproject.toml` | X.5.4.10.C | 3 CLI tests pass; smoke-tested with `python -m chord.cli run` |
| X.5.4.1+ | Runtime implementation subtickets | Pending | Remaining routing/tooling/runtime-loop subtickets | X.5.4.2.B | Each subticket ships implementation + focused regression + cumulative gate |

## Decision Log

- 2026-04-07: Created dedicated X.5.4 session log to keep runtime execution tracking isolated from completed X.5.3 canonicalisation history.
- 2026-04-07: X.5.4.0 preamble accepted as baseline scope: single-persona runtime substrate only; multi-persona and scaling explicitly out of scope.
- 2026-04-07: Determinism and governance-first constraints elevated to architecture-level requirements before implementation tickets begin.
- 2026-04-07: X.5.4.0 updated authority accepted: implementation language is Python and all deliverables are under `chorais/runtime` plus docs/spec schema artifacts.
- 2026-04-07: Replaced placeholder `ScenaRuntime` with a concrete runtime data container to satisfy no-placeholder implementation policy.
- 2026-04-07: X.5.4.1.A locked `PersonaRuntimeContextBuilder` in `chorais/runtime/context.py` as the authoritative construction boundary for governance-bound runtime context creation.
- 2026-04-07: Trace ID policy for X.5.4.1.A set to unique-per-build generation (`trace-<uuid5>`) while canonical serialization determinism is enforced per-context instance.
- 2026-04-07: X.5.4.1.B locked all five OQ decisions as code: OQ-2 (`stage_locals`), OQ-3 (`memory_deltas` grouped by stage), OQ-4 (`redaction_metadata` on `ToolInvocationRequest`), and OQ-5 (`source` on `RuntimeTraceEvent` + `RUNTIME_TRACE_EVENT_SOURCES`). OQ-1 implemented as `PredicateIR` + `ExecutableTransition` in `chorais/runtime/executable_plan.py`.
- 2026-04-07: X.5.4.1.B `ExecutablePlanBuilder` uses a `governance_resolver: Callable[[str], Mapping[str, Any] | None]` signature — profile ID string in, resolved profile dict or None out — decoupling the builder from loader implementation details.
- 2026-04-07: Entry stage resolution order locked: explicit `metadata.entry_stage_id` hint → single root (no incoming edges) → lexicographic minimum of multiple roots → cycle fallback to lowest canonical index.
- 2026-04-07: X.5.4.2.A locked StageExecutor dependency injection via constructor-injected protocols: `ToolInvokerProtocol`, `MemoryAdapter`, and `PredicateEvaluatorProtocol`.
- 2026-04-07: X.5.4.2.A locked canonical stage config shapes on `ExecutableStage.config` while preserving compatibility aliases on `ExecutableStage` (`stage_type` ↔ `stage_kind`, `config` ↔ `payload`).
- 2026-04-07: X.5.4.2.A locked CompositeStage execution as recursive `DefaultStageExecutor.execute()` calls; no parallel composite executor hierarchy will be introduced.
- 2026-04-07: X.5.4.2.A locked DecisionStage output semantics: `PredicateEvaluatorProtocol.evaluate()` returns a dict written into `StageResult.outputs[output_key]` and traced with `transition_decision`.
- 2026-04-07: X.5.4.2.A locked StageExecutor ownership of stage-scoped memory delta initialization (`state.memory_deltas[stage_id] = []`) and stage-local lifecycle (create → mutate → clear per stage).
- 2026-04-07: X.5.4.2.A locked canonical error handling: catch `Exception`, convert to runtime `CanonicalError`, emit `error_raised` / `policy_violation`, and do not raise governance violations out of StageExecutor.
- 2026-04-07: X.5.4.2.A locked composite recursion guardrail in runtime state: `RuntimeState.recursion_depth` enforced against governance metadata key `max_composite_recursion_depth` (default 32), returning canonical error `runtime.stage.recursion_limit_exceeded` on breach.
- 2026-04-07: X.5.4.1.A.1 aligned governance surface with StageExecutor by propagating `max_composite_recursion_depth` into `PersonaRuntimeContext.governance_metadata` during context construction, using deterministic default `32` when omitted by the governance profile.
- 2026-04-07: X.5.4.2.B was implemented against the D1 delta, not the broader draft: policy keys now align strictly with existing runtime surfaces (`governance_metadata`, `stage_policies`, capability profile) and no new retry/circuit-breaker schema was introduced.
- 2026-04-07: X.5.4.2.B locked policy error namespace to `runtime.policy.*`, including new codes `runtime.policy.max_stage_limit_exceeded` and `runtime.policy.circuit_breaker_open`; timeout remains declared but intentionally deferred.
- 2026-04-07: X.5.4.2.B locked max-stage semantics to pre-execution increment with enforcement `state.stage_counter > max_stages_executed`, allowing exactly `max_stages_executed` attempts.
- 2026-04-07: X.5.4.2.B locked simple retry semantics to `StagePolicy.max_retries`: immediate deterministic retry on any non-policy error, no `retry_on` list, no backoff strategy.
- 2026-04-07: X.5.4.2.B locked simple circuit-breaker semantics to `StagePolicy.circuit_breaker_enabled`: a stage that ends in `error` opens its breaker in `_policy_state`, and subsequent executions fail fast with `runtime.policy.circuit_breaker_open`.
- 2026-04-07: X.5.4.3.A locked TransitionRouter ordering as `error -> predicate -> decision -> unconditional`, with deterministic transition tie-break by lexicographic `transition_id`, delegated predicate evaluation, and canonical router trace events emitted with `source="router"`.
- 2026-04-07: X.5.4.3.B locked evaluator purity boundaries: no `RuntimeState`/`PersonaRuntimeContext` mutation, no trace emission, no randomness/wall-clock usage, and memory access limited to `MemoryAdapter.read(...)`.
- 2026-04-07: X.5.4.3.B locked evaluator failure contract: all failures map to canonical error `runtime.router.predicate_evaluation_error` with origin `predicate_evaluator`, and router terminates through canonical error payload when evaluator returns an error.
- 2026-04-07: X.5.4.4.B locked provider boundary ownership in `DefaultProviderAdapter`: capability discovery, deterministic target binding, and provider/workspace invocation/error mapping are provider-layer concerns, not ToolInvoker concerns.
- 2026-04-07: X.5.4.4.C locked governance boundary ownership in `DefaultToolGovernanceEnforcer`: pre-flight allow/deny/schema/sensitive checks and post-flight redaction are governance-layer concerns, not ToolInvoker concerns.
- 2026-04-07: X.5.4.4.A.D1 locked ToolInvoker as orchestration-only with six-step evented pipeline (`start -> governance_preflight -> provider_binding -> provider_call -> governance_postflight -> end`) and no provider/governance branching.
- 2026-04-07: Cleanup pass completed: StageExecutor no longer performs tool/provider/max-tool-call policy decisions; those checks are owned by ToolInvoker delegation path (4.B + 4.C), while StageExecutor retains runtime-loop concerns (stage limits, retry, circuit breaker, recursion guardrails).
- 2026-04-07: X.5.4.5.A locked MemoryAdapter as the only backend-touching memory transport boundary; StageExecutor and PredicateEvaluator consume adapter contract outputs only.
- 2026-04-07: X.5.4.5.B locked memory policy ownership in `DefaultMemoryGovernanceEnforcer` (scope and operation authorization, payload validation, sensitive-data checks, deterministic redaction); MemoryAdapter delegates policy checks to governance layer.
- 2026-04-07: X.5.4.2.A.D2 locked StageExecutor memory orchestration order to `memory_operation_start -> memory_governance_preflight -> memory_adapter_call -> memory_governance_postflight -> memory_operation_end` with `source="stage_executor"`, while preserving canonical `error_raised`/`policy_violation` emission.
- 2026-04-07: X.5.4.6.A locked `DefaultRuntimeLoop` orchestration responsibilities to loop-level control flow only (stage execution dispatch, routing dispatch, termination policy, and loop trace events), with tool/provider/memory governance remaining delegated to StageExecutor and lower layers.
- 2026-04-07: X.5.4.6.A locked runtime loop trace surface to `runtime_loop_start`, `stage_execution_start`, `stage_execution_end`, and `runtime_loop_terminated` emitted with `source="runtime_loop"`; router trace ownership remains in TransitionRouter and is appended from `NextStep.routing_metadata.trace_events`.
- 2026-04-07: X.5.4.6.B locked observability as a read-only instrumentation layer: it can consume state/stage/router signals and emit loop-owned observability events, but must not alter runtime control flow or governance outcomes.
- 2026-04-07: X.5.4.6.B locked loop-owned observability event kinds to `runtime_loop_observability_start`, `stage_observability_start`, `stage_observability_end`, `routing_observability`, and `runtime_loop_observability_end` with `source="runtime_loop"`.
- 2026-04-07: X.5.4.6.C locked debug mode activation precedence to `RuntimeLoopConfig(debug_mode=True)` OR governance metadata flag `governance_metadata["debug"]["runtime_loop_debug"]`; debug mode remains opt-in and metadata-only.
- 2026-04-07: X.5.4.6.C locked debug capture surface to `RuntimeResult.debug_snapshots` with no new runtime trace event kinds and no control-flow branching changes.
- 2026-04-07: X.5.4.6.C locked debug hooks as optional callbacks in `DefaultPredicateEvaluator`, `DefaultToolGovernanceEnforcer`, and `DefaultMemoryGovernanceEnforcer`; callbacks are best-effort and non-fatal.
- 2026-04-07: X.5.4.7.C locked compaction to post-hoc utility (`chorais/runtime/trace_compactor.py`) and explicitly out of runtime loop execution path; compaction is pure and deterministic.
- 2026-04-07: X.5.4.7.C locked safety boundary: compacted traces are governance-validated (`DefaultTraceGovernanceValidator`) and the compactor deterministically falls back to the original trace if any rule would violate 7.B constraints.
- 2026-04-07: X.5.4.7.C locked primary reduction rule to successful redundant tool wrappers only: remove `tool_invocation` wrapper while retaining `tool_result` enriched with `span_compaction` metadata. `policy_violation`/`error_raised` events are never removed.
- 2026-04-07: X.5.4.8.C locked introspection as read-only utility (`chorais/runtime/governance_profile_introspector.py`) with no runtime loop/stage executor/tool/memory integration; intended for developer diagnostics and CI validation only.
- 2026-04-07: X.5.4.8.C locked source precedence reconstruction to mirror resolver layer order (`global -> profile -> environment -> persona -> stage -> tool -> memory`) while keeping policy merge logic unchanged.
- 2026-04-07: X.5.4.8.C locked conflict surfacing semantics as diagnostic-only: whenever multiple distinct source values exist for a key, report conflict with deterministic resolution annotation `highest_precedence_wins:<source>`.
- 2026-04-07: X.5.4.7.A locked `DefaultTraceAuditor` as pure post-hoc analyser: no new trace events, no mutation of trace/observability inputs, no external I/O. Routing path reconstructed from `stage_execution_start` events in `logical_time` order. Policy violation `origin` extracted from trace event `source` field. Observability cross-check covers stages, tools, memory ops, and policy violation counts independently. Anomaly code fixed as `runtime.audit.observability_mismatch` with `field`, `trace_count`, `observability_count` metadata.
- 2026-04-07: X.5.4.7.B locked 10 violation codes as the canonical governance vocabulary: `missing_required_field`, `unknown_event_kind`, `unexpected_field`, `invalid_source_for_event`, `forbidden_timestamp`, `forbidden_sensitive_payload`, `logical_time_regression`, `missing_required_event`, `invalid_stage_event_order`, `invalid_operation_event_order`. Source constraints cover runtime_loop/router/tool_invoker/stage_executor/memory_adapter assignments. Tool start↔end pairing uses per-stage FIFO queue (end events carry no invocation_index; start does). Memory op pairing uses (stage_id, scope, operation) FIFO queue. Forbidden key checks scan top-level metadata keys only (deterministic, rule-based, no regex).
- 2026-04-07: X.5.4.7.B governance hardening added explicit required-event checks for router routing completion (`routing_start` requires `routing_selected|routing_terminated`), stage error status (`stage_execution_end.status == "error"` requires `error_raised`), and policy error surfacing (`error_raised.code` prefixed `runtime.policy.` requires matching `policy_violation`). Also added stage-boundary ordering enforcement so tool/memory events must occur inside stage start/end windows.
- 2026-04-07: X.5.4.8.A locked governance profile resolution as a deterministic merge boundary in `DefaultGovernanceProfileResolver`: merge order is `global -> profile -> environment -> persona -> stage -> tool -> memory`, with numeric values merged by restrictive minimum, booleans replaced by higher-precedence value, mapping keys merged recursively, and lists canonicalized deterministically.
- 2026-04-07: X.5.4.8.A locked canonical governance resolver errors to `origin="governance_resolver"` with explicit codes `runtime.governance.unknown_profile`, `runtime.governance.incompatible_policy_version`, `runtime.governance.policy_conflict`, and `runtime.governance.missing_policy_family`; `CanonicalErrorOrigin` contract updated to include `governance_resolver`.
- 2026-04-07: X.5.4.8.A integration uses immutable context replacement (`dataclasses.replace`) via resolver method `apply_to_context(...)`; no in-place mutation of `PersonaRuntimeContext`.
- 2026-04-07: X.5.4.8.B locked policy violation handling as deterministic post-evaluation mapping in `DefaultPolicyViolationHandler`: action resolution precedence is `per_code -> per_origin -> default` from `context.governance_metadata["policy_violation_policies"]`, with actions `fatal|warn|escalate`.
- 2026-04-07: X.5.4.8.B locked malformed/incomplete violation wrapping to canonical error code `runtime.governance.invalid_violation_payload` and origin `policy_violation_handler`, preserving the original payload in metadata.
- 2026-04-07: X.5.4.8.B locked trace emission contract to `policy_violation` events with metadata keys `code`, `origin`, `stage_id`, `severity`, `terminate_run`, `termination_reason` and `source="policy_violation_handler"`; runtime trace source contract extended accordingly.
- 2026-04-07: X.5.4.9.A locked determinism validation as non-invasive post-hoc contract checking in `DefaultDeterminismContractValidator`; no runtime execution behavior changes, no new trace event kinds, and no enforcement side-effects.
- 2026-04-07: X.5.4.9.A locked five determinism violation domains under `runtime.determinism.*`: `invalid_input`, `execution_drift`, `trace_drift`, `termination_drift`, `schema_drift`.
- 2026-04-07: X.5.4.9.A locked schema drift checks to both event-kind and source enum parity against `docs/specs/runtime_trace_schema.json`; source enum was extended with `policy_violation_handler` for contract alignment.
- 2026-04-07: X.5.4.9.B locked runtime validation harness orchestration in `tests/runtime_validation/harness.py` to execute governance resolution -> runtime loop -> trace governance validation -> trace audit -> determinism validation using deterministic in-memory provider/memory adapters.
- 2026-04-07: X.5.4.9.B fixed fixture-to-runtime parity issues: governance profiles loaded from context payload are normalized to list-backed policy families before resolution (avoids tuple/list conflict drift), and the linear fixture binding keys enforce deterministic write-before-read memory access.
- 2026-04-07: X.5.3.7 locked `ScenaIR.stages` as `dict[str, StageIR]` keyed by `{lowercased_name}__{source_order}` for deterministic ordering with no collision risk; `entry_stage` null for host-style scenas.
- 2026-04-07: X.5.3.7 locked transition target validation in `IRBuilder.build_scena_ir`: reference to unknown stage raises `ValueError`; `entry_stage` hint must reference a known stage or raises `ValueError`.
- 2026-04-07: X.5.3.8 locked stage AST shape as list under `"stages"` key in scena body section; each stage carries `name`, `source_order`, optional `governance` (policy+profile), `invocations` list, and `transitions` list.
- 2026-04-07: X.5.3.8 locked transition AST shapes: `goto` carries `target_stage`; `when` carries `predicate` + `target_stage`; `on_error` carries `target_stage`. `IRBuilder` resolves target stage names via key lookup without requiring a pre-pass.
- 2026-04-07: X.5.4.10.A.1 locked `ScenaAST.from_effective_ir()` as the authoritative classmethod that converts `ScenaEffectiveIR` → `ScenaAST`; it is the only supported path from effective IR into the canonicalisation pipeline.
- 2026-04-07: X.5.4.10.A.1 locked transition projection semantics in `from_effective_ir`: top-level `ScenaAST.transitions` are projected from stage-local `TransitionIR` entries with resolved name-to-name mapping; `goto` → condition `None`, `when` → predicate string, `on_error` → condition `"__error__"`.
- 2026-04-07: X.5.4.10.A locked the Chord → CanonicalScena bridge pipeline to 8 deterministic steps in `chord/bootstrap/chord_to_scena.py`; the `_BootstrapRegistry` satisfies the `ScenaRegistry` protocol using only parsed source declarations, with no external registry calls.
- 2026-04-07: X.5.4.10.A locked the ingestion error boundary: every internal exception raised inside `chord_to_scena()` is caught and re-raised as the appropriate canonical subclass; no internal exception type (`ParseException`, `ValueError`, etc.) may leak past the bridge.
- 2026-04-07: X.5.4.10.A2 locked the canonical error family hierarchy in `chord/errors.py` with `ChordIngestionError` as a non-instantiable base and five concrete subclasses; all error codes use `chord.*` namespace for machine readability.
- 2026-04-07: X.5.4.10.A2 locked `ChordIngestionError.format()` output contract: `[{code}] {message}` (base), extended with `" at line {line}:{column}"` when location available, and `" in \"{filename}\""` when filename present; `__str__` delegates to `format()`.
- 2026-04-07: X.5.4.10.B locked `RuntimeContext` as a `@dataclass(frozen=True, slots=True)` with `MappingProxyType` for all dict fields to enforce immutability at the type boundary.
- 2026-04-07: X.5.4.10.B locked initial stage resolution order: explicit `metadata.entry_stage_id` hint → single root by topological analysis → lexicographic minimum among multiple roots → cycle fallback to lex-min of all stage IDs.
- 2026-04-07: X.5.4.10.B locked tool registry auto-discovery: scans all stage invocations for `kind == "tool"` and derives a deterministic `{target: {kind: "tool", sources: [stage_ids...]}}` mapping when no explicit registry is declared in metadata.
- 2026-04-07: X.5.4.10.B locked memory registry auto-discovery: uses `metadata.values["memory_scopes"]` when present; falls back to a deterministic set of scope names found in memory invocations across all stages.
- 2026-04-07: X.5.4.10.C locked `_BootstrapStageExecutor` as the minimal deterministic no-op executor: increments `state.stage_counter`, records `stage:{stage_id}` output key, returns `StageResult(status="success")`. No provider/tool/memory calls.
- 2026-04-07: X.5.4.10.C locked `_BootstrapTransitionRouter` deterministic routing: follows first sorted outgoing transition by `(priority, transition_id)` tie-break; returns `terminate_success` when no outgoing edges exist.
- 2026-04-07: X.5.4.10.C locked all persona/correlation/trace/seed identifiers in `_to_persona_runtime_context()` as deterministic composites of `scena_id` (e.g. `f"persona:{scena_id}"`) to guarantee reproducibility with no UUID/timestamp injection.
- 2026-04-07: X.5.4.10.C locked `ChordRuntimeError` in `chord/errors.py` as a standalone (non-`ChordIngestionError`) exception with code `chord.runtime_error`; `message`, `filename`, and `underlying` fields; `format()` contract mirrors ingestion family.
- 2026-04-07: X.5.4.10.D locked golden fixture corpus at `tests/golden/` with 7 non-error scenario directories (`simple`, `multi_stage`, `transitions`, `invocations`, `governance`, `expansions`, `host_style`) each carrying `input.chord`, `canonical_scena.json`, `runtime_context.json`, `executable_plan.json`, and `runtime_result.json`.
- 2026-04-07: X.5.4.10.D locked golden test comparison strategy to `_stable_json()` (`json.dumps(sort_keys=True, indent=2)`) to avoid Python dict/list/tuple representation drift, and normalises absolute file paths to workspace-relative before snapshot comparison.
- 2026-04-07: X.5.4.10.D locked error golden corpus to 6 snapshots under `tests/golden/errors/` covering `parse_error`, `ir_error`, `validation_error`, `expansion_error`, `canonicalisation_error`, and `runtime_error` with deterministic code/message/filename fields.
- 2026-04-07: X.5.4.10.E (CLI) locked `chord run` as a single argparse subcommand with one positional `path` and one optional `--encoding` (default `utf-8`); output is `to_canonical_dict(result)` serialised as JSON with `sort_keys=True, indent=2` to stdout; ingestion/runtime errors go to stderr with exit code 1; I/O errors format as `[chord.io_error] ...`.
- 2026-04-07: X.5.4.10.E (CLI) `[project.scripts]` entry `chord = "chord.cli:main"` added to `pyproject.toml`; module is also invocable as `python -m chord.cli`.

## Bundle Progress Delta - X.5.4.0

Requirement coverage:
- AC1 complete: all Section 5 contracts implemented in `chorais/runtime/runtime_classes.py` as dataclasses, TypedDict, and Protocol interfaces.
- AC2 complete: deterministic canonical serialization helpers implemented (`to_canonical_dict`, `to_canonical_json`) with sorted keys and 2-space indent.
- AC3 complete: contracts include explicit policy/trace/error surfaces (`ToolInvocationRequest`, `ToolInvocationResult`, `StageResult`, `RuntimeTraceEvent`, adapter result types).
- AC4 complete: no execution loop algorithms were added; data-model boundary preserved.
- AC5 complete: no new package created; implementation stays in existing `chorais/runtime` module.

Implementation summary:
- Added `chorais/runtime/runtime_classes.py` with X.5.4.0 canonical runtime contracts.
- Updated `chorais/runtime/scena_runtime.py` from placeholder to concrete `ScenaRuntime` data container with canonical export methods.
- Updated `chorais/runtime/__init__.py` exports for runtime contract symbols.
- Added `docs/specs/runtime_data_model.md` and `docs/specs/runtime_invariants.md`.
- Added `docs/specs/runtime_trace_schema.json` for canonical runtime trace event schema.
- Added focused tests in `tests/unit/test_runtime_data_model_x5400.py`.

## Test Delta - X.5.4.0

New tests:
- `tests/unit/test_runtime_data_model_x5400.py`

Focused validation:
- `python -m unittest tests.unit.test_runtime_data_model_x5400` -> 6 passed.

Adjacent regression sanity:
- `python -m unittest tests.unit.test_runtime_context_x41_models tests.unit.test_runtime_execution_engine` -> 22 passed.

## Final Comparison Template

- What matched baseline assumptions: Runtime contracts are explicit, deterministic, adapter-bounded, and trace-ready.
- What diverged intentionally: `ScenaRuntime` is now a concrete data container in X.5.4.0 rather than waiting for later tickets.
- What diverged unexpectedly: none observed.
- Residual gaps by severity: none — all five open questions from X.5.4.0 have been resolved and locked (see Open Question Resolutions section below).
- Recommendations: apply locked decisions to affected downstream tickets before X.5.4.1.B and X.5.4.2 implementation begins.

## Bundle Progress Delta - X.5.4.1.B

Requirement coverage:
- AC1 complete: `ExecutablePlanBuilder` implemented in `chorais/runtime/executable_plan.py`.
- AC2 complete: builder enforces deterministic 8-step pipeline (validate → stage index → transition graph + predicate IR → entry stage → stage policies → tool policies → construct plan → validate invariants).
- AC3 complete: `PredicateIR` normalises all four predicate kinds (`always`, `conditional`, `error`, `never`) from `CanonicalTransition.type` and `CanonicalTransition.condition`.
- AC4 complete: `ExecutableTransition` carries `transition_id` (deterministic `from:to:index` key), `predicate_ir`, and `priority`.
- AC5 complete: entry stage resolution implements full 4-step fallback chain with explicit validation of metadata hints.
- AC6 complete: `StagePolicy` binds from governance profile stage overrides + `execution_limits`; `ToolPolicy` binds from capability allowlist + governance denylist + tool registry config.
- AC7 complete: `ExecutablePlanBuilder` raises typed errors (`ExecutablePlanValidationError`, `ExecutablePlanGovernanceError`, `ExecutablePlanBuildError`) for every invalid input scenario.
- AC8 complete: All OQ-2/3/4/5 code changes applied to `runtime_classes.py` and `runtime_trace_schema.json`.

Implementation summary:
- Created `chorais/runtime/executable_plan.py` with: `PredicateKind`, `PredicateIR`, `ExecutableTransition`, `StagePolicy`, `ToolPolicy`, error hierarchy, `_normalise_predicate` helper, `ExecutablePlanBuilder`.
- Extended `chorais/runtime/runtime_classes.py` (OQ-2/3/4/5): `RuntimeTraceEventSource`, `RUNTIME_TRACE_EVENT_SOURCES`, `SensitivityLabel`, `source` field on `RuntimeTraceEvent`, `stage_locals` on `RuntimeState`, `memory_deltas` changed to `dict[str, list[dict]]`, `redaction_metadata` on `ToolInvocationRequest`.
- Updated `docs/specs/runtime_trace_schema.json`: added `source` to required + properties with locked enum.
- Updated `chorais/runtime/__init__.py`: all new symbols exported from both modules.
- Added focused test suite `tests/unit/test_executable_plan_builder_x541b.py` (40 tests, 15 acceptance criteria classes).

## Test Delta - X.5.4.1.B

New tests:
- `tests/unit/test_executable_plan_builder_x541b.py` (40 tests)

Focused validation:
- `python -m pytest tests/unit/test_executable_plan_builder_x541b.py -v` → 40 passed.

Adjacent regression sanity:
- `python -m pytest tests/unit/` → 1951 passed, 4 pre-existing failures (unrelated `__slots__` patching issue in `test_provider_runtime_orchestration_x465.py`).

## Bundle Progress Delta - X.5.4.2.A

Requirement coverage:
- AC1 complete: `StageExecutor` protocol and concrete `DefaultStageExecutor` implemented in `chorais/runtime/stage_executor.py`.
- AC2 complete: all six canonical stage types are supported: `prompt`, `tool`, `decision`, `composite`, `terminal`, and `error`.
- AC3 complete: deterministic execution is enforced via explicit `RuntimeState.logical_time`, stable event IDs, deterministic binding resolution, and sorted trace output.
- AC4 complete: stage-local lifecycle is implemented in `DefaultStageExecutor` with per-stage initialization, mutation during execution, and clearing at stage end.
- AC5 complete: grouped memory deltas are populated only under `state.memory_deltas[stage_id]` and all memory reads/searches/writes flow through `MemoryAdapter`.
- AC6 complete: StageExecutor emits canonical trace events with `source="stage_executor"`, while delegated tool and memory events emit `source="tool_invoker"` and `source="memory_adapter"`.
- AC7 complete: focused suite `tests/unit/test_stage_executor_x542a.py` passes and adjacent runtime regression slice remains green.

Implementation summary:
- Added `chorais/runtime/stage_executor.py` with:
  - `ToolInvokerProtocol`
  - `PredicateEvaluatorProtocol`
  - `StageExecutor`
  - `DefaultStageExecutor`
- Extended `chorais/runtime/runtime_classes.py` with:
  - runtime `CanonicalError` TypedDict + severity/origin literals
  - `ExecutableStageType`
  - compatibility aliases `ExecutableStage.stage_type` and `ExecutableStage.config`
  - `RuntimeState.logical_time`
  - `RuntimeState.recursion_depth`
  - typed `StageResult.errors: list[CanonicalError]`
- Updated `chorais/runtime/__init__.py` exports for StageExecutor symbols and new runtime contract types.
- Added focused test suite `tests/unit/test_stage_executor_x542a.py` covering all six stage types, deterministic trace ordering, stage-local lifecycle, grouped memory deltas, governance denials, canonical error capture, and recursion guardrails.

## Test Delta - X.5.4.2.A

New tests:
- `tests/unit/test_stage_executor_x542a.py` (16 tests)

Focused validation:
- `python -m pytest tests/unit/test_stage_executor_x542a.py -q` → 16 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_data_model_x5400.py tests/unit/test_persona_runtime_context_x541a.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_stage_executor_x542a.py -q` → 71 passed.

Cumulative unit gate:
- `python -m pytest tests/unit/ --tb=short` → 1967 passed, 4 pre-existing failures (unchanged `ProviderExecutionRuntime.__slots__` patching issue in `tests/unit/test_provider_runtime_orchestration_x465.py`).

## Bundle Progress Delta - X.5.4.1.A.1

Requirement coverage:
- AC1 complete: `context.governance_metadata["max_composite_recursion_depth"]` is always populated by `PersonaRuntimeContextBuilder.build()`.
- AC2 complete: StageExecutor’s recursion-limit lookup is now satisfied by constructed context data rather than depending on runtime fallback behavior.
- AC3 complete: governance loader and context builder now produce deterministic recursion-limit propagation, with explicit value passthrough and default `32` when absent.
- AC4 complete: focused tests added for both explicit and default propagation; existing context and StageExecutor slice remains green.

Implementation summary:
- Updated `chorais/runtime/context.py` to include `max_composite_recursion_depth` in `governance_metadata` during `PersonaRuntimeContext` construction.
- Applied deterministic defaulting in the builder via `int(governance_profile.get("max_composite_recursion_depth", 32))`.
- Added focused tests to `tests/unit/test_persona_runtime_context_x541a.py` covering explicit propagation and default fallback.

## Test Delta - X.5.4.1.A.1

New tests:
- Added 2 assertions/tests to `tests/unit/test_persona_runtime_context_x541a.py` for explicit and default recursion-limit propagation.

Focused validation:
- `python -m pytest tests/unit/test_persona_runtime_context_x541a.py tests/unit/test_stage_executor_x542a.py -q` → 27 passed.

## Bundle Progress Delta - X.5.4.2.B

Requirement coverage:
- AC1 complete: `DefaultStageExecutor` now enforces max stage count, per-stage `max_tool_calls`, tool allow/deny, provider allowlist, memory scope permissions, recursion depth continuity, simple retry via `max_retries`, and boolean circuit breaker behavior.
- AC2 complete: all policy violations now emit canonical errors in the `runtime.policy.*` namespace plus `policy_violation` / `error_raised` trace events.
- AC3 complete: the implementation uses no new policy schema; all enforcement reads current runtime surfaces only.
- AC4 complete: timeout remains declared in `stage_policies` but is not enforced in StageExecutor; enforcement is deferred to the runtime loop.
- AC5 complete: behavior is deterministic and focused tests pass.

Implementation summary:
- Updated `chorais/runtime/context.py` to propagate `max_stages_executed` into `PersonaRuntimeContext.governance_metadata`, sourcing from governance profile or `execution_limits.max_stages`, defaulting to `100`.
- Updated `chorais/runtime/stage_executor.py` to add:
  - global max-stage guard via `governance_metadata["max_stages_executed"]`
  - simple retry loop via `StagePolicy.max_retries`
  - boolean circuit breaker via `StagePolicy.circuit_breaker_enabled`
  - governance-aware tool/provider/memory access checks using existing context surfaces
  - post-execution circuit-breaker state persistence in `state.accumulated_outputs["_policy_state"]`
- Added focused policy suite `tests/unit/test_stage_execution_policies_x542b.py`.
- Extended `tests/unit/test_persona_runtime_context_x541a.py` with `max_stages_executed` propagation coverage.

## Test Delta - X.5.4.2.B

New tests:
- `tests/unit/test_stage_execution_policies_x542b.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_stage_execution_policies_x542b.py -q` → 8 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_persona_runtime_context_x541a.py tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_runtime_data_model_x5400.py -q` → 81 passed.

Cumulative unit gate:
- `python -m pytest tests/unit/ --tb=short` → 1977 passed, 4 pre-existing failures (unchanged `ProviderExecutionRuntime.__slots__` patching issue in `tests/unit/test_provider_runtime_orchestration_x465.py`).

## Bundle Progress Delta - X.5.4.3.A

Requirement coverage:
- AC1 complete: `TransitionRouter` protocol and deterministic `DefaultTransitionRouter` implemented in `chorais/runtime/transition_router.py`.
- AC2 complete: all canonical transition categories are supported with runtime-surface-aligned interpretation (`error`, `conditional`, decision-value branches, and `always` unconditional transitions).
- AC3 complete: predicate evaluation is delegated to injected `PredicateEvaluatorProtocol.evaluate(...)`; router consumes only the returned `value`.
- AC4 complete: error routing precedence enforced before all other route classes.
- AC5 complete: all termination conditions are mapped (`no_outgoing_transitions`, `unhandled_error`, `terminal_stage_reached`, `policy_violation`) and returned in `NextStep.termination_reason`.
- AC6 complete: canonical router events emitted in deterministic order with `source="router"` and attached under `NextStep.routing_metadata["trace_events"]`.
- AC7 complete: focused router test suite passes; adjacent runtime regression slice remains green.

Implementation summary:
- Added `chorais/runtime/transition_router.py` with:
  - `TransitionRouter` protocol
  - `DefaultTransitionRouter` default implementation
  - deterministic route selection and tie-break behavior
  - canonical router error mapping for `runtime.router.no_matching_decision_branch` and `runtime.router.ambiguous_unconditional_transitions`
  - termination mapping and router trace emission
- Updated `chorais/runtime/runtime_classes.py`:
  - extended `RuntimeTraceEventKind` enum with router-specific event kinds (`routing_start`, `predicate_evaluated`, `decision_evaluated`, `routing_selected`, `routing_terminated`)
  - extended `NextStep` with `termination_reason` and `routing_metadata` for routing outputs
- Updated `docs/specs/runtime_trace_schema.json` to keep `event_kind` enum synchronized with the new router event kinds.
- Updated `chorais/runtime/__init__.py` exports to include `TransitionRouter` and `DefaultTransitionRouter`.
- Added focused tests `tests/unit/test_transition_router_x543a.py` (10 tests).

## Test Delta - X.5.4.3.A

New tests:
- `tests/unit/test_transition_router_x543a.py` (10 tests)

Focused validation:
- `python -m pytest tests/unit/test_transition_router_x543a.py -q` → 10 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_runtime_data_model_x5400.py -q` → 80 passed.

## Bundle Progress Delta - X.5.4.3.B

Requirement coverage:
- AC1 complete: `PredicateEvaluatorProtocol` and `DefaultPredicateEvaluator` implemented in `chorais/runtime/predicate_evaluator.py` and exported from `chorais/runtime/__init__.py`.
- AC2 complete: evaluator supports all required IR node families (`and`/`or`/`not`, `eq`/`neq`/`gt`/`lt`/`gte`/`lte`, `value`, `var`, `memory_read`) and handles legacy decision-stage conditional IR as standard predicate evaluation.
- AC3 complete: evaluator is side-effect-free with respect to runtime/context structures; focused tests assert deterministic output and no state/context mutation.
- AC4 complete: memory reads are delegated through `MemoryAdapter.read(...)` only; no write/search calls are used.
- AC5 complete: all evaluator failures are canonicalized to `runtime.router.predicate_evaluation_error` with `origin="predicate_evaluator"`.
- AC6 complete: focused evaluator suite is passing and deterministic.

Implementation summary:
- Added `chorais/runtime/predicate_evaluator.py` with deterministic recursive interpreter and canonical error mapping.
- Updated `chorais/runtime/stage_executor.py` and `chorais/runtime/transition_router.py` to consume the shared predicate evaluator protocol.
- Updated router behavior to terminate with canonical error payload when evaluator returns an error.
- Extended runtime canonical error origin set in `chorais/runtime/runtime_classes.py` to include `predicate_evaluator`.
- Added focused test suite `tests/unit/test_predicate_evaluator_x543b.py` (9 tests).

## Test Delta - X.5.4.3.B

New tests:
- `tests/unit/test_predicate_evaluator_x543b.py` (9 tests)

Focused validation:
- `python -m pytest tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_transition_router_x543a.py -q` → 19 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py -q` → 89 passed.

## Bundle Progress Delta - X.5.4.4.B

Requirement coverage:
- AC1 complete: `DefaultProviderAdapter` implements `ProviderAdapterProtocol` in `chorais/runtime/provider_adapter.py`.
- AC2 complete: tool invocations route through adapter interface (`resolve_capabilities`, `bind_target`, `invoke`) rather than direct ToolInvoker provider logic.
- AC3 complete: deterministic capability normalization and binding tie-break behavior implemented.
- AC4 complete: provider/backend failures canonicalized to runtime `CanonicalError` surfaces with `origin="provider_adapter"` or `origin="workspace_adapter"`.
- AC5 complete: focused provider abstraction suite passes.

Implementation summary:
- Added `chorais/runtime/provider_adapter.py` with:
  - `ProviderCapabilities`, `ProviderTarget`, `ProviderInvocationEnvelope`
  - `ProviderAdapterProtocol`, `ProviderWorkspaceProtocol`
  - `DefaultProviderAdapter`
- Exported provider abstraction symbols via `chorais/runtime/__init__.py`.
- Added focused tests `tests/unit/test_provider_adapter_x544b.py`.

## Test Delta - X.5.4.4.B

New tests:
- `tests/unit/test_provider_adapter_x544b.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_provider_adapter_x544b.py -q` → 5 passed.

## Bundle Progress Delta - X.5.4.4.C

Requirement coverage:
- AC1 complete: `DefaultToolGovernanceEnforcer` implements `ToolGovernanceEnforcerProtocol` in `chorais/runtime/tool_governance.py`.
- AC2 complete: ToolInvoker now delegates governance preflight/postflight checks to this enforcer.
- AC3 complete: allowlist/denylist, provider allowlist, argument validation, sensitive data checks, and deterministic redaction implemented.
- AC4 complete: governance and invalid-argument failures map to canonical `runtime.policy.*` and `runtime.tool.invalid_arguments` errors.
- AC5 complete: focused governance suite passes with deterministic outputs.

Implementation summary:
- Added `chorais/runtime/tool_governance.py` with:
  - `GovernanceDecision`, `SanitizedResponse`
  - `ToolGovernanceEnforcerProtocol`
  - `DefaultToolGovernanceEnforcer`
- Exported governance symbols via `chorais/runtime/__init__.py`.
- Added focused tests `tests/unit/test_tool_governance_x544c.py`.

## Test Delta - X.5.4.4.C

New tests:
- `tests/unit/test_tool_governance_x544c.py` (6 tests)

Focused validation:
- `python -m pytest tests/unit/test_tool_governance_x544c.py -q` → 6 passed.

## Bundle Progress Delta - X.5.4.4.A.D1

Requirement coverage:
- AC1 complete: ToolInvoker delegates governance decisions and response sanitization to 4.C.
- AC2 complete: ToolInvoker delegates capability resolution, target binding, and invocation to 4.B.
- AC3 complete: provider-specific and governance-specific branching removed from ToolInvoker implementation.
- AC4 complete: ToolInvoker emits canonical orchestration events with `source="tool_invoker"`.
- AC5 complete: ToolInvoker returns canonical `ToolInvocationResult` with deterministic payload/error mapping.
- AC6 complete: focused and adjacent tests pass after alignment refactor.

Implementation summary:
- Refactored `chorais/runtime/tool_invoker.py` into six-step orchestration pipeline:
  - request start event
  - governance preflight delegation
  - provider binding delegation
  - provider invocation delegation
  - governance postflight delegation
  - invocation end event
- Added ToolInvoker orchestration event kinds to:
  - `chorais/runtime/runtime_classes.py`
  - `docs/specs/runtime_trace_schema.json`
- Updated `tests/unit/test_tool_invoker_x544a.py` to assert delegation boundaries and event ordering.
- Cleanup pass applied to `chorais/runtime/stage_executor.py`: removed redundant tool/provider/budget policy branching from stage execution path, retained stage-local invocation indexing for deterministic `invocation_index` assignment, and preserved upstream invoker error origin/severity when canonicalizing stage errors.
- Updated `tests/unit/test_stage_execution_policies_x542b.py` and `tests/unit/test_stage_executor_x542a.py` test invokers to assert policy enforcement at the ToolInvoker boundary.

## Test Delta - X.5.4.4.A.D1

Updated tests:
- `tests/unit/test_tool_invoker_x544a.py` (7 tests)

Focused validation:
- `python -m pytest tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py -q` → 18 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py -q` → 107 passed.

## Bundle Progress Delta - X.5.4.5.A

Requirement coverage:
- AC1 complete: `DefaultMemoryAdapter` implements `MemoryAdapterProtocol` in `chorais/runtime/memory_adapter.py`.
- AC2 complete: adapter routes deterministic `read`/`write`/`search`/`delete` operations through backend abstraction only.
- AC3 complete: backend failures map to canonical memory codes (`runtime.memory.backend_unavailable`, `runtime.memory.not_found`, `runtime.memory.malformed_backend_response`, `runtime.memory.backend_permission_denied`).
- AC4 complete: governance decisions are delegated and not hard-coded as adapter policy logic.
- AC5 complete: PredicateEvaluator `memory_read` path is compatible with adapter result shape.
- AC6 complete: focused adapter suite passes.

Implementation summary:
- Added `chorais/runtime/memory_adapter.py` with:
  - contract result dataclasses (`MemoryReadResult`, `MemoryWriteResult`, `MemorySearchResult`, `MemoryDeleteResult`)
  - `MemoryAdapterProtocol`, `MemoryBackendProtocol`
  - `InMemoryBackend` deterministic backend reference implementation
  - `DefaultMemoryAdapter` orchestration over governance + backend with canonical error mapping
- Integrated StageExecutor and PredicateEvaluator with adapter result compatibility (new contract + legacy fallbacks).
- Exported memory adapter symbols via `chorais/runtime/__init__.py`.

## Test Delta - X.5.4.5.A

New tests:
- `tests/unit/test_memory_adapter_x545a.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_memory_adapter_x545a.py -q` → 5 passed.

## Bundle Progress Delta - X.5.4.5.B

Requirement coverage:
- AC1 complete: `DefaultMemoryGovernanceEnforcer` implements `MemoryGovernanceEnforcerProtocol` in `chorais/runtime/memory_governance.py`.
- AC2 complete: memory operations pass through governance preflight and postflight within MemoryAdapter.
- AC3 complete: governance failures map to canonical policy/memory codes (`runtime.policy.memory_scope_disallowed`, `runtime.policy.memory_operation_disallowed`, `runtime.memory.invalid_arguments`, `runtime.policy.sensitive_data_blocked`, `runtime.policy.memory_retention_violation`, `runtime.policy.memory_rate_limit_exceeded`).
- AC4 complete: deterministic inbound/outbound redaction supported.
- AC5 complete: governance layer contains no backend transport logic.
- AC6 complete: focused governance suite passes.

Implementation summary:
- Added `chorais/runtime/memory_governance.py` with:
  - `MemoryGovernanceDecision`, `MemoryGovernanceSanitizedResponse`
  - `MemoryGovernanceEnforcerProtocol`
  - `DefaultMemoryGovernanceEnforcer`
- Exported governance symbols via `chorais/runtime/__init__.py`.
- Added focused tests `tests/unit/test_memory_governance_x545b.py`.

## Test Delta - X.5.4.5.B

New tests:
- `tests/unit/test_memory_governance_x545b.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_memory_governance_x545b.py -q` → 5 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py -q` → 117 passed.

## Bundle Progress Delta - X.5.4.2.A.D2

Requirement coverage:
- AC1 complete: StageExecutor delegates memory read/write/search/delete through governance preflight/postflight + memory adapter call path.
- AC2 complete: StageExecutor no longer reads memory policy configuration directly from runtime context metadata.
- AC3 complete: StageExecutor contains no direct backend memory access; all backend transport remains inside adapter implementations.
- AC4 complete: canonical error propagation preserved for governance failures (`runtime.policy.*`) and adapter/backend failures (`runtime.memory.*`).
- AC5 complete: deterministic memory event sequence emitted with `source="stage_executor"`.
- AC6 complete: focused D2 tests and adjacent runtime slice pass.

Implementation summary:
- Updated `chorais/runtime/stage_executor.py`:
  - Added constructor-injected `memory_governance` dependency with default `DefaultMemoryGovernanceEnforcer`.
  - Added unified `_memory_operation(...)` orchestration used by `_memory_read`, `_memory_write`, `_memory_search`, and new `_memory_delete`.
  - Added governance helpers for preflight and postflight with backward-compatible signature fallbacks.
  - Added adapter invocation helper with backward-compatible invocation fallbacks for legacy adapters.
  - Added stage-local memory operation counter updates (`__memory_ops__`) and preserved deterministic memory delta recording.
  - Added `memory_delete` binding source support.
- Updated `chorais/runtime/runtime_classes.py` and `docs/specs/runtime_trace_schema.json` with new memory orchestration event kinds.
- Updated `tests/unit/test_stage_executor_x542a.py` expectations for new memory trace model and governance-first scope error path.
- Added focused suite `tests/unit/test_stage_executor_memory_x542a_d2.py`.

## Test Delta - X.5.4.2.A.D2

New tests:
- `tests/unit/test_stage_executor_memory_x542a_d2.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_execution_policies_x542b.py -q` → 32 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py -q` → 125 passed.

## Bundle Progress Delta - X.5.4.6.A

Requirement coverage:
- AC1 complete: `RuntimeLoopProtocol` and `DefaultRuntimeLoop` implemented in `chorais/runtime/runtime_loop.py`.
- AC2 complete: runtime loop dispatches deterministic stage execution through StageExecutor and routing through TransitionRouter; integration test instantiates DefaultStageExecutor + DefaultTransitionRouter + DefaultMemoryAdapter + DefaultPredicateEvaluator.
- AC3 complete: termination handling covers router terminations, unhandled errors, policy critical termination, invalid entrypoint/transition, and max-stage limit termination.
- AC4 complete: loop-level trace events emitted in canonical order and merged with stage/router events deterministically.
- AC5 complete: `RuntimeResult` includes final stage ID, termination reason, canonical accumulated outputs, canonical memory deltas, full trace, and canonical errors.
- AC6 complete: focused x546a suite passes; adjacent runtime slice passes.

Implementation summary:
- Added `chorais/runtime/runtime_loop.py`:
  - `RuntimeResult` dataclass
  - `RuntimeLoopProtocol`
  - `DefaultRuntimeLoop.run(...)`
  - canonical loop-level event emission and deterministic result assembly
- Updated runtime trace contract in:
  - `chorais/runtime/runtime_classes.py` (new event kinds and `runtime_loop` source)
  - `docs/specs/runtime_trace_schema.json` (enum parity)
- Exported runtime loop symbols from `chorais/runtime/__init__.py`.

## Test Delta - X.5.4.6.A

New tests:
- `tests/unit/test_runtime_loop_x546a.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_data_model_x5400.py -q` → 13 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py -q` → 132 passed.

## Bundle Progress Delta - X.5.4.6.B

Requirement coverage:
- AC1 complete: `DefaultRuntimeLoopObserver` implements `RuntimeLoopObserverProtocol` in `chorais/runtime/runtime_loop_observability.py`.
- AC2 complete: `DefaultRuntimeLoop` invokes observer hooks at loop start, stage start/end, routing decision, and loop termination.
- AC3 complete: `RuntimeResult` now includes `observability_report` (`RuntimeObservabilityReport`).
- AC4 complete: report counters and diagnostics are deterministic and derived from runtime state + trace/stage events only.
- AC5 complete: observability events emitted by runtime loop with `source="runtime_loop"`.
- AC6 complete: focused x546b suite passes and adjacent runtime slice remains green.

Implementation summary:
- Added new module `chorais/runtime/runtime_loop_observability.py` with:
  - `RuntimeLoopObserverProtocol`
  - `RuntimeObservabilityReport`
  - `DefaultRuntimeLoopObserver`
- Updated `chorais/runtime/runtime_loop.py`:
  - observer injection (`observer: RuntimeLoopObserverProtocol`)
  - lifecycle hook invocations
  - loop observability trace event emission
  - `RuntimeResult.observability_report` population
- Updated trace contracts for enum parity in:
  - `chorais/runtime/runtime_classes.py`
  - `docs/specs/runtime_trace_schema.json`
- Exported observer/report symbols in `chorais/runtime/__init__.py`.

## Test Delta - X.5.4.6.B

New tests:
- `tests/unit/test_runtime_loop_observability_x546b.py` (6 tests)

Focused validation:
- `python -m pytest tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_runtime_data_model_x5400.py -q` → 19 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py -q` → 138 passed.

## Bundle Progress Delta - X.5.4.6.C

Requirement coverage:
- AC1 complete: deterministic per-stage debug snapshots captured in `RuntimeResult.debug_snapshots` via `RuntimeLoopDebugSnapshot` data model.
- AC2 complete: runtime behavior unchanged by debug mode; stage/routing/termination outcomes and trace sequences remain identical when debug is enabled.
- AC3 complete: snapshot fields populated for state snapshot, predicate evaluations, governance decisions, tool/memory previews, and routing decision overlays.
- AC4 complete: no new trace event kinds introduced; debug output is out-of-band from runtime trace.
- AC5 complete: focused x546c suite passes and adjacent runtime slice remains green.

Implementation summary:
- Added new module `chorais/runtime/runtime_loop_debug.py` with:
  - `RuntimeLoopDebugSnapshot`
  - `PredicateDebugInfo`
  - `GovernanceDebugInfo`
  - `ToolInvocationDebugInfo`
  - `MemoryOperationDebugInfo`
  - `RuntimeLoopDebugCollector`
- Updated `chorais/runtime/runtime_loop.py`:
  - added `RuntimeLoopConfig(debug_mode: bool = False)`
  - added `RuntimeResult.debug_snapshots`
  - wired debug activation from runtime config and governance metadata
  - wired collector callbacks into predicate/governance components and stage lifecycle
- Updated `chorais/runtime/predicate_evaluator.py` with optional predicate debug callback hook.
- Updated `chorais/runtime/tool_governance.py` with optional governance decision debug callback hook for tool previews.
- Updated `chorais/runtime/memory_governance.py` with optional governance decision debug callback hook for memory previews.
- Updated `chorais/runtime/__init__.py` exports for new debug types and config.

## Test Delta - X.5.4.6.C

New tests:
- `tests/unit/test_runtime_loop_debug_x546c.py` (9 tests)

Focused validation:
- `python -m pytest tests/unit/test_runtime_loop_debug_x546c.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_governance_x545b.py -q` → 36 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_debug_x546c.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_policy_violation_handler_x548b.py tests/unit/test_determinism_contract_x549a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 83 passed.

## Bundle Progress Delta - X.5.4.7.A

New files:
- `chorais/runtime/trace_auditor.py` — `PolicyViolationSummary`, `ToolUsageSummary`, `MemoryUsageSummary`, `AuditAnomaly`, `AuditReport`, `TraceAuditorProtocol`, `DefaultTraceAuditor`

Updated files:
- `chorais/runtime/__init__.py` — added exports for all 7 new `trace_auditor` symbols

No new trace event kinds. No schema changes. The auditor is a pure post-hoc consumer.

## Test Delta - X.5.4.7.A

New tests:
- `tests/unit/test_trace_auditor_x547a.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_trace_auditor_x547a.py -v` → 8 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_trace_auditor_x547a.py -q` → 146 passed.

## Bundle Progress Delta - X.5.4.7.B

New files:
- `chorais/runtime/trace_governance.py` — `TraceGovernanceViolation`, `TraceGovernanceReport`, `TraceGovernanceValidatorProtocol`, `DefaultTraceGovernanceValidator`

Updated files:
- `chorais/runtime/__init__.py` — added exports for all 4 new `trace_governance` symbols

No new trace event kinds. No schema changes. Validator is pure post-hoc; no mutation of inputs.

## Test Delta - X.5.4.7.B

New tests:
- `tests/unit/test_trace_governance_x547b.py` (22 tests)

Focused validation:
- `python -m pytest tests/unit/test_trace_governance_x547b.py -q` → 22 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py -q` → 168 passed.

## Bundle Progress Delta - X.5.4.7.C

New files:
- `chorais/runtime/trace_compactor.py` — `TraceCompactorProtocol`, `DefaultTraceCompactor`
- `tests/unit/test_trace_compactor_x547c.py` — focused compaction tests covering reduction, safety guards, and compatibility invariants

Updated files:
- `chorais/runtime/__init__.py` — exported trace compactor symbols

No runtime emission or schema enum changes. Compaction is post-processing only.

## Test Delta - X.5.4.7.C

New tests:
- `tests/unit/test_trace_compactor_x547c.py` (7 tests)

Focused validation:
- `python -m pytest tests/unit/test_trace_compactor_x547c.py tests/unit/test_trace_governance_x547b.py tests/unit/test_determinism_contract_x549a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 44 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_debug_x546c.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_trace_compactor_x547c.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_policy_violation_handler_x548b.py tests/unit/test_determinism_contract_x549a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 90 passed.

## Bundle Progress Delta - X.5.4.8.A

New files:
- `chorais/runtime/governance_profile_resolver.py` — `GovernanceResolutionResult`, `GovernanceProfileResolverProtocol`, `DefaultGovernanceProfileResolver`.
- `tests/unit/test_governance_profile_resolution_x548a.py` — focused resolution tests covering unknown profile, version incompatibility, precedence, conflicts, determinism, required policy families, and immutable context integration.

Updated files:
- `chorais/runtime/runtime_classes.py` — added `governance_resolver` to `CanonicalErrorOrigin`.
- `chorais/runtime/__init__.py` — exported governance resolver symbols.

No runtime-loop/stage-executor behavior changes. No new trace event kinds.

## Test Delta - X.5.4.8.A

New tests:
- `tests/unit/test_governance_profile_resolution_x548a.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_governance_profile_resolution_x548a.py -q` → 8 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_governance_profile_resolution_x548a.py -q` → 176 passed.

## Bundle Progress Delta - X.5.4.8.B

New files:
- `chorais/runtime/policy_violation_handler.py` — `PolicyViolationOutcome`, `PolicyViolationHandlerProtocol`, `DefaultPolicyViolationHandler`
- `tests/unit/test_policy_violation_handler_x548b.py` — focused policy violation handling tests

Updated files:
- `chorais/runtime/runtime_classes.py` — added `trace_governance` and `policy_violation_handler` to `CanonicalErrorOrigin`; added `policy_violation_handler` to `RuntimeTraceEventSource` + `RUNTIME_TRACE_EVENT_SOURCES`.
- `docs/specs/runtime_trace_schema.json` — added `policy_violation_handler` to trace source enum.
- `chorais/runtime/__init__.py` — exported policy violation handler symbols.

No new trace event kinds. No runtime-loop algorithm changes.

## Test Delta - X.5.4.8.B

New tests:
- `tests/unit/test_policy_violation_handler_x548b.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_policy_violation_handler_x548b.py -q` → 8 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_policy_violation_handler_x548b.py -q` → 184 passed.

## Bundle Progress Delta - X.5.4.8.C

New files:
- `chorais/runtime/governance_profile_introspector.py` — `GovernanceProfileIntrospectorProtocol`, `DefaultGovernanceProfileIntrospector`, and report/source/override/conflict dataclasses.
- `tests/unit/test_governance_profile_introspection_x548c.py` — focused introspection tests for precedence chains, overrides, conflicts, determinism, immutability, and x549b fixture compatibility.

Updated files:
- `chorais/runtime/__init__.py` — exported governance introspector symbols.

No governance behavior changes. No runtime loop/stage execution changes. No trace schema changes.

## Test Delta - X.5.4.8.C

New tests:
- `tests/unit/test_governance_profile_introspection_x548c.py` (7 tests)

Focused validation:
- `python -m pytest tests/unit/test_governance_profile_introspection_x548c.py tests/unit/test_governance_profile_resolution_x548a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 22 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_debug_x546c.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_trace_compactor_x547c.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_governance_profile_introspection_x548c.py tests/unit/test_policy_violation_handler_x548b.py tests/unit/test_determinism_contract_x549a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 97 passed.

## Bundle Progress Delta - X.5.4.9.A

New files:
- `chorais/runtime/determinism_contract.py` — `DeterminismViolation`, `DeterminismContractReport`, `DeterminismContractValidatorProtocol`, `DefaultDeterminismContractValidator`
- `tests/unit/test_determinism_contract_x549a.py` — focused determinism contract tests

Updated files:
- `chorais/runtime/__init__.py` — exported determinism contract symbols.
- `chorais/runtime/runtime_classes.py` — source/origin contract updates consumed by 9.A validation (`policy_violation_handler` source; `trace_governance`/`policy_violation_handler` canonical origins).
- `docs/specs/runtime_trace_schema.json` — source enum parity update (`policy_violation_handler`).

No runtime-loop/stage-executor algorithm changes; validator is specification-only.

## Test Delta - X.5.4.9.A

New tests:
- `tests/unit/test_determinism_contract_x549a.py` (8 tests)

Focused validation:
- `python -m pytest tests/unit/test_determinism_contract_x549a.py -q` → 8 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_stage_executor_x542a.py tests/unit/test_stage_executor_memory_x542a_d2.py tests/unit/test_stage_execution_policies_x542b.py tests/unit/test_executable_plan_builder_x541b.py tests/unit/test_transition_router_x543a.py tests/unit/test_predicate_evaluator_x543b.py tests/unit/test_runtime_data_model_x5400.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_governance_x544c.py tests/unit/test_memory_adapter_x545a.py tests/unit/test_memory_governance_x545b.py tests/unit/test_runtime_loop_x546a.py tests/unit/test_runtime_loop_observability_x546b.py tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_policy_violation_handler_x548b.py tests/unit/test_determinism_contract_x549a.py -q` → 192 passed.

## Bundle Progress Delta - X.5.4.9.B

New files:
- `tests/runtime_validation/harness.py` — `ValidationRunResult` and `run_validated(...)` end-to-end validation orchestration over real runtime components.
- `tests/runtime_validation/fixtures/__init__.py` — fixture export surface.
- `tests/runtime_validation/fixtures/scenarios.py` — canonical validation fixtures: linear happy path, branching predicates, policy fatal/warn, memory restriction, tool disallowed, and trace mutation baseline.
- `tests/runtime_validation/test_validation_harness_x549b.py` — runtime validation suite covering replay determinism, governance invariants, policy event surfaces, termination consistency, and negative trace mutation.
- `tests/runtime_validation/__init__.py` — package marker.

Updated files:
- `tests/runtime_validation/harness.py` — added recursive registry normalization for tuple/list compatibility before governance profile resolution.
- `tests/runtime_validation/fixtures/scenarios.py` — adjusted linear fixture input binding keys to preserve deterministic memory write-before-read execution.
- `tests/runtime_validation/test_validation_harness_x549b.py` — stabilized invalid trace mutation to guaranteed governance violation path.

No production runtime modules changed for 9.B; this ticket is validation-harness-only.

## Test Delta - X.5.4.9.B

New tests:
- `tests/runtime_validation/test_validation_harness_x549b.py` (7 tests)

Focused validation:
- `python -m pytest tests/runtime_validation/test_validation_harness_x549b.py -q` → 7 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_trace_auditor_x547a.py tests/unit/test_trace_governance_x547b.py tests/unit/test_governance_profile_resolution_x548a.py tests/unit/test_policy_violation_handler_x548b.py tests/unit/test_determinism_contract_x549a.py tests/runtime_validation/test_validation_harness_x549b.py -q` → 61 passed.

## Bundle Progress Delta - X.5.3.7

Requirement coverage:
- AC1 complete: `ScenaIR.stages` field added as `dict[str, StageIR]` keyed by `{lowercased_name}__{source_order}` for deterministic, collision-resistant ordering.
- AC2 complete: `ScenaIR.entry_stage` field added; `IRBuilder.build_scena_ir()` resolves entry from explicit `entry_stage` body section or `None` for host-style scenas.
- AC3 complete: transition target validation enforced during build: references to unknown stage IDs raise `ValueError`.
- AC4 complete: `entry_stage` hint validation enforced: references to unknown stage IDs raise `ValueError`.
- AC5 complete: `EffectiveIRBuilder.build_scena_effective_ir()` preserves stage graph ordering when converting `ScenaIR` → `ScenaEffectiveIR`.
- AC6 complete: host-style scenas (no `stages` section) remain backward compatible; `stages` is empty dict, `entry_stage` is `None`.

Implementation summary:
- Updated `chord/ir/types.py`: added `stages: dict[str, StageIR]` and `entry_stage: str | None` to `ScenaIR`.
- Updated `chord/ir/builder.py`: `build_scena_ir()` collects stage dicts from body, builds validated `StageIR` entries with keyed id, resolves `entry_stage`, validates transition targets and entry hint.
- Updated `chord/ir/effective_builder.py`: `build_scena_effective_ir()` propagates stage graph and entry stage into `ScenaEffectiveIR`.
- Added focused test suite `tests/unit/test_scena_ir_stage_graph_x5337.py`.

## Test Delta - X.5.3.7

New tests:
- `tests/unit/test_scena_ir_stage_graph_x5337.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_scena_ir_stage_graph_x5337.py -q` → 5 passed.

## Bundle Progress Delta - X.5.3.8

Requirement coverage:
- AC1 complete: ANTLR4 grammar and AST parser extended to recognise `stage <Name>` blocks within scena bodies.
- AC2 complete: Stage body grammar supports `tool` and `memory` invocations with positional and keyword argument forms.
- AC3 complete: Transition syntax parsed: `goto <Stage>`, `when <predicate> -> <Stage>`, `on_error <Stage>`.
- AC4 complete: Governance annotation `@policy(profile)` on stage declaration parsed and emitted as `{"policy": "policy", "profile": "profile"}` in stage AST.
- AC5 complete: `source_order` assigned per stage and per invocation/transition to preserve declaration sequence without requiring sort passes.
- AC6 complete: `IRBuilder.build_file_ir()` and `build_scena_ir()` consume updated AST shape to produce `ScenaIR` with correct `entry_stage` derived from first stage.
- AC7 complete: Host-style scenas (no stage blocks) remain fully backward compatible.

Implementation summary:
- Updated `chord/grammar/Chord.g4` and regenerated ANTLR4 parser artifacts: added `stageDecl`, `stageInvocation`, `stageTransition` grammar rules.
- Updated `chord/parser/ast.py`: `parse_chord_text()` emits stage AST nodes with `name`, `source_order`, `governance`, `invocations`, `transitions` keys.
- Updated `chord/ir/builder.py`: `_build_stage_ir()` consumes stage AST node and validates reference targets.
- Added focused test suite `tests/unit/test_parser_scena_stages_x538.py`.

## Test Delta - X.5.3.8

New tests:
- `tests/unit/test_parser_scena_stages_x538.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_parser_scena_stages_x538.py -q` → 5 passed.

## Bundle Progress Delta - X.5.4.10.A.1

Requirement coverage:
- AC1 complete: `ScenaAST.from_effective_ir()` classmethod added to `chorais/scena/ast.py`; converts `ScenaEffectiveIR` into `ScenaAST` as the canonical pre-canonicalisation form.
- AC2 complete: stage projection is deterministic: invocations and governance metadata mapped directly; `config["invocations"]` list preserves source order from `InvocationIR`.
- AC3 complete: top-level `ScenaAST.transitions` projected from `TransitionIR` entries per stage with name-to-name resolution (`goto` → `condition=None`, `when` → `condition=predicate`, `on_error` → `condition="__error__"`).
- AC4 complete: governance metadata preserved under `stage.metadata.values["governance"]` for downstream canonicalisation pass consumption.
- AC5 complete: host-style scenas (no stages, no transitions) convert to `ScenaAST` with empty tuples; backward compat preserved.
- AC6 complete: validation errors (unknown transition target, duplicate stage name) raise `ValueError` at construction time.

Implementation summary:
- Updated `chorais/scena/ast.py`: added `ScenaAST.from_effective_ir()` classmethod with full stage and transition projection.
- Added focused test suite `tests/unit/test_effective_ir_to_scena_ast_x5410a1.py`.

## Test Delta - X.5.4.10.A.1

New tests:
- `tests/unit/test_effective_ir_to_scena_ast_x5410a1.py` (6 tests)

Focused validation:
- `python -m pytest tests/unit/test_effective_ir_to_scena_ast_x5410a1.py -q` → 6 passed.

## Bundle Progress Delta - X.5.4.10.A

Requirement coverage:
- AC1 complete: `chord_to_scena(source, *, filename=None) -> CanonicalScena` implemented in `chord/bootstrap/chord_to_scena.py`.
- AC2 complete: 8-step pipeline wired: `parse_chord_text` → `IRBuilder.build_file_ir` → `EffectiveIRBuilder.build_scena_effective_ir` → `ScenaAST.from_effective_ir` → `validate_scena` → `expand_scena` → `canonicalise`.
- AC3 complete: `_BootstrapRegistry` satisfies `ScenaRegistry` protocol using parsed source declarations only; no external registry calls.
- AC4 complete: all internal exceptions caught and re-raised as canonical subclasses; no internal type leaks past bridge.
- AC5 complete: host-style scenas (no stage blocks) pass through the full pipeline and produce valid `CanonicalScena` with empty stages/transitions.
- AC6 complete: determinism guaranteed: same source string always produces structurally identical `CanonicalScena`.
- AC7 complete: `chord/bootstrap/__init__.py` exports `chord_to_scena`.

Implementation summary:
- Created `chord/bootstrap/chord_to_scena.py` with `_BootstrapRegistry`, `_build_source_map()`, and `chord_to_scena()`.
- Updated `chord/bootstrap/__init__.py` to export `chord_to_scena`.
- Added focused test suite `tests/unit/test_chord_to_scena_x5410a.py`.

## Test Delta - X.5.4.10.A

New tests:
- `tests/unit/test_chord_to_scena_x5410a.py` (13 tests)

Focused validation:
- `python -m pytest tests/unit/test_chord_to_scena_x5410a.py -q` → 13 passed.

## Bundle Progress Delta - X.5.4.10.A2

Requirement coverage:
- AC1 complete: canonical error family implemented in `chord/errors.py`: `ChordIngestionError` base (not directly raised) + `ChordParseError`, `ChordIRError`, `ChordScenaValidationError`, `ChordExpansionError`, `ChordCanonicalisationError`.
- AC2 complete: error codes in `chord.*` namespace: `chord.parse_error`, `chord.ir_error`, `chord.scena_validation_error`, `chord.expansion_error`, `chord.canonicalisation_error`.
- AC3 complete: `format()` method deterministic: `[{code}] {message}` base, extended with `" at line {line}:{column}"` and/or `" in \"{filename}\""` when available; `__str__` delegates to `format()`.
- AC4 complete: `underlying: BaseException | None` field preserved on all subclasses for root-cause chaining without leaking internal types.
- AC5 complete: all `chord_to_scena()` error paths verified by ingestion error normalisation suite; no pre-existing tests broken.

Implementation summary:
- Created `chord/errors.py` with full `ChordIngestionError` family (`ChordParseError`, `ChordIRError`, `ChordScenaValidationError`, `ChordExpansionError`, `ChordCanonicalisationError`) and standalone `ChordRuntimeError`.
- Added `__all__` export surface.
- Added focused test suite `tests/unit/test_ingestion_error_normalisation_x5410a2.py`.

## Test Delta - X.5.4.10.A2

New tests:
- `tests/unit/test_ingestion_error_normalisation_x5410a2.py` (38 tests)

Focused validation:
- `python -m pytest tests/unit/test_ingestion_error_normalisation_x5410a2.py -q` → 38 passed.

## Bundle Progress Delta - X.5.4.10.B

Requirement coverage:
- AC1 complete: `build_runtime_context(scena, *, filename=None) -> RuntimeContext` implemented in `chorais/runtime/context_builder.py`.
- AC2 complete: 10-step deterministic pipeline: identity resolution, stage graph construction, transition graph construction, metadata extraction, governance resolution, provider registry resolution, tool registry (scan `kind=tool` invocations), memory registry (declared or auto-discovered), provider ref validation, initial stage resolution.
- AC3 complete: `RuntimeContext` is `@dataclass(frozen=True, slots=True)` with all dict fields as `MappingProxyType`; no UUIDs, no timestamps, no random ordering; same `CanonicalScena` → identical `RuntimeContext`.
- AC4 complete: all 12 fields exposed: `scena_id`, `scena_name`, `scena_version`, `stage_graph`, `transition_graph`, `initial_stage_id`, `governance`, `provider_registry`, `tool_registry`, `memory_registry`, `scena_metadata`, `execution_state`.
- AC5 complete: `ChordIRError` raised for: invalid `entry_stage_id` hint, empty tool target, missing declared provider, undeclared memory scope.
- AC6 complete: host-style scenas (no stages) produce valid `RuntimeContext` with empty registries and `initial_stage_id=None`.
- AC7 complete: `to_dict()` method provides deterministic serializable projection.

Implementation summary:
- Created `chorais/runtime/context_builder.py` with `RuntimeContext` dataclass and `build_runtime_context()` function.
- Added focused test suite `tests/unit/test_runtime_context_builder_x5410b.py`.

## Test Delta - X.5.4.10.B

New tests:
- `tests/unit/test_runtime_context_builder_x5410b.py` (49 tests)

Focused validation:
- `python -m pytest tests/unit/test_runtime_context_builder_x5410b.py -q` → 49 passed.

## Bundle Progress Delta - X.5.4.10.C

Requirement coverage:
- AC1 complete: `run_chord_source(source, *, filename=None) -> RuntimeResult` implemented in `chord/bootstrap/run_chord.py`; delegates to `chord_to_scena` → `build_runtime_context` → `_build_executable_plan` → `DefaultRuntimeLoop.run`.
- AC2 complete: `run_chord_file(path, *, encoding='utf-8') -> RuntimeResult` reads source from disk and delegates to `run_chord_source`.
- AC3 complete: `_BootstrapStageExecutor` deterministic no-op executor: increments counter, emits `stage:{stage_id}` outputs.
- AC4 complete: `_BootstrapTransitionRouter` follows first sorted outgoing transition by `(priority, transition_id)`; terminates with `terminate_success` when no outgoing edges.
- AC5 complete: `_to_persona_runtime_context()` builds `PersonaRuntimeContext` from `RuntimeContext` with deterministic composite IDs (`persona:{scena_id}`, `corr:{scena_id}`, etc.); no UUIDs.
- AC6 complete: host-style scenas return a synthetic host-style `RuntimeResult` without entering the runtime loop.
- AC7 complete: `DefaultRuntimeLoop` exceptions wrapped as `ChordRuntimeError`; ingestion errors propagate as-is.
- AC8 complete: `ChordRuntimeError` added to `chord/errors.py` with code `chord.runtime_error`.
- AC9 complete: `chord/bootstrap/__init__.py` exports `run_chord_file` and `run_chord_source`.

Implementation summary:
- Created `chord/bootstrap/run_chord.py` with bootstrap executors, helper functions, and public API.
- Updated `chord/errors.py`: added `ChordRuntimeError` class and updated `__all__`.
- Updated `chord/bootstrap/__init__.py` to export `run_chord_file`, `run_chord_source`.
- Added focused test suite `tests/unit/test_run_chord_x5410c.py`.

## Test Delta - X.5.4.10.C

New tests:
- `tests/unit/test_run_chord_x5410c.py` (14 tests)

Focused validation:
- `python -m pytest tests/unit/test_run_chord_x5410c.py -q` → 14 passed.

Adjacent bootstrap chain sanity:
- `python -m pytest tests/unit/test_chord_to_scena_x5410a.py tests/unit/test_ingestion_error_normalisation_x5410a2.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` → 114 passed.

## Bundle Progress Delta - X.5.4.10.D

Requirement coverage:
- AC1 complete: 7 scenario fixture directories created under `tests/golden/`: `simple`, `multi_stage`, `transitions`, `invocations`, `governance`, `expansions`, `host_style`.
- AC2 complete: each non-error fixture contains `input.chord`, `canonical_scena.json`, `runtime_context.json`, `executable_plan.json`, `runtime_result.json`; snapshots generated by running the live pipeline.
- AC3 complete: error golden corpus at `tests/golden/errors/` covers 6 failure modes: `parse_error`, `ir_error`, `validation_error`, `expansion_error`, `canonicalisation_error`, `runtime_error`.
- AC4 complete: `tests/test_golden_ingestion.py` verifies canonical scena matches golden + reproducibility contract (2 runs produce identical output).
- AC5 complete: `tests/test_golden_runtime.py` verifies runtime_context, executable_plan, and runtime_result match goldens using `_stable_json()` comparison.
- AC6 complete: `tests/test_golden_errors.py` verifies each error type raises the correct canonical subclass with matching `code` field from golden.
- AC7 complete: path normalisation applied (`_rel()` helper) to avoid absolute-vs-relative filename mismatches in error goldens.

Issues resolved during implementation:
- Grammar mismatches in `multi_stage`, `transitions`, `governance`, `expansions` fixtures corrected (replaced invalid `A -> B` arrow syntax with `goto`/`when`/`on_error` forms).
- Determinism conflict in `transitions` fixture removed (duplicate `on_error C` + `when should_finish -> C` from same stage).
- `"timestamp"` removed from forbidden nondeterminism keys (valid canonical trace field).
- `_stable_json()` comparison helper introduced to handle Python dict/list/tuple representation drift.

Implementation summary:
- Created `tests/golden/` directory tree with 7 scenario fixtures and 1 errors fixture directory.
- Authored `input.chord` source files for all 7 scenarios.
- Generated all JSON golden snapshots programmatically from live pipeline.
- Created `tests/test_golden_ingestion.py`, `tests/test_golden_runtime.py`, `tests/test_golden_errors.py`.

## Test Delta - X.5.4.10.D

New tests:
- `tests/test_golden_ingestion.py` (subtests per fixture)
- `tests/test_golden_runtime.py` (subtests per fixture × 3 JSON artifacts)
- `tests/test_golden_errors.py` (subtests per error type)

Focused validation:
- `python -m pytest tests/test_golden_ingestion.py tests/test_golden_runtime.py tests/test_golden_errors.py -q` → 12 passed, 42 subtests passed.

## Bundle Progress Delta - X.5.4.10.E (CLI: chord run)

Requirement coverage:
- AC1 complete: `chord/cli.py` implements argparse-based `chord run <path> [--encoding]` subcommand.
- AC2 complete: successful runs print `to_canonical_dict(result)` as JSON with `sort_keys=True, indent=2` to stdout; exit code 0.
- AC3 complete: `ChordIngestionError` and `ChordRuntimeError` print error string to stderr; exit code 1.
- AC4 complete: `OSError` prints `[chord.io_error] {exc}` to stderr; exit code 1.
- AC5 complete: `[project.scripts]` entry `chord = "chord.cli:main"` added to `pyproject.toml`; module also invocable as `python -m chord.cli`.
- AC6 complete: smoke-tested with `python -m chord.cli run tests/golden/simple/input.chord`; valid JSON output confirmed.

Implementation summary:
- Created `chord/cli.py` with `_build_parser()`, `main()`.
- Updated `pyproject.toml`: added `[project.scripts]` section.
- Added focused test suite `tests/unit/test_cli_run_chord_x5410e.py`.

## Test Delta - X.5.4.10.E (CLI)

New tests:
- `tests/unit/test_cli_run_chord_x5410e.py` (3 tests)

Focused validation:
- `python -m pytest tests/unit/test_cli_run_chord_x5410e.py -q` → 3 passed.

Combined X.5.4.10 bootstrap chain validation:
- `python -m pytest tests/unit/test_scena_ir_stage_graph_x5337.py tests/unit/test_parser_scena_stages_x538.py tests/unit/test_effective_ir_to_scena_ast_x5410a1.py tests/unit/test_chord_to_scena_x5410a.py tests/unit/test_ingestion_error_normalisation_x5410a2.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py tests/unit/test_cli_run_chord_x5410e.py tests/test_golden_ingestion.py tests/test_golden_runtime.py tests/test_golden_errors.py -q` → 145 passed, 42 subtests passed.

## X.5.4.0 Open Question Resolutions

Requirement coverage:
- AC1 complete: `PersonaRuntimeContextBuilder` implemented in `chorais/runtime/context.py`.
- AC2 complete: builder enforces deterministic validation and invariant checks for IDs, clock, provider/memory bindings, and seed presence.
- AC3 complete: context canonical serialization available via `PersonaRuntimeContext.to_canonical_dict()` and `PersonaRuntimeContext.to_canonical_json()`, plus builder passthrough helpers.
- AC4 complete: governance profile loading/binding implemented with explicit allowlist/denylist and execution-limit resolution.
- AC5 complete: provider and memory adapter binding and resolution are validated against governance and registry availability.
- AC6 complete: focused suite `tests/unit/test_persona_runtime_context_x541a.py` added and passing.

Implementation summary:
- Extended `chorais/runtime/runtime_classes.py`:
  - Added `RuntimeClock.tick(step=1)` monotonic increment API.
  - Extended `PersonaRuntimeContext` with governance/provider/memory binding fields.
  - Added context-level canonical serialization methods.
- Extended `chorais/runtime/context.py` with:
  - `PersonaRuntimeContextBuilder`.
  - deterministic ID/seed generation.
  - governance, capability, provider, and memory binding resolution.
  - deterministic typed error surfaces for build failures.
- Updated `chorais/runtime/__init__.py` exports for new builder and error classes.
- Updated docs: `docs/specs/runtime_data_model.md` and `docs/specs/runtime_invariants.md`.
- Added test suite `tests/unit/test_persona_runtime_context_x541a.py`.

## Test Delta - X.5.4.1.A

New tests:
- `tests/unit/test_persona_runtime_context_x541a.py`

Focused validation:
- `python -m unittest tests.unit.test_persona_runtime_context_x541a` -> 9 passed.

Adjacent regression sanity:
- `python -m unittest tests.unit.test_runtime_data_model_x5400 tests.unit.test_runtime_context_x41_models tests.unit.test_runtime_execution_engine` -> 28 passed.

## X.5.4.0 Open Question Resolutions

All five questions raised at the end of X.5.4.0 are now locked as authoritative decisions for the full X.5.4 epic.

### OQ-1 — Pre-computed transition predicates in ExecutablePlan

**Decision: YES.**

Pre-computed, canonicalised transition predicates are included in `ExecutablePlan`.

Rationale: Transition evaluation is the highest-frequency operation in runtime. Pre-computation during planning ensures deterministic predicate normalisation, prevents runtime schema drift, enables faster routing, and simplifies `TransitionRouter`. `CanonicalScena` already locks transition semantics so predicate inclusion introduces no semantic drift.

Implications:
- X.5.4.1.B must define a Predicate IR.
- X.5.4.3.A (TransitionRouter) becomes a pure predicate IR interpreter, fully deterministic.
- X.5.4.3.B (predicate evaluation engine) interprets the same IR.
- `ExecutablePlan` schema expands in a stable, versioned way.

---

### OQ-2 — Per-stage local variables in RuntimeState

**Decision: YES.**

Add `stage_locals: dict[str, Any]` to `RuntimeState`.

Rationale: Stage-scoped locals improve isolation, replay determinism, debugging, and trace correlation. Without them, temporary values leak into global state or must be embedded in trace metadata.

Implications:
- X.5.4.2.A (StageExecutor) defines locals lifecycle: created at stage start, mutated during stage, frozen at stage end, cleared before next stage.
- Memory deltas may optionally reference stage locals for correlation.
- `RuntimeState` schema expands in a controlled, governed way.

---

### OQ-3 — Memory delta structure: grouped by stage vs flat

**Decision: GROUPED BY STAGE.**

`memory_deltas` changes from `list` to `dict[str, list[MemoryDelta]]` where key = `stage_id`.

Rationale: Governance and audit tooling is stage-centric, not timeline-centric. Grouping by stage makes postmortem analysis trivial, aligns with trace event grouping, and avoids ambiguity when multiple writes occur at the same logical time tick.

Implications:
- X.5.4.5.A (MemoryAdapter) must tag deltas with `stage_id`.
- X.5.4.6.A (Runtime Loop) must pass `stage_id` into memory operations.
- `RuntimeState` schema and serialization must handle the grouped structure.

---

### OQ-4 — Redaction metadata in ToolInvocationRequest

**Decision: YES.**

Add an optional `redaction_metadata: dict[str, SensitivityLabel]` field to `ToolInvocationRequest`.

Rationale: Redaction is a policy-first concern. Without it, `ToolInvoker` would need to infer sensitivity from arguments, trace redaction would become inconsistent, and governance profiles would be harder to enforce.

Implications:
- Governance profiles must define sensitivity labels.
- X.5.4.4.A (ToolInvoker) must enforce redaction before provider invocation, trace emission, and error propagation.
- `ToolInvocationRequest` schema expands with optional field; existing callers without redaction metadata are unaffected.

---

### OQ-5 — Runtime trace `source` field

**Decision: YES — required field with fixed enum.**

Add a required `source` field to `RuntimeTraceEvent`. Allowed values (locked):

```
"runtime"
"planner"
"stage_executor"
"router"
"tool_invoker"
"provider_adapter"
"memory_adapter"
```

Rationale: Without source, root-cause analysis requires guesswork and multi-layer events become ambiguous. Adding it now avoids future schema migrations.

Implications:
- `RuntimeTraceEvent` schema expands (breaking change to the TypedDict; all emitters must supply `source`).
- `runtime_trace_schema.json` must be updated before X.5.4.2.A begins.
- X.5.4.7.A (Trace Model) documents allowed source values.
- X.5.4.6.A (Runtime Loop) emits loop-level events with `source="runtime"`.

---

### Decision Summary

| # | Question | Decision | Affects |
|---|---------|----------|---------|
| OQ-1 | Pre-computed transition predicates | YES | X.5.4.1.B, X.5.4.3.A, X.5.4.3.B |
| OQ-2 | Stage locals in RuntimeState | YES | X.5.4.2.A |
| OQ-3 | Memory delta grouping | GROUPED BY STAGE | X.5.4.5.A, X.5.4.6.A |
| OQ-4 | Redaction metadata in ToolInvocationRequest | YES | X.5.4.4.A |
| OQ-5 | RuntimeTraceEvent source field | YES, required enum | X.5.4.2.A, X.5.4.6.A, X.5.4.7.A |
