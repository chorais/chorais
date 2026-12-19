# WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-REPORT-01

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: D0, Architectural and Contract Design
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
Classification: Evidence-only architectural design report
Execution model: FM-M7 Fugue-Fast
Head at assessment: 1fcf371a (design) / 1d9c509f (commission record; additive, zero behavioural delta)

## 0. Deliverable register (WS7-D0-D01..D20)

| ID | Deliverable | Section |
|---|---|---|
| WS7-D0-D01 | Governing Scope and Baseline Reconciliation | §1 |
| WS7-D0-D02 | Governance Decision and Evidence Contract | §2 |
| WS7-D0-D03 | Canonical Error Taxonomy Inventory | §3 |
| WS7-D0-D04 | Error Ownership, Severity and Classification | §4 |
| WS7-D0-D05 | Error Propagation and Termination Contract | §5 |
| WS7-D0-D06 | Stage-Level ON_ERROR Contract | §6 |
| WS7-D0-D07 | Graph-Level ErrorRouteIR Assessment | §7 |
| WS7-D0-D08 | Transition Precedence and Dead-Branch Reconciliation | §8 |
| WS7-D0-D09 | Existing Retry Mechanism Assessment | §9 |
| WS7-D0-D10 | Execution and Source-of-Origin Provenance | §10 |
| WS7-D0-D11 | Replay and Evidence Integrity | §11 |
| WS7-D0-D12 | FCQR Concern Reconciliation | §12 |
| WS7-D0-D13 | Thirteen-Pause Assessment | §13 |
| WS7-D0-D14 | Certified-Surface and XM8 Impact Schedule | §14 |
| WS7-D0-D15 | WS-LE Prerequisite Contract | §15 |
| WS7-D0-D16 | Implementation Milestone Runbook | §16 |
| WS7-D0-D17 | Deterministic, Negative-Path and Live Acceptance Plan | §17 |
| WS7-D0-D18 | Authority Decision Register and Residual Risks | §18 |
| WS7-D0-D19 | D0 Acceptance Matrix | §19 |
| WS7-D0-D20 | Final Design Readiness Recommendation | §20 |

W7-M7 final-evidence specification (W7-FINAL01..FINAL16) is in §17.3. Evidence basis: five parallel read-only investigations at HEAD 1fcf371a/1d9c509f (governance evidence; error taxonomy; ON_ERROR/propagation; provenance/replay; retry/FCQR/pauses/WS-LE/surfaces). All file:line references were derived by read-only inspection at that HEAD and are reproducible.

**CORRECTIONS TO PRIOR RECORDS (additive; prior records preserved):**
- C-ERR-a: The readiness report's "three severity vocabularies" is an UNDERCOUNT — six nominal severity vocabularies exist (V1–V6, §4.2), plus two implicit severity systems (prefix policy tables; class-as-severity).
- C-ERR-b: "Per-pass X5↔SCENA alias tables" do NOT exist. The double coding is vocabulary coexistence plus a LOSSY collapse to `SCENA_UNKNOWN_ERROR` at X.5.3.4 (`error_normalisation.py:57-72`).
- C-ERR-c: There are THREE `GovernanceValidationError` classes (`runtime/validation.py:338`; `scena/execution_envelope.py:68`; `execution/runtime_evaluator_invocation.py:127`), not two.
- C-ROUTE-a: The readiness finding "graph-level ErrorRouteIR has NO runtime consumer" is REFINED: a consumer EXISTS — `ErrorRouter.route_error` (`chorais/execution/error_router.py:34-147`, wired `sync_engine.py:67,309`) — but in the ASSEMBLY-NODE execution engine (`chorais/execution/`), a different subsystem from the stage/scena runtime (`chorais/runtime/`). ErrorRouteIR is unimplemented in the stage/scena runtime only.
- C-ROUTE-b: Canonicalisation does NOT escalate multiple on_error transitions — it escalates only multiple always-class edges (`transition_normalisation.py:122-155`). The multiple-on_error escalation lives in the declared orchestration propagation profile (`orchestration_surface.py:13553-13600`), consumed only by its own tests — declared semantics, not executed.
- C-ROUTE-c: Runtime multi-error-transition selection sorts by STRING `transition_id` (`executable_plan.py:262`; `transition_router.py:69-74`), so among error edges from one stage the winner is decided by TARGET-STAGE NAME lexicographically, not authored order.

---

## 1. WS7-D0-D01: Governing Scope and Baseline Reconciliation

