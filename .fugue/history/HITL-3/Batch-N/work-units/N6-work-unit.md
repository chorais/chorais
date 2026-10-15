# Work Unit — N6 — Handoff Contract Materialisation

Status: COMPLETE (2026-10-07, work session N.10; reconciliation pending — assigned by fugue-reconcile at tranche close-out)
Unit ID: N6 (charter work-unit ID; seventh unit executed under work-model v1.0)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N6-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-07 (work session N.10; compaction-handoff resumption — handoff-provided locators re-verified by direct read before any record mutation, FM-6)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N6 — Handoff Contract Materialisation |
| Charter origin | F-3 (Batch M close-out workstream); design validated in Batch M |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-07, session N.10; reconciliation pending) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N6-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.10 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N6 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L103):

> **N6 — Handoff Contract Completion** (origin: F-3; design validated in Batch M; authorised per A1 lift scoped to N6 and A3 "APPROVED within Batch N scope"). Deliver: implementation of the validated handoff contract; verification against Batch M design outputs; consumer-producer contract validation.

### A1 standing-pause lift (verbatim, KNOWN)

```text
Lift: "no handoff-contract implementation"

Scope:
Batch N N6 scope only.
```
(recorded verbatim: session-log.md §5 L167–173; .fugue/state/active-tranche.md L31–37; pause source conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416 — verified directly against source 2026-10-07)

N6 is one of the two units with an applicable unit-scoped A1 lift (the other is N7). The lift's scope clause binds: implementation is authorised for Batch N N6 scope only (FM-23 — the exclusion clause is the boundary).

### A3 precondition decision (verbatim, KNOWN)

```text
Handoff contract
APPROVED within Batch N scope
```
(recorded verbatim: session-log.md §5 L215–216)

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### Validated-design authority (KNOWN)

The governing design is the Batch M F-3 validation record and the contract it validated:

- Contract: docs/design/cognition/m5s4e-response-handoff-contract.md — status "VALIDATED (F-3, 2026-10-06) … Still design-only: no runtime adoption authorised" (L9; the "no runtime adoption" note described the position at Batch M close-out, superseded for Batch N by the A1 lift + A3 grant recorded above).
- Validation: docs/design/cognition/m5s4f-response-handoff-validation.md — verdict "VALIDATED … implementable from existing delegated metadata (coverage 1.0, no provider/bridge change), is sufficient for its stated purpose, and is amended by one zero-cost addition (`prompt_eval_count`) with one deferral (`budget_source`)" (§6 L85–90); coverage "1.0 on both models (336/336 each)" (§3 L48–50); ADOPT `prompt_eval_count` (§5 L80); DEFER `budget_source` (§5 L81); boundary reminder "validation is not adoption" (§6 L92–95).

### Implementation decisions delegated to this tranche (KNOWN)

The validated contract explicitly flags three implementation decisions for the implementation tranche (§6 L84–96). Their N6 dispositions:

1. **Runtime `container_type` classifier** (§6.1) — RESOLVED BY CHARTER AUTHORITY (this unit §8 D1): implement at runtime, reusing the N3/F-2 classifier (single source of truth; FM-4/FM-13 discipline) rather than deferring the field.
2. **`completion_status` vs raw fields** (§6.2) — the enum is derived deterministically host-side from `done_reason` (F-3 §3 field-source table: "derived: 'truncated' iff done_reason == 'length' else 'complete'"); both patterns satisfy the contract; the enum is carried alongside `done_reason`, never instead of it.
3. **Failure-path fields** (§6.3) — "failed" is reserved for loud-failure paths and is NEVER emitted by the derivation: loud failures raise (`TypedProviderError`, chorais/chorais/providers/ollama_llm.py L50–77); no silent-failure path is introduced (contract §6.3 L94–96: "No silent-failure path is introduced or permitted").

### Behavioural-effect boundary disposition (KNOWN)

Additive observational carriage of the seven-field family changes the payload shape of Batch-M-certified surfaces (envelope `payload.outputs.provider` block; result `provider_metadata`). Per the R-D6-0/DP-D7-2 boundary this requires authority before implementation — the authority is present and specific: charter N6 deliverable ("implementation of the validated handoff contract") + A1 lift scoped "Batch N N6 scope only" + A3 "APPROVED within Batch N scope". The carriage IS the contract's specified effect (docs/design/cognition/m5s4e-response-handoff-contract.md §2–§3); no broader behavioural change is authorised (§5 behavioural neutrality: "No field feeds back into weight composition, behaviour modes, reasoning paths or output requirements. `truncated=true` informs the host; it does not by itself authorise retry, continuation or repair behaviour", L76–82).

