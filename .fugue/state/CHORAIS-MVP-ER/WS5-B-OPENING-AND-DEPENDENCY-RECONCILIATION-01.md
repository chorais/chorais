# WS5-B Opening and Dependency Reconciliation — 01

**Workstream:** CHORAIS-MVP-ER-01-WS-5, Phase WS5-B (Parallel Persona Participation)
**Governing instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01.md`)
**Executor:** Zed **Authority:** figurativelycthulhu
**Date:** 2026-12-15
**Classification:** Mandatory WS5-B0 entry-gate opening record (commission §3; deliverables B-D1, B-D2, B-D3, B-D4)
**Status:** RETURNED FOR AUTHORITY — behavioural implementation remains OPENING-GATED

---

## 1. Opening determination

**PASS WITH CONDITIONS.**

All B0-01..B0-15 entry requirements are evidenced below. The single condition is the commission's own opening rule (§2): **behavioural implementation SHALL commence only after WS5-B0 passes and any required certified-surface determinations have been issued.** Four XM8-pinned surfaces require modification to realise Level-I persona rows and Level-S join-result binding (§6 schedule). No certified-surface authority is assumed; the Executor requests the narrow per-surface determination before touching any pinned file.

No code was modified during B0. All investigation was read-only.

## 2. B0 checklist results (B0-01..B0-15)

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| B0-01 | Tranche OPEN AND ACTIVE | PASS | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — CHORAIS-MVP-ER-01 OPEN AND ACTIVE; WS5-B formally opened upon issue of the commission (recorded additively) |
| B0-02 | WS5-A closure and accepted R4 baseline | PASS | `AUTHORITY-CHORAIS-MVP-ER-01-WS5A-FINAL-CLOSURE-CONFIRMATION-01` (programme history): T10 PASS; CL-A01..A12 12/12; WS5-A ACCEPTED AND CLOSED WITH CARRIED CONCERNS; R4 RUNTIME-REALISED (no R5); accepted single-persona execution contract = mandatory WS5-B foundation |
| B0-03 | Repository HEAD and working-tree state | PASS | HEAD `bc193f17` (ws5a closure commit); working tree: the WS5-B commission record (untracked, intended) + known web-static noise and `.fugue/work/` legacy population (NEVER staged). No source modification |
| B0-04 | Current XM8 manifest and pinned digests | PASS | `tests/fixtures/mvp/lockdown_manifest.json` digest `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`, membership 398. Independently recomputed digests: `persona_executor.py` `f0588c91…` MATCH; `effective_builder.py` `81ea7c10…` MATCH; `stage_executor.py` `d9390b09…` MATCH; `run_chord.py` `1280925b…` MATCH; `runtime_loop.py` `0b4dacd9…` MATCH; `context_builder.py` `ca172512…` MATCH; `scena/ast.py` `3363393a…` MATCH; `chord/ir/builder.py` `ec025cb0…` MATCH. **Zero drift** |
| B0-05 | WS-4 coordination and participant contracts inspected | PASS | §4 below (coordinator, Level-I, Level-S machinery) |
| B0-06 | WS5-A persona dispatch and governance inspected | PASS | §5 below (full `_execute_persona_stage` read) |
| B0-07 | R-17 dependency review | PASS | §7 (B-D2) |
| B0-08 | C-7b reconsideration | PASS | §8 (B-D3) — recommendation: EXISTING CONTRACT SUFFICIENT WITH CONDITIONS |
| B0-09 | Certified and excluded implementation surfaces | PASS | §6 (B-D4) — proposed schedule returned |
| B0-10 | Thirteen standing pauses reviewed | PASS | Inventory per Standing-Pauses Review SP-01..SP-08 (13 RETAIN · 0 LIFT, `active-tranche.md` §367-368). Operative effects for WS5-B: no cluster cognition/consensus; no grammar/parser/System Probe change; no XM8 manifest modification without Authority; no new provider transport; no provider/model authoring language; no CIET IOValidator redesign; no frozen tool-layer work (R-27/RC-WS5A-TOOL-BINDING-01); no WS-6; no remote push; no full tutorial generation; Runtime Resilience (RC-WS3D-1) excluded; ECOS-J items excluded; FCQR destinations preserved |
| B0-11 | Permitted implementation surface schedule | PASS | §9 (phased schedule; contingent surface flagged) |
| B0-12 | Grammar/parser invariance | PASS | `chord/grammar/Chord.g4` is NOT XM8-pinned (digest on disk `bdd3f557…`, recorded here; no manifest entry). No grammar change is authorised or required by the proposed schedule; the Level-I/Level-S persona surfaces operate entirely within existing `> parallel` qualifier semantics (`_extract_parallel_qualifier`, `chord/ir/builder.py` L1534) |
| B0-13 | Targeted regression baseline | PASS | §10 — all targeted populations green at the pre-implementation baseline |
| B0-14 | Evidence and recording locations | PASS | §11 |
| B0-15 | Authority decision inputs returned | PASS | §6 (certified-surface request), §7 (R-17), §8 (C-7b), §12 (persona materialisation direction) |

## 3. Scope of the commissioned capability (B0-05 context)

WS5-B establishes that Chord-authored personas participate in the accepted WS-4 parallel coordination model, consuming the WS5-A persona-execution contract as a mandatory foundation. Reuse-only boundaries restated from the commission: existing `ParallelCoordinator` consumed (not replaced); no new join strategy; no persona-specific result resolver or second binding namespace; eligible persona results enter the existing WS-3 `joins.` reference model; failed/refused/abandoned/late participants never become successful selected values; refusal attributable to the actual authored persona.

## 4. WS-4 machinery inventory (read-only, code-cited)

### 4.1 Coordinator (`chorais/runtime/parallel_coordinator.py` — NOT XM8-pinned)

- `Participant(key, authored_order, work, deadline_s)` (L261-269); `ParticipantOutcome(status ∈ succeeded|failed|refused, outputs, errors, events, native_result, metadata)` (L236-257). `timeout`/`abandoned` are coordinator-assigned (closed vocabulary).
- `ParticipantRecord` (L273-283) with `post_join` / `drain_expired` straggler flags.
- `JoinResult` (L298-310): status, strategy, quorum_n, merged_outputs, records, winner, errors, join_evidence, decision_kind, timeout_partial.
- Strategy deciders (L317-401): `all` / `first` / `any` / `named` / `quorum_<n>` via `parse_strategy` (L112-152); `assert_quorum_attainable` (L155-163); timeout modes continue/partial/freeze (L170-227).
- `join` (L458-627): fan-out in authored order; per-participant deadlines → participant-terminal timeout under `continue` (work keeps running, becomes drain straggler); `partial` completes with the successful subset (unfinished = abandoned post-join evidence); `freeze` fails the stage loudly. Decision-time RUNNING stragglers are marked ABANDONED (`_build_result` L876-885) and are never aggregated.
- **Eligibility** (`_aggregated_keys` L805-827): FIRST/ANY aggregate the winner only; ALL aggregates everyone terminal before the decision; NAMED/QUORUM aggregate only SUCCEEDED decided-terminal participants. Failure attribution (D3 §5) aggregates every decided-before-decision participant failure; post-join stragglers stay evidence-only.
- Join evidence (`_build_evidence` L1039-1094) preserves merge_order/winner/records — identities reconstructable from keys.

### 4.2 Level-I block fan-out (`chorais/runtime/stage_executor.py::_execute_parallel_block_stage`, L1550-1862 — XM8-pinned `d9390b09…`)

- Rows from `config.parallel_invocations`. **PA-21 interception (L1569-1605): any row with `kind != "tool"` → loud `runtime.stage.invocations_unexecuted`; persona rows currently FAIL LOUDLY here.** No tool rows → `runtime.stage.parallel_block_empty`.
- Participant keys `tool:<target>#<index>`; author-facing output key = bare target when unique else `<target>#<index>` (`pid_by_participant_key`).
- Per-participant forked `RuntimeState` (L1748-1757); `_parallel_tool_work` (L1927+) builds work callables.
- Post-join: `WS4_JOIN_EVIDENCE_KEY` → stage_locals (L1840); **`_ws3b_record_join_results` (L1864-1925)** records the `joins.` population under `WS3B_JOIN_RESULTS_KEY`, keyed by join_id; eligibility EXCLUSIVELY from join evidence (merge_order ∪ winner); failed/refused/abandoned/post-join stay evidence-only, never selected. **Called only at the Level-B locus today.**
- Level-I NAMED deferred-explicit refusal (L1640-1660, `runtime.join.named_required_set_unresolvable`); quorum-attainable check; timeout resolution.

