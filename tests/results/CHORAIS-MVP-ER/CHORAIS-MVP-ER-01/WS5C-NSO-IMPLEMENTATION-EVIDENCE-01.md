# WS5-C NSO IMPLEMENTATION EVIDENCE — NSO-D1..D12

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01
(recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01.md`)

**Parent instruments:** WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01 (D-1 as amended by AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01, D-2 strict parsing, D-3 opaque_text, LIVE-G0); WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01 (Option B adopted); WS5-C-LIVE-GENERATION-ROBUSTNESS-01 (GR-D1..D10 ACCEPTED by the commission §2); WS5-C-EXECUTION-MEMORY-DETERMINISM-01 (EMD-01..EMD-10).

**Date:** 2026-12-16. **Executor:** Zed. **Authority:** figurativelycthulhu.
**Programme:** Chorais MVP Execution Realisation. **Tranche:** CHORAIS-MVP-ER-01. **Workstream:** WS-5, Phase WS5-C.
**Repository HEAD (unchanged, no commits made):** `6217047b1753cb224bf1e887cace9e41903f4dbe`.

**Classification:** Executor evidence return. Gate promotion, WS5-C closure and any XM8 re-freeze remain SEPARATE AUTHORITY acts. Nothing in this document is self-certifying.

**Executive summary.** Option B (provider-native structured output) was implemented within the certified-surface schedule (interim drift rows W5C-2, W5C-3) and executed to full conformance: the deterministic NSO suite is 32/32 PASS, the live runner is **150 PASS / 0 FAIL** across all 14 scenarios (11 executed authorised live invocations, wire model set exactly `{gemma4:12b, llama3.1:8b, qwen2.5-coder:14b}`), and **both prior structured-output failure classes are resolved** — markdown fencing (previously 8/8 for gemma4:12b) and schema-wrapper mirroring (previously 4/4 for llama3.1:8b) are prevented under the provider-native format. Negative-path behaviour (refusal, provider failure, timeout, strict parsing, `opaque_text`) remains fail-closed and regression-protected. The sole XM8 lockdown subfailure is the ledgered W5C-2 drift on `chorais/runtime/persona_executor.py`, fully attributed. The consolidated re-freeze request is prepared but NOT executed.

---

## NSO-D1 — Opening Baseline and Certified-Surface Schedule

### Pre-change baseline (recorded BEFORE any NSO edit, HEAD `6217047b…`)

Recorded in `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5C-SCHEMA-CARRIAGE-01.md` (NSO extension §"NSO certified-surface schedule and pre-modification baseline"):

| File | Pin status | Pre-change digest | Authorising provision (Document 1 §4) |
|---|---|---|---|
| `chorais/runtime/persona_executor.py` | PINNED (manifest `f0588c91…`), live `947431ac…` = ledgered W5C-1 drift | `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7` | §4 candidate schedule: "Existing schema carriage and native-format translation" |
| `chorais/providers/ollama_llm.py` | UNPINNED, frozen-contract protected | `1df562e5b07bfc2df42a344cdb5aee1f974d0657f0428b972a19e77eb0af1bff` | §4 candidate schedule: "Existing Ollama adapter — Native structured-output request mapping" |
| `chorais/providers/ollama_runtime_transport.py` | UNPINNED, frozen-contract protected | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | §4 candidate schedule: transport — verified pass-through (`_prepare_payload` copies the payload dict verbatim); NO modification planned or performed |

Explicitly NOT modified (protected, commission §4/§6/§12): `chorais/providers/models.py` (pinned `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` — independently recomputed this session, live MATCHES the manifest), `chorais/runtime/stage_executor.py`, `chorais/runtime/runtime_loop.py`, `chord/bootstrap/run_chord.py`, CIET `cognition/io/validator.py`, the Chord grammar and generated parser, and the XM8 manifest (`73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership 398, UNTOUCHED).

Scope boundary: the delegated provider crossing (`chorais/runtime/delegated_provider.py`, cognition-owned request construction) is OUT of scope — the delegated path is opt-in and modifying its request contract would be a frozen-contract change (Document 1 §6). Native structured output is realised on the in-process provider request path only.

### Post-change digests (recomputed 2026-12-16, final)

| File | Final digest | Ledger status |
|---|---|---|
| `chorais/runtime/persona_executor.py` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | **W5C-2** — AUTHORISED, PENDING CONSOLIDATED WS5-C RE-FREEZE (supersedes W5C-1 `947431ac…`; interim `05ca1725…` superseded) |
| `chorais/providers/ollama_llm.py` | `2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5` | **W5C-3** — UNPINNED surface; attributed; NO manifest action required |
| `chorais/providers/ollama_runtime_transport.py` | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | UNCHANGED (pass-through only) |
| `chorais/providers/models.py` | `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` | UNCHANGED, matches manifest |
| `tests/fixtures/mvp/lockdown_manifest.json` | `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255` | UNTOUCHED, membership 398 |

