# WS5C-LIVE-EXECUTION-EVIDENCE-01.md

**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** CHORAIS-MVP-ER-01-WS-5
**Phase:** WS5-C — Persona Response Materialisation and Structured Cognition Output Fidelity
**Classification:** Live-provider execution evidence (LIVE-01..LIVE-15, E2E-C1/C2/C4/C6, LIVE-G0)
**Date:** 2026-12-16
**Status:** COMPLETE — RECORDED HONESTLY, INCLUDING FAILURES

## 0. Governing Instruments and Scope

- AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
  (D-1 conditional live-provider approval; D-2 strict JSON parsing retained;
  D-3 opaque_text retained; §8 LIVE-G0 mandatory pre-invocation gate;
  §9 LIVE-01..LIVE-15 acceptance tests).
- D-1 amendment (recorded): additional models that are available may be used
  as supplementary targets; the minimum authorised set is gemma4:12b.
- Sole certified implementation surface: `chorais/runtime/persona_executor.py`
  (current digest `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7`,
  ledgered as interim drift row W5C-1). No other surface was modified.
- Execution record: `WS5C-LIVE-RUNNER-01.log` (full, redacted). Runner:
  `WS5C-LIVE-RUNNER-01.py`. Repository HEAD at execution:
  `9e6bdbb7b0cbec97bed4e4d5ea0428bdc04317ef`.

**Endpoint restriction (D-1):** no endpoint value, hostname, or address
appears anywhere in this evidence, the runner source, or the execution log.
All endpoint-derived tokens are replaced with `<REDACTED-ENDPOINT>` by the
runner's redaction filter before any output is written.

**Model-selection qualification (RC-WS5A-P-1, preserved):** Chord model
authoring is grammar-impossible; every tier of the certified
`PersonaExecutor._resolve_model` terminates at the literal `"default"`. A
RECORDING SUBCLASS in the runner substitutes the scenario's authorised target
model ONLY on that canonical literal, records every substitution, and asserts
the canonical resolution was exactly `"default"` (LIVE-02). The certified file
is not modified; provenance still carries `model: null` (the certified dispatch
metadata never receives the substituted model name). No authored-model-selection
claim is made; RC-WS5A-P-1 remains OPEN.

## 1. Execution Summary

