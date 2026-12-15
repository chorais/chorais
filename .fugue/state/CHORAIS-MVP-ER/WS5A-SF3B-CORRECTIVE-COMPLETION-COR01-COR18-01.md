# WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md

**Workstream:** CHORAIS-MVP-ER-01-WS-5 (Phase WS5-A, Canonical Single-Persona Execution)
**Document class:** Corrective-phase completion package (Executor return; NOT an Authority determination)
**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Date:** 2026-12-15
**Governing disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01.md`)
**Parent instruments:**
- AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01
- WS5-A2-P-PROVIDER-AND-MATERIALISATION-01
**Evidence baseline:** PRM-D1..D14 (`.fugue/state/CHORAIS-MVP-ER/WS5A-P5-CONSOLIDATED-AUTHORITY-RETURN-PRM-D1-D14-01.md`) and the P4 preservation package (`.fugue/state/CHORAIS-MVP-ER/WS5A-P4-PRESERVATION-ASSESSMENT-AND-REFREEZE-PREPARATION-01.md`) remain unchanged and traceable; this package reports only the SF-3(b)/SF-4 corrective phase.

---

## 1. Scope of this return

This package dispositions the corrective phase mandated by the P5 disposition:

- D-5 / SF-3(b): the narrow bootstrap persona-executor injection correction (`chord/bootstrap/run_chord.py`), executed.
- D-6 / SF-4: bounded revalidation of PA-16 via literal CLI conformance (SF4-T1..T8), executed.
- §8: COR-01..COR-18 corrective acceptance gates, assessed below.
- §9: post-correction regression and preservation baseline, established.
- §10: documentation-designator evidence, prepared.
- §15: completion recommendation, returned as a recommendation only.

**WS5-A closure is NOT self-certified.** All classifications in this package are Executor recommendations for Authority adjudication.

---

## 2. SF-3(b) correction — implementation record

**Authorising provision:** P5 disposition D-5 ("SF-3(b): CORRECTION AUTHORISED"), §5.2. The disposition authorises the minimum dependency-wiring change necessary for the accepted persona-dispatch path, with `chord/bootstrap/run_chord.py` as the primary permitted surface.

**Implemented change (verified against current source on 2026-12-15):**

- `chord/bootstrap/run_chord.py:555` — new module-level function `_build_persona_executor(runtime_context)` which materialises the **existing** `PersonaExecutor` over the mock-first provider registrations (`MockProviderAdapter`), preserving provider injection and governance admission unchanged.
- `chord/bootstrap/run_chord.py:842` — the existing `DefaultStageExecutor` construction now receives `persona_executor=_build_persona_executor(runtime_context)`.

**COR-01 verification:** the exact bootstrap constructor site was verified against current source before editing (disposition §5.2 "The Executor SHALL verify the current source before editing"). The P5 disposition located the site at "lines 808–815, subject to current-source verification"; the verified current source places the `DefaultStageExecutor` construction at line 842. The constructor identity is unchanged; the digest evidence below records the file's post-edit state.

**COR-02 verification:** only authorised implementation surfaces were modified in the corrective phase:

- `chord/bootstrap/run_chord.py` — SF-3(b), newly authorised by the P5 disposition (ledger drift row 3).
- `chorais/runtime/stage_executor.py` — already within the certified-surface §3.3 schedule ("Persona stage-kind dispatch"); the marker-resolution extension is flagged for Authority adjudication (§4 below).
- Additive tests, fixtures and documentation matrices.

No other certified, pinned or frozen surface was touched.

**COR-03 verification:** the dependency supplied is the **existing** `PersonaExecutor` (imported from `chorais.runtime.persona_executor`, digest `f0588c91…` = manifest pin, never modified). No second persona executor, no new provider resolver, no new constructor contract beyond the additive optional field already recorded at ledger row 2.

**XM8 attribution:** ledger drift row 3, `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md`, records authorising provision, pre-edit digest `6ebbb09f…`, post-edit digest `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555`, and the corrective validation battery. Proposed re-pin: `6ebbb09f…` → `1280925b…` (draft; see §8).

---

## 3. SF-4 revalidation — persona-argument marker resolution (implementation record)

**Authorising basis:** P5 disposition D-6 ("SF-4: RETURN FOR BOUNDED REVALIDATION"), §6 mandatory tests SF4-T3..T5/T7 require field-keyed references to resolve per the existing WS-3 contract and missing fields to fail explicitly.

**Implemented change (verified against current source):**

- `chorais/runtime/stage_executor.py:801-820` — inside `_execute_persona_stage`, after the C-8a counter computation (~line 800): `invocation_index` is computed from `state.stage_locals["__tool_call_count__"]`; the **existing** `_ws3a_resolve_authored_container` resolver (line 2901) is invoked on the authored persona arguments; a `marker_error` returns via the existing `_result_from_error` loud path; otherwise `arguments = resolved_arguments`.

**Contract compliance:**

- **No second resolver** — the same `_ws3a_resolve_authored_container` machinery used by the accepted WS-3/WS-3a paths is reused; no new binding namespace.
- **No silent literal serialisation** — unresolved markers fail loud (`binding.reference.unresolved_path`), demonstrated by the negative fixture.
- **Parallel rows untouched** — the change sits inside the single-persona `_execute_persona_stage` path only; the parallel interception at `_execute_stage` entry precedes kind dispatch and remains unchanged (PA-21).

**AUTHORITY ADJUDICATION ITEM (a) — PROMINENT:** the P5 disposition D-5 authorised the `run_chord.py` bootstrap wiring specifically. The stage_executor marker-resolution change applies the **already-authorised stage_executor surface** (certified-surface §3.3 row "Persona stage-kind dispatch"; disposition §8 permitted purpose "Return persona results through the WS-3 binding model") to persona-argument resolution using the **same accepted resolver**. The Executor assesses this as within the existing surface authorisation, but records it explicitly in ledger row 2's SF-4 revalidation addendum and flags it here for Authority review. If the Authority disagrees, the smallest corrective determination is to limit the extension's retrospective attribution; the implementation itself is required to satisfy SF4-T3..T5/T7, which the disposition makes mandatory.

---

## 4. COR-01..COR-18 acceptance matrix

Evidence: `tests/unit/test_ws5a_sf3b_cli_conformance.py` (11 tests, all PASS, verified 2026-12-15); battery §6.

| Gate | Requirement | Result | Evidence (exact locator) |
|---|---|---|---|
| COR-01 | Exact bootstrap constructor site verified | **PASS** | `chord/bootstrap/run_chord.py:555` (`_build_persona_executor`) and `:842` (`persona_executor=` argument); constructor identity unchanged; verified against current source pre-edit |
| COR-02 | Only authorised implementation surfaces modified | **PASS** | git status at return: `chord/bootstrap/run_chord.py`, `chorais/runtime/stage_executor.py`, additive fixtures/tests/docs only; ledger rows 1–3 cover every pinned-file edit; lockdown drift = exactly rows 1+2+3 |
| COR-03 | Existing PersonaExecutor dependency supplied | **PASS** | `_build_persona_executor` materialises the existing `PersonaExecutor`; `persona_executor.py` digest `f0588c91…` = manifest pin, UNMODIFIED |
| COR-04 | Literal `chorais run` executes the authored persona | **PASS** | `test_cor04_sf4t1_sf4t2_persona_chain_executes_via_literal_cli` — sequential personas Invoke→Consume executed through literal CLI with `--output-format json` (actual canonical Chord execution) |
| COR-05 | Correct provider instance reaches cognition | **PASS** | `test_cor05_cor06_provider_reaches_cognition_identity_attributable` — provider_metadata `"mock"`, provenance provider id `"mock-llm"`; mock-first registrations in `_build_persona_executor` |
| COR-06 | Actual provider identity attributable | **PASS** | same test — the literal `"default"` alias is never recorded as provider identity (PR-04 conformance); provenance carries the resolved identity |
| COR-07 | Governance admission exercised | **PASS** | admission consumer receives the composed governance envelope in every persona execution (bridge-side `_ws5a_persona_governance_metadata`, ledger row 2); refusal mirror demonstrates the exercised path (COR-08) — consumer-level evidence per SF-2 safeguard |
| COR-08 | Refusal prevents prohibited execution | **PASS** | `test_cor08_sf4t8_refusal_prevents_downstream_consumption` — X9.E002 refusal, no provider execution, no successful downstream consumption (E2E-P7 mirror evidence) |
| COR-09 | Authored identity/version preserved | **PASS** | `test_cor09_authored_persona_identity_version_preserved` — Analyst@1.0.0 / Reviewer@1.0.0 preserved through lowering, dispatch and provenance |
| COR-10 | Supported cognition configuration preserved | **PASS** | `test_cor10_cognition_config_carriage_differential` — opaque vs io_schema differential: supported fields survive lowering and are consumed; unsupported materialisation fails loud, never silently discarded |
| COR-11 | Persona result enters generic WS-3 binding | **PASS** | `test_cor11_sf4t3_generic_ws3_binding_shape` — stage-qualified field-keyed shape `{output, persona, provider_metadata}` through the generic stages domain; no persona-specific namespace |
| COR-12 | PA-16 downstream consumption demonstrated | **PASS** | `test_cor12_sf4t4_sf4t5_downstream_consumption_declared_outputs` — downstream stage consumes the actual persona result via `${stages.<stage>.<field>}`; declared composition outputs resolve. See PA-16 recommendation (§7) |
| COR-13 | CLI text/JSON output conformance | **PASS** | `test_cor13_cli_default_and_json_presentation_parity` — both output formats present the persona result and declared outputs |
| COR-14 | Existing non-persona execution unaffected | **PASS** | P4 §10.4 battery: golden+dark 650+14 subtests unchanged from the P4-accepted baseline (attributed deltas only: +2 sanity fixtures via additive fixture files, +11 unit tests = the new conformance module, +1 lockdown drift row = ledger row 3); no golden/dark behaviour change |
| COR-15 | Determinism and replay preserved | **PASS** | `test_cor15_determinism_two_runs_byte_identical` — two literal-CLI runs byte-identical; replay contract unchanged (no new decision path) |
| COR-16 | No new unexplained regression | **PASS** | full unit 10,590 passed / 12 skipped / 0 failed; sanity 149/149; the +11 delta is exactly the new conformance module; zero new failures |
| COR-17 | XM8 drift fully attributed | **PASS** | ledger rows 1–3 all attributed with authorising provisions and digest chains; lockdown 3 failed (rows 1+2+3) / 3 passed / 401 subtests; zero unexplained drift; manifest byte-identical `0cb17142…`, membership 398 |
| COR-18 | No grammar/parser modification | **PASS** | `chord/grammar/Chord.g4` untouched; lockdown grammar rows green; no grammar/parser surface in the modified set |

**Result: COR-01..COR-18 — 18/18 PASS.** COR-04, COR-05, COR-07, COR-08, COR-11 and COR-12 are demonstrated through actual canonical execution, per the disposition §8 evidence requirement.

---

## 5. SF4-T1..T8 results

| Test | Requirement | Result | Evidence |
|---|---|---|---|
| SF4-T1 | Persona execution produces an attributable stage result | **PASS** | `test_cor04_…` — stage result carries persona provenance (authored name/version, provider, `source: authored_chord_persona`, status, materialisation) in `stage_end` metadata |
| SF4-T2 | Result available through the accepted `stages.` reference domain | **PASS** | `test_cor04_…` + `test_cor11_…` — field-keyed entries in the generic stages domain |
| SF4-T3 | Field-keyed references resolve per the existing WS-3 contract | **PASS** | `test_cor11_…` (shape) + `test_cor12_…` (resolution) — existing `_ws3a_resolve_authored_container` resolver reused |
| SF4-T4 | Downstream execution consumes the resolved value | **PASS** | `test_cor12_…` — `Reviewer(question: "${stages.Invoke.output}")` receives the Invoke persona result |
| SF4-T5 | Declared composition output presents the expected value | **PASS** | `test_cor12_…` — declared outputs resolve through the CLI presentation |
| SF4-T6 | No persona-specific namespace or second resolver introduced | **PASS** | `test_sf4t6_wrong_form_argument_reference_fails_loud` — a wrong-form reference (`stages.stage_Invoke.Analyst.output`, stage-id-keyed rather than field-keyed) fails loud `binding.reference.unresolved_path`; architecture unchanged |
| SF4-T7 | Missing fields fail explicitly | **PASS** | `test_sf4t7_missing_field_argument_reference_fails_loud` (`stages.Invoke.nonexistent_field` → loud failure); negative fixture `tests/fixtures/persona/ws5a_persona_cli_missing_field.chord` — pre-edit silent pass converted to loud failure |
| SF4-T8 | Governance-refused results cannot be consumed as successful values | **PASS** | `test_cor08_…` — refused persona produces no consumable successful output downstream |

**Result: SF4-T1..T8 — 8/8 PASS.**

---

## 6. Post-correction validation battery

| Suite | Result | Delta vs P4-accepted baseline |
|---|---|---|
| `chord-sanity tests` | **149/149** | +2 (the two additive `ws5a_persona_cli_*.chord` fixtures) |
| Golden + dark validation | **650 + 14** subtests | unchanged |
| Full unit suite | **10,590 passed / 12 skipped / 0 failed** | +11 (new conformance module) |
| XM8 lockdown | **3 failed / 3 passed / 401 subtests** | +1 failed row (drift row 3, run_chord.py) — exactly rows 1+2+3, all ledger-attributed |

Zero unexplained drift; zero unexplained regression. Manifest baseline digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` byte-identical, membership 398, locked.