Boundary note (surfaced, not absorbed): D-M5.3-4 deferred **raw-output carriage** — `_interpret_provider_response` "returns {output, provider} only … raw output carriage deferred (D-M5.3-4)" (tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py L228–234; engine verified at source: chorais/cognition/engine/runtime.py L310–318 returns `{"output", "provider": {provider_name, model_name, metadata}}` and does not carry `raw_output`). N6 adds completion fields to **execution metadata** — a different surface from raw-output carriage. No `raw_output` carriage is added; the engine is untouched; D-M5.3-4 remains deferred. The later-in-time, surface-specific N6 authority (A1 N6-scope + A3) governs the metadata surface only.

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 Charter provenance row).

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N6 — deliver: implementation of the validated handoff contract; verification against Batch M design outputs; consumer-producer contract validation (origin F-3) | session-log.md §4 L103 (charter adopted verbatim per A2) |
| DECOR | DECOR-X.9.1 routed item "Handoff contract implementation (F-3)" → N6, "Adopted (A1 lift N6-only + A3 'APPROVED within Batch N scope')"; rulings N-R2 (scope), N-R4 (lifts/carry-forward), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md L37 (work-unit row) and L62 (routed item row); predecessor row: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180; pause source: conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N6-work-unit.md |
| Evidence | Evidence Recovered (§7); validation outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Implementation of the validated handoff contract.
- Verification against Batch M design outputs.
- Consumer-producer contract validation.

Expanded into the implemented field family (validated design + F-3 amendments):

- **Seven-field completion-metadata family** attached to `ProviderResponse.metadata` at the bridge (design §3 attachment point 1): provider-verbatim `done_reason`, `completion_tokens` (from `eval_count`), `prompt_eval_count` (F-3 ADOPT); host-known `completion_budget` (the resolved budget actually sent); host-derived `truncated` (`done_reason == "length"`), `completion_status` (`truncated` iff `done_reason == "length"` else `complete`; `failed` reserved, never emitted); host-derived `container_type` (F-2 structural classification of the output text). `budget_source` is DEFERRED (F-3 §5 L81) and is not carried.
- **Envelope carriage** (design §3 attachment point 2): the delegated response envelope `payload.outputs.provider` block mirrors the fields via the existing wholesale metadata mirror (engine untouched).
- **Result-surface carriage** (design §3 attachment point 3): the executor wrapper merges the fields into the `ProviderResponse` returned to the executor's post-provider flow, so they reach `PersonaResult.provider_metadata` (delegated path via the wrapper merge; in-process path via the existing metadata merge).
- **System contract record**: `conversation_history/HITL-3/Batch-N/response-handoff-contract.md` (the `-contract.md` suffix applies — module-backed system contract; FM-22 discipline; contrast N7).
- **Verification against Batch M design outputs**: replay the runtime derivation over the full F-3 corpus basis (672 rows) and compare to the validated values — `tests/results/HITL-3/Batch-N/n6-handoff-derivation.py` → `n6-handoff-derivation-evidence.json` + transcript.
- **Consumer-producer contract validation**: demonstrate that a consumer holding only `provider_metadata` can (a) reproduce the carried `container_type` from the carried `done_reason` + output text, and (b) obtain the `json-truncated` distinction previously unavailable without `done_reason` (closing the F-2 fidelity caveat recorded at structured_consumption.py L36–40 and N3 contract §7).

In tranche terms: the certified cognition runtime's completion/truncation state becomes visible on the Chorais-side result surface — the contract's motivating gap "Chorais cannot know when provider output is incomplete" (design §1 L32) is closed by carriage, observationally.

## 5. Non-Goals

- No behavioural consumption: no field feeds back into weight composition, behaviour modes, reasoning paths, or output requirements (design §5 L76–82); `truncated=true` authorises no retry, continuation, or repair (§7 out of scope L98–102).
- No retry/continuation policy, output repair, runtime validator construction, or streaming adoption (design §7 L98–102) — separate future authority.
- No `budget_source` carriage (F-3 §5 L81 DEFER; per-row provenance would expand the delegated contract for explainability already available by construction).
- No raw-output carriage (D-M5.3-4 deferred — §2 boundary note; the engine continues to return `{output, provider}` only).
- No implementation on other backends (openai / vllm / lmstudio / mock / stub): the validated sources (`done_reason`, `eval_count`, `prompt_eval_count`) exist only on the Ollama-compatible generate payload; backends without sources emit no fields — absence semantics, never fabrication (N-S8).
- No cluster cognition work; cluster activation NOT APPROVED (A3; N-R3). No ADR-RX-01 implementation (standing pause CARRIED FORWARD, A1). No memory-output integration (CR-17 / DP-3). No reactive architecture work. No re-certification of Batch M deliverables (charter non-goals).
- No promotion of any record into docs/design/, docs/architecture/, or docs/adr/ (approval-gated, N-R7; D1-of-N7 reasoning applied).
- No changes to the four frozen baseline models (Directive 1); methodology observations are FM items only.

## 6. Constraints

| # | Constraint | Source (cited) |
|---|---|---|
| C1 | Governance inherited constraints: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements | session-log.md §4 Inherited Constraints (binding per N-R5) |
| C2 | Operational standing rules: pause-and-ask (N-S7); no speculative implementation (N-S8); no silent contradictions (N-S6); no unsolicited commits (N-S4); validation outputs to tests/results/HITL-3/Batch-N/ (N-S1); real-wired tests preferred (N-S5) | session-log.md §2 |
| C3 | Placement: programme records conversation_history/HITL-3/Batch-N/; results tests/results/HITL-3/Batch-N/; fixtures tests/fixtures/<purpose>/ | N-R7 (session-log.md §2) |
| C4 | R-D6-0 / DP-D7-2 behavioural-effect boundary — dispositioned for N6's additive carriage by the unit-specific authority (§2); any expansion beyond the seven-field observational carriage requires separate authority | session-log.md §5 Standing Pauses Carried Forward L235; §2 of this unit |
| C5 | Standing pause: "no ADR-RX-01 implementation" — CARRIED FORWARD | A1 (session-log.md §5 L186–190); pause source conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 |
| C6 | System-contract suffix discipline: the implemented module's contract record carries the `-contract.md` suffix | N-R7; FM-22 (N2–N5 precedent) |
| C7 | Frozen baseline: Governance Core v1.0, DECOR Model v1.0, Work Model v1.0, Execution Model v1.0 — no methodology modifications (Directive 1); freeze integrity re-verified before execution (§12) | FUGUE_BASELINE.md Baseline Freeze; session-log.md §6 N.10 |

