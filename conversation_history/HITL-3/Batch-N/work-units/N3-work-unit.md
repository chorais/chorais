# Work Unit — N3 — Structured Consumption Adoption

Status: COMPLETE (2026-10-06, work session N.4; reconciliation pending — assigned by fugue-reconcile at tranche close-out)
Unit ID: N3 (charter work-unit ID; second unit executed under work-model v1.0)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N3-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-06 (work session N.4)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N3 — Structured Consumption Adoption |
| Charter origin | F-2 empirical base (Batch M structured-consumption analysis) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-06, session N.4; reconciliation pending) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N3-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.4 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N3 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L97):

> **N3 — Structured Consumption Adoption** (origin: F-2 empirical base). Deliver: structured extraction; structured consumption pipeline; consumer-facing consumption contracts; consumption validation.

### A3 precondition decision (verbatim, KNOWN)

```text
Structured consumption
APPROVED
```
(recorded verbatim: session-log.md §5 L212–213; .fugue/state/active-tranche.md A3)

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### Entry precondition disposition (KNOWN)

Batch M close-out report row 5 made the structured-consumption design decision a Batch N entry precondition: "Structured-consumption design decision (parser/extraction posture against F-2 empirical base)" (docs/design/cognition/m5s4f-close-out-report.md §5 L130). Dispositioned at tranche opening: "RESOLVED BY DECISION — A3: 'Structured consumption APPROVED'" (session-log.md §3 L72). The A3 grant authorises the work; the posture resolution against the F-2 empirical base is recorded in §4/§7 (evidence-derived) and §8 (remaining authority-gated fork).

### Posture resolution (INFERRED — reasoning stated)

The extraction posture adopted by this unit is evidence-derived:

1. Container taxonomy and parse semantics: adopt the Batch M analysis-side methodology verbatim (six container classes; prefix JSON parse; balance-aware repair probe reported observationally only, never used to extract) — tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L16–31; tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L16–28, L112–144.
2. Non-enforcement: extraction is observational and never gates, blocks, or alters execution — ruling C-2 "Observational conformance classification (ruling C-2 — never enforced)" (tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899); consistent with Activation Default OFF (charter inherited constraints, session-log.md §4).
3. Field-agnostic default with optional declared fields: F-2 established that declared structured fields (answer / confidence / reasoning_summary / metadata) are per-prompt IO-CONTRACT data consumed by analysis-side tooling only (structured-consumption-m54f.md L7, L14) — no universal schema exists at runtime; therefore extraction is field-agnostic (container + JSON doc/keys + markdown labels), and declared-field classification (present / partial / absent) runs only when the consumer supplies its declared fields. Declared-field conformance measurement and enforcement belong to N4 (session-log.md §4 L99; scope separation).
4. Consumer-side attach (this session): the unit delivers the adoption surface as a standalone Chorais-side module — no Batch-M-certified execution surface is modified (nothing on the delegated/runtime path imports it), so no runtime-behaviour authority is consumed. Reasoning: F-2 identifies the gap as the absence of a runtime parser for consumers (structured-consumption-m54f.md L5–6); the behavioural-effect boundary requires authority before changing certified surfaces (session-log.md §5 L235; work-model §9); the charter names the unit "Structured Consumption Adoption" with "consumer-facing consumption contracts" — a consumer-side adoption surface serves both directly.

The remaining fork — whether structured projection is additionally carried in-runtime (e.g. onto PersonaResult/provider_metadata on the delegated path) — is an OPEN DECISION requiring separate authority (§8).

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 L25 Charter provenance row).

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N3 — deliver: structured extraction; structured consumption pipeline; consumer-facing consumption contracts; consumption validation (origin F-2 empirical base) | session-log.md §4 L97 (charter adopted verbatim per A2) |
| DECOR | DECOR-X.9.1 routed item "Structured consumption adoption (F-2)" → N3, Adopted; rulings N-R2 (scope), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L62; predecessor row: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L174 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N3-work-unit.md |
| Evidence | Evidence Recovered (§7); validation outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Structured extraction.
- Structured consumption pipeline.
- Consumer-facing consumption contracts.
- Consumption validation.

