# WS5A-P5-CONSOLIDATED-AUTHORITY-RETURN-PRM-D1-D14-01

Phase P5 consolidated Authority decision package per the Authority direction (figurativelycthulhu, 2026-12-15): "PROCEED WITH CONSOLIDATED ACCEPTANCE ASSESSMENT." This record completes PRM-D1..D14, reconciles every WS5-A implementation gate, dispositions RC-WS5A-P-1..4 and SF-1..SF-4 as recommendations, revalidates the P4 preservation proposal, and returns the completion recommendation. **The Executor issues no Authority act and does not self-certify WS5-A closure.**

| Field | Value |
| --- | --- |
| Programme / Tranche / Phase | Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 (OPEN AND ACTIVE) / WS5-A, Phase P5 |
| Governing instruments | AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01; parent commission AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01; certified-surface disposition AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01; addendum WS5-A2-P-PROVIDER-AND-MATERIALISATION-01; P4 Authority direction |
| Assessment basis | Read-only reconciliation of committed implementation at HEAD `f3ce2fcf` (implementation commits `3d912e36`, `fda01e09`, `3eb56e9d`, conformance commit `e8ac4e3f`); NO code modification in P5 (P5-11) |
| Date / Executor / Authority | 2026-12-15 / Zed / figurativelycthulhu |
| Classification | Consolidated acceptance assessment; recommendations only; no closure |

## 1. PRM-D1..D14 deliverable index

| ID | Deliverable | Status / substance |
| --- | --- | --- |
| PRM-D1 | Opening Baseline and Permitted-Surface Assessment | COMPLETE — standalone record `.fugue/state/CHORAIS-MVP-ER/WS5A-PRM-D1-OPENING-BASELINE-AND-PROVIDER-AUDIT-01.md` (PR-G0 PASS; §3 structural finding: no provider backend materialises on the default canonical path — carried to §11/§12 herein) |
| PRM-D2 | Cognition Engine and Provider Machinery Audit | COMPLETE — audit record `.fugue/state/CHORAIS-MVP-ER/WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01.md` (Parts A/B; tier contract PR-G01; response-type inventory PR-G04 with the `_interpret_provider_response`→`_normalize_provider_response` correction) |
| PRM-D3 | Provider Injection and Resolution Implementation | COMPLETE — bridge resolves stage-config `model_provider_id`/`provider_id` → `provider_bindings["default"]` alias at its own boundary and delegates to the existing `PersonaExecutor._resolve_provider` tier contract (tier-1 name injection; admission first); implemented in `chorais/runtime/stage_executor.py` (ledger row 2; commit `fda01e09`); no second resolver (PR-15) |
| PRM-D4 | Provider Authorability and Precedence Matrix | COMPLETE — authorability: NO provider/model key authorable (RC-WS5A-P-1 stands; P2 correction: `io_schema` IS authorable — `ioSchemaField` in BOTH closed enums, `chord/parser/ast.py:1949`, `chord/ir/validator.py:194/217`); precedence: stage-config provider > `provider_bindings["default"]` alias > loud failure (dispatch test `test_stage_config_provider_takes_precedence_over_default_binding`; PR-09) |
| PRM-D5 | Existing Materialisation and IOValidator Assessment | COMPLETE — audit record Part B; correction recorded at P2: authored `io_schema` authorability supersedes the P0 "not authorable" claim (RC-WS5A-P-2 narrowed); IOValidator reused UNCHANGED from the bridge (no CIET modification) |
| PRM-D6 | Common Persona Result Contract | COMPLETE — envelope composed from EXISTING structures: `{persona{name,version}, status, content, schema{source, declared_fields, type_tokens, payload_kind, metadata, notes?}, trailing_prose}` + faithful `provider_metadata` carriage + authored-persona provenance; NO new frozen envelope (addendum §6.2 honoured); no-schema path byte-identical to the D2 opaque-text contract (PM-18) |
| PRM-D7 | Persona-Specific Schema Conformance | COMPLETE — per-persona `config.io_schema` carriage (P2a) consumed by `_ws5a_prepare_io_schema` → existing CIET `IOValidator.validate_persona_output`; two personas with different schemas validated independently (PM-08; E2E-P4); `list<X>` declarative-only; `io_multiplicity` inventory-only NOT wired |
| PRM-D8 | PR-01..PR-16 Acceptance Results | COMPLETE — §2 matrix |
| PRM-D9 | PM-01..PM-20 Acceptance Results | COMPLETE — §3 matrix |
| PRM-D10 | E2E-P1..P10 Execution Evidence | COMPLETE — §5 |
| PRM-D11 | Regression, XM8 and Preservation Report | COMPLETE — P4 package `.fugue/state/CHORAIS-MVP-ER/WS5A-P4-PRESERVATION-ASSESSMENT-AND-REFREEZE-PREPARATION-01.md` + §8 revalidation herein |
| PRM-D12 | RC-WS5A-P-1..4 Disposition Matrix | COMPLETE — §6 (recommendations only; no concern closed by this record) |
| PRM-D13 | Consolidated WS5-A Gate Reconciliation | COMPLETE — §7 |
| PRM-D14 | Authority Completion Recommendation | COMPLETE — §10 (PASS WITH RESIDUAL CONCERNS recommended) |

