# Work Unit — N4 — Output Conformance

Status: COMPLETE (2026-10-07, work session N.7 — per system clock; reconciliation pending — assigned by fugue-reconcile at tranche close-out; opened under the frozen Batch N baseline, Directive 1)
Unit ID: N4 (charter work-unit ID; fourth unit executed under work-model v1.0)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N4-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-07 (work session N.7 — per system clock)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N4 — Output Conformance |
| Charter origin | Charter addition (2026-10-06) — no predecessor routing (DECOR.md Routed DECOR Items L68) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-07, session N.7 — per system clock; reconciliation pending) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N4-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.7 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N4 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L99; cross-verified DECOR.md Work Units L35):

> **N4 — Output Conformance**. Deliver: output normalisation; contract conformance; governance metadata conformance; structured-response guarantees; malformed-response handling; conformance testing. Success question: "Can production cognition outputs be trusted and consumed predictably?"

### DECOR routing (KNOWN)

DECOR routed row (verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L68):

```text
| Charter (2026-10-06) — no predecessor routing | N4 Output Conformance | N4 | Adopted (charter addition) |
```

### No A3 precondition grant applies (KNOWN — reasoning stated)

The five A3 precondition decisions captured at tranche opening were: production transport wiring; governance ingress writer; structured consumption; handoff contract; cluster materialisation scope (session-log.md §3 L66–74; .fugue/state/active-tranche.md A3). N4 is not among them. Fact: N4 has no predecessor routing (DECOR.md L68) and therefore no Batch M close-out entry precondition to disposition (the precondition table, session-log.md §3 L66–74, derives entirely from routed predecessor items). Inference: N4's authority derives from the charter adopted verbatim per A2 plus the A2 binding context; no separate A3 grant exists or is required for the unit to proceed. Precedent: charter-added units enter execution on charter authority; N3's posture resolution was likewise evidence-derived with no additional authority event (N3-work-unit.md §2).

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### Posture resolution (INFERRED — reasoning stated)

The conformance posture adopted by this unit is evidence-derived:

1. **Consumer-side observational conformance layer.** The unit delivers a standalone Chorais-side conformance module + consumer-facing contract + validation suite; nothing on the certified execution path imports the module. Reasoning: F-2 established the runtime consumes provider output as opaque text with no runtime parser (tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L5–6); the N3 adoption surface explicitly deferred conformance to this unit ("Conformance baselines over corpora are N4 deliverables", conversation_history/HITL-3/Batch-N/structured-consumption-contract.md §6 L113; N3 module docstring, chorais/chorais/runtime/structured_consumption.py L18–19); conformance is annotated, never enforced (ruling C-2, tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899); a consumer-side surface changes no certified behaviour, so no behavioural-effect authority is consumed (work-model §9; session-log.md §5 L235). Precedent: N3 consumer-side baseline (N3-work-unit.md §2 Posture resolution item 4).
2. **Output normalisation is pinned as-observed, not rewritten.** The two normalisation sites (`PersonaExecutor._normalize_response`, chorais/chorais/runtime/persona_executor.py L1226–1239; `provider_runtime._normalize_response`, chorais/chorais/runtime/provider_runtime.py L192–220) and the D-M5.3 output contract (cognition/engine/runtime.py L279–318) are Batch-M-certified surfaces. The unit delivers a canonical consumer-side reference implementation of the as-observed semantics plus equivalence checking and contract documentation; it does not modify either site. Reasoning: rewriting normalisation on a certified surface alters runtime behaviour and requires prior authority (session-log.md §5 L235; work-model §9); the session instruction "do not consume authority for any non-essential extension of scope" binds this unit. A runtime-normalisation fork is recorded OPEN (§8).
3. **Governance metadata conformance is carriage-chain conformance.** The charter deliverable is evidenced by verifying the governance derivation chain end-to-end (N.3-established chain, session-log.md §6 N.3 L358–360) over the delegated harness: envelope authoring (N2 writer), X.9 gate firings and session-log lines, artefact `governance_contract` carriage, CR-08 loud refusal of ungoverned execution — without mutating any element of the chain. Reasoning: governance metadata survives end-to-end processing per the tranche success criterion (session-log.md §4 Governance Materialisation); response-side governance outcomes are empty on the provider-backed path (cognition/engine/runtime.py L247–248), so carriage — not response outcomes — is the conformance surface.
4. **Malformed-response handling is dark-path conformance.** Batch M established loud-failure precedents (m5s3 dark tests, tests/test_hitl_3_batch_m_m5s3_provider_execution.py L683–759); the unit verifies those semantics hold and documents them, and classifies malformed bodies consumer-side via the N3 taxonomy (json-malformed / json-truncated). No new failure-mode policy is introduced (that would be N5 recovery scope).

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 L25 Charter provenance row).

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N4 — deliver: output normalisation; contract conformance; governance metadata conformance; structured-response guarantees; malformed-response handling; conformance testing (charter addition) | session-log.md §4 L99 (charter adopted verbatim per A2); DECOR.md L35 |
| DECOR | DECOR-X.9.1 routed row "Charter (2026-10-06) — no predecessor routing \| N4 Output Conformance \| Adopted (charter addition)"; rulings N-R2 (scope), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L68 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N4-work-unit.md |
| Evidence | Evidence Recovered (§7); validation outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Output normalisation.
- Contract conformance.
- Governance metadata conformance.
- Structured-response guarantees.
- Malformed-response handling.
- Conformance testing.