In tranche terms: adopt structured consumption on the Chorais side of the certified consumption path so that consumers can extract structured content from provider output deterministically and without enforcement — closing the F-2 gap "runtime structured parser exists: False" (tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L5) while preserving the Batch M behavioural surface untouched.

Delivered form:

1. **Structured extraction** — `chorais/runtime/structured_consumption.py`: `classify_output()` (six-class container taxonomy, F-2-faithful), `classify_field()` (present / partial / absent, C-2 observational methodology), `extract_structured()` (total, deterministic projection). Pure functions; no certified surface imports the module.
2. **Structured consumption pipeline** — the documented consumption flow: provider output text (as consumed today via `PersonaResult.output`, chorais/runtime/persona_executor.py L73–79) → `extract_structured()` → `StructuredProjection` → consumer. The pipeline is the adoption surface plus its contract; no runtime carriage is attached in this unit (§8).
3. **Consumer-facing consumption contract** — `conversation_history/HITL-3/Batch-N/structured-consumption-contract.md` (`-contract.md` suffix per repository convention): API, projection schema, container taxonomy, declared-fields semantics, non-enforcement posture, adoption examples.
4. **Consumption validation** — real-wired pytest suite (`tests/test_hitl_3_batch_n_n3_structured_consumption.py`): self-contained fixtures across every F-2 container class, declared-field mechanics, determinism, totality (non-enforcement), plus an F-2 corpus-replay validation asserting the module's container distribution over the full Batch M corpus (336 + 336 rows) equals the recorded F-2 analysis. Results under `tests/results/HITL-3/Batch-N/`.

## 5. Non-Goals

- No N4 scope: no output normalisation, no contract conformance enforcement or measurement against declared IO contracts over the corpus, no structured-response guarantees, no malformed-response handling policy — N3 reports parse status observationally; conformance is N4 (session-log.md §4 L99).
- No N5 scope: no recovery behaviour, no repair-extraction — the balance-aware repair probe is reported observationally only and never used to extract or recover (methodology constraint: tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L26–28); N5 owns parsing robustness (session-log.md §4 L101).
- No runtime carriage: no change to PersonaResult, provider_metadata, the delegated path, or any Batch-M-certified surface — any in-runtime carriage requires separate authority (§8; behavioural-effect boundary, session-log.md §5 L235).
- No cluster cognition work; cluster activation NOT APPROVED (A3; N-R3).
- No ADR-RX-01 implementation — standing pause CARRIED FORWARD (A1).
- No memory-output integration (CR-17 / DP-3) — deferred.
- No placement under docs/architecture/, docs/design/, docs/adr/ — approval-gated (N-R7); the consumption contract is a programme record and may be promoted to docs/ only with explicit tech-lead approval.
- No re-certification of Batch M deliverables (charter non-goal).

## 6. Constraints

| # | Constraint | Source (cited) |
|---|---|---|
| C1 | Governance inherited constraints: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements | session-log.md §4 Inherited Constraints (binding per N-R5) |
| C2 | Operational standing rules: full-suite discipline (N-S1); real-wired tests (N-S5); conflict surfacing (N-S6); pause-and-ask (N-S7); no speculative implementation (N-S8); no unsolicited commits (N-S4) | session-log.md §2 L48–55 |
| C3 | Placement: programme records conversation_history/HITL-3/Batch-N/; results tests/results/HITL-3/Batch-N/; system contracts carry the `-contract.md` suffix | N-R7 (session-log.md §2 L42); repository convention (codebase guide) |
| C4 | R-D6-0 / DP-D7-2 behavioural-effect boundary — changes altering runtime behaviour on Batch-M-certified surfaces require authority before implementation — NOT consumed by this unit (no certified surface is modified; §8 governs any future carriage) | session-log.md §5 L235; work-model §9 |
| C5 | Standing pause: "no ADR-RX-01 implementation" — CARRIED FORWARD | A1 (session-log.md §5 L185–190); pause source conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 |
| C6 | Observational-only extraction (ruling C-2 — never enforced): extraction never gates, blocks, rejects, or alters execution output; the repair probe is never used to extract | tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899; tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L26–28 |
| C7 | Determinism: extraction is a pure function of (text, declared_fields, done_reason); sorted-key outputs; no wall-clock, no randomness | F-2 methodology fidelity (structured-consumption-m54f.md); charter preservation of Determinism (session-log.md §1 L23) |

