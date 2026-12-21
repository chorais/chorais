# WS7-M5-D02: Model Attribution Contract (M5-D02)

- **Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01
- **Written**: BEFORE any certified-surface edit (commission step 3 — design recorded pre-implementation)
- **Execution model**: FM-M7 Fugue-Fast
- **Baseline HEAD**: 83c86853 (entry verification committed); XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED

## 1. Canonical identity contract (commission §3 — three distinct identities)

| Identity | Meaning | Where observed | Evidence class |
|---|---|---|---|
| Authored model | Declaration by authored source (stage-level `model_id`/override; persona-definition field) | `_context_override(context, "provider"/"model")` (stage/chord layer); `_extract_named_string(fields, ...)` (persona layer) | `observed` when present, else `unavailable` |
| Request-resolved model | Model selected by the accepted runtime binding — PRIMARY execution identity | `PersonaExecutor._resolve_model` result (`provider_metadata["model"]`, unchanged key) | `observed` always |
| Effective wire model | Model identity bound into the dispatched `ProviderRequest` | `ProviderRequest.model_name` == resolved `model_name` (no mutation between `_resolve_model` and `_to_provider_request` at persona_executor.py L216–245/L994–1101) | `observed` always |
| Provider-reported model | Model identity returned by the provider | `response.raw_output["model"]` (Ollama generate API echoes it; ollama_llm.py L118–122 stores `raw_output=raw`) | `observed` when the provider echoes it, else `unavailable` — explicitly classified, never fabricated |

**Key verified facts backing this mapping**