The G0-14 pre-invocation check in the live runner independently verified these exact digests and the untouched manifest before any live invocation.

---

## NSO-D2 — Native Schema Translation Contract

The certified helper `PersonaExecutor._io_schema_to_native_format` translates the accepted authored io_schema (WS5-A normalised representation carried via `_normalize_request`) into Ollama's native `format` JSON-Schema representation.

### Certified translation literals (verified at import time by the deterministic suite and by every live wire-payload check)

**Research persona** (`score: number` required, `summary: string` required, `tags: list` optional):

```json
{"type":"object","properties":{"score":{"type":"number"},"summary":{"type":"string"},"tags":{"type":"array"}},"required":["score","summary"]}
```

**Review persona** (`approved: boolean` required, `verdict: string` required):

```json
{"type":"object","properties":{"approved":{"type":"boolean"},"verdict":{"type":"string"}},"required":["approved","verdict"]}
```

### Translation semantics

- **Type tokens:** the accepted WS5-A type-token map (`WS5A_IO_SCHEMA_TYPE_TOKENS`, reused via import from the pinned `stage_executor.py` — never redefined) maps `number→number`, `string→string`, `boolean→boolean`, `list→array`.
- **Required semantics:** fields marked required in the authored schema appear in the native `required` array; optional fields (e.g. `tags`) do not (NSO-03/NSO-04).
- **No silent weakening:** no `additionalProperties`, no `items` constraints, and no other unsupported constructs are emitted (test `test_no_additionalproperties_or_items_emitted`) — the native format is a *generation-fidelity aid* only; the authoritative post-response validation remains the authored schema through CIET (NSO-15, LIVE-NSO-15).
- **Declarative-only constructs:** `list<X>` element constraints remain declarative-only (test `test_list_element_constraint_stays_declarative_only`); unknown rule keys are recorded in notes and NEVER forwarded (test `test_unknown_rule_keys_recorded_never_forwarded`).
- **Exclusion-with-note design (see D12 qualification):** unrepresentable or empty type tokens are EXCLUDED from the native format with an explicit note (`io_schema_native_notes`) instead of raising fail-closed (tests `test_unsupported_type_token_excluded_with_note`, `test_empty_type_token_excluded_with_note`). This rework (NSO-22) preserves the accepted WS5-A conformance population exactly: a persona whose schema contains a token the native format cannot represent still executes under the accepted prompt-side instruction contract, with the limitation recorded, rather than becoming an execution failure. Notes are recorded in `metadata["io_schema_native_notes"]` only when non-empty.
- **Malformed shapes fail closed** at translation (test `test_malformed_shapes_fail_closed`); translation is deterministic — identical compositions produce byte-identical native formats (test `test_translation_is_deterministic`, NSO-21).
- **Vacuous schemas** translate to an empty-properties object (test `test_vacuous_schema_translates`).
- The original authored schema is preserved untouched for post-response CIET validation (`recorded request[0] io_schema` verbatim in the live log).

---

## NSO-D3 — Adapter and Executor Implementation

### Executor (`chorais/runtime/persona_executor.py`, W5C-2)

- `_io_schema_to_native_format` helper (certified translation, D2).
- `_to_provider_request` additive changes: `parameters["format"]` = native translation (structured personas only); `metadata["io_schema_native_format"] = True`; `metadata["io_schema_native_notes"]` present only when notes are non-empty; `metadata["io_schema"]` (authored schema) retained from W5C-1; the prompt-side output-format instruction is RETAINED alongside the native format (NSO-22, test `test_nso22_prompt_side_instruction_retained` — belt-and-braces: prompt instruction for models/paths without native-format support, native `format` for Ollama).
- Schema-less personas: NO `format` key, NO native-format metadata, byte-parity with the pre-carriage contract (NSO-17, tests `test_nso17_schemaless_wire_and_request_parity`).

### Adapter (`chorais/providers/ollama_llm.py`, W5C-3)

- Maps `request.parameters["format"]` → wire payload `format` key.
- **Fails closed on a non-mapping format BEFORE transport** (test `test_nso06_invalid_format_fails_closed_before_transport`) — a malformed native format can never reach the wire.

### Transport (`chorais/providers/ollama_runtime_transport.py`)

- UNCHANGED (`e371319e…` verified before and after): `_prepare_payload` copies the payload dict verbatim, so the additive `format` key passes through without a transport change.

