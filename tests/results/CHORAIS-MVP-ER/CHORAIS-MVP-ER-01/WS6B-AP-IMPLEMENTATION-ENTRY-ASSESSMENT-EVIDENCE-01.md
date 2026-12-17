# WS6B-AP-IMPLEMENTATION-ENTRY-ASSESSMENT-EVIDENCE-01

**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Phase:** WS6-B (Collective Results and Bounded Decision Semantics)
**Governing instruments:** `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-RESULTS-AND-DECISION-SEMANTICS-01` · `AUTHORITY-CHORAIS-MVP-ER-01-WS6A-FINAL-CLOSURE-AND-WS6B-PROGRESSION-01` · `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-IMPLEMENTATION-ENTRY-AND-APPROVAL-CHECKLIST-01`
**Deliverables:** WS6B-AP-D1..D10 (one consolidated read-only FM-M7 assessment cycle)
**Date:** 2026-12-16 · **HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (no commits, no remote push)
**XM8 baseline of record:** `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33`, membership 398, status `locked`, version `X.M.8` — independently recomputed this session, EXACT MATCH.
**Authority boundary:** READ-ONLY. No behavioural implementation, no certified-surface edit, no XM8 modification, no `.fugue/work/` population, no live provider invocation.

---

## WS6B-AP-D1 — Opening Dependency and Gate Matrix (B0-01..B0-12)

| Gate | Requirement | Determination | Evidence |
|---|---|---|---|
| B0-01 | WS6-A formally accepted and closed | **PASS** | Closure instrument D-4: WS6-A ACCEPTED AND CLOSED WITH SEVEN RECORDED QUALIFICATIONS; recorded verbatim this session |
| B0-02 | WS6-A XM8 preservation accepted | **PASS** | Closure instrument D-2/D-4; manifest recomputed `d7cfbe58…`/398 exact match; accepted post-refreeze lockdown 3 passed/404 subtests/0 failed |
| B0-03 | Current repository baseline verified | **PASS** | HEAD `6217047b…` unchanged; working tree = accepted EMR-II-A estate + WS6-A edit set + executed WS6-A re-freeze + additive `.fugue` recording (165 modified paths, all attributed) |
| B0-04 | WS6-A execution contract inventoried | **PASS** | Carriage: `chord/ir/effective_builder.py` (`AUTHORED_CLUSTER_ARGUMENT_KEY` → `"__authored_cluster__"`); lowering: `chord/bootstrap/assembly_lowering.py` (`lower_cluster_stages`); dispatch: `chorais/runtime/stage_executor.py` `DefaultStageExecutor._execute_cluster_stage` (~L2375–2813); canonical CLI fixtures + `tests/unit/test_ws6a_cluster_dispatch.py` (CLU-A01..A08) |
| B0-05 | Materialisation machinery inspected | **PASS** | `stage_executor.py::_ws5a_materialise_persona_result` (~L1257–1380): `parse_leading_json` (`chorais/runtime/structured_consumption.py`) → CIET `cognition/io/validator.py::IOValidator.validate_persona_output` → typed `structured` envelope; schema preparation `_ws5a_prepare_io_schema` (~L1139+); provider-native parity `chorais/runtime/persona_executor.py::_io_schema_to_native_format` (~L1432–1560); EMR `AcceptedOutputRecord` (`chorais/runtime/accepted_output_journal.py`, `materialisation` ∈ `opaque_text`/`structured`) |
| B0-06 | Consensus and arbitration inspected | **PASS** | O-R10 compatibility: `cognition/consensus/engine.py::ConsensusEngine.aggregate` exists (weighted ranking, dissent-ratio veto flag at ~L78–111) but has **zero imports anywhere in `chorais/**`** — unwired; canonical-path `dissent` field is always `None` (`stage_executor.py` ~L1330); `veto` appears in live runtime code only in WS6-A exclusion comments; `first_non_empty` (L2718–2738) is the sole selection mechanism |
| B0-07 | R-28 original scope reconciled | **PASS (with scope note)** | See WS6B-AP-D5. Scope note of record: the R-28/FCQR phrasing "five cluster personas with `multiplicity: multiple`" is imprecise — all five stdlib cluster personas declare **inputs** `multiple`; only `DivergentExplorer@1.0` and `OutcomeReviewer@1.0` declare **outputs** `multiple` |
| B0-08 | Pause #5 reviewed | **PASS** | Pause #5 (consensus-before-arbitration) BINDING; no consensus wiring exists or is proposed; `first_non_empty` labelled `deterministic_minimal_arbitration`; WS-4 QUORUM remains a join-completion gate (`stage_executor.py::_ws3b_record_join_results`, eligibility from `join_evidence.merge_order`) |
| B0-09 | Certified-surface schedule prepared | **PASS** | WS6B-AP-D2 below (exact file-level proposal, CSB-01..16) |
| B0-10 | XM8 baseline and membership verified | **PASS** | Manifest digest + 398 membership recomputed; every candidate surface's current SHA-256 independently recomputed and XM8 membership classified (D2 table) |
| B0-11 | End-to-end fixtures specified | **PASS** | WS6B-AP-D7 (COL-B01..B12 + B-G01..G18 mapped to fixtures with evidence classes) |
| B0-12 | Authority-reserved decisions identified | **PASS** | WS6B-AP-D9/D10: certified-surface approval, narrow pause #1 exception, `assembly_lowering.py` new-pin decision, live-fixture env-var convention, R-28 explicit-limitation scope |