## 7. Evidence Recovered

### Identity and routing (KNOWN)

- DECOR routed row: "docs/design/cognition/m5s4f-decor-reconciliation.md §9 L174 | Structured consumption adoption (F-2) | N3 | Adopted" — verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L62.
- Entry precondition row 5 (close-out): "Structured-consumption design decision (parser/extraction posture against F-2 empirical base) | F-2" — verified at docs/design/cognition/m5s4f-close-out-report.md §5 L130; dispositioned RESOLVED BY DECISION via A3 at session-log.md §3 L72.

### F-2 empirical base (KNOWN)

- Gap: "runtime structured parser exists: **False**"; "runtime consumption: provider output as opaque text (PersonaResult.output)"; declared fields "answer / confidence / reasoning_summary / metadata are declared in the materialised IO CONTRACT (output_contract) and consumed by analysis-side tooling only" — tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L5–7.
- Consumption-path citations (PersonaResult; _normalize_response; engine _interpret_provider_response; declared fields) — structured-consumption-m54f.md L9–14.
- Empirical parse profile: model-a 336 rows, strict JSON 147 (0.4375), containers {json 147, json-malformed 7, markdown-labelled 146, markdown-light 10, prose 26}; model-b 336 rows, strict JSON 165 (0.4911), containers {json 165, json-malformed 2, markdown-labelled 131, markdown-light 1, prose 37} — structured-consumption-m54f.md L18–26.
- Declared-field conformance observations: model-a present=958 partial=100 absent=55; model-b present=828 partial=196 absent=89 (of 1113 observations each) — structured-consumption-m54f.md L30–31.
- Parse taxonomy (six classes incl. json-trailing/json-truncated) — tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py L1411–1418.

### Methodology provenance (KNOWN)

- Container classifier: `classify()` — tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L112–144; regexes L47–49 (LABEL_RE `**label**:`; HEAD_RE markdown headings; FENCE_RE); helpers `strip_fences` L59–69, `parse_leading_json` L72–78 (prefix `raw_decode`, never raises), `repair_probe` L81–109 (balance-aware, "observational heuristic only").
- Container-class definitions and observational-repair caveat — m5s4d6-output-format-analysis.py docstring L16–28.
- Declared-field classifier: `_classify_field()` — tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–963: ruling C-2 header L896–899; variants L890–893; JSON-object scan L905–921 (present/partial via json); separator association L923–949 (present via separator; window bounded by next label, max +600); bare mention L951–961 (partial via mention); absent L963.

### Consumption path (KNOWN)

- `PersonaResult` — chorais/runtime/persona_executor.py L73–79 (fields: output str, memory_written, safety_violations, provider_metadata dict, logs; output consumed as opaque text).
- Response normalisation: `PersonaExecutor._normalize_response` — chorais/runtime/persona_executor.py L1224+ (coerces provider response to str). Locator drift disclosed: F-2 cited L1182–1195; current source L1224 (file evolved during Batch M F-1/N2 work) — recorded per N-S6, cite-the-current-source rule applied.
- Delegated response assembly: `_delegation_provider_response` — chorais/runtime/persona_executor.py L1004–1036 (ProviderResponse with output_text = outputs['output'] string, else canonical JSON of outputs).
- Downstream consumer: `AssemblyExecutor` imports PersonaResult (chorais/runtime/assembly_executor.py L32–36) and consumes it in `_execute_node` (L382–393).