### Wire contract (unchanged shape, additive key)

- Structured payloads: `{model, prompt, stream, options{temperature, num_predict}, format}`.
- Schema-less payloads: no `format` key; options always exactly `{temperature, num_predict}`.
- `ProviderRequest` parameters: `{temperature, max_tokens}` (+ `format` when structured).

---

## NSO-D4 — Frozen-Contract Compatibility Report

| Contract | Status |
|---|---|
| `ProviderRequest` / `ProviderSignal` field structures | UNCHANGED — both are open Mappings on the pinned `models.py`; no dataclass or field change (`test_nso07_frozen_request_contract_preserved`) |
| `chorais/providers/models.py` | UNCHANGED, `b98a6e37…` matches the manifest |
| Provider identity semantics | Preserved — per-scenario singleton model attribution and echo verification (LIVE-NSO-08/13, GLOBAL-LIVE-02) |
| Governance admission | Preserved — X9.E002 refusal before provider execution (LIVE-NSO-09; NSO-16) |
| Error classifications | Preserved — `persona_output_parse_failed`, `persona_output_schema_failed`, typed transport/timeout errors (NSO-11..15; LIVE-NSO-09/10/11) |
| Request provenance | Preserved — plus additive `io_schema_native_format`/`io_schema_native_notes` metadata (NSO-20) |
| Transport activation defaults | Preserved — transport untouched; live transport remains opt-in |
| CIET validation | Authoritative, UNCHANGED (LIVE-NSO-15) |
| Strict JSON parsing | RETAINED — fenced responses still fail explicitly (NSO-14; LIVE-NSO-06 explicit-failure branch retained in the deterministic suite) |
| `opaque_text` fallback | UNCHANGED (NSO-17; D-4-schema-less scenario 9/9 PASS on the live path) |
| No automatic fence extraction, repair, retry | CONFIRMED — AST and behavioural checks (NSO-21; G0-12; GR-16 posture maintained) |

Wire `format` reaches the provider through the existing open `parameters` mapping — no frozen contract amendment was required (Document 1 §6 satisfied).

---

## NSO-D5 — NSO-01..NSO-24 Acceptance Matrix

Deterministic suite: `tests/unit/test_ws5c_nso_native_structured_output.py` — **32 passed** (re-run this session, 4.41s). Test names are cited per gate; live corroboration from `WS5C-NSO-LIVE-RUNNER-01.log` where applicable.