**B0 classification: PASS.** Behavioural implementation remains gated on the §D10 conditions.

---

## WS6B-AP-D2 — Certified-Surface Schedule (CSB-01..CSB-16)

### Proposed implementation surfaces

| # | Path | Function / region | Current SHA-256 | XM8 | Frozen status | Intended modification | Required tests | Preservation impact |
|---|---|---|---|---|---|---|---|---|
| S1 | `chorais/runtime/stage_executor.py` | `_execute_cluster_stage` (~L2375–2813) — collective envelope enrichment of the existing cluster outputs dict; `_ws5a_prepare_io_schema` (~L1139–1250) — multiplicity semantics | `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` | **PINNED** (verified exact match) | `api_freeze_manifest.json`: module `chorais.runtime` API-frozen @1.0.0-beta (`DefaultStageExecutor`, `StageResult`, `RuntimeState` frozen symbols) | **Additive only**: dissent-absence record, typed selected-value preservation, decision-procedure attribution fields, R-28 explicit multiple/single distinction or loud explicit-limitation record. No signature, error-code set, or existing-key semantic change | New `tests/unit/test_ws6b_collective_results.py`; COL-B01..B12 fixtures; targeted WS6-A regression (`test_ws6a_cluster_dispatch.py`); chord sanity; XM8 lockdown | Re-pin required at the WS6-B consolidated re-freeze (separate Authority) |
| S2 | `chorais/runtime/runtime_loop.py` | Module-head contract description + `RuntimeExecutionContract.personaClusterTransitionsDeclarativeOnly` descriptive strings (~L23–29, L118–128, L192–202) | `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae` | **PINNED** (verified exact match) | Same API freeze (`RuntimeResult` frozen) | **CONDITIONAL — descriptive only**: update transition/contract descriptions to accurately reflect collective-result enrichment, mirroring the WS6-A §5.2 narrowly-substitutive pattern. No behavioural loop change | Chord sanity; XM8 lockdown; descriptive-contract tests | Re-pin at WS6-B re-freeze if edited; no edit if descriptions remain accurate |

### Excluded surfaces (CSB-15) — explicitly NOT part of WS6-B

