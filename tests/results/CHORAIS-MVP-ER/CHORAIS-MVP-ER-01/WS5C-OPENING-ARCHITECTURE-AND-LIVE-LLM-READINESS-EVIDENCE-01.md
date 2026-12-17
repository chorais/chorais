# WS5-C Opening Assessment: Architecture Audit and Live-LLM Readiness Evidence

**Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-AND-LIVE-LLM-READINESS-01
**Prerequisite**: WS5-B ACCEPTED AND CLOSED WITH CARRIED CONCERNS (`AUTHORITY-CHORAIS-MVP-ER-01-WS5B-FINAL-CLOSURE-CONFIRMATION-01`, 2026-12-16)
**Executor**: Zed. **Authority**: figurativelycthulhu. **Date**: 2026-12-16.
**Repository HEAD**: `9e6bdbb7` + uncommitted WS5-B acceptance/recording work (no code change this session).
**Classification**: OPEN FOR ASSESSMENT ONLY. No behavioural implementation, no certified-surface change, no provider-transport or cognition-contract change performed or authorised by this evidence.
**XM8 manifest**: `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership **398** — verified unchanged this session (recomputed byte digest MATCH).

## Opening Boundary Verification (§2)

| # | Requirement | Evidence | Result |
|---|---|---|---|
| 1 | WS5-B closure confirmed | `AUTHORITY-CHORAIS-MVP-ER-01-WS5B-FINAL-CLOSURE-CONFIRMATION-01` recorded verbatim in programme history; session-log closure milestone appended; WS5-B implementation authority CEASED (§11/D-9) | PASS |
| 2 | Provider contracts current | Registry-hub adapter resolution; `PersonaExecutor._resolve_provider` tier model audited below | VERIFIED |
| 3 | Materialisation behaviour current | WS5-A bridge in `stage_executor.py` (`_ws5a_prepare_io_schema` :1007, `_ws5a_materialise_persona_result` :1112) audited below | VERIFIED |
| 4 | CIET validation ownership | `cognition/io/validator.py` CIET-owned; wired only at the WS5-A bridge; engine-side wiring remains RC-WS5A-P-3 | VERIFIED |
| 5 | Standing pauses applicable | All thirteen in force; DP-7 live-provider posture binding (remote Ollama `gemma4:12b` ONLY) | VERIFIED |
| 6 | Certified and frozen surfaces | XM8 pinned: `persona_executor.py` `f0588c91…` (BOTH pinned AND protected); `api_freeze_manifest.json` frozen modules/symbols/error-codes/envelope/metadata fields inventoried below | VERIFIED |
| 7 | Authorised live-provider configurations | Remote Ollama `gemma4:12b` via `CHORAIS_OLLAMA_ENDPOINT` only (DP-7); Claude env-keyed, not required for MVP conformance | VERIFIED |
| 8 | No transport/cognition change | Read-only session; zero file modifications to runtime, cognition, grammar or provider surfaces | PASS |

## C-D1: Opening Architecture and Provider Inventory

### Surfaces inspected (§3 mandatory audit)

| Surface | Location | Role |
|---|---|---|
| PersonaExecutor | `chorais/runtime/persona_executor.py` (XM8-pinned `f0588c91…`) | Canonical persona execution: admission, provider resolution, request construction, dispatch |
| Cognition request construction | `_normalize_request` (`:1139-1180`) | Builds `{persona, input, memory, provider_config, context}` — **NO io_schema field** |
| Provider request construction | `_to_provider_request` (`:994-1043`) | Builds `ProviderRequest`; prompt = `_request_prompt(input)` + memory injection; parameters `{temperature, max_tokens}` — **NO output-format instruction** |
| Provider admission | `:383-400` | Admission gate FIRST (X9.E002), before provider execution |
| Provider resolution | `_resolve_provider` (`:1197+`) | Tier-1 context-metadata override → tier-2 expansion config → tier-3 authored fields; loud failure if absent |
| Adapter resolution | Registry hub | Only adapter-resolution point; zero provider literals in executor |
| WS5-A materialisation bridge | `stage_executor.py` `_ws5a_prepare_io_schema` (:1007), `_ws5a_materialise_persona_result` (:1112) | Normalises authored `config.io_schema` into IOValidator rules; `parse_leading_json` → CIET `IOValidator().validate_persona_output` → `structured` envelope |
| Parse primitives | `chorais/runtime/structured_consumption.py` | `strip_fences` (:88), `parse_leading_json` (:102), `classify_output` (:146) — deterministic, observational posture (C-2 ruling) |
| IOValidator | `cognition/io/validator.py` | CIET-owned; wired ONLY at the WS5-A bridge; engine execution does not call it (RC-WS5A-P-3) |
| Engine-side prompt projection | `cognition/prompt_builder/persona.py:206+`, `cognition/provider/render.py:24-26` | Advisory "IO CONTRACT" projection from `config["io_schema"]` on the delegated cognition-engine path only (C-2 advisory framing) — NOT the canonical PersonaExecutor path |
| Live transport | `chorais/providers/ollama_runtime_transport`, `chorais/runtime/ollama_workspace_bridge.py` | Requires `CHORAIS_OLLAMA_ENDPOINT` when a scena declares provider `ollama`; loud failure, no silent substitution (FAT-2) |
| Mock/injectable providers | `chorais/execution/mock_engine.py` (MockProviderBackend/MockRegistry/MockExecutionEngine), `chorais/providers/mock_provider.py`; injection precedent `tests/unit/test_persona_executor.py` via `coerce_runtime_registry_hub` | Deterministic test providers |
| Frozen contracts | `chorais/runtime/api_freeze_manifest.json` | frozen_modules/symbols/error_codes/envelope_fields/metadata_fields — inventory below |
| XM8 protection | `tests/fixtures/mvp/lockdown_manifest.json` | `persona_executor.py` `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` — pinned; protected surfaces `parallel_coordinator.py`, `run_chord.py`, `context_builder.py` |

### Provider inventory

- **Authorised live route**: remote Ollama, model `gemma4:12b` ONLY (DP-7 posture). Precedent evidence: `tests/unit/test_alpha_demo_02_ollama_activation.py` (MODEL :45), `tests/test_hitl_3_batch_n_n6_handoff_contract.py` (LIVE_MODEL :86), `tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py` ("ollama / gemma4:12b ONLY, standing pause" annotation).
- **Claude**: env-keyed (`cognition/provider/claude.py:25` — `ANTHROPIC_API_KEY`/`ANTHROPIC_ENDPOINT`); not required for MVP conformance; any use is a separate provider-governance decision.
- **Mock**: fully injectable; WS5-A/B precedent established.

## C-D2: Cognition Request and io_schema Carriage Assessment

**Finding (verified):** authored `io_schema` is a legitimate Chord authoring surface — `ioSchemaField` is in the `personaConfigField` closed alternation (`chord/grammar/Chord.g4:70, :206, :224`). This corrects the WS5-A pre-implementation audit §A.3 statement that io_schema was not authorable; the correction is recorded as an audit supersession, not a language change.

**Carriage gap (verified):** on the canonical PersonaExecutor path:

1. `_normalize_request` (`:1139-1180`) does **not** carry io_schema — the authored declaration does not reach the request payload.
2. `_to_provider_request` (`:994-1043`) does **not** emit any provider-facing output-format instruction — the model receives only prompt + memory + `{temperature, max_tokens}`.
3. The WS5-A bridge in `stage_executor.py` DOES consume authored `config.io_schema` for **validation** (`_ws5a_prepare_io_schema`), so a schema declaration is enforced post-hoc at materialisation — but never communicated to the provider.

**Proposed carriage contract (for WS5-C0 ratification; NOT implemented):**

| Layer | Contract |
|---|---|
| Authored schema declaration | `io_schema` in persona config (already accepted; grammar-validated) |
| Runtime schema representation | `_ws5a_prepare_io_schema` normalisation (existing, reuse) |
| Provider-facing instruction | Extension inside `PersonaExecutor` dispatch metadata — tier-1 context-metadata surface (chorais-side; CIET domain preserved) |
| Returned response | Raw provider text |
| Parsed result | Existing `parse_leading_json` (C-2 observational posture preserved unless Authority selects fence extraction, §8) |
| Schema validation | Existing CIET `IOValidator` via the WS5-A bridge (no second validator) |
| Canonical persona output | Existing `structured` envelope (`runtime.stage.persona_output_parse_failed` / `persona_output_schema_failed` loud failures preserved) |

**Mandatory safeguard retained (§7):** a schema declaration SHALL NOT be represented as enforced merely because it exists in PersonaIR — enforcement is demonstrated by the materialisation-path IOValidator validation evidence (F09-04/F09-05 precedent).

**Proposed implementation surface:** `persona_executor.py` is XM8-pinned `f0588c91…` AND protected — any carriage change requires a **separate certified-surface determination** and XM8 preservation act. This is the principal C-D10/C-D12 decision input.

## C-D3: Existing Materialisation and Validator Contract

Verified current behaviour (WS5-A P2 bridge, unchanged through WS5-B closure):

- `parse_leading_json` (`structured_consumption.py:102`) requires the output to **begin** with parseable JSON → a Markdown-fenced response **fails loudly today** (`runtime.stage.persona_output_parse_failed`). `strip_fences` (:88) exists but is observational-only (C-2 ruling); it is the candidate primitive for the §8 fence-extraction option.
- `_ws5a_materialise_persona_result` (:1112): parse → CIET `IOValidator().validate_persona_output` → `structured` envelope. Failure classification by exception type: `MultiplicityViolation` → multiplicity_violation; `IOConstraintViolation` → constraint_violation; `SchemaViolation` → schema_violation.
- PM-18: no authored io_schema → `opaque_text` byte-identical fallback (:870-880, `provenance["materialisation"] = "opaque_text"`).
- `_lookup_path` literal-None qualification: preserved (closure confirmation §4/§8); no absence-semantics change authorised.
- IOValidator is wired ONLY at the bridge; engine execution still does not call it — RC-WS5A-P-3 engine-side wiring remains CIET-owned and OUT of WS5-C surfaces (S1 crossing freeze preserved).

**Conclusion:** validation and materialisation machinery for WS5-C already exists chorais-side; the missing piece is purely provider-facing carriage (C-D2) and live-execution evidence. No second materialisation engine is required.

## C-D4: Live Provider Governance and Test Environment Plan

**Proposed authorised environment (for Authority acceptance — live testing SHALL NOT proceed without it):**

| Item | Proposal |
|---|---|
| Provider | Ollama (existing transport modules only) |
| Model | `gemma4:12b` ONLY (DP-7 posture; never widened on technical availability) |
| Endpoint | Remote; configured via `CHORAIS_OLLAMA_ENDPOINT`; loud failure when absent (FAT-2) |
| Credentials | None required for the Ollama route; no secret material in fixtures |
| Network/data permissions | Remote endpoint only; test inputs contain no sensitive data; provenance redaction per existing evidence conventions |
| Resource/cost limits | Single-model, bounded prompt/response sizes; live tests separately identified from deterministic unit tests (§14) |
| Timeout/cancellation | Attributable provider failure + WS5-B timeout/late-result semantics (E2E-B5 precedent) |
| Logging/provenance redaction | Existing provenance contract; provider invocation + response evidence captured per §4 mandatory-evidence rule, subject to redaction |
| Isolation | Live tests gated behind explicit environment activation; not part of default unit battery |

**Existing restriction restated:** standing DP-7 live-provider restriction remains binding. Claude remains env-keyed and out of MVP scope.

## C-D5: Structured Persona Result Contract Proposal

Reuse the existing accepted structures (no new frozen envelope without separate Authority decision, §6):

- **Persona identity**: existing authored persona identity/version preservation (PP-02 precedent).
- **Execution status**: existing terminal-status vocabulary (completed / failed / refused / abandoned).
- **Provider attribution**: existing per-participant provider resolution evidence (PP-03 precedent).
- **Schema identity**: io_schema declaration identifier, recorded in provenance when validation occurred.
- **Validation outcome**: parse + schema-failure classifications as at C-D3.
- **Persona-specific content**: existing `structured` envelope carrying validated typed fields.
- **WS-3 binding**: existing WS3-B participant-result recording and dotted consumption (PP16-F09 precedent — `${joins.J.participants.Ana.output}`).

**Proposal:** the persona result contract is ALREADY substantially realised by the WS5-A bridge + WS5-B join consumption; WS5-C conformance consists of demonstrating it under live provider execution, not redesigning it.

## C-D6: Markdown-Fenced JSON and Schema-Less Response Options

**Fenced JSON (§8 — Authority-reserved decision):**

| Option | Behaviour | Assessment |
|---|---|---|
| 1. Strict JSON-only | Current: `parse_leading_json` fails loudly on fenced responses | No code change; live failure rate depends on model compliance |
| 2. Bounded fence extraction | Use existing observational `strip_fences` as a pre-parse step | Smallest change; reuses an existing accepted primitive; requires Authority to lift the C-2 observational posture for this locus |
| 3. Provider-native structured-output mode | Ollama format option on the request | Requires transport/request-surface change; touches provider request construction |
| 4. Explicit rejection with diagnostics | Current loud failure retained; diagnostics enriched | No parsing change |

No automatic repair or permissive parsing is authorised by the opening commission; no option is implemented without WS5-C0 ratification. **Executor assessment**: Option 2 is the smallest change consistent with the §8 reservation, but the choice is Authority-reserved.

**Schema-less personas (§9):** the existing `opaque_text` fallback remains accepted. Assessment: retain schema-less text return; no default structured projection is authorised (an explicit structured-output mode, if proposed, weakens existing semantics and would need separate Authority treatment). Executor recommendation: NO change.

## C-D7: Persona-Specific Schema Test Plan (SC-01..SC-10)

| ID | Requirement | Mechanism |
|---|---|---|
| SC-01 | Research persona schema | Mock provider returning schema-conformant JSON; bridge validation |
| SC-02 | Review persona schema | Second persona, different declared schema |
| SC-03 | Different required fields | Each schema enforced independently per participant |
| SC-04 | Different optional fields | Optional-field tolerance recorded in provenance |
| SC-05 | Type validation | IOValidator type rules |
| SC-06 | Missing-field failure | `persona_output_schema_failed` attributable |
| SC-07 | Additional-field policy | IOValidator policy as configured (no silent widening) |
| SC-08 | Schema identity/version attribution | Provenance schema identifier |
| SC-09 | WS-3 typed binding | WS3-B participant-result consumption (PP16-F09 form) |
| SC-10 | CLI JSON output integrity | Declared-output equivalence `chord run` ≡ `chorais run` |

Actual schema fields SHALL be determined from accepted authoring and validation contracts at implementation time; the research/review personas are illustrative.

## C-D8: LIVE-01..LIVE-15 Acceptance Specification

As commissioned (§4). Binding constraints restated:

- LIVE-04 (actual cognition request transmitted) and LIVE-05 (actual model response received) SHALL NOT be satisfied by mocked provider responses; actual invocation/response evidence SHALL be captured subject to governance and redaction.
- LIVE-12..LIVE-14 negative paths (provider failure, timeout, invalid structured response) SHALL fail explicitly and remain attributable; refusal-before-provider-execution integrity (X9.E002) carries over.
- LIVE-15 (mock/live parity) compares the SAME accepted persona result contract under both provider classes.

## C-D9: E2E-C1..C6 Test Plan

As commissioned (§12). Executed through authored `.chord` fixtures using accepted syntax only, deterministic mocks for C2/C6, governed live route for C1. C3 (invalid response) and C5 (provider failure/timeout) are explicit-failure demonstrations; C4 (governance refusal) reuses the E2E-B4 refusal pattern with provider admission preceding execution.

## C-D10: Certified-Surface and XM8 Impact Assessment

| Surface | Status | WS5-C implementation impact |
|---|---|---|
| `persona_executor.py` | XM8-pinned `f0588c91…` AND protected | **Impacted**: io_schema carriage + provider-facing instruction live here → separate certified-surface determination + XM8 preservation act REQUIRED before implementation |
| `stage_executor.py` | WS5-B re-pinned `64f047e6…` | Bridge already consummates io_schema validation; no change currently foreseen; any change enters the same schedule |
| `runtime_loop.py` | WS5-B re-pinned `f6aabb15…` | No change foreseen |
| Grammar / parser | UNCHANGED throughout WS5-A/B | No change required — io_schema is already authorable (`ioSchemaField`, `Chord.g4:206`) |
| `cognition/**` | CIET-owned, S1-crossing freeze | NO changes; engine-side IOValidator wiring remains RC-WS5A-P-3 (CIET domain) |
| Provider transport modules | Existing only | Ollama route unchanged; provider-native structured-output option (if selected under §8) would require a separate surface determination |
| CLI boundaries | `run_chord.py` protected | No redesign authorised |

No protected-file modification is authorised by this opening commission. Zero modifications performed.

## C-D11: Residual Concerns and Ownership Matrix

| Concern | Status under WS5-C opening |
|---|---|
| R-17 | OPEN, split obligations; original Level-S tool-work outstanding; WS5-C SHALL NOT absorb it (closure confirmation §7) |
| C-7b | CLOSED 2026-12-16 with scope qualification; not reopened |
| RC-WS5A-P-1 | OPEN, provider/model authorability — WS5-C §10 preserves the distinction between authored / injected / defaulted / resolved provider identity; no Chord-authorability claim without language-contract support |
| RC-WS5A-P-2 | OPEN, narrowed authorability limitation |
| RC-WS5A-P-3 | OPEN, CIET IOValidator engine-side wiring — CIET-owned, preserved |
| RC-WS5A-P-4 | Existing disposition preserved (metadata limitation) |
| RC-WS5A-TOOL-BINDING-01 / R-27 | OPEN, provider/tool co-execution |
| Literal-None qualification | Preserved; no absence-semantics modification |
| RC-WS5A-TOOL-BINDING-01-adjacent Runtime Resilience | ADR-0162 ownership preserved |
| ECOS-J / ECOS-F:17 | Existing ownership preserved |
| DOC-WT-006 / DOC-TUT-009 | EVIDENCE-PENDING preserved |
| WS5-C candidate concerns (fenced JSON, schema-less semantics, schema carriage) | Assessed at C-D6/C-D2; any concern registration requires an equivalence check — none created by this evidence |

No concern is closed, merged or reassigned by this commission.

## C-D12: Authority Implementation Recommendation

**Executor assessment:** WS5-C is implementable within the existing architecture. The persona-result contract, validation machinery and join consumption already exist and were conformance-proven through WS5-B. The real scope is (a) provider-facing io_schema carriage and output-format instruction inside the PersonaExecutor surface, (b) the §8 fenced-JSON posture decision, and (c) governed live-execution evidence.

**Decisions returned for Authority issue (WS5-C0 ratification inputs):**

1. **Live environment acceptance (C-D4)**: remote Ollama `gemma4:12b` via `CHORAIS_OLLAMA_ENDPOINT` under the standing DP-7 posture — ACCEPT or AMEND.
2. **Fenced-JSON option (C-D6/§8)**: Authority-reserved selection among strict JSON-only / bounded fence extraction / provider-native structured-output mode / explicit-rejection-with-diagnostics. Executor notes Option 2 reuses the existing accepted `strip_fences` primitive and is the smallest change.
3. **Schema-less persona posture (C-D6/§9)**: retain `opaque_text` fallback unchanged; no default structured projection. Executor recommendation NO CHANGE.
4. **Certified-surface schedule (C-D10)**: `persona_executor.py` carriage changes require a separate certified-surface determination and XM8 preservation act (pin `f0588c91…` will drift under the authorised correction).
5. **Gates WS5-C0..C11 (§13)**: ratified or amended after WS5-C0 per the commission.
6. **Provider-governance checklist (§5)**: endpoint/model/limits/redaction per C-D4 table — live testing proceeds ONLY after explicit acceptance.

**Constraints carried forward**: no second resolver or materialisation engine; no grammar/parser change (none needed); CIET domain preserved; no new frozen envelope; no default structured projection; no automatic repair; WS5-C SHALL NOT absorb R-17 or C-7b; thirteen standing pauses binding; no remote push.

## Posture

WS5-C remains **OPEN FOR ASSESSMENT ONLY**. The commission is recorded verbatim in programme history; this evidence package (C-D1..C-D12) is returned for Authority review. No behavioural implementation, no certified-surface change, no provider-transport or cognition-contract change, no live-provider invocation, and no `.fugue/work/` population occurred. WS-6 remains unopened. No remote push performed.
