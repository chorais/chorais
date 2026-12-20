# WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01

**Instrument executed:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Milestone:** Pre-Implementation Evidence (State B readiness), FM-M7 Fugue-Fast, evidence-only
**Report date:** 2026-12-20

---

## 1. Starting Baseline and Method

### 1.1 Baseline verification

| Item | Value | Status |
|---|---|---|
| Instrument commit (PIE01) | `3aaf02ba` | Recorded verbatim, +886/−0 |
| Entry HEAD before instrument | `7c34583b` | Attributed |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | Verified |
| XM8 SHA-256 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | Byte-match |
| XM8 membership | 405 files | Verified |
| Locked surfaces | 8 (M7 version-keyed pin layer) | All 8 byte-match |
| Status | `X.M.8`, `locked` | Verified |
| Unexplained drift | Zero | All 405 member digests programmatically verified |
| Working tree at report time | Only `.fugue/work/` scratch untracked | No product delta |

### 1.2 Method

One bounded evidence-only cycle. Five parallel read-only investigations were executed against HEAD `3aaf02ba`:

- **A — Canonical error model** (D02, D03, D04, D08; PIE07–12)
- **B — ON_ERROR architecture** (D05, D06; PIE13–18)
- **C — Governance and retry** (D07, D08; PIE19–22; instrument §5.1, §5.3–5.6)
- **D — Provenance and replay** (D09, D10, D11; PIE23–28; instrument §5.7–5.9)
- **E — Surfaces, runbook, pauses, FCQR** (D12–D16; PIE02–06, PIE29–31; instrument §5.10)

All investigation was read-only. All certified-surface digests in this report were **recomputed independently at report time** and byte-match the investigation values. No source file, manifest, FCQR register, pause record, or historical evidence was modified. This report is additive evidence only.

---

## 2. Corrections to D0 — Additive Register

The following corrections supersede the corresponding D0 statements **by citation, never historical edit**. The accepted D0 report remains authoritative evidence; this register records the corrected facts.

| # | D0 statement | Corrected fact |
|---|---|---|
| C-PIE-1 | Three `GovernanceValidationError` classes | **FOUR** exist: `chord/ir/effective_builder.py:292`; `chorais/scena/execution_envelope.py:68` (raised :2027); `chorais/runtime/validation.py:338` (canonical code `governance_validation_error`, :346); `chorais/execution/runtime_evaluator_invocation.py:127` (raised :1494-1567). Only the `validation.py` class carries a canonical code. |
| C-PIE-2 | "No alias tables exist" for X5 | Alias maps **do exist at validation-pass level**: `chorais/scena/validation/passes/metadata_validation.py:36-40`, `stage_validation.py:49-53`, `transition_validation.py:52-54`, `overlay_expansion_prevalidation.py:44`. The D0 statement holds only at canonicalisation level. |
| C-PIE-3 | Dormant branch at `executable_plan.py:262` | Citation drift. `executable_plan.py:262` is an unknown-target raise; zero `on_error` hits in that file. Dormant `getattr(transition, "on_error", False)` sites: **`chorais/runtime/transition_router.py:407-411`** (`_is_error_transition`) and **`chord/bootstrap/run_chord.py:321-324`**. |
| C-PIE-4 | R-27 surfaces under `chorais/providers/` | Actual paths: `chorais/runtime/provider_backed_tools.py` (`5560802a…`) and `chorais/runtime/provider_binding_v1.py` (`f5f49b3a…`). |
| C-PIE-5 | D0 §14 grouped `build/lib/chorais/runtime/errors.py` with retired vocabularies | It is **byte-identical** to the current XM8 member (import-shadowing hazard, not a retired copy). Genuinely stale: `build/lib/chorais/scena/canonical.py` (270 diff-lines vs current `e1c3bce6…`), `build/lib/chorais/runtime/errors_v2.py`, `build/lib/chord/pipeline_v2/errors.py` (diverges from `archive/retired` copy by 28 lines), and the `archive/retired/…` set. No copy of `error_registry.py` or `orchestration_surface.py` exists under `build/lib` or `archive`. |
| C-PIE-6 | Stream G FCQR row numbering | Confirmed erratum only: `FCQR-CURRENT-STATE.md:544,550,602,634,648` vs `INDEX.md:148-151` (rows off by one). Not corrected — erratum recorded; no FCQR mutation undertaken. |

D0 correction C-ERR (from D0 cycle, restated for completeness): six severity vocabularies exist, not three.

---

## 3. WS7-PIE-D01: Baseline and Authority Ratification Record

- Instrument recorded verbatim at commit `3aaf02ba` (PIE01).
- WS-6 closure attestation and XM8 preservation baseline verified: manifest SHA-256 `43060214…`, 405 members, 8 locked surfaces byte-matching, status `X.M.8` / `locked`, zero drift (§1.1).
- Original WS-7 scope verified binding per instrument §3: Governance, Provenance and Execution Evidence; durable restart, checkpoint recovery, mesh recovery, Registry rediscovery, execution rebinding, recovery schedulers, general retry machinery, distributed recovery, and Chord `on error` syntax all excluded.
- AD-1..AD-14 ratified as recorded in the instrument; each determination is carried into D02–D16 below with its implementation gate.
- Working tree attributed: no product delta since `3aaf02ba`; all subsequent commits in this cycle are records-only.

## 4. WS7-PIE-D02: Consolidated Canonical Error-Code Inventory

### 4.1 Runtime `runtime.*` vocabulary (AD-1 execution-time authority)

Constructor `canonical_error()` at `chorais/runtime/runtime_classes.py:800-812`; typed exceptions at `chorais/runtime/errors.py:91-285` (18 classes) plus provider subclasses :389-491 (5); coercion `coerce_typed_runtime_error` :288; `typed_error_payload` :306.

Approximately **151 unique codes** across families: stage 42, tool 22, join 15, policy 13, memory 13, governance 10, provider 7, determinism 5, binding 5, router 4, snapshot 3, schema 3, scena 2, plan 2, execution 2, and one each for admission/pipe/audit/service.

**Additions beyond the D0 inventory:** `runtime_ceilings.*` — 9 codes, governance-fatal, emitted at `stage_executor.py:3851`; `runtime_failure.*` — 2 codes at `admissibility.py:1408,1505`. These must enter the consolidated taxonomy at M2.

### 4.2 Other vocabularies (to be mapped, not replaced)

| Vocabulary | Location | Shape |
|---|---|---|
| Error Registry | `chorais/runtime/error_registry.py` | 17 E-\* codes; `ERROR_CODE_FAMILY` :41-63; `classify_recoverability` :71-86 (FAIL_STOP / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED / …); attached as "evidence only, no recovery enforcement (SC2)" at `stage_executor.py:9372-9380` |
| Orchestration classification | `chorais/runtime/orchestration_surface.py` `_ERROR_CLASSIFICATION_CATALOG` :13414-13468 | 8 classes / 35 codes; precedence :13469-13478; propagation profile :13510-13590 |
| ProviderErrorType | `chorais/providers/models.py:26-32` | 5 values |
| MCP mapping | `chorais/runtime/mcp/unified_error_mapping.py` MAPPINGS :49-76 | 18 raw → 9 runtime codes; unknown → `runtime.execution.invocation_failed` :82 |
| EMR validation | `chorais/runtime/replay_validation.py` ValidationErrorCode :31-49 | 14 E-REPLAY-VAL-\* |
| Replay contract | `chorais/runtime/replay_contract.py` ReplayFailureType :362-372 | 6 failure types |