In tranche terms: give consumers a deterministic, observational conformance surface over production cognition outputs — normalisation semantics pinned as-observed, the D-M5.3 response contract checked, governance carriage verified end-to-end, malformed behaviour documented and dark-verified — so that the success question ("Can production cognition outputs be trusted and consumed predictably?") is answered with evidence, while the Batch M behavioural surface remains untouched.

Planned delivered form:

1. **Output normalisation** — `chorais/runtime/output_conformance.py`: a canonical consumer-side reference for the as-observed normalisation semantics (in-process: str passthrough; dict → first str among `output`/`text`/`result`; else canonical JSON `json.dumps(..., sort_keys=True)`; list → canonical JSON; None → ""; else str — persona_executor.py L1226–1239) plus normalisation-equivalence reporting between a raw structured value and its normalised string.
2. **Contract conformance** — (a) provider-response contract shape checking against the D-M5.3 output contract (cognition/engine/runtime.py L279–318: `{"output": str, "provider": {"provider_name": non-empty str, "model_name": str|None, "metadata": dict}}`, loud validation M-S9); (b) declared-field conformance baselines over the Batch M F corpus, adopting the exact Batch M derivation (per-(persona, scenario) D-6 IO contract → declared fields → M.5.4.B classification via the N3 `classify_field`) with the recorded oracle (tests/results/HITL-3/Batch-M/materialisations-f/conformance-m54f.json `models` counts).
3. **Governance metadata conformance** — envelope conformance against the canonical context family (`X9_CONTEXT_ENVELOPE_FIELDS`, chorais/chorais/governance_metadata_family.py L65–70) and delegated-harness carriage checks replicating the governance derivation chain, plus dark tests proving the CR-08 loud refusal (m5s3 precedent).
4. **Structured-response guarantees** — documented guarantees/non-guarantees in the contract artefact: conformance-layer totality, determinism, non-enforcement; runtime loud-failure semantics for malformed responses and ungoverned execution.
5. **Malformed-response handling** — dark-path validation (malformed dict backend, backend failure, ungoverned context refusal, allowlist mismatch) and consumer-side malformed classification (json-malformed / json-truncated via the N3 taxonomy).
6. **Conformance testing** — `tests/test_hitl_3_batch_n_n4_output_conformance.py` (real-wired; dark malformed paths; governance carriage; declared-field corpus replay vs the recorded oracle; determinism/totality); results under `tests/results/HITL-3/Batch-N/`.
7. **Consumer-facing contract** — `conversation_history/HITL-3/Batch-N/output-conformance-contract.md` (`-contract.md` suffix per N-R7).

## 5. Non-Goals

- No N5 scope: no parser resilience work, no recovery behaviour, no repair-extraction — the balance-aware repair probe remains observational-only and never used to extract or recover (chorais/chorais/runtime/structured_consumption.py L104–109 docstring; N3 non-goal, session-log.md §4 L101).
- No N3 scope: no new extraction semantics — the N3 module is consumed read-only through its public API.
- No runtime mutation: no change to either normalisation site, the D-M5.3 engine contract, the CR-08 gate, either X.9 gate, `PersonaResult`/`provider_metadata` shape, or any Batch-M-certified surface — any such change requires prior authority (§8; work-model §9; session-log.md §5 L235).
- No new governance authoring posture: the N.2 ruling ("Opt-in at the production-decorated seam") is not extended; no authoring onto previously ungoverned paths.
- No enforcement: conformance is annotated, never enforced — it never gates, blocks, rejects, or alters execution output (ruling C-2, tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899).
- No cluster cognition work; activation NOT APPROVED (A3; N-R3).
- No ADR-RX-01 implementation — standing pause CARRIED FORWARD (A1).
- No memory-output integration (CR-17 / DP-3) — deferred.
- No placement under docs/architecture/, docs/design/, docs/adr/ — approval-gated (N-R7).
- No re-certification of Batch M deliverables (charter non-goal).

