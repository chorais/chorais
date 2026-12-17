# WS5-C Implementation Readiness Package (IR-D1..IR-D6)

**Disposition**: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01 (§15)
**Prerequisite**: C-D1..C-D12 ACCEPTED; WS5-C0 ARCHITECTURAL ASSESSMENT ACCEPTED
**Executor**: Zed. **Authority**: figurativelycthulhu. **Date**: 2026-12-16.
**Repository HEAD**: `9e6bdbb7b0cbec97bed4e4d5ea0428bdc04317ef` + uncommitted WS5-B acceptance/recording work (no code change this session).
**Authority boundary observed**: read-only architecture verification and non-invoking environment checks only. `persona_executor.py` NOT modified. No live invocation performed. No frozen-contract, CIET, grammar, opaque_text or XM8-manifest change.

## IR-D1: Exact Surface Schedule

### Current digests (recorded 2026-12-16, verified this session)

| File | SHA-256 (full) | XM8-pinned | Frozen scope | Proposed change |
|---|---|---|---|---|
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | YES (AND protected) | `chorais.runtime` frozen module | **PRIMARY**: io_schema extraction + request carriage + provider-facing instruction |
| `chorais/runtime/stage_executor.py` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` | YES (WS5-B re-pin) | `chorais.runtime` frozen module | NONE — bridge already consummates parse→validate→materialise |
| `chorais/runtime/runtime_loop.py` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | YES (WS5-B re-pin) | `chorais.runtime` frozen module | NONE |
| `chorais/providers/models.py` | `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` | YES | — | NONE — `ProviderRequest` shape unchanged |
| `chorais/providers/ollama_llm.py` | `1df562e5b07bfc2df42a344cdb5aee1f974d0657f0428b972a19e77eb0af1bff` | no | — | NONE under adopted design (prompt-side instruction; wire payload shape unchanged) |
| `chorais/providers/ollama_runtime_transport.py` | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | no | — | NONE (no new transport implementation; D-1 restriction) |
| `chorais/runtime/ollama_workspace_bridge.py` | `7c4a2bb2a11d9256b8b9ad62cb9e9f115249835b741e6713f66b160385768c44` | **no** (not in manifest) | `chorais.runtime` frozen-module scope | NONE under adopted design |
| `chorais/cli/provider_transport.py` | `263f96136d2bbd94f9245a21149096b59b9646166139c5957be72cab58ed596b` | no | — | NONE (endpoint activation route unchanged) |

### D-4 mandated definition/call-chain verification (performed, read-only)

- `_normalize_request` (`persona_executor.py:1139-1180`): signature `(persona_ir, input_data, memory_entries, context) -> dict`; called once at `:161` (`request_payload = self._normalize_request(...)`). Builds `{persona, input, memory, provider_config, context}`. Persona identity fields come from `persona_ir`; the combined field map is available via `_persona_fields(persona_ir)` (`:1347` — union of `persona_ir.cognition` and `persona_ir.config` for PersonaIR; `.fields` for PersonaEffectiveIR). **io_schema is a config field and is therefore already reachable here with zero upstream change.**
- `_to_provider_request` (`persona_executor.py:994-1043`): signature `(provider_name, model_name, request_payload) -> ProviderRequest`; called once at `:453` with `request_payload` from `:161`. Builds prompt = `_request_prompt(input)` + `_inject_memory_into_prompt`; constructs `ProviderRequest(provider_name, model_name, signal=ProviderSignal(text, metadata, ...), parameters={temperature, max_tokens}, metadata=metadata)` where `metadata` today = `{persona, memory, context, input}`.
- Governance admission (`:383-400`, X9.E002) occurs BEFORE request construction on the existing path and is untouched by the proposed design.

### Proposed modification (single-file, additive)

Within `persona_executor.py` only:

1. In the persona dispatch path, extract `io_schema` from `_persona_fields(persona_ir)`; convert the ValueIR tree to the plain-Mapping form already consumed by `_ws5a_prepare_io_schema` (`stage_executor.py:1007`) so bridge normalisation semantics are byte-identical (string-token ⇒ required:true; map-rule carries authored `required`; undeclared keys preserved verbatim).
2. `_normalize_request`: include the converted schema in the request payload (additive key).
3. `_to_provider_request`: (a) append a provider-facing output-format instruction derived from the schema to the prompt construction (prompt remains a string — the Ollama wire payload shape `{"model", "prompt", "stream", "options"}` is UNCHANGED); (b) carry the schema in `metadata["io_schema"]` for provenance.
4. No change to `parameters` (temperature/max_tokens only), admission, response parsing, CIET validation, materialisation, WS-3 binding or CLI.

### Authorising instrument required

`AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01` — must name `chorais/runtime/persona_executor.py` (current pin `f0588c91…`) as the sole modified certified surface, authorise the live gate (§8 checklist) and set the executable acceptance requirements. XM8 drift for the pin requires a separate preservation act (disposition §12).

### Required regression tests (targeted battery)

Cognition request construction; provider schema carriage; response parsing; CIET validation; persona materialisation (opaque_text parity preserved); WS-3 binding; governance refusal; WS5-A/B compatibility; existing `test_persona_executor.py` population.

## IR-D2: Request-Carriage Contract

Verified end-to-end mapping (no new construct at any layer):

| Layer | Mechanism | Status |
|---|---|---|
| Authored declaration | `io_schema { outputs { fields { name: "type" } } }` — `ioSchemaField` in `personaConfigField` closed alternation (`chord/grammar/Chord.g4:206`); `io_schema` in the accepted config-field clusters (`chord/ir/validator.py:194/:217`) | EXISTS |
| PersonaIR carriage | `PersonaIR.config` carried verbatim (deep-copied ValueIR trees) to the runtime dispatch boundary by the effective-builder P2 carriage map (`chord/ir/effective_builder.py:3410`) | EXISTS |
| Runtime access | `_persona_fields(persona_ir)` (`persona_executor.py:1347`) returns cognition ∪ config — io_schema reachable inside PersonaExecutor | EXISTS |
| Cognition request | `_normalize_request` payload — proposed additive schema key (internal payload dict; executor-internal keys never enter the delegated contract, per the existing M.5.4.F comment) | PROPOSED |
| Provider-facing instruction | Prompt-side output-format instruction appended during `_to_provider_request` prompt construction — the delegated `ProviderRequest` contract is structurally UNCHANGED (prompt is a string; `parameters` unchanged; `metadata` is an open `Mapping[str, Any]` wrapped `MappingProxyType`) | PROPOSED |
| Provenance carriage | `metadata["io_schema"]` rides `ProviderSignal.metadata`/`ProviderRequest.metadata` (additive key in an already-open mapping that today carries `{persona, memory, context, input}`) | PROPOSED |
| Response parsing | Existing `parse_leading_json` (`structured_consumption.py:102`) — STRICT, retained per D-3 | EXISTS |
| Schema validation | Existing CIET `IOValidator().validate_persona_output` via `_ws5a_materialise_persona_result` (`stage_executor.py:1112`) | EXISTS |
| Publication | Existing `structured` envelope + WS-3 binding + declared outputs (PP16-F09 precedent) | EXISTS |

**Frozen-contract analysis**: no `ProviderRequest`/`ProviderSignal` field or type change; no `parameters` change; no frozen_error_codes, frozen_envelope_fields or frozen_metadata_fields change (those govern tool envelopes, verified against `chorais/runtime/api_freeze_manifest.json`). **Condition**: at implementation, contract tests that assert exact persona request-metadata key sets must be identified and additively updated — flagged as an implementation-time verification, not a contract change.

**Enforcement honesty (D-4 safeguard retained)**: the prompt-side instruction is a materialisation-fidelity aid. The schema is ENFORCED post-hoc by CIET validation at the bridge; a provider response that ignores the instruction fails loudly (`persona_output_parse_failed`/`persona_output_schema_failed`). No schema declaration is represented as enforced merely by carriage.

## IR-D3: CIET Boundary

| Entry point | Location | Modification required |
|---|---|---|
| Strict JSON parser | `parse_leading_json`, `chorais/runtime/structured_consumption.py:102` (chorais-side, observational posture per C-2) | NO (strict parsing RETAINED per D-3) |
| Validator | `IOValidator.validate_persona_output`, `cognition/io/validator.py` (CIET-owned) | NO — consumed as-is |
| Wiring locus | `_ws5a_materialise_persona_result`, `stage_executor.py:1112` (chorais-side) | NO |
| Engine-side IOValidator wiring | RC-WS5A-P-3 | UNCHANGED — CIET domain, out of WS5-C surfaces |

**Confirmed: no CIET-owned modification is required.** No second validator or materialisation engine.

## IR-D4: LIVE-G0 Pre-Invocation Authorisation (no model invocation performed)

| # | Item | Status | Note |
|---|---|---|---|
| 1 | Live-provider Authority determination recorded | PASS | Disposition D-2 CONDITIONALLY APPROVED, recorded verbatim in programme history |
| 2 | DP-7 permits proposed execution | PASS | Remote Ollama `gemma4:12b` ONLY posture stands |
| 3 | `CHORAIS_OLLAMA_ENDPOINT` explicitly configured | **FAIL (current shell)** | Env var ABSENT in the execution environment; no project `.env`. Historical precedent route documented in ALPHA-DEMO evidence (endpoint value deliberately NOT reproduced here per D-1 restriction) |
| 4 | Endpoint reachable through authorised transport | UNKNOWN | Cannot verify until item 3 is satisfied; non-model probe (GET `/api/tags`) is the planned check — NO model invocation |
| 5 | Selected model exactly `gemma4:12b` | DEFERRED | Model travels via `tool_id`; fixture-level verification at the live gate |
| 6 | No fallback provider/model | PASS (by design) | `discover_provider("ollama")` declares NO supported_models/tools — binding machinery cannot substitute; loud transport failure on unknown models (FAT-1/FAT-2) |
| 7 | Live transport enabled only for authorised test | PASS (by design) | Opt-in activation (`build_ollama_provider_backend`/`register_ollama_production_provider`); default hub untouched; `Activation Default OFF` preserved |
| 8 | Existing provider admission succeeds | DEFERRED | X9.E002 gate exercised per-test; mock precedent PASS |
| 9 | No unauthorised credentials | PASS | Ollama route requires none |
| 10 | Test inputs contain no sensitive data | PASS (planned) | Synthetic fixtures only |
| 11 | Logging/redaction rules | DEFERRED | Per existing provenance conventions at test-plan finalisation |
| 12 | Timeout/cancellation limits defined | DEFERRED | Existing transport timeout parameter + WS5-B timeout semantics |
| 13 | Request-count/resource limits recorded | DEFERRED | At live-gate test plan |
| 14 | Failure/retry behaviour defined | DEFERRED | Loud failure, no fabrication (FAT-1); no silent retry |
| 15 | No silent mock fallback | PASS (by design) | Fail-closed transport; endpoint absence = loud failure |
| 16 | HEAD + configuration digests recorded | PASS | HEAD `9e6bdbb7b0cb…`; surface digests at IR-D1 |
| 17 | No standing pause prohibits invocation | PASS | Thirteen pauses in force; none prohibits a properly authorised live gate |

**Outcome**: LIVE-G0 is NOT yet satisfiable for invocation (item 3 FAIL, item 4 UNKNOWN) — which is consistent with the disposition: live invocation is NOT yet authorised. The readiness package records the checklist state; items 3–4 require explicit `CHORAIS_OLLAMA_ENDPOINT` configuration (and, if desired now, a non-model reachability probe) before or at the live gate.

### IR-D4 Addendum — Environment verification WITHOUT model invocation (2026-12-16, Authority-permitted)

The Authority directed the Executor to use the same network address as the existing `OLLAMA_ENDPOINT` environment entry. Verification performed:

- **Endpoint derivation**: the ambient `OLLAMA_ENDPOINT` value carries a `/api/generate` path suffix; the Chorais transport requires a BASE URL (it appends `/api/generate` itself, `ollama_runtime_transport.py:103`). The equivalent Chorais base address is therefore the ambient address with the path suffix stripped. The address VALUE is withheld from this evidence per the D-1 restriction (no endpoint value embedded in source or evidence).
- **Item 3 → PASS (pre-invocation posture)**: the base address is explicitly identified as the `CHORAIS_OLLAMA_ENDPOINT` value to be configured at the live gate; it matches the DP-7 remote-Ollama precedent route. It is NOT yet set as an environment variable — configuration at the live gate remains an explicit step.
- **Item 4 → PASS**: non-model reachability probe executed (GET `/api/tags`, NO model invocation): the endpoint responded successfully through standard HTTP.
- **Item 5 → PARTIAL PASS**: the probe's model listing includes the authorised `gemma4:12b`. Actual selection verification (model travels via `tool_id`; no substitution) remains a live-gate requirement. The endpoint also hosts numerous OTHER models — the "no additional model is authorised" restriction (D-1) remains binding; the presence of alternatives does not widen authority.
- **D-1 AMENDMENT (2026-12-16, superseding note)**: the Authority issued `AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01` — the D-1 restriction "No additional model is authorised" is AMENDED to "Additional models that are available may be used, but the minimum set is the existing model set." Executor interpretation recorded: `gemma4:12b` remains the MANDATORY minimum for all LIVE-01..15 gates and WS5-C6; other endpoint-hosted models MAY be used as explicitly identified supplementary targets (never substitutes in mandatory gates); provider/endpoint/transport restrictions unchanged. The amendment does NOT authorise implementation or invocation.
- **Posture**: LIVE-G0 now stands at 14 PASS/PARTIAL + 4 DEFERRED items, all DEFERRED items being live-gate execution parameters (redaction, limits, timeout, admission, model selection). Invocation remains BLOCKED pending the certified-surface + live-execution act (D-13) — the readiness package does not authorise invocation.

## IR-D5: Test and Fixture Plan (mapping)

**Fixtures (proposed, accepted syntax only, in `tests/fixtures/persona/`)**:

- `ws5c_structured_research.chord` — persona with io_schema `outputs.fields { topic: "string", findings: "string" }` (SC-01/SC-03).
- `ws5c_structured_review.chord` — second persona, different schema `outputs.fields { verdict: "string", confidence: "number", caveats: "string" }` with an optional-field rule (SC-02/SC-03/SC-04).
- `ws5c_schemaless.chord` — no io_schema; `opaque_text` parity (D-4/PM-18).
- Negative variants — malformed response, missing field, wrong type, unknown participant, governance refusal (C-D9/§10).
- Live variants — same personas with provider `ollama` activation (LIVE population; separately identified).
- Downstream consumption — field-level `${joins.J.participants.<name>.<field>}` reference through WS3-B (PP16-F09 form).

**Route map**:

| Population | Route | Evidence location |
|---|---|---|
| WS5-C1 (io_schema → IR → runtime carriage) | Unit tests on extraction/normalisation + existing lowering | `tests/unit/test_ws5c_*.py`; this results directory |
| WS5-C2 (provider request capture) | Mock-transport capture asserting prompt instruction + metadata carriage | `tests/unit/test_ws5c_*.py` |
| WS5-C3 (parsing/CIET validation) | Deterministic mock responses: conformant, malformed, fenced (must FAIL strictly), wrong type | `tests/unit/test_ws5c_*.py` |
| WS5-C4 (two schemas) | The two structured fixtures through PersonaExecutor + bridge | `tests/unit/test_ws5c_*.py` |
| WS5-C5 (canonical result comparison) | Metadata/failure-semantics comparison across both personas | `tests/unit/test_ws5c_*.py` |
| WS5-C6 (LIVE invocation) | `chord run` / `chorais run` with `CHORAIS_OLLAMA_ENDPOINT` activation; LIVE-G0 complete first | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` live evidence file |
| WS5-C7 (WS-3 binding + CLI) | Downstream-consumption fixture; declared-output equivalence `chord run` ≡ `chorais run` | `tests/unit/test_ws5c_*.py` |
| WS5-C8 (governance/provenance/replay) | Refusal fixture (X9.E002 before execution); provenance schema identifier; replay-identical rerun | `tests/unit/test_ws5c_*.py` |
| WS5-C9 (negative paths) | Malformed/refused/failed populations; no false successful materialisation | `tests/unit/test_ws5c_*.py` |
| WS5-C10 (regression/XM8) | Chord sanity, WS5-A/B compatibility, XM8 lockdown at integration; full unit suite ONCE at closure | Standard locations |
| WS5-C11 (documentation/concerns) | Additive documentation matrix notes; residual reconciliation | docs matrices; register |
| SC-01..SC-10 | Covered by C3/C4/C7 populations (schema identity in provenance for SC-08) | `tests/unit/test_ws5c_*.py` |
| LIVE-01..LIVE-15 | Live gate population per disposition §9 (separate evidence file; invocation evidence per §9 required-record list) | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` |
| E2E-C1..C6 | C1 live structured; C2 two-schema; C3 invalid; C4 refusal; C5 provider failure/timeout; C6 mock/live parity | Live + mock evidence files |

## IR-D6: Authority Decision Brief

1. **Exact certified-surface exception required**: `chorais/runtime/persona_executor.py` (XM8-pinned `f0588c91…`, protected) — functions `_normalize_request` (:1139), `_to_provider_request` (:994), and the io_schema extraction/ValueIR-conversion helper at the persona dispatch path (:161/:1347 chain). Single-file change; all other proposed-change columns in IR-D1 are NONE.
2. **Frozen-contract amendment**: NONE required. `ProviderRequest`/`ProviderSignal` shapes unchanged (`chorais/providers/models.py` pin `b98a6e37…` will NOT drift); `parameters` unchanged; schema rides prompt (string) + additive metadata key (open Mapping). Implementation-time condition: verify and additively update any test asserting exact persona request-metadata key sets. No frozen error code, envelope field or metadata field changes.
3. **Provider-governance limitations**: `CHORAIS_OLLAMA_ENDPOINT` is NOT configured in the current environment (LIVE-G0 items 3–4 FAIL/UNKNOWN) — explicit configuration is required before the live gate; a non-model reachability probe (GET `/api/tags`) is proposed as the verification act. Single model `gemma4:12b`; no fallback exists by design; transport unchanged (D-1: no new transport implementation).
4. **Proposed implementation sequence**: (i) Authority issues the certified-surface + live-execution act; (ii) interim drift ledger opened for `persona_executor.py`; (iii) carriage implemented (extraction → payload → prompt instruction + metadata); (iv) targeted unit battery WS5-C1..C5, C7..C9 on mock transport; (v) integration gate: chord sanity + XM8 lockdown + WS5-A/B compatibility; (vi) LIVE-G0 completion and live population WS5-C6/LIVE-01..15; (vii) full unit suite once at closure; (viii) consolidated re-freeze request (separate Authority).
5. **Remaining stop conditions**: unchanged per disposition §17 (no new grammar construct, no frozen-contract change, no CIET modification, no second mechanism, no silent fallback, no unexplained XM8 drift, standing pauses).
6. **Readiness outcome**: **READY WITH CONDITIONS.**

Conditions: (a) the certified-surface + live-execution act must be issued before `persona_executor.py` is touched; (b) `CHORAIS_OLLAMA_ENDPOINT` must be explicitly configured before the live gate; (c) the metadata-key-set contract-test verification is an explicit implementation step; (d) strict parsing and `opaque_text` remain untouched (D-3/D-4).

## Posture

Recording direction §18 executed: disposition recorded verbatim; WS5-C0 recorded ACCEPTED; session log and active-tranche updated additively; C-D1..C-D12 preserved; IR-D1..IR-D6 complete; live environment verified WITHOUT model invocation (endpoint unconfigured — blocked for invocation, consistent with the authority boundary). No behavioural implementation, no certified-surface change, no live invocation, no XM8 manifest change, no `.fugue/work/` population, WS-6 unopened, no remote push.