## 2. PRM-D8 — PR-01..PR-16 provider-resolution acceptance matrix

Governing instrument: supplementary commission §4, gate PR-G1. Evidence locators: `tests/unit/test_ws5a_persona_dispatch.py` (D), `tests/unit/test_ws5a_persona_e2e.py` (E), audit record (A).

| ID | Requirement | Result | Evidence locator |
| --- | --- | --- | --- |
| PR-01 | Explicit provider injection — engine receives selected provider | PASS | E2E-P1 (spy delegates to the real `PersonaExecutor`; captured IR; second registered provider NOT substituted); D `test_persona_stage_executes_with_authored_identity` |
| PR-02 | Provider independence — engine works with two compatible injected mock providers | PASS | E2E-P1 (two providers registered; selection exact) + E2E-P2/P4 (both personas execute through the same injected executor over distinct declared providers) |
| PR-03 | Accepted default resolution — configured default resolves to actual provider | PASS | E2E-P2 — `provider_bindings["default"]` alias resolves to actual provider `alpha-llm`; D `test_default_provider_binding_resolves_when_stage_config_absent` |
| PR-04 | Literal "default" alias — resolved or explicitly rejected | PASS | Resolved at the bridge via the existing pinned `provider_bindings` mapping (`run_chord.py:466-473`); the literal is never passed as provider identity; provenance records `alpha-llm`, never `"default"` |
| PR-05 | Missing default — explicit failure | PASS | D `test_missing_provider_fails_loud` (existing loud `runtime.policy.provider_missing`) |
| PR-06 | Unknown provider — explicit failure | PASS | Existing tier-4 loud `PersonaExecutionError` + registry-boundary validation (`validate_registry_entry`, boundary `persona_provider_resolution`; audit PR-G01) — no silent fallback exists by construction; no WS5-A-specific additive test (noted as an evidence-depth remark, not a gap in the failure contract) |
| PR-07 | Unavailable provider — explicit attributable failure | PASS | Admission-first order (audit PR-G01: `run_admission_gate_with_decision_log` precedes delegation); provider failure → loud `runtime.stage.persona_execution_failed` with attribution; no bypass |
| PR-08 | Unauthorised provider — refusal before execution | PASS | E2E-P7 — X9.E002 with `refused_before_provider_execution=True`; no provider invocation |
| PR-09 | Provider precedence preserved | PASS | D `test_stage_config_provider_takes_precedence_over_default_binding` (stage-config > default binding; existing tier order untouched) |
| PR-10 | Provider identity recorded in provenance | PASS | E2E-P2/P9 — provenance `provider: "alpha-llm"`; D `test_model_selection_carried_into_provenance` |
| PR-11 | Provider failure — no silent substitution | PASS | Bridge design (delegation only, never re-resolves; PRM-D1 §3 constraint binding); loud failure contracts verified at audit level |
| PR-12 | Mock provider deterministic conformance | PASS | E2E-P3/P10 — deterministic payloads; identical runs → identical results/provenances |
| PR-13 | Real transport default OFF preserved | PASS | No new transport introduced; mock/injectable only; DP-7 restrictions untouched; no credential dependency |
| PR-14 | Authored configuration — only accepted authoring fields claimed | PASS | Claimed: authored persona name/version + cognition/config incl. accepted `io_schema` (P2 correction); NOT claimed: provider/model keys (RC-WS5A-P-1 OPEN) |
| PR-15 | No second resolver introduced | PASS | Alias resolution reuses the existing `provider_bindings` mapping; provider selection delegates to the existing tier contract; architecture review = PRM-D1 §2/PR-G01 |
| PR-16 | Existing provider tests regression green | PASS | Full unit 10,579/12/0 includes the inventoried provider populations (PR-G03 table: PersonaExecutor 8, adapter layer 12, HITL-3 provider batches 23+8+10, X286 24, etc.) |