## 6. Constraints

| # | Constraint | Source (cited) |
|---|---|---|
| C1 | Governance inherited constraints: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements | session-log.md §4 Inherited Constraints (binding per N-R5) |
| C2 | Operational standing rules: full-suite discipline (N-S1); real-wired tests (N-S5); conflict surfacing (N-S6); pause-and-ask (N-S7); no speculative implementation (N-S8); no unsolicited commits (N-S4) | session-log.md §2 L48–55 |
| C3 | Placement: programme records conversation_history/HITL-3/Batch-N/; results tests/results/HITL-3/Batch-N/; system contracts carry the `-contract.md` suffix | N-R7 (session-log.md §2 L42); repository convention |
| C4 | R-D6-0 / DP-D7-2 behavioural-effect boundary — changes altering runtime behaviour on Batch-M-certified surfaces require authority before implementation — NOT consumed by this unit (§8 governs any future runtime-normalisation fork) | session-log.md §5 L235; work-model §9 |
| C5 | Standing pause: "no ADR-RX-01 implementation" — CARRIED FORWARD | A1 (session-log.md §5 L185–190); pause source conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 |
| C6 | Observational-only conformance (ruling C-2 — never enforced): conformance reporting never gates, blocks, rejects, or alters execution output | tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899 |
| C7 | Determinism: conformance functions are pure functions of their inputs; sorted-key outputs; no wall-clock, no randomness | F-2 methodology fidelity; charter preservation of Determinism (session-log.md §1 L23) |
| C8 | Frozen baseline (Directive 1): Governance Core / DECOR Model / Work Model / Execution Model files are not modified during Batch N; methodology observations are FM items in FUGUE_BASELINE.md only | FUGUE_BASELINE.md §Freeze Integrity Baseline; session-log.md header L6 |
| C9 | Methodology separation (Methodology Separation Directive v1.0): N4 is a charter work unit; methodology findings are FM items, never work units; reconciliation remains a tranche-level activity | session-log.md header L6; Methodology Separation Directive |

## 7. Evidence Recovered

### Identity and routing (KNOWN)

- DECOR routed row: "Charter (2026-10-06) — no predecessor routing \| N4 Output Conformance \| N4 \| Adopted (charter addition)" — verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L68 (this session).
- Charter unit listing — DECOR.md Work Units L35; session-log.md §4 L99 — verified this session.
- N5 boundary: "N5 — Parsing Robustness. Deliver: parser resilience; recovery behaviour; ..." — DECOR.md L36; session-log.md §4 L101.

### Normalisation sites (KNOWN — verified at source, this session)

- In-process normalisation: `PersonaExecutor._normalize_response` — chorais/chorais/runtime/persona_executor.py L1226–1239: str passthrough; dict → first str among keys `output`/`text`/`result`, else `json.dumps(response, sort_keys=True)` (note: no `default=str` — asymmetry with the delegation convention recorded as R5); list → `json.dumps(..., sort_keys=True)`; None → `""`; else `str(response)`.
- Provider-side normalisation: `provider_runtime._normalize_response` (module-level) — chorais/chorais/runtime/provider_runtime.py L192–220: `ProviderResponse` passthrough; dict → `output` key (then `text`), else `ProviderMalformedResponseRuntimeError`("...malformed response without string output"); non-dict → `ProviderMalformedResponseRuntimeError`("...unsupported response type"); `raw`/`provider_metadata` handling L206–216.
- `ProviderMalformedResponseRuntimeError` — chorais/chorais/runtime/errors.py L473–483 (subclass of `ProviderRuntimeError`).
- Delegated response assembly: `_delegation_provider_response` — chorais/chorais/runtime/persona_executor.py L1004–1036: `outputs['output']` string when present, else canonical JSON `json.dumps(..., sort_keys=True, default=str)` (L1021–1023, verified session N.7 evidence batch 1); wraps into `ProviderResponse` with `raw_output={"delegation_response": ...}` and delegation metadata.
- Mode B transport-less branch — cognition/engine/runtime.py L264–277: outputs = `result.output_payload` verbatim; `governance_outcomes = result.metadata.get("governance", {})`; `replay_metadata` D-8 echo (verified session N.7 evidence batch 1).
- D-M5.3 output contract: `_interpret_provider_response` — cognition/engine/runtime.py L279–318: `{"output": <str>, "provider": {"provider_name": str (non-empty, loud), "model_name": str|None, "metadata": dict}}`; loud shape validation TypeError/ValueError (M-S9) (verified session N.7 evidence batch 1).