- Commission recorded verbatim at `1d9c509f` (parent `1fcf371a`); baseline verified: HEAD, XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`/405/X.M.8/LOCKED, tree clean apart from `.fugue/work/` scratch; lineage anchors intact.
- Scope verified BINDING per WS7-READINESS-AUTHORITY-CHECKPOINT-REVIEW-01: WS-7 = Governance, Provenance and Execution Evidence. Runtime Resilience/durable restart/checkpoint recovery/mesh and execution rebinding/Registry rediscovery/general automatic retry machinery/new recovery schedulers/Chord `on error` syntax/distributed execution recovery: EXCLUDED (commission §2.2). WS-7 MAY define interfaces and evidence obligations for recovery systems; SHALL NOT implement them.
- No governing record contradicts the original scope; no stop condition fired. No behavioural implementation, no XM8 change, no FCQR mutation, no pause change, no remote push was undertaken.

## 2. WS7-D0-D02: Governance Decision and Evidence Contract (GOV-01..GOV-08)

| Gate | Classification | Basis (evidence) |
|---|---|---|
| GOV-01 canonical decision identity | PARTIALLY IMPLEMENTED | Identity exists as compositional record identity on journal surfaces — `AcceptedOutputRecord` 9-field identity tuple (`accepted_output_journal.py:322-344`); `CollectiveOutcomeRecord` `(execution_id, stage_id, decision_mode)` `:201-256`. NO canonical governance-decision identifier exists on enforcement surfaces: `ToolGovernanceDecision` (`tool_governance.py:9-15`), `MemoryGovernanceDecision` (`memory_governance.py:11-17`), replay `GovernanceDecision` (`replay_contract.py:67-72`) carry no id, no policy version, no digest. |
| GOV-02 admission/refusal/exclusion classification | IMPLEMENTED WITH CONTRACT CONFLICT | Admission refusal X9.E002 extraction (`stage_executor.py:2132-2143`); `refused_before_provider_execution` `:1245-1247`; `governance_eligibility` block (`:1593-1600`); institutional-chain `governance:member-admission` + `source_absence` nodes (`institutional_provenance.py:317-354`). CONFLICT: two refusal vocabularies (`runtime.policy.*` 13 codes vs `runtime.governance.blocked` `errors.py:124-142`) with no recorded mapping; ingress carve-out makes a `runtime.policy.*` classification's consequence stage-type-dependent (`transition_router.py:397-401`). |
| GOV-03 policy identity and version | PARTIALLY IMPLEMENTED | Policy identity at envelope level only (`governance_schema_version`, `governanceId`/`governance_profile_id`, `GovernanceContext.profile_id`/`policy_version`, `stage_executor.py:2145-2202, 2574-2578, 2846-2850`). No individual decision record carries policy identity (tool/memory/replay decisions, trace `policy_violation` events). |
| GOV-04 subject/resource/scope attribution | IMPLEMENTED AND CONFORMANT (journal) / PARTIAL (enforcement) | Persona provenance (`stage_executor.py:1208-1225`); journal identity tuples bind subject to execution scope; EMR write sites structurally exclude refusals/failures. Tool/memory decisions not journalized — subject attribution survives only inside `CanonicalError` payloads. |
| GOV-05 ordering and enforcement boundary | IMPLEMENTED WITH CONTRACT CONFLICT | Three-tier order verified: authoring/IR → runtime admission → dispatch-time. Stage order (`stage_executor.py:677,681,713,728,741,765`); cluster order (ceilings `:3840-3904` → agreement `:6782-6792` → `_ws6d_validate_collective_decision` `:4186-4721`); router order — policy-violation check FIRST (`transition_router.py:58-66`), then error transitions `:68-104`. CONFLICT: ingress carve-out `_contains_policy_violation` returns False for ALL `runtime.policy.*` on `stage_type=="ingress"` while its comment claims only governor/safety/evaluator-phase signals; produces unpairable trace records under the `trace_governance.py:439-469` consistency invariant. No record carries an explicit `enforcement_point` field. |
| GOV-06 governance evidence integrity | IMPLEMENTED AND CONFORMANT (journal/chain) / PARTIAL (decision-level) | Canonical-JSON SHA-256 convention (`accepted_output_journal.py:145-148`; `institutional_provenance.py:100-118`); write-time digest verification `:410-414`; `provenance_digest` on collective outcomes. Per-decision evidence (tool/memory/replay/trace) carries NO digest. Audit-level integrity exists: `RuntimeAuditRecord` (`admissibility.py:291-300` — `rge_hash`, `effective_ir_hash`, `provenance_hash`). |
| GOV-07 replay treatment of historical decisions | IMPLEMENTED AND CONFORMANT | Governance revalidation before carriage consumption in every mode (`replay_harness.py:193-198, 269-338, 340-368`, ADR-0113 C-4); refusal short-circuit `replay.journal.governance_refused` (`:579-605`, `:889-915`), typed `JOURNAL_REUSE_FAILURE`; historical records never rewritten; historical provider events preserved as ORIGINAL events (`:813-814`); `governance_revalidated: true` flag (`:777-782`); provenance-bundle comparison includes `GOVERNANCE_DECISION` domain (`replay_contract.py:312-320`). ASYMMETRY: replay can prove WHAT was decided and THAT current governance concurs, but for non-journalized surfaces cannot prove UNDER WHICH POLICY VERSION. |
| GOV-08 no governance bypass via error routing/retries | IMPLEMENTED WITH CONTRACT CONFLICT | Sound: retries never re-enter on policy errors (`_should_retry`/`_contains_policy_error`, `stage_executor.py:10582-10595`); `GovernanceBlockedError` non-retryable (`scena_invocation.py:464-470`); error-stage guard — `runtime.policy.*`/critical can never become `handled_error` (`stage_executor.py:8234-8246`); router pre-checks policy before transitions. RESIDUAL SURFACE: the ingress carve-out is the sole structural path where a governance refusal takes error-routing rather than policy-termination. |

### 2.1 Required governance evidence chain — design

A governance decision SHALL be evidenced against the eight-element chain (execution identity; stage/invocation identity; governed subject; applicable policy; decision result; enforcement point; evidence digest; subsequent execution disposition). Current coverage is strongest on WS5-A persona journal and WS6-D collective surfaces; weakest on tool/memory decisions (not journalized) and trace `policy_violation` events (code + stage_id only). The element absent EVERYWHERE is an explicit recorded `enforcement_point`.

**Minimum compatible design (proposal, no implementation):** (a) ratify the four-tier enforcement taxonomy (authoring/IR validation; runtime admission; dispatch-time contract validation; replay revalidation) and record the tier on governance-bearing evidence; (b) extend policy-identity carriage from envelope level to decision level for tool/memory decisions via their evidence payloads; (c) preserve the existing journal/chain integrity machinery unchanged. Elements (a)/(b) are XM8-relevant design acts requiring Authority ratification before implementation (AD items §18).

**Historical-vs-replay distinction:** implemented and conformant (GOV-07); the design preserves it: a historical governance decision and a current replay-admission decision are different events; historical replay never rewrites the original decision.

## 3. WS7-D0-D03: Canonical Error Taxonomy Inventory (ERR-01..ERR-07)

Eighteen inventoried error surfaces (full table in the investigation record; principal rows):

| Surface | File | Vocabulary | Owner | XM8 |
|---|---|---|---|---|
| Error Registry | `error_registry.py` | 17 `E-*` codes + 6 prefix classes | Runtime (self-declared authority) | NO |
| Orchestration 8-class catalog | `orchestration_surface.py:13414-13478` | 33 catalog + 7 ad-hoc codes, 8 classes | Runtime orchestration | NO |
| Runtime canonical records | `runtime_classes.py` | ~135 `runtime.*` codes; `CanonicalError` TypedDict `:163-168`; `canonical_error()` `:800-821` | Runtime (de-facto authority; 143 construction sites) | YES |
| Typed runtime hierarchy | `runtime/errors.py` | ~15 fixed codes + ~20 code-less classes; `TypedRuntimeError` | Runtime | YES |
| Scena semantic passes | `scena/errors.py` | `X5-VAL-*`, `X5-REF-*`, `X5-ERR-*` | Scena X.5 | YES |
| Expansion model | `scena/expansion/errors.py` | ~122 `SCENA_/EXPANSION_/METADATA_` codes | Scena X.5.2 | YES |
| Canonicalisation model | `scena/canonicalisation/errors.py` | `SCENA_CANON_*` | Scena X.5.3 | YES |
| Error normalisation | `scena/canonicalisation/passes/error_normalisation.py` | 5-code registry + open-world pass-through + lossy `SCENA_UNKNOWN_ERROR` sink | Scena X.5.3.4 | YES |
| Scena canonical record | `scena/canonical.py:267-300` | `CanonicalError` frozen dataclass | Scena | YES |
| Chord ingestion | `chord/errors.py` | 7 `chord.*` codes | Chord bridge | YES |
| MCP unified mapping | `runtime/mcp/unified_error_mapping.py` | 15 raw→canonical; collapse timeout/connection/unreachable → `runtime.provider.unreachable` | MCP tool layer | NO |
| Delegated provider | `runtime/delegated_provider.py` | NONE — refusals as bare `ValueError`/`TypeError` | Runtime delegation | NO |
| Journal / replay model | `accepted_output_journal.py`, `replay_contract.py`, `replay_harness.py`, `replay_validation.py` | `JournalConflictError`; 20 `replay.journal.*`; `ReplayFailureType`(6)/`ReplayMismatchDomain`(8); 14 `E-REPLAY-VAL-*` | Runtime EMR | YES (registry + contract + harness + journal) |
| X9 admission | `execution/admission_contract.py:22-23` | `X9.E001-E005` | Execution admission | not verified |

| Gate | Classification | Basis |
|---|---|---|
| ERR-01 complete inventory | PARTIALLY IMPLEMENTED | ≥350 distinct codes across ≥10 vocabularies, inventoried here at design grade; no consolidated repository artefact exists — the consolidation artefact itself is design-required. |
| ERR-02 Registry ownership | IMPLEMENTED WITH CONTRACT CONFLICT + AUTHORITY DECISION REQUIRED | `error_registry.py` self-declares authority but: one production consumer (evidence-only `metadata.recoverability_class`, `stage_executor.py:9379`); no live emitters for 16 of 17 registered codes and 5 of 6 prefix families; not XM8-protected; `classify_recoverability` defaults every `runtime.*` code to `FAIL_STOP` (information-free on the dominant vocabulary). De-facto authority is the `runtime.*` record vocabulary. |
| ERR-03 provider/model taxonomy | IMPLEMENTED WITH CONTRACT CONFLICT | Same condition expressible four ways (`runtime.provider.*` records; `provider_error` catalog class; `provider_timeout` termination nested under `resource_exhaustion`; MCP collapse). `chorais/providers/*` (18 modules) contribute NO error taxonomy — raw exceptions only; provider-envelope `{rate_limit, timeout, invalid_request, backend_error, unknown}` (`providers/models.py:26-32`) unmapped into `runtime.*`. |
| ERR-04 runtime/stage errors | IMPLEMENTED WITH CONTRACT CONFLICT | Rich vocabulary (stage 42, tool 22, join 15, memory 13 codes) but classification/recoverability/severity metadata absent from records; both defining files XM8-protected. |
| ERR-05 scena/orchestration | IMPLEMENTED WITH CONTRACT CONFLICT | X5-\* vs SCENA-\* vs `chord.*` vs catalog; X5 codes collapse to `SCENA_UNKNOWN_ERROR`; `_infer_error_from_termination` defaults unmapped reasons to `scena_error` (`orchestration_surface.py:13504`). |
| ERR-06 governance refusals | IMPLEMENTED WITH CONTRACT CONFLICT | Five coexisting refusal mechanisms (13 `runtime.policy.*` codes; `GovernanceBlockedError`; THREE duplicate `GovernanceValidationError` classes; X9.E001-E005; bare-`ValueError` refusal at `delegated_provider.py:99`). No refusal classification field exists anywhere. |
| ERR-07 EMR/replay integrity errors | IMPLEMENTED AND CONFORMANT (EMR scope) with integration gap | Internally coherent and loud (`JournalConflictError`; 20 `replay.journal.*` codes; typed failure/mismatch models) but entirely DISJOINT from the canonical taxonomy; `E-REPLAY-VAL-*` unregistered in `ERROR_CODE_FAMILY`. |

## 4. WS7-D0-D04: Error Ownership, Severity and Classification (ERR-08..ERR-10)

### 4.1 Proposed canonical error representation (logical fields, NOT authorised schema changes)

Required logical fields mapped to current reality: `error_code` and `severity` achievable everywhere; `error_category` requires reconciling three disjoint classification vocabularies; `origin_subsystem`/`execution_scope` exist only as partially-typed or metadata-bag carriers (`CanonicalError.origin` encodes EMITTING SURFACE, 12-value literal, not subsystem); `recoverability` exists in exactly one place (error_registry) and is degenerate for the dominant vocabulary; **`terminality`, `governance_effect`, `handler_eligibility` exist NOWHERE as explicit fields** and are the core WS-7/WS-LE design deliverables. Any mapping promoting implicit values (origin string → subsystem) is a semantic reinterpretation of XM8-protected surfaces and requires an explicit Authority act.

### 4.2 Severity (ERR-08) — DESIGN REQUIRED

Six nominal vocabularies: V1 `ScenaErrorSeverity` (`scena/errors.py:19`: error|warning|info); V2 `ExpansionSeverity` (`error|warning`); V3 `CanonicalisationSeverity` (`error|warning`); V4 scena `CanonicalError` (`error|warning|info|fatal`); V5 runtime `CanonicalErrorSeverity` (`runtime_classes.py:112`: info|warning|error|**critical**); V6 MCP `ErrorSeverity` (info|warning|error|critical). One-way synonym `critical→fatal` exists (`error_normalisation.py:34`); NO reverse. Consequence: the two same-named `CanonicalError` types are MUTUALLY NON-REPRESENTABLE at the top severity tier. Plus two implicit severity systems (prefix policy tables; catalog class-as-severity — governance/safety classes behave more severely than any severity value).

**Design proposal:** V5 (runtime) designated the authoritative execution-time vocabulary; V4 (scena canonical output) retained as the authored-pipeline output vocabulary; a FORMALLY DEFINED compatibility mapping ratified for the fatal↔critical tier and all cross-vocabulary paths; no value silently reinterpreted. Requires AD-2.

### 4.3 CanonicalError representations (ERR-09) — IMPLEMENTED WITH CONTRACT CONFLICT + AUTHORITY DECISION REQUIRED

Scena frozen dataclass (`scena/canonical.py:267`; severity V4; `details`) vs runtime TypedDict (`runtime_classes.py:163`; severity V5; `origin` + `metadata`). NO conversion in either direction — the only bridge is lossy textual. Both XM8-protected. Design decision required (AD-3): designate the runtime record as the execution-time canonical form and the scena record as the authored-pipeline canonical form, with an explicit, ratified conversion contract at the chord-bridge boundary.

### 4.4 X5↔SCENA double coding (ERR-10) — IMPLEMENTED WITH CONTRACT CONFLICT

Mechanism (corrected): vocabulary coexistence (X5-\* from validation passes vs SCENA_\*/EXPANSION_\*/METADATA_\* from expansion passes for the same defect spaces, e.g. `X5-VAL-001` vs `SCENA_METADATA_REQUIRED_FIELD_MISSING`) + lossy collapse of ALL non-SCENA-prefixed codes — including every X5-\* code — to `SCENA_UNKNOWN_ERROR` at X.5.3.4. No alias tables exist. Consequence: X5-coded defects lose identity in canonical scena output; `SCENA_UNKNOWN_ERROR` is a sink code.