**GATE PR-G1: ALL SIXTEEN INDIVIDUALLY ASSESSED; no requirement blocked; no authoring capability falsely claimed as PASS (PR-14 qualification explicit).**

## 3. PRM-D9 — PM-01..PM-20 materialisation acceptance matrix

Governing instrument: supplementary commission §7, gate PM-G1; addendum WS5-A2-P Part B.

| ID | Requirement | Result | Evidence locator |
| --- | --- | --- | --- |
| PM-01 | Existing result contract reused | PASS | Envelope composed from existing `StageResult`/provenance/provider_metadata structures; no new frozen envelope (addendum §6.2/§13 honoured) |
| PM-02 | Valid JSON response parsed successfully | PASS | E2E-P3; D `test_structured_envelope_success` |
| PM-03 | Invalid JSON — explicit parsing failure | PASS | E2E-P5 (`runtime.stage.persona_output_parse_failed`; no publication; no `stage_ScenaOutputs`); D `test_invalid_json_fails_loud` |
| PM-04 | Missing required field — explicit validation failure | PASS | E2E-P6 (`persona_output_schema_failed`, `constraint_violation`); D `test_missing_required_field_fails_loud` |
| PM-05 | Incorrect field type — explicit validation failure | PASS | D `test_wrong_field_type_fails_loud` (type-only classification) |
| PM-06 | Optional field absent — contract-defined outcome | PASS | D `test_optional_field_absent_accepted` (IOValidator optional semantics) |
| PM-07 | Persona-specific fields preserved without loss | PASS | E2E-P4 — extra fields beyond the declared schema preserved (verified) |
| PM-08 | Different persona schemas independently supported | PASS | D `test_two_personas_different_schemas_independent` + E2E-P4 (Analyst `summary:string`, Reviewer `verdict:string` on a shared payload) |
| PM-09 | Common result metadata consistent | PASS | Envelope metadata/status/provenance shape identical across E2E-P3/P4/P7/P8 |
| PM-10 | Authored persona identity preserved | PASS | E2E-P1/P4 — envelope `persona{name,version}` equals authored values; never synthetic |
| PM-11 | Provider attribution preserved | PASS | Envelope + provenance + faithful `provider_metadata` carriage (D `test_outputs_carry_provider_metadata`) |
| PM-12 | Schema identity/version preserved where supplied | PASS WITH QUALIFICATION | Envelope `schema` block records the source (`authored_persona_config_io_schema`), declared fields and type tokens; no authored schema *id/version* syntax exists in the accepted vocabulary (would be new authoring syntax — Authority-reserved; linked RC-WS5A-P-2 narrowed residual) |
| PM-13 | Governance refusal never materialised as success | PASS | E2E-P7; D `test_governance_refusal_never_materialises` |
| PM-14 | Provider failure never materialised as success | PASS | Failures route via `_result_from_error` → `status:"materialisation_failed"`/`persona_execution_failed`; never published as success (component evidence + audit) |
| PM-15 | WS-3 binding — structured result consumable | PASS | E2E-P8 — declared composition outputs resolve through the field-keyed model (`structured.content.summary`) |
| PM-16 | CLI JSON output — types preserved | PASS | E2E-P9 — canonical JSON round-trip; score `0.75` remains float |
| PM-17 | Replay — validation decision reproducible | PASS | E2E-P10 (identical serialisations) + D `test_validation_decision_reproducible` |
| PM-18 | No schema declared — accepted fallback | PASS | D `test_no_schema_outputs_unchanged` — outputs byte-identical to the D2 opaque-text contract, `materialisation:"opaque_text"` |
| PM-19 | No competing materialiser | PASS | Single-primitive reuse: `parse_leading_json` + existing CIET `IOValidator` (lazy imports; zero modifications to `cognition/`) |
| PM-20 | Existing persona tests regression green | PASS | Full unit 10,579/12/0 |