Locator drift disclosed (N-S6): the F-2 md cites persona_executor normalisation at L1182–1195 (structured-consumption-m54f.md L12); current source is L1226–1239 (verified 2026-10-07). Same drift class N3 recorded (N3-work-unit.md §7); cite-the-current-source rule applied.

### Dark precedents (KNOWN — verified at source, this session)

- `TestDarkProviderExecution` — tests/test_hitl_3_batch_m_m5s3_provider_execution.py L683–699 (section header "Dark: provider absence, backend failure, malformed responses, CR-08" L683–687).
- `test_backend_failure_surfaces_loudly` — L702–720 (`RuntimeError("provider exploded")` → `PersonaExecutionError` with `__cause__`).
- `test_malformed_provider_response_fails_loudly` — L722–742: dict backend `{"output": "not-a-ProviderResponse"}` violating the typed contract (strict_response gate) → `PersonaExecutionError` "Cognition delegation failed" with `__cause__` not None.
- `test_ungoverned_context_refuses_delegated_provider_execution` — L744–759: ungoverned context (metadata={}) → `PersonaExecutionError` "refusing to execute ungoverned"; `hub.runtime_backend.call_count == 0`; CR-08 tranche-critical comment L750–753.
- `test_governance_allowlist_mismatch_blocks_before_provider` — L761–775+ (allowlist `["other-provider"]` blocked before provider).

### Governance carriage chain (KNOWN — verified at source / per N.3 record)

- `PersonaResult` — chorais/chorais/runtime/persona_executor.py L73–79 (output str; provider_metadata dict; logs).
- `provider_metadata` construction — persona_executor.py `execute()` L172–177: `{"provider": provider_name, "model": model_name, **dict(response.metadata)}`; delegated log lines L178–187.
- Governance derivation chain (single derivation, two consumers — D-5): context.metadata["governanceMetadata"] → `_build_x9_persona_provider_metadata` (persona_executor.py L1045–1067) → persona X.9 gate (L379–388) + `DelegationRequest.governance_metadata` (L698; `governance_metadata=self._build_x9_persona_provider_metadata(context)` verified L742) → cognition artefact `metadata.governance.governance_contract` (cognition/engine/runtime.py L447–469; read verified L449–452) → CR-08 carriage check (persona_executor.py L832–847) → provider invocation carriage (L897–906) → provider X.9 gate (provider_runtime.py L248–257; derivation L33–62). Chain established in session N.3 (session-log.md §6 N.3 L358–360); key locators re-verified this session.
- N2 ingress writer — persona_executor.py writer block L520–544 (authors `context.metadata["governanceMetadata"]` only when absent; logs `persona.governance_ingress.authored fields=…`; delegated path only) + `_authored_governance_decoration` L628–644 (session-log.md §6 N.3 L364–368).
- Canonical envelope family — `X9_CONTEXT_ENVELOPE_FIELDS = ("governance_schema_version", "governanceId", "governance_profile_id", "posture_ref")` — chorais/chorais/governance_metadata_family.py L65–70 (verified this session); `build_context_governance_envelope` L87–91 projects non-empty decoration values (N2 record: returns None without an authoritative `governance_schema_version` so the CR-08 refusal stays loud).
- X.9 session-log surface — `run_x9_gate_with_session_log` — chorais/chorais/execution/x9_enforcement_runtime.py L36–89: canonical decision + session-log append carrying `metadata_snapshot`, `trace_envelope_ref`, `replay_oracle_ref`.
- Response-side governance outcomes are `{}` on the provider-backed path — cognition/engine/runtime.py L247–248 (verified session N.7 evidence batch 1). Governance-metadata conformance evidence therefore lives in request/transport carriage, artefact `governance_contract`, `provider_metadata`, logs and X.9 session-log lines — not in response governance outcomes (design note, R6).

### F-2 empirical base and N4 oracle (KNOWN — verified this session)

