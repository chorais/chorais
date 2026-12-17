# WS6-B Implementation Evidence 01 (WS6B-I-D1..D15)

**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-6, Cluster and Collective Cognition
**Phase:** WS6-B, Collective Results and Bounded Decision Semantics
**Governing instruments:**

- `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-RESULTS-AND-DECISION-SEMANTICS-01`
- `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-IMPLEMENTATION-ENTRY-AND-APPROVAL-CHECKLIST-01`
- `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-CERTIFIED-SURFACE-PAUSE-AND-IMPLEMENTATION-DIRECTION-01`
- `AUTHORITY-CHORAIS-MVP-ER-01-WS6A-FINAL-CLOSURE-AND-WS6B-PROGRESSION-01`

**Execution model:** FM-M7 Fugue-Fast (one consolidated cycle)
**Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged throughout; no commits, no remote push)
**Evidence date:** 2026-12-17
**Interim drift ledger:** `.fugue/state/CHORAIS-MVP-ER/WS6B-XM8-INTERIM-DRIFT-LEDGER-01.md` (rows 1–5, §4a/§4b/§4c/§4d)
**Live runner output:** `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6B-LIVE-RUNNER-OUTPUT-01.txt` (run 3, redacted)
**Status:** WS6-B implementation COMPLETE; live conformance PASS; **WS6-B closure remains AUTHORITY-RESERVED**

---

## WS6B-I-D1 — Pre-Implementation Approval Record

All sixteen gates completed before the first behavioural edit. Full record with evidence locators: ledger §2 (`WS6B-XM8-INTERIM-DRIFT-LEDGER-01.md`).

| Gate | Result | Summary |
|------|--------|---------|
| IMP-B01 | PASS | Instrument recorded verbatim in programme history before any edit |
| IMP-B02 | PASS | HEAD `6217047b…` unchanged; working-tree attribution recorded |
| IMP-B03 | PASS | Manifest `d7cfbe58…`, membership 398, independently recomputed |
| IMP-B04 | PASS | S1/S2/new-pin digests recomputed exact-match to §3.1/§3.2/§12.3 |
| IMP-B05 | PASS | S1 permitted regions confirmed (`_execute_cluster_stage` + collective-output construction) |
| IMP-B06 | PASS | Frozen contracts verified (`api_freeze_manifest.json`: 28 frozen error codes, none modified) |
| IMP-B07 | PASS | Pause #1 narrow exception applicable — enrichment scope within the exception text |
| IMP-B08 | PASS | Pause #2 continuing-use boundary confirmed — accepted WS6-A pathway only |
| IMP-B09 | PASS | Pause #5/O-R10 preserved — consensus engine unwired (zero imports in `chorais/**`) |
| IMP-B10 | PASS | R-28 limitation contract specified — pre-dispatch fail-closed gate |
| IMP-B11 | PASS | LIVE-B01..B08 fixture plan confirmed — LIVE-G0 G0-01..G0-15 before invocation |
| IMP-B12 | PASS | Interim drift ledger established before the first behavioural edit |
| IMP-B13 | PASS | Targeted regression baseline green (276 + 131+4 + 222+4 + 94+404 subtests; sanity 166/166) |
| IMP-B14 | PASS | No excluded surface required modification (S1 confined to `stage_executor.py`) |
| IMP-B15 | PASS | All thirteen standing pauses reconciled |
| IMP-B16 | PASS | No new semantic or frozen API contract — additive enrichment only |

**S2 determination (§3.2):** `chorais/runtime/runtime_loop.py` descriptive surfaces inspected (module head, `personaClusterTransitionsDeclarativeOnly: bool = True`, `DefaultRuntimeLoop` docstring). Existing descriptions accurately reflect WS6-B behaviour; per §3.2 the file was left **byte-identical** (`703f1307…`). **S2: not exercised.**

---

## WS6B-I-D2 — Certified-Surface Implementation Report

### Authorised surfaces

| Surface | Authority | Disposition | Pre-edit digest | Final digest (recomputed 2026-12-17) |
|---------|-----------|-------------|-----------------|--------------------------------------|
| `chorais/runtime/stage_executor.py` | S1 (§3.1) — bounded behavioural | MODIFIED, additive only | `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` | `905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844` |
| `chorais/runtime/runtime_loop.py` | S2 (§3.2) — descriptive-only | **NOT MODIFIED** (descriptions accurate) | `703f1307…` | `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae` (unchanged) |