### Corpus availability for replay validation (KNOWN)

- Batch M F-2 ledgers: tests/results/HITL-3/Batch-M/materialisations-f/model-a/corpus-m54f.jsonl and model-b/corpus-m54f.jsonl — 336 rows each (verified 2026-10-06); row schema carries `output` (str) and `raw_summary.done_reason` — verified by direct inspection.

### Implementation and validation (work session N.4, KNOWN)

- Module delivered: chorais/runtime/structured_consumption.py — pure, deterministic, observational-only; docstring (L1–39) records the posture, provenance, and the done_reason fidelity caveat; nothing on the certified execution path imports it. Symbols: `classify_output` L139–181 (six-class container taxonomy ported from m5s4d6-output-format-analysis.py `classify()` L112–144; parse flags and trailing prose added for extraction reuse); `classify_field` L204–277 (present / partial / absent via json → separator → mention, ported from m5s4d6-provider-corpus.py `_classify_field()` L896–963); `extract_structured` L338–381 (total pipeline entry point returning the frozen `StructuredProjection` L280–319; `to_dict()` L303–319); `repair_probe` L104–136 (balance-aware, reported observationally only, never used to extract).
- Validation suite: tests/test_hitl_3_batch_n_n3_structured_consumption.py — 32 tests, all passing (tests/results/HITL-3/Batch-N/n3-structured-consumption-pytest.txt, "32 passed in 0.21s"): 10-case container taxonomy incl. fences, trailing prose, and `done_reason="length"` → json-truncated; declared-field mechanics (json present/partial, separator present, mention partial, absent, declared_type carriage); field-agnostic default; json_doc/keys exposure; determinism (equal projections; sorted-key to_dict); totality over 7 garbage inputs (never raises, never gates); frozen projection; pipeline from a real `PersonaResult` (chorais/runtime/persona_executor.py L73–79, consumed consumer-side); F-2 corpus replay `test_f2_corpus_replay_matches_recorded_analysis[a]`/`[b]` — the module's container distribution over both accepted Batch M ledgers (336 + 336 rows) equals the recorded F-2 analysis exactly (distributions and strict JSON counts; tests/results/HITL-3/Batch-N/n3-structured-consumption-evidence.json `f2_corpus_replay`, verdict "ADOPTION FIDELITY CONFIRMED").
- Certified-surface cross-check: the N2 governance-ingress suite re-run during N.4 — 6/6 passed (tests/results/HITL-3/Batch-N/n3-session-n2-crosscheck-pytest.txt) — confirming no interference from the N3 session on the certified surface.
- Consumption contract delivered: conversation_history/HITL-3/Batch-N/structured-consumption-contract.md — posture (§1), pipeline (§2), API (§3), projection schema (§4), container taxonomy with the label-style caveat (§5 L97: `LABEL_RE` matches `**label**:` — colon after the closing asterisks, the corpus style; `**label:**` classifies toward prose) and the done_reason caveat (§5 L99), declared-field classification (§6), guarantees/non-guarantees (§7), provenance (§8). Schema/API parity reviewed against the module during authoring.

### Inference (INFERRED — reasoning stated)

- Consumer-side attach posture (§2 Posture resolution item 4): reasoning stated there; rests on cited evidence (F-2 gap; behavioural-effect boundary; charter naming).
- Field-agnostic default with optional declared fields (§2 item 3): reasoning stated there; rests on F-2 L7/L14 (declared fields are per-prompt IO-CONTRACT data) and charter scope separation (N4 owns conformance).
- `done_reason` fidelity caveat: classify distinguishes json-truncated (done_reason == "length") from json-malformed (tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L122–125); PersonaResult does not carry done_reason, so consumers without provider raw summaries classify truncated bodies as json-malformed. Documented in the contract; not a defect of the adopted methodology.