| Item | Value |
| --- | --- |
| Runner | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-LIVE-RUNNER-01.py` |
| Log | `WS5C-LIVE-RUNNER-01.log` (redacted, full) |
| Exit code | 1 (one or more FAIL verdicts, recorded honestly; never fabricated) |
| Total checks | 95 |
| FAIL | 22 |
| SKIP | 1 (E2E-C2-baseline — bounded-population discipline, never retried) |
| Authorised-endpoint live invocations | 5 (planned adaptive bounds [5, 9]; G0-11) |
| Inert-endpoint attempts | refusal 0, failure 1, timeout 1 (never reach the authorised endpoint) |
| Live-G0 verdict | PASS (16/16) |
| Certified-surface digest | verified `947431ac…` (drift row W5C-1) |

Per-scenario verdicts:

| Scenario | Verdict | Checks |
| --- | --- | --- |
| E2E-C4-refusal | PASS | 8/8 |
| LIVE-12-provider-failure | PASS | 8/8 |
| LIVE-13-timeout | PASS | 7/7 |
| LIVE-G0 | PASS | 16/16 |
| E2E-C1-baseline (gemma4:12b) | FAIL | 3 PASS / 9 FAIL (materialisation) |
| E2E-C2-baseline | **SKIP** | 0 (deliberately not executed) |
| D-4-schema-less | PASS | 8/8 |
| LIVE-14-prose-bias | PASS | 5/5 |
| E2E-C1-SUP-qwen2.5-coder-14b | FAIL | 3 PASS / 9 FAIL (materialisation) |
| E2E-C1-SUP-llama3.1-8b | FAIL | 3 PASS / 9 FAIL (materialisation) |
| E2E-C6-parity | FAIL | 1 PASS / 1 FAIL (no live envelope to compare) |
| GLOBAL-LIVE-02 | PASS | 5/5 |

## 2. THE KEY FINDING — D-2 Reserved Decision Point Is Now Fully Evidenced

The strict JSON-only materialisation contract (D-2) was exercised against the
mandatory baseline model AND both D-1-amendment supplementary models. **All
three failed to materialise a structured envelope**, through TWO distinct,
explicitly classified failure modes:

### 2.1 Failure mode 1 — Markdown-fenced JSON (parse failure)

**Models:** gemma4:12b (baseline), qwen2.5-coder:14b.

Both models returned the correct JSON content **wrapped in a Markdown code
fence** (```` ```json ````), despite the prompt-side instruction ("You must
respond with a single JSON object …").

- Canonical error: `runtime.stage.persona_output_parse_failed`
- Reason metadata: `invalid_json` ("does not begin with parseable JSON")
- Provenance: `status: materialisation_failed`, `materialisation: parse_failed`
- No fabricated output; `stage_ScenaOutputs` absent; accumulated keys exactly
  `["__last_error__"]`
- Baseline response excerpt (raw.response first 500 chars, verbatim from log):
  ` ```json {"outputs": {"fields": {"score": 0.9, … ` — the response ALSO
  mirrors the schema's own `outputs.fields` wrapper rather than emitting flat
  `{summary, score, tags}` content.
- qwen2.5-coder:14b exhibited the identical double deviation (fence +
  wrapper; output_length 380).

### 2.2 Failure mode 2 — Schema-wrapper mirroring (validation failure)

**Model:** llama3.1:8b.

llama3.1:8b returned **unfenced, parseable JSON** — but it mirrored the
schema's own `outputs.fields` wrapper instead of emitting the flat
persona content fields.

- Parsing succeeded (JSON detected); **schema validation then failed**
- Canonical error: `runtime.stage.persona_output_schema_failed`
- Reason metadata: `constraint_violation`; detail: `Missing required schema
  field 'score'` (the top-level object carries `outputs.fields.*`, not flat
  `score`)
- Provenance: `status: materialisation_failed`,
  `materialisation: constraint_violation`
- No fabricated output; `stage_ScenaOutputs` absent; accumulated keys exactly
  `["__last_error__"]`

### 2.3 Interpretation returned to Authority

The supplementary ladder was commissioned precisely to distinguish "the strict
contract is unsatisfiable live" from "the baseline model has a quirk". The
result is decisive:

1. **The strict D-2 contract is unsatisfiable by all three authorised models
   under the prompt-side instruction alone.** This is not a single-model
   anomaly.
2. Both observed failure modes are the runtime behaving CORRECTLY: explicit,
   attributable, non-fabricated failure; no successful output is ever
   published for a non-conforming response; CIET validation and strict parsing
   are preserved intact.
3. The two failure modes are distinct decision inputs for the reserved D-2
   determination:
   - Fence-tolerant extraction (bounded `strip_fences`) would repair mode 1
     only; it would NOT repair mode 2 (wrapper mirroring), which is a
     schema-instruction problem, not a parsing problem.
   - Mode 2 demonstrates that even perfect JSON parsing cannot guarantee
     conformance: the provider must be given a provider-native
     structured-output mechanism or a stronger instruction contract for the
     wrapper-mirroring class of deviation.
4. No fence-tolerant repair, no automatic re-prompting, and no permissive
   parsing was attempted. D-2 remains an Authority-reserved decision;
   the existing strict contract was applied exactly as ratified.

## 3. Per-Test Evidence (Disposition §9 Schedule)

For every live scenario below: provider `ollama`; transport
`OllamaHTTPTransport` (production backend, conformance-checked registration,
registry contains EXACTLY `{"ollama"}`); wire payload shape
`{model, prompt, stream: false, think: false, options: {num_predict: 1024,
temperature: 0.0}}`; every Ollama `model` echo asserted equal to the
scenario's declared target (LIVE-02, per-scenario and global).

### 3.1 E2E-C4 — Governance Refusal (SECTION 1) — PASS 8/8

- Fixture: `e2e_c4_refusal.chord` (identical authoring to E2E-C1; source
  printed verbatim in log). Persona context override: `_narrow_allowlist`.
- Provider/model: ollama; **zero wire invocations** — admission precedes
  provider execution.
- Invocation status: refused. Canonical error:
  `runtime.stage.persona_execution_failed`; metadata
  `admission_code: X9.E002`, `refused_before_provider_execution: True`.
- Provenance: `status: refused`. Accumulated keys exactly
  `["__last_error__"]` — no successful output published.
- Checks: status, code, X9.E002, before-provider, no-output,
  provenance-refused, zero-wire, no-mock-fallback — all PASS.

### 3.2 LIVE-12 — Provider Failure (SECTION 2) — PASS 8/8

- Fixture: `live12_provider_failure.chord` (research schema authoring).
- Endpoint: inert `http://127.0.0.1:9` (nothing listens; 30s budget). This is
  an inert-endpoint attempt and never reaches the authorised endpoint.
- Invocation status: failed. Canonical error:
  `runtime.stage.persona_execution_failed`; metadata
  `error_type: PersonaProviderError`; reason carries the typed transport
  failure chain (redacted in log).
- Wire: one entry with `raw: None` and the recorded typed error at the wire
  boundary; provenance `status: failed`; no successful output published.

### 3.3 LIVE-13 — Timeout (SECTION 3) — PASS 7/7

- Fixture: `live13_timeout.chord` (research schema authoring).
- Endpoint: local accept-and-hold listener (never responds); 2.0s transport
  budget. Inert-endpoint attempt; never reaches the authorised endpoint.
- Invocation status: failed, bounded — elapsed 2.2s; wire recorded a typed
  timeout error ("timed out"); canonical error
  `runtime.stage.persona_execution_failed` with
  `error_type: PersonaProviderError`; provenance `status: failed`; no
  successful output published.

### 3.4 LIVE-G0 — Mandatory Pre-Invocation Gate (SECTION 4) — PASS 16/16

- G0-01 authority instruments present; G0-02 endpoint configured/derived;
  G0-03 reachable via non-model `/api/tags` probe; G0-04 baseline
  gemma4:12b present in endpoint model set; **G0-04b both supplementary
  candidates present** (`qwen2.5-coder:14b`, `llama3.1:8b`); G0-05
  model-fallback guard (per-scenario attribution asserted in SECTION 10);
  G0-06 conformance-checked admission (X9.E002 evidence); G0-07 no
  credentials; G0-08 benign fixed inputs; G0-09 redaction demonstrated;
  G0-10 timeouts defined (600s live / 2.0s timeout probe / 30s inert);
  G0-11 bounded adaptive population [5, 9] recorded; G0-12 no retry loops
  (AST-verified); G0-13 no silent mock fallback; G0-14 HEAD +
  certified-surface digest verified against drift row W5C-1; G0-15 no
  standing pause prohibits (D-1 + D-1 amendment).
- The gate passed BEFORE any authorised-endpoint model invocation.

### 3.5 E2E-C1 Baseline — Live Structured Persona (SECTION 5) — FAIL (honest)

- Fixture: `e2e_c1_live_structured.chord` — persona `Analyst@1.0.0` with
  authored `io_schema` (`outputs { type: "single"; fields { summary: "string";
  score: "number"; tags { type: "list"; required: false } } }`); declared
  composition output `result: "${stages.Invoke.structured.content.summary}"`;
  question is a fixed benign deterministic-testing summary prompt.
- Provider/model: ollama / **gemma4:12b** (mandatory baseline); wire payload
  model = echo = `gemma4:12b`.
- io_schema carriage: request payload `io_schema` carries the authored schema;
  provider-request metadata carries `io_schema`; the provider-facing
  output-format instruction is present in the wire prompt (printed verbatim
  in log from the recorded request).
- Invocation status: executed; actual response received (non-empty,
  `done_reason`-complete raw response; model echo `gemma4:12b`).
- Response classification: **markdown-fenced JSON mirroring the
  `outputs.fields` wrapper** (§2.1).
- Parsing result: explicit failure — `runtime.stage.persona_output_parse_failed`,
  reason `invalid_json`, output_length 580.
- Validation result: not reached (parse precedes validation).
- Materialised persona result: NONE (correct behaviour).
- WS-3 binding: not demonstrated (no envelope); `stage_ScenaOutputs` absent.
- Provenance: `status: materialisation_failed`, `materialisation: parse_failed`,
  persona `{name: Analyst, version: 1.0.0}`, provider `ollama`, source
  `authored_chord_persona`, `model: null` (RC-WS5A-P-1 divergence).
- Check verdicts: LIVE-01/02/04/05 PASS (transport, identity, request,
  response all live and correct); LIVE-03/06/07/08/08b/09/11 FAIL
  (no materialisation); no-mock-fallback PASS.

### 3.6 E2E-C2 Baseline — Two Persona Schemas (SECTION 6) — SKIP

- Deliberately NOT executed: the baseline E2E-C1 did not materialise a
  structured envelope under the strict D-2 contract, so the two-persona
  composition would begin with the same doomed Analyst call. Bounded-
  population discipline (G0-11): no doomed duplicate call, no retry, no model
  substitution. Neutral SKIP record; never counted as FAIL.

### 3.7 D-4 — Schema-Less Persona (SECTION 7) — PASS 8/8

- Fixture: `d4_schema_less_live.chord` — persona `Analyst@1.0.0` with NO
  authored io_schema; fixed benign question.
- Provider/model: ollama / gemma4:12b; wire model = echo = `gemma4:12b`.
- Invocation status: executed; actual live response received (real prose
  text: "Deterministic testing ensures that the same input always produces
  the same output, making bugs easier to reproduce and debug.").
- Parsing/validation: schema-less contract — **opaque_text fallback retained**;
  NO structured envelope published; no default structured projection.
- Materialised result: raw text output present under the accepted
  opaque_text contract.
- io_schema carriage: request payload `io_schema` is None AND provider-request
  metadata carries no `io_schema` key (prompt-side byte-parity with the
  accepted WS5-A contract); NO provider-facing output-format instruction in
  the wire prompt.
- Provenance: `status: executed`, `materialisation: opaque_text`.
- Checks: status, no-structured, raw-output, provenance, no-schema-carriage,
  no-instruction, LIVE-02, no-mock-fallback — all PASS.

### 3.8 LIVE-14 — Invalid Structured Response (SECTION 8) — PASS 5/5

- Fixture: `live14_prose_bias.chord` — research schema authoring with a
  prose-biased question ("Respond in flowing prose. Do not use JSON. …").
- Provider/model: ollama / gemma4:12b; wire model = echo = `gemma4:12b`.
- Invocation status: executed; actual response received.
- Response classification (recorded verbatim in log): "markdown-fenced
  response (JSON-in-fences observed); strict parsing failed explicitly under
  the retained D-2 contract with code runtime.stage.persona_output_parse_failed
  and reason invalid_json; NO fence-tolerant repair was attempted and no
  fabricated output was published."
- The model returned fenced JSON even under an explicit prose bias — further
  evidence of the baseline model's strong fenced-JSON behaviour under a
  schema-instruction prompt (recorded as an honest observation, not a defect).
- Explicit-failure path demonstrated live; the deterministic fenced-response
  and invalid-type unit tests in `tests/unit/test_ws5c_schema_carriage.py`
  remain the deterministic complement.
- No fabricated output; accumulated keys exactly `["__last_error__"]`.

### 3.9 E2E-C1 SUP 1/2 — qwen2.5-coder:14b (SECTION 5b) — FAIL (honest)

- Fixture: identical authoring to E2E-C1 (`e2e_c1_live_structured.chord`).
- Provider/model: ollama / **qwen2.5-coder:14b** (D-1 amendment supplementary;
  G0-04b verified presence before invocation); wire model = echo =
  `qwen2.5-coder:14b`.
- Invocation status: executed; actual response received (non-empty).
- Response classification: markdown-fenced JSON mirroring the wrapper (§2.1).
- Parsing: explicit failure — `runtime.stage.persona_output_parse_failed`,
  reason `invalid_json`, output_length 380.
- Provenance: `status: materialisation_failed`, `materialisation: parse_failed`.
- Check verdicts: LIVE-01/02/04/05 + no-mock-fallback PASS;
  LIVE-03/06/07/08/08b/09/11 FAIL (no materialisation).
- The supplementary two-persona scenario (E2E-C2-SUP qwen) was NOT run: its
  single-persona scenario did not materialise (ladder discipline).

### 3.10 E2E-C1 SUP 2/2 — llama3.1:8b (SECTION 5c) — FAIL (honest)

- Fixture: identical authoring to E2E-C1.
- Provider/model: ollama / **llama3.1:8b** (D-1 amendment supplementary; the
  ladder descended to this candidate only because qwen failed to materialise);
  wire model = echo = `llama3.1:8b`.
- Invocation status: executed; actual response received (unfenced, parseable
  JSON — but wrapper-mirrored, §2.2).
- Parsing: succeeded as JSON.
- Validation: explicit failure — `runtime.stage.persona_output_schema_failed`,
  reason `constraint_violation`, detail `Missing required schema field
  'score'`, output_length 308.
- Provenance: `status: materialisation_failed`,
  `materialisation: constraint_violation`.
- Check verdicts: LIVE-01/02/04/05 + no-mock-fallback PASS;
  LIVE-03/06/07/08/08b/09/11 FAIL (no materialisation).

### 3.11 E2E-C6 / LIVE-15 — Mock-Live Contract Parity (SECTION 9) — FAIL (honest)

- Fixture: `e2e_c6_parity.chord` — identical authoring to E2E-C1, executed
  through the deterministic mock adapter (`MockProviderAdapter`,
  default_output `{"summary": "deterministic mock summary", "score": 0.9,
  "tags": ["mock"]}`). Zero live calls.
- Mock side: terminated; structured envelope with keys
  `content/persona/schema/status/trailing_prose`; schema envelope
  `source: authored_persona_config_io_schema` with declared fields
  `score/summary/tags`; declared composition output `result` =
  "deterministic mock summary"; provenance `status: executed`,
  `materialisation: validated`.
- Live side: **NO live structured envelope exists under the accepted strict
  contract** (all three live structured scenarios failed to materialise).
  Parity cannot be demonstrated and is recorded honestly as FAIL with the
  explicit note that this is the D-2 reserved decision point returned to
  Authority; no fence-tolerant repair was attempted and no evidence was
  fabricated.
- Comparison target: NONE (recorded). The parity comparison methodology
  (envelope key shape, schema envelope identity, declared-output key shape,
  provenance key family) is implemented and ready; it will produce the
  comparison record in any future run in which at least one live structured
  envelope materialises.

### 3.12 GLOBAL LIVE-02 / G0-11.executed-count (SECTION 10) — PASS 5/5

- Executed authorised-endpoint invocations: 5 — within the planned adaptive
  bounds [5, 9].
- Per-scenario model attribution: every scenario's wire payloads and Ollama
  echoes form a singleton equal to that scenario's declared target:
  E2E-C1-baseline → gemma4:12b; D-4-schema-less → gemma4:12b;
  LIVE-14-prose-bias → gemma4:12b; E2E-C1-SUP-qwen2.5-coder-14b →
  qwen2.5-coder:14b; E2E-C1-SUP-llama3.1-8b → llama3.1:8b. Every model
  resolution was canonical `"default"` with the recorded authorised
  substitution. No alternative model was selected by fallback.
- Model-resolution records printed per scenario in the log.
- RC-WS5A-P-1 qualification recorded (provenance `model: null`).

## 4. LIVE-01..LIVE-15 Disposition Summary

| Test | Disposition | Basis |
| --- | --- | --- |
| LIVE-01 | PASS | authorised provider initialised and invoked; wire captured (all live scenarios) |
| LIVE-02 | PASS | provider/model identity exact per scenario, per-scenario + global; no fallback |
| LIVE-03 | FAIL | composition did not terminate for the structured scenarios (materialisation failure) |
| LIVE-04 | PASS | actual cognition request transmitted (authored question on the wire prompt) |
| LIVE-05 | PASS | actual model response received (raw.response non-empty) |
| LIVE-06 | FAIL | response parsed/materialised — explicit parse/validation failure, no envelope |
| LIVE-07 | FAIL | schema validation not reached for fenced models; explicit constraint_violation for llama3.1:8b |
| LIVE-08 | FAIL | persona-specific typed fields not preserved (no materialised envelope) |
| LIVE-09 | FAIL | WS-3 binding not demonstrated (no envelope to bind) |
| LIVE-10 | FAIL | CLI composition output not published (no validated result) |
| LIVE-11 | FAIL | provenance attributable but `materialisation_failed` (not executed/materialised status) |
| LIVE-12 | PASS | provider failure explicit and typed |
| LIVE-13 | PASS | timeout explicit, typed, bounded |
| LIVE-14 | PASS | invalid structured response fails safely, explicitly, without fabrication |
| LIVE-15 | FAIL | mock/live contract parity not demonstrable (no live envelope); methodology ready |

**Mock-only evidence sufficiency:** the governing disposition requires that a
mocked provider response cannot satisfy LIVE-04 or LIVE-05; accordingly all
LIVE-04/05 PASS determinations above rest on actual wire-captured requests and
actual model responses. Conversely, LIVE-03/06..11 remain NOT satisfied by any
live structured run under the strict contract; they are NOT promoted on the
strength of the deterministic unit evidence alone.

## 5. E2E-C1/C2/C4/C6 Disposition

| Scenario | Disposition |
| --- | --- |
| E2E-C1 | FAIL — the live structured pathway executes and fails explicitly; no materialisation under the strict D-2 contract for any authorised model |
| E2E-C2 | SKIP (baseline; bounded population) — not executed to avoid a doomed duplicate call; supplementary ladder applied instead |
| E2E-C4 | PASS — governance refusal before provider execution, zero wire |
| E2E-C6 | FAIL — parity not demonstrable; mock side fully green and methodology ready |

## 6. WS5-C Gate Posture (Informational — promotion is a separate Authority act)

| Gate | Evidence posture here |
| --- | --- |
| WS5-C1 io_schema carriage | DEMONSTRATED (schema reaches request payload + provider metadata; D-4 proves absence for schema-less) |
| WS5-C2 provider-facing instruction | DEMONSTRATED (instruction verbatim in wire prompt) |
| WS5-C3 parsing/CIET validation | DEMONSTRATED-NEGATIVE (both failure modes explicit and attributable) |
| WS5-C4 two persona schemas | NOT YET TESTED live (E2E-C2 skipped under bounded population) |
| WS5-C5 common result contract | PARTIAL (mock envelope + failure-path provenance family) |
| WS5-C6 live LLM execution | PARTIAL (live invocation evidenced; structured materialisation NOT achieved live) |
| WS5-C7 WS-3 binding + CLI | NOT YET TESTED live |
| WS5-C8 governance/provenance/replay | DEMONSTRATED for refusal/failure/timeout paths |
| WS5-C9 negative paths | DEMONSTRATED (parse, validation, refusal, failure, timeout, prose-bias) |
| WS5-C10 regression/preservation | Deterministic suite green separately; certified surface ledgered (W5C-1) |
| WS5-C11 documentation | To follow at phase assessment |

## 7. Recording

- Full redacted execution log: `WS5C-LIVE-RUNNER-01.log`.
- Runner (evidence artefact, not a certified surface):
  `WS5C-LIVE-RUNNER-01.py`.
- Interim drift ledger row W5C-1 (`chorais/runtime/persona_executor.py`,
  digest `947431ac…`) remains the ONLY implementation drift; consolidated
  re-freeze request deferred until after Authority acceptance of this
  evidence.
- No endpoint values, credentials, or sensitive data appear in this evidence
  or the log (D-1 restriction; redaction filter applied to every line).
- No remote Git push was made. No commit was created. WS5-C evidence-gate
  promotion, any D-2 fence-tolerance determination, and any manifest
  re-freeze remain separate Authority acts.

## 8. Executor Recommendation (non-authoritative)

The live evidence supports a bounded, explicit Authority decision on D-2:
fence-tolerant extraction (bounded `strip_fences`) would address failure mode
1 only; failure mode 2 (schema-wrapper mirroring) requires either a
provider-native structured-output mechanism (e.g. Ollama `format: schema` on
`/api/chat`) or a revised provider-facing instruction contract — both of which
are outside the current certified-surface exception and require separate
Authority direction. Until then, the strict contract correctly rejects all
observed live responses, and no structured persona result can be materialised
live under the ratified authoring and instruction set.

— End of WS5C-LIVE-EXECUTION-EVIDENCE-01.md