- Gap and posture: "runtime structured parser exists: **False**"; "runtime consumption: provider output as opaque text (PersonaResult.output)" — tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L5–6; declared fields "answer / confidence / reasoning_summary / metadata are declared in the materialised IO CONTRACT (output_contract) and consumed by analysis-side tooling only" — L7, L14.
- Declared-field conformance observations (the N4 oracle): model-a present=958 partial=100 absent=55; model-b present=828 partial=196 absent=89; observations 1113 each — structured-consumption-m54f.md L30–31; tests/results/HITL-3/Batch-M/materialisations-f/conformance-m54f.json `models.a` L21–41 / `models.b` L43–60.
- **Baseline-reference clarification (recorded to prevent mis-citation):** the conformance-m54f.md L3 header line "D-6 accepted baseline totals: {present: 827, partial: 178, absent: 108}" is the D-6 baseline reference point (`d6_baseline`, conformance-m54f.json L3–7, read from D6_DIR/conformance-m54d6.json totals per m5s4f-natural-completion.py L1279–1281), NOT the m54f model rows. The model rows match the JSON `models` counts. No contradiction — different scopes (comparison baseline vs observed F materialisation).
- Oracle derivation (verified this session): m5s4f-natural-completion.py `_analyse_model` — per-row D-6 IO contract load `io = D6._d6_io_contract(r["persona"], r["scenario"])`, `fields = list(io.get("fields") or {})` (L1118–1128); conformance section per field `D6._classify_field(r["output"], field, declared_type, labels=fields)` (L1155–1169); written to conformance-m54f.json (L1553–1565). Same derivation in the D-6 corpus script `_mode_analyse` — tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L1044–1054. The declared-field map is therefore recoverable verbatim from the D-6 materialised IO contracts; N4 replays this derivation rather than inventing a field set.
- Corpus ledgers: tests/results/HITL-3/Batch-M/materialisations-f/model-a/corpus-m54f.jsonl and model-b/corpus-m54f.jsonl — 336 rows each (wc -l verified 2026-10-07). Row schema (verified by direct inspection of row 1): `output` (str), `raw_summary.done_reason`, `carriage.governance_schema_version` = "chorais-governance:1.0.0", `carriage.metadata_keys` incl. "governance_contract", `bridge_output_equals_result`, `replay_metadata`, `status`. Row 1 output label style: `**persona_id**:` — colon AFTER the closing asterisks (corpus style; matches `LABEL_RE`).

### N3 adoption surface (KNOWN)

- Module posture docstring — chorais/chorais/runtime/structured_consumption.py L1–39 ("declared-field conformance is N4 scope" L18–19; recovery is N5 scope); symbols `__all__` L49–55; `CONTAINER_CLASSES` L59–67; `classify_field` ported M.5.4.B methodology.
- Contract caveats — conversation_history/HITL-3/Batch-N/structured-consumption-contract.md §5 L97 (label style `**label**:` colon-after; `**label:**` classifies toward prose) and §5 L99 (`json-truncated` requires `done_reason == "length"`); §6 L113 "Conformance baselines over corpora are N4 deliverables."

### Implementation and validation (work session N.7, KNOWN)