---

## 7. PA-16, T1 and the WS5-A1..A11 gate reconciliation

**PA-16 — RECOMMENDED PASS (qualification REMOVED as an Executor recommendation; Authority adjudication pending).** The P5 disposition §6 stated: "PA-16 MAY be recommended for PASS only after successful literal CLI conformance." Literal CLI conformance is now demonstrated (COR-04/11/12, SF4-T1..T8, actual `chorais run` execution through the canonical CLI). The qualification was never promoted to PASS by the Authority; this package recommends the promotion. No self-certification.

**T1 — RECOMMENDED PASS (qualification removed as an Executor recommendation).** The P5 qualification ("mirror-pipeline execution, not literal CLI") no longer applies: T1's required demonstration — a Chord-authored persona executing through the real CLI with actual PersonaExecutor dispatch and CLI output — is now evidenced by `test_cor04_…` on the literal CLI. Authority adjudication pending.

**T10 — remains PARTIAL.** The re-freeze is executed only on separate Authority permission (D-9); the drift posture is fully attributed but the manifest is unmodified pending the re-freeze act.

**WS5-A11 — COMPLETE (was PENDING).** The A-D13 documentation-matrix updates are now in place:

- `docs/examples-matrix.md`: DOC-EX-051..055 added (WS5-A single-persona family; index rows 83–87, full entries 1117–1215); DOC-EX-050 repair recorded with an attributable correction note (line 1217); corpus status line at the corrective gate (line 1255).
- `docs/walkthrough-matrix.md`: DOC-WT-011 "Single-persona execution journey" added (index row 45; full entry with R4 RUNTIME-REALISED labelled content; cross-ref noting DOC-WT-006 and DOC-TUT-009 remain EVIDENCE-PENDING); summary reconciled from a stale count (7/9) to **10 READY / 1 EVIDENCE-PENDING / 11 total** with an attributable count-reconciliation note (WT-009/WT-010 additions had never been reflected).
- `docs/tutorials-matrix.md`: additive note (dated 2026-12-15, citing P5 disposition §10/D-6): the WS5-A single-persona family is now R4-realised designators; DOC-TUT-009 and DOC-WT-006 remain EVIDENCE-PENDING; no tutorial designator created, renumbered or generated.
- DOC-WT-006 and DOC-TUT-009 are preserved EVIDENCE-PENDING per the disposition; the legacy persona-compatibility example is NOT cited as WS5-A evidence (examples-matrix cross-reference note, line 1233).