## 7. Evidence Recovered

All locators verified against source 2026-10-07 (work session N.10). Citation form: `<artefact path> <locator>`. Compaction-handoff resumption: every handoff-provided locator re-verified by direct read before citation; one handoff claim was falsified in the process (disclosed below, Regression safety).

### Authority and routing (KNOWN)

- A1 lift "no handoff-contract implementation / Scope: Batch N N6 scope only" — session-log.md §5 L167–173; .fugue/state/active-tranche.md L31–37; pause source conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416 (verified directly at source this session: the pause text is present at those lines).
- A3 "Handoff contract APPROVED within Batch N scope" — session-log.md §5 L215–216.
- DECOR routing: work-unit row DECOR.md L37 ("N6 — Handoff Contract Completion (origin: F-3 …)"); routed item row DECOR.md L62 ("docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180; pause source: conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416 | Handoff contract implementation (F-3) | N6 | Adopted (A1 lift N6-only + A3 'APPROVED within Batch N scope')").
- Batch M close-out precondition row 4 — docs/design/cognition/m5s4f-close-out-report.md L129 (handoff-contract row in the §5 precondition table).

### Validated design (KNOWN)

- Contract doc: docs/design/cognition/m5s4e-response-handoff-contract.md — Status row L9 "VALIDATED (F-3, 2026-10-06) — proposed fields confirmed implementable and sufficient from existing delegated metadata; amendments recorded in `m5s4f-response-handoff-validation.md`. Still design-only: no runtime adoption authorised." (the design-only note describes the Batch M position; Batch N adoption authority recorded in §2).
- Six proposed fields with type/authority/source/semantics — §2 table L36–50: `completion_status` (enum complete/truncated/failed; host-derived; "failed reserved for loud-failure paths (never silent)"), `done_reason` (provider-verbatim; "Passed through unmodified — the provider is the authority; no host rewriting"), `truncated` (host-derived; `done_reason == "length"`), `completion_tokens` (from `eval_count`), `completion_budget` ("the `num_predict` value actually sent"), `container_type` (host-derived, optional; "derivation requires a runtime classifier — flagged as a design decision below").
- Ownership model — §2 L47–50: "provider-verbatim fields are never rewritten by the host; host-derived fields are deterministic functions of provider-verbatim plus host-known values; the LLM is the authority for **none** of these fields."
- Attachment points — §3 L52–64: (1) bridge writes provider-verbatim fields into `ProviderResponse.metadata` at the crossing alongside host-known `completion_budget` ("This is where the information already exists today (`raw_output`) — the contract formalises its carriage"); (2) envelope `payload.outputs.provider` block mirrors the fields; (3) result provider surface exposes the fields.
- Behavioural neutrality — §5 L76–82 (quoted in §2 above).
- Implementation decisions flagged — §6 L84–96 (dispositions in §2).
- Out of scope — §7 L98–102: streaming, retry/continuation, output repair, runtime validator construction, behavioural consumption.
- F-3 amendments — docs/design/cognition/m5s4f-response-handoff-validation.md §5 L80 (ADOPT `prompt_eval_count` — "zero-cost, materially improves replay/audit differentiation of prompt vs completion accounting") and L81 (DEFER `budget_source`); §4 L62–66 ("`completion_budget` therefore carries the *resolved* value — which the corpus confirms was 1024 for all 672 rows"); §6 verdict L85–90; boundary reminder L92–95.
- Derivation pinning — F-3 §3 field-source table L41–46: `completion_status` "derived: 'truncated' iff done_reason == 'length' else 'complete'"; `truncated` "derived: done_reason == 'length'"; `container_type` "observational classification of the output text (analysis-side; structural)".

### Evidence corpus for verification (KNOWN — shapes resolved this session)