**Design proposal:** the compatibility mapping SHALL preserve X5 identity (map, not collapse) or formally retire X5-\* with a ratified alias table; the collapse-to-sink behaviour is design-reconciled before any WS-LE error matching is built on it. Requires AD-4.

## 5. WS7-D0-D05: Error Propagation and Termination Contract (ERR-11)

Propagation-chain map (catch/propagate function; identity preservation; swallowing):

| Hop | Function | Identity | Swallowing |
|---|---|---|---|
| Provider raw → typed | `provider_runtime.py:315-330`; `provider_adapter.py:305-322` | Transformed; MCP collapses timeout/connection/unreachable → one code (`unified_error_mapping.py:63-66`) — LOSSY | Minor: nested `except Exception: pass` around `to_canonical_error()` at `provider_adapter.py:311`, `tool_invoker.py:205` — canonicalisation failure silently downgrades to generic code and the original canonical payload is LOST |
| Persona/tool invocation | `tool_invoker.py:199-214`; `stage_executor.py:1231-1256` | Transformed (exception class → `error_type` string) | No |
| Cluster member → decision | Member statuses `failed`/`refused` (`stage_executor.py:7112, 5344-5352`); failed/refused members excluded from arbitration, never counted as dissent (`:5467, 5670`); CCE integration failures fail explicit `:6178-6200` | Preserved and attributed per member | By-design degradation WITHOUT error routing — a failed member never triggers on_error of the cluster stage unless the stage itself errors |
| Stage | Generic guard → `runtime.stage.unexpected_exception` (`stage_executor.py:742-748`); `status="error"` | Preserved as `CanonicalError` list on StageResult | No |
| Scena → runtime loop | `transition_router.py:58-104`; termination `runtime_loop.py:643-676` | Preserved (termination payload carries canonical error, `transition_router.py:366`) | No |
| Execution → replay | Trace events + state-transition digest chain; journal replay | Preserved; fail-closed on integrity mismatch | No |

**Governance/safety bypass of on_error routing (exempt classes, where):** executed bypass is CODE-PREFIX based — `runtime.policy.*` pre-checked before transitions (`transition_router.py:58-66`), ingress exempt (`:397-401`); declared profile bypass is CLASS based — `governance_violation`, `safety_violation`, `memory_context_error`, `system_error` direct-escalate (`orchestration_surface.py:13561-13562`); `PolicyViolationHandler` default action fatal (`policy_violation_handler.py:29-64`). Two vocabularies for the same exemption — one classification basis required (AD item).

**Contract design (proposal):** propagation SHALL preserve original error identity + originating subsystem + causal chain; transformations recorded; handled vs unhandled distinguished (handled = `handled_error` status; unhandled = `error` → router); **valid non-convergence (`NO_AGREEMENT`, `DEADLOCK`, `MODEL_CONFLICT`, `VETOED`, `ESCALATED`, `AUTHORITY_UNAVAILABLE`, `CEILING_EXCEEDED`) SHALL NOT trigger error handling** — these are decision values, not matchable error codes (implemented in the accepted WS6-D vocabulary, `stage_executor.py:211-216`; the design preserves this boundary); governance refusal preserved and handler-ineligible; the two identified silent-swallow sites (`provider_adapter.py:311`, `tool_invoker.py:205`) and the lossy MCP collapse are classified as AUTHORITY DECISION REQUIRED (accepted degradation vs fail-explicit) — no code change at D0.

**Durable error/termination evidence gap (PROV-05/06, REPLAY-03):** error evidence exists only as un-digested trace events + computed orchestration profiles; NO digest-protected record type for error origin/propagation or termination kind/reason exists; no `error` node kind exists in the institutional chain vocabulary (`institutional_provenance.py:42-64`). Design deliverable: digest-protected error/termination evidence carriage (see §10.3).

## 6. WS7-D0-D06: Stage-Level ON_ERROR Contract (ROUTE-01)

CLASSIFICATION: IMPLEMENTED AND CONFORMANT (as the executed mechanism).

Executed path: stage error `status="error"` with `CanonicalError` list → `DefaultRuntimeLoop` → `DefaultTransitionRouter.route` (`transition_router.py:37-293`; invoked `runtime_loop.py:597`) → policy pre-check (`:58-66`) → error branch (`:68-104`) → `NextStep(next_stage_id, routing_metadata{transition_id, route_kind:"error"})`. Lowering: `ON_ERROR IDENTIFIER` grammar (`Chord.g4:590-593`) → `TransitionAST(kind='on_error')` (`chord/parser/ast.py:1931-1935`) → `TransitionIR.kind="on_error"` (`chord/ir/types.py:772`) → canonicalisation `"on_error"→"error"` (ADR-0094, `transition_normalisation.py:40-46`) → `PredicateIR(kind="error")` (`executable_plan.py:131-133`).

Ten mandatory questions answered (from ROUTE investigation):
1. Stage-level transitions ARE the authoritative mechanism for the stage/scena runtime (see §7 for the second subsystem).
2. Graph-level routes CANNOT join the stage router as-is: `ErrorRouteIR` carries only `{source, target}` node IDs (`chord/ir/types.py:347-350`) — no handler id, condition, or ordering.
3. Shared consumer is DESIGN REQUIRED (options §7.2).
4. First-transition selection is deterministic by construction but UNTESTED for the multi-error tie-break; the declared profile would escalate the same situation (`orchestration_surface.py:13583-13600`) — declared-vs-executed divergence.
5. Precedence is authored-CARRIED but not authored-HONOURED among error edges: canonicalisation preserves authored order (`transition_normalisation.py:57,69,157-169`) but the runtime re-sorts by string `transition_id` — target-stage-name alphabetical wins.
6. Missing route terminates EXPLICITLY: `terminate_error`, `termination_reason="unhandled_error"` (`transition_router.py:97-104`); asserted by tests.
7. Cross-stage targets legal today: target must be a known stage; the A3/R5 legality matrix makes every (source,target) category pair legal; the target executes as a NORMAL stage (no `stage_kind` special-casing).
8. Handler (routed stage) execution CAN fail: router re-runs; a second failure with no route → same `unhandled_error`; error→error cycles bounded by `max_stages_executed` (default 100 → `runtime.policy.max_stage_limit_exceeded` — note this terminates as a POLICY classification, which itself bypasses transitions).
9. Journalling/replay: three evidence layers — trace events (`routing_start/routing_selected/routing_terminated`, pairing enforced `trace_governance.py:381-408`); state-transition digest chain carrying predicate kind/expression/raw/priority (`runtime_loop.py:1640-1660`; `state_transition.py:38-100`); replay = journal-backed output reuse with no transition re-evaluation (declared flags `orchestration_surface.py:13695-13702`).
10. Tool-stage `handling.on_error ∈ {fail, continue, route_to_error_stage}` (`stage_executor.py:3100-3101, 3201-3230`) is a PARALLEL config-key subsystem: `fail` converges with the transition mechanism (`status="error"`); `continue` → `handled_error` (router-invisible bypass); `route_to_error_stage` → `handled_error` + inert `outputs["error_stage_id"]` that NOTHING consumes — declared-but-unwired annotation.

## 7. WS7-D0-D07: Graph-Level ErrorRouteIR Assessment (ROUTE-02, ROUTE-03)

### 7.1 Corrected current state

`ErrorRouteIR{source, target}` (`chord/ir/types.py:347-350`) is validated (`chord/ir/validator.py:2800-2820`), emitted (`chord/emitter/common.py:655-659`), and CONSUMED — by `ErrorRouter.route_error` (`chorais/execution/error_router.py:34-147`, wired `sync_engine.py:67,309`, factory `:39`) in the ASSEMBLY-NODE execution engine (`chorais/execution/`), with wildcard `"any"` matching, plural `fallback_nodes`, fail-fast via `NodeExecutionError`, and `error_route_taken` events. This is a SECOND, PARALLEL error-routing subsystem with a different vocabulary, identifier domain (node ids vs stage ids), semantics (fail-fast vs explicit termination), and no policy-bypass rule.