The final S1 digest subsumes four ledgered digest transitions (rows 1, 3, 5 of the interim ledger): the behavioural enrichment (row 1), the Authority-directed constant-rename import/use sites (row 3), and descriptive docstring accuracy in `_execute_persona_stage`/`_parallel_persona_work` (row 5, behaviour byte-identical). See D13 for the attribution of the rename acts.

### Excluded surfaces — all verified outside S1 modification authority

| Surface | §3.3 status | Final digest (recomputed 2026-12-17) | Modified under WS6-B? |
|---------|-------------|--------------------------------------|------------------------|
| `chord/ir/effective_builder.py` | EXCLUDED | `30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209` | **NO** under the §3.3 schedule; changed under ledger rows 2/4 by the separate Authority-directed rename act (retrospective attribution requested — D13) |
| `chord/bootstrap/assembly_lowering.py` | EXCLUDED | `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` | NO — byte-identical throughout; new-pin candidate (D13) |
| `chord/bootstrap/chord_to_scena.py` | EXCLUDED | `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23` | NO |
| `chorais/cli/main.py` | EXCLUDED | — | NO |
| `chorais/runtime/persona_executor.py` | EXCLUDED | — | NO |
| `chorais/runtime/parallel_coordinator.py` | EXCLUDED | — | NO |
| `cognition/io/validator.py` | EXCLUDED | — | NO |
| `cognition/consensus/engine.py` | EXCLUDED | — | NO (remains unwired) |
| Chord grammar/parser, EMR journal/replay, provider transports | EXCLUDED | — | NO |

### Evidence-infrastructure files (not certified surfaces; unpinned)

- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6B-LIVE-RUNNER-01.py` (live acceptance runner)
- `tests/unit/test_ws6b_collective_results.py` (WS6-B battery, 38 tests)
- `tests/fixtures/cluster/ws6b_*.chord` (nine authored fixtures)
- Test-file import/usage updates for the Authority-directed rename (unpinned mechanical consequences, §4a note (c))
- Fixture comment correction: `tests/fixtures/cluster/ws6b_cluster_live.chord` (stale prose removed; unpinned; no unit-test references)

**B-CS01:** PASS — only S1 was behaviourally modified among certified surfaces; all other certified/excluded surfaces retain their accepted digests or were changed solely by the separately attributed rename act.

---

## WS6B-I-D3 — Collective-Result Contract and Type Integrity

### Additive envelope (backward-compatible with accepted WS6-A consumers)

Existing WS6-A keys preserved verbatim with accepted meanings: `output`, `selected_persona`, `cluster`, `members`, `arbitration`. WS6-B additive keys:

- **`selected`** — explicit selection record: `participant_key`, `output_key` (member name), `non_selected` (names), `persona`, `value`, `value_type`, `typed` (bool)
- **`dissent`** — honest availability record: `available` (always `false` on the canonical pathway), `evidence` (empty), `mechanism` (`null`), `note` (never claims unanimity), `not_dissent` (explicit classification of non-selected/failed/refused members as NOT dissent)
- **`multiplicity`** — R-28 classification: `classification` (`single_output_materialisation`), `unsupported_member_declarations`, `note` (limitation of record)

No key was removed, renamed or re-meaninged; no second materialisation engine or binding resolver was introduced; no new frozen public envelope was created (IMP-B16, B-G01, B-G16, B-CS02).

### Typed selected-value preservation (§5.2)

`selected.typed = true` with `value_type ∈ {object, string, number, integer, boolean}` and `value` carrying the actual structured value — distinguished from the string presentation in `output`. Battery evidence: `test_bg04_typed_selected_value_object`, `test_bg04_typed_field_types_intact` (object/array/number/boolean/null-typed fields survive intact), `test_bg05_typed_selected_value_plain_string` (string case). Live evidence (B-CS03/LIVE-B05): the downstream stage consumed `selected.value.statement` as a number/string field, NOT a stringified approximation (`WS6B-LIVE-RUNNER-OUTPUT-01.txt` LIVE-B05 PASS).

Existing WS-3 absence semantics remain binding (null vs absent preserved under accepted semantics; `test_bcs03_*`).

---

## WS6B-I-D4 — Arbitration, Dissent and Failure Evidence

### Deterministic arbitration (unchanged)

`first_non_empty` preserved exactly: deterministic participant ordering (`arbitration.members_considered` = participant keys `persona:<Name>#<n>`), selection from eligible successful contributions only, refused/failed members excluded, explicit `runtime.stage.cluster_arbitration_empty` failure on all-empty, classification `deterministic_minimal_arbitration` recorded. Battery: `test_col_b10_deterministic_arbitration_unchanged`. Live: LIVE-B03 PASS over actual model contributions (`WS6B-LIVE-RUNNER-OUTPUT-01.txt`).