**GATE PM-G1: ALL TWENTY INDIVIDUALLY ASSESSED; one qualification (PM-12) explicitly recorded, not silently passed.**

## 4. PA-P01..PA-P16, PA-01..PA-22, T1..T13, CS5-01..CS5-12 reconciliation

### PA-P (addendum Part A; audit record §matrix superseded by implementation evidence)

PASS on implementation evidence: PA-P01 (inventory, PRM-D2), PA-P02/P03 (carriage via tier-1 context metadata at the bridge; authored-field carriage NOT claimed), PA-P04/P05 (explicit injection; zero provider literals — bridge resolves names only), PA-P06 (default demonstrated, E2E-P2 — supersedes audit "deferred"), PA-P07 (precedence, PR-09), PA-P08/P09 (loud unknown / refusal-before-execution, PR-06/PR-08), PA-P10/P11 (mock works; real transport OFF), PA-P12 (provenance attribution, PR-10), PA-P13 (failure not replaced), PA-P14 (provider populations green), PA-P15 (no second resolver). PA-P16 (authoring gap recorded) remains OPEN → §6.

### PA-01..PA-22 (parent commission §5–§12)

- PASS: PA-01..PA-03 (E2E-P1/P4 + carriage tests), PA-05..PA-11 (dispatch/delegation/mock/governance-first), PA-12..PA-15 (governed allow success, X9.E002 preservation, no publication on refusal, field-keyed binding), PA-17..PA-20 (declared output, provenance, determinism, replay), PA-21..PA-22 (parallel rows fail loudly D `test_parallel_persona_rows_fail_loud`; WS-4 coordination populations green in full unit).
- **PA-04 QUALIFIED**: loud failures verified for malformed declared shapes, unknown type tokens, non-mapping carriage, and carriage-key violations; authored keys the runtime does not consume (e.g. non-authorable provider/model names) pass through inertly and were verified behaviour-neutral (`_extract_named_string` StringIR-only, P2 record) — a full unsupported-field whitelist is an authoring-contract matter reserved to the Authority (RC-WS5A-P-1 family). Not silently passed.
- **PA-16 QUALIFIED (NOT PASSED)**: downstream TOOL-stage consumption of a persona result is not exercisable in the mirror harness (tool stages require plugin-target subprocess apparatus) and literal-CLI execution is blocked by SF-3/finding 3 (`run_chord.py:808-815` constructs `DefaultStageExecutor` without `persona_executor`). Qualification recorded in the E2E module docstring and §9 herein. Never promoted to PASS.

### T1..T13 (disposition §10 / commission §13)

T2, T3, T6, T8, T9 (HITL-3 populations green in full unit), T11, T12, T13 (no grammar/parser change; sanity 147/147 incl. six additive accepted-syntax fixtures) — PASS. T4, T5, T7 — PASS with actual canonical Chord pipeline execution (mirror harness pinning the `run_chord` pipeline; the only deviation is the authorised `persona_executor` injection seam). **T1 QUALIFIED** — same canonical-pipeline realisation, but "through the real CLI" is blocked by SF-3; the CLI-persona-executor wiring requires a separate Authority act. **T10 PARTIAL** — controlled drift fully reconciled and attributable (ledger rows 1+2); the authorised re-freeze is PREPARED (P4) but NOT executed per the Authority sequencing condition.

### CS5-01..CS5-12 (certified-surface disposition §5)

ALL PASS: CS5-01 (modified certified surfaces = exactly the two §3.3 schedule rows), CS5-02 (persona carriage + delegation + materialisation only), CS5-03 (`PersonaExecutor` reused, never modified), CS5-04 (no cluster execution/activation — parallel interception fail-closed, PA-21), CS5-05 (no frozen API contract changed; `runtime_classes.py` untouched), CS5-06 (existing admission preserved, invocation of the existing carrier), CS5-07 (authored identity/version preserved, PA-02), CS5-08 (no second resolver/validator/materialiser/engine), CS5-09 (no grammar/parser modification), CS5-10 (determinism/replay preserved, E2E-P10), CS5-11 (regressions green), CS5-12 (XM8 changes individually attributed — exactly ledger rows 1+2).

## 5. PRM-D10 — E2E-P1..P10 execution evidence

