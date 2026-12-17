# WS5C-IMPLEMENTATION-EVIDENCE-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream / Phase:** WS-5 / WS5-C — Persona Response Materialisation and Structured Cognition Output Fidelity
**Executor:** Zed
**Date:** 2026-12-16
**Classification:** Implementation evidence (mock transport battery + live-route resolution)
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01
**Parent instruments:** AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01; AUTHORITY-CHORAIS-MVP-ER-01-WS5C-IMPLEMENTATION-READINESS-ACCEPTANCE-01 (READY WITH CONDITIONS)

---

## 1. Baseline and scope

| Item | Value |
|---|---|
| Repository HEAD | `9e6bdbb7b0cbec97bed4e4d5ea0428bdc04317ef` ("WS5-B P1: Level-I persona carriage and dispatch (certified-surface exception)") |
| Working tree | 77 modified/added paths (WS5-B closure recording + WS5-C recording/evidence + WS5-C implementation). No commits made under this commission. |
| Sole certified surface | `chorais/runtime/persona_executor.py` |
| Starting digest (authorised) | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` |
| Resulting digest (implemented) | `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7` |
| Drift ledger | `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5C-SCHEMA-CARRIAGE-01.md`, row W5C-1 |
| Other pinned surfaces | `stage_executor.py` `64f047e6…`, `runtime_loop.py` `f6aabb15…`, `effective_builder.py` `67c8a4d7…` — all at the accepted WS5-B re-freeze digests; **zero drift** |

Permitted-surface discipline: no file other than `chorais/runtime/persona_executor.py` was modified. Grammar, parser, CIET validation, `providers/models.py`, frozen request contracts, opaque_text and strict parsing are unchanged.

## 2. Implemented surface (WS5-C1..C2 carriage)

Additive changes only, inside `PersonaExecutor`:

1. `_extract_io_schema(persona_ir)` — reads the authored `io_schema` from `_persona_fields` (cognition ∪ config), reduces ValueIR trees with the accepted `value_ir_to_python` codec (WS5-A normalisation semantics; no second conversion mechanism), and fails closed (`PersonaExecutionError`) on a non-mapping post-normalisation schema. Returns `None` for schema-less personas (PM-18 opaque-text parity).
2. `_io_schema_to_plain(value)` — static structural reducer preserving nesting.
3. `_normalize_request` — additive `"io_schema"` request-payload key: the plain mapping when authored, `None` when schema-less. No existing key is reordered or renamed.
4. `_to_provider_request` — for schema-bearing personas only: a deterministic prompt-side JSON output-format instruction (the schema JSON, `sort_keys=True`, embedded in a "respond with a single JSON object" instruction) and `metadata["io_schema"]` carriage on both the request and signal metadata. Schema-less personas produce a byte-identical prompt and carry **no** `io_schema` metadata key.

Governance admission is untouched and continues to precede request construction. `ProviderRequest`/`ProviderSignal` shapes, the Ollama wire payload construction, CIET IOValidator ownership, strict JSON parsing (D-3) and the opaque_text fallback (D-4) are unchanged.

## 3. Mock transport conformance battery

Module: `tests/unit/test_ws5c_schema_carriage.py` (13 tests, 35 assertions; 12 acceptance + 1 request-recording structure test). Evidence route: canonical `run_mirror` pipeline with the authorised `persona_executor` injection (WS5-A P5 D-5).

### 3.1 Gate matrix

| Gate | Determination | Evidence |
|---|---|---|
| WS5-C1 authored io_schema → IR → runtime carriage | PASS | `test_normalize_request_carries_authored_io_schema`; `test_schemaless_persona_has_no_instruction_and_no_metadata_key` |
| WS5-C2 provider-facing structured-output instruction | PASS | `test_provider_request_carries_instruction_and_metadata` (instruction + schema JSON in `signal.text`; `io_schema` in request and signal metadata) |
| WS5-C3 parsing + CIET validation, invalid responses fail explicitly | PASS | `test_fenced_response_fails_explicitly` (D-3: markdown-fenced JSON → `persona_output_parse_failed`, reason `invalid_json`); `test_missing_required_field_fails` (`constraint_violation`); `test_wrong_type_field_fails` (`schema_violation`); `test_malformed_json_fails` (`invalid_json`) |
| WS5-C4 two independent persona schemas | PASS | `test_two_personas_keep_independent_schemas` (SC-01..SC-04: research vs review schemas, no leakage) |
| WS5-C5 canonical result contract | PASS | `test_structured_result_carries_common_metadata` (persona identity, provider attribution, schema identity, status) |
| WS5-C6 live LLM execution | **NOT YET TESTED** | Separate live evidence file (per opening disposition §7: no gate is promoted to PASS on proposed implementation) |
| WS5-C7 WS-3 binding + CLI output | PASS | `test_structured_output_publishes_through_declared_outputs` (declared composition output `result: "${stages.Invoke.structured.content.summary}"` resolves the typed value) |
| WS5-C8 governance, provenance, replay | PASS | `test_governance_refusal_prevents_provider_request` (X9.E002 refusal precedes any provider request; no successful materialisation); `test_prompt_and_metadata_are_deterministic_across_runs` (determinism/replay) |
| WS5-C9 negative-path conformance | PASS | WS5-C3 entries + schema-less parity (`test_schemaless_persona_…`), + missing-field/wrong-type/malformed taxonomy |

### 3.2 SC-01..SC-10 (persona-specific schema conformance)

| ID | Determination | Evidence |
|---|---|---|
| SC-01 research persona schema | PASS | research schema executes and validates (mock) |
| SC-02 review persona schema | PASS | review schema executes and validates (mock) |
| SC-03 different required fields | PASS | `summary`+`score` vs `verdict`+`approved` |
| SC-04 different optional fields | PASS | `tags` optional in research schema only |
| SC-05 type validation | PASS | wrong-type → `schema_violation` |
| SC-06 missing-field failure | PASS | missing required → `constraint_violation` |
| SC-07 additional-field policy | PASS | extra fields preserved (`"extra": "kept"`), not rejected |
| SC-08 schema identity/version attribution | PASS | result metadata carries schema identity where declared (PM-12 qualification persists: no authored schema-id syntax exists) |
| SC-09 WS-3 typed binding | PASS | `${stages.Invoke.structured.content.summary}` typed resolution |
| SC-10 CLI JSON output integrity | PASS | canonical JSON round-trip preserves typed values |

### 3.3 Regression and preservation (mock battery gate)

| Check | Result |
|---|---|
| Targeted regression (WS5-A/B/C persona suites) | 154 passed, 0 failed |
| Chord sanity | 155/155 PASS |
| XM8 lockdown | 3 passed, 404 subtests, 0 unexpected failures; exactly 1 recorded subfailure = ledger row W5C-1 (`persona_executor.py` authorised carriage drift) |
| Unexplained drift | Zero |

## 4. Live-evidence route resolution (structural findings)

The live evidence route was investigated against the canonical execution surfaces. Findings (recorded for the Authority):

### 4.1 Literal `chord run` CLI persona path is Mock-only by accepted design (qualification)

`chord/bootstrap/run_chord.py::_build_persona_executor` registers a deterministic `MockProviderAdapter` under every scena-declared provider name (SF-3(b): "real transport remains default OFF"). The `OllamaWorkspaceBridge` is wired only into the tool invoker, not the persona dispatch path. `run_chord.py` is NOT an authorised surface under this commission, so literal-CLI live personas are structurally unreachable without out-of-scope change. This confirms and extends the WS5-A-era finding; it is recorded as a qualification in the RC-WS5A-P-1 family (provider/model authorability + production transport wiring). No attempt was made to modify `run_chord.py`.

### 4.2 CLI Mode B is supplementary only

`chorais cognition run --provider ollama` performs live, persona-attributed delegation but (a) explicitly does not consult authored persona/io_schema (DR-S7-1 note at the delegation boundary) and (b) never traverses `_normalize_request`/`_to_provider_request`, so it cannot evidence schema carriage. It may be used as supplementary live-transport evidence only.

### 4.3 ADOPTED ROUTE — canonical mirror pipeline with the sanctioned production-transport seam

The accepted WS5-A/B evidence route (`run_mirror`) with:

- `PersonaExecutor(registry)` where `registry = ProviderRegistry` + `register_ollama_production_provider(registry, "ollama", <endpoint>, identity_version="1.0")` — the existing opt-in seam (`chorais/providers/ollama_runtime_transport.py:176`, conformance-checked `register_backend`, no new transport code);
- no mock registered under the persona provider name → silent mock fallback is impossible (LIVE-G0);
- in-process path verified end-to-end: `_invoke_provider` → X.9 admission → registry lookup → `_to_provider_request` (carriage) → `invoke_provider_backend` → HTTP POST `<endpoint>/api/generate`;
- a recording poster (evidence-side, additive) wraps the real `OllamaHTTPTransport` to capture the wire payload and raw response for LIVE-04/05 evidence; `_prepare_payload` forcing is idempotent, so wrapping is behaviour-neutral.

This is the sole permitted difference category on the canonical route (authorised `persona_executor` injection), extended by the sanctioned opt-in transport registration required for live testing.

### 4.4 Model resolution on the mirror route — NON-AUTHORABLE (recorded qualification; RC-WS5A-P-1)

The live runner must transmit `model: "gemma4:12b"`. Canonical model resolution (`PersonaExecutor._resolve_model`) was exhaustively audited on this route; every tier terminates at the literal `"default"`:

| Tier | Mechanism | Live-route outcome |
|---|---|---|
| 1. Context override | `_context_override(context, "model")` reads the `_WS5APersonaDispatchContext` wrapper's own `metadata` (stage-config `model_id` only); the wrapper **shadows** the inner `PersonaRuntimeContext` metadata, so the harness `persona_context_override` seam cannot reach it | None (stage config carries no `model_id`) |
| 2. Expansion config | `_expansion_string` reads the same wrapper `metadata["expansions"]` | None (no expansions carriage on the dispatch metadata) |
| 3. Authored persona fields | `_extract_named_string(fields, "model")` over `PersonaIR.cognition ∪ config` | None — grammar probe (below) verifies the persona-config and stage-body grammars reject every model authoring form |
| 4. Literal | returns `"default"` | Wire payload `model: "default"` → Ollama 404 |

**Grammar probe** (read-only, `chord_to_scena` over candidate sources; probe artefact deleted after evidence capture):

- persona config `model: "gemma4:12b"` → `chord.parse_error` mismatched input `expected '[', '}'`
- persona config `fields { key: "model" value: "gemma4:12b" }` → `chord.parse_error` (same)
- persona config `model { value: "gemma4:12b" }` → `chord.parse_error` (same)
- persona stage body `model_id: "gemma4:12b"` → `chord.parse_error` (same)
- accepted config keys are the fixed keyword vocabulary only (e.g. `io_schema`) — consistent with the pinned effective-builder contract at `chord/ir/effective_builder.py:3403-3423`: "The runtime bridge consumes only accepted top-level keys (provider/model/temperature are not authorable)".

Stage-side `model_id` reaches dispatch metadata only through assembly lowering of prompt stages (`chord/bootstrap/assembly_lowering.py:208-212`); no assembly form lowers a persona stage with `model_id`. The Ollama registration seam (`register_ollama_production_provider`) accepts no default-model parameter, and `OllamaLLMProviderBackend.invoke` transmits `request.model_name or "llama3.2"` verbatim.

**Resolution adopted (evidence-side bridge; CR-07/M.5.3 ratified pattern).** The live runner's recording executor subclass overrides `_resolve_model` to substitute the authorised model **only when the canonical resolution yields the literal `"default"`** (i.e. nothing was authorable/resolvable). This is the minimum-evidence bridge consistent with the ratified real-provider evidence-script pattern (`ollama_runtime_transport.py` module history: "real responses achieved via evidence-script bridges; production transport wiring not performed" → CR-07). Qualifications recorded:

- No change to `persona_executor.py`, `stage_executor.py`, `run_chord.py`, grammar or any frozen contract. The override lives entirely in the evidence runner.
- The substitution is explicit, asserted, and logged: every captured wire payload is asserted `payload["model"] == "gemma4:12b"` (LIVE-G0 model-selection item) and the Ollama response `model` echo is recorded (LIVE-02).
- Persona provenance recorded by the canonical dispatch carries `model: None` (the stage-side view). The divergence between canonical provenance (`model: null`) and the actual transmitted model (harness-injected `gemma4:12b`) is an explicit recorded limitation of this evidence route, attributable to the existing non-authorability of provider/model in Chord (RC-WS5A-P-1 family). It does not claim authored model selection.

Without this bridge, live conformance is structurally unreachable through every authorised route (mock-only CLI by design; Mode B without carriage; canonical mirror resolving `"default"`).

## 5. Determinations requested / status

| Item | Status |
|---|---|
| WS5-C1..C5, C7..C9, SC-01..SC-10 (mock transport) | PASS, evidence §3 |
| WS5-C6, LIVE-01..15, E2E-C1..C6 (live transport) | IN PROGRESS — separate runner `WS5C-LIVE-RUNNER-01.py` and evidence file; LIVE-G0 checklist mandatory before invocation |
| Certified-surface drift | Ledgered (W5C-1); consolidated re-freeze request deferred to separate Authority act |
| RC-WS5A-P-1 | Unchanged OPEN; extended by the §4 qualifications |
| Literal-CLI live personas | Recorded qualification (§4.1) — no correction authorised |

---

*End of WS5C-IMPLEMENTATION-EVIDENCE-01.*