### Dissent — never fabricated

The canonical cluster pathway has no wired dissent-generation mechanism; the envelope records this explicitly (`dissent.available = false`, `mechanism = null`, `note` never claims unanimity). Battery: `test_bg07_dissent_honest_absence`, `test_col_b06_dissent_never_fabricated`, `test_col_b03_failure_is_not_dissent`. Live: B-G07-live PASS.

Mandatory distinctions all hold:

- Non-selection → recorded in `selected.non_selected` + `dissent.not_dissent.non_selected_members`; **not** dissent
- Governance refusal → `arbitration.refused_members` + per-member admission-site attribution; **not** dissent and not expert objection
- Provider failure → `arbitration.failed_members` + `runtime.stage.persona_execution_failed` attribution; **not** dissent
- Empty contribution → honest empty success, skipped by arbitration; not necessarily dissent
- Informational veto flags → no blocking semantics introduced (B-G09); WS-4 QUORUM remains a join-completion rule

### Failure and refusal — distinct and attributable

Battery: `test_col_b03_failed_member_attributable_no_false_selection`, `test_col_b04_refusal_attributable_never_selected`, `test_col_b04_refusal_distinct_from_dissent_and_failure`. Refused or failed contributions never become successful selected values; all-empty arbitration fails explicitly (`test_col_b05_all_empty_fails_explicitly`, provenance recorded). No new error taxonomy; cluster error codes remain the plain-string WS6-A precedent (Q3 qualification preserved). No negative path silently produced a successful collective result (§13 of the parent commission — all negative paths in D10).

---

## WS6B-I-D5 — R-28 Explicit-Limitation Conformance (fail-closed)

Authority disposition §7.2 implemented exactly:

- **Pre-dispatch fail-closed gate** in `_execute_cluster_stage`: any member persona declaring `io_schema.outputs.multiplicity` ≠ absent/`"single"` fails the stage BEFORE member dispatch with the loud error `runtime.stage.authored_cluster_output_multiplicity_unsupported`.
- Battery: `test_col_b09_fails_loudly_pre_dispatch`, `test_col_b09_no_member_dispatch` (zero member fan-out on the gate), `test_col_b09_no_collective_provenance`, `test_col_b09_no_synthetic_outputs` — fixture `tests/fixtures/cluster/ws6b_cluster_multiplicity_unsupported.chord`.
- Live: **B-R28-single** PASS — the live envelope carries the R-28 fail-closed classification; unsupported multiple-output execution would fail explicitly (`WS6B-LIVE-RUNNER-OUTPUT-01.txt`).
- Authored multiplicity declarations preserved (not stripped); multiple-input vs multiple-output distinguished; single-output behaviour unchanged; existing CIET validator untouched; `io_multiplicity` remains inventory-only and is NOT wired into CIET; `MultiplicityViolation` machinery is NOT represented as enforcing authored cluster multiplicity.

**R-28 remains OPEN.** WS6-B does not self-close the concern; full multiple-output materialisation remains an R-28 obligation for WS6-C or a separately commissioned successor (recorded in D14).

---

## WS6B-I-D6 — Generic WS-3 Binding and CLI Evidence

- **Whole-envelope reference paths** through the accepted `stages.` model: `test_bg11_generic_ws3_whole_marker_paths` (no cluster-specific namespace, no second resolver).
- **Selected typed value consumption by a downstream stage**: `test_col_b07_selected_value_consumed_downstream`, `test_bcs03_typed_fields_survive_downstream`, `test_bcs03_downstream_stage_executed` — fixture `ws6b_cluster_typed_downstream.chord`. Live: LIVE-B06 PASS — the Echo stage consumed `${stages.Deliberate.selected.value.statement}` through the accepted WS-3 reference contract.
- **Declared composition output**: `test_col_b02_declared_ws3_outputs` (declared outputs preserved through the collective envelope).
- **CLI JSON presentation with types preserved**: `test_col_b08_cli_json_types_preserved` (B-G12) — envelope and typed values survive JSON rendering.
- Negative references fail loudly: `test_col_b12_invalid_collective_reference_fails_loudly` (B-CS03 negative path).

---

## WS6B-I-D7 — Governance and Ceiling Regression