### 4.3 Inventory status

The inventory above is the design-time consolidated baseline for AD-1. One authoritative owner per matchable code is proposed in D04/D08; the full mapping tables are implementation-gated at W7-M2. `error_registry.py` remains **reconciled as a recoverability/classification source** per AD-1; its retention or retirement requires the implementation-level compatibility assessment — no deletion authorised.

## 5. WS7-PIE-D03: Severity and CanonicalError Conversion Contract

### 5.1 Severity vocabularies (C-ERR: six, not three)

| ID | Vocabulary | Location | Values |
|---|---|---|---|
| V1 | `ScenaErrorSeverity` | `chorais/scena/errors.py:19` | error / warning / info |
| V2 | `ExpansionSeverity` | `chorais/scena/expansion/errors.py:10` | (expansion) |
| V3 | `CanonicalisationSeverity` | `chorais/scena/canonicalisation/errors.py:10` | (canonicalisation) |
| V4 | Scena `CanonicalError.severity` | `chorais/scena/canonical.py:277` | error / warning / info / **fatal** (ValueError :283-284) |
| V5 | Runtime `CanonicalErrorSeverity` | `chorais/runtime/runtime_classes.py:112` | info / warning / error / **critical** |
| V6 | MCP `ErrorSeverity` | `chorais/runtime/mcp/unified_error_mapping.py:22` | **no validation**, default "error" :158 |

### 5.2 AD-2 proposed V4↔V5 mapping

- `info`, `warning`, `error`: identity mapping in both directions.
- **`critical` ↔ `fatal`: explicit top-tier pair.** They are the same severity tier under different names, not unrelated values.
- Existing one-way map `error_normalisation.py:26-35` (critical→fatal :34; unknown→"error" :45); **no reverse map exists**.
- Negative path: explicit `ValueError` on unsupported conversion, mirroring `canonical.py:283-284` and `scena/errors.py:73`; the silent downgrades at `error_normalisation.py:45` (unknown→error) and `policy_violation_handler.py:88-89` are to be replaced by explicit classification — implementation-gated.
- Round-trip tests to demonstrate no silent severity loss; suggested homes: `tests/scena/canonicalisation/test_error_normalisation_x5340.py`, `tests/fixtures/test_canonical_errors_x4105.py`, `tests/unit/test_tool_invocation_convergence_x7t.py`, `tests/scena/test_scena_errors_x5006.py`.

### 5.3 AD-3 CanonicalError conversion contract

Dual representations verified: runtime TypedDict `runtime_classes.py:163-168` (code / message / severity / origin Literal-12 :113-126 / metadata); Scena frozen dataclass `canonical.py:267-300` (code / message / severity / details, frozen :289-291, `to_dict` :293-300). **No conversion exists in either direction today** — only a lossy textual bridge.

Proposed conversion table (at the Chord/Scena execution boundary):

| Field | Treatment |
|---|---|
| code | preserve identity, or carry as `details.original_code` (see D04) |
| severity | via the §5.2 V4↔V5 map |
| origin | `details.origin` |
| metadata | `details` |
| unsupported | explicit `ValueError`; no string-only lossy conversion; no fabricated metadata; no generic-error replacement |

No public-signature change without separate certified-surface authority.

## 6. WS7-PIE-D04: X5/SCENA Identity-Preservation Matrix

### 6.1 Current collapse mechanics (C-PIE-2 corrected)

- X5 set: `X5-VAL-001..004, X5-VAL-010, X5-REF-001..003` (`chorais/scena/validation/errors.py:12-19`).
- Validation-pass alias maps map X5 codes onto canonical codes (per C-PIE-2 citations).
- At canonicalisation, `error_normalisation.py:57-72`: registry of 5 codes :15-23, prefix gate :69; **X5-VAL-010 and all X5-REF-\* collapse unconditionally to `SCENA_UNKNOWN_ERROR`**.
- **Second collapse site**: `chorais/scena/canonicalisation/serialisation.py:237-245` (missing code defaults :240).
- Provenance today survives only via the one-way `critical→fatal` map (:34) and attribute-attached origin (:92-95).

### 6.2 AD-4 proposed design

Carry `details.original_code` / `details.original_severity` / `details.origin` as a sidecar at both collapse sites; no new admitted codes; genuinely unknown errors remain distinguishable from known-but-unmapped X5 codes. Tests currently asserting collapse behaviour: `tests/scena/canonicalisation/test_error_normalisation_x5340.py:57,60`; `test_serialisation_format_x5350.py` — compatibility impact identified; **no canonicalisation modification authorised by this cycle** (instrument §13; AD-4 implementation condition on frozen output fingerprints).

## 7. WS7-PIE-D05: Stage/Graph ON_ERROR Compatibility Assessment

### 7.1 Stage-level router (`chorais/runtime/transition_router.py`)

- Trigger: stage status == "error" (:68). Error-detection `_is_error_transition` :407-411 (dormant getattr **or** `predicate_ir.kind == "error"` — only error-class predicates authorise routing).
- Governance bypass `_contains_policy_violation` :58-66 / :390-405: any `runtime.policy.*` → terminate_error BEFORE route selection; ingress exempt :398-401.
- **Selection today**: :69-74 `sorted(key=transition_id)`, first wins :75. Since `transition_id = f"{from_id}:{to_id}:{index}"` (`executable_plan.py:265`), within a stage this is **target-stage-id alphabetical** — the incidental lexicographic ordering AD-6 rejects. The plan builder re-sorts outgoing transitions by transition_id (`executable_plan.py:277-279`); the `priority` field (:42-48, = canonical index :273) is **never consulted**.
- Journalling: `_emit_event` :369-388 (`routing_start` :54, `routing_selected` :79/:157/:222/:268, `routing_terminated`); replay reads `NextStep.routing_metadata` (frozen mapping, `runtime_classes.py:588-598`) via `runtime_loop.py:1539,1635`; trace governance whitelists/pairs events (`trace_governance.py:58-59,381-408`); frozen schema `runtime_trace_schema.json:53-56` — **any selection-rule change must preserve routing_selected determinism or golden trace digests break**.
- Router returns next stage only; no nested-failure classification/depth/cascade exists (absence verified). Unhandled → terminate_error `unhandled_error` :96-104. Ambiguity precedent: >1 unconditional → terminate_error `runtime.router.ambiguous_unconditional_transitions` :240-260.

### 7.2 Graph-level router (`chorais/execution/error_router.py:34-147`, wired `sync_engine.py:67,309-318`)

- Wildcard = literal `"any"` on `ErrorRouteIR.source` :85-91; **fan-out to ALL matches** in declaration order (`fallback_nodes` :87-95, dedup :147); no sorting/priority (`ErrorRouteIR` has source/target only, `chord/ir/types.py:345-351`).
- fail_fast=True → raise `NodeExecutionError` :143-145 → engine break; unrouted without fail_fast → continue.
- **Disjoint engines, no current conflict**: SyncExecutionEngine executes AssemblyEffectiveIR (chord graph); DefaultRuntimeLoop + TransitionRouter execute ExecutablePlan from CanonicalScena (`chorais/scena/canonical.py:351-368`). No code path routes both — co-declaration is a lowering decision, not a live conflict.