- Validated oracle: tests/results/HITL-3/Batch-M/materialisations-f/handoff-contract-validation-m54f.json — top-level keys `generated_utc, proposed_fields, field_sources, candidate_fields, candidate_field_sources, verdict, recommendation, models, rows`; **`rows` is a dict keyed by model tag (`"a"`, `"b"`)**, each a list of 336 rows (672 total). Row keys: `persona, scenario, completion_status, done_reason, truncated, completion_tokens, completion_budget, container_type, candidate_prompt_eval_count, proposed_fields_satisfied`. Row 0 (model a): `{"persona": "adversarial_critic", "scenario": "Q1", "completion_status": "complete", "done_reason": "stop", "truncated": false, "completion_tokens": 517, "completion_budget": 1024, "container_type": "markdown-labelled", "candidate_prompt_eval_count": 1993, "proposed_fields_satisfied": true}`.
- Corpus basis: tests/results/HITL-3/Batch-M/materialisations-f/model-a/corpus-m54f.jsonl and model-b/corpus-m54f.jsonl — 336 rows each; every row carries `raw_summary` (`response_chars`, `thinking_chars`, `done_reason`, `prompt_eval_count`, `eval_count`), `parameters` (`temperature`, `max_tokens`), and the full `output` text; 0/336 rows missing `done_reason`, 0/336 missing output text (both models). Pairing verified at row 0: F-3 rows['a'][0] ≡ ledger row 0 (adversarial_critic@Q1 — stop / 517 / 1993 / 1024).
- Basis selection: the F-3 validation was derived from the **F corpus** (budget 1024), not the E corpus — E-ledger row 0 is adversarial_critic@Q1 with `max_tokens: 512`, `done_reason: "length"`, `eval_count: 512` (tests/results/HITL-3/Batch-M/materialisations-e/model-a/corpus-m54e.jsonl row 0), which does not match the F-3 row 0. The verification therefore replays over the F corpus ledgers (the F-3 derivation source). The user-directed secondary real-output bases (D-6 corpus and materialised `response.txt` cells; session-log.md §6 N.8) remain available and are exercised by the N5/N3 suites; `response.txt` byte-identity to ledger `output` for 1008/1008 ok rows was verified in N.8.
- Verification-input note: the ledger's `raw_summary` is the bridge-recorded provider summary carried per row; the full raw ollama payload was not persisted per-row. The runtime derivation reads `done_reason` / `eval_count` / `prompt_eval_count` from the payload dict — `raw_summary` carries exactly those keys and values (recorded at the same crossing), so it is the faithful recorded stand-in for `raw_output` in the replay. Recorded here so the evidence grade is explicit (derived from recorded provider summaries, not re-executed provider calls).

### Code sites (KNOWN — all read directly this session)

- Bridge backend: chorais/chorais/providers/ollama_llm.py — `DEFAULT_COMPLETION_BUDGET = 1024` L16 (F-1 mirror comment L12–15: "mirrors the host's DEFAULT_COMPLETION_BUDGET (1024, chorais.runtime.persona_executor) as a carriage-level fallback only"); `invoke` builds the payload L41–49 with `"num_predict": int(request.parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET))` at L47; returns `ProviderResponse(..., raw_output=raw, metadata={"vendor": "ollama", "backend_kind": "llm"})` L79–85 — **no completion fields today**; loud failure paths L50–77 (`TypedProviderError` on transport failure, non-mapping payload, error body, invalid schema — no silent path).
- Response payload contract: chorais/chorais/providers/models.py — `ProviderResponse` L176–210; `__post_init__` L187–210 validates and freezes `raw_output`/`metadata` via `MappingProxyType` after serializability checks (L205–210) — additive serializable metadata keys are tolerated by construction.
- Engine mirror (untouched by N6): chorais/cognition/engine/runtime.py `_interpret_provider_response` L310–318 — `metadata = response.get("metadata")` mirrored wholesale into the provider block: `{"output": output_text, "provider": {"provider_name", "model_name", "metadata": dict(metadata) ...}}`; `raw_output` is not carried (D-M5.3-4 posture unchanged).
- Wrapper gap (the site N6 closes): chorais/chorais/runtime/persona_executor.py `_delegation_provider_response` L1004–1036 — builds the executor-facing `ProviderResponse` with `metadata={"delegated": True, "delegation_execution_id", "actor_reference", "requested_provider", "requested_model"}` from identity fields only; the envelope provider block's completion fields are not copied — this is the attachment-point-3 gap.
- In-process merge (automatic): persona_executor.py `execute` L173–177 — `provider_metadata = {"provider": ..., "model": ..., **dict(response.metadata)}` — once the backend authors the fields, the in-process path carries them without further change; `PersonaResult` L205–211.
- Budget resolution lineage: persona_executor.py L63–70 (F-1 remediation comment; `DEFAULT_COMPLETION_BUDGET = 1024` L70); `_resolve_completion_budget` L1199/L1298; budget log line L159–167 reads `max_tokens`/`max_tokens_source` — unaffected by additive metadata carriage.
- Transport: chorais/chorais/providers/ollama_runtime_transport.py — `__call__` L85–99 applies the ratified pattern; `options.setdefault("num_predict", DEFAULT_COMPLETION_BUDGET)` L97 is a no-op on the backend path (invoke always sets `num_predict` explicitly, L47).
- Token accounting (unaffected): chorais/chorais/execution/provider/execution_runtime.py `_record_token_usage` L254–275 reads `provider_metadata.get("tokens_in"/"tokens_out")` and `raw.usage.{prompt_tokens, completion_tokens}` — different keys/namespace; additive carriage changes nothing.
- Classifier (reuse source): chorais/chorais/runtime/structured_consumption.py `classify_output(text, done_reason=None)` L139–181 — F-2 container taxonomy port ("json", "json-truncated", "json-malformed", "markdown-labelled", "markdown-light", "prose"); `done_reason` enables the json-truncated distinction; returns dict with `"container"` key plus observational sub-fields. Fidelity caveat docstring L36–40: "Consumers without provider raw summaries classify truncated bodies as `json-malformed`; the distinction is unavailable without `done_reason`" — closed consumer-side by done_reason carriage.
- N3 posture note (amendment required, §8 D2): structured_consumption.py module docstring L8: "Nothing on the certified execution path imports this module." — N6's backend-side classifier reuse changes this statement; amended minimally and disclosed (mutation record §12).
- Import-direction precedent: chorais/chorais/providers/ollama_llm.py L7 imports `chorais.runtime.errors` — providers→runtime import direction already exists on the certified path.