Module: `tests/unit/test_ws5a_persona_e2e.py` (11 tests, 11/11 PASS; commit `e8ac4e3f`). Harness: canonical `run_chord` pipeline (same orchestrator, `DefaultToolInvoker`/`DefaultMemoryAdapter` — never stubbed) + the authorised `persona_executor` injection seam; deviation qualified in the module docstring.

| ID | Scenario | Evidence (module test) | Result |
| --- | --- | --- | --- |
| E2E-P1 | Explicit provider injection | Spy captures authored PersonaIR; second registered provider NOT substituted | PASS |
| E2E-P2 | Default provider resolution | `provider_bindings["default"]` → actual provider `alpha-llm`; literal `"default"` never recorded | PASS |
| E2E-P3 | Valid structured response | Typed envelope + declared output resolves | PASS |
| E2E-P4 | Two persona schemas | Sequential Analyst+Reviewer, different `io_schema`s, shared payload, per-persona validation, both outputs resolve | PASS (does NOT authorise WS5-B) |
| E2E-P5 | Invalid JSON | Loud `persona_output_parse_failed`; no publication | PASS |
| E2E-P6 | Schema mismatch | Loud `persona_output_schema_failed` (`constraint_violation`) | PASS |
| E2E-P7 | Governance refusal | X9.E002, `refused_before_provider_execution=True`; acc only `__last_error__`; provenance `refused` | PASS |
| E2E-P8 | WS-3 output binding | Field-keyed reference resolves; wrong form fails loud `binding.reference.unresolved_path` | PASS |
| E2E-P9 | CLI JSON presentation | Canonical JSON round-trip, types preserved | PASS |
| E2E-P10 | Provenance and replay | Identical serialisations + provenances across identical runs | PASS |

E2E-P1, P3, P7, P8, P9 exercised actual canonical Chord execution as required by commission §9. Fixtures: six additive `tests/fixtures/persona/ws5a_persona_*.chord` (sanity-attributed 141→147); parallel-persona-row fixture honestly recorded as not authorable (PA-21 covered in the dispatch module).

## 6. PRM-D12 — RC-WS5A-P-1..4 individual dispositions (RECOMMENDATIONS; no concern closed, merged or reassigned by this record)

Authoritative descriptions preserved at `.fugue/state/CHORAIS-MVP-ER/WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01.md` §RESIDUAL CONCERNS (verbatim, unchanged).

| ID | Original concern | P5 disposition (recommendation) |
| --- | --- | --- |
| RC-WS5A-P-1 | Provider/model authorability gap (closed field enumerations; runtime tiers 1/2 exist) | **RECOMMEND: REMAIN OPEN** — unchanged by WS5-A. Authorable provider selection remains reserved language authority (SF-1 links). Candidate smallest mechanism unchanged (persona invocation args, new semantics, no grammar change). Destination: Chord language-evolution Authority decision (RC-WS4-1 family) |
| RC-WS5A-P-2 | Persona-specific schema authorability | **RECOMMEND: MATERIALLY NARROW, REMAIN OPEN** — the P2 audit correction supersedes the core claim: authored `io_schema` IS authorable and IS consumed end-to-end (PM-02..PM-08). Remaining narrowed residual: no authored schema *id/version* syntax (PM-12 qualification). Recommend the Authority record the narrowing with the narrowed residual routed to FCQR Stream G / persona-contract evolution |
| RC-WS5A-P-3 | IOValidator engine wiring (CIET-domain) | **RECOMMEND: REMAIN OPEN, CIET OWNERSHIP UNCHANGED** — WS5-A satisfied its acceptance without any `cognition/` modification (bridge-side reuse only); the engine-internal wiring remains the CIET successor domain. No dependency of WS5-A remains on this concern |
| RC-WS5A-P-4 | Model-name `"default"` fallback treatment (P-D4) | **RECOMMEND: WS5-A ASPECT SATISFIED; RESIDUAL RECORDED** — the provider-alias aspect is resolved (PR-03/PR-04: bridge resolves the alias via the pinned `provider_bindings` mapping; the literal never reaches provider identity; E2E-P2). The untouched `persona_executor.py:1252` model-name literal remains in the UNMODIFIED pinned file — recommend the Authority accept the WS5-A aspect as satisfied and route the model-name governance question to the persona-runtime-contract owner (SF-2 family), keeping the concern OPEN until that ruling |