### 7.3 PIE14 — SyncExecutionEngine certified-path status

`SyncExecutionEngine` has **no production caller** outside `ExecutionEngineFactory.create(mode="sync")` (`chorais/execution/factory.py:39`), a lazy export, and tests. Chord bootstrap (`chord/bootstrap/run_chord.py:27-49`) uses its own bootstrap router. The graph router is XM8-pinned but **reachable only via factory/tests** — recorded as a material scope fact for AD-5.

### 7.4 PIE15 — Graph-to-stage compatibility matrix

| Graph feature | Stage lowering | Assessment |
|---|---|---|
| Identity mapping | explicit id-correspondence table required | Mechanically safe; different id spaces |
| Wildcard `"any"` | expands per stage | **Lossy / high blast radius** — changes plan digests + goldens |
| Fan-out to all matches | first-match router | **Incompatible** with stage first-match + trace pairing schema |
| fail_fast (raise/break) | terminate_error | Semantics must pick one; stage terminate_error is trace-compatible |
| Declaration order | authored order (AD-6) | Compatible target |
| Execution order | changes for fan-out/wildcard | Requires explicit design |
| Replay compatibility | graph-side changes at risk | Requires demonstration |

**AD-5 status**: target (one consumer) retained; transitional stage/node domain separation mandatory; **no lowering authorised until lossless compatibility is demonstrated** — else return for architectural adjudication.

## 8. WS7-PIE-D06: Authored-Order and Ambiguity Fixture Specification

### 8.1 PIE16 — Authored-order compatibility

**Zero multi-on_error fixtures exist**: all `tests/fixtures/examples` uses are single on_error per stage; golden `tests/golden/multi_stage/` stage Process has exactly one `on_error → Recover` (plan rows `executable_plan.json:99-104,166-177`, priority 2); `tests/golden/transitions/` has no on_error; router unit tests never construct ≥2 error transitions. **The lexicographic sort is currently unobserved by any pinned test** → the authored-order change is outcome-neutral for the entire corpus; no previously-valid Scena becomes invalid under explicit-fail.

### 8.2 Authored-order carriage chain (verified end-to-end)

Parser `source_order` (`chord/parser/ast.py:1794-1812`) → `TransitionIR.source_order` (`chord/ir/builder.py:1680`, sorted :1699) → ScenaAST metadata (`chorais/scena/ast.py:530-536`, sort :503-505) → canonicalisation sorts by `(source_order, from_, to)` and assigns index (`chorais/scena/canonicalisation/passes/transition_normalisation.py:63-68,155-171`; GC policy X.5.3.9 `ordering.py:116-124`) → `ExecutableTransition.priority` (`executable_plan.py:273`). **Authored source order survives end-to-end today** — AD-6 can be implemented as a selection-key change only.

### 8.3 PIE17 — Ambiguity rule

Recommended mechanism: sort key `(priority, transition_id)` — exactly mirroring the in-repo bootstrap router `run_chord.py:339-343` (which additionally has precedence arbitration and a `precedence_conflict` terminate :345-417). Guard: equal-priority ties (possible only in non-canonical hand-built plans) → terminate_error `runtime.router.ambiguous_error_transitions`, modelled on :240-260. Closed rule (drafted in investigation B §5): priority ascending → transition_id tie-break → ambiguity guard → governance-refusal precedence → unhandled fallback. Graph fan-out unchanged. Final rule text is implementation-gated at W7-M4 with the compatibility matrix as its evidence.

### 8.4 PIE18 — Dormant branch removal test plan (C-PIE-3 corrected citations)

Sites: `transition_router.py:407-411`, `run_chord.py:321-324`. `ExecutableTransition` (`executable_plan.py:42-48`) is frozen+slots with exactly five fields (transition_id, from_stage_id, to_stage_id, predicate_ir, priority) — the attribute is impossible; both sites are permanently dormant. Regression set: `test_transition_router_x543a.py` (:173-217, :233-267), `test_executable_plan_builder_x541b.py`, `test_error_router.py` (23 tests), `test_sync_execution_engine.py`, golden `tests/golden/multi_stage/executable_plan.json` (XM8 re-pin, manifest L383/L591); add a post-removal single-channel test. **Gated to W7-M4; requires an XM8 re-pin act** — both files are members.

## 9. WS7-PIE-D07: Retry Governance and Ingress Carve-Out

### 9.1 PIE19/PIE20 — Four-surface inventory with invariants

| Surface | Mechanics | Invariant findings | Determination |
|---|---|---|---|
| M1 stage loop `max_retries` | `stage_executor.py:697-779`; retries any error except `runtime.policy.*` (:10582-10592, `_contains_policy_error` :10594-10595); default 0; **uncapped when set** (`executable_plan.py:72-83,357`); evidence `error_handled` :767-777 (attempts after first only); no backoff | **INV-1 VIOLATED**: governance refusals surfaced as e.g. `runtime.stage.persona_execution_failed` (:1248-1254) carrying X9.E002 (:1245-1247) ARE retried | RECONCILE |
| M2 ProviderInvocationEngine | `chorais/scena/invocation/scena_invocation.py` `invoke` :59-310; max_attempts default 1, cap 10 (:378-382); **empty `retry_on` = retry-all** (:441-453); governance non-retryable `_is_non_retryable_governance_error` :464-470, immediate raise :171-172,239-250; backoff computed :456-462, recorded :180-188, never slept | **INV-2 CONFORMANT** (only layer distinguishing governance); empty-retry_on semantics differ from M3 | RECONCILE |
| M3 X.4.6.3 `execute_with_retry` | `chorais/execution/provider/retry_fallback_runtime.py:31-109`; classification `_classify_error_type` :182-198 = **substring match** ("rate"+"limit", "timeout", "invalid"+"request"); **empty `retry_on` = retry-none** (:148-153); max_retries default 0, **no upper cap** (`providers/models.py:321-358`); **governance-blind** (governance failures → backend_error/unknown, retried if listed); **non-raising termination** returns ProviderErrorModel :107 (→ TypedProviderError via `execution_runtime.py:84-138`); backoff :172-180, recorded :256-276, never slept; provenance `_provider_meta` :241-254 | **INV-5 VIOLATED** (no cap), **INV-6 VIOLATED** (empty-retry_on opposite of M2), **INV-3 VIOLATED by absence** (governance-blind) | RECONCILE AND RESTRICT |
| M4 governance backoff gate | `admissibility.py`: `GOVERNANCE_FATAL_CODES` :695-721; `OPERATIONAL_RETRYABLE_PREFIXES` :723-730; `classify_outcome` :732-774; `compute_backoff_seconds` :776-778 (2s base, 300s cap, 2^n) applied :1263; RuntimeStasisEvent reason `retry_backoff_window_active` / `retry_at` :1275-1298 | **RETAIN AS CONFORMANT**. No live path increments `retry_count` (absence) — INV-9 revalidation **NOT EVALUABLE / gap recorded** | RETAIN |

Invariants INV-4 (no slept governance retry) CONFORMANT vacuously; INV-7 (evidence visibility) CONFORMANT with the M1 attempt-0 caveat; INV-8 (`runtime.policy.*` never retried) CONFORMANT. Downstream: `ScenaExecutor._is_governance_blocked_error` `scena_executor.py:2339-2347` → outcome "blocked" :2221-2231.

