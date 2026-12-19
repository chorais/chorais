# WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-ASSESSMENT-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01 (recorded verbatim in this directory at commit `51adfbe4`)
**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation · Tranche CHORAIS-MVP-ER-01 · Workstream WS-7 (NOT OPENED)
**Cycle type:** Evidence-only, read-only assessment. **No behavioural implementation, no XM8 modification, no FCQR mutation, no pause change, no remote push.**

## Opening baseline verification (AP03, D02)

Verified independently at assessment entry:

| Anchor | Required | Verified |
|---|---|---|
| Repository HEAD | `2d243862` (complete identity) | `2d243862d908159dbb7b68c861ad471e7e4a742f` — WS6-D and WS-6 formal closure commit |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` |
| Membership / version / status | 405 / X.M.8 / LOCKED | 405 / X.M.8 / `locked` — exact match |
| Rollback / lineage anchors | intact | `1919440bd33e…`, `5fd43c4d4af6…`, `f667d322aa58…`, `a1c6ec86793c…`, `ee51c05fa091…`, `d13ec9d6cb05…` all resolve |
| Working tree | clean of tracked drift | Only intentionally-uncommitted `.fugue/work/` scratch present (untouched) |
| WS-6 closure | reconciled | WS6-D and WS-6 CLOSED WITH RECORDED QUALIFICATIONS (Instrument 3 §7/§8); RQ-1..RQ-5 preserved; RQ-6/RQ-7 discharged; FCQR R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED unchanged; thirteen pauses RETAINED |

Zero unexplained drift. Commission §18 stop conditions: none triggered.

---

## WS7-AP-D01 — Governing Instrument and Scope Inventory (AP01)

### Original WS-7 identity

**WS-7's original, authoritative identity is "Governance, Provenance and Execution Evidence"** — a cross-cutting workstream in the tranche's dependency sequence B. Source records (verbatim, verified):

- `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` (work-unit register): "WS-7 **Governance, Provenance and Execution Evidence**" within "work units = workstreams WS-1..WS-11 of the accepted tranche proposal (CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01)".
- `.fugue/state/CHORAIS-MVP-ER/active-tranche.md`: "WS-7 Governance, Provenance and Execution Evidence **(cross-cutting from WS-1)**".
- `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` §1: "**Provenance and execution evidence.**" is a ratified MVP capability bullet.
- `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md`: "**Reserved for later workstreams** … governance envelope full carriage **(WS-7)**" (ratified DEFERRED-AUTHORISED reservation).
- `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/audit/AUDIT-PACKAGE.md`: `governance_envelope` (scena), posture/profile overlays → "**WIRE** (governance carriage), **sequencing per WS-7**"; "Runtime enforcement machinery exists and is Chord-fed only via metadata today".
- WS6 closure handover (WS6-CLOSE-D11): "WS-7 owns the taxonomy consolidation that gates WS-LE `on error` (LANG-D09)" and "ON_ERROR transition-contract assessment: WS-7 precondition per `WS6D-WSLE-SCHEDULING-NOTE-01.md` §1".

**Provenance limitation (declared, per WS5 precedent):** the verbatim `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01` text is NOT promoted as a standalone record anywhere in the repository; it is referenced only by the tranche map and active-tranche registers. Original WS-7 scope is therefore reconstructed from secondary authoritative instruments. This limitation is recorded, not resolved.

### Distinguishable scope populations

| Population | Content | Source |
|---|---|---|
| Explicitly commissioned WS-7 obligations | Governance envelope full carriage (WIRE, sequenced per WS-7); provenance and execution-evidence carriage (programme capability); cross-cutting governance carriage from WS-1 | Tranche map, active-tranche, programme charter, WS-1 audit/decision package |
| Deferred obligations assigned to WS-7 | Governance envelope full carriage (DEFERRED-AUTHORISED); stage-model provenance R-29 destination "proposed prospective destination WS-7"; error-code taxonomy consolidation + ON_ERROR transition-contract assessment (assigned at WS6 closure) | DECISION-PACKAGE, MVP register R-29, WS6-CLOSE-D11, WS6D-WSLE-SCHEDULING-NOTE-01 |
| Dependencies inherited from WS-1..WS-6 | WS-6 execution-completion vs collective-decision-success distinction; in-memory journalling + same-process replay; RQ-1/RQ-2/RQ-5 replay and provenance limitations; WS-3 binding-failure surfaces; WS-4 concurrency/timeout qualifiers; R1–R5 evidence model | WS6-CLOSE-D11 handover |
| Runtime Resilience successor obligations | Durable restart, execution checkpointing, rehydration, failure recovery, recovery lineage, side-effect protection, governance reauthorisation (REC-01..REC-14 / REC-G1..G12; ADR-0162 ratified architecture-only) — **destination: the ADOPTED Chorais Runtime Resilience successor tranche, NOT WS-7** ("SHALL NOT be absorbed into WS3-D, WS-5, WS-6 or ECOS-J") | FCQR INDEX RC-WS3D-1, register R-24, ADR-0162 |
| WS-LE-reserved items | `on error` handler grammar and runtime (gated on WS-7 outputs); computed indexing `[i]`; write-once `define`; stage-local `let mut`; bounded `for each`; bounded arithmetic | WS6D-WSLE-SCHEDULING-NOTE-01 §1–§3 |
| New proposals not yet ratified | The resilience/recovery framing of the present commission's §3 candidate schedule — the commission itself is **DRAFT FOR AUTHORITY ISSUE** and its schedule is explicitly "a candidate assessment schedule, not a ratified implementation scope" | The commission instrument |

### SCOPE CONFLICT REPORTED (not resolved) — commission §2.1 binding rule

1. **No original instrument assigns WS-7 a resilience, recovery, retry, checkpointing or error-taxonomy mission.** Every original carrier defines WS-7 as governance/provenance/evidence. The resilience framing originates in the present draft commission and, narrowly, in the WS6 closure handover (taxonomy + ON_ERROR only). Adopting the §3 schedule as WS-7 scope would be an **expansion of original scope requiring an explicit Authority act**, not a ratification.
2. **Durable restart / checkpointing / recovery conflict with the adopted Runtime Resilience destination.** R-24/RC-WS3D-1 + ADR-0162 D-7 adopted a *separate* successor tranche with an explicit SHALL-NOT-BE-ABSORBED clause. WS7-CAP06/CAP07/CAP13 would place checkpointing, stage restart and durable restart inside WS-7. Absorption would contradict the adopted destination unless the Authority re-adjudicates R-24's ownership.
3. **Standing pause #12 conflict:** "Recovery-runtime implementation prohibited" — retained with "Runtime Resilience successor tranche posture preserved" (WS6-CLOSE-D08). A WS-7 recovery implementation would require a pause exception this commission cannot grant.
4. **Registry re-resolution/rebinding ownership is undetermined** in any instrument (WS7-CAP14 requires this assessment to determine it; reported as an open Authority decision).
5. Retry (WS7-CAP05) is bounded by ADR-0162 D-4/D-5 and the commission's own §7.3 ("No automatic retry is authorised by this commission") — while **three automatic retry mechanisms already exist in the runtime** (D06 below). This is a governance-vs-existing-code reconciliation the Authority must adjudicate before any WS-7 retry consolidation.

---

## WS7-AP-D02 — WS-6 Closure and XM8 Baseline Reconciliation (AP02, AP03)

Covered in the opening baseline verification above. WS-6 closure posture fully reconciled: WS6-D and WS-6 closed with recorded qualifications; handover package (WS6-CLOSE-D11 items 1–7) is the inheritance surface for WS-7; XM8 `43060214…`/405/LOCKED independently recomputed and unchanged through this assessment; the XM8 manifest was not modified, and no protected surface was touched (AP23 evidence: this cycle produced records only; `git status` clean of tracked drift throughout).

---

## WS7-AP-D03 — Existing Error-Code Taxonomy Inventory (AP04, AP05)

### Priority finding

**The repository contains at least eight distinct, partially overlapping error taxonomies.** No single authoritative taxonomy exists today; consolidation (WS7-CAP01) is the WS-LE `on error` gate obligation.

| # | Surface | Location | Vocabulary | Metadata present |
|---|---|---|---|---|
| 1 | Canonical error-family registry | `chorais/runtime/error_registry.py` | `E-IR-*`, `E-EIR-*`, `E-SCENA-*`, prefix classes `E-PROVIDER-*`/`E-ROUTE-*`/`E-REPLAY-*`/`E-PERSONA-*`/`E-DETERMINISM-*`/`E-DIST-*` | Recoverability classes `FAIL_STOP / RETRYABLE_DETERMINISTIC / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED`; severity ABSENT. Self-described authoritative (ECOS-A WU-3D D2). **No live emitters found for `E-PROVIDER-*`, `E-ROUTE-*`, `E-DIST-*`** — descriptive only |
| 2 | Orchestration error-classification catalog | `chorais/runtime/orchestration_surface.py` `_ERROR_CLASSIFICATION_CATALOG` | 8 classes (`scena_error`, `provider_error`, `retry_error`, `governance_violation`, `safety_violation`, `memory_context_error`, `transition_error`, `system_error`) with lower_snake codes | Propagation precedence (`governance_violation > safety_violation > memory_context_error > system_error > retry_error > transition_error > provider_error > scena_error`); governance/safety/memory/system classes skip on_error transitions and retries. Severity ABSENT |
| 3 | Chord ingestion family | `chord/errors.py` | `chord.parse_error`, `chord.ir_error`, `chord.scena_validation_error`, `chord.expansion_error`, `chord.canonicalisation_error`, `chord.runtime_error` | Structured fields (line/column/snippet/kind); severity/recoverability ABSENT |
| 4 | Scena semantic-pass model | `chorais/scena/errors.py` | `X5-VAL-001/002/003/010`, `X5-REF-001/002/003` (free-form codes) | Severity `error\|warning\|info`; recoverability ABSENT |
| 5 | Canonicalisation code registry | `chorais/scena/canonicalisation/passes/error_normalisation.py` | `SCENA_*` family (~90 codes), `EXPANSION_*`, `METADATA_*`, `SCENA_UNKNOWN_ERROR` | Severity `info\|warning\|error\|fatal` (maps `critical→fatal`); recoverability ABSENT |
| 6 | Typed runtime hierarchy | `chorais/runtime/errors.py` | `runtime.governance.blocked`, `runtime.provider.failed/.malformed_response/.token_limit_exceeded/.selection_failed/.fallback_failed`, `runtime.memory.*`, `runtime.tool.failed`, `runtime.scena.execution_failed`, `runtime.snapshot.*` | `error_code` + payload; severity/recoverability ABSENT on classes |
| 7 | MCP unified mapping | `chorais/runtime/mcp/unified_error_mapping.py` | Maps raw conditions → canonical `runtime.*` codes | Third severity model `info\|warning\|error\|critical`; **collapses timeout/connection/unreachable into a single `runtime.provider.unreachable`** |
| 8 | Chord IR validator | `chord/ir/validator.py` | `chorus.*`, `assembly.*`, `scena.*`, `value.*` dotted codes | Severity `error`; recoverability ABSENT |

Plus: the **canonical error record vocabulary emitted at runtime** (`chorais/runtime/runtime_classes.py` `canonical_error()`) — ~150 `runtime.*` codes across policy/governance-refusal (`runtime.policy.*`, 13 codes), governance envelope (9), binding/interpolation (20+), provider (6), memory (13), tool (20+), router/plan/stage (10+), WS6 collective authored-config validation (~30, incl. `runtime.stage.collective_decision_*`), determinism/drift (6), join/parallel coordinator (15), and replay/journal (`replay.journal.*` 20 codes, `replay.admissibility.*`, `replay.provenance_mismatch.*`, `E-REPLAY-VAL-*` enum).

### Required taxonomy fields — current state per canonical error

| Field | Current state |
|---|---|
| Code | Exists, but per-surface vocabularies (8+ families) |
| Origin | Implicit in the raising module; not carried uniformly |
| Classification | Present in surface #2 (8 classes) and surface #1 (families) — **disjoint vocabularies for the same conditions** |
| Severity | **Three vocabularies**: `error\|warning\|info` (ScenaError), `error\|warning\|info\|fatal` (canonicalisation + runtime records), `info\|warning\|error\|critical` (MCP) |
| Recoverability | Present ONLY in surface #1 (`classify_recoverability`) |
| Propagation | Present in surface #2 (`_ERROR_PROPAGATION_PRECEDENCE`) |
| Retry eligibility | Present in surfaces #2 (retry classes) and #6 (non-retryable governance errors in `scena_invocation.py`); **not unified** |
| Governance effect | Refusals are canonical error records with `runtime.policy.*` codes; not a separate taxonomy |
| Replay treatment | Present in replay surfaces (`ReplayFailureType`, `ReplayMismatchDomain`, `replay.journal.*`) |
| Handler eligibility | **ABSENT everywhere** — this is the WS-7 deliverable for WS-LE |
| Authority basis | Fragmented: ECOS-A WU-3D D2 (#1), ADR-0094 (transition kinds), X.5.0.6/X.5.3.4 (scena passes), X.9 (admission) |

### Identified conflicts / inconsistencies (AP05)

1. Two "authoritative" registries with **disjoint vocabularies** for the same domains (`error_registry.py` `E-*` vs `_ERROR_CLASSIFICATION_CATALOG` lower_snake); the same provider failure can be `runtime.provider.failed` (record), `provider_error` (class), `provider_timeout` (termination reason) or `runtime.provider.unreachable` (MCP mapping) depending on surface.
2. **Three severity vocabularies** (see table).
3. **Two different `CanonicalError` shapes**: `chorais/scena/canonical.py` `{severity, code, message, details}` vs `chorais/runtime/runtime_classes.py` `{severity, code, message, origin, metadata}`.
4. **Duplicate `GovernanceValidationError`** with different bases (`chorais/runtime/validation.py` vs `chorais/scena/execution_envelope.py`); three distinct ways to express governance blockage (`GovernanceBlockedError`, `runtime.policy.*` records, envelope `GovernanceValidationError`).
5. **Refusal encoded as bare `ValueError`** in places (delegated-provider CR-08 refusal; some journal validations) — unclassifiable by code.
6. `X5-*` vs `SCENA_*` **double coding** (per-pass alias tables map the same defect onto two identifiers).
7. Termination reason `provider_timeout` sits under `resource_exhaustion`, while `_infer_error_from_termination` defaults unmapped reasons to `scena_error` — a timeout termination does not propagate as a provider-error class.
8. MCP mapping collapses distinct conditions (timeout vs unreachable vs connection error).
9. Stale retired copies of previously-assimilated registries remain under `build/lib/` and `archive/retired/` (packaging hazard, noted).
10. **Dead code-path**: `DefaultTransitionRouter._is_error_transition` reads `getattr(transition, "on_error", False)` but `ExecutableTransition` has no `on_error` field (D05).

---

## WS7-AP-D04 — Error Classification and Propagation Assessment (AP07, AP08)

### Propagation architecture (existing)

- **Stage result model**: `StageResultStatus = Literal["success","error","handled_error"]` with `errors: list[CanonicalError]`; routing via `NextStepKind = Literal["next_stage","terminate_success","terminate_error"]` + `termination_reason`.
- **Termination-reason vocabulary** (`orchestration_surface.py`): success/`terminal_stage_reached`; error/`{context_error, memory_error, provider_error, retry_exhausted, scena_error, transition_error}`; governance_violation/`{authority_missing, capability_missing, provider_access_denied, no_valid_provider_path, registry_object_invalid, memory_context_governance_failure, metadata_override_denied, replay_override_denied, safety_violation}`; resource_exhaustion/`{cpu_budget_exceeded, logical_timeout_exceeded, max_transitions_exceeded, memory_quota_exceeded, provider_timeout}`; user_interrupt; system_shutdown. Router adds `policy_violation`, `unhandled_error`, `normal_no_transitions`.
- **Precedence**: `governance_violation > safety_violation > memory_context_error > system_error > retry_error > transition_error > provider_error > scena_error`; governance/safety/memory/system errors **must not schedule retries** and **never evaluate on_error transitions** (`transition_router.py` terminates with `policy_violation` before transitions are considered for `runtime.policy.*` codes).
- **Governance-refusal separation is real**: "a refusal can never become a successful default"; refusals propagate as canonical `runtime.policy.*` errors; X9.E001–E005 admission refusals; refused members make zero provider calls.

### Valid non-convergence vs execution failure (AP08) — distinction EXISTS and is explicit

- `WS6D_DECISION_STATUSES` (closed 8-status vocabulary): `DECIDED, NO_AGREEMENT, DEADLOCK, MODEL_CONFLICT, VETOED, ESCALATED, AUTHORITY_UNAVAILABLE, CEILING_EXCEEDED` (`stage_executor.py`, D0 vocabulary; A0 design package).
- Payload states: "NO_AGREEMENT, DEADLOCK and VETOED are **valid unresolved outcomes — never runtime failures** and never fabricated decisions"; `execution_status: "completed"` with `decision.reached: false`. `INVALID_CONFIGURATION` "remains a pre-dispatch failure, never an outcome."
- The commission's mandatory distinction table is **consistently satisfiable today** for the collective-decision scope. Residual gaps for consolidation: timeout/cancellation classes exist only in the `resource_exhaustion`/`user_interrupt` vocabularies (not as error records); replay mismatch is a separate domain (`ReplayMismatchDomain`), correctly not conflated with execution failure.

**Assessment:** the existing contracts preserve valid-unresolved-vs-failure separation, but the *classification metadata* needed for a WS-LE-handler-safe taxonomy (handler eligibility, unified severity, unified recoverability) does not exist. Consolidation is a genuine WS-7/WS-LE-gating work item, not a no-op.

---

## WS7-AP-D05 — ON_ERROR Transition-Contract Assessment (AP06)

**ON_ERROR is fully declared through the language stack and IS executed at runtime at the stage level.** Answers to the commission's twelve questions:

| Question | Determination | Evidence |
|---|---|---|
| Where declared | Grammar `chord/grammar/Chord.g4:590-593` (`scenaTransitionStmt: … \| ON_ERROR IDENTIFIER`), keyword at `:1239` | Verbatim |
| AST representation | `TransitionAST(kind='on_error', target_stage=…)` (`chord/parser/ast.py:1931-1935`) | Verbatim |
| IR representation | `TransitionIR.kind: Literal["goto","when","on_error"]` (`chord/ir/types.py:771-777`); `implicit_error_fallback` flag (`:829`); raising re-emits `on_error <target>` (`chord/ir/raising.py:564-565`) | Verbatim |
| Canonicalisation | Ratified kind→canonical-type map `"on_error": "error"` (ADR-0094 §4.1; `transition_normalisation.py:33-43`); `CanonicalTransition.type` vocabulary includes `"error"` | Verbatim |
| Which subsystem consumes it | `chorais/runtime/executable_plan.py:131-134` lowers type `error` → `PredicateIR(kind="error")`; **`chorais/runtime/transition_router.py` selects error transitions when `stage_result.status == "error"`** — deterministic (lowest `transition_id` on ties) | Verbatim |
| Does it currently execute | **YES** — stage-level error routing executes; no-transition case terminates `terminate_error`/`unhandled_error` | Verbatim |
| Which classifications can trigger it | Any stage `status=="error"` **except** `runtime.policy.*` (governance refusals terminate earlier with `policy_violation` and never evaluate transitions); governance/safety/memory/system classes skip on_error per the orchestration profile | Verbatim |
| Handler selection deterministic | **YES** — sorted by `transition_id`, first wins. NOTE: the canonicalisation surface treats *multiple* on_error transitions per stage as escalation (`multiple_match` → `transition_error`/`multiple_transitions_match`) while the runtime router silently takes the first — **an authored-surface/runtime divergence to reconcile in consolidation** | Verbatim |
| Handler scope | Target stage (normal stage execution); tool-stage config variant `handling.on_error ∈ {fail, continue, route_to_error_stage}` (`stage_executor.py:3101,3211-3231`) is a **separate config-key semantic** | Verbatim |
| Changes execution state | Only via normal target-stage execution; no retry primitive, no governance-decision alteration found | Verified |
| Can it retry an operation | **NO** — no retry primitive in the transition path | Verified |
| Can it alter governance decisions | **NO** — governance/safety errors bypass it entirely | Verified |
| How selection is recorded | Trace events `routing_start`/`routing_selected` with `route_kind: "error"` + `transition_id`; `predicate_kind` recorded in transition chain; profile records `on_error_evaluated`/`on_error_outcome ∈ {single_match, multiple_match, no_match, none}` | Verbatim |
| Replay reconstruction | Replay reads recorded decisions (`reconstructs_transition_decisions: true`, `no_transition_re_evaluation_beyond_trace: true`) — no re-evaluation | Verbatim |
| Supports future Chord `on error` syntax | The transition-kind machinery is the contract basis; **the graph-level route surface does not execute** (below); no handler grammar exists and none may be introduced by WS-7 without separate authority | Assessed |

**Two additional findings:**

1. **Dead branch**: `DefaultTransitionRouter._is_error_transition` reads `getattr(transition, "on_error", False)`, but `ExecutableTransition` has no such field — the effective runtime trigger is `predicate_ir.kind == "error"` only. Dormant, not harmful; must be reconciled in consolidation.
2. **Second, parallel ON_ERROR surface — graph-level `on_error { source -> target }` error routes** (`ErrorRouteIR`, `chord/ir/builder.py:2894-2931`, `chord/ir/validator.py` `assembly.graph.error_routes.*` codes, emitted by `chord/emitter/common.py:655-659`): **declared, validated, and emitted, but NO runtime consumer exists** (`error_routes` appears only in builder/normaliser/raising/validator). Declared-but-unimplemented at execution time. This is a material WS7-CAP03 finding.

---

## WS7-AP-D06 — Recovery, Retry and Governance Boundary (AP10)

### Retry — significant existing-capability finding

**Three distinct automatic retry mechanisms already exist in the runtime** (this contradicts any assumption that retry is greenfield):

| # | Mechanism | Location | Behaviour |
|---|---|---|---|
| 1 | Stage-level `max_retries` | `stage_executor.py` (default 0 via `StagePolicy`) | Re-attempt loop on `status=="error"` excluding `runtime.policy.*`; **bindings re-evaluated every attempt**; `error_handled` trace event carries `retry_attempt`/`max_retries`; no sleep |
| 2 | Provider invocation engine (scena path) | `scena_invocation.py` `ProviderInvocationEngine.invoke` | `max_attempts` 1..10; `ProviderRetryPolicy`; error classes `{rate_limit, timeout, invalid_request, backend_error, unknown}`; governance errors non-retryable and raised immediately; fallback-to-next-provider chain; attempts + computed backoff recorded as evidence (`retry_events`, `provider_provenance.retry_metadata`) |
| 3 | X.4.6.3 runtime | `execution/provider/retry_fallback_runtime.py` `execute_with_retry` | String-matched error classification; fallback with dedupe |

**Backoff is computed but NEVER slept** — no `time.sleep` exists in any live retry path (verified by repo-wide search); all automatic retries are immediate, and backoff values are evidence metadata only. Replay-side `RetrySchedule`/`BackoffSchedule`/`operational_sim.next_retry_delay_ms()` exist as simulation vocabulary only.

**Retry governance boundary today:** governance/policy errors are non-retryable everywhere (stage-level exclusion, invocation-engine immediate raise, orchestration-profile prohibition); idempotency is addressed implicitly by "bindings re-evaluate every attempt" + the exactly-once execution invariant (pause #7); no cross-attempt journal identity semantics exist beyond round-shifted invocation seeds (WS6-D deliberation). **No automatic retry is authorised by this commission — the finding is that retries already exist and their governance consolidation is a WS-7 design obligation, not a new capability.**

### Recovery

No recovery engine exists. Recovery-shaped machinery is limited to governance re-evaluation (`restart_from_stasis`, `evaluate_scena_lowering`) in the replay orchestrator — replay-time governance revalidation, not execution recovery. Recovery architecture is ratified (ADR-0162) but implementation-pending with destination Runtime Resilience (D08).

### Governance revalidation

Admission gate runs **per provider invocation and per collective round** (persona executor gate-first ordering; WS6-D deliberation re-dispatches all members through the gate every round); pre-dispatch cluster gates evaluate ceilings and authored configuration before fan-out. No admission caching found. `LIVE-G0` is a programme/Fugue-level concept, not a runtime identifier (NOT FOUND in code — correctly so).

---

## WS7-AP-D07 — Historical Replay Versus Recovery Assessment (AP09)

**Replay: IMPLEMENTED (strong), three modes, fail-explicit, zero new execution:**

1. **Journal-backed accepted-output replay** (`replay_harness.py`): carriage consumed only after governance revalidation (ADR-0113 C-4); `"provider_reinvocation": False`; refusal/isolation/integrity mismatches fail explicitly; absent records classified (no silent fallback) → `ReplayFailureType.JOURNAL_REUSE_FAILURE`.
2. **Collective-outcome replay** (accepted D6/D7 pathway): integrity digest/schema `ws6d-collective-outcome:1.0`; "NO provider or Registry rediscovery call is ever made (D6-10/D6-11)"; `"registry_rediscovery": False` evidence.
3. **Simulated-outcome replay / EMR reuse**: simulation vocabulary (`ProviderSimulationEvent` outcomes, restart events) exists within replay only.

**Replay performs no recovery-like new execution** — restart/lowering phases in the orchestrator are governance re-evaluation only.

**Boundary specification (for WS-7):** the replay/recovery boundary is already enforced in code (zero provider reinvocation, zero Registry rediscovery, zero CSP re-execution, recorded-decision reuse); recovery (per ADR-0162) would introduce NEW execution actions, governance reauthorisation, checkpoint selection and recovery lineage. The commission's §7 separation is architecturally satisfiable without weakening replay integrity. **Legacy collective-result replay remains unwired (RQ-5)** — the boundary assessment must not claim it.

---

## WS7-AP-D08 — Execution Checkpointing and Restart Feasibility (AP12, AP13)

| Item | Determination |
|---|---|
| In-memory accepted-output journal | IMPLEMENTED — S-1 tier; execution-private, thread-safe, three record classes (accepted outputs / collective results / collective outcomes); idempotent on duplicates; `JournalConflictError` on digest conflict; deep-copy isolation; explicit docstring: "**not a persistence backend (S-2 durable file-backed storage remains RESERVED, separately commissionable)** … no checkpoint facility, no recovery mechanism" |
| Journal identity / lifetime | Module-level registry keyed `(execution_id, id(owner))`; execution identity = `context.trace_id`; process lifetime until `release_execution` |
| Checkpoint / snapshot / resume | **ABSENT.** Corroborated by contract: `memory/boundary.py` "(ADR-0113, Principle 3): never private-state resume, never checkpoint". Runtime-debugger "checkpoints" are debug snapshots, not resume. `scena/persistence.py` persists scena artifacts/definitions, not execution state |
| Durable restart feasibility | Architecturally ratified (ADR-0162: stage-boundary checkpointing, execution-private durable Provider-Memory-backed persistence, ExecutionIdentity recovery lineage, dual-mechanism side-effect protection, concurrent recovery fail-closed, governance reauthorisation mandatory) — **ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING, NOT demonstrated** |
| **Durable-restart ownership (AP13)** | **DETERMINED BY RECORD: the ADOPTED Chorais Runtime Resilience successor tranche (R-24 / RC-WS3D-1 / ADR-0162 D-7), NOT WS-7.** The successor tranche is NOT opened; identifier, scope and schedule require separate Authority commissioning. WS6-C qualification Q1 ("durable restart NOT demonstrated — journal in-memory") stands. Standing pause #12 independently prohibits recovery-runtime implementation absent separate authorisation |

No durable-restart capability is claimed by this assessment.

---

## WS7-AP-D09 — Provider, Tool and Member Failure Handling (AP11)

- **Provider transport** (`chorais/providers/ollama_runtime_transport.py`): endpoint via `CHORAIS_OLLAMA_ENDPOINT` (fail-loud if unset); timeout default 600s / `OLLAMA_TIMEOUT_SECONDS`; malformed/non-JSON/non-mapping/provider-error bodies all typed with endpoint+model detail; network failures wrapped `TypedProviderError`.
- **Runtime layer** (`provider_runtime.py`): admission gate raise; "malformed" → `ProviderMalformedResponseRuntimeError`; token ceiling → `ProviderTokenLimitRuntimeError`; fallback chain with `attempted` dedupe; adapter catches all exceptions → `ProviderInvocationEnvelope(success=False, canonical_errors=…)`.
- **Model/empty-response refusal**: NOT FOUND as a named class — folded into malformed-response. Provider envelope error types `{rate_limit, timeout, invalid_request, backend_error, unknown}` + `ProviderBackoffStrategy {none, linear, exponential}` form a **separate provider-envelope taxonomy** not mapped into `runtime.provider.*` (D03 conflict #1 instance).
- **Member failure in collective execution**: IMPLEMENTED (strong) — dispatch classification `refused` vs `failed` (`refused_before_provider_execution: true`); "failed and refused members carry status and error evidence and can never enter the arbitration population"; arbitration evidence `members_considered / failed_members / refused_members / selected_participant`; journal records `governance_eligibility` + `collective_provenance`; WS6-D round records carry `member_statuses` per round. Refused members make zero provider calls.
- **Partial execution**: per-member/partial-collective evidence complete (failed/refused members publish empty output sequences, never fabricated documents; empty arbitration fails loudly `runtime.stage.cluster_arbitration_empty`); first-class partial object exists only for Level-I parallel joins (`timeout_partial` warning path with successful-subset completion, `timeout_freeze` with abandoned post-join evidence, `quorum_unattainable`, `all_participants_failed`, `required_participant_failed`). No general partial-execution state object exists.
- **Tool failures**: `runtime.tool.*` (20+ codes incl. `invocation_failed`, `malformed_provider_output`, `replay_metadata_missing`).

---

## WS7-AP-D10 — Complete FCQR Concern Reconciliation (AP15, AP16)

Full population reviewed across: `.fugue/future/fcqr/INDEX.md` (Streams A–H), `.fugue/future/fcqr/FCQR-CURRENT-STATE.md`, `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-01..R-30 — note: exists under `.fugue/state/…`, not `tests/results/…`; recorded as found), and the WS6 closure report §11 (WS6-CLOSE-D07). **No concern was closed, reassigned or merged.** Statuses verified unchanged: R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED (2026-12-17, WS6-C).