| Path | Current SHA-256 | XM8 | Exclusion rationale |
|---|---|---|---|
| `chord/ir/effective_builder.py` | `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4` | PINNED | WS6-B envelope is runtime-side; authored carriage is complete and accepted; **no grammar/parser/IR change authorised** |
| `chord/bootstrap/assembly_lowering.py` | `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` | NOT PINNED | No lowering change required. **Separate new-pin decision** — see D8 (recommend FOR INCLUSION at WS6-B re-freeze) |
| `chord/bootstrap/chord_to_scena.py` | `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23` | PINNED | No lowering/planning change required |
| `chorais/cli/main.py` | `ff8b16859e7214586d399442b9bf7e6c6a29f5b93275c5e6e537e92d7927a8ff` | NOT PINNED | Collective envelope flows to the CLI through the existing `StageResult.outputs` → `accumulated_outputs` → JSON envelope path; no CLI change anticipated. If implementation evidence shows otherwise, STOP and return for separate authority (no inferred modification) |
| `cognition/io/validator.py` | `dbb269354f2202352399e9327634a704f95d194db47b82951c5abe3ff888c32b` | NOT PINNED | CIET validator REUSED verbatim (`validate_persona_output`); never reimplemented (no second materialisation engine) |
| `cognition/consensus/engine.py` | `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f` | NOT PINNED | Read-only inspection only; **unwired under O-R10 / pause #5** — never imported, never activated |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | NOT PINNED (WS-4 freeze-ledger tracked) | Existing WS-4 coordinator preserved untouched (CSB-10) |
| `chorais/runtime/persona_executor.py` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | PINNED (verified) | Existing PersonaExecutor + NSO native-format machinery reused untouched |
| Grammar / parser (`chord/grammar/Chord.g4`, `chord/parser/*`) | — | frozen surfaces | No grammar or parser change (A-G17 discipline carried forward) |
| EMR (`accepted_output_journal.py` + replay) | — | — | Member-level EMR preserved unchanged; collective-output journalling reserved to a separate EMR commission |

### CSB checklist results

CSB-01 PASS (S1, S2 + exclusions enumerated) · CSB-02 PASS (all digests independently recomputed above) · CSB-03 PASS (membership column) · CSB-04 PASS (exact functions/regions named) · CSB-05 PASS (S1 → B-G01..G12/G15..G18 + COL-B envelope requirements; S2 → A-CS04-equivalent descriptive accuracy) · CSB-06 PASS (API freeze + XM8 + WS-4 freeze ledger identified) · CSB-07 PASS (additive-only dict keys within `StageResult.outputs`; frozen symbols and `frozen_error_codes` untouched) · CSB-08 PASS (CIET reused; no second materialiser) · CSB-09 PASS (existing `_ws3a_resolve_reference` resolver reused; no second resolver) · CSB-10 PASS (`parallel_coordinator.py` untouched) · CSB-11 PASS (`cognition/consensus` never imported — verified zero references) · CSB-12 PASS (admission/refusal contracts consumed unchanged) · CSB-13 PASS (see D8 ledger plan) · CSB-14 PASS (`assembly_lowering.py` new-pin separately proposed) · CSB-15 PASS (table above) · **CSB-16 — exact Authority request returned in D10.**

---

## WS6B-AP-D3 — Collective Result Contract Assessment (CRB-01..CRB-12)

**Reconciliation finding:** the WS6-A cluster stage outputs dict already provides most of the required envelope — `{"output", "selected_persona", "cluster": {name, version}, "members": {output_key: {participant_key, status, outputs, errors}}, "arbitration": {strategy, classification, members_considered, failed_members, refused_members, selected_participant, selected_output_key}}` (`stage_executor.py` ~L2806–2813), plus `stage_end` metadata `cluster_provenance` (via `__ws6a_cluster_provenance__`, ~L86/519–521) and the WS3-B join record (`joins.<id>.selected` preserving per-member canonical outputs). **WS6-B is an additive enrichment, not new machinery.**

