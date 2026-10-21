# Response Handoff Contract — Provider Completion Metadata to Chorais (Batch N N6)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) — charter N6 + A1 lift ("no handoff-contract implementation / Scope: Batch N N6 scope only") + A3 ("Handoff contract APPROVED within Batch N scope") |
| Implemented by | Zed (Fugue Governance Core) |
| Date | 2026-10-07 |
| Tranche | HITL-3 / Batch N — N6 Handoff Contract Materialisation (ACTIVE) |
| Status | IMPLEMENTED (Batch N N6; reconciliation pending) |
| Implemented module | `chorais/providers/completion_handoff.py` (`derive_completion_metadata`, `COMPLETION_METADATA_FIELDS`) |
| Validated design | `docs/design/cognition/m5s4e-response-handoff-contract.md` (VALIDATED per F-3) + amendments `docs/design/cognition/m5s4f-response-handoff-validation.md` |
| Classification | Module-backed system contract — carries the `-contract.md` suffix (N-R7; N2–N5 precedent) |
| Work unit | conversation_history/HITL-3/Batch-N/work-units/N6-work-unit.md |

---

## 1. Purpose

Closes the gap recorded in the validated design (§1 L32): "Chorais cannot know
when provider output is incomplete." The completion/truncation state exists at
the bridge boundary (`ProviderResponse.raw_output`) but did not reach the
Chorais-visible result surface. This contract formalises its carriage as
**observational execution metadata**, per the Batch-M-validated design and its
F-3 amendments, implemented under Batch N authority (charter N6 + A1 N6-scope
+ A3; behavioural-effect boundary dispositioned in N6-work-unit.md §2).

## 2. Field family (single source of truth: `COMPLETION_METADATA_FIELDS`)

| Field | Type | Authority class | Source / derivation |
| --- | --- | --- | --- |
| `completion_status` | enum `complete` / `truncated` (`failed` reserved) | Host (derived) | `"truncated"` iff `done_reason == "length"` else `"complete"` — F-3 §3 field-source table |
| `done_reason` | string | Provider (verbatim) | payload `done_reason` (`length`, `stop`, …) — passed through unmodified; the provider is the authority; no host rewriting |
| `truncated` | boolean | Host (derived) | `done_reason == "length"` |
| `completion_tokens` | integer | Provider (verbatim) | payload `eval_count` |
| `completion_budget` | integer | Host (configuration) | the resolved budget actually sent (`num_predict` value at the wire) — F-3 §4 L62–66: the *resolved* value |
| `prompt_eval_count` | integer | Provider (verbatim) | payload `prompt_eval_count` — F-3 ADOPT (§5 L80, zero-cost) |
| `container_type` | string | Host (derived) | F-2 structural classification of the output text via the shared classifier (`chorais.runtime.structured_consumption.classify_output`) — design §6.1 decision resolved at N6 (N6-work-unit.md §8 D1) |

`budget_source` is **not** part of the family — DEFERRED per F-3 §5 L81 (per-row
provenance would expand the delegated contract for explainability already
available by construction).

Ownership (validated design §2 L47–50): provider-verbatim fields are never
rewritten by the host; host-derived fields are deterministic functions of
provider-verbatim plus host-known values; **the LLM is the authority for none
of these fields**.

## 3. Derivation rules (`derive_completion_metadata`)

Pure function of `(raw_output, output_text, budget_sent)`:

- `done_reason` — emitted iff present on the payload (verbatim).
- `truncated`, `completion_status` — emitted iff `done_reason` is present
  (`failed` is NEVER emitted: loud failures raise at the backend
  (`TypedProviderError`), no silent path — design §6.3).
- `completion_tokens` — emitted iff payload `eval_count` present.
- `prompt_eval_count` — emitted iff payload `prompt_eval_count` present.
- `completion_budget` — always emitted (= `budget_sent`).
- `container_type` — emitted iff output text is a string; classifier called
  with `(output_text, done_reason)` so `json-truncated` is derivable at the
  source.

Emission order follows `COMPLETION_METADATA_FIELDS`. No wall-clock, no
randomness; never raises on missing sources; never fabricates values.

## 4. Attachment surfaces (validated design §3)

1. **Bridge (authoritative origin):** the backend writes the family into
   `ProviderResponse.metadata` at the crossing, alongside its identity
   metadata (`vendor`, `backend_kind`). Batch N attachment: the
   Ollama-compatible generate backend (`chorais/providers/ollama_llm.py`).
   Other backends (openai / vllm / lmstudio / mock / stub) author none —
   their payloads carry no validated sources (absence semantics).