### Provisional allocation (classification only; requires Authority ratification — no destination-establishing act performed)

| Concern | Status | WS-7 relevance | Provisional classification |
|---|---|---|---|
| **R-29** RC-WS5C-STAGE-MODEL-PROVENANCE-01 | OPEN | The **only OPEN concern whose recorded destination names WS-7** ("proposed prospective destination WS-7 … reconsideration trigger: WS-7 commissioning") | **RECONCILE IN WS-7** (provenance surfaces are core WS-7 scope) |
| **R-24** / RC-WS3D-1 checkpointing/rehydration/recovery | OPEN, HIGH | Highest recovery-adjacent concern; ADR-0162 architecture ratified; destination: Runtime Resilience successor tranche (SHALL NOT be absorbed) | **DEFER TO SUCCESSOR** (Runtime Resilience) — WS-7 dependency only |
| **R-17** Level-S participant work | OPEN (split; persona component satisfied, Level-S tool-work outstanding) | Timeout/cancellation/refusal integrity evidence adjacent | **DEPENDENCY ONLY** (destination of record: "Future runtime/language assessment") |
| **R-27** RC-WS5A-TOOL-BINDING-01 | OPEN | Provider-binding family; bounds retry/recovery of bound provider paths | **DEPENDENCY ONLY** (frozen-contract governance owner confirmed) |
| R-28 cluster multiplicity | CLOSED (2026-12-17) | — | **ALREADY CLOSED** (preserve) |
| **R-30** RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 | OPEN | Provider identity representation; provenance/attribution adjacency | **DEPENDENCY ONLY** (destination not yet commissioned) |
| RC-P4-1 admission-refusal reason not carried into canonical Chord-visible error | OPEN | Error-surfacing fidelity — squarely in taxonomy-consolidation scope | **RECONCILE IN WS-7** (provisional) |
| RC-WS4-5 concurrent-replay golden digests | OPEN | Replay-evidence preservation population | **RECONCILE IN WS-7** (provisional) |
| RC-WS3C-3 legacy test drift (39+1) | OPEN | Tool-execution-failure and registry populations touch error surfaces | **DEFER TO SUCCESSOR** (per-failure triage matrix; WS-2/RC-I11-1/RC-P4-1 linkage) |
| RC-SUTARTI-1 exit-code correctness for error/refusal/output-failure | OPEN | Explicit failure behaviour | **DEFER TO SUCCESSOR** (Sutarti CLI successor) |
| DA-FC-14 `_error_payload` recursion defect | OPEN — "never trigger; never fix without authority" | Live error-path defect | **RETAIN OPEN** (separate authority disposition) |
| FCQR-8-01 replay nil-resolver assurance; FCQR-8-05 refusal-path exercise; FCQR-9-04 replay digest inventory | OPEN | Replay/refusal assurance family | **RECONCILE IN WS-7** (provisional) |
| MVP-GOV1-01 (R-15) binding-level governance | OPEN | Governance/provenance family within WS-7 title scope | **DEPENDENCY ONLY** (closes only on accepted GOV1 evidence) |
| RC-I11-1 plugin identity collision; RC-WS4-1 deterministic qualifiers; RC-WS4-4 concurrency entry-point parity; RC-WS4-6 Level-S timeout closure; RC-FCP-1 (R-19) split; RC-WS3C-2 quoted filters; R-25 CLI alignment; R-26 CLI help-text; R-01/R-02 → ECOS-J; Stream A–F/H population | various | Tangential or successor-owned | **RETAIN OPEN / DEFER** per existing ownership |