| ID | Requirement | Proposed contract |
|---|---|---|
| CRB-01 | Cluster identity preserved | Existing `outputs["cluster"]` {name, version} + provenance `cluster` — preserved unchanged |
| CRB-02 | Member identities preserved | Existing `members` map keyed by output_key with `participant_key` (`persona:<target>#<index>`) + `selected_persona` {name, version} — preserved |
| CRB-03 | Selected contribution identified | Existing `arbitration.selected_participant`/`selected_output_key` + `outputs["output"]`; WS6-B adds typed selected-value preservation (structured payload, not raw string only) |
| CRB-04 | Non-selected contributions preserved | Existing `members` entries carry every member's canonical outputs — preserved; corroborated by `joins.<id>.selected` |
| CRB-05 | Decision procedure attributable | Existing `arbitration` block with `classification: "deterministic_minimal_arbitration"` — preserved verbatim |
| CRB-06 | Dissent distinguished from non-selection | **No dissent machinery is wired (O-R10).** Envelope records dissent absence honestly — an explicit `dissent` field stating unavailability (never fabricated, never equated to non-selection). Fabricating dissent is prohibited by the parent commission §5 |
| CRB-07 | Refusal distinguished from expert disagreement | Refused members remain in `refused_members` with governance-classified errors; never reclassified as dissent |
| CRB-08 | Failed members classified correctly | `failed_members` + per-member `errors`; provider-failure vs refusal distinction already enforced by `_parallel_persona_work` mapping (`runtime.policy.*` → refused) — preserved |
| CRB-09 | Informational veto semantics preserved | Existing informational veto (consensus-engine dissent-ratio flag) remains UNWIRED and out of the envelope; no blocking veto introduced |
| CRB-10 | Typed values retained | Member `outputs` carry CIET-validated `structured` payloads (string/number/integer/boolean/object/array/null); WS6-B preserves types end-to-end through selection |
| CRB-11 | Generic WS-3 reference paths specified | `stages.<cluster_stage_id>.output` · `.selected_persona` · `.cluster` · `.members.<output_key>` · `.arbitration.<field>` via the existing `_ws3a_resolve_reference` / `_ws3b_resolve_stage_outputs` dotted traversal; declared composition output via existing `output_bindings` resolution (`_resolve_bindings` → `_ws3a_resolve_authored_value`). **No cluster-specific namespace, no second resolver** |
| CRB-12 | No unauthorised frozen result schema introduced | All changes additive dict keys inside `StageResult.outputs`; `StageResult`/`RuntimeResult` frozen shapes, `frozen_error_codes`, and trace-event vocabulary unchanged. **No new frozen public schema** — any such need triggers the §13 stop-and-return |

---

## WS6B-AP-D4 — Arbitration and Dissent Semantics

The eight required categories remain distinct, mapped to verified machinery:

| Category | Existing machinery | WS6-B treatment |
|---|---|---|
| Deterministic arbitration | `first_non_empty` over succeeded members in sorted participant-key order (`stage_executor.py` ~L2718–2738) | Preserved verbatim; attribution enriched |
| Cognitive consensus | `cognition/consensus/engine.py` — zero imports in `chorais/**` | **UNWIRED**; inspection only (B0-06) |
| Dissent | Nothing wired on the canonical path (`dissent=None`) | Honest absence record; never fabricated |
| Non-selection | `members` preservation + `arbitration` lists | Recorded as non-selection, never dissent |
| Governance refusal | `runtime.policy.*` → refused mapping; admission-refusal diagnostic X9.E002 | Remains `refused_members`; never expert objection |
| Provider failure | `runtime.stage.persona_execution_failed` → failed | Remains `failed_members` |
| Informational veto | Consensus-engine dissent-ratio flag only | Unwired; no envelope veto field beyond explicit absence |
| Blocking veto | **Does not exist** | Prohibited (WS6-D candidate only) |

WS-4 QUORUM remains a join-completion gate (eligibility via `join_evidence.merge_order`; failed/refused/abandoned never eligible). All-empty arbitration fails loudly (`runtime.stage.cluster_arbitration_empty`). Pause #5 and O-R10 binding throughout.

---

## WS6B-AP-D5 — R-28 Multiplicity Readiness

**Inventory (all five stdlib cluster personas, `standard_library/clusters/<name>/1.0.0/<name>.chord`):**