- **Governance admission before member execution** preserved: refusal-route battery `test_col_b04_*`; live SECTION 1 all-refused scenario — all three members refused at the admission gate with **zero transport invocations** (`WS6B-A.zero-wire` PASS), refusal attributable per member at the persona admission site.
- **Cluster ceiling enforcement** preserved: `test_cluster_ceiling_enforced_before_fanout` (ceiling gate precedes member fan-out; Q5 seam unchanged).
- **No unauthorised collective action**: refusal/failure never selected (D4); envelope is a result record, not an execution permission.
- **Regression**: targeted integration population 761 passed / 410 subtests / 0 failed (cluster, execution-cluster, x4112, WS5-A/B/C, WS-4, WS-3, EMR, XM8 lockdown, sanity-negative, WS6-A dispatch, WS6-B battery). XM8 lockdown subfailures are EXACTLY the two currently-mismatched pinned surfaces (ledger rows 1–5 aggregate) — **zero unexplained drift**. Full unit suite 11,033/12/0 (D12).

---

## WS6B-I-D8 — LIVE-B01..B08 Execution Evidence

**Source:** `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6B-LIVE-RUNNER-OUTPUT-01.txt` (run 3 — governed live batch, remote Ollama endpoint, mandatory baseline `gemma4:12b`). Runner: `WS6B-LIVE-RUNNER-01.py`. Final verdict: **PASS** (SECTION 1 refusal = PASS, SECTION 2 G0 gate = PASS, SECTION 3 live = PASS, SECTION 4 global = PASS; 4 authorised-endpoint invocations ∈ planned bounds [3,4]).

### Environment blocker resolution (no runtime modification)

The LAN EHOSTUNREACH blocker (ledger §4c/§4d) was resolved by a full Zed quit-and-relaunch, which refreshed the macOS Local Network (TCC) attribution for Zed's spawned interpreters. The venv interpreter then reached the governed endpoint (`REACHABLE 200`). **No runtime, provider, transport or governance code was modified** — the existing `CHORAIS_OLLAMA_ENDPOINT` canonical configuration and LIVE-G0 safeguards were used as-is; the runner's `OLLAMA_ENDPOINT` compatibility mapping was explicit and recorded (G0 evidence in the log).

### Gate results

| Gate | Result | Evidence |
|------|--------|----------|
| LIVE-B01 | PASS | All three authored cluster members (Summariser, Critic, RefusedWitness) dispatched and executed against the actual authorised live LLM; spy capture + member-format wire payloads recorded |
| LIVE-B02 | PASS | Each live response passed strict parsing and CIET validation: `structured.content` object with `statement:string`, `confidence:number`; no repair, no retry |
| LIVE-B03 | PASS | Deterministic `first_non_empty` arbitration over eligible live contributions; selected participant among considered members; refused/failed excluded |
| LIVE-B04 | PASS | Selected and non-selected contributions attributable: explicit `non_selected` list; each non-selected member's structured contribution preserved |
| LIVE-B05 | PASS | Typed collective values survive materialisation: downstream received the actual selected typed object (`value_type: object`, `typed: true`) |
| LIVE-B06 | PASS | Downstream Consume stage (Echo) consumed the selected member's typed statement via `${stages.Deliberate.selected.value.statement}`; declared downstream_output equals stage output |
| LIVE-B07 | PASS | Governance refusal prevents any prohibited provider invocation and any successful collective result; per-member attribution; distinct from dissent and failure (SECTION 1 all-refused, zero wire calls) |
| LIVE-B08 | PASS | Actual provider/model attribution: every wire payload model and every Ollama model echo = `gemma4:12b`; `provider: "ollama"` in every member's provider_metadata; the canonical `"default"` resolutions and their recorded substitution are logged |

Additional live checks: B-NSO-01..03 PASS (native JSON-Schema `format` parity with the certified WS5-C translation; exact wire options; schema-less Echo fallback preserved), B-G07-live PASS (dissent never fabricated under live execution), B-R28-single PASS (D5).

### Honest qualifications (recorded, not silent)

1. **Model identity presentation**: `provider_metadata.model` remains the pre-substitution canonical literal `"default"` in the envelope; the actual model (`gemma4:12b`) is attributed via the runner's recorded substitution table plus the wire payload model and the Ollama model echo (`GLOBAL.model-attribution` PASS). This is an R-30-adjacent presentation characteristic; R-30 remains OPEN (D14).
2. **Refusal-exclusion evidence route**: per-member targeted refusal at arbitration time is unreachable on the accepted pathway (refusal occurs at admission, before contribution); LIVE-B07's refusal-exclusion semantics are therefore evidenced by the SECTION 1 all-refused zero-cost scenario plus the battery's `test_col_b04_refusal_attributable_never_selected`. Weaker/alternative evidence classes were not used to claim a stronger requirement — both routes are canonical-pathway evidence and are cited explicitly.
3. **Runner fix history**: runs 1 and 2 failed on runner-shape defects only (refusal-route provenance shape, per ledger §4c; success-route envelope source `accumulated_outputs["stage_Deliberate"]`; name-vs-participant-key conflation) — recorded for attribution continuity; run 3 is the clean governed PASS. No implementation defect was identified by any run.