**Recorded observations (reported as found):** (1) Stream G row-number references for R-28/R-29/R-30 ("rows 16/17/18") do not reconcile with the observed 19-row Stream G table — internal numbering inconsistency in the records; (2) FCQR-8/9 forwardings are not reflected in the point-in-time `FCQR-CURRENT-STATE.md` briefing body. Neither was mutated by this assessment.

---

## WS7-AP-D11 — Thirteen-Pause Inventory and Exception Schedule (AP17, AP18)

Canonical source: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md`; post-closure reconciliation: WS6-CLOSE-D08; exceptions record: `.fugue/state/CHORAIS-MVP-ER/WS6D-PAUSE-EXCEPTIONS-AND-OR10-ACTIVATION-RECORD-01.md`. **No pause is lifted or excepted by this assessment.** WS6-D pause #1/#5 exceptions EXPIRED at WS6-D closure; underlying pauses IN FORCE; pause #2 bounded; O-R10 COMPLETED for its authorised purpose.

| # | Pause | Status | WS-7 relevance | Exception candidate for future WS-7 implementation |
|---|---|---|---|---|
| 1 | ADR-RX-01 implementation pause | IN FORCE | Cluster-cognition-family implementation prohibited (expired WS6-D exception conferred nothing) | No |
| 2 | Cluster execution/activation/unfencing authority ungranted | IN FORCE | Bounds any collective-recovery narrative; only the canonical WS6-A/B/C pathway continues | Only if WS-7 touches cluster execution beyond canonical pathway |
| 3 | XM8 freeze discipline | IN FORCE | Any error-surface code change on pinned files requires authority-owned re-freeze | Re-freeze act per any implementation cycle (separate authority) |
| 4 | HITL-3 five-fixture sentinel | IN FORCE | Parser/error-path work breaking sentinels requires authority disposition | No (sentinel break = stop signal, not an exception) |
| 5 | O-R10 consensus-before-arbitration | IN FORCE | Ordering gate satisfied ≠ activation authority | No |
| 6 | Certified-surface authority requirement (provider-path/transport) | IN FORCE | **Provider retry/rebind/transport work is gated on a certified-surface authority event** | **YES — certified-surface event required if WS-7 touches provider paths** |
| 7 | Deterministic-path byte-identity expectation | IN FORCE | Any WS-7 replay/recovery evidence must preserve byte-identity; exactly-once execution invariant | No (binding discipline) |
| 8 | Federated six-peer-root shape and frozen API | IN FORCE | Distributed/cluster error-recovery touching the federated surface requires authority | Only if distributed scope is commissioned |
| 9 | Protected-area rules (`docs/adr/` etc.) | IN FORCE | WS-7 architecture decisions require approval-gated ADR writes | Approval-gated writes per §9 rules |
| 10 | SD-1 / P-CON-05 PostgreSQL restart-chain directive | IN FORCE | **Binds any durable-persistence/store-semantics work** (the discipline under which Q1 stands) | Not an exception — a mandatory chain |
| 11 | TA-01 D-7 sharding/relationships pause | IN FORCE | **"Governance Runtime" is explicitly in the exclusion set** — a scoping constraint on WS-7's own title surfaces | Only if governance-runtime surfaces are separately authorised |
| 12 | **ADR-0137 snapshot/preservation pause** | IN FORCE | **The most WS-7-relevant pause: "Recovery-runtime implementation prohibited"; Runtime Resilience successor posture preserved; ADR-0162 architecture-only** | **YES — any recovery/restart/snapshot runtime work in WS-7 would require a separate pause exception, AND re-adjudication of R-24 ownership (D01 conflict #2)** |
| 13 | IA-01 optimistic-concurrency deferral | IN FORCE | Concurrent recovery already excluded from ADR-0162 minimum viability (D-5 fail-closed) | No |

**Exception-candidate conclusion (AP18):** for the *taxonomy/ON_ERROR/evidence* scope that is genuinely WS-7's original+handover obligation — **no pause exceptions are required**. For resilience/recovery implementation — pause #12 plus the R-24 destination make WS-7 the wrong vehicle absent explicit Authority re-adjudication. Pause #6 would apply to any provider-path implementation.

---

## WS7-AP-D12 — Certified-Surface and XM8 Impact Schedule (AP19)

Starting XM8: `43060214…` / 405 / LOCKED — **unchanged; no manifest modification authorised or performed.** Current SHA-256s independently computed at assessment time; all candidates assessed for XM8 membership.

### Proposed future implementation surfaces (for the taxonomy/ON_ERROR scope — schedule only, no change authorised)

| Path | Current SHA-256 | XM8 member | Frozen-contract status | Proposed future modification | Authority basis | Standing-pause dependency | Test requirement | Alternative avoiding change |
|---|---|---|---|---|---|---|---|---|
| `chorais/runtime/error_registry.py` | `184b2c08…c66cb` | **absent** | Unpinned | Consolidation target (unified handler-eligibility/recoverability mapping) | WS-7 implementation commission | Pause #3 (re-freeze if admitted later) | Error-registry unit suite | None — this is the consolidation locus |
| `chorais/runtime/orchestration_surface.py` | `7668a10a…c6b6b` | **absent** | Unpinned | Catalog vocabulary reconciliation | WS-7 implementation commission | Pause #3 (as above) | Orchestration-profile tests | Keep dual vocabulary (rejected for WS-LE gate) |
| `chorais/runtime/stage_executor.py` | `a283bce4…fb57d65` | **member** | XM8-pinned (post-refreeze) | Possible refusal-code surfacing (RC-P4-1) | WS-7 implementation commission + XM8 re-pin | Pause #3 | Full WS6/WS5A targeted suites | Defer RC-P4-1 out of first WS-7 cycle |
| `chorais/runtime/transition_router.py` | `dbb6bda9…03dcdc` | **member** | XM8-pinned | Dead `on_error` branch reconciliation only | WS-7 implementation commission + XM8 re-pin | Pause #3 | Router unit tests | Leave dormant (accepted; document) |
| `chorais/runtime/errors.py` | `d5889436…f64c9c` | **member** | XM8-pinned | Possible new typed error classes | WS-7 commission + re-pin | Pause #3 | Runtime error tests | Extend registry only |
| `chorais/runtime/runtime_classes.py` | `a18713de…2f2ec63` | **member** | XM8-pinned | Canonical-error record shape unification (D03 conflict #3) | WS-7 commission + re-pin | Pause #3 | Canonical record tests | Dual-shape tolerance (rejected) |
| `chorais/scena/errors.py` / `chorais/scena/canonical.py` / `error_normalisation.py` / `stage_validation.py` | see members table | **members** | XM8-pinned | X5↔SCENA double-coding reconciliation; severity unification | WS-7 commission + re-pins | Pause #3 | Scena validation suites | Keep alias tables (rejected for WS-LE gate) |
| `chord/errors.py`, `chord/parser/ast.py`, `chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/validator.py`, `chord/emitter/common.py` | see members table | **members** | XM8-pinned | **NO change required for taxonomy consolidation**; graph-level `ErrorRouteIR` consumer decision is separate | WS-7 commission + re-pins if touched | Pause #3; pause #4 sentinel for grammar-adjacent work | Parser/IR suites | Unchanged |
| `chord/grammar/Chord.g4` | `f18faff6…e42e39` | **absent** | Grammar source (generated parser members ARE pinned: `chord/parser/generated/ChordLexer/Parser/Visitor.py`) | **NO CHANGE AUTHORISED** — WS-7 SHALL NOT introduce handler grammar; WS-LE owns `on error` syntax | WS-LE commission only | Pause #3/#4 | Generated-parser suites | Not applicable |
| `chorais/runtime/replay_contract.py` / `replay_harness.py` / `accepted_output_journal.py` | `7dfacc7d…` / `20583ffe…` / `0269b66b…` | **members** | XM8-pinned + M7-pinned | **NO change in taxonomy scope**; replay/recovery separation already enforced | n/a | Pause #3, #12 | Replay/EMR suites | Unchanged |
| `chorais/providers/ollama_runtime_transport.py`, `ollama_llm.py`, `models.py` | `e371319e…` / `2b0b0e3f…` / `b98a6e37…` | transport+llm **absent**; models **member** | Provider-path surfaces | Provider-envelope taxonomy mapping | WS-7 commission + certified-surface event | **Pause #6** | Provider suites | Defer provider-envelope mapping to later cycle |
| `chorais/runtime/mcp/unified_error_mapping.py`, `parallel_coordinator.py`, `scena_invocation.py`, `state_transition.py`, `validation.py`, `delegated_provider.py` | see table | **absent** | Unpinned | Vocabulary collapse fixes (MCP); refusal-as-ValueError elimination | WS-7 commission | Pause #3 | MCP + coordinator suites | Tolerance with documented mapping |

**Membership observation:** the six D6-admitted members (expression_evaluator, uses_resolution, candidate_selection, cce_adapter, accepted_output_journal, institutional_provenance) plus the core runtime/scena/IR/chord surfaces are pinned; the principal *error-taxonomy* surfaces (`error_registry.py`, `orchestration_surface.py`) are currently UNPINNED — future XM8 membership candidates after any WS-7 implementation cycle (separate authority required; this assessment makes no membership recommendation beyond recording the candidates).

---

## WS7-AP-D13 — WS-LE Error-Handling Prerequisite Contract (AP20)

Handover package for unified WS-LE (`on error` handler construct), delivered without implementing grammar:

**A. Canonical error taxonomy (WS-LE must be able to identify matchable errors):**
- Today: 8+ disjoint taxonomies; three severity vocabularies; recoverability only in `error_registry.py`; propagation precedence defined; **handler eligibility exists nowhere**.
- WS-7 prerequisite deliverable: a single consolidated classification in which every matchable error carries: unified code, unified severity, recoverability class (`FAIL_STOP / RETRYABLE_DETERMINISTIC / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED` exist as the seed vocabulary), governance-refusal mark, integrity-failure mark, replay-treatment mark, and **explicit handler eligibility** (which codes an `on error` handler may match). Governance/safety refusals must remain handler-ineligible (existing router precedence), and valid unresolved collective outcomes (`NO_AGREEMENT`/`DEADLOCK`/`MODEL_CONFLICT`/`VETOED`/`ESCALATED`/`AUTHORITY_UNAVAILABLE`/`CEILING_EXCEEDED`) must remain **decision values, never matchable error codes** — "a valid unresolved decision SHALL NOT trigger an error handler merely because no collective decision was reached."

**B. ON_ERROR transition contract (documented, this report D05):** declared through grammar→AST→IR→canonicalisation→runtime; consumed by the transition router on stage `status=="error"`; deterministic selection (lowest `transition_id`, with an authored-surface divergence to reconcile: canonicalisation escalates multiple on_error transitions, the runtime silently takes the first); governance/safety/memory/system classes bypass it; no retry primitive; no governance-decision alteration; recorded in trace (`routing_selected`, `route_kind: "error"`, `transition_id`, `on_error_outcome`); replay reconstructs from recorded decisions without re-evaluation. **Known gaps WS-7 must close before WS-LE:** dead `on_error` attribute branch; graph-level `ErrorRouteIR` declared-but-unconsumed; tool-stage `handling.on_error` config-key semantics vs transition-kind semantics distinction; handler scope/state semantics for future handler stages.

**C. Recovery boundaries (for WS-LE handler design):** permitted — continue to a handler stage on eligible error classes; prohibited — retry primitives, governance-decision alteration, governance-refusal interception; retryable — nothing at handler level (retry is a governed runtime operation, consolidated separately); terminal — governance/safety violations, integrity failures; governance-dependent — admission-gated target-stage execution; **reserved for Runtime Resilience** — checkpoint/restart/rehydration/recovery lineage (R-24/ADR-0162), not WS-LE and not WS-7.

**D. Language integration constraints (for future `on error ...`):** grammar extension is WS-LE-owned (`Chord.g4` currently unpinned but generated parser surfaces are XM8-pinned — grammar change triggers parser regeneration + re-freeze authority); the canonicalisation ratified kind→type map (ADR-0094) is the insertion point; handler selection must remain deterministic and trace-recorded; replay must reconstruct handler transitions from recorded decisions; the transition-kind vocabulary `Literal["goto","when","on_error"]` + `CanonicalTransition.type "error"` is the contract surface WS-LE grammar must lower into without new runtime error classifications.

---

## WS7-AP-D14 — Proposed WS-7 Milestone Runbook (AP21)

Assessment of the provisional W7-0..W7-7 structure:

| Milestone | Assessment | Disposition |
|---|---|---|
| W7-0 Scope, taxonomy and architectural decisions | REQUIRED FIRST — the D01 scope conflict (original identity vs resilience framing) must be adjudicated here | **IN WS-7** (Authority decision gate) |
| W7-1 Canonical error classifications | The genuine WS-7 core obligation (WS6-CLOSE-D11 item 4; WS-LE gate) | **IN WS-7** |
| W7-2 Error propagation and ON_ERROR transitions | Genuine WS-7 core (WS6-CLOSE-D11 item 5): consolidate propagation precedence, reconcile dual-coded conditions, close D05 gaps | **IN WS-7** |
| W7-3 Governed recovery and retry | Retry-governance consolidation is a WS-7 design item (mechanisms exist); **recovery-engine implementation is NOT WS-7** (R-24 → Runtime Resilience; pause #12) | **SPLIT: retry-governance design IN WS-7; recovery implementation DEFER TO SUCCESSOR** |
| W7-4 Execution checkpointing and restart boundaries | Architecture already ratified in ADR-0162; implementation reserved | **DEFER TO SUCCESSOR** (Runtime Resilience tranche) |
| W7-5 Recovery provenance and replay separation | Replay separation EXISTS and is enforced; recovery provenance design rides ADR-0162 | **SPLIT: replay/evidence provenance IN WS-7; recovery provenance DEFER** |
| W7-6 Integration and negative-path conformance | Required for the taxonomy/ON_ERROR scope | **IN WS-7** |
| W7-7 Live acceptance, final regression and preservation | Follows the established D-milestone pattern (LIVE-G0, full suite once, XM8 reconciliation) | **IN WS-7** (final milestone, per programme convention) |

Proposed re-scoped WS-7 runbook (for Authority ratification): W7-0 scope adjudication → W7-1 taxonomy consolidation → W7-2 propagation + ON_ERROR contract closure → W7-3 retry-governance consolidation + recovery-boundary documentation → W7-4 recovery provenance design handover to Runtime Resilience → W7-5 negative-path conformance → W6-final live acceptance/regression/preservation. **This runbook is a proposal only; nothing is opened.**

---

## WS7-AP-D15 — Deterministic, Negative-Path and Live Acceptance Plan (AP22)

For the re-scoped WS-7 (taxonomy/ON_ERROR/retry-governance/evidence):

1. **Deterministic**: taxonomy-conformance tests (every emitted `runtime.*` code classifies; every `E-*` family resolves; severity mapping total); transition-router determinism (multiple-on_error divergence reconciled); replay zero-side-effect regression (existing 3-mode harness).
2. **Negative-path**: governance refusals remain handler-ineligible and non-retryable; valid unresolved outcomes never classify as errors; tampered/mismatched journal records still fail closed; refusal-as-ValueError sites eliminated or explicitly classified.
3. **Live** (only if the commission for WS-7 includes live evidence, per programme convention): LIVE-G0 15/15 before every batch; provider failure-path live scenarios (timeout, malformed output) demonstrating recorded failure evidence and typed propagation under `gemma4:12b`; invocation ceilings as in D7.
4. **Regression population** (mirrors WS6-D D7 targeted integration plus error-surface suites): error registry, orchestration profile, transition router, scena validation, parser/IR, EMR journal/replay-reuse, XM8 lockdown, M7 exempt-surface, XM7 golden, chord sanity; full unit suite run once at WS-7 completion; XM8 reconciliation and preservation proposal per established pattern.

---

## WS7-AP-D16 — Residual Risks and Authority Decision Register (D17 input)

| # | Decision required | Basis |
|---|---|---|
| AD-1 | **Ratify WS-7 scope**: original identity (Governance, Provenance and Execution Evidence + WS6 handover items) vs the commission's §3 resilience schedule. Any expansion beyond the original+handover scope is an Authority expansion act | §2.1 binding rule; D01 conflicts |
| AD-2 | **Recovery/restart ownership**: confirm R-24/ADR-0162 remains with the (unopened) Runtime Resilience successor tranche and is NOT absorbed into WS-7; confirm pause #12 posture | R-24, ADR-0162 D-7, pause #12 |
| AD-3 | **Registry re-resolution/rebinding ownership** (WS7-CAP14): undetermined in any instrument; WS6D-D0 AD-9 associates rebinding with Runtime Resilience territory; live mid-execution rebind ABSENT in code | D06/D08 evidence |
| AD-4 | **Retry-governance reconciliation**: three automatic retry mechanisms already exist (immediate, backoff-as-evidence-only); ADR-0162 D-4/D-5 and commission §7.3 prohibit *new* automatic retry authorisation — decide the consolidation target for existing mechanisms | D06 |
| AD-5 | **Certified-surface permissions** for the taxonomy surfaces (§D12 table), including XM8 admission candidates post-implementation and the certified-surface event for any provider-path work | Pause #3, #6 |
| AD-6 | **ON_ERROR gap dispositions**: dead attribute branch removal vs documentation; graph-level `ErrorRouteIR` implement/consume or formally retire; dual-coding (X5↔SCENA) reconciliation approach | D05, D03 |
| AD-7 | **Concern-destination acts** (separate authority, per the destination-establishing-act rule) for R-29 → WS-7 and any RECONCILE-IN-WS-7 classifications above | D10 |

**Residual risks:** (1) 8-taxonomy fragmentation means consolidation touches many pinned surfaces — XM8 re-freeze burden is real; (2) `build/lib/` stale retired-registry copies pose a packaging re-import hazard (recorded; not touched); (3) Stream G row-numbering inconsistency in FCQR records (reported, untouched); (4) the tranche-proposal provenance limitation means original WS-7 scope is reconstructed from secondary instruments (declared).

---

## WS7-AP-D17 — Final WS-7 Readiness Recommendation

### Readiness classification: **PASS WITH CONDITIONS**

The scope is feasible, the evidence base is complete, and no stop condition was triggered — but specific Authority decisions are required before implementation-entry approval (AD-1..AD-7 above), and the original-scope conflict must be adjudicated rather than silently absorbed.

### Separate readiness statements (distinct permissions)

| Permission | Status |
|---|---|
| Detailed scoped design | **READY** — sufficient evidence exists to draft the WS-7 scoped design (taxonomy consolidation design, ON_ERROR contract closure, retry-governance design) once AD-1 fixes scope |
| Implementation commission preparation | **READY AFTER CONDITIONS** — prepare once AD-1..AD-7 are determined; certified-surface schedule (D12) and pause analysis (D11) are the inputs |
| Behavioural implementation | **NOT READY / NOT AUTHORISED** — requires a separate WS-7 implementation commission; no behavioural change is authorised by this assessment |

---

## WS7-AP01..AP24 Gate Matrix

| Gate | Required evidence | Result | Basis |
|---|---|---|---|
| AP01 | Original WS-7 scope identified | **PASS** | D01 — original identity + six distinguishable populations + five reported conflicts |
| AP02 | WS-6 closure reconciled | **PASS** | D02 — closure posture verified; handover items 1–7 reconciled |
| AP03 | HEAD and XM8 baseline verified | **PASS** | Opening verification — HEAD `2d243862d908…`, XM8 `43060214…`/405/LOCKED, zero unexplained drift |
| AP04 | Existing error taxonomy inventoried | **PASS** | D03 — 8+ taxonomies with per-surface field table |
| AP05 | Error-code conflicts identified | **PASS** | D03 — ten conflicts/inconsistencies enumerated |
| AP06 | ON_ERROR transition contract assessed | **PASS** | D05 — twelve-question determination + two gap findings |
| AP07 | Error propagation boundaries assessed | **PASS** | D04 — precedence, termination vocabulary, refusal separation |
| AP08 | Valid non-convergence distinguished from failure | **PASS** | D04 — explicit code-level distinction verified (`WS6D_DECISION_STATUSES`; "never runtime failures") |
| AP09 | Recovery versus replay boundary specified | **PASS** | D07 — three replay modes zero-side-effect; boundary architecturally enforced |
| AP10 | Retry governance and idempotency assessed | **PASS** | D06 — three existing automatic mechanisms documented; governance exclusions verified; backoff-never-slept verified |
| AP11 | Provider/tool failure handling assessed | **PASS** | D09 — typed fail-loud handling; envelope-taxonomy gap recorded |
| AP12 | Checkpoint and restart feasibility assessed | **PASS** | D08 — S-1 in-memory only; S-2 reserved; resume absent by contract |
| AP13 | Durable restart ownership determined | **PASS** | D08 — Runtime Resilience successor tranche per R-24/ADR-0162 D-7 (record-determined, reported not invented) |
| AP14 | Registry re-resolution/rebinding ownership determined | **PASS** (documented limitation) | D01 conflict #4 — ownership UNDETERMINED in instruments; live rebind ABSENT; recorded as Authority decision AD-3. A gate may PASS by establishing a documented limitation per §14 |
| AP15 | Full FCQR population reviewed | **PASS** | D10 — Streams A–H + MVP register R-01..R-30 reviewed; statuses verified unchanged |
| AP16 | Relevant concerns allocated provisionally | **PASS** | D10 — provisional classifications only; no concern mutated; destination acts reserved |
| AP17 | All thirteen standing pauses reviewed | **PASS** | D11 — per-pause table with governing wording, status, relevance |
| AP18 | Temporary exception candidates identified | **PASS** | D11 — none required for the genuine WS-7 scope; pause #12/#6 candidates recorded for future decisions only |
| AP19 | Certified-surface schedule prepared | **PASS** | D12 — per-surface SHA-256, membership, frozen status, modification, authority basis, alternatives |
| AP20 | WS-LE prerequisites specified | **PASS** | D13 — four-part prerequisite contract delivered |
| AP21 | Milestone runbook proposed | **PASS** | D14 — W7-0..W7-7 assessed and re-scoped; proposal only |
| AP22 | Acceptance and regression strategy prepared | **PASS** | D15 |
| AP23 | No behavioural implementation undertaken | **PASS** | Records-only commits; zero product/manifest/grammar/registry delta; no FCQR or pause mutation |
| AP24 | Final readiness recommendation returned | **PASS** | D17 — PASS WITH CONDITIONS |

**WS7-AP01..AP24: 24/24 PASS.**

## WS7-CAP01..CAP16 Classification

| ID | Candidate capability | Classification | Basis |
|---|---|---|---|
| CAP01 | Canonical error taxonomy | **PARTIALLY IMPLEMENTED** (8+ taxonomies; consolidation DESIGN REQUIRED) | D03 |
| CAP02 | Error propagation | **PARTIALLY IMPLEMENTED** (precedence + termination vocabulary exist; vocabularies inconsistent) | D04 |
| CAP03 | ON_ERROR transition contract | **PARTIALLY IMPLEMENTED** (stage-level executed; graph-level ErrorRouteIR declared-but-unconsumed; dead branch) | D05 |
| CAP04 | Governed recovery | **SEPARATE AUTHORITY REQUIRED** (recovery engine = Runtime Resilience/R-24; admission/refusal governance reusable) | D06/D08 |
| CAP05 | Retry policy | **PARTIALLY IMPLEMENTED** (three automatic mechanisms exist, governance-excluded for policy errors; consolidation DESIGN REQUIRED; no new automatic retry authorised) | D06 |
| CAP06 | Execution checkpointing | **SEPARATE AUTHORITY REQUIRED** (ADR-0162 ratified architecture-only; pause #12) | D08 |
| CAP07 | Stage restart | **SEPARATE AUTHORITY REQUIRED** (same basis; resume absent by contract) | D08 |
| CAP08 | Replay/recovery separation | **IMPLEMENTED AND REUSABLE** (three replay modes, fail-explicit, zero provider/Registry/CSP re-execution) | D07 |
| CAP09 | Provider failure handling | **IMPLEMENTED AND REUSABLE** (typed fail-loud; envelope-taxonomy mapping gap recorded) | D09 |
| CAP10 | Member failure handling | **IMPLEMENTED AND REUSABLE** (refused/failed classification + full evidence trail) | D09 |
| CAP11 | Partial execution | **PARTIALLY IMPLEMENTED** (per-member evidence complete; first-class partial only for Level-I joins) | D09 |
| CAP12 | Recovery provenance | **DESIGN REQUIRED** (retry/attempt evidence exists: `retry_events`, `provider_provenance.retry_metadata`; recovery lineage absent) | D06/D08 |
| CAP13 | Durable restart | **SEPARATE AUTHORITY REQUIRED** (Runtime Resilience successor tranche; NOT demonstrated) | D08 |
| CAP14 | Re-resolution and rebinding | **SEPARATE AUTHORITY REQUIRED** (absent in code; ownership undetermined — AD-3) | D01/D06 |
| CAP15 | WS-LE error-handler prerequisites | **DESIGN REQUIRED** (contract delivered in D13) | D13 |
| CAP16 | Recovery conformance | **DESIGN REQUIRED** (negative-path plan D15; recovery implementation deferred) | D15 |

## Commission §18 Stop-Condition Check

All ten stop conditions evaluated: none triggered. In particular — the WS-6 closure baseline verified exactly; the original WS-7 scope reconciled (with conflicts *reported*, per the §2.1 binding rule, not resolved); the error taxonomy is fragmented but not contradictory (conflicts inventoried); ON_ERROR does not conflict with governance (governance classes bypass it by design); recovery would require unapproved provider/Registry actions only if implemented, which it was not; replay integrity untouched; no standing pause prohibited this read-only assessment; no excluded certified surface modified; no XM8 discrepancy; no historical rewriting.

## Recording and Return (§19)

- Commission recorded verbatim: `AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01.md` (commit `51adfbe4`).
- This report is the consolidated evidence package (WS7-AP-D01..D17).
- Session log and Working State updated additively (separate commit).
- XM8 manifest unchanged: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / X.M.8 / LOCKED — recomputed after recording.
- WS-6 closure preserved. WS-7 NOT OPENED. WS-LE unified, post-WS-7, unopened. All thirteen standing pauses retained. FCQR statuses unchanged. No remote push.
- **STOPPED before WS-7 scope ratification, design commission and any implementation** — awaiting Authority disposition of AD-1..AD-7.

---

**Assessment verdict (§16): PASS WITH CONDITIONS.**
Readiness for detailed scoped design: READY (post AD-1).
Readiness for implementation commission preparation: READY AFTER CONDITIONS (AD-1..AD-7).
Readiness for behavioural implementation: NOT AUTHORISED — separate commission required.

**End of WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-ASSESSMENT-REPORT-01.**