| Persona | `io_multiplicity.outputs` | `io_schema.outputs.multiplicity` | Object-typed output fields |
|---|---|---|---|
| `Arbiter@1.0` | single (1–1) | single | `decision_metadata: object` |
| `DivergentExplorer@1.0` | **multiple (2–7)** | **multiple** | memory `branch_map`, `provenance_table: object` |
| `Mediator@1.0` | single (1–1) | single | `compatibility_scores: object` |
| `OutcomeReviewer@1.0` | **multiple (1–12)** | **multiple** | memory `quality_matrix`, `relevance_table: object` |
| `Synthesiser@1.0` | single (1–1) | single | memory `compatibility_map`, `source_trace: object` |

All five declare `inputs: "multiple"` (2–12) with `io_schema.inputs.type: "persona_output_list", multiplicity: "multiple"`.

**Verified current semantics (single vs multiple):**
- Authored `io_schema`/`io_multiplicity` carriage: grammar `chord/grammar/Chord.g4` (rules ~L206–211), AST `chord/parser/ast.py` ~L1951, IR admission `chord/ir/validator.py` ~L194–218, verbatim carriage `chord/ir/effective_builder.py::_ws5a_persona_carriage_arguments` (~L3410–3446).
- **`outputs.multiplicity: "multiple"` is declarative-only today**: `_ws5a_prepare_io_schema` maps only `io_schema.outputs.fields` into CIET validator rules and never consumes the `multiplicity` key; `io_multiplicity` is explicitly inventory-only (~L1156–1158). Persona materialisation is exactly **one JSON document per invocation**; the cluster stage selects **one** member payload (`first_non_empty`). No error is raised for `multiple` declarations — they are silently unconsumed.
- CIET validator (`cognition/io/validator.py`): object/array typing fully supported (`_matches_type` ~L180); `MultiplicityViolation` class exists (`_validate_multiplicity` ~L153–181) but expects a `{field, min, max}` mapping shape that none of the five personas use — **unreachable from authored cluster personas today**. (Docstring at ~L13–19 is stale; bodies are implemented.)
- Downstream WS-3: typed traversal `${stages.<id>.structured.content.<field>}` returns dicts/lists intact; `${stages.<id>.output.<field>}` is non-authorable (proven per WS5-C PMR evidence).
- **No synthetic outputs**: zero test references to `MultiplicityViolation`/`multiplicity_violation` outside CIET internals; WS5C-PMR evidence records multiplicity as unexercised at every execution class.
- **Scope-note for Authority**: R-28's historical phrasing ("five cluster personas with `multiplicity: multiple`") overstates — only DivergentExplorer and OutcomeReviewer declare **outputs** multiple. Recorded here; R-28 itself remains OPEN and is not reworded by the Executor.

**WS6-B readiness determination:** B-G13 / COL-B09 can be satisfied by the **explicit-limitation route**: a loud, honest record that authored output-multiplicity is declarative-only in the accepted runtime (distinct from single-output behaviour), with explicit failure on any unsupported multiplicity construct that would otherwise silently mislead. Full multiple-output materialisation semantics (collections of validated documents per member) is a semantic expansion candidate requiring an Authority decision input — see D10 conditions.

**R-28 closure criteria mapped:** inventory ✓ (this doc) · declarations verified ✓ · object schemas identified ✓ · single/multiple distinguished ✓ (declarative-only finding) · CIET applicability established ✓ (`_validate_multiplicity` shape-inapplicable) · WS-3 paths specified ✓ (D3/CRB-11) · unsupported behaviour to be classified ✓ (COL-B09 fixture) · no synthetic outputs ✓ · closure evidence = WS6-B acceptance + WS6-C obligations (live conformance LIVE-C01..15, collective replay/EMR). **R-28 NOT closed by this checklist; not closed by WS6-B.**

---

## WS6B-AP-D6 — Live LLM Readiness and Safeguards (LB-01..LB-12)