### Unknowns (UNKNOWN)

- Runtime-carriage authority (§8): whether structured projection will be carried in-runtime — UNKNOWN pending tech-lead decision.
- Declared-field conformance baseline against the corpus (F-2 L30–31 style measurement through the new module): UNKNOWN in this unit — declared to be N4 scope (§5).

## 8. Decision — Runtime Carriage Posture (OPEN)

Decision: whether structured projection is, in addition to the consumer-side adoption surface, carried in-runtime (e.g. attached to PersonaResult or provider_metadata on the delegated path). Status: OPEN (2026-10-06, session N.4).

Considered options (retained as decision context):

1. Consumer-side adoption only — the module is the adoption surface; consumers call it directly; no certified surface changes. DELIVERED BASELINE (this unit).
2. Opt-in carriage at the decorated seam — attach projection metadata only where the execution path already carries governance carriage, mirroring the N2 posture ruling (session-log.md §6 N.2). NOT SELECTED — requires authority under the behavioural-effect boundary (C4).
3. Default-on carriage — every PersonaResult carries the projection. NOT SELECTED — broadest certified-surface change; requires authority (C4).

Original blocker: any in-runtime carriage alters the content of Batch-M-certified response surfaces (metadata/PersonaResult shape) and therefore requires an authority decision before implementation (session-log.md §5 L235; work-model §9).

Status: OPEN. Does not block unit completion: work-model §5 defines Complete as all expected outputs existing and evidenced; §11 requires open decisions to be resolved only for RECONCILED. Decision authority: Tech Lead. No implementation of options 2/3 has occurred.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Scope bleed into N4 (conformance) or N5 (parsing robustness / recovery) via extraction semantics | OPEN (mitigated) | Non-goals (§5) exclude both; charter separation session-log.md §4 L99/L101; C6 confines the unit to observational extraction |
| R2 | Runtime-carriage boundary — any future in-runtime carriage changes certified surfaces without authority | OPEN | §8 option blocker; behavioural-effect boundary session-log.md §5 L235; no carriage implemented in this unit |
| R3 | done_reason fidelity — truncated bodies classify as json-malformed when done_reason is unavailable to the consumer | OPEN (documented) | §7 Inference; classifier tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L122–125; documented in the consumption contract |
| R4 | Distribution-match replay could contradict the recorded F-2 analysis (adoption infidelity) | RESOLVED (validated 2026-10-06) | F-2 corpus replay reproduced the recorded analysis exactly on both models — 672 rows, distributions and strict JSON counts match (`test_f2_corpus_replay_matches_recorded_analysis[a]`/`[b]`, tests/test_hitl_3_batch_n_n3_structured_consumption.py; tests/results/HITL-3/Batch-N/n3-structured-consumption-evidence.json `f2_corpus_replay`). A mismatch would have been surfaced per N-S6, never silently resolved |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Structured extraction module (`chorais/runtime/structured_consumption.py`) — classify_output / classify_field / extract_structured, F-2-faithful, observational-only | Implementation reviewed against C6/C7; exercised by the validation suite |
| O2 | Structured consumption pipeline — documented consumption flow from provider output text to StructuredProjection for consumers | Documented in the consumption contract (O3); exercised by tests consuming PersonaResult-shaped output text |
| O3 | Consumer-facing consumption contract — `conversation_history/HITL-3/Batch-N/structured-consumption-contract.md` (`-contract.md` suffix; programme-record placement per N-R7) | Contract reviewed against the implemented module (schema/API parity) |
| O4 | Consumption validation — real-wired pytest suite incl. F-2 container-distribution corpus replay (336 + 336 rows) | Suite passes; results recorded under tests/results/HITL-3/Batch-N/ |
| O5 | Evidence artefacts — `n3-structured-consumption-pytest.txt` + `n3-structured-consumption-evidence.json` under tests/results/HITL-3/Batch-N/ | Files exist and carry the replay/fixture outcomes |