| Gate | Requirement | Deterministic evidence | Live corroboration | Verdict |
|---|---|---|---|---|
| NSO-01 | Authored schema reaches the provider boundary | `test_nso01_schema_reaches_provider_boundary` | `E2E-C1.LIVE-NSO-01`, `E2E-C2.LIVE-NSO-01` (×3) | PASS |
| NSO-02 | Supported fields translated faithfully | `test_nso02_research_schema_translates` (+ `test_vacuous_schema_translates`) | wire `payload.format` equals the certified translation on every structured call | PASS |
| NSO-03 | Required-field semantics preserved | `test_nso03_required_semantics_preserved` | `required: ["score","summary"]` on the wire | PASS |
| NSO-04 | Optional-field semantics preserved | `test_nso04_optional_fields_not_required` | `tags` absent from native `required`; materialised optional | PASS |
| NSO-05 | Type preservation | `test_nso05_type_preservation` | score number, summary string, tags array/list on live envelopes | PASS |
| NSO-06 | Native request option carried | `test_nso06_wire_payload_carries_format` | `E2E-C1.LIVE-NSO-01` (payload.format on every wire payload) | PASS |
| NSO-07 | Frozen request contract unchanged | `test_nso07_frozen_request_contract_preserved` | wire options keys exactly `{temperature, num_predict}` | PASS |
| NSO-08 | Provider/model identity attributable | `test_nso08_provider_identity_attributable` | GLOBAL-LIVE-02, LIVE-NSO-13 | PASS |
| NSO-09 | Valid response, strict parsing succeeds | `test_nso09_10_valid_response_materialises_through_ciet` | baseline C1 materialised | PASS |
| NSO-10 | CIET validation accepts conformant output | `test_nso09_10_valid_response_materialises_through_ciet` | `E2E-C1.LIVE-07` (×3) | PASS |
| NSO-11 | Missing required field fails explicitly | `test_nso11_missing_required_field_fails` | (mock corruption class) | PASS |
| NSO-12 | Incorrect field type fails explicitly | `test_nso12_wrong_type_fails` | (mock corruption class) | PASS |
| NSO-13 | Malformed JSON fails explicitly | `test_nso13_malformed_json_fails` | (mock corruption class) | PASS |
| NSO-14 | Markdown-fenced response still rejected under strict parsing | `test_nso14_fenced_response_rejected` | LIVE-NSO-06: fencing PREVENTED live; deterministic rejection preserved | PASS |
| NSO-15 | Schema-wrapper mirroring rejected / prevented | `test_nso15_schema_wrapper_mirroring_rejected` | LIVE-NSO-05: mirroring PREVENTED (llama3.1:8b top-level conformant) | PASS |
| NSO-16 | Governance refusal prevents invocation/output | `test_nso16_governance_refusal_prevents_request` | LIVE-NSO-09 (9/9, zero wire invocations) | PASS |
| NSO-17 | Schema-less `opaque_text` unchanged | `test_nso17_schemaless_wire_and_request_parity` | D-4-schema-less 9/9 on the live path | PASS |
| NSO-18 | WS-3 binding consumes validated result | `test_nso18_ws3_binding_consumes_validated_result` | `E2E-C1.LIVE-09`, `E2E-C2.binding` (×3) | PASS |
| NSO-19 | CLI JSON output types/fields preserved | `test_nso19_cli_json_output_integrity` | (deterministic serialisation pathway) | PASS |
| NSO-20 | Provenance: schema, provider, model attributable | `test_nso20_native_provenance_attributable`, `test_nso20_notes_recorded_when_declarative_only` | resolution log + per-scenario attribution | PASS — with the recorded RC-WS5A-P-1 `model=None` qualification (D12) |
| NSO-21 | No new replay mechanism | `test_nso21_deterministic_no_replay_machinery` | single invocation per scenario (G0-12) | PASS |
| NSO-22 | Regression: WS5-A/B behaviour preserved | targeted WS5-A/B/C regression (D11) + the exclusion-with-note rework preserving the WS5-A conformance population | — | PASS WITH QUALIFICATION (D12) |
| NSO-23 | XM8: modified protected surfaces attributed | ledger W5C-2/W5C-3 (D1) | G0-14 digest verification pre-invocation | PASS (ledgered; re-freeze separate Authority act) |
| NSO-24 | No competing machinery — existing parser/validator reused | whole-suite structure; `test_nso24_two_personas_independent_native_schemas` | LIVE-NSO-15 | PASS |

**Result: 24/24 determinable — all PASS, one PASS WITH QUALIFICATION (NSO-22, D12). No gate was promoted to BLOCKED; no test required reserved architectural authority.**

---

## NSO-D6 — LIVE-NSO-01..15 Execution Evidence