## 7. PRM-D13 — consolidated WS5-A gate reconciliation

| Gate | Status | Basis / qualification |
| --- | --- | --- |
| WS5-A0 Opening | ACCEPTED by Authority (disposition §2) | WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01 |
| WS5-A1 Authored persona and identity | RECOMMEND PASS | PA-01..PA-03; PRM-D3/P2a carriage; E2E-P1/P4 |
| WS5-A2 Cognition configuration | RECOMMEND PASS WITH QUALIFICATION | PA-04 qualification (§4); authoring matrix PRM-D4; io_schema correction recorded |
| WS5-A3 Canonical dispatch | RECOMMEND PASS (mirror-realised) | PA-05..PA-08; delegation to existing `PersonaExecutor`; literal-CLI wiring = SF-3 Authority item |
| WS5-A4 Provider governance | RECOMMEND PASS | PA-09..PA-11; PR-08..PR-13 |
| WS5-A5 Refusal integrity | RECOMMEND PASS WITH LIMITATION | PA-12..PA-14 + E2E-P7; authored-refusal bootstrap unreachability = SF-1 |
| WS5-A6 WS-3 output binding | RECOMMEND PASS WITH QUALIFICATION | PA-15/PA-17; E2E-P8/P9; PA-16 QUALIFIED (SF-4) |
| WS5-A7 Provenance and replay | RECOMMEND PASS | PA-18..PA-20; E2E-P10 |
| WS5-A8 Parallel fail-closed | RECOMMEND PASS | PA-21/PA-22; WS5-B boundary untouched |
| WS5-A9 Chord fixtures and sanity | RECOMMEND PASS | Six fixtures, sanity 147/147, no intended fixture silently excluded |
| WS5-A10 Regression and XM8 | RECOMMEND PASS (re-freeze pending) | Full unit 10,579/12/0; HITL-3 green; lockdown 2 authorised; ledger reconciled; re-freeze prepared NOT executed (T10 partial by Authority sequencing) |
| WS5-A11 Documentation and concerns | PENDING A-D13 | Concern preservation COMPLETE (R-17 OPEN phased; C-7b OPEN WS5-B; C-8a/C-8b preserved; D-REQ-1 closure preserved; RC-WS5A-P-1..4 preserved; DOC-WT-006/DOC-TUT-009 EVIDENCE-PENDING). **A-D13 additive documentation-matrix updates remain due at acceptance per parent commission §16 — not yet performed; not silently passed** |

## 8. Final XM8 proposal revalidation (P5-09; P3 preservation requirements)

Revalidated against the final P5 implementation state (P5 performed NO code modification; only this assessment record and Fugue bookkeeping):

- **Two proposed digest re-pins, unchanged**: `chord/ir/effective_builder.py` `54cf3c69…` → `81ea7c10…`; `chorais/runtime/stage_executor.py` `86f6dd2a…` → `d2d1e864…`. Recomputed live this session — both current digests MATCH the ledger P2 post-edit values exactly. Zero P3/P4/P5 drift.
- **No membership change**: manifest parsed this session — 398 members, status locked; manifest file digest unchanged `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`.
- **`persona_executor.py` unchanged**: live digest `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` = manifest pin.
- **D-REQ-1 closure preserved**: verified at P4 (§2 of the P4 package) with all four recorded digests live MATCH; no P5 change occurred.
- **Zero unexplained drift**: lockdown re-run this session — 2 failed (rows 1+2) / 3 passed / 402 subtests; the exact authorised posture.
- **No code correction identified by P5 requiring a re-freeze diff update**: the structural findings (§9) are adjudication items, not implementation corrections within authorised surfaces; the P4 proposed diff remains FINAL unless the Authority directs further authorised implementation. The binding sequencing condition stands: no execution until post-P5 adjudication.

## 9. SF-1..SF-4 structural findings — proposed determinations (recommendations; none promoted to PASS)