**Updated WS5-A1..A11 matrix:**

| Gate | P5 classification | Corrective-phase classification |
|---|---|---|
| WS5-A0 Opening | ACCEPTED (certified-surface disposition §2) | unchanged — ACCEPTED |
| WS5-A1 Authored persona and identity | PASS (PA-01..03), PA-04 QUALIFIED | **PASS (PA-04 QUALIFICATION RETAINED)** — the inert passthrough of non-consumed authored cognition keys is an authorability limitation (RC-WS5A-P-1/SF-1), unchanged |
| WS5-A2 Cognition configuration | PASS | **PASS** (corrective revalidation confirms carriage; COR-10 differential green) |
| WS5-A3 Canonical dispatch | PASS | **PASS** (now also literal-CLI) |
| WS5-A4 Provider governance | PASS | **PASS** (COR-05/06) |
| WS5-A5 Refusal integrity | PASS | **PASS** (COR-08, SF4-T8) |
| WS5-A6 WS-3 binding and output | PASS with PA-16 QUALIFIED | **PASS with PA-16 RECOMMENDED PASS** (Authority adjudication pending) |
| WS5-A7 Provenance and replay | PASS | **PASS** (COR-15, COR-06) |
| WS5-A8 Parallel-persona boundary | PASS | **PASS** — parallel interception unchanged; no parallel persona path executed |
| WS5-A9 Chord fixtures and sanity | PASS | **PASS** (149/149 with the two additive CLI fixtures) |
| WS5-A10 Regression and XM8 | PASS | **PASS** (battery §6; drift fully attributed; re-freeze request finalised, execution reserved) |
| WS5-A11 Documentation | PENDING | **COMPLETE** (A-D13 updates above) |