### 4.3 Level-S deferred fan-out (`chorais/runtime/runtime_loop.py` — XM8-pinned `0b4dacd9…`)

- Marker: stage with `execution_parallel` config and no `parallel_invocations` (L360-364). `> parallel` qualifier carriage: `parallel_mode` → `execution_parallel`; `parallel_actions` → `parallel_invocations` block (`chorais/scena/ast.py` L483-497, pinned `3363393a…`; `_extract_parallel_qualifier`, `chord/ir/builder.py` L1534-1598, pinned `ec025cb0…` — with a documented fallback that treats stage-body invocations as parallel actions in the workaround parse shape; this is the R-17 authoring-form crux, §7).
- Deferred markers buffered in `deferred_stage_ids`, flushed at the first non-deferred stage; loud guards: ambiguous join composition (`scena.materialisation.ambiguous_join_composition`), deferral crossing termination, missing wait targets (`scena.materialisation.wait_target_not_parallel`), wait_for+non-named ambiguity, aggregate+NAMED refusal (C-7a), empty-scope validations.
- `_flush_deferred_participants` (L842-1131): the work callable calls `self.stage_executor.execute(context, plan, state=fork, stage_id=deferred_stage_id)` — **stage-kind agnostic, so a persona stage marked `execution_parallel` already routes through the WS5-A persona dispatch** (`stage_type == "persona"` → `_execute_persona_stage`, `stage_executor.py` L544-545). Status mapping: success→succeeded, errors starting `runtime.policy.`→refused, else→failed (L1051-1074). Participant keys `stage:<sid>`; outputs keyed `stage:<deferred_stage_id>` → `accumulated_outputs`.
- **Identified gap: `_ws3b_record_join_results` is NOT called at the Level-S flush locus** — the `joins.` root is populated only for Level-B block joins. Level-S join-selected persona-result binding (PP-16 / gate WS5-B6) requires this recording at the flush locus.

