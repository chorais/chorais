# WS-7 MVP-PROD — MVP Production-Surface Capability and End-User Conformance Audit Report 01

- **Commission**: `AUTHORITY-CHORAIS-MVP-ER-01-MVP-PRODUCTION-SURFACE-CAPABILITY-PROMOTION-AND-END-USER-CONFORMANCE-COMMISSION-01` (recorded verbatim at commit `52862b9c`)
- **Authority**: figurativelycthulhu — **Executor**: Zed — **Programme**: Chorais MVP Execution Realisation — **Tranche**: CHORAIS-MVP-ER-01 — **Execution model**: FM-M7 Fugue-Fast
- **Date**: 2026-12-21 — **Classification**: Evidence-only audit + conditional remediation design. **No behavioural source modification performed.**
- **Governing evidence**: AD5-PRODUCTION-ARCHITECTURE-SYNTHESIS-REPORT-01.md; AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01.md; accepted WS-1..WS-6 instruments; WS-7 D0 determinations; XM8/M7/FCQR/standing-pause instruments.

---

## 0. Baseline verification (opening)

| Item | Value | Status |
|---|---|---|
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json`, SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, membership 405, X.M.8, LOCKED | VERIFIED at audit open and re-verified pre-report |
| Attributed WS-7 drift | 14 discrepancies (M1: 6, M2: +4, M3: +4), all attributed, none unexplained | UNCHANGED |
| M7 pins | `tests/fixtures/mvp/golden_artifact_fingerprints.json` (8 pins; historical M7 pin 22/23 failure retained) | UNCHANGED |
| HEAD at audit open | `52862b9c` (commission recorded verbatim), tree clean | VERIFIED |
| Source modification during audit | NONE — zero product-source edits; authored `.chord`/`.json` inputs created only inside the evidence directory `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PROD-E2E/` | VERIFIED (`git status` clean apart from evidence dir) |
| Standing pauses | All thirteen binding; none excepted | VERIFIED |
| FCQR | R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED — unchanged | VERIFIED |
| Instrument 2 (W7-M5) | NOT issued (DRAFT FOR ISSUE AFTER INSTRUMENT 1 CHECKPOINT); not recorded, not executed | VERIFIED |

Stop conditions (§12): none triggered. Production gaps discovered below are recorded findings, not stop conditions.

---

## 1. Executive summary

The audit traced every accepted MVP capability family to its actual production execution path by exercising the authorised user-facing CLIs (`chord`, `chorais`, `sutarti`, `ensemble`, `cognition`) against authored and fixture inputs, with zero source modification.

**Headline results**

1. **The production E-S stage loop is genuinely end-user conformant for its accepted core**: chord parse/compile → assembly lowering → stage execution → persona/cluster/provider execution → WS-3 binding → parallel joins → governance refusal → error evidence, all demonstrated through `chord run` / `chorais run` with observable outputs, exit codes and written evidence artifacts — including a **live Ollama (`gemma4:12b`) provider invocation through the CLI** (`tests/fixtures/breakthrough/sky_blue.chord`).
2. **A material correction to the AD-5 inventory**: Chord-authored assembly nodes ARE production-executed. `chord/bootstrap/assembly_lowering.py` lowers assembly nodes to E-S stages (`stage_{node_id}`) — demonstrated live by `sky_blue.chord` (assembly node `ask_ollama` executed as `stage_ask_ollama` with a real LLM answer). The earlier inventory claim "Chord-assembly execution is P3 test-only" was WRONG for the authored-Chord route; only the dormant `AssemblyExecutor`/`ExecutionEngine.execute_assembly` (E-A) remains test-only.
3. **The CLI journalling and CLI replay surfaces are disconnected** (Priority-A-relevant): `chorais run --envelope-out` produces an envelope from the E-S execution, but `chorais run --mode replay --envelope-in` cannot replay it — replay eligibility rejects the E-S envelope for missing all 17 required metadata keys, and the replay hydration pipeline fails on provider maps/hubs that the new-mode path accepts. Additionally the EMR journal remains in-memory execution-scoped (S-2 reserved) with no CLI reader.
4. **Authored `tool` invocations are refused by the production runtime** (fail-closed, canonical error `runtime.stage.invocations_unexecuted`): every CLI-tested chord declaring `tool ...` in a scena stage (both onboarding examples, `chorus/full.chord`) refuses before execution.
5. **Raw-spec `exec-scena` is governance-blocked by design**: the legacy evaluator gate carries an empty `governance_contract` → X7G01 block for every spec-only execution; there is no CLI scena-ingestion path to obtain a registry subject. The source records this as "a spec-only posture is an open authority question (recorded)".
6. **Governance refusal IS user-observable with zero unauthorised provider calls** (X7G01 envelope block; C-7a named-strategy composition refusal), but persona-allowlist refusal remains harness-only (no authored refusal vocabulary — recorded limitation RC-WS5A-P-1).

---

## 2. Execution surfaces (D01 companion — inventory restated with corrections)

| ID | Surface | Status | Primary evidence |
|---|---|---|---|
| E-S | DefaultRuntimeLoop / DefaultStageExecutor via `chord`/`chorais run`/`sutarti`/`ensemble onboard` | **PRODUCTION** | `chord/bootstrap/run_chord.py` (runner :650-918, loop :845-852); `chorais/runtime/runtime_loop.py:191`; `chorais/runtime/stage_executor.py:639` |
| E-N | ScenaExecutor via `chorais exec-scena` | **PRODUCTION (registry-subject path only)** | `chorais/cli/main.py:1451-1456` → `chorais/cli/exec_scena.py:135-158` → `chorais/runtime/scena_executor.py:2590-2601` |
| E-A | `chorais/runtime/assembly_executor.py` / `ExecutionEngine.execute_assembly` | **TEST-ONLY** (unchanged from AD-5 synthesis; dead import `exec_scena.py:18`; placeholders `execution_engine.py:410-433`) | AD5-SYN evidence |
| E-G | `chorais/execution/` dormant engine family (SyncExecutionEngine, ErrorRouter, EventRouter, …) | **TEST-ONLY** (zero production callers; XM8-locked 80/109 files) | AD5-SYN evidence |

**Correction recorded against the predecessor inventory (D01 qualification)**: the claim "Chord-assembly execution is test-only" is superseded by `chord/bootstrap/assembly_lowering.py` (stage ids `stage_{node_id}` at lines 141/218/264/293/378) plus the live `sky_blue.chord` CLI execution. Graph-level ErrorRouteIR consumption (E-G only) remains P3/P4 — unaffected by this correction.

**Two UNVERIFIED items from the inventory phase — now resolved:**

- `chorais/execution/runtime_replay.py` / `replay_engine.py`: exported via the `chorais/execution/__init__.py` lazy hub (lines 163-167) but **zero production imports** (none in `chorais/cli`, `chorais/runtime`, `cognition`, `ensemble`, `lsp`, `sutarti`); referenced only by tests (`test_runtime_replay_engine_x8133.py`, `test_runtime_replay_semantics_x838.py`, …) and `tests/golden/x69_asset_generators.py`. Classification: **TEST-ONLY DOMAIN**.
- `chord/ir/builder.py` and `chord/ir/normalizer.py`: **both ARE XM8-locked members** of `tests/fixtures/mvp/lockdown_manifest.json` (verified by direct manifest membership query). The alphabetising of graph error routes in `normalizer.py:213-216` is therefore frozen behaviour, relevant to any future routing-convergence work.

---

## 3. Capability classification matrix (D05 — exactly one class per family)

Classes: P1 PRODUCTION-CONFORMANT · P2 PRODUCTION-REACHABLE, EVIDENCE INCOMPLETE · P3 TEST-ONLY IMPLEMENTATION · P4 DECLARED BUT UNEXECUTABLE · P5 INTENTIONALLY DEFERRED · P6 CONTRACT CONFLICT.

| ID | Capability family | Class | Basis (evidence-grounded) |
|---|---|---|---|
| CAP01 | Chord authoring, parsing, compilation | **P1** | `chord run` parses/compiles/executes fixtures; canonical errors carry parse diagnostics (blueprint templates fail to parse — stale authored examples recorded as Priority-B, not a CAP01 failure) |
| CAP02 | Scena execution | **P2** | Scena blocks execute inside chord via E-S (P1 path). Standalone `exec-scena` raw-spec CLI route is governance-blocked by design (X7G01, empty governance_contract; no ingestion CLI; "spec-only posture is an open authority question" recorded in `scena_executor.py:498-500`) |
| CAP03 | Persona execution | **P1** | ws6b/w5-series persona stages execute via E-S through CLI with provider metadata; live `sky_blue.chord` persona-adjacent provider answer through CLI; sutarti delegation reaches E-S (`sutarti/runtime/core.py:260-303`) |
| CAP04 | Provider/model dispatch | **P1** | E-S auto-registers MockProviderAdapter per declared provider (`run_chord.py:568-577`); live Ollama transport through CLI (`sky_blue.chord`, HTTP to configured endpoint); fail-closed ollama without endpoint (`run_chord.py:745-752`); sutarti `--provider` flag recorded-but-not-consumed recorded as Priority-B |
| CAP05 | Tool invocation | **P2** | ToolInvoker is wired into production E-S (`run_chord.py:836-837`; `tool_invoker.py:58,142`) but **every authored `tool` stage invocation through the CLI is refused** (`runtime.stage.invocations_unexecuted`, fail-closed) — no CLI-reachable authored tool invocation succeeded. E-N supports tool nodes but the raw-spec CLI route is governance-blocked |
| CAP06 | Assembly/DAG execution | **P1 (Chord route) / E-A remains P3** | Chord assembly nodes execute via E-S lowering (`assembly_lowering.py`; live `sky_blue.chord` evidence). E-N multi-node DAG via raw-spec CLI blocked (X7G01). Dormant AssemblyExecutor stays test-only |
| CAP07 | Parallel execution | **P1** | `aggregate_strategy_any.chord` through CLI: fan-out, deterministic join record (`__ws3b_join_results__`), branch cancellation (`cancelled_keys`); E-S parallel coordinator wired (`parallel_coordinator.py:436`; `stage_executor.py:3614,7160`) |
| CAP08 | Governance admission and refusal | **P1** | CLI-observable: X7G01 envelope governance block (exec-scena, zero provider calls); C-7a composition refusal (`runtime.join.aggregate_named_strategy_unsupported`, zero participant execution); profile/posture gating (ws5a fixture refuses at profile resolution). Observation recorded: `chorais governance analyze` reports "violated" (0 approved/1 rejected, confidence 0.0) for a chord that executes cleanly — Priority-B consistency gap |
| CAP09 | WS-3 binding and joins | **P1** | `stage_Consume` consumes `${stages.Deliberate.selected.value}` through the WS-3 resolver via CLI (ws6b); `__ws3b_join_results__` join records on every parallel/cluster CLI run |
| CAP10 | WS-4 coordination | **P1** | E-S-only implementation reachable through the chord CLI route (fan-out/join/cancellation evidence in E2E06); no standalone CLI surface claimed |
| CAP11 | WS5-A/B/C structured materialisation | **P1** | E-S-only; reachable via chord CLI (ws5a/ws5b series execute through CLI; ws5b parallel governance fixture exits cleanly; structured output materialisation in stage evidence) |
| CAP12 | WS6-A/B/C cluster execution | **P2** | WS6-A/B clusters execute through CLI (ws6a execution, ws6b downstream: arbitration, dissent, typed outputs). **WS6-C alias addressing fails via CLI** (`ws6c_cluster_live.chord`: `runtime.stage.agreement_not_reached`, empty eligible participants); alias demos are harness/mirror-executed only |
| CAP13 | WS6-D institutional collective decisions | **P2** | Authored `equal_voice` collective_decision mode executes through CLI (agreement machinery, eligibility evaluation run; E2E09). `cce_only`/`both` modes not exercised via CLI; mock output lacks structured decision fields so eligibility evaluated but no decision reached in the probe |
| CAP14 | Candidate Selection Process | **P1** | E-S-only (`candidate_selection.py:317` via `uses_resolution.py:971`); reachable through the chord CLI route (uses/selection exercised in ws6d d2l2 fixtures and cluster fixtures) |
| CAP15 | Journal, provenance and replay | **P2 / Priority-A-relevant** | Journalling: chord CLI writes evidence JSON (`outputs/traces/<stem>-chord-<UTC>.json`); `chorais run --envelope-out` writes an execution envelope; EMR journal is in-memory execution-scoped (S-2 reserved) with **no CLI reader**. **Recorded replay via CLI is non-functional for CLI-produced envelopes** (E2E11: eligibility rejects E-S envelopes missing all 17 required keys; hydration fails on map-form providers; block-form providers unresolvable in the CLI replay hub which registers only `openai-gpt4`/`google`). WS6C-M5 collective EMR replay accepted capability remains component-scope |
| CAP16 | Authored error/event routing | **P1 (stage-level) / P3+P4 (graph-level)** | Stage-level `on_error` transitions: P1 via E-S (`transition_router.py:157`, wired `run_chord.py:850`; WS7-M4 accepted). Graph `on event.*`/ErrorRouteIR: authored+compiled+emitted (`builder.py:2755-2764,2841,2891`) but **no production execution consumer** — only E-G executes them (`error_router.py:151-157`, `event_router.py:77-102`); normalizer alphabetises routes (`normalizer.py:213-216`, XM8-locked) |

**Extra accepted capabilities checked** (per commission §3 "every additional capability explicitly accepted"):

| Capability | Class | Note |
|---|---|---|
| WS7-M2 canonical error taxonomy carriage | P1 | WS7 metadata (`ws7_causal_reference`, `ws7_origin_subsystem`) visible in CLI error output (E2E12) |
| WS7-M3 ErrorTerminationRecord evidence | P1 (execution-scope) | Journal-backed within E-S execution; durability S-2 reserved; not CLI-readable (folded into CAP15 finding) |
| WS6D-D5 multiround deliberation | P2 | Component-accepted; not separately CLI-exercised in this audit |
| WS6D-D2 lexical lets/conditionals | P2 | Grammar parsed (d2l1 smoke is expect-error diagnostic); runtime contracts D2-L2..L4 accepted at component level |
| X11 entry conformance / WS-1 fidelity / HITL-3 batches | P1 | Exercised through the accepted CLI surfaces in their own acceptance instruments |
| WS6C-M5 collective EMR replay | P2 | Component-level acceptance; CLI replay disconnect applies (CAP15) |

**Classification discipline (§4 critical rule)**: no P3/P4 item is represented as a completed production capability. Where earlier acceptance relied on component/harness evidence, the discrepancy is recorded below without altering any historical instrument.

---

## 4. PROD01..PROD16 gate table (D-companion)

A gate PASSES by correctly evidencing the required assessment — including by identifying a gap. Gate PASS ≠ capability production-conformant.

| Gate | Result | Evidence |
|---|---|---|
| PROD01 Every accepted MVP capability inventoried | **PASS** | §3 matrix: CAP01..CAP16 + 6 extra families, each classified exactly once |
| PROD02 Every production entry point traced | **PASS** | §2 surface map + entry-point inventory: `chord`, `chorais` (run/exec-scena/governance/cognition/sutarti/…), `chord-sanity`, `chord-test-all`, `sutarti`, `ensemble`, `cognition`, `cognition-ui` (no execution), LSP (dark — see D02 note) |
| PROD03 E-S execution conformance demonstrated | **PASS** | E2E01/E2E03/E2E06/E2E07/E2E09/E2E10/E2E12 all through `chord run`/`chorais run` |
| PROD04 E-N execution conformance demonstrated | **PASS (as gap identification)** | E-N executes only via registry-subject path; raw-spec CLI route governance-blocked X7G01 (E2E02/E2E05) — gap identified and evidenced |
| PROD05 E-A test-only reachability confirmed | **PASS** | Zero production callers (AD5-SYN); dead import `exec_scena.py:18`; placeholders `execution_engine.py:410-433` retained |
| PROD06 E-G test-only reachability confirmed | **PASS** | Zero production importers; `runtime_replay`/`replay_engine` zero production imports (§2) |
| PROD07 Accepted capability-to-entry-point mapping complete | **PASS** | §3 matrix column "Basis" maps each family to its entry point(s) |
| PROD08 User-facing output observable | **PASS (with gaps recorded)** | Typed outputs/exit codes/evidence artifacts observed for E-S core; E2E02/E2E08/E2E11 observability gaps recorded |
| PROD09 Governance admission preserved | **PASS** | X7G01 envelope gate, profile/posture gating, C-7a refusal all fire through CLI |
| PROD10 Refusal prevents unauthorised execution | **PASS** | Zero provider/tool calls in every refused run (X7G01 diagnostics: 0 executed nodes; C-7a: "refused before any participant executes") |
| PROD11 Canonical error identity preserved where required | **PASS** | Canonical codes + WS7 provenance in CLI output (E2E12) |
| PROD12 Provider/tool execution attributable | **PASS (tools partially)** | Provider attribution in stage metadata (`provider_metadata`) and live transport errors; tool invocation NOT CLI-reachable (CAP05 P2) |
| PROD13 Journal/replay acceptance demonstrated where commissioned | **PASS (as gap identification)** | Journal writes evidenced; CLI replay non-functional for CLI envelopes (E2E11) — gap identified per §7 rule |
| PROD14 Test-only acceptance claims identified | **PASS** | WS6-C alias demos (harness/mirror), E-A/E-G suites, `runtime_replay`, structural-only `test_bootstrap_governance_x881.py` — all classified TEST-ONLY DOMAIN in §3/§5 |
| PROD15 Surgical promotion plan prepared | **PASS** | §7 remediation schedule |
| PROD16 No accepted MVP capability silently omitted | **PASS** | Extras table in §3; every accepted family classified |

**PROD01..PROD16: 16/16 evidenced.**

---

## 5. E2E01..E2E12 end-user acceptance matrix (D06)

All fixtures executed from `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PROD-E2E/` with the repository venv. Authored inputs (`.chord`, `.json`) created only inside the evidence dir. Each fixture records: command, authored input, call path, attribution, governance decision, typed output, error classification, journal evidence, result, and production-vs-test classification.

### E2E01 — Authored Chord executed through production CLI — **PASS (with authored-example findings)**

- Command: `.venv/bin/python -m chord.cli run <file.chord>` (also `chorais run`).
- Positive fixture: `tests/fixtures/cluster/ws6b_cluster_downstream.chord` → EXIT 0, `termination_reason: normal_no_transitions`, typed accumulated outputs (`stage_Consume`, `stage_Deliberate`, `stage_ScenaOutputs`, `__ws3b_join_results__`), zero errors.
- Call path: chord parse → IR → bootstrap runner → DefaultRuntimeLoop (E-S).
- Attribution: `provider_metadata {provider: mock, model: default, invocation_count: 3}`.
- Governance: profile posture accepted; admission passed.
- Journal evidence: `chord run` wrote evidence JSON to `outputs/traces/<stem>-chord-<UTC>.json` (two artifacts captured in `e2e01/outputs/traces/`).
- Findings: `ensemble/onboarding/examples/example1_basic` and `example2_provider_persona` **FAIL** through the same CLI (`runtime.stage.invocations_unexecuted` — authored `tool` stages not executed); `ecosystem/blueprints` templates `simple-scena` and `capability-rich` **fail to parse** (stale grammar). Onboarding/blueprint authored examples are not production-conformant (Priority-B).
- Classification: **PRODUCTION-PATH**.

### E2E02 — Authored Scena executed through production CLI — **BLOCKED (governance-blocked by design)**

- Command: `.venv/bin/python -m chorais.cli.main exec-scena scena.json --json` with authored spec (`e2e02/scena.json`, `provider.integration` deterministic backend).
- Result: EXIT 0 presentation but `scena_result.status: "blocked"`; diagnostic `governance_blocked`, `error_code: runtime.governance.blocked`, `EvaluatorPipelineBlockedError`, code **X7G01** ("Missing governance_contract metadata"), phase envelope.
- Root cause (source): `chorais/runtime/scena_executor.py:476-500` — spec-only subjects keep the legacy evaluator gate with an **empty governance_contract**; registry-subject path requires a hub entry; **no CLI ingestion command exists** (`chorais --help` subcommand survey).
- Governance decision: REFUSED; provider calls: **zero**; outputs: `{}`.
- Classification: **PRODUCTION-PATH (fail-closed refusal)** — fixture BLOCKED, not simulated.

### E2E03 — Persona invocation with actual production provider binding — **PASS**

- Mock binding: ws6b persona stages via E-S through CLI — persona Echo consumed `${stages.Deliberate.selected.value}`; `persona: {name: Echo, version: 1.0.0}` attribution present.
- **Live binding**: `tests/fixtures/breakthrough/sky_blue.chord` via `chorais run` → EXIT 0, **real Ollama `gemma4:12b` HTTP invocation** through the CLI, real model answer captured (`sky_answer: "The short answer is that the sky is blue because of … Rayleigh scattering …"`), memory write acknowledged (`_sky_answer_memory_write`), `invocation_id` + `invocation_timestamp` + `replay_metadata_version` in output metadata.
- Classification: **PRODUCTION-PATH (live provider)**.

### E2E04 — Governed tool invocation — **REFUSED (fail-closed)**

- Command: `chord run` on `tests/fixtures/chorus/full.chord` (canonical tool fixture: `tool file_read(...)`, `tool json_validate(...)`, `tool answer_query(...)`, `provider_id: "intrinsic.local"`).
- Result: EXIT 1, canonical error `runtime.stage.invocations_unexecuted` — "Custom stage 'stage_ProcessInput' declares 1 invocation(s) that the runtime does not execute; authored execution semantics are not silently discarded".
- Identical refusal on both ensemble onboarding examples. No CLI-reachable authored tool invocation succeeds. ToolInvoker IS wired in production (`run_chord.py:836-837`) — the refusal is a declared-stage execution gap, not a missing component.
- Governance decision: fail-closed refusal; unauthorised execution: none.
- Classification: **PRODUCTION-PATH (refusal)**; capability classification CAP05 → P2.

### E2E05 — Assembly/DAG execution through an accepted production entry point — **PASS (Chord route) / BLOCKED (raw-spec E-N route)**

- **Chord assembly route**: `sky_blue.chord` assembly node `ask_ollama` executed through `chord run` as `stage_ask_ollama` (output metadata: `execution_status: success`, `input_schema_version: 1.0`, `invocation_id`, `replay_metadata_version: 1.0`) — production lowering via `chord/bootstrap/assembly_lowering.py:141,218` (`stage_{node_id}`). **This corrects the predecessor inventory's "Chord-assembly P3" claim.**
- **E-N raw-spec DAG route**: authored 3-node DAG (`e2e05/scena.json`, `depends_on` chains, `input_ref` propagation, `provider.integration`) → identical X7G01 governance block, zero nodes executed.
- Dormant `AssemblyExecutor` (E-A): unchanged, test-only.
- Classification: **PRODUCTION-PATH (Chord route) / PRODUCTION-PATH refusal (E-N route)**.

### E2E06 — Parallel execution and deterministic join — **PASS**

- Command: `chord run tests/fixtures/concurrency/aggregate_strategy_any.chord`.
- Result: EXIT 0, `termination_reason: normal_no_transitions`; `__ws3b_join_results__` for `Join` with `eligible_participants: ['Fan']`, `cancelled_keys: ['stage:stage_Alt']`, `completion_order_observed` — deterministic "any" join with slower-branch cancellation, through the CLI.
- Negative control: `aggregate_strategy_named.chord` → EXIT 1, canonical refusal `runtime.join.aggregate_named_strategy_unsupported` (C-7a: "refused before any participant executes") — fail-closed contract behaviour, zero participant execution.
- Classification: **PRODUCTION-PATH**.

### E2E07 — WS-3 reference and downstream binding — **PASS**

- ws6b via CLI: `stage_Consume : persona { Echo(question: "${stages.Deliberate.selected.value}") }` resolved; declared composition outputs carried typed values (`selected_value_type: string`, `dissent_available: false`, `arbitration_strategy: first_non_empty`, `non_selected: ['Skeptic']`).
- Classification: **PRODUCTION-PATH**.

### E2E08 — WS6-C multiple-output and alias addressing — **FAIL via CLI (harness-only conformance)**

- Command: `chord run tests/fixtures/cluster/ws6c_cluster_live.chord`.
- Result: EXIT 1, `runtime.stage.agreement_not_reached` — cluster `stage_Deliberate` did not reach `unanimous_agreement` over `verdict`; `eligible_participants: []` although all three personas completed (harness-wired live-provider expectations unmet by CLI).
- WS6-C alias-binding demos (`tests/unit/test_ws6c_alias_binding.py`) execute chord source through a mirror harness with executor spies (`run_e2e_mirror`, `_ArgsSpyPersonaExecutor`) — **TEST-ONLY DOMAIN** classification for that evidence; they are not CLI-reachable fixtures.
- Classification: **PRODUCTION-PATH attempt (FAIL)** + TEST-ONLY DOMAIN component evidence. CAP12 → P2.

### E2E09 — WS6-D three-mode collective execution — **PARTIAL (equal_voice demonstrated; cce_only/both not CLI-exercised)**

- Authored `e2e09/ws6d_equal_voice.chord` (authored in evidence dir): `collective_decision { mode: "equal_voice", equal_voice { procedure: majority_agreement, decision_field: verdict }, conflict_resolution { strategy: fail_explicit } }`, two personas, mock provider.
- Result: EXIT 0, `normal_no_transitions`; agreement machinery executed (decision_field/dissent/abstain evaluated; participants evaluated for structured output; `ineligible_participants: {…: 'no_structured_output'}` because the mock provider emits no structured decision field).
- `cce_only` and `both` modes were not exercised through the CLI in this audit (CCE-integrated fixtures are component-scope).
- Classification: **PRODUCTION-PATH (partial)**. CAP13 → P2.

### E2E10 — Governance refusal with zero unauthorised provider calls — **PASS**

- Refusal 1 (CLI-observable, zero calls): `exec-scena` X7G01 envelope governance block (E2E02/E2E05) — diagnostics show 0 executed nodes, 0 provider calls.
- Refusal 2 (CLI-observable, zero participant execution): C-7a `runtime.join.aggregate_named_strategy_unsupported` (E2E06 negative control) — "refused before any participant executes".
- Refusal 3 (structural): ws5a profile-resolution refusal at IR build (EXIT 1 before execution).
- Recorded limitation: persona-allowlist governance refusal (X9.E002, `refused_before_provider_execution=True`) remains **harness-only** — no authored refusal vocabulary (RC-WS5A-P-1; ws5a/ws5b/ws6a refusal fixtures all require runtime allowlist narrowing in the test harness).
- Classification: **PRODUCTION-PATH**.

### E2E11 — Accepted-output journalling and recorded replay — **BLOCKED (CLI replay disconnect)**

- Journalling half: `chord run` writes deterministic evidence JSON per run (`e2e01/outputs/traces/…`, 2 artifacts); `chorais run --envelope-out` writes `envelope.json` (keys: `execution_result`, `metadata`). EMR journal remains in-memory execution-scoped (`accepted_output_journal.py:17-19`; S-2 durable persistence RESERVED) — **no CLI command reads or writes the EMR journal**.
- Replay half — three distinct CLI failure modes observed:
  1. ws6b envelope (map-form providers `provider_id:`): `chorais run --mode replay --envelope-in envelope.json` → **unhandled `ProviderHydrationError` traceback** (`chorais/runtime/hydration.py:947`): "provider 'mock-llm' map form requires a 'provider' (or chord-authored 'backend') key".
  2. sky_blue envelope (block-form `backend: "ollama"`): replay → `ProviderHydrationError`: "provider 'ollama' is not available at runtime" — the replay pipeline hub (`chorais/cli/runtime_cli.py:145-170`) registers **only** `openai-gpt4` and `google`.
  3. Authored probe with CLI-registered backend (`e2e11b/replay_probe.chord`, `primary: { backend: "openai-gpt4" }`): new run EXIT 0 with envelope, replay → **replay eligibility rejection**: envelope "missing required metadata: envelope_id; scena_name; scena_version; provider_resolution_hash; persona_resolution_hash; safety_resolution_hash; resource_resolution_hash; transition_graph_hash; envelope_construction_hash; envelope_determinism_hash; lineage_id; lineage_chain; origins; conflicts; inheritance_traces; governance_posture" — the E-S new-mode envelope carries none of the 17 replay-required keys.
- Root cause: `chorais run` new mode (E-S bootstrap loop) and `--mode replay` (I.1–I.4 hydration pipeline via `runtime_cli.py:373-395`) are **different pipelines**; the envelope written by the accepted execution path is not consumable by the CLI replay command. This resolves the inventory's UNVERIFIED item: new-mode minimal envelopes do NOT pass eligibility.
- Governance decision: replay eligibility refusal is itself fail-closed (good), but the net capability is BLOCKED for end users.
- Classification: **PRODUCTION-PATH (BLOCKED)**. CAP15 → P2 with Priority-A-relevant finding PB-1.

### E2E12 — Error/termination evidence and user-visible diagnostics — **PASS**

- Live transport failure: `chord run tests/fixtures/breakthrough/sky_blue_unknown_model.chord` → EXIT 1, canonical error `runtime.tool.invocation_failed` ("Ollama production transport request failed: HTTP Error 404: Not Found") with full WS7 provenance metadata: `ws7_causal_reference: "error-origin:provider:runtime.tool.invocation_failed:made_up_model"`, `ws7_origin_subsystem: "provider"`, `ws7_original_*` carriage, nested typed error envelope — user-visible in CLI JSON output.
- Authored-semantics refusal: `runtime.stage.invocations_unexecuted` (E2E01/E2E04) — canonical code, message, metadata, origin `stage_executor`.
- Termination evidence: `termination_reason: unhandled_error` with full `observability_report` (routing decisions, logical times, stage metrics) in every failing run.
- Classification: **PRODUCTION-PATH**.

### E2E matrix summary

| Fixture | Result | Classification |
|---|---|---|
| E2E01 | PASS (onboarding/blueprint examples fail — recorded) | PRODUCTION-PATH |
| E2E02 | BLOCKED (X7G01 fail-closed) | PRODUCTION-PATH |
| E2E03 | PASS (incl. live provider) | PRODUCTION-PATH |
| E2E04 | REFUSED (fail-closed) | PRODUCTION-PATH |
| E2E05 | PASS chord route / BLOCKED raw-spec route | PRODUCTION-PATH |
| E2E06 | PASS (+ fail-closed negative) | PRODUCTION-PATH |
| E2E07 | PASS | PRODUCTION-PATH |
| E2E08 | FAIL via CLI | PRODUCTION-PATH + TEST-ONLY DOMAIN |
| E2E09 | PARTIAL (equal_voice) | PRODUCTION-PATH |
| E2E10 | PASS (zero unauthorised calls) | PRODUCTION-PATH |
| E2E11 | BLOCKED (replay disconnect) | PRODUCTION-PATH |
| E2E12 | PASS | PRODUCTION-PATH |

No fixture was simulated. BLOCKED fixtures are recorded as BLOCKED.

---

## 6. Governance and replay compatibility (D07)

- **Governance**: admission gates are active on all production paths (profile/posture at IR build; envelope evaluator on E-N; composition contracts on E-S joins). Refusals carry canonical codes and produce zero unauthorised provider calls (E2E10). The refusal-vocabulary limitation (RC-WS5A-P-1) is retained. One Priority-B observation: `chorais governance analyze` reports `status: "violated"` (0 approved / 1 rejected, confidence 0.0) for `ws6b_cluster_downstream.chord`, which executes cleanly through the same CLI — an analysis-vs-execution consistency gap requiring investigation (not a conformance failure of the runtime gate).
- **Replay**: the CLI replay command is fail-closed but cannot consume CLI-produced envelopes (E2E11). Component replay machinery (`chorais/execution/runtime_replay.py`, WS6C-M5 collective EMR replay) remains TEST-ONLY DOMAIN and is not counted as production replay acceptance. The historical failing tests (M7 pin 22/23, DS18 stale-manifest) remain recorded failures — untouched per preservation authority.

---

## 7. Priority-A blocker register (D08)

Per commission §6, Priority-A = capabilities explicitly accepted as delivered but unavailable through all authorised production entry points. Each blocker returns all twelve §9 fields.

### PB-1 — CLI recorded replay of journalled executions (CAP15 / E2E11)

1. **Capability + acceptance instrument**: accepted-output journalling and recorded replay; accepted through WS-7 M1/M3 (journal-backed evidence), WS6C-M5 (collective EMR replay), and the CLI replay surface itself (`chorais run --mode replay --envelope-in`, documented in `--help`).
2. **Production-path gap**: the envelope produced by the accepted E-S execution path fails replay eligibility (missing all 17 required metadata keys) and the replay hydration pipeline rejects provider configurations the new-mode path accepts (map-form without `provider`/`backend` key → unhandled traceback; unregistered backends → hydration error). No user can replay a journalled CLI execution today.
3. **Proposed destination**: E-S/`chorais run` pipeline — extend the E-S envelope writer to emit the replay-required metadata block, and align replay hydration provider resolution with new-mode provider registration.
4. **Exact source files**: `chorais/cli/runtime_cli.py` (envelope eligibility + hub), `chorais/runtime/hydration.py:947` (provider map contract), `chord/bootstrap/run_chord.py` + `chorais/cli/runtime_cli.py` envelope construction, candidate `chorais/runtime/execution_envelope` construction sites.
5. **Minimum diff**: additive envelope metadata emission on the E-S envelope writer (17 keys) + replay-hydration provider-resolution parity shim (map-form `provider_id` acceptance). No behavioural change to execution selection.
6. **Governance implications**: none to admission gates; replay eligibility remains fail-closed.
7. **Replay implications**: this IS the replay capability; changes must preserve recorded-replay determinism contracts (M3 digest-protected evidence).
8. **Acceptance fixtures**: E2E11 re-run for all three failure modes + existing replay component suites.
9. **Regression population**: EMR journal/replay suites, WS7-M1/M3 evidence suites, CLI runtime suites, XM8 lockdown.
10. **XM8 impact**: potential drift on `runtime_cli.py`/`hydration.py` if locked (to be checked at remediation commission open); no manifest edit authorised.
11. **Standing-pause requirement**: none identified (no provider-path behavioural change; replay hub registration is runtime CLI surface — verify against Pause #6 at remediation open).
12. **Recommended remediation commission**: dedicated CLI-replay-integration implementation commission (post-Instrument-1 adjudication).

### PB-2 — Authored tool invocation not CLI-executable (CAP05 / E2E04)

1. **Capability + acceptance instrument**: tool invocation; accepted capability family (WS-2-era tool contracts; ToolInvoker production wiring `run_chord.py:836-837`).
2. **Production-path gap**: every authored scena-stage `tool` invocation through the CLI is refused fail-closed (`runtime.stage.invocations_unexecuted`). No authored CLI-reachable tool invocation exists.
3. **Proposed destination**: E-S stage executor (execute authored tool invocations through the wired ToolInvoker) **or** explicit Authority deferral of authored tool-stage execution to WS-LE.
4. **Exact source files**: `chorais/runtime/stage_executor.py` (invocation execution path — currently refuses), `chord/ir/builder.py` (XM8-locked: authored invocation carriage), `chord/bootstrap/run_chord.py` (ToolInvoker wiring).
5. **Minimum diff**: stage-executor path to execute declared tool invocations via the existing ToolInvoker with governance admission — bounded to the invocation-execution seam.
6. **Governance implications**: tool invocation must pass the same admission gates as provider invocation; refusal must remain fail-closed.
7. **Replay implications**: tool invocations must be journalled like provider invocations for replay parity.
8. **Acceptance fixtures**: E2E04 re-run (chorus/full.chord must execute or refuse-with-new-contract), onboarding examples re-run, tool component suites.
9. **Regression population**: stage-executor suites, chord IR suites, onboarding/blueprint conformance.
10. **XM8 impact**: `chord/ir/builder.py` is XM8-locked — **invocation carriage must not require IR-shape change**, or the remediation commission must include an XM8 preservation proposal.
11. **Standing-pause requirement**: none identified.
12. **Recommended remediation commission**: decision-first: Authority adjudication whether authored tool-stage execution is MVP scope (then implementation commission) or WS-LE deferred (then P5 reclassification + onboarding-example repair).

**Authority adjudication requested on both PB-1 and PB-2.** No promotion or implementation is undertaken by this audit.

---

## 8. Surgical promotion schedule (D09) — smallest seams only

| Seam | Files | Change shape | Gate |
|---|---|---|---|
| S-CLI-REPLAY | `chorais/cli/runtime_cli.py`, `chorais/runtime/hydration.py`, E-S envelope writer | Additive metadata emission + provider-resolution parity shim | PB-1 remediation commission |
| S-TOOL-STAGE | `chorais/runtime/stage_executor.py` (+ `run_chord.py` wiring reuse) | Execute authored tool invocations via existing ToolInvoker behind admission gate | PB-2 adjudication then commission |
| S-SCENA-SUBJECT | `chorais/cli/exec_scena.py`, `scena_executor.py:476-500` | Spec-only governance posture decision (Authority question already recorded in source) | Requires Authority decision; not a promotion |
| S-WS6C-CLI-FIXTURE | evidence-only | Repair/stabilise a deterministic WS6-C CLI fixture OR record harness-only conformance as accepted posture | Priority-B |
| S-EXAMPLES | evidence-only (authored example repair would touch `ensemble/`, `ecosystem/` sources) | Onboarding/blueprint example repair or deprecation notice | Priority-B, XM8 check first |
| S-GOV-ANALYZE | `chorais/cli/chord_runner.py` governance analysis path | Investigate violated-vs-clean inconsistency | Priority-B |
| S-SUTARTI-PROVIDER | `sutarti/cli/main.py:196-213`, `sutarti/runtime/core.py:296-303` | Consume or remove recorded-but-unused `--provider` flag | Priority-B |

**No general execution-engine refactor is proposed.** E-A and E-G remain untouched (E1 disposition per AD-5 synthesis).

---

## 9. Certified-surface and standing-pause assessment (D10)

- No certified surface was modified during this audit (zero product-source edits; evidence-dir authored inputs only).
- Candidate surfaces for any authorised remediation are listed in §8; each would require its own certified-surface approval and XM8 membership check at commission open. `chord/ir/builder.py` and `chord/ir/normalizer.py` are confirmed XM8-locked (§2).
- Pause #6 (provider-path authority): the replay-hub parity shim (PB-1) touches provider *registration in the CLI replay pipeline*, not provider request construction; flagged for explicit Pause #6 review at the PB-1 remediation commission open. No exception sought or granted here.
- All thirteen standing pauses remain binding. FCQR statuses unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED). WS-LE unified, post-WS-7, unopened. Instrument 2 (W7-M5) NOT issued.

## 10. Residual qualifications (D11)

1. `cognition run` (ADR-0092 bridge) was smoke-classified from the inventory (deterministic backends; the only CLI with `--provider/--model`) but was not E2E-exercised in this audit round; its trace-artifact writing (`cognition_integration.py:1000-1007`) is inventory-sourced.
2. `chorais web` / `chorais-web` (deprecated) and `presence` were not exercised (out of MVP acceptance scope per instruments).
3. LSP execution ships dark (`lsp/scena_handlers.py:55-65` → E-N, instantiated only by tests; Zed extension stub disabled `editors/zed/chord/lsp/config.json:2-8`) — recorded, not a blocker (no accepted MVP instrument claims LSP execution as delivered).
4. WS6D-D5 multiround deliberation and D2 lexical runtime contracts were not separately CLI-exercised (component-accepted; P2).
5. The E2E09 equal_voice probe evaluated agreement machinery but reached no collective decision (mock output unstructured) — mode semantics beyond machinery-actuation were not CLI-verified.
6. Live-provider evidence relies on the configured Ollama endpoint (`192.168.68.86:11434`, models `gemma4:12b`/`gemma4:26b` observed via `/api/tags`); no model substitution was performed (DP-7-A baseline preserved).

## 11. Final recommendation (D12)

1. **Adjudicate PB-1 and PB-2** (§7). PB-1 (CLI replay integration) is the highest-value end-user gap: journalling works, replay is disconnected — a bounded additive remediation commission is ready to draft. PB-2 requires a scope decision (MVP execution vs WS-LE deferral) before any implementation.
2. **Do not authorise automatic promotion.** Every proposed change is a bounded seam (§8) requiring its own commission, certified-surface approval, and XM8 check.
3. **Record the Priority-B register** (onboarding/blueprint example conformance, WS6-C CLI fixture, governance-analyze consistency, sutarti `--provider` flag, raw-spec scena posture Authority question) for disposition at the WS-7 checkpoint or a small evidence commission.
4. **Retain AD-5 convergence as post-WS-7 scope** (per AD5-SYN SYN-DR-9); this audit's corrections (assembly-lowering P1; replay/test-only classifications) feed the convergence design handover but change none of its architectural verdicts.
5. **Hold W7-M5** pending this return's adjudication and Instrument 2 issue, per the commission's entry conditions.
6. **Audit verdict**: the MVP's accepted core is production-conformant and end-user observable through the chord CLI (including live provider execution), with two Priority-A blockers (PB-1, PB-2) requiring Authority adjudication, and no unexplained drift, no source modification, and no governance weakening.

---

**Evidence directory**: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PROD-E2E/` (e2e01, e2e02, e2e03, e2e04, e2e05, e2e06, e2e06b, e2e08, e2e09, e2e10*, e2e11, e2e11b — all raw CLI outputs retained).

**Zed stop**: this report completes the evidence-only audit. STOPPED before behavioural promotion, before any remediation implementation, and before W7-M5.