Classification: IMPLEMENTED WITH CONTRACT CONFLICT — two error-routing subsystems; ErrorRouteIR unimplemented in the stage/scena runtime only. An ownership adjudication is required (AD-5): whether `SyncExecutionEngine`/`ErrorRouter` is on a certified execution path, and which record stands.

### 7.2 Single-consumer design options (no code)

- **Option A — lower graph routes into stage transitions; one consumer.** Fold `graph.error_routes` into the `CanonicalTransition`/`ExecutableTransition` stream at plan-build time; `DefaultTransitionRouter` remains the sole selector; `ErrorRouter` retired or compat-shimmed. Pros: one trace vocabulary, one replay story, one determinism/digest path; ADR-0094 insertion point exists. Cons: node-level features (`"any"`, plural fallbacks, fail_fast) lack stage analogues; identifier-domain translation needs ratification; conflict rules where authored on_error transitions and graph routes coexist; XM8 re-pins.
- **Option B — formalise two consumers with a domain-separation contract.** Declare stage-runtime and node-engine routing disjoint; prohibit both active for one execution; align trace vocabulary and fail-closed semantics. Pros: smallest change. Cons: perpetuates two vocabularies; WS-LE must pick a side; defers the contract question.
- **Option C (combinable) — make the declared profile executable / authorship-first.** Wire the propagation profile outcomes (or a cheaper pre-check) and add a canonicalisation rule for multiple error-class edges: reject multiples (aligning with the declared escalation) or preserve authored `source_order` through the router.

**RECOMMENDATION:** A+C as the target architecture; B as the transitional declaration if the Authority prefers minimal change. All options require Authority acts (AD-5/AD-6/AD-7).

## 8. WS7-D0-D08: Transition Precedence and Dead-Branch Reconciliation (ROUTE-04..ROUTE-06, AD-6/AD-7)

- **Dead branch CONFIRMED:** `DefaultTransitionRouter._is_error_transition` (`transition_router.py:407-411`) reads `getattr(transition, "on_error", False)`; `ExecutableTransition` has fields exactly `{transition_id, from_stage_id, to_stage_id, predicate_ir, priority}` (`executable_plan.py:43-54`) — the attribute can never exist; effective trigger is solely `predicate_ir.kind == "error"`. Dormant and harmless but advertises a non-existent field contract. **Disposition proposal: REMOVE at implementation with XM8 re-pin of `transition_router.py`** (AD-7).
- **Precedence:** authored order is carried (canonicalisation `(source_order, from_, to)` → canonical index; GC policy) but discarded at runtime by the string-`transition_id` sort. **Disposition proposal: ratify authored-order (canonical index / priority) as the error-edge precedence key and reconcile canonicalisation-vs-runtime on the multiple-on_error situation** — escalate (declared semantics made executable) or deterministic authored-order selection; a canonicalisation change may reject previously-valid scenas (compatibility break requiring Authority sign-off). (AD-6.)

## 9. WS7-D0-D09: Existing Retry Mechanism Assessment (AD-8)

Repo-wide `rg -n -i "time.sleep"` over live code: ONE hit — `_tool_sleep` (`intrinsic_tools.py:569`), a persona tool primitive. **No time.sleep exists on any live retry path; all backoff is computed-and-recorded, never slept.**

| # | Mechanism | Source | Triggers | Ceiling | Backoff | Governance | Side effects / idempotency | Termination | Evidence | Classification |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | Stage `max_retries` | `stage_executor.py:653-809` (loop :700; `_should_retry` :10582-10592; `_contains_policy_error` :10594-10595) | `status=="error"` with no `runtime.policy.*` code | Default 0; NO upper cap | NONE computed, NONE slept (immediate `continue` :778) | Refusals permanently non-retryable; admission gate per invocation; bindings re-evaluated per attempt | Stage body re-executes; tools CAN double-execute; no idempotency keys | Ceiling exhausted → circuit-breaker outcome recorded | `error_handled{retry_attempt, max_retries}` (:767-777) | **RECONCILE** |
| M2 | ProviderInvocationEngine | `scena_invocation.py:53-310` (:107 loop; `_is_non_retryable_governance_error` :464-470) | `ProviderInvocationRuntimeError`; `retry_on` token-match; EMPTY retry_on = retry EVERYTHING non-governance | Default 1; max 10 (`:381-382`) | Computed `_compute_backoff_ms` :455-462, recorded, NEVER slept | `GovernanceBlockedError` re-raised immediately; allowlist re-verified on fallback; bounded by `provider_allowlist` | Re-invokes per attempt; no idempotency | Fallback chain; exhausted → re-raise | `retry_attempts/retry_metadata/fallbacks_used/provider_provenance` | **RECONCILE** (best-governed of the three) |
| M3 | X.4.6.3 `execute_with_retry` | `execution/provider/retry_fallback_runtime.py:31-109` (from `execution_runtime.py:107`) | Catches ALL exceptions; classification by STRING-MATCHING message text (`:182-198`); EMPTY retry_on = NO retry (opposite of M2) | max_retries default 0; no upper ceiling at model level | Computed :172-180, recorded, NEVER slept | NO governance-error distinction in this layer | Re-executes per attempt; no idempotency | Fallback exhausted → `return last_error` (NOT raised) — swallowing shape | `context.metadata["provider"]` retries/fallbacks | **RECONCILE, with RESTRICT recommendation** (weakest: string-matched classification, opposite default, non-raising termination, no governance exclusion) |
| M4 | Governance backoff gate (found; not in original three) | `admissibility.py:347, 750-777`; surfaced `provenance_chain.py:439-451` (kind="backoff") | Governance admission re-evaluation windows | max_retries 3; backoff base 2s max 300s | Computed timestamps only | IS the governance layer itself | n/a | n/a | Provenance `backoff` entries | **RETAIN AS CONFORMANT** — governance admission state, not execution retry; must not be re-purposed |

Retry/handler conflation: runtime level NOT conflated (`StagePolicy.max_retries` separate from tool-stage `handling.on_error`, both separate from transition-kind on_error). Orchestration/chorus annotation layer PARTIAL CONFLATION: `error_handling.policy ∈ {fail-fast, fail-soft, retry, halt}` with `error_handling.retry_count` living INSIDE the error-handling vocabulary (`orchestration_surface.py:2862-2959, 4561-4564, 4387`) plus a parallel retry-registry surface (`:10979-11325`) — a taxonomy-consolidation reconciliation candidate.

Pause implications: none of the four surfaces implements preservation/snapshot/recovery — their existence does not breach pause #12; conversion toward recovery/restart semantics WOULD. M3's files are XM8 members (changes need authority re-freeze); M2's file is unpinned; provider-path work is gated by pause #6.

No retry behaviour was or may be modified at D0. The design SHALL explicitly distinguish retry policy from error-handler selection.

## 10. WS7-D0-D10: Execution and Source-of-Origin Provenance (PROV-01..PROV-08)

| Gate | Classification | Basis |
|---|---|---|
| PROV-01 execution-event identity | PARTIALLY IMPLEMENTED | Journal identity strong (9-field tuple; `(execution_id, stage_id, decision_mode)`; deterministic chain node ids). Gaps: `RuntimeTraceEvent` carries NO `execution_id` (`runtime_classes.py:155-160`); canonical `trace:{scena_id}` is deterministic-but-repeating, uniqueness restored by the process-local `(execution_id, owner_instance)` journal key (`accepted_output_journal.py:42-61`); persona builds mint a different id family (`context.py:1129-1132`). No canonical execution-event id spans journal + trace + audit. |
| PROV-02 source-of-origin carriage | PARTIALLY IMPLEMENTED | Chain construction exists with 9 origin kinds, OBSERVED/INHERITED/UNAVAILABLE, `classify_absence`, registry-definition-identity ≠ factual origin (`institutional_provenance.py:42-118, 277-290, 777-793`). EXACTLY TWO call sites (`stage_executor.py:2100-2105`; `replay_harness.py:1051`) — chains are built ONLY for collective outcomes; non-collective stages journall no chain (RQ-1 basis). |
| PROV-03 provider/model attribution | IMPLEMENTED WITH CONTRACT CONFLICT | Full chain traced: authored `node.models["primary"]` → `config["model_id"]` → dispatch `model_name = config.get("model_id")` (`stage_executor.py:1146`) → journal records the AUTHORED DECLARATION verbatim (`:1422, 1448`). Wire: Ollama payload fallback literal `"llama3.2"` (`ollama_llm.py:46`); the HTTP response's model echo is NEVER read; `ProviderResponse.model_name` = echo-of-request; normalized model only in in-memory `context.provider_info["model"]` (`provider_runtime.py:372-373`), never journalled. Actual `gemma4:12b` attribution enters via web-UI request config only. **NO evidence field anywhere records the effective wire model** (RQ-3/R-29 basis). |
| PROV-04 governance decision provenance | PARTIALLY IMPLEMENTED | Member-admission `governance_decision` node; persona governance provenance; refused dispatches retain `admission_code`, `refused_before_provider_execution`; deliberation round records carry `{decision_status, reason_code, termination}`; `RuntimeAuditRecord` + `provenance_chain.py` live. Gaps: X9 refusal reason not carried into a canonical Chord-visible error; declared-but-unwired modules (`provenance_certification.py` CEIT-2.8.4.9, `provenance_lifecycle.py`, `attestation.py` Ed25519, `replay_observability.py`) have test-only callers. |
| PROV-05 error origin/propagation chain | PARTIALLY IMPLEMENTED | `error_raised`/`policy_violation`/`error_handled` trace events; `CanonicalError.origin`; router events; declared orchestration profile model. Gap: no durable digest-protected record; no `error` node kind in the chain vocabulary. |
| PROV-06 transition/termination provenance | PARTIALLY IMPLEMENTED | `transition_decision` + router events; state-transition digest chain. Termination evidence exists ONLY in computed `trace_final_state` surface (`orchestration_surface.py:6077-6099`); NO journalled record carries termination kind/reason. |
| PROV-07 evidence integrity and versioning | IMPLEMENTED AND CONFORMANT (journal-scoped) | Digests + write-time verification + idempotent re-record + loud conflict across all three journal record classes; `record_version` conventions; schema versions. Gaps: trace events, `CanonicalError`, deliberation-only surfaces, orchestration profiles carry NO integrity; journal is process-memory only. |
| PROV-08 forward/backward traceability | IMPLEMENTED AND CONFORMANT (chain) / PARTIAL (execution) | `trace_forward`/`trace_backward` + `validate_chain` (rejects unknown schema, duplicate ids, dangling/cyclic refs, fabricated absence). Gap: cross-record traceability (journal ↔ trace ↔ audit ↔ replay report) has no shared identifier. |