| ID | Finding | Proposed determination |
| --- | --- | --- |
| SF-1 | Bootstrap refusal-path reachability: authored X9.E002 refusal is unreachable on the pure bootstrap path; harness refusal requires `dataclasses.replace` on the camelCase `governanceMetadata` InitVar; a schema version must accompany narrowing or X9.E001 refuse-all would be induced | **RECOMMEND: ACCEPT AS DOCUMENTED LIMITATION FOR WS5-A + DEFER the authorable-selection question**. Governance integrity is intact where it is exercised (E2E-P7 proves admission-first refusal with no provider invocation; ungoverned dispatch preserves the default-allow posture; the envelope is attached only when a schema version exists — X9.E001 never induced). Authorable provider selection AND authorable allowlist narrowing are language-evolution items (link RC-WS5A-P-1). Not a WS5-A blocker; R4 claim scoped accordingly |
| SF-2 | `governanceMetadata` camelCase/InitVar silent-no-op: replacing the snake_case `governance_metadata` field is a silent no-op | **RECOMMEND: ACCEPT AS RECORDED BEHAVIOUR; NO WS5-A CORRECTION**. Governance integrity is not impaired: the admission consumer (`persona_executor.py:1046`) reads `context.metadata["governanceMetadata"]`, and the bridge composes exactly that surface (verified end-to-end, E2E-P7). The InitVar/field naming subtlety lives in the pinned `runtime_classes.py`/context contract — any correction is a separate certified-surface act with no WS5-A dependency. Recommend recording the behaviour as a persona-runtime-contract observation for the Authority (RC-WS5A-P-4 destination family) |
| SF-3 | Refusal metadata shape + `run_chord.py` persona-executor injection (L808–815 constructs `DefaultStageExecutor` without `persona_executor`) | **RECOMMEND: SPLIT**. (a) Refusal metadata shape: NO correction — the verified shape (`stage_id`, `persona`, `provider`, `model`, `error_type`, `reason`, `admission_code`, `refused_before_provider_execution`) is sufficient for attribution; extending it is optional polish, not integrity. (b) `run_chord.py` injection: **smallest authorised correction = a narrow certified-surface Authority act** permitting a one-line additive wiring at `run_chord.py:808-815` (pass a `PersonaExecutor`-carrying executor or an explicitly injected seam), which must ALSO resolve the PRM-D1 §3 provider-instance materialisation question (config→instance factory vs test-side injection only). Until that act: T1 and PA-16 remain QUALIFIED. Not correctable within the current WS5-A surface schedule (run_chord.py is pinned and not on it) |
| SF-4 | WS-3 field-keyed references; PA-16 resolution | **RECOMMEND: RETAIN THE PA-16 QUALIFICATION**. The field-keyed reference model with the authored-identity stage mapping (`${stages.<StageName>.structured…}`) is verified working end-to-end (E2E-P8; negative wrong-form fixture). PA-16's unexercised remainder is downstream TOOL-stage consumption, blocked jointly by the mirror's plugin-target subprocess apparatus and SF-3(b). Retaining the qualification (rather than a component-only PASS) preserves evidence honesty; the resolution path is the SF-3(b) Authority act plus a literal-CLI conformance rerun |

## 10. PRM-D14 — Authority completion recommendation

**RECOMMENDATION: PASS WITH RESIDUAL CONCERNS** (R4-scoped; no self-certification of WS5-A closure).

Distinctions required by the commissions:

- **R4 runtime realisation**: ACHIEVED within the canonical pipeline under the authorised injection seam — one Chord-authored persona executes end-to-end with authored identity, supported cognition configuration (incl. accepted `io_schema`), governance admission/refusal, mock-provider resolution, WS-3 binding, provenance and replay (E2E-P1..P10; PR/PM matrices complete).
- **R5 end-user evidence**: NOT CLAIMED — literal-CLI persona execution is blocked by SF-3(b) (pinned `run_chord.py` without executor injection) and no live-provider demonstration was required.
- **Certified-surface compliance**: CS5-01..CS5-12 ALL PASS; `persona_executor.py` and every pinned-not-permitted surface untouched.
- **Authored identity and cognition fidelity**: PA-01..PA-03 PASS; PA-04 qualified (inert passthrough of non-consumed authored keys).
- **Governance and refusal**: PA-12..PA-14 PASS; SF-1 limitation recorded (authored refusal unreachability on the bootstrap path).
- **WS-3 output integration**: PA-15/PA-17 PASS; PA-16 QUALIFIED (SF-4).
- **Regression and preservation**: full unit 10,579/12/0; sanity 147/147; golden+dark 650+14; lockdown exactly 2 authorised discrepancies; D-REQ-1 preserved; manifest unmodified.
- **R-17 remaining obligations**: OPEN, phased — WS5-A realised the single-persona prerequisite; the Level-S parallel-persona obligation remains with WS5-B.
- **WS5-B readiness**: see §11.