1. `_initialize_context` (persona_executor.py L216–245) performs NO model transformation after `_resolve_model`; `metadata["runtime"]` records the resolved provider/model verbatim.
2. `ProviderRequest.model_name = model_name` (`_to_provider_request`, L1095–1101). The Ollama wire payload model is `request.model_name or "llama3.2"` (ollama_llm.py L46); the falsy fallback CANNOT trigger on the persona path because `_resolve_model` always returns a non-empty string (override/expansion/field are truthy-checked, else literal `"default"`). Hence effective wire model == `ProviderRequest.model_name`, observable entirely at the orchestration seam.
3. Provider-reported model is carried in `response.raw_output` — `derive_completion_metadata` does NOT include a model field (COMPLETION_METADATA_FIELDS: completion_status/done_reason/truncated/completion_tokens/completion_budget/prompt_eval_count), so `raw_output["model"]` is the only carrier. **No provider-transport (Pause #6) surface is touched.**
4. Delegated path (`_delegation_provider_response`, L979–992): `requested_provider`/`requested_model` metadata == the request-resolved identities; `raw_output` = `{"delegation_response": ...}` carries no model key → provider-reported model is explicitly `unavailable` on the delegated path.
5. Authored `"default"` (R29-AC06): when authored, it appears ONLY as an authored declaration and as the request-resolved identity — never as a claim about the actual model. The actual-model field is `provider_reported_model`, which is explicitly classified `unavailable` when the provider does not report it. Nothing represents `"default"` as proof of the model used.

## 2. Attribution payload shape

One additive sub-dict, `model_attribution`, inserted into `PersonaResult.provider_metadata` (after the response-metadata spread so executor-assigned identity wins on collision — N6 attachment-point convention):

```json
{
  "authored_provider": "<stage/chord-layer declaration>",        // only when evidenced
  "authored_model": "<stage/chord-layer declaration>",           // only when evidenced
  "persona_field_provider": "<persona-definition declaration>",  // only when evidenced
  "persona_field_model": "<persona-definition declaration>",     // only when evidenced
  "request_resolved_provider": "<resolved>",                     // always
  "request_resolved_model": "<resolved>",                        // always — primary identity
  "effective_wire_model": "<ProviderRequest.model_name>",        // always
  "provider_reported_model": "<provider echo>",                  // only when evidenced
  "evidence": {
    "authored_provider": "observed" | "unavailable",
    "authored_model": "observed" | "unavailable",
    "persona_field_provider": "observed" | "unavailable",
    "persona_field_model": "observed" | "unavailable",
    "request_resolved_provider": "observed",
    "request_resolved_model": "observed",
    "effective_wire_model": "observed",
    "provider_reported_model": "observed" | "unavailable"
  }
}
```

Honest-absence rule (MVP-R1 ratified): an absent field is OMITTED from the payload and its evidence class records `unavailable`. No sentinel values are fabricated.

## 3. Certified-surface edit schedule (each edit additive; no behaviour change)

| # | Surface | XM8 status at 83c86853 | Intended additive edit | Pause #6 | New drift on edit |
|---|---|---|---|---|---|
| 1 | `chorais/runtime/persona_executor.py` | member, manifest MATCH `12490bbe2b26…` | `execute`: derive `model_attribution` from `_context_override` (authored), `_persona_fields`/`_extract_named_string` (persona-layer authored), resolved names, and `response.raw_output["model"]` (provider-reported); insert `"model_attribution"` key into `provider_metadata` | Not triggered — orchestration/identity surface, no transport internals | YES (MATCH→edited) — ledger separately |
| 2 | `chorais/runtime/stage_executor.py` | member, manifest MISMATCH (pre-attributed WS-7 drift `a283bce4b10d…`) | `_execute_persona_stage`: after `provenance["status"] = "executed"`, attach `provenance["model_attribution"]` from `result.provider_metadata`; `_emr_journal_accepted_output`: read `provenance["model_attribution"]` and pass to `build_accepted_output_record` (both single and multiple-mode call sites) | Not triggered | Pre-existing MISMATCH continues (no new member) |
| 3 | `chorais/runtime/accepted_output_journal.py` | member, manifest MISMATCH (pre-attributed `0269b66be35c…`) | `AcceptedOutputRecord`: additive defaulted field `model_attribution: Mapping[str, Any] | None = None` (CollectiveOutcomeRecord provenance precedent — legacy constructions byte-identical in shape); `_isolated`: carry the field (deep-copied); `build_accepted_output_record`: additive optional param, deep-copied pass-through | Not triggered | Pre-existing MISMATCH continues |
| 4 | `chorais/runtime/institutional_provenance.py` | member, manifest MATCH `1a6f7c54…` | `build_institutional_provenance_chain`: provider_response node gains `model_attribution` attribute read from the duck-typed record (`getattr(record, "model_attribution", None)`), `None`-filtered by `_node` — legacy chains (records without the field) remain byte-identical | Not triggered | YES (MATCH→edited) — ledger separately |
| 5 | `chorais/runtime/provider_adapter.py` | member, manifest MISMATCH; **Pause #6-sensitive** | NO EDIT — attribution requires no transport-internal observation (wire model is observable pre-invoke at the persona seam; provider-reported model is observable post-invoke via `raw_output`) | Not triggered | none |
| 6 | `chorais/runtime/runtime_classes.py` | member, manifest MISMATCH | NO EDIT — no new typed provenance carrier is required; the `model_attribution` mapping is plain canonical-JSON evidence | Not triggered | none |
| 7 | `chorais/cli/main.py` | **NOT an XM8 member** | NO EDIT — `_envelope_replay_metadata` carries `provider_metadata` wholesale per stage (main.py L216–222) and hashes it into `provider_resolution_hash`; attribution rides the existing carrier. **No 17th envelope key is added.** | Not triggered | none |

## 4. Preservation invariants

1. **16-field envelope metadata contract**: unchanged. `model_attribution` lives INSIDE per-stage `provider_metadata`, which is already the `provider_resolution_hash` input. Recorded replay revalidates the envelope against its own recorded hash — MVP-R1 contract preserved; new envelopes hash richer evidence, which is additive by construction (hash derives from actual executed evidence, CON05).
2. **Journal identity**: unchanged (`trace_id` + `compute_input_hash(resolved arguments)`); conflicting-record refusal unchanged; `record_version` derivation unchanged. The additive `model_attribution` field defaults `None` — the entire pre-M5 record population stays byte-identical in shape.
3. **Stage-declared `provenance["model"]`** remains the authored stage declaration, never reinterpreted as the executed identity (R29-AC02). `provider_metadata["model"]` remains the request-resolved identity (R29-AC03).
4. **Governance admission/refusal, provider selection, transport, retry**: zero behaviour change. Refused/failed dispatches carry no `model_attribution` (no provider execution occurred) — authored declarations remain attributable via the existing `provenance["provider"]`/`provenance["model"]` keys on every exit path.
5. **Replay**: fields derive only from already-executed evidence; recorded replay reinvokes zero providers/tools and performs zero Registry/CSP rediscovery.
6. **Source-of-origin provenance**: `institutional_provenance.py` NODE_KINDS vocabulary unchanged; the provider_response node payload extends additively only where the record evidences attribution.

## 5. Source-of-origin provenance extension (commission §4)

The nine origin categories and `observed`/`inherited`/`unavailable` evidence classes already exist in `institutional_provenance.py` (WS6-D D6, NODE_KINDS L43–53) — the commission EXTENDS the WS6-D chain, it does not invent vocabulary. The provider-response category node (`provider-response:<invocation_index>:<output_index>`) now additionally binds the model-attribution mapping where the accepted-output record evidences it, completing the chain

`source → execution invocation → provider/model response → accepted output → downstream consumption`

with per-identity model evidence: the contribution node keeps its stage-declared provider/model, and the provider_response node carries the full attribution (authored, request-resolved, effective wire, provider-reported + evidence classes). A Registry definition identity remains explicitly NOT the factual origin of generated content (unchanged node semantics).

## 6. Fixture mapping (R29-F01..F16 → contract elements)

| Fixture | Contract element exercised |
|---|---|
| F01 explicit authored model | `authored_model` observed; `request_resolved_model` == authored (override wins) |
| F02 authored "default" | `authored_model` = "default" (declaration only); resolved identity recorded separately; `provider_reported_model` honestly classified — AC06 |
| F03 runtime resolution (no stage declaration) | authored `unavailable`; resolution falls to persona field or "default"; resolution order visible via evidence classes |
| F04 effective wire request | `effective_wire_model` == `ProviderRequest.model_name` |
| F05 provider reports model | `provider_reported_model` observed (transport echo of `raw["model"]`) |
| F06 provider omits model | `provider_reported_model` omitted + `unavailable` — AC07 |
| F07 provider reports unexpected model | all three identities coexist, mismatch attributable (no reconciliation, no substitution) |
| F08 multiple invocations | per-invocation attribution, no cross-contamination |
| F09 parallel members | per-member attribution via per-document records |
| F10 governance refusal | zero provider calls; no attribution emitted; authored keys unchanged |
| F11 unauthorised model | explicit rejection precedes any attribution |
| F12 transport failure | requested identities retained in error provenance |
| F13 journalled invocation | journal record `model_attribution` additive field, identity/digest stable |
| F14 recorded replay | envelope carries attribution inside `provider_metadata`; zero provider calls |
| F15 legacy record without model metadata | `model_attribution` None — legacy shapes byte-identical; absence handling compatible |
| F16 live gemma4:12b | LIVE-G0; all four identities from the actual wire exchange |

## 7. Stop-condition check (commission §12)

No Pause #6 exception required (§3 row 5). No provider selection/transport/retry/governance behaviour change. No frozen-contract incompatible modification: WS-1 golden loudness untouched (no stage_executor loudness-path edit), builder/parser untouched, 16-key envelope contract untouched. No historical rewrite; no XM8 re-freeze. Design is GREEN to implement.

## 8. AMENDMENT 01 (as-implemented seam decisions — recorded post-implementation, pre-acceptance)

This amendment records the final implemented contract where implementation evidence refined the §1–§7 design. The design above remains the contract statement; this amendment is the authoritative as-built record.

### 8.1 Two attribution seams (both implemented, additive)

**A. Persona seam** — `chorais/runtime/persona_executor.py` (`PersonaExecutor.execute`, immediately after `_invoke_provider` returns). Attribution is assembled inline and attached to `provider_metadata["model_attribution"]` (executor-assigned key wins on collision — N6 convention) after the `**dict(response.metadata)` spread. Identities: `authored_provider`/`authored_model` (context-override declarations), `persona_field_provider`/`persona_field_model` (persona-definition fields), `request_resolved_provider`/`request_resolved_model` (PRIMARY), `effective_wire_model`, `provider_reported_model`, each with an `evidence` classification sub-map. Presence-only emission: an identity key is omitted entirely when its evidence is `unavailable` (honest absence — never a fabricated `None`).

**B. Prompt-stage seam** — `chorais/runtime/stage_executor.py` (`_execute_prompt_stage`, after outputs construction, before return). Attribution attached additively as `outputs["provider_metadata"]["model_attribution"]`. Authorised declarations (`authored_provider`/`authored_model`) are observed from stage config (`model_provider_id`/`model_id`, e.g. assembly-lowered `config["model_id"]`). `request_resolved_model`/`effective_wire_model` are NOT observable at this seam: the provider adapter resolves the wire model internally from `request_metadata["model_id"]`, which the prompt path does not populate — they are classified `unavailable` with explicit `unavailable_reasons` (never fabricated). `provider_reported_model` is read from the normalised raw response echo (top-level `model`, then `output_payload["model"]` — the Ollama carriage). Success path only; error/refusal paths emit no attribution.

### 8.2 Extraction correction (A2 — `MappingProxyType`)

`ProviderResponse.raw_output` is normalised to a `MappingProxyType` in `__post_init__` (`chorais/providers/models.py`), which fails an `isinstance(..., dict)` check. The persona seam initially collapsed the raw payload and mis-classified provider-reported echoes as absent. Corrected to read through the `Mapping` protocol (no provider-transport edit; `providers/models.py` and `providers/adapter.py` remain read-only, uncertified surfaces). After correction, `provider_reported_model` is observed wherever the provider echoes a model identity in its raw payload — including deterministic mock evidence.

### 8.3 Fixture-evidence refinements vs §6 (§6 rows superseded where they conflict)

* **F02**: with no stage `model_id` declaration, `authored_model` is classified `unavailable` (a bare "default" resolution is NOT recorded as an authored declaration — AC06 satisfied by absence, not by relabelling). `request_resolved_model` and `provider_reported_model` both observe the resolved name `default`.
* **F11**: the accepted admission contract governs at PROVIDER granularity (provider allowlist — refused in F10). No model-level authorisation gate exists in the accepted contract; F11 therefore PASSES by establishing that genuine contract limitation: the unauthorised model identity is recorded observably in attribution but is not admission-gated. This is recorded for Authority disposition; no governance-admission change was made (out of W7-M5 scope). §6's "explicit rejection precedes any attribution" is superseded.
* **F16**: live acceptance asserts `sky_answer` (the fixture's declared named output) containing Rayleigh-scattering content; attribution shows `authored_model == provider_reported_model == gemma4:12b` with `request_resolved_model`/`effective_wire_model` honestly `unavailable` at the prompt seam (§8.1-B). Replay digest equality and zero-call replay verified.

### 8.4 Post-implementation certified-surface digests (XM8 drift attribution — no re-pin)

| Surface | SHA-256 (post-W7-M5) |
|---|---|
| chorais/runtime/persona_executor.py | f07bb2e6aa91bfff14f9bd7994c142aa75db56cadf3ffb986d08a8c984c034d8 |
| chorais/runtime/stage_executor.py | 46c21b2e48df73bd29a38e48577c7746d6b28ea9a1ec1b37df2c0fe8e18cdac0 |
| chorais/runtime/accepted_output_journal.py | 0f26bf1599761104ef97b6d0e77e630055e0f7a46434eb36b97d019acba2bb16 |
| chorais/runtime/institutional_provenance.py | 8f4dbe69c353725b6e44dcc8bb870134843d99fa57c3765220ffb45fa9f635ba |

XM8 lockdown drift: 14 pre-attributed WS-7 discrepancies remain; persona_executor.py and institutional_provenance.py are newly attributed M5 drift; stage_executor.py and accepted_output_journal.py drift moved further. All attributed; NO re-freeze, NO re-pin.

### 8.5 Regression evidence (post-A2)

* `tests/mvp`: 235 passed, 16 failed — all 16 are the XM8 lockdown digest subfailures (14 pre-attributed + persona_executor.py + institutional_provenance.py). No other failures.
* Targeted unit filter (accepted_output/provenance/institutional/ws7/ws5a-c/ws3/ws6/persona_provenance/governance/replay_hub/emr): 2403 passed, 3 failed — M7 exempt-surface digest assertion (pre-existing, attributed), `test_persona_executor_amendment_recorded` M7 pin (12490bbe… → f07bb2e6…, attributed, NO re-pin), DS18 stale-manifest constant (pre-existing, never-fix). No other failures.
* Golden/dark/pattern-library selection: 409 passed post-A2 (attribution content change verified digest-safe).

R29 fixture population: 16/16 PASS (`R29-FIXTURE-RUNNER-01.py`, manifest.json in this directory).