### 4.4 Governance interaction (`chorais/runtime/context_builder.py`, pinned `ca172512…`, L202-215)

Tool-allowlist registration (WS3-B SP-B) covers **tool** rows in both `invocations` and `parallel_invocations`. Persona rows are NOT tool-allowlist entries: persona provider admission follows the accepted WS5-A path (`config.provider_id`/`model_provider_id` or governed default binding, admission envelope, refusal before provider execution). **No `context_builder.py` change is proposed or expected.**

## 5. WS5-A persona dispatch inventory (B0-06)

`_execute_persona_stage` (`stage_executor.py` L588-920): exactly-one persona invocation row; carriage `__ws5a_authored_persona__` mandatory (loud `authored_persona_missing` / `_invalid` otherwise); cognition/config carriage fidelity checks; provider resolution precedence (`config.model_provider_id`/`provider_id` → governed default binding → loud `runtime.policy.provider_missing`, PR-05; the literal `"default"` alias is never passed as provider identity); `io_schema` plan prepared fail-closed BEFORE provider dispatch; WS-3 marker resolution via `_ws3a_resolve_authored_container` (SF-4); governance envelope (`_ws5a_persona_governance_metadata`); persona-attributed provenance (authored identity, provider, model, governance, status); delegation to the existing `PersonaExecutor`; refusal/failure classification with admission codes (`refused_before_provider_execution`); PM-18 opaque-text fallback (no io_schema → `outputs.output` raw text) vs `_ws5a_materialise_persona_result` (parse_leading_json fail-closed → CIET `IOValidator` reuse → `structured` envelope).