### 10.1 Integrity-coverage table

| Record | Digest | Version | Write-verify | Tamper rejection |
|---|---|---|---|---|
| AcceptedOutputRecord | output_digest | record_version 1/2 | yes | JournalConflictError |
| CollectiveResultRecord | result_digest | 1 | yes | conflict rule; NO replay consumer |
| CollectiveOutcomeRecord | outcome_digest + provenance_digest | 1 | both digests + chain digest | conflict incl. provenance; verify_collective_outcome_integrity |
| Institutional chain | chain_digest | ws6d-institutional-provenance:1.0 | write + replay read | validate_chain + digest mismatch fail-explicit |
| RuntimeAuditRecord | rge_hash/effective_ir_hash/provenance_hash | none | component hashes | compared in replay bundles; not self-sealed |
| RuntimeTraceEvent / CanonicalError | NONE | none | no | no |
| ReplayEquivalenceReport | component hashes only | REPLAY_SCHEMA_VERSION 1.0.0 | no self-digest | mismatch domains |

### 10.2 WS-6 qualification handover (RQ-1..RQ-5 destination assessment)

| RQ | Assessment | Destination |
|---|---|---|
| RQ-1 prior-stage origin linkage | Chain support exists (`prior_stage_output` nodes from `binding_resolved` with `identity_mapping`, `institutional_provenance.py:356-395`) but chains are built only for collective outcomes — authored end-to-end linkage unproven exactly as WS-6 closure recorded | **WS-7** (PROV-02: extend chain carriage to non-collective stage evidence) |
| RQ-2 tool-origin provenance | `tool_output` node kind exists and is ratified; component-evidenced only; tool execution ownership sits with R-17/R-27 | **SPLIT**: evidence-carriage contract → WS-7; producing the evidence → retained under R-17/R-27 ownership |
| RQ-3 model attribution | Authored declaration recorded; wire echo discarded; normalized model memory-only; no effective-wire-model evidence field exists | **WS-7** (PROV-03) — aligns exactly with R-29's original closure requirement; identity-source decision required (AD-9) |
| RQ-4 duplicate weight-key diagnostics | Information destroyed at AST/IR normalisation before execution; not recoverable by any provenance record | **OUTSIDE WS-7** — authored-chord/lowering toolchain concern; retain qualification; route to toolchain owner |
| RQ-5 collective-result replay | `CollectiveResultRecord` absent from replay harness/contract; read-side replay consumption not wired (`accepted_output_journal.py:550-557`) | **AUTHORITY DECISION REQUIRED** — recommend ratifying collective-outcome replay as the sole historical-replay pathway and retiring the collective-result replay aspiration (not-planned), retaining `CollectiveResultRecord` as EMR-I evidence only (AD-14-adjacent; see §18) |

No silent scope expansion. No concern mutation.

## 11. WS7-D0-D11: Replay and Evidence Integrity (REPLAY-01..REPLAY-08)

| Gate | Classification | Basis |
|---|---|---|
| REPLAY-01 historical replay boundary | IMPLEMENTED AND CONFORMANT | Three modes (`replay_harness.py:176-403`): collective_outcome_selection → `_run_collective_outcome_replay`; accepted_output_carriage → `_run_journal_backed_replay`; else simulated provider loop. Governance revalidation runs first. |
| REPLAY-02 journal identity/integrity | IMPLEMENTED AND CONFORMANT | Consumption order refusal→selection→isolation→integrity→reuse; explicit absence classifications; `verify_collective_outcome_integrity`; chain validate + digest verify (`:1046-1112`); schema check fail-explicit (`:1114-1143`); fail-explicit `_journal_failure_exit`. CAVEAT: journal is in-memory per `(execution_id, owner_instance)`; cross-process replay requires harness-supplied records (persistence boundary → AD item; durable persistence belongs to Runtime Resilience per R-24). |
| REPLAY-03 error/termination reconstruction | PARTIALLY IMPLEMENTED | Declared and validated on the surface (`reconstructs_error_classification` etc., `orchestration_surface.py:13686-13692`) but the reconstructed evidence is un-digested trace metadata; no journalled error/termination record exists to replay from. |
| REPLAY-04 governance evidence reconstruction | IMPLEMENTED AND CONFORMANT | `GovernanceInvoker` revalidates before carriage consumption; `_reconstruct_identity` with mismatch diagnostics; `governance_outcome_from_replay` threshold 0.85; provenance-bundle comparison incl. GOVERNANCE_DECISION/IDENTITY_CHAIN domains. |
| REPLAY-05 transition evidence reconstruction | PARTIALLY IMPLEMENTED | Declared (`reconstructs_transition_decisions: true`, `no_transition_re_evaluation_beyond_trace: true`) but the harness contains NO transition-replay machinery and NO ReplayMismatchDomain for transitions — transition decisions preserved by contract assertion, not reconstructed/compared as evidence. |
| REPLAY-06 zero-provider-call replay | IMPLEMENTED AND CONFORMANT | `provider_reinvocation: False` asserted on both carriage paths (`:1253-1259`, `:781`); simulated mode provider-free by construction. |
| REPLAY-07 zero-Registry/CSP-rediscovery | IMPLEMENTED AND CONFORMANT (collective-outcome) / PARTIAL (journal-backed) | Collective-outcome asserts `registry_rediscovery: False`; journal-backed asserts only `provider_reinvocation: False` — no explicit registry-rediscovery guarantee declared for that mode. |
| REPLAY-08 legacy/WS6-D compatibility | PARTIALLY IMPLEMENTED; one leg DECLARED BUT UNIMPLEMENTED | record_version 1 legacy shape byte-identical; schema fail-explicit; WS6-D vocabularies closed. UNWIRED: collective-RESULT replay (RQ-5) — see §10.2 recommendation. |