- Module delivered: chorais/runtime/output_conformance.py — pure, deterministic, observational-only; docstring (L1–47) records the posture, provenance, the normalisation pin, and the `default=str` asymmetry; nothing on the certified execution path imports it. Symbols: constants `CANONICAL_OUTPUT_KEYS` L86 / `DM53_CONTRACT_FIELDS` L91 / `DM53_PROVIDER_FIELDS` L92 / `GOVERNANCE_ENVELOPE_FIELDS` L96 (alias of the family tuple — same object, no drift); `normalise_output` L99–121 (verbatim mirror of persona_executor.py L1226–1239, incl. raising on non-serialisable fallback values); `ContractShapeReport` L124–132 + `check_provider_response_contract` L135–162 (D-M5.3 shape, observational violation labels); `EnvelopeReport` L165–185 + `check_governance_envelope` L188–220 (ok = governed ∧ non-legacy ∧ schema present; canonical version reported separately); `classify_declared_fields` L223–242 (verbatim m5s4f-natural-completion.py L1155–1169 transpose, no `str()` coercion); `ConformanceTotals` L245–263 + `summarise_field_conformance` L266–283 (loud ValueError on unknown classification); `OutputConformanceReport` L286–323 + `conform_output` L326–359 (composes the N3 `extract_structured`; optional contract/envelope checks embedded only when the consumer holds that context).
- Validation suite: tests/test_hitl_3_batch_n_n4_output_conformance.py — 61 tests, all passing (tests/results/HITL-3/Batch-N/n4-output-conformance-pytest.txt, "61 passed in 1.02s"): normalisation reference vs the REAL site (`_real_normalise` L236–239 calls `PersonaExecutor.__new__(PersonaExecutor)._normalize_response`) across the 15-case semantics matrix incl. probe order, plus TypeError parity on the recorded asymmetry (TestNormalisationReference L247–289); D-M5.3 contract shape — valid payloads, 8 violation classes, 4 non-mapping inputs reported not raised (TestProviderResponseContract L293–353); envelope unit semantics — absent/None not governed, authored shape sans `posture_ref` conformant, optional field reported, schemaless/legacy/non-canonical reported (TestGovernanceEnvelopeUnit L355–424); delegated carriage end-to-end — authored envelope and backend-received `governance_contract` both conform on the real delegated path (TestGovernanceCarriageConformance L428–461); dark malformed backend — PersonaExecutionError "Cognition delegation failed" with `__cause__` preserved, backend invoked exactly once (TestDarkMalformedResponseHandling L463–483); composition, determinism, totality over 9 garbage inputs, derivation transpose, summarise rejection (TestConformOutput L485–560); F-2 replay — oracle parity on both models (L590–609), corpus carriage conformance on every row (L611–619), normalisation identity over the corpus (L621–626) (TestF2FieldConformanceReplay L588–626).
- F-2 oracle replay: exact parity — model-a present=958 partial=100 absent=55; model-b 828/196/89; observations 1113 each — derived, not copied (tests/results/HITL-3/Batch-N/n4-replay-derivation.py re-derives via the D-6 IO-contract → `classify_declared_fields` chain and prints the comparison; evidence JSON `f2_corpus_replay`, verdict "ORACLE FIDELITY CONFIRMED"). §9 R3 resolved as validated. Firing/non-firing and absent-in-truncated/complete splits not attempted (derivation not established — not invented; §7 Inference item 3 stands).
- Governance carriage conformance: 672/672 corpus rows conform (ok ∧ canonical schema ∧ legacy-free); corpus carriage carries exactly `governance_schema_version` per row — conformant under the contract §7 semantics (optional canonical fields legitimately absent; the family projects non-empty values only).
- Consumption contract delivered: conversation_history/HITL-3/Batch-N/output-conformance-contract.md — posture (§1), pipeline (§2), API (§3), report schema (§4), normalisation semantics as-observed with the asymmetry (§5), D-M5.3 shape labels (§6), envelope conformance semantics (§7), declared-field conformance + oracle + caveats (§8), guarantees/non-guarantees (§9), provenance (§10). API/schema parity reviewed against the module during authoring.
- Certified-surface cross-check: N2 governance-ingress suite re-run during N.7 — 6/6 passed (tests/results/HITL-3/Batch-N/n4-session-n2-crosscheck-pytest.txt). The N1 suite was not re-run this session: its live-gated class performs real provider calls and the N4 scope decision recorded no live crossing (the corpus of 672 real outputs plus the real-chain delegated harness satisfies N-S5); N2 is the N3-precedent crosscheck surface and passed unchanged.
- Session quirk recorded (honesty): one placeholder assertion in the totality test (L542) was corrected before the first suite run (`CONTAINER_CLASSES` import from the N3 module); the suite then passed on its first run and no module change was required.

### Inference (INFERRED — reasoning stated)

- Consumer-side conformance posture (§2 item 1): reasoning stated there; rests on F-2 L5–7, the N3 deferral (contract §6 L113), ruling C-2, and the behavioural-effect boundary.
- Normalisation pinning posture (§2 item 2): reasoning stated there; rests on certified-surface status of the two sites, the behavioural-effect boundary (session-log.md §5 L235; work-model §9), and the session instruction against non-essential authority consumption.
- Observation-count derivation: 1113 observations per model is not 336×4 = 1344 — the count follows from the per-(persona, scenario) IO contract field sets (derivation L1155–1169). The N4 replay reproduces the derivation verbatim; any delta vs the oracle is a contradiction to be surfaced (N-S6), never absorbed.
- Normalisation-semantics asymmetry (R5): the in-process canonical-JSON fallback omits `default=str` (persona_executor.py L1234) while the delegation output convention includes it (L1021–1023). Recorded as observed behaviour; whether alignment is desirable is an authority question (§8 option 3), not a defect silently fixed.

### Unknowns (UNKNOWN)

- Runtime-normalisation fork (§8): whether normalisation will additionally be carried/aligned in-runtime — UNKNOWN pending tech-lead decision; no implementation attempted. (The replay-fidelity unknown recorded at authoring is now KNOWN — resolved by validation, see §7 Implementation and validation.)

## 8. Decision — Runtime Normalisation Posture (OPEN)