| Gate | Requirement | Determination |
|---|---|---|
| LB-01 | Authorised provider and model identified | **PASS**: provider = remote Ollama only (mock solely for labelled parity scenarios); mandatory baseline model `gemma4:12b`; supplementary `qwen2.5-coder:14b`, `llama3.1:8b` (WS5C-D1 model-set amendment; all three live-proven in the NSO run 150/0) |
| LB-02 | LIVE-G0 safeguards mapped | **PASS**: LIVE-G0 is a mandatory pre-invocation gate (G0-01..G0-15) encoded in the blessed runner `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-NSO-LIVE-RUNNER-01.py::live_g0_gate` (L966; endpoint hard-abort L141; no-retry AST check L932; no-mock-fallback L1110; G0-14 HEAD/digest check L1128). WS6-B fixture REUSES it by import, mirroring `WS5C-PMR-LIVE-RUNNER-01.py` (importlib pattern, 17/17 gate, 2 bounded invocations) |
| LB-03 | Live member-execution fixture prepared | **PLANNED**: a WS6-B live runner following the NSO/PMR import pattern, driving an authored multi-persona cluster through the canonical CLI (`run_mirror` harness from `tests/unit/test_ws5a_persona_e2e.py`) |
| LB-04 | ≥2 authored persona contributions planned | **PLANNED**: two-member authored cluster (Analyst + Skeptic pattern from WS6-A fixtures), each materialising under CIET validation |
| LB-05 | Native structured-output validation planned | **PASS**: reuse `persona_executor._io_schema_to_native_format` (native JSON-Schema expresses exactly CIET semantics; validation remains CIET-owned at the materialisation bridge; `parse_leading_json` strict; `repair_probe` observational-only — no automatic repair) |
| LB-06 | Collective arbitration evidence specified | **PLANNED**: live `arbitration` block captured verbatim; `first_non_empty` over live succeeded members; all-empty impossible-by-construction scenario documented |
| LB-07 | Non-selected contribution preservation specified | **PLANNED**: live `members` map assertion — every participating member's typed output present, including non-selected |
| LB-08 | Typed downstream consumption specified | **PLANNED**: a subsequent Scena stage consumes `${stages.<cluster>....}` typed field through WS-3 (mirrors CLU-A06 with live values) |
| LB-09 | Provider/model attribution specified | **PASS (with R-29/R-30 qualifications carried)**: attribution evidence = request-level `ProviderRequest(provider_name, model_name)` + wire payload `model` + Ollama echo `raw.model` singleton assertion (NSO runner LIVE-02 pattern). Stage-provenance `model: null` remains the accepted R-29 qualification; `@`-bearing deployment identities remain the R-30 qualification. **No provenance-schema fix inside WS6-B** |
| LB-10 | Invocation count/timeout/resource limits defined | **PASS**: planned-bounds declaration + post-run count re-assertion (NSO pattern `PLANNED_LIVE_INVOCATION_MIN/MAX`); timeout budget `CHORAIS_WS5C_LIVE_TIMEOUT` (default 600s) with typed-timeout probe scenario; `num_predict` 1024 / `temperature` 0.0 defaults; no retry loops (AST-enforced) |
| LB-11 | No silent mock or model substitution | **PASS**: three-layer prevention verified (registry singleton `{ollama}`; per-scenario `no-mock-fallback` checks; mock only in labelled parity); no silent model substitution (FAT-2 posture) |
| LB-12 | No unauthorised transport modification | **PASS**: `chorais/providers/ollama_llm.py` wire mapping reused untouched; no new transport |

**Authority decision required (live fixture convention):** the runner convention reads `OLLAMA_ENDPOINT` while the runtime/CLI convention reads `CHORAIS_OLLAMA_ENDPOINT` (`chorais/cli/provider_transport.py:195`). The WS6-B instrument does not mandate which the cluster fixture inherits. Executor recommendation: follow the runner convention (`OLLAMA_ENDPOINT`) for the fixture, with the runtime route (`CHORAIS_OLLAMA_ENDPOINT`) exercised through the canonical CLI as it already is — surfaced as a D10 condition rather than self-decided where it touches governance wording.

**Live execution boundary:** LB-01..12 establish readiness only; actual invocation remains subject to LIVE-G0 and provider-governance approval at execution time.

---

## WS6B-AP-D7 — Acceptance-Test and Fixture Matrix

New fixtures/tests (all unpinned, no XM8 impact): `tests/unit/test_ws6b_collective_results.py` + authored `.chord` cluster fixtures under `tests/fixtures/cluster/` (extends the accepted WS6-A fixture corpus).