### LIVE-G0 compliance

G0-01..G0-13 (as applicable to this batch) all PASS in SECTION 2: instruments recorded, endpoint reachable, authorised model set verified (baseline + supplementary presence-checks only — the baseline was exclusively invoked), model-fallback guard, backend registration via conformance-checked `register_backend`, explicit env mapping, redaction active (`<REDACTED-ENDPOINT>` throughout), bounded invocation population, no retry loop (AST-verified), no mock fallback, single governed batch. No endpoint value or credential appears in any evidence file.

---

## WS6B-I-D9 — B-G01..B-G18 Acceptance Matrix

| Gate | Requirement | Result | Evidence |
|------|-------------|--------|----------|
| B-G01 | Typed collective envelope produced | PASS | `test_bg01_envelope_structure_additive`; live envelope (D8) |
| B-G02 | Authored cluster identity preserved | PASS | `test_bg02_cluster_identity_preserved`; live `cluster: LiveDeliberationCluster/1.0.0` |
| B-G03 | All member contributions attributable | PASS | `test_bg03_member_contributions_attributable`; LIVE-B04 |
| B-G04 | Selected result and type preserved | PASS | `test_bg04_typed_selected_value_object`, `test_bg04_typed_field_types_intact`, `test_bg05_typed_selected_value_plain_string`; LIVE-B05 |
| B-G05 | Deterministic decision procedure recorded | PASS | `test_bg05_decision_attribution_reaches_provenance`; `test_col_b10_*`; LIVE-B03 |
| B-G06 | Non-selected contributions preserved | PASS | `test_bg06_non_selected_contributions_preserved`; LIVE-B04 |
| B-G07 | Dissent evidence represented honestly | PASS | `test_bg07_dissent_honest_absence`; B-G07-live |
| B-G08 | Failure/refusal distinguished from dissent | PASS | `test_col_b03_failure_is_not_dissent`, `test_col_b04_refusal_distinct_from_dissent_and_failure`; SECTION 1 |
| B-G09 | Informational veto semantics preserved | PASS | Battery veto-flag assertions (no blocking semantics introduced); WS-4 QUORUM unchanged |
| B-G10 | All-empty arbitration fails explicitly | PASS | `test_col_b05_all_empty_fails_explicitly`, `test_col_b05_provenance_records_empty_arbitration` |
| B-G11 | Generic WS-3 downstream consumption | PASS | `test_bg11_generic_ws3_whole_marker_paths`; LIVE-B06 |
| B-G12 | Declared CLI output correct | PASS | `test_col_b08_cli_json_types_preserved` |
| B-G13 | R-28 multiplicity assessed | PASS | `test_bg13_multiplicity_single_classification`; B-R28-single; D5 |
| B-G14 | Governance and ceilings unchanged | PASS | `test_cluster_ceiling_enforced_before_fanout`; SECTION 1; targeted 761 green |
| B-G15 | Member-level EMR compatibility preserved | PASS | EMR journal/replay suites green post-change (marker popped before journaling — ledger §4 verification); `test_typed_cluster_member_records_unchanged` |
| B-G16 | No consensus wiring or voting introduced | PASS | `test_bg16_no_consensus_wiring`, `test_bg16_no_consensus_or_voting_keys`; zero consensus imports in `chorais/**` |
| B-G17 | Existing WS6-A regression green | PASS | Targeted integration 761/0 incl. WS6-A dispatch; full suite D12 |
| B-G18 | XM8 drift fully attributed | PASS | Lockdown subfailures exactly ledger rows 1–5; zero unexplained drift |

**18/18 PASS.** (38/38 battery tests green: `tests/unit/test_ws6b_collective_results.py`.)

---

## WS6B-I-D10 — COL-B01..B12 End-to-End Evidence

Evidence-class legend: **CE** = canonical Chord execution (authored `.chord` fixture through the runtime); **LE** = actual live LLM execution; **CT** = component/contract test.