Decision: whether output normalisation is, in addition to the consumer-side canonical reference, additionally carried or aligned in-runtime (e.g. a normalisation pass on the delegated path, or aligning the in-process canonical-JSON fallback's `default=str` behaviour with the delegation convention). Status: OPEN (2026-10-07, session N.7 — per system clock).

Considered options (retained as decision context):

1. Consumer-side pinning only — canonical reference + equivalence checking + contract documentation; no certified surface changes. DELIVERED BASELINE (this unit).
2. In-runtime normalisation pass — a normalisation step on the delegated/provider path altering certified response surfaces. NOT SELECTED — requires authority under the behavioural-effect boundary (C4; session-log.md §5 L235; work-model §9).
3. Normalisation-semantics alignment — e.g. adding `default=str` to the in-process fallback (persona_executor.py L1234) to match the delegation convention (L1021–1023). NOT SELECTED — certified-surface behaviour change; requires authority (C4).

Status: OPEN. Does not block unit completion: work-model §5 defines Complete as all expected outputs existing and evidenced; §11 requires open decisions to be resolved only for RECONCILED. Decision authority: Tech Lead. No implementation of options 2/3 has occurred.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Scope bleed into N5 (recovery/robustness) or N3 (extraction) via conformance semantics | OPEN (mitigated) | Non-goals (§5); charter separation session-log.md §4 L99/L101; C6 confines the unit to observational conformance |
| R2 | Behavioural-effect boundary — any runtime mutation (including the `default=str` alignment) changes certified surfaces without authority | OPEN (standing) | §8 options 2/3; session-log.md §5 L235; work-model §9; no certified surface touched in this unit |
| R3 | Oracle-fidelity — the field-conformance replay could contradict the recorded conformance-m54f.json counts (e.g. IO-contract loading differences) | RESOLVED (validated, 2026-10-07) | Replay ran with the exact Batch M derivation (D-6 IO contract per (persona, scenario) → declared fields → M.5.4.B classification; m5s4f-natural-completion.py L1118–1128, L1155–1169): exact counts + observations parity on both models, 672 rows (§7 Implementation and validation; n4-output-conformance-evidence.json `f2_corpus_replay`) |
| R4 | Label-style / done_reason fidelity caveats inherited from N3 | OPEN (documented) | structured-consumption-contract.md §5 L97 (label style), L99 (done_reason); corpus is the acceptance oracle |
| R5 | Normalisation-semantics asymmetry (in-process fallback lacks `default=str`, L1234, vs delegation convention L1021–1023) misread as a defect and "fixed" without authority | OPEN (documented) | §7 Inference; §8 option 3; recorded as observed behaviour only |
| R6 | Governance-metadata conformance asserted against response-side governance outcomes (which are `{}` on the provider-backed path) | OPEN (design note) | cognition/engine/runtime.py L247–248; conformance surface is carriage chain + provider_metadata + logs + X.9 session log (§7 Governance carriage chain) |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Output-conformance module (`chorais/runtime/output_conformance.py`) — consumer-side, observational-only: as-observed normalisation reference + equivalence checking; D-M5.3 contract shape checking; declared-field conformance reporting (via N3 `classify_field`); governance envelope conformance | Implementation reviewed against C6/C7; exercised by the validation suite (O3) |
| O2 | Consumer-facing contract — `conversation_history/HITL-3/Batch-N/output-conformance-contract.md` (`-contract.md` suffix; programme-record placement per N-R7): normalisation semantics as-observed (both sites cited), response contract, governance carriage chain, guarantees/non-guarantees, malformed behaviour, oracle baselines | Contract reviewed against the implemented module and cited sources (parity review) |
| O3 | Conformance validation — `tests/test_hitl_3_batch_n_n4_output_conformance.py`: dark malformed paths (malformed dict backend, backend failure, ungoverned refusal, allowlist mismatch — m5s3 precedents), governance carriage over the delegated harness (N2/N1 harness precedent), declared-field corpus replay vs the recorded oracle (conformance-m54f.json `models` counts, 336+336 rows), determinism/totality; optional live-gated crossing reusing the N1 harness | Suite passes; results recorded under tests/results/HITL-3/Batch-N/ |
| O4 | Evidence artefacts — `n4-output-conformance-pytest.txt` + `n4-output-conformance-evidence.json` under tests/results/HITL-3/Batch-N/ | Files exist and carry the replay/fixture outcomes |
| O5 | Certified-surface cross-check — N2 governance-ingress suite (and N1 suite) re-run this session, no interference | Cross-check transcripts under tests/results/HITL-3/Batch-N/ |
| O6 | Records — this work unit (status transitions), N4_PROCESS_REPORT.md, session-log.md §6 N.7 entry, FUGUE_BASELINE.md FM-item appends (Directive 2 update rule) | Records exist and are internally consistent (three-point status sync noted, FM-1) |

Verification outcomes (work session N.7): O1 delivered (chorais/runtime/output_conformance.py — `normalise_output` L99–121, `check_provider_response_contract` L135–162, `check_governance_envelope` L188–220, `classify_declared_fields` L223–242, `summarise_field_conformance` L266–283, `conform_output` L326–359; observational-only, reviewed against C6/C7). O2 delivered (conversation_history/HITL-3/Batch-N/output-conformance-contract.md §1–§10; API/schema parity reviewed against the module). O3 delivered (61 passed in 1.02s — n4-output-conformance-pytest.txt — incl. F-2 oracle parity on both models, corpus carriage conformance on 672 rows, and the dark loud-failure precedent; the optional live-gated crossing was NOT exercised — no live provider calls in N4, per the recorded scope decision). O4 delivered (n4-output-conformance-evidence.json + n4-output-conformance-pytest.txt + derivation provenance n4-replay-derivation.py). O5 delivered (N2 crosscheck 6/6 — n4-session-n2-crosscheck-pytest.txt; N1 suite not re-run — live-gated class performs real provider calls, see §7). O6 delivered (this unit completed; N4_PROCESS_REPORT.md; session-log.md §6 N.7; FUGUE_BASELINE.md v1.4 FM appends).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (N-S1, N-R7).
- Real-wired tests preferred (N-S5): dark paths reuse the Batch M m5s3 harness precedents; governance carriage tests reuse the N2 delegated harness; the corpus replay reads accepted Batch M artefacts read-only; a live crossing (optional) reuses the N1 harness and is skipped when the remote provider is unreachable.
- Every claim cites `<artefact path> <locator>`, verified at point of use; locators recovered from prior artefacts are re-checked (N-S6). F-2-cited normalisation locators are superseded by the current-source locators recorded in §7.
- The N4 oracle is the recorded `models` counts in conformance-m54f.json (a: 958/100/55 of 1113; b: 828/196/89 of 1113); `d6_baseline` {827, 178, 108} is a comparison reference point only, never treated as the replay target. Deviations are contradictions and are surfaced, never absorbed (N-S6).
- The frozen baseline is not modified (Directive 1, C8); methodology observations are FM items only (C9).
- No commits without explicit user direction (N-S4).
- Session narrative → session-log.md §6; governance state → this unit.

## 12. Session Linkage and Mutation Record

- Work session N.7 (2026-10-07 — per system clock): unit authored (status ACTIVE); authority verified (charter session-log.md §4 L99; DECOR routed row DECOR.md L68 — charter addition, no predecessor routing, no A3 grant required; A2 binding context session-log.md §5 L194–201); evidence recovered and verified at point of use (both normalisation sites; `ProviderMalformedResponseRuntimeError`; D-M5.3 output contract; m5s3 dark precedents; governance derivation chain with key locators re-verified; F-2/F oracle derivation incl. the d6_baseline clarification; corpus ledgers 336+336 rows with row-schema inspection); locator drift disclosed (F-2 normalisation L1182–1195 → current L1226–1239, N-S6); posture resolution recorded (§2, evidence-derived, no authority event consumed); runtime-normalisation fork recorded OPEN (§8). Runtime certified surfaces not mutated.
- Work session N.7 (2026-10-07 — per system clock) — completion: What — §7 implementation-and-validation evidence added (module symbols, suite breakdown, oracle replay parity, carriage conformance, contract delivery, N2 crosscheck, session quirk); §9 R3 OPEN → RESOLVED (validated); §10 O1–O6 dispositioned delivered with evidence citations; §12 mutation record appended; status ACTIVE → COMPLETE (header, §1, §12 — three-point sync, FM-1). Why — authorised implementation (charter deliverable; consumer-side observational baseline, §8 option 1) executed and evidenced. Authority — charter N4 deliverables (session-log.md §4 L99); DECOR routed row (DECOR.md L68 — charter addition, no predecessor routing; no A3 grant applies, §2); A2 binding context (session-log.md §5 L194–201); the consumer-side baseline consumed no behavioural-effect authority (no certified surface touched — §2 Posture resolution). Evidence — tests/results/HITL-3/Batch-N/n4-output-conformance-evidence.json; n4-output-conformance-pytest.txt (61 passed); n4-session-n2-crosscheck-pytest.txt (6 passed); n4-replay-derivation.py; session-log.md §6 N.7.
- RECONCILED not attempted (2026-10-07, honest disposition): the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3) and the runtime-normalisation fork (§8) remains OPEN — forcing the transition would violate the work-model closure rule (§11). §8 fork status unchanged (OPEN, non-gating).