Outstanding before any WS5-A closure: (i) Authority adjudication of SF-1..SF-4 and the RC dispositions; (ii) WS5-A11 A-D13 documentation-matrix updates (due at acceptance); (iii) re-freeze execution under the prepared draft act after adjudication.

## 11. WS5-B readiness and remaining R-17/C-7b obligations (P5-10)

WS5-B is NOT OPENED. Identified dependencies and inherited state:

- **Ready foundation**: the dispatch bridge's persona stage-kind branch already intercepts parallel rows BEFORE kind dispatch and fails loudly (PA-21) — WS5-B's parallel implementation replaces that interception with governed Level-S execution; persona carriage (identity/version/cognition/config), governance envelope composition, provider resolution and provenance are phase-shared and reusable; the WS-4 join strategies are untouched and green (PA-22).
- **R-17**: OPEN, CONSUMED AND PHASED — WS5-B owns the Level-S parallel-persona obligation (B-01..B-10 of the scope determination §4); no R-17 closure is implied by WS5-A.
- **C-7b**: OPEN under FCQR Stream G — WS5-B SHALL reconsider whether the existing participant-scope contract adequately governs persona participants; no expected-participant-set syntax authorised.
- **Blocking/routing dependencies for WS5-B**: SF-3(b) run_chord injection act (literal-CLI parallel conformance); RC-WS5A-P-1 provider authorability (authorable provider selection for multi-participant scenarios); WS-4 coordination regression as the standing green boundary; certified-surface extension will require its own determination (the current §3.3 exception does not cover general parallel persona execution — explicitly excluded by disposition §3.4).

## 12. P5 completion gates

| Gate | Requirement | Result |
| --- | --- | --- |
| P5-01 | PRM-D1..D14 complete | PASS — §1 index; D1/D2/D5/D11 by reference to standalone records |
| P5-02 | All provider tests individually assessed | PASS — §2 (PR-01..PR-16, gate PR-G1 closed) |
| P5-03 | All materialisation tests individually assessed | PASS — §3 (PM-01..PM-20, gate PM-G1 closed; PM-12 qualified explicitly) |
| P5-04 | E2E evidence reconciled | PASS — §5 |
| P5-05 | Structural findings dispositioned as recommendations | PASS — §9 (SF-1..SF-4; none promoted to PASS) |
| P5-06 | PA-16 qualification preserved | PASS — §4/§9 (QUALIFIED, resolution path identified, never passed) |
| P5-07 | RC-WS5A-P-1..4 individually routed | PASS — §6 (recommendations only; no concern closed by this record) |
| P5-08 | All implementation gates reconciled | PASS — §7 (WS5-A0..A11 + PA/PA-P/T/CS5) |
| P5-09 | Final XM8 proposal verified | PASS — §8 (two re-pins unchanged; 398 membership; zero unexplained drift; D-REQ-1 preserved) |
| P5-10 | WS5-B dependencies identified | PASS — §11 |
| P5-11 | No unauthorised implementation | PASS — P5 performed no code modification; read-only assessment + bookkeeping only |
| P5-12 | Authority completion recommendation returned | PASS — §10 (PASS WITH RESIDUAL CONCERNS; no self-certification) |

## 13. Posture

Phase P5 COMPLETE as a consolidated acceptance assessment. Continuation restrictions honoured: no XM8 manifest modification (manifest byte-identical at `0cb17142…`); no certified-surface expansion; no grammar/parser change; no new provider transport; no cluster cognition or consensus; no WS5-B implementation; no remote push; thirteen standing pauses in force with the one narrow certified-surface exception. Awaiting Authority adjudication of: SF-1..SF-4 (§9), RC-WS5A-P-1..4 recommendations (§6), the completion recommendation (§10), the WS5-A11 A-D13 documentation authorisation at acceptance, and the re-freeze execution request (draft act AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01, unchanged, per the binding sequencing condition). WS5-A closure RESERVED; WS5-B NOT OPENED; WS-6 NOT OPENED.

End of WS5A-P5-CONSOLIDATED-AUTHORITY-RETURN-PRM-D1-D14-01.