### 9.2 PIE21 — Backoff behaviour documented accurately

Backoff is computed at exactly three sites (M2 :456-462; M3 :172-180; M4 :776-778), recorded in evidence, and **never slept**. Exactly one non-test `time.sleep` exists repo-wide: `chorais/runtime/intrinsic_tools.py:569` (`_tool_sleep` :560-570, a user-invocable tool primitive). This confirms and sharpens the D0 finding; the fact remains visible in this record per AD-8.

### 9.3 PIE22 — Ingress carve-out (instrument §5.1)

- Current behaviour: `_emit_error` `stage_executor.py:10624-10651`; `is_ingress_stage` is a **string match** `stage_id.strip().lower() == "ingress"` (:10634); suppresses the `policy_violation` event for `runtime.policy.*` on ingress (:10635-10643); `error_raised` always emitted (:10644-10651). Event-only; no retry implication.
- **Trace-consistency conflict**: `trace_governance.py:439-469` requires a policy_violation event per `runtime.policy.*` error_raised → ingress produces `trace.governance.missing_required_event` violations.
- Proposed narrowing (no change authorised): phase declaration in plan IR/StagePolicy instead of name match; distinct `policy_observation` event; amend trace_governance pairing. Negative fixtures (a)–(d) drafted in investigation C §4, modelled on `tests/mvp/scena/test_scena_governance_typed_errors_golden_x1211.py` and `test_transition_router_x543a.py`.

### 9.4 Instrument §5.4 — silent exception swallowing

- **Site 1** `chorais/runtime/provider_adapter.py` `invoke` :288-329 — nested `except Exception: pass` :312-313 discards the conversion error → generic `runtime.tool.invocation_failed` :314-329. Carriers of `to_canonical_error`: IntrinsicToolError (`intrinsic_tools.py:51-55`), MCPIntegrationError (`chorais/runtime/mcp/errors.py:32-42`), ProviderBackedToolError (`provider_backed_tools.py:71-75`), ProviderBindingErrorV1 (`provider_binding_v1.py:75-79`). `RuntimeErrorBase` has NO `to_canonical_error`.
- **Site 2** `chorais/runtime/tool_invoker.py` :199-222 — `except Exception: pass` :206-207 → generic `runtime.tool.unsupported_capability` :208-222.
- Proposed fix (evidence-only class): capture into metadata (`conversion_failed`, `underlying_error_type`, `underlying_message`) — pure evidence addition, zero behaviour change. Implementation-gated at W7-M3.

### 9.5 Instrument §5.5 — MCP error collapse

`unified_error_mapping.py:63-66`: server_unreachable / connection_error / timeout / provider_error ALL → `runtime.provider.unreachable` / `provider_error`; unknown → `runtime.execution.invocation_failed` :82; `from_exception` :222-235 keeps only exception_type; the collapse propagates to CLI/persona/web/ws formatters. Proposed: record `metadata["raw_error_code"]` in `build` :146-211. **Caveat**: trace_hash is computed over error_code+metadata (:187-198) → golden records must regenerate or the raw code must use a non-hashed field. Implementation-gated at W7-M2.

### 9.6 Instrument §5.6 — tool-stage error handling

Keys {fail, continue, route_to_error_stage} (`stage_executor.py:3100-3101`, `_finish_tool_stage_error` :3201-3230). `route_to_error_stage` is **ANNOTATION-ONLY** — writes `outputs["error_stage_id"]` :3219-3229, zero consumers. **Recommendation: keep annotation-only** until INV-1/INV-3 are reconciled; if made executable later, gate behind a new value plus negative governance-routing fixtures.

## 10. WS7-PIE-D08: Governance Evidence and Refusal Classification

### 10.1 PIE12 — refusal vocabulary reconciliation

- `runtime.policy.*` — 13 codes; emitters include `tool_governance.py:75-112`, `memory_governance.py`, `stage_executor.py` (~20 sites), `transition_router.py`.
- `GovernanceBlockedError` — code `runtime.governance.blocked` (`errors.py:124-142`), raised `scena_executor.py:225-231`; `runtime.governance.*` — 10 codes.
- X9 admission codes E001-E005 (`admission_contract.py:22-23`, `admission_runtime.py:25-27`) — **diagnostic-only**, not CanonicalErrors, not handler-eligible.
- `runtime_ceilings.*` — governance-fatal.
- `GovernanceValidationError` — four classes (C-PIE-1); only `chorais/runtime/validation.py:338` carries the canonical code `governance_validation_error`.
- RECOVERY_ACTION ladder `admissibility.py:675-688`.

**No refusal may become handler-eligible merely through conversion.** Handler-eligibility is severity-dependent, not binary: the error-stage handler refuses `runtime.policy.*`-or-critical (`stage_executor.py:8234-8246`); tool-stage on_error "continue"/"route_to_error_stage" accepts policy codes → handled_error (:3211-3229) but the loop terminates on critical-policy even after handled stages (`runtime_loop.py:547-595`, `_contains_critical_policy_error` :1559-1565, ingress exempt :543-549); parallel-tool participants → status "refused" (:3696-3710); orchestration direct-escalation classes never evaluate on_error (`orchestration_surface.py:13561-13588`); PolicyViolationHandler fatal → terminate `policy_violation_fatal` (:49-52), escalation → critical + `runtime.governance.escalated_violation` (:136-152).

### 10.2 Instrument §5.2 — governance evidence identity fields

Enforcement-point classification; policy identity and version; decision identity; governed subject; evidence digest; execution disposition — field-by-field specification is carried into the W7-M1 design population GOV-01..08; the identification above is the design basis.

## 11. WS7-PIE-D09: Provider/Model Attribution Contract (PIE23/PIE24)

### 11.1 Resolution chain (verified)

Authored `model_id` `stage_executor.py:1147` → journalled verbatim (:1422 → `accepted_output_journal.py:820-821,872-873`; record fields :307-308). Effective resolution `_resolve_model` `persona_executor.py:1303-1316` (override → expansion → persona → literal "default") — computed, **NOT persisted**. Backend fallback literal `request.model_name or "llama3.2"` (`ollama_llm.py:46`; same pattern openai/vllm/lmstudio :36). **Wire echo `raw["model"]` never read** — `rg 'raw.get("model")'` = 0 matches; ProviderResponse built from request.model_name :118-124; the consumer reads only output+metadata `persona_executor.py:175-180`; resolved model is memory-only `provider_runtime.py:372`. Tool path: model ABSENT from tool evidence (`tool_invoker.py:228-229` records only backend_route + provider_id); `ProviderTarget.model_id` resolved `provider_adapter.py:129-132` / `supported_models[0]` :170-174.

### 11.2 AD-9 insertion point (no behaviour change)