Verification outcomes (work session N.4): O1 delivered (chorais/runtime/structured_consumption.py — `classify_output` L139–181, `classify_field` L204–277, `extract_structured` L338–381, `StructuredProjection` L280–319; F-2-faithful, observational-only; docstring L1–39 records posture/provenance/caveats). O2 delivered (pipeline exercised end-to-end in tests/test_hitl_3_batch_n_n3_structured_consumption.py `test_pipeline_from_persona_result` — real `PersonaResult.output` (chorais/runtime/persona_executor.py L73–79) → `extract_structured()` → `StructuredProjection`; flow documented in the contract §2). O3 delivered (conversation_history/HITL-3/Batch-N/structured-consumption-contract.md — §1 posture, §2 pipeline, §3 API, §4 schema, §5 taxonomy + label-style/done_reason caveats, §6 declared fields, §7 guarantees/non-guarantees, §8 provenance; API/schema parity reviewed against the module). O4 delivered (32 passed in 0.21s — n3-structured-consumption-pytest.txt — incl. the F-2 corpus replay reproducing the recorded analysis exactly on both models, 672 rows). O5 delivered (both evidence files exist with replay/fixture outcomes; plus the N2-suite certified-surface cross-check, 6/6 — n3-session-n2-crosscheck-pytest.txt).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (N-S1, N-R7).
- Real-wired tests preferred (N-S5); the extraction module is pure production code exercised directly — no mocks required; the corpus replay reads accepted Batch M artefacts read-only.
- Every claim cites `<artefact path> <locator>`, verified at point of use; locators recovered from prior artefacts are re-checked (N-S6).
- No commits without explicit user direction (N-S4).
- Session narrative → session-log.md §6; governance state → this unit.
- F-2 recorded distributions are the acceptance baseline for the replay (structured-consumption-m54f.md L18–26); deviations are contradictions and are surfaced, never absorbed (N-S6).

## 12. Session Linkage and Mutation Record

- Work session N.4 (2026-10-06): unit authored (status ACTIVE); authority verified (charter §4 L97; A3 §5 L212–213; entry-precondition disposition §3 L72; DECOR routed row L62); evidence recovered and verified at point of use; locator drift disclosed (`_normalize_response` F-2 L1182–1195 → current L1224); posture resolution recorded (§2, evidence-derived); runtime-carriage fork recorded OPEN (§8). Implementation authorised in-session under the delivered baseline (§8 option 1). Runtime certified surfaces not mutated.
- Work session N.4 (2026-10-06) — completion (after session pause; all locators re-verified on resumption before mutation): What — §7 implementation-and-validation evidence added; §9 R4 OPEN → RESOLVED (validated); §10 O1–O5 dispositioned delivered with evidence citations; §12 mutation record appended; status ACTIVE → COMPLETE. Why — authorised implementation (delivered baseline, §8 option 1) executed and evidenced. Authority — A3 "Structured consumption APPROVED" (session-log.md §5 L212–213); the consumer-side baseline consumed no behavioural-effect authority (no certified surface touched — §2 Posture resolution item 4). Evidence — tests/results/HITL-3/Batch-N/n3-structured-consumption-evidence.json; n3-structured-consumption-pytest.txt (32 passed); n3-session-n2-crosscheck-pytest.txt (6 passed); session-log.md §6 N.4.
- RECONCILED not attempted (2026-10-06, honest disposition): the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3) and the runtime-carriage decision (§8) remains OPEN — forcing the transition would violate the work-model closure rule (§11). Recorded as a methodology observation in N3_PROCESS_REPORT.md.
- Unit status: COMPLETE (all expected outputs exist and are evidenced; awaiting reconciliation; §8 runtime-carriage posture remains OPEN for tech-lead authority).