No previously accepted gate is weakened by this phase.

---

## 8. Final XM8 re-freeze proposal (updated; execution RESERVED)

The P4 package §10.3 diff (SUPERSEDES §6) is the final proposal, revalidated against the final corrective implementation state:

| # | Path | Pre (manifest pin) | Proposed post |
|---|---|---|---|
| 1 | `chord/ir/effective_builder.py` | `54cf3c69…` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` |
| 2 | `chorais/runtime/stage_executor.py` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` |
| 3 | `chord/bootstrap/run_chord.py` | `6ebbb09f…` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` |

- Membership 398 → 398; no membership change; no other field.
- `chorais/runtime/persona_executor.py` — NO re-pin; digest `f0588c91…` still equals the manifest pin (unchanged throughout WS5-A).
- Post-application expectation: lockdown 0 failed / 404 subtests.
- Digest chains for all three rows preserved in the ledger (row 2: `86f6dd2a…` → `dee52caf…` → `d2d1e864…` → `d9390b09…`).
- D-REQ-1 closure preserved untouched; its four recorded fixture digests re-verified MATCH during P4 and remain untouched by the corrective phase (none of the three re-pin paths is a D-REQ-1 golden fixture).
- **Re-freeze execution remains AUTHORITY-RESERVED (D-9).** No manifest modification has been performed.

---

## 9. AUTHORITY ADJUDICATION ITEM (b) — PROMINENT: tool-layer impossibility finding

**Finding:** within the frozen tool-layer contracts, **no literal-CLI Chord composition can execute both a persona stage and a successful downstream tool stage.** The Executor recommends recording this as a new residual concern via the established Fugue process.

**Verified source evidence (all verified 2026-12-15 against current source):**

1. `chorais/chorais/runtime/provider_backed_tools.py:681-703` — `ProviderBackedWorkspaceAdapter.__post_init__` carries a **fixed registry of exactly three provider ids**: `provider.default`, `provider.disabled`, `provider.embedding-only`. No authored provider id can join this registry without modifying this frozen surface.
2. `chord/grammar/Chord.g4:956-961` — `mapKey : IDENTIFIER | PERSONA | CLUSTER`. Per the WS-1 Phase-4 record, a persona name (`probe@0.1.0` form) can never be a providers-block key, so an authored providers block cannot name the personas that persona stages require.
3. `chorais/chorais/runtime/provider_binding_v1.py:9-25` — `_TOOL_CAPABILITY_IDS` enumerates exactly **15** provider-backed tool ids; `capability_for_tool_id` (lines 203-207) raises `KeyError` for any unknown id.
4. `chorais/chorais/runtime/provider_adapter.py:214-227` — `DefaultProviderAdapter.bind_target` falls back to `_unbound_target` for ids outside the registry; `ProviderBackedToolExecutor` then raises `runtime.tool.provider_not_found` (`provider_backed_tools.py:120-125`).
5. `chorais/chorais/runtime/intrinsic_tools.py` — an `IntrinsicToolExecutor` exists (raising `runtime.tool.unsupported_capability`) but is **not wired in `chord/bootstrap/run_chord.py`** (grep: zero occurrences).
6. `chorais/chorais/runtime/context_builder.py:263-273` and `:314-324` — EBC-1B validates authored provider selection against the declared registry **only when `provider_registry` is non-empty** (intrinsic-authoring exempt).

**Reasoning chain:** a persona stage requires a declared provider (EBC-1B + the carriage contract), which forces a providers block, which forces the registry non-empty; tool rows then resolve provider ids against the fixed three-id registry, and any tool row bound to a persona-requiring provider id fails `runtime.tool.provider_not_found`. Hence a composition can have a persona stage OR successful tool stages, never both, under the current frozen layer.

**Scope of the finding:** this is a **frozen tool-layer contract limitation**, discovered during SF-4 revalidation design (the E2E fixture uses a marker-consuming persona stage rather than a tool stage; the downstream consumer of a persona result in the conformance suite is another persona, which is the accepted WS-3 model and passes). It does NOT affect any COR gate result, any SF4 result, or PA-16 — the WS-3 binding model is consumed successfully downstream (COR-12) and the conformance suite is green. It is recorded as a future-composition limitation, not a WS5-A acceptance blocker.

**Proposed treatment:** new residual concern (name/direction: WS5-A tool-layer provider-binding impossibility, affecting R5 multi-capability compositions; ownership: existing provider-binding governance surface, i.e. the frozen-contract owners of `provider_backed_tools.py`/`provider_binding_v1.py`). The Executor has NOT created the concern record — per the P5 disposition §13 and the supplementary commission §13, new-concern registration follows the established Fugue process and is routed here for the Authority's direction. No frozen contract was modified.

---

## 10. Residual concerns — preservation under P5 disposition §7

The four RC-WS5A-P concerns are preserved **verbatim under their P5-disposition §7 dispositions**. No concern is closed, merged or reassigned by this corrective phase:

| Concern | P5 disposition §7 determination | Corrective-phase status |
|---|---|---|
| RC-WS5A-P-1 | REMAIN OPEN (provider/model authorability) | **OPEN** — unchanged; SF-1 authorability limitation stands; the corrective phase made no authoring change |
| RC-WS5A-P-2 | REMAIN OPEN (narrowed to its outstanding authorability limitation) | **OPEN** — unchanged |
| RC-WS5A-P-3 | REMAIN OPEN (CIET-owned IOValidator integration) | **OPEN** — unchanged; `cognition/` untouched (import only) |
| RC-WS5A-P-4 | WS5-A-specific aspect SATISFIED; remaining SF-2 concern preserved | **PRESERVED** — COR-07 supplies the consumer-level evidence required by SF-2's safeguard (the admission consumer demonstrably receives and enforces the composed governance envelope; refusal mirror green); the underlying governanceMetadata/InitVar silent-no-op characteristic remains recorded, unclosed |

Plus the proposed new concern of §9 (tool-layer impossibility), registration pending Authority direction.

**D-REQ-1:** administrative closure preserved (`.fugue/state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md`); not reopened, not superseded; no fixture modified or re-pinned.

**R-17:** OPEN, phased — WS5-A has realised the single-persona prerequisite; the Level-S parallel-persona obligation remains WS5-B. **C-7b:** OPEN under FCQR Stream G for WS5-B reconsideration. **C-8a/C-8b** persona-binding qualifications preserved (the C-8a counter remains in `_execute_persona_stage` ahead of the marker-resolution block).

---

## 11. SF-1..SF-4 disposition compliance

| Finding | Disposition requirement | Compliance |
|---|---|---|
| SF-1 | Accept as documented limitation; runtime injection not represented as authored selection; no new syntax; attributable provider identity | **COMPLIANT** — no Chord syntax change; provider identity attributed (COR-06); limitation linked to RC-WS5A-P-1 |
| SF-2 | Accept with consumer-level evidence; constructor acceptance ≠ proof of application | **COMPLIANT** — COR-07 + refusal mirror evidence the admission consumer; recorded-behaviour residual preserved (RC-WS5A-P-4) |
| SF-3(a) | Accept refusal metadata shape; preserve X9.E002, attribution, publication prevention | **COMPLIANT** — COR-08/SF4-T8; no refusal schema change |
| SF-3(b) | Narrow bootstrap correction only; existing PersonaExecutor; no second executor/resolver | **COMPLIANT** — §2 above; COR-01..03 |
| SF-4 | Bounded revalidation; PA-16 recommendable only after literal CLI conformance | **COMPLIANT** — §5, §7; with adjudication item (a) flagged |

---

## 12. WS5-B readiness and successor obligations

WS5-B remains **UNOPENED**. For the successor phase:

- The parallel-persona interception point at `_execute_stage` entry (preceding kind dispatch) is the identified foundation; single-persona machinery (carriage, governance composition, provider resolution, provenance, materialisation) is phase-shared and untouched by parallel concerns.
- WS-4 join strategies were not modified and remain green.
- Dependencies carried forward: R-17 Level-S obligation; C-7b participant-scope reconsideration (FCQR Stream G); RC-WS5A-P-1 authorability; the §9 tool-layer finding (relevant to multi-capability compositions); a separate WS5-B certified-surface determination (the §3.3 exception does not cover general parallel persona execution).
- The accepted WS-4 coordination regression (PA-22) remains green in the corrective battery.

---

## 13. Completion recommendation

**RECOMMENDATION: PASS WITH RESIDUAL CONCERNS** (Executor recommendation only; WS5-A closure is AUTHORITY-RESERVED and NOT self-certified).

Dimension distinctions required by the P5 disposition §11:

- **Certified-surface compliance:** CS5-01..CS5-12 PASS within the three-row drift posture; one extension flagged (adjudication item (a)).
- **Authored persona and cognition fidelity:** PASS (PA-04 qualification retained as authorability limitation).
- **Runtime execution realisation:** R4 ACHIEVED on the literal CLI (actual canonical Chord execution, PersonaExecutor dispatch, CLI output); **R5 NOT CLAIMED**.
- **Provider and governance integrity:** PASS (mock-first, admission-first, refusal integrity, attributable identity).
- **WS-3 binding compatibility:** PASS with PA-16 RECOMMENDED PASS (pending adjudication).
- **Provenance and replay:** PASS (authored identity in provenance; determinism byte-identical).
- **Parallel-persona exclusion:** PASS (boundary preserved; loud failures).
- **Regression and XM8 preservation:** PASS (battery §6; zero unexplained drift; three-re-pin proposal final; execution reserved).
- **D-REQ-1 administrative closure:** preserved.
- **WS5-B successor readiness:** recorded (§12); unopened.

Awaiting Authority adjudication of: PA-16/T1 promotion; adjudication item (a) (marker-resolution attribution); adjudication item (b) (tool-layer residual-concern registration); the re-freeze execution request (draft act AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01, updated to three re-pins per P4 §10.3); and WS5-A completion/closure.

---

## 14. Recording

- Session log: additive entries appended (`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md`).
- Working State: additive update (`.fugue/state/CHORAIS-MVP-ER/active-tranche.md`).
- Ledger and P4 package updated in place with attributable addenda; P5 evidence untouched.
- No new `.fugue/work/` population. No remote push. All thirteen standing pauses remain in force with the one narrow certified-surface exception.

---

## 15. Addendum — Authority review received, verification duties executed and successor instrument prepared (2026-12-15)

### 15.1 Authority review

The Authority review (figurativelycthulhu) directs:

- **Corrective acceptance**: COR-01..COR-18 18/18 ACCEPT; SF4-T1..T8 8/8 ACCEPT; **PA-16 PROMOTE TO PASS**; **T1 PROMOTE TO PASS**; T10 REMAIN PARTIAL until re-freeze; WS5-A11 ACCEPT COMPLETE; PA-04 RETAIN QUALIFICATION; WS5-A realisation R4 RUNTIME-REALISED; R5 NOT CLAIMED.
- **Adjudication item (a)**: the persona-argument marker-resolution extension is ACCEPTED AS WITHIN THE EXISTING CERTIFIED-SURFACE EXCEPTION (reuses `_ws3a_resolve_authored_container`; loud missing-reference failures; no second resolver; parallel interception unchanged); attribution accepted under the existing persona-dispatch and WS-3 binding provisions; no additional certified-surface expansion required.
- **Adjudication item (b)**: future-concern registration AUTHORISED — proposed **RC-WS5A-TOOL-BINDING-01**, "Persona and Tool Co-execution Through Canonical Chord Provider Binding", OPEN/DEFERRED, owner = existing provider-binding and frozen-contract governance owner (to be verified through Fugue), reconsideration trigger = commissioning of a multi-capability Chord execution pathway requiring both persona and tool stages, closure requirement = demonstrate a canonical Chord composition executing both a governed persona stage and a successful tool stage without weakening EBC-1B or changing frozen contracts without authority. Zed directed to check for an equivalent existing concern before allocating the final identifier.
- **Residual concerns** RC-WS5A-P-1..4 remain unchanged; the new tool-layer concern SHALL NOT be absorbed into one of them without an equivalence determination.
- **XM8 re-freeze**: final proposed population = exactly three digest re-pins (§8 table of this package); manifest `0cb17142…`, 398 members; `persona_executor.py` unchanged at its accepted pin; the prepared consolidated re-freeze act is recommended for issue; before applying it Zed must independently reverify the digests and confirm no intervening implementation change.
- **Sequencing**: record determinations → register the tool-layer concern through Fugue → issue and execute the three-entry re-freeze → verify fully green lockdown/sanity/regression → accept T10 once preservation is complete → issue WS5-A final closure with carried concerns → prepare WS5-B separately (R-17, C-7b). **WS5-A SHALL NOT be closed before the re-freeze is verified.**
- **Successor instrument**: AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01, combining the corrective adjudications, future-concern registration direction and bounded re-freeze authority without reopening implementation.

### 15.2 Zed verification duties — EXECUTED (read-only; 2026-12-15)

**Equivalent-concern check (item (b) precondition) — NO EQUIVALENT CONCERN EXISTS.** Search of `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (25 titled concerns) plus targeted searches for provider-binding, persona/tool co-execution and co-execution terms found no concern covering the frozen provider-binding registry limitation. Closest neighbours, both DISTINCT in scope: (1) the aggregate-body concern (R-16 family, register ~L289) — tool invocation rows inside `> aggregate` bodies; (2) the Level-S parallel tool-work concern (register ~L307) — tool rows inside `> parallel` bodies. Neither addresses persona+tool co-execution via the frozen provider-binding layer. The C-8b WS3-B closure qualification (register L399) preserves "persona-specific result bindings" as a WS3-B boundary note, not an open co-execution concern. **The identifier RC-WS5A-TOOL-BINDING-01 is unallocated and recommended for use; no absorption into RC-WS5A-P-1..4, R-16 or the Level-S concern applies.**