Source: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-NSO-LIVE-RUNNER-01.py` + `.log` (redacted). LIVE-G0: **16/16 PASS** before any invocation. Final summary: **150 PASS / 0 FAIL, exit code 0.**

### Scenario verdicts (Section 11, verbatim counts)

| Scenario | Checks | Target model |
|---|---|---|
| LIVE-NSO-09-refusal | 9 PASS | (refused before wire) |
| LIVE-NSO-10-provider-failure | 9 PASS | inert failure endpoint |
| LIVE-NSO-11-timeout | 8 PASS | ephemeral local listener |
| LIVE-G0 | 16 PASS | — |
| LIVE-NSO-02.03-baseline-C1 | 15 PASS | gemma4:12b |
| LIVE-NSO-04-E2E-C2-two-personas | 11 PASS | gemma4:12b |
| D-4-schema-less | 9 PASS | gemma4:12b |
| LIVE-NSO-06-prose-bias | 7 PASS | gemma4:12b |
| E2E-C1-SUP-qwen2.5-coder-14b | 13 PASS | qwen2.5-coder:14b |
| E2E-C2-SUP-qwen2.5-coder-14b | 11 PASS | qwen2.5-coder:14b |
| LIVE-NSO-05-wrapper-regression-C1 | 15 PASS | llama3.1:8b |
| E2E-C2-SUP-llama3.1-8b | 11 PASS | llama3.1:8b |
| E2E-C6-parity | 9 PASS | mock vs recorded live target (0 live calls) |
| GLOBAL-LIVE-02 | 7 PASS | all authorised models |

### Executed live population

- **11 executed authorised invocations** (within the planned adaptive bounds [5, 11]; G0-11 PASS).
- Wire model set exactly `{gemma4:12b, llama3.1:8b, qwen2.5-coder:14b}`; Ollama echo set identical (LIVE-02.global-echo PASS).
- Every canonical model resolution terminated at the literal `"default"` and was substituted to a declared authorised target only; all substitutions recorded in the model-resolution log (11 entries).
- Per-scenario singleton attribution verified for all 8 authorised scenarios (LIVE-02.per-scenario PASS).

### LIVE-NSO-01..15 dispositions

| Gate | Demonstration | Evidence |
|---|---|---|
| LIVE-NSO-01 | Native-format request: every wire payload carries `payload.format` equal to the certified native translation; every `ProviderRequest` carries `parameters.format` and `metadata.io_schema_native_format=True`; wire options keys stay exactly `{temperature, num_predict}` | `E2E-C1.LIVE-NSO-01`, `E2E-C2.LIVE-NSO-01` (baseline + qwen + llama C2 runs) — **actual live request, not mock** |
| LIVE-NSO-02 | Baseline model gemma4:12b returned a conformant structured result | `LIVE-NSO-02` headline check (baseline C1) — **actual live response** |
| LIVE-NSO-03 | Research persona: declared fields (summary string, score number) validated through CIET, materialised as typed content | `LIVE-NSO-03` headline check |
| LIVE-NSO-04 | Two independent persona schemas validated independently (research + review; approved boolean + verdict string); per-persona native carriage, never conflated | `LIVE-NSO-04` headline checks on baseline C2, qwen C2, llama C2 |
| LIVE-NSO-05 | **Schema-wrapper regression PREVENTED**: llama3.1:8b returned top-level schema-conformant content under the provider-native format; CIET accepted it; no mirror shape observed | `LIVE-NSO-05` headline check (wrapper-regression-C1, 15/15) |
| LIVE-NSO-06 | **Markdown-fence regression**: NO false successful materialisation — no fences appeared in the raw response despite explicit prose bias ("fencing PREVENTED"); the strict-rejection path is additionally demonstrated deterministically (NSO-14) | `LIVE-NSO-06` headline check (prose-bias, 7/7) |
| LIVE-NSO-07 | Schema validation performed against the authored io_schema (`source=authored_persona_config_io_schema`, declared fields recorded) | `E2E-C1.LIVE-07` (×3) |
| LIVE-NSO-08 | Persona-specific typed fields preserved (summary string, score number, tags optional list); authored persona identity preserved in the envelope | `E2E-C1.LIVE-08`, `E2E-C1.LIVE-08b` (×3) |
| LIVE-NSO-09 | Structured result available through the WS-3 declared composition-output binding (value equals `structured.content.summary`) | `E2E-C1.LIVE-09`, `E2E-C1-SUP1.LIVE-09`, `E2E-C1-SUP-LLAMA.LIVE-09` |
| LIVE-NSO-10 | CLI presents the validated result — covered deterministically (NSO-19 canonical serialisation pathway) and through the recorded composition-output presentation checks | NSO-19 + scenario output sections |
| LIVE-NSO-11 | Governance and provenance attributable — X9.E002 admission refusal before provider execution, zero wire invocations, no fabricated result | LIVE-NSO-09-refusal scenario (9/9) |
| LIVE-NSO-12 | Provider failure explicit — typed transport error at the wire boundary, no successful output published | LIVE-NSO-10-provider-failure scenario (9/9) |
| LIVE-NSO-13 | Timeout explicit and bounded — typed socket timeout at the wire boundary, no fabricated output, existing timeout contract preserved | LIVE-NSO-11-timeout scenario (8/8) |
| LIVE-NSO-14 | No fallback — no silent provider or model substitution: every authorised registry contains exactly the ollama backend; every substitution targeted a declared authorised model and fired only on the canonical literal `"default"`; executed target set ⊆ mandatory baseline + D-1-amendment supplementary set | `LIVE-NSO-14` headline check (Section 10) |
| LIVE-NSO-15 | Validation integrity: CIET remains authoritative — identical authored io_schema, identical strict parser and identical schema envelope shared by mock and live executions; neither side bypasses validation | `LIVE-NSO-12`/`LIVE-NSO-15` parity headline checks |

**Per the commission §8: LIVE-NSO-01..04 rest on actual live request/response evidence — no mock response was used to satisfy them.** (The parity scenario is deliberately mock-only — 0 live calls — comparing the deterministic mock envelope against the recorded live comparison target from the same run; envelope key shape, schema envelope and declared-output shape are identical.)

### Representative live structured envelope (baseline C1, gemma4:12b)

```json
{"content": {"score": 0.9, "summary": "Deterministic mock-provider testing ensures consistent, reproducible results by isolating the system from external dependencies, allowing for precise verification of runtime conformance. It eliminates environmental noise, making it easier to identify specific logic errors and regressions.", "tags": ["testing", "software engineering", "conformance", "mocking"]}, "persona": {"name": "Analyst", "version": "1.0.0"}, "schema": {"declared_fields": ["score", "summary", "tags"], "metadata": null, "payload_kind": "single", "source": "authored_persona_config_io_schema", "type_tokens": {"score": "number", "summary": "string", "tags": "list"}}, "status": "success", "trailing_prose": false}
```

Typed content throughout: score is a number, summary a string, tags a list (with `tags: []` observed on one supplementary envelope — optional-field semantics respected). `trailing_prose: false` on every materialised envelope.

### Failure-class resolution summary (the corrective objective)

| Failure class | GR diagnostic baseline | NSO live result |
|---|---|---|
| Markdown-fenced JSON (gemma4:12b 8/8; qwen2.5-coder:14b fenced at t0) | 0 structured materialisations in 16 invocations | **PREVENTED** — baseline C1/C2 and qwen C1/C2 materialised; no fences observed under the native format (LIVE-NSO-06: "fencing PREVENTED") |
| Schema-wrapper mirroring (llama3.1:8b 4/4) | unfixable by fence extraction | **PREVENTED** — llama3.1:8b returned top-level schema-conformant content; LIVE-NSO-05 15/15 PASS |

### Redaction verification

Only loopback addresses appear anywhere in the log (`127.0.0.1:9` intentional inert failure endpoint; `127.0.0.1:56846` ephemeral timeout listener). The remote endpoint value never appears in source, log or evidence. No credentials recorded.

---

## NSO-D7 — Schema-Specific Persona Conformance

- **Two independently defined persona schemas** (research: `score:number` R, `summary:string` R, `tags:list` O; review: `approved:boolean` R, `verdict:string` R), each authored in Chord `io_schema` blocks.
- **Independent carriage:** `E2E-C2.LIVE-NSO-01` — `wire[0].format` equals the research persona's certified translation and `wire[1].format` the review persona's; the two authored schemas are carried independently and never conflated (verified on baseline C2, qwen C2 and llama C2 runs).
- **Independent typed content:** both personas materialised their own validated structures (research score/summary/tags; review approved/verdict).
- **Different required fields:** research requires `score`+`summary`; review requires `approved`+`verdict` — native `required` arrays differ accordingly (NSO-03).
- **Optional-field semantics:** `tags` optional — absent from native `required`; live envelopes show it populated or empty/omitted without failure (NSO-04).
- **Type validation:** number/string/boolean/array all exercised live and in the deterministic suite (NSO-05).
- **No leakage:** per-persona native carriage + independent envelope `schema` blocks; `test_nso24_two_personas_independent_native_schemas` and the three E2E-C2 executions.
- **WS-3 typed binding:** declared composition outputs `analysis`/`review` resolved field-level through `${stages.Invoke.structured.content.summary}` / `${stages.Review.structured.content.verdict}` on every C2 run.

---

## NSO-D8 — Negative-Path and Governance Regression

- **Governance refusal (LIVE-NSO-09):** 9/9 — X9.E002 admission refusal BEFORE provider execution; zero wire invocations; no successful output published (only `__last_error__` accumulated); no fabricated result. A governance refusal cannot become successful output (Document 1 §10).
- **Provider failure (LIVE-NSO-10):** 9/9 — typed transport error at the wire boundary against an inert failure endpoint; reason carries the (redacted) failure detail; no successful output published.
- **Timeout (LIVE-NSO-11):** 8/8 — typed socket timeout at the wire boundary against an ephemeral local listener; existing timeout contract preserved; no fabricated output.
- **Strict parsing retained (NSO-14):** fenced/malformed responses still fail explicitly in the deterministic suite; the live strict-rejection branch remained available and unweakened even though the native format prevented fencing from occurring.
- **Mock corruption classes (NSO-11..NSO-15):** missing-field, wrong-type, malformed-JSON, fenced, schema-wrapper all fail explicitly with the existing parse/schema error classifications; no corrupted response is silently converted to success.
- **Schema-less fallback (NSO-17 / D-4):** 9/9 on the live path — `opaque_text` behaviour, no schema carriage, no native-format metadata, byte-parity with the pre-carriage contract.
- **No automatic retry/repair:** G0-12 AST check (single invocation per scenario, no retry loop); `test_nso21_deterministic_no_replay_machinery`; consistent with GR-16 and the EMD addendum.

---

## NSO-D9 — WS-3 Binding and CLI Output Evidence

- **Binding consumption (live):** `E2E-C1.LIVE-09` and its supplementary equivalents — the structured result is available through the WS-3 declared composition-output binding with the resolved value equal to `structured.content.summary`; `E2E-C2.binding` — both declared composition outputs (`analysis`, `review`) resolve field-level.
- **Binding consumption (deterministic):** `test_nso18_ws3_binding_consumes_validated_result` — downstream reference resolution through the accepted generic WS-3 contract; terminal presentation equality (`{"result": "all good"}`).
- **CLI JSON integrity (deterministic, NSO-19):** canonical serialisation (the CLI JSON pathway) preserves the typed structured content — `structured.content.summary` string intact, `score` a JSON number, `tags` a JSON list; field names and JSON-compatible types preserved (NSO-19; NSO-18).
- **No persona-specific binding namespace** was introduced; the accepted generic WS-3 binding contract remains authoritative.

---

## NSO-D10 — Temperature and Generation-Setting Attribution

- **Generation settings unchanged and attributable:** wire options remain exactly `{temperature, num_predict}` on every structured and schema-less payload (asserted live and in NSO-07); the runtime default temperature (0.0, per the GR audit) is forwarded unchanged; no seed or other sampling parameter was introduced.
- **Model attribution:** every authorised invocation's wire model and Ollama echo recorded and asserted (LIVE-NSO-13; GLOBAL-LIVE-02); the full model-resolution log (11 entries) records every substitution with its scenario and canonical value.
- **Consistency with prior determinations:** temperature 0 remains diagnostic-only (GR/EMD addenda); the native-format mechanism is independent of temperature selection; no deterministic-generation claim is made — generation nondeterminism is PERMITTED under WS5-C-EXECUTION-MEMORY-DETERMINISM-01, with accepted results subject to existing execution-record contracts.
- **EMD-06 gap status unchanged:** generation settings are attributable at the wire/invocation layer (this evidence) but are still not persisted in persona provenance — recorded gap, separately governed (Document 2, DRAFT OUTLINE, NOT ISSUED; not executed).

---

## NSO-D11 — Regression and XM8 Preservation Report

### Battery (all re-run this session against the final implementation baseline)

| Population | Command | Result |
|---|---|---|
| NSO deterministic suite | `.venv/bin/python -m pytest tests/unit/test_ws5c_nso_native_structured_output.py -q` | **32 passed** (4.41s) |
| Targeted WS5-A/B/C regression | 6 files: `test_ws5a_persona_dispatch.py`, `test_ws5a_persona_e2e.py`, `test_ws5a_sf3b_cli_conformance.py`, `test_ws5b_p4_e2e.py`, `test_ws5c_schema_carriage.py`, `test_ws5c_nso_native_structured_output.py` | **113 passed, 4 subtests passed** (28.07s) |
| Chord sanity | `.venv/bin/python scripts/chord-sanity tests` | **155/155 files passed** |
| XM8 lockdown | `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q` | **1 failed, 3 passed, 403 subtests passed** — the sole failure is `SUBFAIL(path='chorais/runtime/persona_executor.py')`, i.e. exactly the ledgered **W5C-2** drift; **zero unexplained drift** |

Citation note: the earlier `WS5C-IMPLEMENTATION-EVIDENCE-01.md` recorded a "154-test targeted" figure from a broader 7-file run; the 6-file population above is what was run here and is what this document claims (113 + 4 subtests).

### XM8 preservation

- Manifest UNTOUCHED: SHA-256 `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership 398 (independently recomputed this session).
- Ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5C-SCHEMA-CARRIAGE-01.md`: **W5C-1** superseded; **W5C-2** `persona_executor.py` → `ad752a54…` (AUTHORISED, PENDING CONSOLIDATED RE-FREEZE; includes the NSO-22 rework note); **W5C-3** `ollama_llm.py` → `2b0b0e3f…` (UNPINNED — attributed, no manifest action required). Transport `e371319e…` unchanged.
- Pre-change digests for every affected surface were recorded BEFORE modification (D1); G0-14 verified all digests and the untouched manifest before any live invocation; lockdown run at the integration gate (D11 above); no automatic re-pin or membership change occurred.

---

## NSO-D12 — Residual Concerns and Completion Recommendation

### Qualifications (each recorded, none hidden)

1. **NSO-22 / exclusion-with-note design — PASS WITH QUALIFICATION.** The NSO-22 rework made unrepresentable or empty type tokens EXCLUDED from the native format with an explicit `io_schema_native_notes` entry instead of raising fail-closed. Rationale: a fail-closed raise would have broken personas that are already conformant under the accepted WS5-A conformance population (prompt-side instruction only), i.e. it would have introduced a regression rather than preserving behaviour. The limitation is recorded in metadata and provable by test (`test_unsupported_type_token_excluded_with_note`, `test_empty_type_token_excluded_with_note`, `test_nso20_notes_recorded_when_declarative_only`). Authoritative validation is unaffected: CIET still validates against the full authored schema. The Authority may prefer a different disposition (e.g. fail-closed for specific token classes) — this is returned as a qualification, not silently settled.
2. **RC-WS5A-P-1 (provider/model authorability) remains OPEN.** Persona provenance carries `model=None` — the certified dispatch metadata never receives the substituted model name. Recorded as a qualification check in the runner; no authored-model-selection claim is made (Document 1 §12 preserves the concern).
3. **Run-route qualifications.** Live evidence was produced through the canonical `run_mirror` route (from `tests.unit.test_ws5a_persona_e2e`) with the production Ollama transport via an opt-in seam. `run_chord.py` is XM8-pinned and its literal CLI persona path is Mock-only by design; CLI presentation is therefore evidenced deterministically (NSO-19) and through composition-output presentation checks rather than a live `run_chord.py` invocation. This matches the qualification recorded in the prior WS5-C evidence documents.
4. **Provider-capability findings are RESOLVED for the tested population:** under the native format, neither markdown fencing nor schema-wrapper mirroring occurred for any of the three authorised models. This is not extrapolated beyond the tested models/scenarios.
5. **EMD replay-reuse gap (EMD-04/EMD-06) remains OPEN and separately governed** — the Execution-Memory-Replay-Gap-Assessment (Document 2) is a DRAFT OUTLINE, NOT ISSUED, and was NOT executed. No replay, recovery or execution-memory implementation was performed (NSO-21 PASS).
6. **Literal-None vs missing-field semantics, DOC-WT-006 / DOC-TUT-009** retain their existing dispositions; nothing in this commission closed or reassigned any concern.

### Completion recommendation (non-authoritative)

- NSO-D1..D12 are COMPLETE. The deterministic and live conformance objectives of the NSO commission are met, with the qualifications above.
- The Executor recommends the Authority consider, as SEPARATE ACTS: (a) WS5-C evidence-gate promotion (WS5-C0..C11 classification against the accepted evidence); (b) the consolidated XM8 re-freeze (request prepared, below); (c) WS5-C closure with residual-concern disposition. **WS5-C closure is NOT self-declared.**
- WS-6 remains UNOPENED. No remote Git push was made. No new `.fugue/work/` population. Thirteen standing pauses preserved. No commits made; HEAD remains `6217047b…` with the working tree carrying the implementation uncommitted per programme posture.

---

## Annex A — Consolidated XM8 Re-Freeze Request (PREPARED, NOT EXECUTED)

**Proposed instrument:** consolidated WS5-C XM8 re-freeze, separate Authority act (Document 1 §12; WS5C opening disposition D-11).

**Current canonical state (untouched):** manifest SHA-256 `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership 398 (accepted WS5-B re-frozen baseline).