### Regression safety (KNOWN — verified this session; one handoff claim falsified)

- S3 golden + integration + dark: `provider_metadata` assertions are key-lookups (`result.provider_metadata["delegated"]`, `["actor_reference"]`, `["delegation_execution_id"]`, `["requested_provider"]`) or absence checks (`"delegated" not in result.provider_metadata`) — additive-safe. Locators: tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py L238–241, L259–260, L287, L323, L385, L421–422; tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py L238–318; tests/dark/test_hitl_3_batch_m_s3_delegation_dark.py L315–362.
- S4 golden: key-lookups only (tests/golden/test_hitl_3_batch_m_s4_determinism_identity_golden.py L260–425) — additive-safe.
- S4 integration L284–292 — **exact-shape assertion** `assert set(result.provider_metadata) == {7 identity keys}`. Disclosure: the compaction handoff asserted "grep of integration/dark for exact-shape metadata assertions found no matches"; direct read falsifies that claim — this exact-shape assertion exists and is the only one repo-wide (verified by repo-wide grep `set(.*provider_metadata) ==` → single match). It remains safe because the crossing in that test resolves the stub `_RuntimeProviderBackend` (tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py L95–118: `metadata={"deterministic": True}`, no completion sources) — **absence semantics keep the shape unchanged**. The assertion becomes a positive regression guard for absence semantics: any future backend that authors fields without sources would fail this test.
- S4 dark envelope `replay_metadata` assertions (tests/dark/test_hitl_3_batch_m_s4_determinism_identity_dark.py L253–280) and S4 integration envelope assertions (L266–273) — envelope carriage identity, untouched by metadata additions (engine mirror is wholesale for `metadata`, and N6 does not touch `replay_metadata`).
- No runtime consumer reads the new field names from metadata (repo-wide grep over chorais/runtime/, chorais/execution/, chorais/providers/, cognition/engine/ for `done_reason|completion_tokens|completion_budget|prompt_eval_count|container_type|completion_status` — matches only in the N3/N4/N5 consumer-side modules' function parameters (output_conformance.py L330–344; parsing_robustness.py L249–261), the token-usage `usage.completion_tokens` raw-usage namespace (provider_runtime.py L234; execution_runtime.py L263), and the budget-resolution comments — no coupling to metadata carriage).
- N2 ingress log line (persona_executor.py L178–185) reads `delegated`/`actor_reference`/`delegation_execution_id` — unaffected.

### Inference (INFERRED — reasoning stated)

- The delegated golden will prove the full carriage chain end-to-end (backend metadata → transport deepcopy → engine mirror → wrapper merge → `PersonaResult.provider_metadata`); each hop is verified at source (above), but the end-to-end assertion is the evidence, not the chain reading (evidence-over-momentum).
- Absence semantics imply the S4-integration exact-shape test and S3 absence tests remain green without modification — verified reasoning above; confirmed by the regression run (§10).
- The in-process path (execute L173–177) carries the fields automatically once the backend authors them — same carriage authority bounds this surface (the fields are observational regardless of path).

### Unknowns (UNKNOWN)

- Whether any surface outside the audited suites pins exact metadata shapes in a way the regression run would not catch — narrowed to UNKNOWN-but-tested: the repo-wide grep found one exact-shape assertion (S4 integration L284, safe via absence semantics) and the declared regression scope re-runs all nine Batch M certified-surface files plus the Batch N suites; residual risk is disclosed rather than assumed zero.

### Implementation (work session N.10, KNOWN)

- Derivation module — `chorais/chorais/providers/completion_handoff.py` NEW: `COMPLETION_METADATA_FIELDS` (the validated seven-field family, contract order; single source of truth for carriage and consumer-side validation) and `derive_completion_metadata(*, raw_output, output_text, budget_sent)` — pure and deterministic; emits only fields whose sources exist (absence semantics, never fabricated); `failed` never emitted (reserved; loud failures raise — contract §3/§7); `container_type` via the shared F-2 classifier `chorais.runtime.structured_consumption.classify_output` (single source of truth; FM-13 reuse, not re-implementation); emission order follows the family tuple.
- Bridge carriage — `chorais/chorais/providers/ollama_llm.py`: budget extracted once (`budget_sent = int(request.parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET))`) so the wire `num_predict` and the metadata `completion_budget` share one source; the derivation result is merged into the carriage metadata alongside `vendor`/`backend_kind` (attachment point 1). No other backend touched (absence semantics by construction).
- Wrapper merge (attachment point 3) — `chorais/chorais/runtime/persona_executor.py` `_delegation_provider_response`: copies the present `COMPLETION_METADATA_FIELDS` from the envelope provider block (`outputs["provider"]["metadata"]`, mirrored wholesale by the engine) into the executor-facing metadata; Chorais-assigned identity fields win on collision (disjoint sets); docstring documents the merge and the absence semantics. The in-process path needs no change (`execute` L173–177 already merges `response.metadata`). Engine untouched.
- N3 posture-note amendment (§8 D2) — `chorais/chorais/runtime/structured_consumption.py` module docstring posture sentence amended from "Nothing on the certified execution path imports this module." to record the N6 import direction (the completion-handoff derivation imports `classify_output` to author the observational `container_type` field; the module's own functions remain observational and never enforced). Minimal, disclosed documentation-only amendment; no executable statement changed (mutation record §12).
- System contract record — conversation_history/HITL-3/Batch-N/response-handoff-contract.md NEW (§1–§10): field family, ownership classes, derivation rules, attachment surfaces, absence semantics, behavioural neutrality, failure paths, out-of-scope, consumer contract, verification basis. `-contract.md` suffix applies (module-backed; C6).

### Validation (work session N.10, KNOWN — all executed and evidenced)

- N6 suite — `chorais/tests/test_hitl_3_batch_n_n6_handoff_contract.py` NEW (25 tests; N1 harness precedent): derivation contract (full family in contract order; truncation classification; json-truncated container; provider-verbatim fields never rewritten; absence semantics — no fabrication; `failed` never emitted; thinking channel does not pollute the family; purity/determinism; family tuple parity incl. `budget_source` exclusion); bridge carriage (family authored alongside identity metadata; wire `num_predict` ≡ `completion_budget` single source; authorised default budget; source-less payload carries no fields; transport failure and error-body payload loud); delegated golden through the production transport (full family at `result.provider_metadata` with exact values incl. `completion_budget == 128` and `container_type == "json-truncated"` from a truncated JSON body; governance carriage and wire pattern unchanged; complete-crossing variant); absence semantics end-to-end (source-less stub crossing carries no family; **positive guard reproducing the S4-integration exact-shape assertion** L284–292); consumer-producer contract (carried `done_reason` reproduces the carried `container_type` across the F-2 taxonomy; json-truncated distinction now available consumer-side — closing the F-2 fidelity caveat; `conform_output`/`robustness_report` consume the carried `done_reason`; truncation state readable from metadata alone); dark (delegated-chain transport failure loud, `__cause__` preserved); **live network-gated crossing — EXECUTED** (endpoint reachable; real payload fidelity: `done_reason` verbatim vs `raw_output`, derived fields agree, budget 128, container parity consumer-side). Result: **25 passed, 0 failed** → tests/results/HITL-3/Batch-N/n6-handoff-contract-pytest.txt.
- Regression (declared scope, §11) — nine Batch M certified-surface files (S3 golden/integration/dark; S4 golden/integration/dark; m5s2; m5s3; s6) + Batch N suites N1–N6: **316 passed, 0 failed** → tests/results/HITL-3/Batch-N/n6-regression-pytest.txt. The S4-integration exact-shape assertion held (absence semantics — §7 Regression safety); no certified-surface assertion required modification.
- Certified-surface cross-check (standing pattern) — N2 governance-ingress suite re-run: **6/6 passed** → tests/results/HITL-3/Batch-N/n6-session-n2-crosscheck-pytest.txt.
- Verification against Batch M design outputs (O5) — tests/results/HITL-3/Batch-N/n6-handoff-derivation.py (read-only replay of the runtime derivation over the F-3 corpus basis): **672/672 rows all-fields-match; 4704/4704 field checks; 0 mismatches; coverage 1.0** on both models → n6-handoff-derivation-evidence.json (generated from the recorded run, FM-16; input sha256s recorded) + transcript n6-handoff-derivation-output.txt.
- Suite-engineering disclosure (N-S6): three test-side defects were caught by the first suite run and corrected before any evidence was recorded — (1) the harness's custom-poster path did not share the wire-call capture list (poster closure recorded elsewhere); (2) one fixture used the common markdown label style (`**Label:**`) where the F-2 classifier convention is the corpus style (`**label**:` — colon outside the markers; the recorded N3/N5 corpus-style friction, second instance); (3) one test asserted `completion_tokens < completion_budget` where the design semantics are budget-vs-actual comparability (actual >= budget at exhaustion). Module and runtime code unchanged by these corrections; suite green on re-run.

## 8. Decisions

### D1 — Runtime container_type classifier (RESOLVED BY CHARTER AUTHORITY)

Decision: the validated design's §6.1 implementation-tranche decision — "Attaching `container_type` at runtime requires a small deterministic host classifier (or deferral of the field). Implementation tranche decision." — is resolved as: **implement at runtime, reusing the N3/F-2 classifier** (`classify_output`, structured_consumption.py L139–181) as the single source of truth for the F-2 container taxonomy; the field is NOT deferred.

Reasoning: (a) the classifier exists, is pure and deterministic, and its taxonomy is the recorded F-2 empirical base already validated against the corpus (N3 oracle replay; N5 machine-oracle replay); re-implementing it would violate derivation-provenance reuse (FM-13) and acceptance-oracle precedence (FM-4); (b) deferring would leave the seven-field family incomplete against the validated design for no evidenced benefit; (c) the import direction providers→runtime has precedent on the certified path (ollama_llm.py L7).

Consequence (D2): the N3 module docstring posture statement "Nothing on the certified execution path imports this module" becomes stale — see D2.

- Authority: charter N6 ("implementation of the validated handoff contract") + A1 lift (N6 scope) + A3 ("APPROVED within Batch N scope") — the design doc explicitly delegates this decision to the implementation tranche.
- Date: 2026-10-07.

### D2 — N3 posture-note amendment (RESOLVED BY CHARTER AUTHORITY)

Decision: the module docstring posture sentence in structured_consumption.py (L8) is amended minimally to record the new import direction — the N6 backend derives `container_type` observationally via the shared classifier; the observational/never-enforced posture of the module itself is unchanged. The exact amendment text and the mutation record are captured in §12 and session-log.md §6 N.10.

Reasoning: unlike the N7 D2 skeleton-docstring drift (pre-existing drift whose disposition was explicitly reserved to reconciliation — session-log.md §6 N.9 rulings), this staleness would be **introduced by N6 execution itself**; knowingly creating recorded drift during execution is contrary to the inherited constraint "specification drift must be surfaced" and N-S6 (no silent contradictions). A minimal, disclosed amendment keeps the record truthful at the moment the import lands. The amendment is documentation-only (docstring); no executable statement of the module changes.

- Authority: same grant basis as D1 (the amendment is a direct, necessary consequence of the authorised classifier reuse).
- Date: 2026-10-07.

### D3 — budget_source deferral stands (RESOLVED BY VALIDATED DESIGN)

`budget_source` is not carried (F-3 §5 L81 DEFER; §5 Non-Goals). Resolved by the validated design; no execution authority consumed.

Open decisions: none at authoring time. §12 records any decision-state changes made during execution.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Behavioural-effect boundary — additive carriage changes certified-surface payload shapes (envelope provider block; result provider_metadata) | DISPOSITIONED BY AUTHORITY | The carriage IS the validated contract's specified effect; authority = charter N6 + A1 (N6 scope only) + A3 (§2); neutrality constraint binding (§5) |
| R2 | Certified-surface regression from additive keys | RESOLVED (regression-verified) | §7 Regression safety: exact-shape census (one, safe via absence semantics — handoff claim falsified and disclosed); regression run 316/316 across the declared scope incl. the S4-integration exact-shape assertion and all N-suite compositions; N2 crosscheck 6/6 |
| R3 | N3 posture contradiction (certified-path import of the N3 module) | RESOLVED BY DISCLOSED AMENDMENT | §8 D2 — minimal docstring amendment + mutation record; executable posture unchanged |
| R4 | Non-Ollama backends lack completion sources | RESOLVED BY ABSENCE SEMANTICS | Sources exist only on the Ollama generate payload (§7 Code sites); derivation emits fields only when sources exist (never fabrication, N-S8); absence asserted by tests; S4-integration exact-shape test guards the source-less shape (§7) |
| R5 | Verification-basis correctness (rows-dict shape; F vs E corpus selection) | RESOLVED (shapes verified) | §7 Evidence corpus — rows dict keyed a/b; F corpus is the F-3 derivation source (E-ledger row-0 mismatch documented); pairing checked at row 0 |
| R6 | Contract-record classification (suffix discipline) | RESOLVED | `-contract.md` suffix applies — module-backed system contract (C6; FM-22; contrast N7's planning record) |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Completion-derivation module (chorais/chorais/providers/completion_handoff.py) — pure deterministic `derive_completion_metadata`; `COMPLETION_METADATA_FIELDS` single source of truth | Reviewed against the validated field family (§2, §4); absence semantics asserted by tests |
| O2 | Bridge carriage (ollama_llm.py metadata authoring) | Backend unit tests incl. complete / truncated / thinking-channel payloads and absence tolerance |
| O3 | Envelope + result-surface carriage (wrapper merge; engine untouched) | Delegated-chain golden asserting the full family at `result.provider_metadata`; budget-128 variant asserting `completion_budget == 128` |
| O4 | System contract record (conversation_history/HITL-3/Batch-N/response-handoff-contract.md) | Content parity reviewed against the implemented module (field family, ownership classes, derivations, attachment surfaces, absence semantics, neutrality, "failed" reservation, out-of-scope) |
| O5 | Verification against Batch M design outputs | tests/results/HITL-3/Batch-N/n6-handoff-derivation.py → n6-handoff-derivation-evidence.json + transcript; 672/672-row replay parity against the validated oracle |
| O6 | Consumer-producer contract validation | Tests feeding `provider_metadata.done_reason` into `classify_output`/`conform_output` — carried classification reproduced; json-truncated distinction available consumer-side |
| O7 | Validation + regression evidence | N6 suite 25/25 (incl. EXECUTED live crossing) → n6-handoff-contract-pytest.txt; regression 316/316 → n6-regression-pytest.txt; N2 crosscheck 6/6 → n6-session-n2-crosscheck-pytest.txt |

Verification outcomes (work session N.10): O1 delivered (`completion_handoff.py` — family tuple + pure derivation; reviewed against the validated field family); O2 delivered (backend authors the family; wire/metadata budget single source; absence + loud-failure tests); O3 delivered (delegated golden asserts the full family at `provider_metadata` incl. budget-128 and json-truncated variants; engine untouched); O4 delivered (`response-handoff-contract.md` §1–§10, content parity reviewed against the module); O5 delivered (672/672 rows, 4704/4704 field checks, 0 mismatches, coverage 1.0 → n6-handoff-derivation-evidence.json + transcript); O6 delivered (consumer-producer tests: carried-classification reproduction, json-truncated distinction consumer-side, N4/N5 pipeline consumption of carried `done_reason`); O7 delivered (evidence files listed above).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (N-S1, N-R7).
- Real-wired tests preferred (N-S5): the delegated golden exercises the real transport/bridge/executor chain with an injected poster (N1/N2 harness precedent); no live provider crossing is required by the charter deliverables — the 672-row recorded corpus is the verification basis for O5 (user-authorized Batch M corpus basis; session-log.md §6 N.8). Any live run performed is additional, network-gated, and disclosed (FM-12/FM-14 lineage).
- Every claim cites `<artefact path> <locator>`, verified at point of use (N-S6; FM-20 — never derived from search block ranges).
- Evidence artefacts recording counts are generated from recorded execution outputs, never hand-typed (FM-16).
- Regression scope (declared, justified, recorded): the Batch M nine-file certified-surface set (S3 golden/integration/dark, S4 golden/integration/dark, m5s2, m5s3, s6 — 119 tests; N2/N1 precedent) because N6 touches the certified delegated/response surfaces; the Batch N suites N1–N5 (transport, ingress, consumption, conformance, robustness) because N6 composes with their surfaces (consumer-producer validation); the N6 suite itself; the N2 governance-ingress cross-check (6/6, standing pattern). Justification: carriage is additive across the whole delegated chain; the scope covers every surface the chain reaches. Invocation note: `python -m pytest` is required for tests/golden|integration|dark (non-package dirs; FM-9).
- Session narrative → session-log.md §6; governance state → this unit; contract → response-handoff-contract.md.
- No commits without explicit user direction (N-S4).

## 12. Session Linkage and Mutation Record

- Work session N.10 (2026-10-07, per system clock): compaction-handoff resumption; freeze integrity re-verified before any record mutation (all four SHA-256 hashes match FUGUE_BASELINE.md §Freeze Integrity Baseline L32–35; evidence recorded in session-log.md §6 N.10). Evidence recovery completed and source-verified (§7); two evidence-shape blockers from the handoff resolved (rows-dict shape; corpus-basis selection — F not E); one handoff claim falsified by direct read and disclosed (S4 integration L284 exact-shape assertion — §7 Regression safety); this unit authored (status ACTIVE; opening record — preserved under append discipline, FM-18). Runtime code not yet mutated; no results created; no commits (N-S4).
- Mutation record (work-model §8): what — this unit authored in full (§1–§12); §8 D1/D2/D3 dispositions recorded. Why — charter N6 execution under the frozen baseline. Authority — charter N6 + A1 (N6 scope only) + A3 "APPROVED within Batch N scope" (§2). Evidence — §7; session-log.md §6 N.10.
- Unit status: ACTIVE (implementation and validation in progress; not moved to COMPLETE; not moved to RECONCILED). Completion evidence, output dispositions (§10), and the completion mutation record are appended below on completion — records append, never replace (FM-18).
- Work session N.10 (2026-10-07, same session — completion): N6 implemented and validated under the charter/A1/A3 authority. What — §7 implementation + validation evidence added; §9 R2 MITIGATED → RESOLVED (regression-verified); §10 O1–O7 dispositioned delivered; status ACTIVE → COMPLETE. Why — authorised implementation executed and evidenced. Authority — charter N6 + A1 lift ("no handoff-contract implementation / Scope: Batch N N6 scope only") + A3 ("Handoff contract APPROVED within Batch N scope") (§2). Evidence — tests/results/HITL-3/Batch-N/n6-handoff-contract-pytest.txt (25 passed incl. live); n6-regression-pytest.txt (316 passed); n6-session-n2-crosscheck-pytest.txt (6/6); n6-handoff-derivation-evidence.json + n6-handoff-derivation-output.txt (672/672, coverage 1.0); response-handoff-contract.md; session-log.md §6 N.10.
- Mutation record (work-model §8 — completion): what — module `chorais/providers/completion_handoff.py` created; `chorais/providers/ollama_llm.py` budget extraction + metadata authoring; `chorais/runtime/persona_executor.py` wrapper merge (attachment point 3); `chorais/runtime/structured_consumption.py` docstring posture-note amendment (§8 D2 — minimal, disclosed; documentation-only); contract record created; suite + derivation script + evidence files created. Why — charter N6 deliverables (implement the validated contract; verify against Batch M design outputs; consumer-producer validation). Authority — charter N6 + A1 (N6 scope only) + A3 (§2); behavioural-effect boundary dispositioned there. Evidence — the files cited in the completion record above.
- RECONCILED not attempted (2026-10-07, honest disposition): the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3) and the R4/R5-shaped residual disclosures (§7 Unknowns) are reconciliation-stage material — forcing the transition would violate the work-model closure rule (§11). Recorded as a methodology observation in N6_PROCESS_REPORT.md.