**Digest reverification (§5 precondition) — ALL MATCH, NO INTERVENING CHANGE.** Independently recomputed via `shasum -a 256` and cross-checked against the proposed re-pin table:

- `chord/ir/effective_builder.py` → `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` — MATCH
- `chorais/runtime/stage_executor.py` → `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` — MATCH
- `chord/bootstrap/run_chord.py` → `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` — MATCH
- `chorais/runtime/persona_executor.py` → `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` — accepted pin UNCHANGED
- `tests/fixtures/mvp/lockdown_manifest.json` → `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` — baseline byte-identical; membership recounted **398**
- `git status --porcelain` on all five paths: CLEAN — no intervening implementation change (HEAD `dea7795f`, corrective commit)
- Full battery spot-verification: `chord-sanity tests` **149/149**; XM8 lockdown `tests/mvp/test_xm8_lockdown.py` **3 failed (exactly rows 1+2+3: stage_executor.py, run_chord.py, effective_builder.py) / 3 passed / 401 subtests** — the authorised posture, zero unexplained drift

### 15.3 Successor instrument — DRAFT FOR AUTHORITY ISSUE (the Executor issues nothing)

```
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01
Authority Disposition: WS5-A Corrective Acceptance, Tool-Binding Concern Registration and Consolidated XM8 Re-Freeze Issue

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-A, Canonical Single-Persona Execution
Classification: Corrective acceptance adjudication, future-concern registration direction and bounded XM8 re-freeze authority
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
- WS5-A2-P-PROVIDER-AND-MATERIALISATION-01

Evidence: WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md (§§1–14), P4 preservation package (§10 addendum, three-re-pin diff), interim XM8 drift ledger (rows 1–3).

1. Purpose

The Authority determines:
- Acceptance of the WS5-A corrective implementation (SF-3(b) bootstrap correction and SF-4 literal-CLI revalidation).
- Promotion of PA-16 and T1 to PASS.
- Acceptance of the marker-resolution extension within the existing certified-surface exception.
- Registration of the tool-binding limitation as a separate future concern.
- Issue of the consolidated WS5-A XM8 re-freeze act with its complete authorised population.
- The sequencing of re-freeze verification, T10 acceptance and WS5-A closure.

No implementation work is reopened or authorised by this instrument.

2. Corrective acceptance

Determination table:

| Population | Determination |
|---|---|
| COR-01..COR-18 | 18/18 ACCEPT |
| SF4-T1..T8 | 8/8 ACCEPT |
| PA-16 | PROMOTE TO PASS |
| T1 | PROMOTE TO PASS |
| T10 | REMAIN PARTIAL until the re-freeze is verified |
| WS5-A11 | ACCEPT COMPLETE |
| PA-04 | RETAIN QUALIFICATION (authorability limitation, RC-WS5A-P-1) |
| WS5-A realisation | R4 RUNTIME-REALISED |
| R5 | NOT CLAIMED |

The corrected literal CLI pathway demonstrates actual persona execution, downstream field-keyed binding consumption and declared composition output.

3. Marker-resolution adjudication (P5-disposition item (a))

ACCEPTED AS WITHIN THE EXISTING CERTIFIED-SURFACE EXCEPTION. The `chorais/runtime/stage_executor.py` persona-argument marker resolution reuses the existing `_ws3a_resolve_authored_container` resolver, resolves authored persona arguments before execution, preserves loud missing-reference failures, introduces no second resolver and leaves parallel-persona interception unchanged. Attribution is accepted under the existing persona-dispatch (certified-surface §3.3 "Persona stage-kind dispatch") and WS-3 binding provisions (disposition §8 "Return persona results through the WS-3 binding model"). No additional certified-surface expansion is required for this change. Ledger row 2's SF-4 revalidation addendum stands as the authoritative attribution record.

4. Tool-layer future concern (P5-disposition item (b))

The Authority AUTHORISES REGISTRATION of:

- Identifier: RC-WS5A-TOOL-BINDING-01 (verified unallocated; no equivalent existing concern — the R-16 aggregate-body and Level-S parallel tool-work concerns are distinct in scope; no absorption into RC-WS5A-P-1..4 without an equivalence determination, and none applies).
- Title: Persona and Tool Co-execution Through Canonical Chord Provider Binding.
- Status: OPEN, DEFERRED.
- Owner: the existing provider-binding and frozen-contract governance owner, to be verified through Fugue.
- Reconsideration trigger: commissioning of a multi-capability Chord execution pathway requiring both persona and tool stages.
- Closure requirement: demonstrate a canonical Chord composition executing both a governed persona stage and a successful tool stage, without weakening EBC-1B or changing frozen contracts without authority.
- Basis: verified source evidence recorded at the corrective completion package §9 (fixed three-id provider registry `provider_backed_tools.py` L681–703; `mapKey : IDENTIFIER | PERSONA | CLUSTER` grammar `Chord.g4` L956–961; fifteen `_TOOL_CAPABILITY_IDS` `provider_binding_v1.py` L9–25 with KeyError on unknown ids; `_unbound_target` fallback → `runtime.tool.provider_not_found`; unwired `IntrinsicToolExecutor`; EBC-1B registry-gated validation).
- Effect on WS5-A: none — the finding affects no COR gate, no SF4 result and PA-16; the accepted WS-3 downstream consumer is a persona stage.

Zed SHALL register the concern through the established Fugue process with its authoritative description preserved verbatim.

5. Residual concerns — unchanged

RC-WS5A-P-1 OPEN (provider/model authorability); RC-WS5A-P-2 OPEN (narrowed authorability limitation); RC-WS5A-P-3 OPEN (CIET-owned IOValidator integration); RC-WS5A-P-4 WS5-A aspect satisfied, underlying governanceMetadata/InitVar characteristic preserved. R-17 remains OPEN, phased. C-7b remains OPEN under FCQR Stream G. D-REQ-1 remains administratively CLOSED. C-8a/C-8b qualifications remain binding.

6. XM8 re-freeze issue and execution

The Authority ISSUES the prepared consolidated re-freeze act AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01 (draft at the P4 package §7, updated §10.3) for execution by Zed, with the complete authorised population of exactly THREE digest re-pins and NO membership change:

| # | Path | Pre (manifest pin) | Authorised post |
|---|---|---|---|
| 1 | chord/ir/effective_builder.py | 54cf3c69… | 81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700 |
| 2 | chorais/runtime/stage_executor.py | 86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594 | d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb |
| 3 | chord/bootstrap/run_chord.py | 6ebbb09f… | 1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555 |

Conditions precedent (verified by Zed at the corrective completion package §15.2, 2026-12-15): all three current digests recomputed and MATCH; manifest byte-identical `0cb17142…`, 398 members; `persona_executor.py` UNCHANGED at `f0588c91…` (no re-pin); no intervening implementation change; lockdown at the authorised three-row posture. Zed SHALL reconfirm these facts immediately before applying the manifest change and SHALL re-run lockdown afterwards, expecting 0 failed / 404 subtests. Any discrepancy between recomputation and this population stops execution. Zed SHALL preserve D-REQ-1 closure and SHALL NOT add, remove or alter any other manifest entry.

7. Sequencing

1. Record the corrective acceptance and PA-16/T1 determinations.
2. Register RC-WS5A-TOOL-BINDING-01 through Fugue.
3. Execute the three-entry XM8 re-freeze.
4. Verify fully green lockdown, sanity and regression.
5. Accept T10 once preservation is complete.
6. Issue WS5-A final closure with carried concerns.
7. Prepare WS5-B separately, including R-17 and C-7b reconsideration.

WS5-A SHALL NOT be closed before the re-freeze is verified. Steps 5–7 require separate Authority acts at their applicable points.

8. Continuing restrictions

No implementation reopening. All thirteen standing pauses remain in force with the one narrow certified-surface exception. No grammar/parser change. No new provider transport. No cluster cognition or consensus. WS5-B remains UNOPENED. WS-6 remains UNOPENED. No remote Git push.

Sign-off

Authority: figurativelycthulhu
Disposition: CORRECTIVE ACCEPTANCE AND XM8 RE-FREEZE ISSUE
PA-16/T1: PROMOTED TO PASS
RC-WS5A-TOOL-BINDING-01: REGISTRATION AUTHORISED
XM8: THREE-ENTRY RE-FREEZE AUTHORISED AND ISSUED FOR EXECUTION
WS5-A closure: RESERVED pending verified preservation
WS5-B: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Disposition.
```

### 15.4 Executor posture

The draft instrument is prepared for Authority issue. Upon formal issue Zed SHALL execute sequencing steps 1–4 (determinations already recorded additively in the session log and active-tranche; concern registration; re-freeze execution; green verification) and return the T10 acceptance input for steps 5–7. WS5-A closure remains RESERVED.

**End of WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md**