2. **Envelope carriage:** the delegated response envelope
   `payload.outputs.provider` block mirrors the fields via the existing
   wholesale metadata mirror (cognition engine
   `_interpret_provider_response`, `cognition/engine/runtime.py` L310–318 —
   untouched by N6).
3. **Result surface:** the executor wrapper
   (`PersonaExecutor._delegation_provider_response`) copies the present
   family fields from the envelope provider block into the executor-facing
   metadata, so they reach `PersonaResult.provider_metadata`. Chorais-assigned
   identity fields (`delegated`, `delegation_execution_id`, `actor_reference`,
   `requested_provider`, `requested_model`) win on collision (disjoint sets by
   construction). The in-process path carries the fields via the existing
   `response.metadata` merge (`PersonaExecutor.execute`) — no separate merge.

## 5. Absence semantics

Fields appear **only where their validated sources exist** — never fabricated
(N-S8). Consequences:

- A source-less backend's crossing carries none of the seven fields; the
  result metadata shape is unchanged (guarded positively by the S4-integration
  exact-shape assertion, `tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py` L284–292).
- A payload missing individual sources (e.g. no `done_reason`) omits exactly
  the fields derived from them; `completion_budget` (and `container_type`,
  when text is present) still appear.
- Consumers MUST treat the family as optional keys: `metadata.get(field)`.
  Absence is meaningful (source-less surface), never an error.

## 6. Behavioural neutrality

Observational carriage only (validated design §5): no field feeds back into
weight composition, behaviour modes, reasoning paths, or output requirements.
`truncated=True` informs the host; it does **not** by itself authorise retry,
continuation, or repair behaviour.

## 7. Failure paths

Loud failures raise at the backend (`TypedProviderError` — transport failure,
non-mapping payload, provider error body, invalid response schema) and never
produce fabricated output or partial metadata. `failed` (`completion_status`)
is reserved for any future soft-failure surface and is not emitted by this
implementation (no silent-failure path is introduced or permitted — design
§6.3).

## 8. Out of scope (unchanged from the validated design §7)

Streaming adoption, retry/continuation policy, output repair, runtime
validator construction, behavioural consumption of these fields, raw-output
carriage (D-M5.3-4 remains deferred; the engine returns `{output, provider}`
only), and `budget_source` per-row carriage (F-3 DEFER).

## 9. Consumer contract

A consumer holding `PersonaResult.provider_metadata` can, without bridge
access:

- read the completion state: `done_reason`, `truncated`, `completion_status`,
  `completion_tokens` vs `completion_budget`;
- reproduce the carried `container_type` from the carried `done_reason` and
  the output text (`classify_output(text, done_reason)["container"]`) —
  parity is asserted by the N6 suite;
- obtain the `json-truncated` distinction previously unavailable without
  `done_reason` (closing the F-2 fidelity caveat,
  `chorais/runtime/structured_consumption.py` docstring; N3 contract §7) —
  including through the N4/N5 consumer pipeline
  (`conform_output` / `robustness_report` accept `done_reason`).

## 10. Verification basis and evidence index

- **Oracle:** `tests/results/HITL-3/Batch-M/materialisations-f/handoff-contract-validation-m54f.json` — `rows` dict keyed by model (`"a"`/`"b"`), 336 rows each (672 total); per-row validated values for the family (`candidate_prompt_eval_count` carries the adopted field).
- **Corpus basis:** `tests/results/HITL-3/Batch-M/materialisations-f/model-{a,b}/corpus-m54f.jsonl` (the F-3 derivation source; budget 1024; every row carries `raw_summary` (`done_reason`, `eval_count`, `prompt_eval_count`), `parameters.max_tokens`, and the full `output` text). The E-corpus ledger is a different materialisation (512-budget rows) and is not the F-3 basis; it remains an authorised secondary real-output base per session-log.md §6 N.8.
- **Replay evidence:** `tests/results/HITL-3/Batch-N/n6-handoff-derivation.py` → `n6-handoff-derivation-evidence.json` + `n6-handoff-derivation-output.txt` (runtime derivation replayed over all 672 rows; per-field parity against the validated oracle).
- **Suite:** `tests/test_hitl_3_batch_n_n6_handoff_contract.py` → `tests/results/HITL-3/Batch-N/n6-handoff-contract-pytest.txt`.
- **Work unit:** N6-work-unit.md (§2 authority incl. behavioural-effect disposition; §7 evidence; §12 mutation record); session-log.md §6 N.10.