| Population | Fixture / test | Evidence class (weakest allowed) |
|---|---|---|
| B-G01..G05 (envelope, identity, contributions, selection, decision attribution) | WS6B unit suite — cluster dispatch outputs assertions | Canonical Chord execution |
| B-G06 (non-selected preserved) | members-map assertion incl. non-selected outputs | Canonical Chord execution |
| B-G07 (dissent honest) | dissent-absence record assertion; no fabricated dissent anywhere | Static contract inspection + component |
| B-G08 (refusal ≠ dissent) | refused member present in `refused_members`, absent from selected; dissent field unchanged | Canonical Chord execution |
| B-G09 (informational veto) | veto absent from envelope; consensus still unwired (grep + runtime assertion) | Static contract inspection |
| B-G10 (all-empty fails) | `runtime.stage.cluster_arbitration_empty` loud failure | Component (mock provider) |
| B-G11/G12 (WS-3 + CLI) | downstream stage consumes `stages.<id>.members.<key>` and `arbitration` fields; CLI JSON envelope | Canonical Chord execution |
| B-G13 (R-28) | COL-B09 multiplicity fixture — explicit limitation record | Canonical Chord execution |
| B-G14 (governance/ceilings) | ceiling exceedance pre-fan-out; admission refusal | Component (mock provider) |
| B-G15 (EMR compatibility) | member-level accepted-output journal unchanged; no collective journal claim | Component + journal inspection |
| B-G16 (no consensus) | O-R10 assertion — zero consensus imports; envelope labelled `deterministic_minimal_arbitration` | Static contract inspection |
| B-G17 (WS6-A regression green) | `test_ws6a_cluster_dispatch.py` + WS5/EMR targeted batteries re-run | Deterministic mock |
| B-G18 (XM8 attributed) | interim drift ledger rows for S1/S2 edits; lockdown at integration | Deterministic |
| COL-B01/B02 | two-member / three-member authored clusters, deterministic selection | Canonical Chord execution |
| COL-B03/B04 | member failure / governance refusal distinct | Component (B03) + Canonical (B04) |
| COL-B05 | all-empty arbitration failure | Component (mock) |
| COL-B06 | dissent-bearing authoring records honest absence (no fabricated dissent) | Canonical Chord execution |
| COL-B07/B08 | downstream binding + CLI JSON typed envelope | Canonical Chord execution |
| COL-B09 | multiplicity explicit limitation | Canonical Chord execution |
| COL-B10 | `first_non_empty` semantics unchanged vs WS6-A | Deterministic mock |
| COL-B11 | EMR boundary — member-level journal only | Component + journal inspection |
| COL-B12 | negative references fail loudly (`binding.reference.*`) | Component |
| LIVE-B01..B08 | WS6-B live cluster runner (import-reuse of NSO/PMR pattern) | **Actual live LLM execution** — mandatory, gated on LIVE-G0 at execution |

Weaker classes never substitute for stronger requirements (per checklist §9).

---

## WS6B-AP-D8 — XM8 Preservation Plan

- **Baseline verified**: `d7cfbe58…`/398/locked/X.M.8 recomputed this session (exact match to the accepted WS6-A final manifest). Historical rebaseline records preserved untouched.
- **Interim drift ledger**: a new WS6-B ledger (`.fugue/state/CHORAIS-MVP-ER/WS6B-XM8-INTERIM-DRIFT-LEDGER-01.md`) will be opened before the first behavioural edit; every S1/S2 edit row carries pre/post complete digests; lockdown run at integration gates; stop on unexplained drift.
- **Expected re-pins at the WS6-B consolidated re-freeze** (separate Authority act): `chorais/runtime/stage_executor.py` (currently `205132ef…`) and `chorais/runtime/runtime_loop.py` (currently `703f1307…`) if edited per the D2 schedule.
- **New-pin proposal (CSB-14, separate membership decision)**: `chord/bootstrap/assembly_lowering.py`, current digest `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` — **RECOMMENDED FOR INCLUSION** at the WS6-B re-freeze. Rationale: load-bearing accepted certified surface of the canonical cluster pathway since WS6-A; protection is currently evidence-record-based only (closure instrument §5 deferral); pinning converts it to manifest-verified protection at a natural consolidation point. No membership change until separately authorised.
- No manifest modification is performed by this assessment.