| ID | Scenario | Class | Required outcome | Result | Evidence |
|----|----------|-------|------------------|--------|----------|
| COL-B01 | Two-member cluster | CE | Typed contributions and selected result | PASS | Battery envelope tests on authored fixtures (`test_bg01_*`, `test_bg02_*`) |
| COL-B02 | Three-member cluster | CE | Deterministic selection + non-selected preservation | PASS | `test_col_b02_envelope_additive_over_ws6a`, `test_col_b02_declared_ws3_outputs`; also LE (three live members) |
| COL-B03 | Member failure | CE | Failure attributable, no false selection | PASS | `test_col_b03_*` (fixture-driven negative path) |
| COL-B04 | Governance refusal | CE + LE | Refusal distinct from dissent | PASS | `test_col_b04_*`; live SECTION 1 all-refused zero-cost scenario |
| COL-B05 | All-empty cluster | CE | Explicit arbitration failure | PASS | `test_col_b05_*` (`ws6b_cluster_all_empty.chord`) |
| COL-B06 | Dissent-bearing member | CT | Dissent preserved where authored; never fabricated | PASS | `test_col_b06_member_dissent_data_preserved`, `test_col_b06_dissent_never_fabricated` (no wired dissent mechanism exists — absence recorded honestly) |
| COL-B07 | Collective downstream binding | CE | Selected field consumed by next stage | PASS | `test_col_b07_selected_value_consumed_downstream` (`ws6b_cluster_typed_downstream.chord`); LE echo of the same route |
| COL-B08 | CLI JSON output | CE | Envelope and types preserved | PASS | `test_col_b08_cli_json_types_preserved` |
| COL-B09 | Cluster multiplicity | CE | Explicit limitation (fail-closed) | PASS | `test_col_b09_*` (`ws6b_cluster_multiplicity_unsupported.chord`); live B-R28-single |
| COL-B10 | Existing arbitration compatibility | CE | `first_non_empty` semantics unchanged | PASS | `test_col_b10_deterministic_arbitration_unchanged`; LE LIVE-B03 |
| COL-B11 | Replay boundary | CE | Member-level EMR preserved, no collective journal claim | PASS | EMR journal/replay suites green; no collective-journal modification (B-G15) |
| COL-B12 | Negative references | CE | Missing/unsupported fields fail explicitly | PASS | `test_col_b12_invalid_collective_reference_fails_loudly` |

**12/12 addressed.** Where the evidence class is CT (COL-B06 only), this reflects the honest reality that no wired dissent-generation mechanism exists on the canonical pathway — the parent commission's §5 "record absence honestly" requirement is satisfied by exactly that recording, with no fabricated dissent. The Commission's stronger-class scenarios (B01, B02, B04, B07, B08) all carry CE-class battery evidence; B01/B02/B04/B07 additionally carry LE-class live evidence through the same canonical pathway.

Negative-path acceptance (§13): missing member (`test_missing_member_carriage_fails_attributably`), invalid member identity (`test_invalid_member_identity_fails_attributably`), failed member (COL-B03), refused member (COL-B04), all-empty (COL-B05), unsupported decision procedure and ceiling exceedance (`test_cluster_ceiling_enforced_before_fanout` + WS6-A negative suite), invalid collective reference (COL-B12), unsupported output multiplicity (COL-B09), invalid member schema (`test_invalid_member_schema_fails_attributably`), incompatible schema (WS5-C schema battery, targeted population). Every failure remains attributable; no negative path silently produced a successful collective result.

---

## WS6B-I-D11 — B-CS01..B-CS04 Compliance

| Gate | Requirement | Result | Evidence |
|------|-------------|--------|----------|
| B-CS01 | Only authorised certified surfaces modified | PASS | D2 — S1 only; excluded surfaces retain accepted digests except the separately attributed rename rows (D13) |
| B-CS02 | Existing WS6-A execution remains compatible | PASS | WS6-A dispatch suite green in targeted population; envelope backward-compatible (`test_col_b02_envelope_additive_over_ws6a`) |
| B-CS03 | Typed collective fields survive WS-3 downstream consumption | PASS | `test_bcs03_*`; LIVE-B05/LIVE-B06 |
| B-CS04 | Dissent not fabricated from non-selection, failure or refusal | PASS | `test_bg07_*`, `test_col_b06_dissent_never_fabricated`; B-G07-live; `not_dissent` classification |

---

## WS6B-I-D12 — Full Unit Regression Report

**The mandated single implementation-completion run** (executed at the final behavioural baseline, per §13.2 of the instrument):

```
tests/unit tests/mvp → 11,033 passed / 12 skipped / 0 failed (798 subtests passed)
```