Observational `"model"` key in response.metadata at `ollama_llm.py:105-117` (alongside derive_completion_metadata; absence semantics per `completion_handoff.py:31-38`), flowing via the existing metadata spread `persona_executor.py:176-180` → stage outputs :1265,1328 → journal (extra provenance keys documented inert :1217-1221; identity tuples input_hash/persona-based :322-344 — **no digest change**). The wire echo IS observed in test transports (`tests/mvp/providers/_fixtures_ollama.py:7-10` etc.); **production capture is unavailable today** — where the provider does not report a model, the field stays absent with explicit classification (PIE24). `ProviderSelectionRecord.model_family/model_version` (`admissibility.py:225-234`) are NOT the effective request model and must not be conflated. RQ-3 remains open until actual execution and replay evidence proves the enhancement. Gated to W7-M5 (pause #6 precondition).

## 12. WS7-PIE-D10: Execution Identity, Error and Termination Provenance

### 12.1 PIE25 — canonical execution identity correlation (instrument §5.7)

| Identity | Form | Location |
|---|---|---|
| execution_id | `context.trace_id` = `trace:{scena_id}` | `run_chord.py:541` |
| journal scope | `(execution_id, owner instance id())` | `accepted_output_journal.py:42-61` |
| stage/invocation | stage_executor identity | `stage_executor.py:1180` |
| accepted-output tuple | `(execution_id, stage_id, …)` | `accepted_output_journal.py:322-344` |
| collective-outcome tuple | `(execution_id, stage_id, decision_mode)` | :243-246 |
| collective-result tuple | `(execution_id, stage_id, decision_procedure)` | :189-192 |
| record digests | per-record | :303-305 / :248 / :194 / :256 + chain `institutional_provenance.py:100-118` |
| trace event_id | `f"{stage_id}:{logical_time:08d}:{event_kind}"` — **no execution_id inside trace events (gap)** | `runtime_loop.py:1530` |
| audit | RuntimeAuditRecord carries execution_id | `admissibility.py:291-300` |
| replay selections | AcceptedOutputSelection identity minus execution_id; isolation by journal scope | `replay_contract.py:197-286`, `replay_harness.py:670` |

Proposed: reference columns only; add execution_id as trace-event **metadata**, not inside event_id — no new key semantics.

### 12.2 PIE26 — digest-protected error/termination records (instrument §5.8)

Gap: `RuntimeTraceEvent` TypedDict has NO digest field (`runtime_classes.py:155-160`); error events carry code/origin/severity in metadata only (`tool_invoker.py:356-369`, `stage_executor.py:~10647-10651`); termination via `runtime_loop_terminated` events + `RuntimeResult.termination_reason` / `canonical_errors` unprotected (`runtime_loop.py:279,355,583,663,715-717,1567-1597`); a digest chain exists only for runtime state (:151,1601).

Proposed **ErrorTerminationRecord**: new sibling record class reusing journal `_digest`/`_canonical_json` (`accepted_output_journal.py:134-148`), patterned on CollectiveOutcomeRecord :243-246. Fields: execution_id / stage_id / invocation_index / event_kind / canonical_error_code / origin_subsystem / causal_chain_reference / governance_disposition / transition_selection / integrity_digest. Write mirrors `build_accepted_output_record` :820-821; verify mirrors :618-629 / :660-684; replay-gate extension at `replay_harness.py:702`; failure exits reuse :1329-1420. In-memory only — no durable restart. Journal + replay surfaces are XM8-pinned (`lockdown_manifest.json:168-169,406-407,815-819`) → any record-class change needs manifest review at its milestone.

### 12.3 Instrument §5.9 — declared provenance modules disposition

| Module | Status | Disposition |
|---|---|---|
| `institutional_provenance.py` | WIRED (built `stage_executor.py:2100-2119`; replay validation `replay_harness.py:1051-1112`) | WS-7 M5 extends (RQ-1 chain carriage) |
| `provenance_chain.py` | WIRED (`admissibility.py:1996`) | keep |
| `provenance_lifecycle.py` | UNWIRED | defer |
| `attestation.py` | UNWIRED | declared-only; fold concept into digest-protected records |
| `replay_observability.py` | UNWIRED | deferred, M5-adjacent candidate |
| `chorais/execution/security_provenance.py` | UNWIRED | declared-only / retire-candidate |
| `chorais/execution/registry_provenance_contract.py` | UNWIRED | declared-only (wiring would cut against zero-rediscovery) |
| `fastlane/*` | — | out of scope |

## 13. WS7-PIE-D11: Replay Integrity and RQ-5 Compatibility Schedule

### 13.1 PIE27 — replay integrity and zero-call acceptance

Mode dispatch `replay_harness.py:340-368` (collective-outcome first :352-360; journal-backed :361-368; provider-simulation fallback :370-430 re-derives declaratively from `ProviderSimulationEvent`/`Plan`, `replay_contract.py:177-186`). Zero-call tests exist: `test_emr_replay_reuse.py:383,397,410` (emj_r01-r12 :350-508); `test_ws6c_emr_collective_replay.py:797,811`; `test_ws6d_d6_institutional_provenance_and_replay.py:1570-1597` (rp02 DEADLOCK, zero `provider.simulated.*` codes), `_assert_registry_unchanged` :1483,1568, rp06 tamper :1754, rp07 isolation :1824. Acceptance patterns: `provider_reinvocation: False` flag (`replay_harness.py:781`) + zero simulated codes; zero-Registry via `_assert_registry_unchanged`. Historical replay / recovery / retry remain distinct per D-7; no historical record silently repaired.

### 13.2 PIE28 — RQ-5 fact base and schedule (determination B)

`CollectiveResultRecord` (`accepted_output_journal.py:168-197`); sole write `stage_executor.py:1608-1616`; `lookup_collective_result` docstring admits replay NOT wired (:550-563); **zero consumers in replay_harness / replay_contract**; consumers are ALL test-only: `test_ws6d_d4a_weighted_agreement.py:62,1048,1075,1087`; `test_ws6c_emr_collective_replay.py:67,581-614`; `test_ws6c_governed_agreement.py:613,703,851-919`; plus live-runner evidence scripts. The WS6C-M5 promise was per-document replay only. Journal + replay surfaces XM8-pinned (`lockdown_manifest.json:168-169,406-407,815-819`).

**Schedule recorded**: the bounded RQ-5 compatibility assessment SHALL be completed **before W7-M6 implementation authority** (instrument AD-14 determination B). This cycle records the schedule and the fact base; the assessment itself is a future gated deliverable. No legacy replay capability may be silently removed.

## 14. WS7-PIE-D12: Certified-Surface and XM8 Impact Register (PIE29)

All digests below recomputed at report time and byte-match the investigation values. XM8 manifest: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, 8 locked surfaces, `X.M.8`, locked. **Pin layer and manifest membership are separate instruments.** No admission, re-pin, or modification authorised now.

### 14.1 W7-M1 — Governance and execution evidence

| Surface | SHA-256 (abbrev.) | XM8 | Pin |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | MEMBER | PINNED |
| `chorais/runtime/accepted_output_journal.py` | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | MEMBER | PINNED |
| `chorais/runtime/admissibility.py` | `ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee` | MEMBER | — |
| `chorais/runtime/trace_governance.py` | `1538c455c65fc45d85b28a20117381610ff8adc068d1715b8268da110bf1d80c` | MEMBER | — |
| `chorais/runtime/runtime_classes.py` | `a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63` | MEMBER | — |
| `chorais/runtime/policy_violation_handler.py` **(NEW candidate)** | `96d216a85aab84ad53b294922772f1116a4816a2d549c3ba923105ca72bc614f` | MEMBER | — |

### 14.2 W7-M2 — Error taxonomy

| Surface | SHA-256 (abbrev.) | XM8 | Pin |
|---|---|---|---|
| `chorais/runtime/error_registry.py` | `184b2c0859c3a0ee7272a093c00b99381ef30fc886f810478c04d2eca54c66cb` | absent | — |
| `chorais/runtime/orchestration_surface.py` | `7668a10a5c42aafdd35184de0db5369618c2d7b34d622828956ce539e3ac6b6b` | absent | — |
| `chorais/scena/canonicalisation/passes/error_normalisation.py` | `1cedadd1326ff7ad8042d85638e89ecf0ff27c9c3bf95de8c5e00c6ffe6e9e00` | MEMBER | — |
| `chorais/scena/canonical.py` | `e1c3bce6c74711381033231a69b868e5a3211dd771b02af24ee8f8375f27a642` | MEMBER | — |
| `chorais/scena/errors.py` | `8e8554205641d1cb13e9cc6a1d91e9843feffb6c84cf752c1e0c38680047b797` | MEMBER | — |
| `chorais/runtime/mcp/unified_error_mapping.py` | `80291339a29dd0c3f9db6ac17eafaaed24d7dc594d9d6a2c999c26d5d5a5c829` | absent | — |
| `chorais/providers/models.py` | `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` | MEMBER | — |
| `chorais/scena/canonicalisation/serialisation.py` **(NEW)** | `cee52e541d24357382cf618a0a341fa141584927eaaa4c06afa7478b573da57b` | MEMBER | — |
| `chorais/runtime/mcp/errors.py` **(NEW)** | `b2cb1ba544bf766956934066ec4ebab49c11a532ff9e51e1710bfeebeac667c4` | absent | — |

### 14.3 W7-M3 — Error propagation and termination

| Surface | SHA-256 (abbrev.) | XM8 | Pin |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | (M1) | MEMBER | PINNED |
| `chorais/runtime/tool_invoker.py` | `4658f7762c51d844c8944b74111632e3abf1783ec3446f9b8449f33ab22fd7cf` | MEMBER | — |
| `chorais/runtime/provider_adapter.py` | `db474001e6c6c1e5ef7d1fd8485cf7bebfc0e65bff2d9591d0bbec27646054ed` | MEMBER | — |
| `chorais/runtime/transition_router.py` | `dbb6bda9e759efdb7f41447fff4211ff31656dc9dc4ee66ae56a45d4c903dcdc` | MEMBER (digest-only, never re-pinned) | — |
| `chorais/runtime/state_transition.py` **(NEW)** | `2c0622b12632038329605dea6816b494c20b4bcda120e773c672ac4c33a7ab33` | absent | — |
| `chorais/runtime/errors.py` **(NEW)** | `d588943629d66683bd68fa71b59c61cbe4e5c67d453116e196e5d519a9f64c9c` | MEMBER | — |
| `chorais/execution/provider/retry_fallback_runtime.py` **(NEW)** | `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6` | MEMBER | — |

### 14.4 W7-M4 — ON_ERROR transition reconciliation

| Surface | SHA-256 (abbrev.) | XM8 | Pin |
|---|---|---|---|
| `chorais/runtime/transition_router.py` | (M3) | MEMBER | — |
| `chorais/runtime/executable_plan.py` | `54d3257b5b77c18e79f5688294d24acd068aa5667773020fd401aecb86915337` | MEMBER | — |
| `chorais/scena/canonicalisation/passes/transition_normalisation.py` | `586722e5a0ab1e827877f96e96d003e8aef78f7172a80ad5caadeaaa62bcaaf4` | MEMBER | — |
| `chorais/runtime/stage_executor.py` | (M1) | MEMBER | PINNED |
| `chorais/execution/error_router.py` **(NEW)** | `d1be351e1872295cac431e8dba0ca619329cdd8e927d1ec2c7bbfe3932124160` | MEMBER | — |
| `chord/ir/types.py` | `21d153daaf07393eafbbf2750563ce28f9ddc3738a5458e35ba36c31a5a1b887` | MEMBER | — |
| `chord/ir/validator.py` | `937e9a69c1eaf4b711bd0da8b02ef3e4d75ea80060281e093778c9edb9589f88` | MEMBER | — |
| `chord/ir/builder.py` | `64f965e074d4cfacdc4ea3770084b3904da0835a85141bb2abc198939eace7e9` | MEMBER | — |
| `chord/parser/ast.py` | `8c32aa37e02f2c16c4cc5f66084b1dd80f4032d02d890f81d58db43672848d03` | MEMBER | — |
| `chord/grammar/Chord.g4` | `f18faff6c299141e92369c2ee22757a6faa955aa7db04434155790a294542e39` | absent | — (WS-LE-owned; pause #4 sentinel) |

### 14.5 W7-M5 — Provider/model and source provenance

| Surface | SHA-256 (abbrev.) | XM8 | Pin | Note |
|---|---|---|---|---|
| `chorais/runtime/stage_executor.py` | (M1) | MEMBER | PINNED | |
| `chorais/runtime/provider_runtime.py` | `e3527f4acd37de5f443bb68862fb24e183d1840d6aced169a6cb6ef53e6a474b` | MEMBER | — | pause #6 |
| `chorais/runtime/provider_adapter.py` | (M3) | MEMBER | — | pause #6 |
| `chorais/runtime/institutional_provenance.py` | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` | MEMBER | — | |
| `chorais/runtime/accepted_output_journal.py` | (M1) | MEMBER | PINNED | |
| `chorais/providers/ollama_runtime_transport.py` | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | absent | — | pause #6 mandatory |
| `chorais/providers/ollama_llm.py` | `2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5` | absent | PINNED | pause #6 mandatory |
| `chorais/providers/models.py` | (M2) | MEMBER | — | |
| `chorais/runtime/provider_backed_tools.py` | `5560802a9925c9d7398bb1baf1fec4abf2ed14e84e730708ec15eab18be5c1b0` | absent | — | R-27; path corrected (C-PIE-4) |
| `chorais/runtime/provider_binding_v1.py` | `f5f49b3ab0a0ebcccdd6e0c0090b5e533f049cb617717eec88c7dbedb15d4230` | absent | — | R-27; path corrected (C-PIE-4) |

### 14.6 W7-M6 — Evidence integrity and replay

| Surface | SHA-256 (abbrev.) | XM8 | Pin | Note |
|---|---|---|---|---|
| `chorais/runtime/replay_contract.py` | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | MEMBER | PINNED | |
| `chorais/runtime/replay_harness.py` | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | MEMBER | PINNED | |
| `chorais/runtime/accepted_output_journal.py` | (M1) | MEMBER | PINNED | |
| `chorais/runtime/orchestration_surface.py` | (M2) | absent | — | |
| `chorais/runtime/runtime_loop.py` **(NEW)** | `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae` | MEMBER | — | WS-4 freeze-note manifest L720 re pause #7 |

### 14.7 W7-M7 — Live conformance, final regression, preservation

Acts on the 8-surface M7 pin map (all 8 verified byte-matching):

| Surface | SHA-256 (abbrev.) | XM8 | Pin |
|---|---|---|---|
| `chorais/providers/ollama_llm.py` | (M5) | absent | PINNED |
| `chorais/runtime/stage_executor.py` | (M1) | MEMBER | PINNED |
| `chorais/runtime/structured_consumption.py` | `2e010eb140030c926289a76d953bd87c66c34012c18a21614e8411025befd0d6` | absent | PINNED |
| `chorais/runtime/accepted_output_journal.py` | (M1) | MEMBER | PINNED |
| `chorais/runtime/replay_contract.py` | (M6) | MEMBER | PINNED |
| `chorais/runtime/replay_harness.py` | (M6) | MEMBER | PINNED |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | absent | PINNED (WS-4 freeze ledger only, manifest L720) |
| `cognition/consensus/engine.py` | `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f` | absent | PINNED (WS6-D freeze-note manifest L881; byte-identity attested) |

### 14.8 Packaging and record errata (instrument §5.10; C-PIE-5, C-PIE-6)

- `build/lib/chorais/runtime/errors.py` byte-identical to the current XM8 member — import-shadowing hazard, not a retired vocabulary. Genuinely stale copies: `build/lib/chorais/scena/canonical.py`, `build/lib/chorais/runtime/errors_v2.py`, `build/lib/chord/pipeline_v2/errors.py`, and the `archive/retired/…` set. Disposition proposed at a future milestone; no deletion now.
- Stream G erratum: `FCQR-CURRENT-STATE.md:544,550,602,634,648` vs `INDEX.md:148-151` — recorded as erratum only; no FCQR mutation.

### 14.9 New XM8 membership candidates — 10 proposed, NO admission authorised

`policy_violation_handler.py` (M1); `serialisation.py`, `mcp/errors.py` (M2); `state_transition.py`, `errors.py`, `retry_fallback_runtime.py` (M3); `error_router.py` (M4); `runtime_loop.py` (M6); plus the two absent R-27 surfaces (M5) if touched. Admission is deferred to the corresponding milestone commissions (AD-11).

## 15. WS7-PIE-D13: Standing-Pause and FCQR Reconciliation

### 15.1 PIE05 — thirteen standing pauses (all IN FORCE, none lifted, no exception granted)

Authoritative inventory: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md`.

| Pause | Status | WS-7 relevance |
|---|---|---|
| #1 | IN FORCE (WS6-D exception EXPIRED) | historical |
| #2 | IN FORCE; continuing-use permission bounded | bounded |
| #3 | IN FORCE; re-freeze mechanism per cycle | protects XM8 changes (M4 re-pin etc.) |
| #4 | IN FORCE; HITL-3 sentinel (5 fixtures) | W7-M4 grammar surfaces sentinel |
| #5 | IN FORCE (WS6-D exception EXPIRED) | historical |
| #6 | IN FORCE; certified-surface authority event MAY be requested at W7-M5 only (CS-B pattern: enumerated surfaces, digests, scope bounds, "no pause lift" language) | provider-path surfaces in D12 §14.5 |
| #7 | IN FORCE; byte-identity discipline | W7-M6 (runtime_loop freeze-note) |
| #8–#10 | IN FORCE | no WS-7 conflict identified |
| #11 | IN FORCE; TA-01 D-7 — "Governance Runtime" in exclusion set | constrains W7-M1 |
| #12 | IN FORCE; ADR-0137 recovery pause | WS-7 original scope requires none |
| #13 | IN FORCE | no WS-7 conflict identified |

### 15.2 PIE06 — FCQR reconciliation (no mutation)

Register: `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`.

| Concern | Status | Register line | WS-7 treatment |
|---|---|---|---|
| R-17 | OPEN | :309 | SPLIT OBLIGATIONS; retained ownership |
| R-27 | OPEN | :725 | DEFERRED; dependency for W7-M5 (paths corrected, C-PIE-4) |
| R-28 | CLOSED | :775 | 2026-12-17; closure preserved |
| R-29 | OPEN | :795 | DEFERRED; destination WS-7 per AD-10; status stays OPEN |
| R-30 | OPEN | :831 | DEFERRED; provider-binding successor; **explicit W7-M5 dependency** (adjacency addition) |

**Adjacency additions (additive, no status change):** R-30 as an explicit W7-M5 dependency (D0 cited only R-29); R-15 / MVP-GOV1-01 (register :266-280) as a W7-M1 adjacency — the approved enforcement host is precisely `stage_executor` `_resolve_binding` / `_effective_governance_metadata`, so M1 work must not regress GOV1-01..10. No closure, merger, or reassignment warranted or undertaken.

## 16. WS7-PIE-D14: W7-M1..M7 Implementation and Acceptance Runbook (PIE30)

| Milestone | Objective | Acceptance essentials | Checkpoint |
|---|---|---|---|
| W7-M1 | Governance and execution evidence | Evidence-carriage fixtures; governance-refusal fixtures; GOV1-01..10 non-regression (R-15/MVP-GOV1-01 adjacency); trace-schema determinism | Authority checkpoint |
| W7-M2 | Canonical error taxonomy | Severity round-trip (AD-2); X5 identity preservation (AD-4); `SCENA_UNKNOWN_ERROR` sink disposition; MCP raw-code capture | Authority checkpoint |
| W7-M3 | Error propagation and termination | Causal-origin propagation; zero-sleep invariant; silent-swallow metadata capture; governance-blind retry boundaries evidenced (no retry change) | Authority checkpoint |
| W7-M4 | ON_ERROR reconciliation | Precedence determinism (AD-6); AD-5 lowering compatibility demonstration or return for adjudication; AD-7 dormant-branch removal + re-pin act; pause #4 sentinel | Authority checkpoint |
| W7-M5 | Provider/model and source provenance | Pause #6 precondition (exception request if needed); attribution end-to-end (AD-9); R-27 untouched | Authority checkpoint |
| W7-M6 | Evidence integrity and replay | RQ-5 assessment complete pre-authority; zero-call/tamper/byte-identity (pause #7); ErrorTerminationRecord integration | Authority checkpoint |
| W7-M7 | Live conformance, final regression, preservation | LIVE-G0 15/15; W7-FINAL01..16; complete unit suite; preservation as separate act | Final Authority checkpoint |

Each milestone: positive/negative/governance-refusal fixtures, identity/classification/replay assertions, legacy compatibility tests, XM8 drift check (manifest digest + pin match before every checkpoint), stop/rollback conditions. Regression policy per instrument §10 (tight blast-radius normally; full suite only at M7 or on authorised parser regeneration).

## 17. WS7-PIE-D15: WS-LE Prerequisite Handover Schedule (PIE31)

| Gate | Deliverable | Milestones |
|---|---|---|
| WSLE-01 | Canonical error vocabulary | M2 (+M1 refusal mark) |
| WSLE-02 | Error matching and handler eligibility | M2 (collapse reconciliation) + M3 (matching) |
| WSLE-03 | ON_ERROR transition semantics | M4 |
| WSLE-04 | Handler scope and continuation | M3 (nested classification) + M4 (handler execution) |
| WSLE-05 | Governance, retry and recovery boundaries | M3 (retry/recovery boundary) + M4 (governance non-interception) |
| WSLE-06 | Replay and provenance obligations | M6 + M5 |

WS-LE remains unified, post-WS-7, unopened. WS-LE SHALL NOT need to introduce a second error taxonomy, a second transition engine, a separate recovery scheduler, or an alternative governance-admission mechanism.

## 18. WS7-PIE-D16: Final Pre-Implementation Readiness Recommendation

**State B readiness: PASS WITH CONDITIONS** (instrument §11). WS7-PIE01..PIE32 complete at 32/32 (§19). State B ("Implementation commission ready") is reached; **State C (behavioural implementation authorised) requires a separate Authority commission** and is not self-granted.

Unresolved dependencies, each carried only where the corresponding milestone remains explicitly gated:

1. **RQ-5** full compatibility assessment — required pre-W7-M6 (§13.2).
2. **Pause #6** exception request — may be made at W7-M5 only, CS-B pattern (§15.1).
3. **AD-5 lowering** — compatibility demonstration required before any graph-route change; else return for architectural adjudication (§7).
4. **Retry invariants INV-1 / INV-3 / INV-5 / INV-6** — recorded as RECONCILE items requiring separate Authority approval; **no change now** (§9.1).
5. **XM8 admissions** of the 10 new candidates — deferred to milestone commissions (§14.9).
6. **AD-7 removal** — W7-M4 only, with re-pin act (§8.4).
7. **Ambiguity rule finalisation** — W7-M4 with the compatibility matrix as evidence (§8.3).

Recommendation to Authority: issue the W7-M1 implementation commission against this package, with the certified-surface grant for M1 restricted to §14.1 and the GOV1-01..10 non-regression obligation explicit.

---

## 19. WS7-PIE01..PIE32 Gate Matrix

### A. Authority and baseline

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE01 | Instrument recorded verbatim | Commit `3aaf02ba` (+886/−0), `AUTHORITY-…-IMPLEMENTATION-ENTRY-DIRECTION-01.md` in `tests/results/…` | **PASS** |
| PIE02 | WS-6 closure and WS-7 scope verified | §1.1, §3 (D01); WS-6 Final Closure Attestation; scope reaffirmed | **PASS** |
| PIE03 | Repository HEAD and working tree attributed | HEAD `3aaf02ba`; working tree only `.fugue/work/` scratch; §1.1 | **PASS** |
| PIE04 | XM8 digest, membership, status verified | `43060214…` / 405 / 8 pins / X.M.8 / locked; zero drift; §1.1 | **PASS** |
| PIE05 | All thirteen standing pauses reconciled | §15.1; all IN FORCE; none lifted; no exception | **PASS** |
| PIE06 | FCQR concern statuses verified unchanged | §15.2; R-17/27/29/30 OPEN, R-28 CLOSED; zero mutation | **PASS** |

### B. Canonical error model

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE07 | AD-1 taxonomy ownership recorded | §4.1–4.3; runtime.* authority; error_registry reconciled not deleted | **PASS** |
| PIE08 | Consolidated error-code inventory prepared | §4 (151 runtime.* + families + additions + five other vocabularies) | **PASS** |
| PIE09 | AD-2 severity mapping specified | §5.1–5.2 (six vocabularies; V4↔V5 map; fatal↔critical; negative path; round-trip homes) | **PASS** |
| PIE10 | AD-3 CanonicalError conversion specified | §5.3 (dual representations; conversion table; no conversion exists today) | **PASS** |
| PIE11 | AD-4 X5 identity-preservation mapping specified | §6 (both collapse sites; sidecar design; fixture compatibility) | **PASS** |
| PIE12 | Governance refusal and integrity classifications specified | §10.1–10.2 (refusal vocabulary; eligibility severity-dependence; evidence fields) | **PASS** |

### C. ON_ERROR architecture

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE13 | Stage-level routing contract baselined | §7.1 (trigger, bypass, selection, journalling, frozen schema) | **PASS** |
| PIE14 | Graph-level routing consumer and certified-path status verified | §7.2–7.3 (ErrorRouter mechanics; SyncExecutionEngine factory-only reachability) | **PASS** |
| PIE15 | Graph-to-stage compatibility matrix prepared | §7.4 (eight-row matrix; wildcard/fan-out/fail_fast risks) | **PASS** |
| PIE16 | Authored-order precedence compatibility matrix prepared | §8.1–8.2 (zero multi-error fixtures; outcome-neutral; carriage chain verified) | **PASS** |
| PIE17 | Multiple matching ON_ERROR ambiguity rule specified | §8.3 (`(priority, transition_id)` key; bootstrap precedent; ambiguity guard) | **PASS** |
| PIE18 | Dormant branch removal test plan prepared | §8.4 (corrected sites; regression set; re-pin act; W7-M4 gate) | **PASS** |

### D. Governance and retry

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE19 | Four retry mechanisms inventoried and classified | §9.1 (M1–M4 mechanics + determinations) | **PASS** |
| PIE20 | No-governance-retry invariants specified | §9.1 (INV-1..9 findings incl. four violations, recorded not changed) | **PASS** |
| PIE21 | Existing backoff behaviour documented accurately | §9.2 (three computed-never-slept sites; single `_tool_sleep`) | **PASS** |
| PIE22 | Ingress carve-out and trace-consistency assessment prepared | §9.3 (string match; missing_required_event conflict; narrowing proposal) | **PASS** |

### E. Provenance and replay

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE23 | Request-resolved model attribution contract specified | §11 (resolution chain; insertion point; no digest change) | **PASS** |
| PIE24 | Provider-reported model evidence contract specified | §11.2 (absence semantics; production capture unavailable; RQ-3 open) | **PASS** |
| PIE25 | Execution-event identity correlation specified | §12.1 (identity table; trace-event gap; metadata proposal) | **PASS** |
| PIE26 | Error/termination provenance record contract proposed | §12.2 (ErrorTerminationRecord design; XM8-pinned surfaces) | **PASS** |
| PIE27 | Replay integrity and zero-provider-call acceptance specified | §13.1 (mode dispatch; zero-call tests; acceptance patterns) | **PASS** |
| PIE28 | RQ-5 compatibility assessment scheduled before W7-M6 | §13.2 (fact base + recorded schedule; assessment gated) | **PASS** |

### F. Implementation readiness

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| PIE29 | Exact milestone-certified-surface schedule prepared | §14 (per-milestone tables, full recomputed digests; 10 candidates, no admission) | **PASS** |
| PIE30 | W7-M1..M7 acceptance and regression plan prepared | §16 (runbook; fixtures; checkpoints; stop/rollback) | **PASS** |
| PIE31 | WSLE-01..06 handover obligations mapped to milestones | §17 | **PASS** |
| PIE32 | No behavioural implementation, XM8 edit, pause lift or FCQR mutation undertaken | Zero product delta since `3aaf02ba`; §1.1; all sections evidence-only | **PASS** |

**PIE01..PIE32: 32/32 PASS, individually evidenced.**

---

## 20. Final Determination and Stop

- **WS7-PIE01..PIE32: 32/32 PASS.**
- **WS7-PIE-D01..D16: delivered** in this single consolidated report.
- **Verdict: State B readiness = PASS WITH CONDITIONS.** State C (behavioural implementation) is NOT granted and requires a separate Authority commission.
- All corrections to D0 are additive (§2); no historical record rewritten.
- XM8: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, 8 locked surfaces, `X.M.8`, locked — unchanged.
- All thirteen standing pauses: IN FORCE. FCQR statuses: unchanged. WS-LE: unified, post-WS-7, unopened.

**The Executor STOPS here before behavioural implementation.** No implementation commission is self-issued; no State C act is performed; no standing pause is lifted; no FCQR concern is closed, merged or reassigned; no XM8 manifest change is made; no `.fugue/work/` population is created beyond pre-existing scratch.

**No remote push. No publication.**

*End of WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01.*