**Required distinction preserved by design:** historical replay reconstructs accepted evidence; recovery initiates new execution activity; retry repeats an operation under an explicit policy. These remain separate; recovery machinery is excluded from WS-7 (Runtime Resilience successor, R-24/ADR-0162; pause #12).

## 12. WS7-D0-D12: FCQR Concern Reconciliation (FCQR-01..FCQR-07)

Full population reviewed at `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` + `.fugue/future/fcqr/INDEX.md` + `FCQR-CURRENT-STATE.md`. Statuses verified UNCHANGED: **R-17 OPEN (split obligations — Level-S tool work outstanding, dependency only for WS-7), R-27 OPEN (frozen provider/tool contracts — dependency only), R-28 CLOSED (preserved), R-29 OPEN (WS-7 candidate), R-30 OPEN (provider-binding successor — provenance adjacency only).** No concern closed, merged, or reassigned; no register mutation.

**R-29 original requirement reconciled (FCQR-04):** RC-WS5C-STAGE-MODEL-PROVENANCE-01 — "Stage-Level Attribution of the Actual Selected Model in Stage Provenance"; status OPEN, DEFERRED — NO PROVENANCE SCHEMA OR RUNTIME MODIFICATION AUTHORISED; recorded prospective destination WS-7 (NOT OPENED at registration); reconsideration trigger "WS-7 commissioning…" (now occurred); closure requirement: "Stage-level attribution of the actual selected model through an authorised provenance enhancement, preserving accepted provenance contracts". Alignment: SQUARELY in WS-7 scope — a provenance-attribution/evidence-contract concern, not recovery machinery. It is the same gap as PROV-03/RQ-3. **Recommendation: carry R-29 as a WS-7 implementation-candidate concern (RECONCILE IN WS-7); actual closure requires an authorised provenance enhancement in a later milestone, not D0** (AD-10). Classification of the concern itself: implementation candidate, classification reserved to the destination owner per its record.

**Stream G row-numbering inconsistency STILL VISIBLE** (register cites rows 16/17/18; actual data rows 17/18/19 — off by one). Recorded as found; a future Authority-sanctioned additive erratum, not a D0 act.

## 13. WS7-D0-D13: Thirteen-Pause Assessment (PAUSE-01..PAUSE-13)

Source: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md`; cross-check `WS6D-PAUSE-EXCEPTIONS-AND-OR10-ACTIVATION-RECORD-01.md`.

| # | Pause | Status | WS-7 relevance | Exception needed for original-scope WS-7? |
|---|---|---|---|---|
| 1 | Batch N / ADR-RX-01 / cluster cognition / handoff-contract implementation prohibited | IN FORCE; WS6-D narrow exception EXPIRED | Outside WS-7 scope | No |
| 2 | Cluster execution/activation/unfencing requires separate authority | IN FORCE; WS6-D continuing-use CONFIRMED bounded (canonical pathway only) | Bounds any collective-recovery narrative | No (original scope) |
| 3 | Hash-pinned files require authority-owned re-freeze | IN FORCE | ANY change to pinned error surfaces requires a future re-freeze act | Not for D0; per implementation cycle |
| 4 | Grammar/parser fixture breaks are loud signals requiring authority disposition | IN FORCE | Parser/error-path work | No — sentinel, not exception |
| 5 | Arbitration implementation/activation requires own authority | IN FORCE; WS6-D narrow CCE exception EXPIRED | Outside WS-7 | No |
| 6 | **Provider-path/transport work proceeds only through a certified-surface authority event** | IN FORCE | **HIGH** — governs provider attribution surfaces (`provider_runtime.py` pinned; transports unpinned) | **Only if a future WS-7 implementation touches provider paths** (e.g. RQ-3 wire-attribution evidence). NOT needed for D0 |
| 7 | Deterministic-path byte-identical reproduction | IN FORCE | WS-7 evidence/replay-integrity design must preserve byte-identity | No (binding discipline) |
| 8 | Federated topology/API pinned | IN FORCE | Distributed recovery out of scope | No |
| 9 | Approval-gated writes; `archive/` protected | IN FORCE | ADR writes approval-gated | Mandatory gate, not exception |
| 10 | PostgreSQL availability / P-CON-05 restart chain | IN FORCE | Binds durable-persistence work (none in original scope) | No |
| 11 | Governance Runtime etc. excluded unless separately authorised | IN FORCE, conditional | "Governance Runtime" is in the exclusion set — a scoping constraint on WS-7's own title surfaces | Only if governance-runtime repo surfaces separately authorised |
| 12 | **Runtime implementation of preservation/snapshot/recovery surfaces prohibited absent separate authorisation** | IN FORCE, conditional (ADR-0162 architecture-only; R-24 deferred to uncommissioned Runtime Resilience successor) | **Most WS-7-relevant pause.** Existing retry mechanisms are in-run loops, NOT recovery surfaces — their existence does not breach the pause. Any WS-7 movement toward recovery/restart/snapshot/retry machinery would breach it and re-open R-24 | **Only if WS-7 scope were expanded beyond original governance/provenance/evidence. NOT needed for original scope** |
| 13 | Optimistic-concurrency repository surfaces deferred | IN FORCE | Concurrent recovery excluded from ADR-0162 minimum viability | No |

Release rule honoured: no WS-7 success automatically lifts any pause; every release/exception requires separate Authority determination. No exception granted at D0.

## 14. WS7-D0-D14: Certified-Surface and XM8 Impact Schedule (AC21)

Starting baseline: XM8 `43060214…`/405/LOCKED. NO manifest modification at D0; the schedule below is the INPUT to a future Authority certified-surface/membership ruling (AD-11).

| Path | XM8 | Current SHA-256 | M7 pin |
|---|---|---|---|
| `chorais/runtime/error_registry.py` | absent | `184b2c0859c3a0ee7272a093c00b99381ef30fc886f810478c04d2eca54c66cb` | none |
| `chorais/runtime/orchestration_surface.py` | absent | `7668a10a5c42aafdd35184de0db5369618c2d7b34d622828956ce539e3ac6b6b` | none |
| `chorais/runtime/state_transition.py` | absent | `2c0622b12632038329605dea6816b494c20b4bcda120e773c672ac4c33a7ab33` | none |
| `chorais/scena/canonicalisation/passes/transition_normalisation.py` | MEMBER | `586722e5a0ab1e827877f96e96d003e8aef78f7172a80ad5caadeaaa62bcaaf4` | none |
| `chorais/runtime/stage_executor.py` | MEMBER | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | YES (== current) |
| `chorais/runtime/replay_contract.py` | MEMBER | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | YES |
| `chorais/runtime/replay_harness.py` | MEMBER | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | YES |
| `chorais/runtime/accepted_output_journal.py` | MEMBER | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | YES |
| `chorais/runtime/institutional_provenance.py` | MEMBER | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` | none |
| `chorais/runtime/provider_runtime.py` | MEMBER | `e3527f4acd37de5f443bb68862fb24e183d1840d6aced169a6cb6ef53e6a474b` | none |
| `chorais/runtime/provider_adapter.py` | MEMBER | `db474001e6c6c1e5ef7d1fd8485cf7bebfc0e65bff2d9591d0bbec27646054ed` | none |
| `chorais/runtime/transition_router.py` | MEMBER | (member; digest in manifest) | none |
| `chorais/runtime/errors.py` | MEMBER | (member) | none |
| `chorais/runtime/runtime_classes.py` | MEMBER | (member) | none |
| `chorais/runtime/scena_invocation.py` | **absent** | (unpinned) | none |
| `chorais/runtime/admissibility.py` | MEMBER | (member) | none |
| `chorais/execution/provider/retry_fallback_runtime.py` + `execution_runtime.py` | MEMBERs | (members) | none |
| `chorais/runtime/policy_violation_handler.py` | MEMBER | (member) | none |
| `chorais/scena/errors.py` / `canonical.py` / `canonicalisation/passes/error_normalisation.py` | MEMBERs | (members) | none |
| `chord/errors.py` | MEMBER | `b4bc8883008964a14cbe07b71458c117d9e60b4695013e531ee1482a046b2857` | none |
| `chord/grammar/Chord.g4` | absent | `f18faff6c299141e92369c2ee22757a6faa955aa7db04434155790a294542e39` | none — grammar change is WS-LE-owned |
| `chord/ir/types.py` / `validator.py` | MEMBERs | `21d153daaf07393eafbbf2750563ce28f9ddc3738a5458e35ba36c31a5a1b887` / `937e9a69c1eaf4b711bd0da8b02ef3e4d75ea80060281e093778c9edb9589f88` | none |
| `chord/emitter/common.py` | MEMBER | `7af9cf0a61316429d36286c1c15d846b3118a53d33f6fbb6050e3867f4f8954b` | none |
| `chord/parser/ast.py` / `chord/ir/builder.py` | MEMBERs | (members) | none |
| `chorais/providers/ollama_runtime_transport.py` | absent | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | none |
| `chorais/providers/ollama_llm.py` | absent | `2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5` | YES (test :62) |
| `chorais/providers/models.py` | MEMBER | (member) | none |
| `chorais/runtime/mcp/unified_error_mapping.py` | absent | `80291339a29dd0c3f9db6ac17eafaaed24d7dc594d9d6a2c999c26d5d5a5c829` | none |
| `chorais/runtime/intrinsic_tools.py` | absent | (unpinned) | none |
| `chorais/providers/provider_backed_tools.py`, `provider_binding_v1.py` | absent | (unpinned) | none — R-27 frozen-contract surfaces |

M7 pin map complete (8 surfaces, all current digests match pins): `ollama_llm.py`, `stage_executor.py`, `structured_consumption.py`, `accepted_output_journal.py`, `replay_contract.py`, `replay_harness.py`, `parallel_coordinator.py`, `cognition/consensus/engine.py`.

Stale-copy hazard (reconfirmed): `build/lib/chorais/runtime/{errors,errors_v2,orchestration_surface_compatibility}.py` and `archive/retired/chord/pipeline_v2/errors.py` carry retired vocabularies — packaging hazard requiring disposition.

## 15. WS7-D0-D15: WS-LE Prerequisite Contract (WSLE-01..WSLE-06)

| Gate | Contract content (design handover; nothing implemented) |
|---|---|
| WSLE-01 canonical error-code vocabulary | Single consolidated classification where every matchable error carries unified code, severity (ratified mapping), recoverability class (FAIL_STOP / RETRYABLE_DETERMINISTIC / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED — the only existing recoverability vocabulary, `error_registry.py:15-18`), governance-refusal mark, integrity-failure mark, replay-treatment mark, and explicit handler eligibility. Governance/safety refusals handler-INELIGIBLE; valid unresolved collective outcomes are decision values, NEVER matchable codes. |
| WSLE-02 error matching + handler eligibility | Matching against the canonical vocabulary only; eligibility field delivered by WS-7 (exists nowhere today); diagnostic aliases do not create second canonical errors; collapse-to-sink behaviour (`SCENA_UNKNOWN_ERROR`, MCP timeout/unreachable) reconciled BEFORE matching is built. |
| WSLE-03 ON_ERROR transition semantics | Stage-level executed transitions are the semantic base (deterministic selection — precedence key to be ratified per AD-6); graph-level route disposition ratified per AD-5 before WS-LE grammar is designed. |
| WSLE-04 handler scope and continuation | Handler = target stage executing as a normal stage; nested failure classified per the same contract; no retry primitives; no governance-decision alteration. |
| WSLE-05 governance/retry/recovery boundaries | Permitted: continue to a handler stage on eligible classes. Prohibited: retry primitives (retry mechanisms governed separately per §9), governance-refusal interception. Reserved for Runtime Resilience: checkpoint/restart/rehydration/recovery lineage (R-24/ADR-0162; pause #12 governs until lifted per the WS-LE scheduling note). |
| WSLE-06 replay and provenance obligations | Handler transitions must be recordable and reconstructable without new execution (`reconstructs_transition_decisions`, no re-evaluation beyond trace); XM8/M7 pin discipline on all touched surfaces. |

WS-LE SHALL NOT need to invent a second error taxonomy, second transition engine, independent recovery scheduler, or alternative governance-admission mechanism. Unified WS-LE schedule unchanged (computed indexing; write-once define; explicit local `let mut`; bounded `for each`; governed on error; bounded arithmetic subject to Decimal design). WS-LE remains unopened.

## 16. WS7-D0-D16: Implementation Milestone Runbook (proposal only; NOT ratified)

| Milestone | Objective | Certified surfaces (principal) | Pause deps | FCQR deps | Acceptance gates (indicative) | XM8 impact |
|---|---|---|---|---|---|---|
| W7-M1 | Canonical governance and execution evidence (enforcement-point carriage; policy identity at decision level; canonical execution-event identity) | stage_executor, accepted_output_journal, admissibility, trace_governance, runtime_classes | #3 (re-freeze per cycle) | R-29 adjacency | GOV-01..08 negative-path + integrity tests | Re-pins + possible admissions |
| W7-M2 | Error taxonomy consolidation (AD-1..AD-4 execution: authoritative vocabulary designation, severity mapping, canonical conversion, X5 identity preservation) | error_registry, runtime_classes, orchestration_surface, error_normalisation, canonical.py, unified_error_mapping, providers/models | #3 | — | ERR-01..12 | Re-pins + admissions (unpinned principal taxonomy surfaces) |
| W7-M3 | Error propagation and termination (durable error/termination evidence carriage; silent-swallow dispositions) | stage_executor, tool_invoker, provider_adapter, transition_router, orchestration_surface | #3, #6 if provider-path touched | R-17/R-27 dependency | propagation chain tests | Re-pins |
| W7-M4 | ON_ERROR transition reconciliation (AD-5/6/7 execution: precedence, dead branch, route_to_error_stage, ErrorRouteIR disposition) | transition_router, executable_plan, transition_normalisation, stage_executor, chord/ir/*, error_router | #3, #4 (fixture sentinel) | — | ROUTE-01..10 | Re-pins |
| W7-M5 | Provider/model and source provenance (RQ-3/R-29 effective-model attribution; RQ-1 non-collective chain carriage; RQ-2 evidence contract) | stage_executor, provider_runtime, provider_adapter, institutional_provenance, accepted_output_journal | **#6 mandatory** (provider paths) | **R-29** | PROV-01..08 | Re-pins + admissions |
| W7-M6 | Evidence integrity and replay compatibility (AD-14 RQ-5 disposition; transition-replay machinery or declared-boundary ratification; journal-backed registry-rediscovery declaration) | replay_contract, replay_harness, accepted_output_journal, orchestration_surface | #3 | — | REPLAY-01..08 | Re-pins |
| W7-M7 | Live conformance, final regression, preservation | — | LIVE-G0 safeguards (§18) | — | FINAL01..16, full unit suite, XM8 reconciliation | Preservation act (separate authority) |

For every milestone: scope, surfaces, pause requirements, FCQR dependencies, acceptance gates, negative-path fixtures, regression population (tight blast-radius; full suite only at M7), XM8 impact, Authority checkpoint, and stop conditions are recorded above and SHALL be re-verified at each milestone commission. The schedule is a PROPOSAL for the next Authority instrument; it is not self-ratifying.

## 17. WS7-D0-D17: Deterministic, Negative-Path and Live Acceptance Plan

### 17.1 Deterministic/negative-path populations (indicative)
- GOV: enforcement-point carriage on refusal evidence; ingress carve-out trace-consistency behaviour; refusal short-circuit in all three replay modes.
- ERR: severity mapping round-trips (V4↔V5 tier); X5 identity preservation through canonicalisation; Registry recoverability semantics or retirement; MCP collapse disposition.
- ROUTE: single-vs-multi on_error selection determinism (ratified key); missing-route explicit termination (existing tests preserved); nested handler failure; dead-branch removal regression.
- RETRY: zero `time.sleep` invariant on live paths; retry-visibility in evidence; governance non-retryability invariants (existing).
- PROV/REPLAY: chain carriage for non-collective stages; effective-model-attribution evidence; zero-provider-call and zero-rediscovery invariants; tamper/missing/mismatch fail-explicit (existing tests preserved).

### 17.2 Live plan (future W7-M7 only)
LIVE-G0 safeguards mandatory before every live batch (15/15 gate as accepted at WS6-D D7): authorised provider; authorised model (`gemma4:12b` baseline); redacted endpoint config; governance admission; synthetic inputs; invocation ceilings; timeout ceilings; **no silent retry, no response repair, no mock fallback**; strict parsing/validation; provider/model attribution; execution error classification; propagation evidence; replay without provider reinvocation. WS-7 SHALL NOT introduce new live recovery or retry behaviour merely to satisfy a test; the live population reflects the ratified scope only.

### 17.3 W7-M7 final evidence specification — W7-FINAL01..FINAL16

| Gate | Required final evidence | Evidence class (planned) |
|---|---|---|
| FINAL01 governance decisions attributable end-to-end | Authored Scena execution + deterministic integration | Authored + integration |
| FINAL02 canonical error identities preserved | Deterministic integration | Integration |
| FINAL03 severity/classification deterministic | Deterministic integration + component | Integration |
| FINAL04 propagation preserves causal origin | Deterministic integration | Integration |
| FINAL05 stage-level ON_ERROR conforms | Authored Scena execution + negative-path | Authored + integration |
| FINAL06 graph-level route behaviour matches ratified disposition | Depends on AD-5 outcome (authored execution or declared-boundary static verification) | AD-5-dependent |
| FINAL07 transition precedence deterministic | Deterministic integration (ratified key) | Integration |
| FINAL08 no governance bypass via error handling | Deterministic integration (negative-path) | Integration |
| FINAL09 existing retry behaviour reconciled | Component + static contract verification (no behavioural change without separate authority) | Component/static |
| FINAL10 provider/model attribution evidenced | **Actual live provider execution** + authored execution | Live + authored |
| FINAL11 source-of-origin provenance traceable | Authored Scena execution (chain forward/backward) | Authored |
| FINAL12 error/transition evidence journalled | Deterministic integration (digest-protected records) | Integration |
| FINAL13 replay reconstructs without provider calls | Deterministic integration (zero-call assertions) | Integration |
| FINAL14 missing/tampered evidence fails explicitly | Deterministic integration (negative-path) | Integration |
| FINAL15 legacy WS-1..WS-6 compatibility | Targeted regression + full unit suite | Regression |
| FINAL16 XM8 and final regression fully reconciled | Preservation execution + full unit suite | Preservation/regression |

A weaker evidence class SHALL NOT be represented as stronger evidence. These are FUTURE acceptance requirements, not evidence produced at D0.

## 18. WS7-D0-D18: Authority Decision Register (AD-1..AD-14) and Residual Risks

| ID | Decision | Options | Recommendation | Required Authority act |
|---|---|---|---|---|
| AD-1 | Canonical error-taxonomy owner | (a) `error_registry.py` as declared authority; (b) `runtime.*` `canonical_error()` records as de-facto authority + consolidated design-time registry artefact; (c) new consolidated registry | **(b)** — runtime records are the de-facto authority (143 sites, XM8-protected, only vocabulary reaching traces+termination+governance); `error_registry.py` disposition (retire vs retain as recoverability-class vocabulary) separately; `E-REPLAY-VAL-*` registration decision | Implementation-commission ratification; error_registry disposition ruling |
| AD-2 | Severity authority + compatibility mapping | (a) single vocabulary; (b) V5 authoritative + formally defined mapping incl. fatal↔critical | **(b)** — no silent reinterpretation; mapping formally ratified | Design ratification at W7-M2 |
| AD-3 | CanonicalError representation | (a) unify into one type; (b) dual representation + explicit conversion contract at chord bridge | **(b)** — runtime TypedDict = execution-time canonical; scena dataclass = authored-pipeline canonical; ratified conversion contract | Design ratification; both files XM8-protected |
| AD-4 | X5↔SCENA treatment | (a) preserve X5 identity via mapping; (b) retire X5 with ratified alias table; (c) accept collapse | **(a)** — preserve identity; eliminate lossy sink-collapse by design | Design ratification; possible canonicalisation change = compatibility break sign-off |
| AD-5 | Stage-level vs graph-level ON_ERROR ownership | A: lower graph routes into stage transitions (one consumer); B: domain-separation of two subsystems; C: executable declared profile | **A+C target; B transitional if minimal change preferred**; requires ruling on whether `SyncExecutionEngine`/`ErrorRouter` is on a certified execution path | Ownership adjudication + design ratification |
| AD-6 | Transition precedence | (a) ratify string-`transition_id` first-wins as intentional; (b) authored-order (canonical index) precedence; (c) escalate multiples (declared semantics executable) | **(b)+(c) combined**: authored-order precedence AND a multiple-on_error rule aligned with the declared profile | Design ratification; canonicalisation compatibility-break sign-off |
| AD-7 | Dead `on_error` branch disposition | (a) remove at implementation; (b) document permanently dormant | **(a)** remove, with XM8 re-pin of `transition_router.py` | Implementation-authorised removal |
| AD-8 | Existing automatic retry governance | Adopt four-surface inventory (M1 RECONCILE; M2 RECONCILE; M3 RECONCILE+RESTRICT; M4 RETAIN); no behaviour change without separate authority; retry/handler separation preserved; orchestration `error_handling.retry` conflation into taxonomy-consolidation scope? | **Adopt inventory; RESTRICT M3 at its next touched cycle; include conflation in W7-M2 scope** | Inventory adoption; no D0 change |
| AD-9 | Provider/model provenance contract | Identity source: (a) authored declaration (status quo); (b) request-resolved model; (c) wire echo | **(b) as primary evidence with (c) captured where the backend echoes it**; closes RQ-3/R-29 via an authorised provenance enhancement in W7-M5 | Provenance-enhancement authorisation (R-29 closure requirement) |
| AD-10 | R-29 destination | RECONCILE IN WS-7 vs elsewhere | **RECONCILE IN WS-7** (its recorded prospective destination; trigger occurred); no register mutation at D0 | Destination-establishing act at the implementation commission |
| AD-11 | Certified-surface permissions + XM8 admissions | §14 schedule; unpinned principal taxonomy surfaces (error_registry, orchestration_surface, state_transition, scena_invocation, unified_error_mapping, transports) as post-implementation membership candidates | Schedule as INPUT; no modification now | Certified-surface event per cycle; membership ruling under pause #3/RQ-D-3 |
| AD-12 | Standing-pause exceptions | #6 (provider paths) and #12 (recovery) candidates | **No exception now**; #6 only if W7-M5 provider-path work proceeds; #12 only if scope ever expands | Separate Authority determination |
| AD-13 | WS-LE prerequisite acceptance | Adopt §15 package | **Adopt** | Ratification at the implementation commission |
| AD-14 | Final milestone schedule + RQ-5 disposition | Ratify §16 runbook; RQ-5: retire collective-result replay aspiration vs wire it | **Ratify §16 as proposal; retire RQ-5 replay leg (collective-outcome = sole historical-replay pathway)** | Runbook ratification; RQ-5 disposition ruling |

**Additional Authority decisions surfaced by D0** (beyond the commission's fourteen): ingress carve-out scope (broad exemption vs phase-scoped narrowing; trace-consistency contract amendment); enforcement-point-as-evidence-field ratification; dual refusal vocabulary mapping (`runtime.policy.*` vs `runtime.governance.blocked` vs X9 vs `GovernanceBlockedError`); silent-swallow site dispositions (`provider_adapter.py:311`, `tool_invoker.py:205`) and lossy MCP collapse; `route_to_error_stage` inertness (wire vs redeclare annotation-only); bypass-vocabulary unification (code-prefix vs error-class); `handling.on_error` vs transition-kind boundary; canonical execution-event identity contract (trace `execution_id`, `trace:{scena_id}` + `owner_instance` ratification); durable error/termination evidence record types; declared-but-unwired provenance modules (`provenance_certification.py`, `provenance_lifecycle.py`, `attestation.py`, `replay_observability.py`) — ratify as future WS-7 scope, retain declared, or retire; journal persistence boundary (durable persistence → Runtime Resilience per R-24); stale-copy hazard disposition (`build/lib` retired vocabularies); Stream G off-by-one erratum.

**Residual risks:** (1) two parallel error-routing subsystems exist and have already drifted once silently — highest architectural risk; (2) severity top-tier asymmetry makes cross-boundary error handling non-representable; (3) `SCENA_UNKNOWN_ERROR` sink can silently absorb future vocabulary migrations; (4) M3 retry's string-matched classification and non-raising termination are latent correctness hazards; (5) journal in-memory boundary means cross-process evidence continuity is unproven (durable restart excluded by scope — honestly recorded).

## 19. WS7-D0-D19: D0 Acceptance Matrix (WS7-D0-AC01..AC24)

| Gate | Result | Basis |
|---|---|---|
| AC01 original scope preserved | PASS | §1; no scope expansion; exclusions honoured |
| AC02 WS-6 closure and XM8 baseline verified | PASS | HEAD/manifest verified at entry and after recording (§20) |
| AC03 governance contract complete | PASS | §2 (GOV-01..08 evidenced; design chain proposed; limitations documented) |
| AC04 error taxonomy inventory complete | PASS | §3 (18 surfaces, ≥350 codes, design-grade) |
| AC05 canonical error ownership proposed | PASS | §3/§4 + AD-1 recommendation |
| AC06 severity and recoverability reconciled | PASS | §4.2 (six vocabularies; mapping proposed; AD-2) |
| AC07 error propagation contract specified | PASS | §5 (chain map; requirements; boundary) |
| AC08 valid non-convergence distinguished from failure | PASS | §5 (decision values never matchable codes; preserved boundary) |
| AC09 stage-level ON_ERROR contract specified | PASS | §6 (executed path; ten questions answered) |
| AC10 graph-level ErrorRouteIR disposition proposed | PASS | §7 (corrected two-subsystem finding; options A/B/C; AD-5) |
| AC11 dead transition branch disposition proposed | PASS | §8 (mechanics confirmed; removal proposed; AD-7) |
| AC12 transition ordering divergence reconciled | PASS | §8 (authored-order precedence proposed; AD-6) |
| AC13 existing retry mechanisms assessed | PASS | §9 (four surfaces inventoried; never-slept confirmed; classifications) |
| AC14 governance and retry boundaries specified | PASS | §2/§9 (no bypass; retry≠handler; pause implications) |
| AC15 execution provenance contract specified | PASS | §10 (PROV-01..08; identity map; integrity table) |
| AC16 source-of-origin evidence limitations preserved | PASS | §10.2 (RQ-1..RQ-5 destinations; registry-identity ≠ origin preserved) |
| AC17 replay and evidence integrity specified | PASS | §11 (REPLAY-01..08; three-way distinction preserved) |
| AC18 full FCQR population reconciled | PASS | §12 (statuses unchanged; R-29 reconciled; Stream G erratum noted) |
| AC19 R-29 ownership recommendation supported | PASS | §12/§18 AD-10 (original definition inspected verbatim) |
| AC20 all thirteen standing pauses assessed | PASS | §13 (individually assessed; no exception granted) |
| AC21 certified-surface schedule prepared | PASS | §14 (30+ surfaces with XM8/M7 status and digests) |
| AC22 WS-LE prerequisite contract prepared | PASS | §15 (WSLE-01..06) |
| AC23 final runbook and acceptance plan prepared | PASS | §16/§17 (W7-M1..M7; W7-FINAL01..16 with evidence classes) |
| AC24 no behavioural implementation or preservation modification | PASS | Read-only cycle; XM8 unchanged (verified below); zero code delta |

**WS7-D0-AC01..AC24: 24/24 PASS.** Per commission §14, each PASS evidences design completion, not implementation.

## 20. WS7-D0-D20: Final Design Readiness Recommendation

**Classification: PASS WITH CONDITIONS — D0 design complete; implementation NOT authorised.**

1. The Governance, Provenance and Execution Evidence architecture is now designed against verified code reality: the governance evidence chain is strong on journal/institutional surfaces and weakest on tool/memory decisions and trace events; the canonical error taxonomy is inventoried at design grade (≥350 codes, 6 severity vocabularies, 2 non-representable CanonicalError types, 5 refusal mechanisms, 2 parallel error-routing subsystems); provenance and replay integrity are journal-scoped and conformant with declared-but-unimplemented legs honestly recorded.
2. Design readiness is CONTINGENT on the Authority decisions AD-1..AD-14 (§18). The most consequential: error-taxonomy ownership (AD-1), severity mapping (AD-2), ON_ERROR ownership and precedence (AD-5/AD-6), retry governance adoption (AD-8), provider/model attribution source (AD-9 — the R-29 closure path), and the RQ-5 retirement recommendation (AD-14).
3. Corrections C-ERR-a/b/c and C-ROUTE-a/b/c to prior readiness-level findings are recorded additively; the prior records stand as issued, with these refinements authoritative for design purposes.
4. Readiness state: detailed scoped design — READY upon AD-1..AD-4 adjudication; implementation-commission preparation — READY AFTER AD-1..AD-14; behavioural implementation — NOT AUTHORISED by this report.
5. STOPPED before implementation. XM8 preserved unchanged; no FCQR mutation; no pause change; no remote push; records additive.

---

*End of WS7-D0 design report. All observations were read-only against HEAD 1fcf371a/1d9c509f. No code, manifest, register, pause, ledger, or historical record was modified.*