**Exact count reconciliation** vs the accepted WS6-A full-unit baseline (10,760 passed / 12 skipped / 0 failed, `tests/unit` only):

| Component | Count |
|-----------|-------|
| Accepted WS6-A baseline | 10,760 |
| `tests/mvp` collection added to the executed population (XM8 lockdown, XM7, integration/example corpora) | 235 |
| WS6-B battery (`test_ws6b_collective_results.py`) | 38 |
| **Total** | **11,033** (exact) |

Zero unexplained failures. The only subfailures are the two authorised drift surfaces (ledger rows 1–5 aggregate: `stage_executor.py` `905321e1…` vs pinned `205132ef…`; `effective_builder.py` `30c55efe…` vs pinned `c0f33e9c…`) — fully attributed, to be discharged by the D13 re-freeze.

Per the binding testing policy (§13): after this passing run, the suite SHALL NOT be rerun for documentation, recording, evidence consolidation, manifest-only re-freezing or Authority review. No material behavioural change has occurred since the run (live-runner and fixture-comment corrections are evidence infrastructure, not behaviour).

---

## WS6B-I-D13 — XM8 Interim Preservation and Re-freeze Proposal (PROPOSAL ONLY — no manifest edit)

### Starting baseline (verified)

- Manifest `tests/fixtures/mvp/lockdown_manifest.json` — SHA-256 `d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33`, membership 398, recomputed independently at ledger open (2026-12-16) and again 2026-12-17. **Unchanged throughout WS6-B.**

### Interim drift ledger (all attributed)

Ledger `.fugue/state/CHORAIS-MVP-ER/WS6B-XM8-INTERIM-DRIFT-LEDGER-01.md`, rows 1–5, each attributed to the governing instrument or the Authority's direct in-session direction:

| Row | File | Transition | Purpose |
|-----|------|-----------|---------|
| 1 | `chorais/runtime/stage_executor.py` | `205132ef…` → `b47638be…` | S1 bounded behavioural implementation |
| 2 | `chord/ir/effective_builder.py` | `c0f33e9c…` → `42d115a3…` | Authority-directed constant rename (identifier only) |
| 3 | `chorais/runtime/stage_executor.py` | `b47638be…` → `43cd2788…` | Rename import/use sites (rendered output byte-identical) |
| 4 | `chord/ir/effective_builder.py` | `42d115a3…` → `30c55efe…` | Authority-directed marker VALUE change `"__ws5a_authored_persona__"` → `"__authored_persona__"` |
| 5 | `chorais/runtime/stage_executor.py` | `43cd2788…` → `905321e1…` | Descriptive docstring accuracy only (non-executable) |

XM8 lockdown subfailures at every check = exactly these transitions; **zero unexplained drift**. §4c/§4d record the integration validation and the live-run state.

### Consolidated WS6-B re-freeze proposal (subject to separate Authority issue)

**No manifest modification has occurred or is authorised by this evidence.** Proposed surgical changes at the authorised re-freeze:

| Entry | Type | From digest | To digest (recomputed 2026-12-17) |
|-------|------|-------------|------------------------------------|
| `chorais/runtime/stage_executor.py` | Re-pin | `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` | `905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844` |
| `chord/ir/effective_builder.py` | Re-pin | `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4` | `30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209` |
| `chord/bootstrap/assembly_lowering.py` | **New pin** (§12.3 approval in principle) | — (unpinned) | `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` |

Resulting membership: **399** (398 + 1), absent any other authorised membership change. `assembly_lowering.py` remains byte-identical to its §12.3 approved digest, so the "behaviourally unchanged" condition holds exactly. Surgical line substitution only; historical rebaseline records inside the manifest never touched.

### Retrospective rename-attribution request (returned for Authority decision)

Ledger rows 2–5 (the `AUTHORED_PERSONA_ARGUMENT_KEY` rename and the `"__authored_persona__"` marker value change) modify `chord/ir/effective_builder.py`, which the operative instrument **excludes** from WS6-B modification (§3.3). They were executed on the Authority's direct in-session direction and recorded as such (§4a/§4b), but **no formal certified-surface determination was issued for them**. Per the Authority's clarification, this is returned as a **narrow retrospective attribution request**: ratify rows 2–5 as an Authority-directed discrete naming act, with the resulting digests joining the consolidated re-freeze as tabled above. Blast-radius evidence: zero frozen-API impact; zero fixture/golden/freeze-manifest occurrence; marker popped before journaling (EMR suites green); definition is the single code occurrence; behavioural equivalence evidenced by 38/38 battery, 761 targeted, 11,033/12/0 full suite, chord sanity green.