---

## WS6B-AP-D9 — Standing-Pause and Governance Review

| Pause | WS6-B relevance | Determination |
|---|---|---|
| #1 Cluster cognition and handoff | Collective-result envelope + decision attribution = cluster cognition work on the canonical cluster pathway | **NARROW EXCEPTION REQUESTED** — limited to WS6-B collective-result enrichment of the already-accepted canonical authored-cluster pathway (envelope construction, typed selection preservation, honest dissent-absence record, R-28 explicit limitation). No new cognition algorithms, no consensus wiring, no handoff contracts |
| #2 Cluster activation/unfencing | No new activation pathway: WS6-B reuses the WS6-A canonical pathway; envelope is result-side | **No new exception required** beyond continued operation of the accepted pathway; recommendation recorded for Authority confirmation (the WS6-A #2 exception expired with closure, but WS6-B does not activate anything new) |
| #3 XM8 preservation | Ledger + re-freeze discipline | Binding; plan in D8 |
| #4 | Not engaged | Retained |
| #5 Consensus-before-arbitration | No consensus wiring; `first_non_empty` only | **BINDING — preserved** |
| #6 Certified surfaces | Schedule returned (D2) | Binding until approved |
| #7 Deterministic execution | `first_non_empty` deterministic; live LLM tests separately attributable (non-deterministic content) | Preserved |
| #8..#13 | Not engaged by WS6-B scope | Retained |

Governance integrity: admission before member execution, cluster ceilings, member identity, refusal classification — all consumed unchanged (CSB-12). A collective result is not permission for external action. O-R10 compatibility verified (B0-06).

---

## WS6B-AP-D10 — Authority Implementation Approval Recommendation

**Recommendation: PASS WITH CONDITIONS.**

B0-01..B0-12 assessed and PASS; CSB-01..15 complete; CRB-01..12 reconciled; LB-01..12 ready (LB-03/04/06/07/08 planned pending implementation); the assessment cycle found **no stop condition** — no excluded surface is necessary, no frozen contract requires modification, no consensus wiring is needed, no second resolver/materialiser is introduced, no unexplained XM8 discrepancy, no R-28 semantic expansion performed.

**Conditions before behavioural implementation commences (exact Authority requests):**

1. **CSB-16 — Certified-surface approval**: approve the D2 schedule (S1 `stage_executor.py` behavioural; S2 `runtime_loop.py` conditional-descriptive; exclusions as listed). No edit before approval.
2. **Pause exception issuance**: issue the narrow pause #1 exception per D9 (WS6-B collective-result enrichment only), and confirm the D9 posture that no new pause #2 exception is required.
3. **`assembly_lowering.py` new-pin membership decision**: confirm or decline the FOR-INCLUSION recommendation at the WS6-B re-freeze (D8).
4. **Live-fixture env-var convention**: confirm the runner-convention recommendation (`OLLAMA_ENDPOINT` for the WS6-B fixture; runtime `CHORAIS_OLLAMA_ENDPOINT` via canonical CLI) — D6.
5. **R-28 route**: confirm the explicit-limitation route for B-G13/COL-B09, or commission the multiple-output materialisation semantic expansion separately (D5).

**Testing policy of record**: targeted tests during implementation; full unit suite ONCE at implementation completion against the final baseline; failure-remediation reruns only; no rerun for additive recording, documentation, manifest-only preservation or Authority review.

**Posture after assessment**: WS6-A CLOSED (Q1..Q7 preserved); WS6-B approval checklist COMPLETE, behavioural implementation AWAITING the five conditions; WS6-C/D, WS6-D0, post-WS6-C pause review, WS-7 unopened; all thirteen standing pauses IN FORCE; concerns R-17/R-27/R-28/R-29/R-30 unchanged and OPEN; HEAD `6217047b…`; no commits; NO remote push.