`PersonaExecutor` (`chorais/runtime/persona_executor.py`, pinned `f0588c91…`, UNCHANGED): provider invocation → `PersonaResult(output=raw provider text, provider_metadata, logs, memory_written, safety_violations)`; metadata materialisation (`metadata["persona"]`, `metadata["runtime"]` with provider/model); governance envelope ingress at the delegation-authorised seam only.

## 6. Certified-surface schedule and permitted-modification proposal (B-D4; B0-09)

The WS5-A certified-surface exception does **not** extend automatically. The Executor proposes the following narrow schedule and requests a per-surface Authority determination. All four primary surfaces are XM8-pinned → each requires an interim drift-ledger row and the eventual re-freeze request (separate Authority).

| # | Surface | Current pin | Proposed modification | Justification |
|---|---|---|---|---|
| 1 | `chord/ir/effective_builder.py` | `81ea7c10…` | Extend persona carriage to `parallel_actions` persona rows — removal of the PA-21 deliberate exclusion, **retaining loudness for unsupported kinds and for zero/multi persona matches**; reserved-key collision checks preserved | Level-I persona rows cannot reach the persona dispatcher without the authored-persona carriage; the exclusion is explicitly documented as WS5-B scope ("parallel persona participation is WS5-B scope", L3402-3405) |
| 2 | `chorais/runtime/stage_executor.py` | `d9390b09…` | Extend `_execute_parallel_block_stage` to dispatch persona-kind rows as participants through the existing PersonaExecutor machinery (admission, provenance, materialisation), replacing the loud PA-21 refusal **for persona rows only**; memory/cluster/custom rows remain loud; participant keys extended per the existing `pid_by_participant_key` convention | Commission §6.1: parallel persona participants reuse the WS5-A pathway; no second persona executor; PP-01..PP-04 |
| 3 | `chorais/runtime/runtime_loop.py` | `0b4dacd9…` | Call the existing `_ws3b_record_join_results` at the Level-S flush locus so `joins.` binding works for deferred joins; no coordinator, strategy or status-mapping change | PP-16 / gate WS5-B6; reuses the Level-B recording contract verbatim (no second binding mechanism) |
| 4 | `chorais/scena/ast.py` and/or `chord/ir/builder.py` | `3363393a…` / `ec025cb0…` | **CONTINGENT — to be verified empirically at implementation start before any edit**: whether an authored Level-S persona stage (`stage P : persona > parallel` with a persona invocation row) materialises as a Level-S marker stage (persona row retained as the stage's invocation) or is swallowed into a Level-B block by the `_extract_parallel_qualifier` body fallback. If the latter, the smallest materialisation correction that preserves marker-vs-block semantics for existing tool compositions | R-17 Level-S realisation requires an authorable Level-S persona participant form; no new syntax is proposed — this is carriage semantics within the existing `> parallel` qualifier |
| — | `parallel_coordinator.py` | NOT pinned | **ZERO changes proposed.** Coordinator semantics changes are a commission §18 stop condition | Coordinator is already persona-agnostic |
| — | `run_chord.py`, `persona_executor.py` | `1280925b…` / `f0588c91…` | **UNTOUCHED.** `run_chord.py` receives persona dispatch through the accepted SF-3(b) injection; the executor is delegation-only | WS5-A foundation preserved |
| — | New fixtures, tests, docs matrices | unpinned | Additive only | Commission §§9, 14 |

**Excluded surfaces (no modification under any WS5-B authority):** grammar/parser/System Probe; provider registry and transports; CIET-owned validation (`cognition.io.validator`, `structured_consumption.py` observational semantics); frozen tool-layer contracts (R-27); `context_builder.py` governance/tool-allowlist surfaces; frozen request/response contracts.

## 7. R-17 dependency review (B-D2)

**Authoritative description preserved verbatim** (`MVP-RESIDUAL-CONCERNS-REGISTER-01.md` R-17): *"Tool rows inside a `> parallel` stage body become a Level-B `parallel_invocations` block — deferred Level-S participants cannot carry tool work under existing `_extract_parallel_qualifier` behaviour; real-subprocess timing proven at Level-I only."* Origin RC-FCP-1A D16 residual 6; status OPEN; owner CHORAIS-MVP-ER-01; destination WS-5 dependency review; closure authority = Authority determination.

**Reconciliation with the WS5-B commission:** the commission §4.1 directs WS5-B to address "the remaining Level-S parallel-persona obligation" — persona participant work at Level-S. R-17's literal recorded description concerns Level-S **tool** work. Both share one structural root: the `> parallel` qualifier's marker-vs-block materialisation means a deferred Level-S participant cannot carry stage-body work (body rows become a Level-B block, or the marker-only stage is work-empty — the proven Level-S participants in `tests/fixtures/concurrency/parallel_fanout.chord` are empty custom stages).

**WS5-B dependency-review findings:**

1. The Level-S flush work callable is stage-kind agnostic — a persona stage that reaches the flush as a deferred participant routes through the accepted WS5-A persona dispatch without new plumbing (§4.3). The capability gap is therefore **authoring-form carriage**, not execution machinery.
2. Realising Level-S persona participation (commission scope) does not by itself author Level-S **tool** work. Whether the contingent surface-4 correction (§6) resolves the shared materialisation root such that R-17's tool-work description is also satisfied is an implementation-time determination, to be reported at WS5-B acceptance.
3. **R-17 remains OPEN through WS5-B.** The Executor will recommend closure only if the complete accepted Level-S requirements (commission §4.1 capability list — participant-qualified identity, authored identity preservation, result attribution, join eligibility, governance admission, failure/refusal, timeout/cancellation, deterministic replay) are demonstrated by end-to-end evidence, **and** will separately report the disposition of R-17's original tool-work description. No automatic closure is authorised.

## 8. C-7b reconsideration report (B-D3)

**Authoritative description preserved verbatim** (`MVP-RESIDUAL-CONCERNS-REGISTER-01.md` R-09): *"No expected-participant-set contract — an ambient deferred participant is attributed in evidence but cannot be validated against an authored expectation; no such contract exists in the language/runtime."* Status OPEN, DEFERRED; owner FCQR Stream G; bound to RC-FCP-1B; no new named-scope syntax without authority.

**The commission's seven mandatory questions, each answered against code:**

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | Can the expected participant population be determined from accepted Chord source? | **YES** | Level-I: the authored `parallel_invocations` row list (static, per-stage, with target + index). Level-S: the set of plan stages carrying the `execution_parallel` marker (static, discoverable from the plan before any execution) |
| 2 | Can an unexpected participant enter a join? | **NO** | Participants are constructed exclusively from authored rows/marker stages; the coordinator fans out only over constructed `Participant` objects (`join` L490-503); there is no ambient entry point into `join` |
| 3 | Are missing participants detected? | **YES** | ALL: join fails unless every participant terminal-succeeded; NAMED: unresolvable required names fail loudly BEFORE fanout (`runtime.join.named_required_set_unresolvable`, stage_executor L1640-1660); wait targets that never defer refuse before fanout (`scena.materialisation.wait_target_not_parallel`); quorum-attainable precheck |
| 4 | Are abandoned participants distinguished? | **YES** | First-class `STATUS_ABANDONED` + `post_join`/`drain_expired` flags (`ParticipantRecord` L273-283; `_build_result` L876-885); decision-time RUNNING stragglers are marked abandoned; late completions become post-join evidence only |
| 5 | Can participant identities be reconstructed from join evidence? | **YES** | `join_evidence` carries merge_order, winner and per-participant records keyed `tool:<target>#<index>` / `stage:<sid>`, with the Level-I author-facing mapping (`pid_by_participant_key`) |
| 6 | Are selected results restricted to eligible participants? | **YES** | `_aggregated_keys` (L805-827): only SUCCEEDED decided-terminal participants aggregate under every strategy; `_ws3b_record_join_results` derives `joins.` eligibility exclusively from join evidence; failed/refused/abandoned/post-join never selected |
| 7 | Is additional authoring syntax genuinely necessary? | **NO** | The expected participant set IS the authored row/marker population; every gap above is closed by existing loud failures and evidence-derived eligibility. No expected-participant-set syntax is required for parallel persona participation |

**Recommendation: EXISTING CONTRACT SUFFICIENT WITH CONDITIONS.**

Conditions (all satisfiable within WS5-B without new syntax):
1. WS5-B acceptance evidence must demonstrate the seven properties **for persona participants specifically** (PP-01..PP-20 + E2E-B1..B6), not merely for tool participants where WS-4 established them.
2. The Level-S participant population definition (marker-carrying stages) must be evidenced as static and reconstructable in the E2E fixtures.
3. C-7b remains OPEN under FCQR Stream G ownership regardless of the WS5-B outcome; only its *reconsideration* is discharged by this report. Any future expected-participant-set syntax remains prohibited without a separate language commission.

## 9. Permitted implementation surface schedule (B0-11)

Proposed phase order (behavioural work begins only after the §6 certified-surface determination):

- **P1 — Level-I persona rows:** surface-1 carriage + surface-2 dispatch; targeted tests PP-01..PP-04, PP-19; WS5-A compatibility tests; existing parallel-block tool tests (no regression to the PA-21 loudness for non-persona kinds).
- **P2 — Level-S persona stages:** surface-4 contingent verification first (read-only); then surface-3 flush-locus `joins.` recording; targeted tests PP-05..PP-09, PP-16; Level-S guard tests (ambiguity, deferral crossing, wait targets) unchanged.
- **P3 — Failure/refusal/cancellation integrity:** PP-10..PP-15, PP-17..PP-18, PP-20; governance-refusal E2E.
- **P4 — E2E fixtures (E2E-B1..B6)** through the canonical CLI; Tier 2 integration battery; documentation designators.
- **P5 — WS5-B11 final gate:** full unit suite, XM8 reconciliation and re-freeze request preparation.

Tiered regression per commission §13: Tier 1 targeted after every modified behaviour; Tier 2 at integration gates (§10 baseline populations + sanity + lockdown); Tier 3 full unit suite ONLY at WS5-B11 (exceptions per §13.5 — a frozen/certified API modification or unexplained regression triggers an earlier full run).

## 10. Tier 1 regression baseline (B0-13)

All runs read-only, at HEAD `bc193f17`, pre-implementation:

| Population | Command | Result |
|---|---|---|
| WS5-A persona conformance + WS-4 runtime loop | `pytest tests/unit/test_ws5a_sf3b_cli_conformance.py tests/unit/test_ws5a_persona_e2e.py tests/unit/test_ws4_runtime_loop_parallel.py tests/unit/test_ws4_wait_semantics_w2.py -q` | **49 passed** |
| WS-3 binding + coordinator | `pytest tests/unit -q -k "ws3b or ws3_join or join_result or parallel_coordinator or coordinator"` | **120 passed, 4 subtests passed** |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` | **3 passed, 404 subtests passed, 0 failed** |
| Chord sanity | `python scripts/chord-sanity tests` | **149/149, 0 errors** |

Baseline recorded for reconciliation at every subsequent gate.

## 11. Evidence and recording locations (B0-14)

- Session log: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (additive)
- Working State: `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (additive)
- Execution evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` (WS5-B subpopulation)
- Programme history (instruments, verbatim): `.fugue/history/CHORAIS-MVP-ER/programme-history/`
- Concerns register (additive only): `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`
- No new `.fugue/work/` population is authorised by default (commission §19)

## 12. Persona response materialisation posture — Authority direction received during B0 (B0-15 decision input)

The Authority directed during B0 (2026-12-15): persona materialisation "works to some degree" but some personas mix markdown into responses and do not materialise the expected metadata and supporting metadata. The Executor investigated read-only:

**Findings (all code-cited):**
1. Two accepted output shapes exist (WS5-A PM-18): with authored `io_schema` → fail-closed `parse_leading_json` (markdown-prefixed/fenced output = loud `runtime.stage.persona_output_parse_failed`, nothing published as success) → CIET `IOValidator` → `structured` envelope; without `io_schema` → `opaque_text` fallback publishing raw provider text as `outputs.output` — markdown mixing is inherent to this accepted fallback (`stage_executor.py` L869-878).
2. **The authored `io_schema` is never carried into the persona provider request** — `_normalize_request` (`persona_executor.py` L1119-1156) transmits persona identity/input/memory/provider_config only; the provider receives no output-format instruction. Output shape is governed solely by the authored persona profile prompt.
3. Fence-tolerant machinery exists (`strip_fences`, `repair_probe` in `structured_consumption.py`) but is observational-only and is NOT applied at the materialisation gate — a deliberate fail-closed WS5-A semantic.
4. With `io_schema`, only declared fields materialise into `structured`; the bridge passes `metadata={}` into the attribution object (`stage_executor.py` L1184-1190); the schema-less path materialises no persona metadata beyond identity/provider_metadata.

**Classification:** the observed behaviour conforms to the accepted WS5-A gates — this is a capability-refinement request, not a contract defect. It does **not block WS5-B**: E2E persona fixtures can author `io_schema` through the accepted channel.

**Routing options (Authority decision required; no implementation under WS5-B0):**
- (a) *Authoring guidance*: author `io_schema` per persona expecting structured output — no code change; additive DOC designators possible.
- (b) *Prompt-side schema carriage*: inject `io_schema` as an output instruction at the request boundary — touches pinned `persona_executor.py` and the frozen delegated request contract (CIET-adjacent); requires authority beyond WS5-B.
- (c) *Fence-tolerant parsing* at the materialisation gate — changes the deliberate fail-closed parse semantics of the accepted WS5-A contract.
- (d) *Default structured projection* for schema-less personas — changes the accepted PM-18 fallback.
- Validation-related refinement routes to **RC-WS5A-P-3** (CIET IOValidator integration, OPEN) under its existing ownership.

The Executor recommends recording this as an Authority decision input within this opening record and awaiting direction; if the Authority prefers a registered future concern (as with R-27), the Executor will execute the registration through the established Fugue process upon direction. No concern is created, closed, merged or reassigned by this record alone.

## 13. Residual-concern preservation (commission §15)

Preserved unchanged, individually: R-17 (OPEN — §7), C-7b (OPEN — §8), RC-WS5A-P-1..4 (existing dispositions), RC-WS5A-TOOL-BINDING-01 / R-27 (OPEN, DEFERRED), RC-WS3D-1 (Runtime Resilience, excluded), RC-I11-1 / RC-P4-1 (ECOS-J, excluded), RC-WS3C-3 (maintenance triage, excluded), RC-FCP-1B (FCQR Stream G). No closure, merge or reassignment.

## 14. Requested Authority determinations

1. **Certified-surface determination** for §6 surfaces 1–3 (and the contingent verification of surface 4), per the commission's opening rule.
2. **C-7b reconsideration disposition**: accept or amend the §8 recommendation (EXISTING CONTRACT SUFFICIENT WITH CONDITIONS).
3. **R-17 treatment confirmation**: Level-S persona realisation under WS5-B per §7, with R-17's original description preserved and closure recommended only post-acceptance.
4. **Persona materialisation direction** (§12): select a routing or direct a future-concern registration.
5. Confirmation that the §9 phase schedule and the tiered regression plan satisfy the commission's implementation-boundary requirement.

---

**Executor:** Zed (code-pro)
**Posture:** WS5-B0 COMPLETE — determination PASS WITH CONDITIONS; behavioural implementation OPENING-GATED pending the certified-surface determination; manifest UNTOUCHED at `761abb80…` (398 members, zero drift); `persona_executor.py` `f0588c91…` unchanged; all thirteen standing pauses in force; no remote push.