### Descriptive-correction provision (recommended for the re-freeze instrument)

Two excluded surfaces now carry descriptively stale `__ws5a_authored_persona__` prose (no behavioural claim affected): `chord/bootstrap/assembly_lowering.py` docstring and `chord/conformance/dispositions.py` (two mentions; Q6-restricted). Per the Q6 precedent neither was edited. A minimum descriptive correction SHOULD be authorised alongside the re-freeze if the Authority wishes the prose aligned; no edit is proposed in advance.

---

## WS6B-I-D14 — Residual Concerns and Successor Dependencies

### Open concerns (unchanged — none closed, merged or reassigned)

| Concern | Status | WS6-B interaction |
|---------|--------|-------------------|
| R-17 | OPEN, Level-S tool-work obligation | Untouched |
| R-27 | OPEN, persona/tool co-execution | Untouched |
| R-28 | OPEN, cluster multiplicity | Fail-closed limitation implemented (D5); full multiple-output materialisation remains an obligation for WS6-C or a separately commissioned successor |
| R-29 | OPEN, stage-level model provenance | Provider metadata preserved member-level; stage-level provenance unchanged |
| R-30 | OPEN, provider-identity representation | The `"default"` → actual-model presentation characteristic is R-30-adjacent (D8 qualification 1); R-30 remains the governing concern |

### Carried WS6-A qualifications (all preserved, attributable in WS6-B/C evidence)

Q1 builder-internal reserved-key guard; Q2 test-only identity-missing route; Q3 cluster refusal diagnostics outside `canonical_errors`; Q4 empty-output honest-success semantics; Q5 cluster ceiling integration seam; Q6 stale cluster rows in `dispositions.py` (extended descriptively by the rename staleness — D13 provision); Q7 `runtime_loop.py` descriptive-only.

### Successor dependencies

- **WS6-C** (mandatory, unopened): full collective governance, provenance, replay and live conformance; R-28 full materialisation; post-WS6-C standing-pause review (thirteen pauses).
- **WS6-D** (optional stretch, unopened): voting, blocking veto, delegated authority, chairmanship, institutional deliberation, nesting — all separately governed; nothing introduced here.
- **EMR**: collective-output journalling and replay reserved to a separate EMR commission; no journal/replay contract touched.
- **O-R10 / pause #5**: consensus engine remains unwired; WS-4 QUORUM remains a completion rule.
- **Pause #1 narrow exception expires upon formal WS6-B closure.**

---

## WS6B-I-D15 — Authority Completion Recommendation

The Executor recommends the Authority consider:

1. **WS6-B implementation: COMPLETE.** All mandated populations executed green: B-G01..G18 (18/18), COL-B01..B12 (12/12), B-CS01..CS04 (4/4), IMP-B01..B16 (16/16), LIVE-B01..B08 (8/8 PASS) — deterministic and live evidence classes both exercised on the canonical authored pathway.
2. **Live conformance: PASS** — actual `gemma4:12b` contributions through strict parsing, CIET validation, deterministic arbitration, typed materialisation and typed downstream WS-3 consumption, under full LIVE-G0 governance, with the environmental blocker resolved without any runtime modification.
3. **Full unit regression: ACCEPTED** — 11,033 passed / 12 skipped / 0 failed with exact baseline reconciliation (10,760 + 235 + 38).
4. **Retrospective attribution ruling requested** for ledger rows 2–5 (the Authority-directed phase-neutral persona-argument rename affecting the excluded surface `chord/ir/effective_builder.py`).
5. **Consolidated WS6-B XM8 re-freeze: requested as a separate Authority act** — two re-pins + one new pin (`assembly_lowering.py`), membership 398 → 399, with the optional descriptive-correction provision (D13).
6. **WS6-B closure: remains AUTHORITY-RESERVED.** The Executor has not closed WS6-A-style phases and does not close WS6-B. The narrow pause #1 exception expires upon formal closure.
7. **WS6-C/D and WS-7 remain unopened.** No consensus, institutional-governance, journalling, remote-push or publication authority is granted or assumed.

---

**Final verification (2026-12-17):** all cited digests independently recomputed at evidence-write time (S1 final `905321e1…`; S2 unchanged `703f1307…`; `effective_builder.py` `30c55efe…`; `assembly_lowering.py` `26187b5d…`; `chord_to_scena.py` `76ec5e1b…`; manifest `d7cfbe58…`/398; HEAD `6217047b…`).

**End of WS6B-IMPLEMENTATION-EVIDENCE-01.md.**