**Proposed re-pin action (single entry):**

| File | Current manifest digest | Proposed new digest | Ledger authority |
|---|---|---|---|
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | W5C-2 (supersedes W5C-1 `947431ac…` and interim `05ca1725…`) |

**No other manifest action proposed:**

- `chorais/providers/ollama_llm.py` (`2b0b0e3f…`, W5C-3) is an UNPINNED surface — attributed in the ledger; no manifest membership or digest action required.
- `chorais/providers/ollama_runtime_transport.py` (`e371319e…`) unchanged — no action.
- All other pinned surfaces verified unchanged (lockdown: 403 subtests PASS; sole subfailure is the W5C-2 entry above).
- Membership remains 398; no member added or removed.

**Supporting evidence:** this document (D1, D5, D11); `WS5C-NSO-LIVE-RUNNER-01.log` G0-14; the interim drift ledger; the accepted WS5-B baseline. Execution of the re-freeze, including manifest rewrite and lockdown re-verification, awaits explicit Authority issue. **The manifest has NOT been modified by the Executor.**

---

## Annex B — Evidence Locations

| Artefact | Path |
|---|---|
| Governing commission (verbatim) | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01.md` |
| Interim drift ledger | `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5C-SCHEMA-CARRIAGE-01.md` |
| NSO live runner | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-NSO-LIVE-RUNNER-01.py` |
| NSO live run log (redacted) | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-NSO-LIVE-RUNNER-01.log` |
| Deterministic NSO suite | `tests/unit/test_ws5c_nso_native_structured_output.py` |
| Prior WS5-C evidence (carriage, live, GR) | `WS5C-IMPLEMENTATION-EVIDENCE-01.md`, `WS5C-LIVE-EXECUTION-EVIDENCE-01.md`, `WS5C-GR-GENERATION-ROBUSTNESS-AND-CORRECTIVE-ASSESSMENT-EVIDENCE-01.md` (same directory) |
| Session log | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` |
| Active-tranche Working State | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` |

*End of NSO-D1..D12 evidence return.*
