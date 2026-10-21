# Work Unit — N5 — Parsing Robustness

Status: COMPLETE (2026-10-07, work session N.8 — per system clock; opened and completed under the frozen Batch N baseline, Directive 1; reconciliation not attempted — tranche-level activity, work-model §11)
Unit ID: N5 (charter work-unit ID; fifth unit executed under work-model v1.0)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N5-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-07 (work session N.8 — per system clock)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N5 — Parsing Robustness |
| Charter origin | Charter addition (2026-10-06) — no predecessor routing (DECOR.md Routed DECOR Items L69) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-07, session N.8 — per system clock; ACTIVE → COMPLETE same session) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N5-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.8 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N5 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L101; cross-verified DECOR.md Work Units L36):

> **N5 — Parsing Robustness**. Deliver: parser resilience; recovery behaviour; conformance validation; edge-condition handling; consumer robustness; failure-mode governance. Success question: "Can downstream consumers safely consume production cognition output?"

### DECOR routing (KNOWN)

DECOR routed row (verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L69, this session):

```text
| Charter (2026-10-06) — no predecessor routing | N5 Parsing Robustness | N5 | Adopted (charter addition) |
```

### No A3 precondition grant applies (KNOWN — reasoning stated)

The five A3 precondition decisions captured at tranche opening were: production transport wiring; governance ingress writer; structured consumption; handoff contract; cluster materialisation scope (session-log.md §5 L205–225). N5 is not among them. Fact: N5 has no predecessor routing (DECOR.md L69) and therefore no Batch M close-out entry precondition to disposition. Inference: N5's authority derives from the charter adopted verbatim per A2 plus the A2 binding context; no separate A3 grant exists or is required for the unit to proceed. Precedent: N3 and N4 charter-added units entered execution on charter authority with evidence-derived posture and no additional authority event (N3-work-unit.md §2; N4-work-unit.md §2).

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### User validation-source direction (KNOWN — this session)

User direction (2026-10-07, session N.8): the Batch M materialised corpus outputs (`response.txt` per scenario/persona cell under `tests/results/HITL-3/Batch-M/materialisations-*/`) — real gathered LLM outputs — may be used as the test basis for output normalisation and parsing robustness. Verified this session: `response.txt` content is byte-identical to the corresponding ledger `output` for all 1008 ok rows (D-6 336/336; F model-a 336/336; F model-b 336/336; 0 mismatch, 0 missing). Posture adopted: the accepted F corpus remains the classification-fidelity acceptance oracle (N3/N4 precedent); the D-6 materialisation serves as the secondary real-output validation base — the only real corpus population of the `json-truncated` container class (39 rows; the F corpus has 0/0) and of empty-output edge conditions (4 failed rows). No Batch M artefact is modified.

### Posture resolution (INFERRED — reasoning stated)

The parsing-robustness posture adopted by this unit is evidence-derived:

1. **Consumer-side observational recovery/robustness layer composing N3 + N4.** The unit delivers a standalone Chorais-side module + consumer-facing contract + validation suite; nothing on the certified execution path imports it. Reasoning: the N3 repair probe is "Observational heuristic ONLY: the result is reported, never used to extract or recover content (N5 owns recovery behaviour)" (chorais/chorais/runtime/structured_consumption.py L104–109); the N3 contract defers recovery to N5 ("Recovery or repair of truncated/malformed JSON (N5; the repair probe is reported, never applied)", structured-consumption-contract.md §7 L127) and N4 repeats it (output-conformance-contract.md §9 NG3 L160); conformance/extraction is annotated, never enforced (ruling C-2, tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899); a consumer-side surface changes no certified behaviour, so no behavioural-effect authority is consumed (work-model §9; session-log.md §5 L235). Precedent: N3/N4 consumer-side posture inheritance (ruling C-2 lineage).
2. **Recovery semantics are syntactic-viability reporting, never semantic reconstruction.** The recovery function applies the same balance-aware closer-append construction the probe validates and reports whether the repaired body parses, what document results, and which keys it carries — an objective, deterministic outcome. It makes NO claim that the recovered document equals producer intent: mid-object cuts lose trailing content, and Batch M recorded that "repairability of truncated JSON bodies is bounded" (materialisations-d6/output-format-m54d6.md §5 L88–91). Never upgrade an unsatisfied condition (Governance Core anti-hallucination rule 7).
3. **Failure-mode governance is observational aggregation and reporting, not enforcement.** The charter deliverable is delivered as a deterministic failure-mode summary (failure-class taxonomy, per-class counts, recovery rates) over real corpora; enforcement remains the runtime's loud gates (m5s3 dark precedent; N4 contract §6 L119).
4. **Conformance validation is replay against recorded Batch M oracles.** The F corpus distribution and repair-probe outcomes, and the recorded D-6 container table and recovery count, are the oracles; deviations are contradictions and are surfaced, never absorbed (N-S6; FM-4 acceptance-oracle precedence).

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 L25 Charter provenance row).

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N5 — deliver: parser resilience; recovery behaviour; conformance validation; edge-condition handling; consumer robustness; failure-mode governance (charter addition) | session-log.md §4 L101 (charter adopted verbatim per A2); DECOR.md L36 |
| DECOR | DECOR-X.9.1 routed row "Charter (2026-10-06) — no predecessor routing \| N5 Parsing Robustness \| Adopted (charter addition)"; rulings N-R2 (scope), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L69 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N5-work-unit.md |
| Evidence | Evidence Recovered (§7); validation outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Parser resilience.
- Recovery behaviour.
- Conformance validation.
- Edge-condition handling.
- Consumer robustness.
- Failure-mode governance.

In tranche terms: give downstream consumers a deterministic, observational robustness surface over production cognition output — failures classified, recovery viability reported honestly, edge conditions handled without exception — so that the success question ("Can downstream consumers safely consume production cognition output?") is answered with evidence, while the Batch M behavioural surface remains untouched.

Planned delivered form:

1. **Parser resilience + recovery behaviour** — `chorais/runtime/parsing_robustness.py`: a consumer-side observational robustness report composing the N3 projection (`extract_structured`, `classify_output`, `repair_probe`) and the N4 conformance flags (`malformed`/`truncated`): parse-failure classification (evidence-derived classes over the fence-stripped body: empty; unterminated string; unbalanced delimiters; invalid syntax; not-applicable for non-failing containers), recovery-viability reporting (probe outcome; recovered document and keys when the closer-append construction parses; method and explicit no-semantic-guarantee marker), and edge-condition flags. Total (never raises on content), deterministic, observational-only.
2. **Conformance validation** — suite replay against the recorded oracles: (a) F corpus container distribution and repair-probe outcomes (a: json 147 / truncated 0 / malformed 7 / md-labelled 146 / md-light 10 / prose 26; b: 165/0/2/131/1/37; repair-probe ok on exactly 1 of 9 malformed rows); (b) recorded D-6 oracle (output-format-m54d6.md §2 L45–52 container table: json 111 / malformed 4 / truncated 39 / md-labelled 143 / md-light 9 / prose 30; §3 L59: repair-probe recoverable 29 of 39 truncated) over the 336 D-6 ok rows incl. 122 `done_reason="length"` rows; (c) N4 malformed/truncated flag parity over the F corpus.
3. **Edge-condition handling** — real corpus edge inputs (the 4 D-6 failed rows with empty outputs) plus synthetic edges (control bytes, unclosed fences, unterminated strings, unbalanced delimiters, invalid tokens, whitespace-only, `done_reason` present/absent both ways per the N3 caveat), all total and deterministically reported.
4. **Consumer robustness** — composition over `conform_output` (N4) and over the raw materialised `response.txt` outputs (user-directed basis); consumer guidance in the contract (label-style and `done_reason` caveats inherited from N3 contract §5).
5. **Failure-mode governance** — deterministic failure-mode summary (per-container, per-failure-class, recovery counts/rates) over the D-6 and F corpora, recorded in the evidence artefacts; explicitly not enforcement (ruling C-2).
6. **Validation suite** — `tests/test_hitl_3_batch_n_n5_parsing_robustness.py` (real-wired; corpus replays; edge conditions; composition; determinism/totality); results under `tests/results/HITL-3/Batch-N/`.
7. **Consumer-facing contract** — `conversation_history/HITL-3/Batch-N/parsing-robustness-contract.md` (`-contract.md` suffix per N-R7).

## 5. Non-Goals

- No N3 scope: no new extraction semantics; the N3 module is consumed read-only through its public API and is not modified — including the container-class comment nuance recorded in §7 (N-S6: surfaced, not silently fixed).
- No N4 scope: no new conformance flags; the N4 module is consumed read-only.
- No in-runtime recovery: no change to any Batch-M-certified surface (persona_executor, provider_runtime, cognition engine, N3/N4 modules); in-runtime recovery would alter certified response surfaces and requires prior authority (§8; work-model §9; session-log.md §5 L235).
- No semantic-recovery claims: a successful closer-append parse is syntactic viability only — no claim that recovered content equals producer intent (output-format-m54d6.md §5 L88–91).
- No enforcement: reporting never gates, blocks, rejects, or alters execution output (ruling C-2, m5s4d6-provider-corpus.py L896–899).
- No prompt or IO-contract changes: label-style conventions are re-validated nowhere (N3 contract §5 L97 caveat inherited); no speculative output-shape steering.
- No cluster cognition work; activation NOT APPROVED (A3; N-R3).
- No ADR-RX-01 implementation — standing pause CARRIED FORWARD (A1).
- No memory-output integration (CR-17 / DP-3) — deferred.
- No placement under docs/architecture/, docs/design/, docs/adr/ — approval-gated (N-R7).
- No re-certification of Batch M deliverables (charter non-goal).
- No Batch M artefact modification: materialisation ledgers, `response.txt` cells, and recorded analysis artefacts are read-only inputs.

## 6. Constraints

| # | Constraint | Source (cited) |
|---|---|---|
| C1 | Governance inherited constraints: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements | session-log.md §4 L146–150 (binding per N-R5) |
| C2 | Operational standing rules: full-suite discipline (N-S1); real-wired tests (N-S5); conflict surfacing (N-S6); pause-and-ask (N-S7); no speculative implementation (N-S8); no unsolicited commits (N-S4) | session-log.md §2 L46–55 |
| C3 | Placement: programme records conversation_history/HITL-3/Batch-N/; results tests/results/HITL-3/Batch-N/; system contracts carry the `-contract.md` suffix | N-R7 (session-log.md §2 L42); repository convention |
| C4 | R-D6-0 / DP-D7-2 behavioural-effect boundary — changes altering runtime behaviour on Batch-M-certified surfaces require authority before implementation — NOT consumed by this unit (§8 governs any future in-runtime recovery fork) | session-log.md §5 L235; work-model §9 |
| C5 | Standing pause: "no ADR-RX-01 implementation" — CARRIED FORWARD | A1 (session-log.md §5 L185–190; N-R4); pause source conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 |
| C6 | Observational-only posture (ruling C-2 — never enforced): robustness/recovery reporting never gates, blocks, rejects, or alters execution output; the N3 probe result is reported, never applied by N3 (N5 owns recovery behaviour, delivered consumer-side) | tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py L896–899; structured_consumption.py L104–109; N3 contract §7 L127 |
| C7 | Determinism: robustness functions are pure functions of their inputs; sorted-key outputs; no wall-clock, no randomness | F-2 methodology fidelity; charter preservation of Determinism (session-log.md §1 L23) |
| C8 | Frozen baseline (Directive 1): Governance Core / DECOR Model / Work Model / Execution Model files are not modified during Batch N; methodology observations are FM items in FUGUE_BASELINE.md only | FUGUE_BASELINE.md §Freeze Integrity Baseline; session-log.md header |
| C9 | Methodology separation (Methodology Separation Directive v1.0): N5 is a charter work unit; methodology findings are FM items, never work units; reconciliation remains a tranche-level activity | Methodology Separation Directive; session-log.md header |
| C10 | Acceptance-oracle precedence: the accepted F corpus and the recorded Batch M analysis artefacts are the oracles; the user-directed `response.txt`/D-6 basis is a validation input that supplements coverage (json-truncated, empty outputs) — the module is never bent to fixtures, and any derived-vs-recorded delta is a contradiction to surface (N-S6) | FM-4; N3/N4 corpus precedent; user direction (§2) |

## 7. Evidence Recovered

### Identity and routing (KNOWN)

- DECOR routed row: "Charter (2026-10-06) — no predecessor routing \| N5 Parsing Robustness \| N5 \| Adopted (charter addition)" — verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L69 (this session).
- Charter unit listing — DECOR.md Work Units L36; session-log.md §4 L101 — verified this session.
- Tranche consumption success criterion includes "parsing robustness is verified" — session-log.md §4 L133.

### N3 recovery-probe provenance (KNOWN — verified at source, this session)

- D-6 origin: `repair_probe` — tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py L81–109: balance-aware closer append (stack/in_str/esc scan; appends `"` when in-string; tries `closers` then `"\n"+closers` via `json.loads`; returns bool); docstring "Balance-aware closer append; observational heuristic only." `classify` L112–144 computes `json_repair_probe_ok` only when `starts_json and not ok` (L140). Supporting ports into the N3 module: regexes L47–49, `strip_fences` L59–69, `parse_leading_json` L72–78.
- N3 module port: `chorais/chorais/runtime/structured_consumption.py` — `repair_probe` L104–136 (verbatim port; docstring "Observational heuristic ONLY: the result is reported, never used to extract or recover content (N5 owns recovery behaviour)"); `classify_output` L139–181 (fenced strip → starts_json → prefix parse → labels/heads; class order ok→json; starts_json ∧ done_reason=="length"→json-truncated; starts_json→json-malformed; n_md≥2→markdown-labelled; n_md==1→markdown-light; else prose); `json_repair_probe_ok` computed only when `starts_json and not ok`; `CONTAINER_CLASSES` L59–67; `StructuredProjection` L280–319; `extract_structured` L338–381.

### F-2 empirical base (KNOWN — verified this session)

- No runtime parser exists; provider output is consumed as opaque text (`PersonaResult.output`) — tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md L5–6.
- F parse profile: strict JSON 147/336 (a) and 165/336 (b); "trunc-JSON repairable 0/0" — the accepted F corpus contains no truncated JSON bodies — structured-consumption-m54f.md L18–22. The recoverable/unrecoverable columns (a: 1/5; b: 0/12) summarise the separate F natural-completion study over its own truncation corpus, not the accepted 672-row corpus (recovery-matrix-m54f.md cross-tab: json-malformed partially_recoverable 6 (a) / 2 (b), recoverable 1 (a)).
- F truncation matrix: 1 row per model flagged truncated@exactly-1024 by token-budget exhaustion (eval_count) — truncation-matrix-m54f.md L9–12, L112–115.

### D-6 corpus base (KNOWN — verified this session, user-directed validation source)

- Ledger `tests/results/HITL-3/Batch-M/materialisations-d6/corpus-m54d6.jsonl`: 340 rows — 336 `status=="ok"`, 4 `failed` with empty outputs (Q3/strategist; Q4/adversarial_critic; Q4/analyst; Q4/chaos_monkey); `done_reason` distribution among all rows: length=122, stop=214, None=4 (verified by direct inspection this session).
- Per-cell materialisations: `outputs.<scenario>/<persona>/response.txt` (+ `prompt.txt`); `response.txt` ≡ ledger `output` byte-identical for 336/336 ok rows (and 336/336 in each F model — 1008/1008 total; 0 mismatch, 0 missing).
- Recorded D-6 oracle — `tests/results/HITL-3/Batch-M/materialisations-d6/output-format-m54d6.md`: §1 L11 truncation 122/336 = 0.3631 (512-budget exhaustion); §2 L45–52 container table (json 111; json-malformed 4; json-truncated 39; markdown-labelled 143; markdown-light 9; prose 30); §3 L54–59 machine readability (strict 111/336; prefix-parseable among truncated 0/122; "json-truncated mid-object: 39; repair-probe recoverable: 29"); §5 L88–91 interpretation ("Truncation destroys machine readability for JSON-container responses (mid-object cuts) … Repairability of truncated JSON bodies is bounded (probe above); this is observational only."); §6 sample truncated tails.

### Derived parity (KNOWN — derived this session with the N3 module, read-only)

- D-6 replay: classifying the 336 ok rows with `classify_output(output, done_reason)` reproduces the recorded D-6 container table exactly: {json 111, json-malformed 4, json-truncated 39, markdown-labelled 143, markdown-light 9, prose 30} — and the recorded recovery count: repair-probe ok on 29 of 39 json-truncated rows (10 not), 0 of 4 json-malformed rows.
- F replay: {json 147, json-malformed 7, markdown-labelled 146, markdown-light 10, prose 26} (a) and {json 165, json-malformed 2, markdown-labelled 131, markdown-light 1, prose 37} (b); json-truncated 0/0 — matching the N3 contract §5 table and F-2 container distribution. All 9 malformed rows: `starts_json=True`, prefix-unparseable, `done_reason="stop"`; repair-probe ok on exactly 1 (model-a, fenced, len 2530); model-b 0/2.

### Definitional clarifications (KNOWN — recorded to prevent mis-citation, N-S6)

1. **"Truncated" has two recorded meanings.** (a) Token-budget exhaustion — `eval_count` at max_tokens (truncation matrices; D-6 122/336); (b) container class `json-truncated` — body starts `{`/`[`, unparseable, `done_reason == "length"` (N3 taxonomy; D-6 `classify` L122–123). The two F rows flagged truncated@exactly-1024 are **markdown containers** (F-a SC-J-tier2-strategic/strategist: done_reason="length" → markdown-labelled; F-b SC-F-intent-creative/ethicist: done_reason="stop" → markdown-light; both `starts_json=False` — verified this session), hence json-truncated 0/0 in the F corpus. No contradiction — different definitions, both recorded; conflating them would misstate coverage.
2. **Container-class count lineage.** F-2 `parse_taxonomy` (m5s4f-natural-completion.py L1411–1418) lists six classes including `json-trailing` but omitting `markdown-light`; the D-6 `classify` emits six classes including `markdown-light` with `json-trailing` tracked as a boolean (`json_trailing_prose`); the N3 `CONTAINER_CLASSES` tuple (L59–67) carries seven names (the union) while its comment cites the six-class F-2 taxonomy; the N3 contract §5 table carries six rows (D-6 style). Recorded nuance; the classes this unit consumes (`json-malformed`, `json-truncated`) are unambiguous across all sources. Not modified (N-S6).

### N4 adoption surface (KNOWN)

- `conform_output(output, *, declared_fields=None, done_reason=None, provider_payload=None, governance_metadata=None)` composes the N3 projection and returns `malformed` (`container ∈ {json-malformed, json-truncated}`) and `truncated` (`container == "json-truncated"`) flags — output-conformance-contract.md §4 L80–81; flags are observational and never repaired (§9 NG3 L160: "recovery is N5 scope; the N3 repair probe is reported only and never used").
- Consumer normalisation reference `normalise_output` (N4 contract §5 L86–102) — the composition surface for normalisation testing under this unit.

### Inference (INFERRED — reasoning stated)

- Consumer-side recovery posture (§2 item 1): rests on the N3 probe docstring ("N5 owns recovery behaviour"), the N3/N4 non-guarantees deferring recovery to N5, ruling C-2, and the behavioural-effect boundary; no authority event is consumed for the consumer-side baseline.
- D-6 as secondary validation base (C10): the D-6 materialisation is an accepted Batch M corpus artefact (its recorded analysis is cited by the Batch M close-out chain); its ok rows are real provider outputs with recorded `done_reason`; supplementing coverage where the accepted F corpus is structurally empty (39 json-truncated rows, 4 empty outputs) is evidence-driven validation, not oracle replacement — classification-fidelity parity remains anchored on the F corpus per N3/N4 precedent.
- Failure-class taxonomy: the empty/unterminated-string/unbalanced-delimiters/invalid-syntax classes are computable from the same deterministic scan the probe performs (string state, delimiter stack); the corpus-derived distribution is recorded in the evidence artefacts at validation time, not assumed now.

### Unknowns (UNKNOWN)

- In-runtime recovery posture (§8): whether recovery will additionally be carried in-runtime — UNKNOWN pending tech-lead decision; no implementation attempted.
- The exact failure-class distribution over the 49 D-6+F JSON-failure rows (39 truncated + 4 malformed D-6, 9 malformed F) — UNKNOWN until the suite derives it; recorded as evidence, never assumed.
- RESOLVED during execution (2026-10-07, session N.8): the failure-class distribution above was derived by the validation suite and recorded in the evidence artefacts — D-6 {unterminated-string 27, unbalanced-delimiters 15, invalid-syntax 1} over 43 failure rows; F-a {4, 1, 2} over 7; F-b {0, 0, 2} over 2; aggregate 52 = {31, 16, 5} (`tests/results/HITL-3/Batch-N/n5-parsing-robustness-evidence.json` → derived_first_time; suite constants TestParseFailureClassification / TestFCorpusReplay / TestD6RecordedOracleReplay). First derivation of the taxonomy over the corpus — no prior recorded oracle existed for these distributions. The §8 in-recovery-posture unknown remains OPEN (non-gating).

## 8. Decision — In-Recovery Posture (OPEN)

Decision: whether recovery behaviour is, in addition to the consumer-side observational layer delivered by this unit, additionally carried in-runtime (e.g. a recovery pass on the delegated/provider path altering certified response surfaces, or carriage of recovery-viability metadata on execution surfaces). Status: OPEN (2026-10-07, session N.8 — per system clock).

Considered options (retained as decision context):

1. Consumer-side observational recovery only — robustness reporting + recovery-viability + failure-mode summaries over consumer-held text; no certified surface changes. DELIVERED BASELINE (this unit).
2. In-runtime recovery pass — a recovery step on the delegated/provider path altering certified output surfaces. NOT SELECTED — requires authority under the behavioural-effect boundary (C4; session-log.md §5 L235; work-model §9).
3. Runtime recovery-metadata carriage — annotating execution surfaces with recovery-viability information without altering output text. NOT SELECTED — touches certified surfaces; requires authority (C4).

Status: OPEN. Does not block unit completion: work-model §5 defines Complete as all expected outputs existing and evidenced; §11 requires open decisions to be resolved only for RECONCILED. Decision authority: Tech Lead. No implementation of options 2/3 has occurred.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Scope bleed into N3 (extraction mechanics) or N4 (conformance flags) via recovery semantics | OPEN (mitigated) | Composition-only posture (§2 item 1); non-goals (§5); N3 contract §7 L127 and N4 contract §9 L160 bound the deferral |
| R2 | Behavioural-effect boundary — any runtime recovery mutation changes certified surfaces without authority | OPEN (standing) | §8 options 2/3; session-log.md §5 L235; work-model §9; no certified surface touched in this unit |
| R3 | Oracle fidelity — derived corpus replays could contradict the recorded D-6/F oracles (e.g. done_reason linkage differences) | RESOLVED (2026-10-07, session N.8) | Recorded oracles cited in §7; derivation pinned this session (D-6 and F distributions + recovery counts reproduce exactly); all oracle match flags true and probe/recovered parity 0 mismatches (`n5-parsing-robustness-evidence.json` → oracle_replay_outcome; suite TestFCorpusReplay/TestD6RecordedOracleReplay); deviations surfaced, never absorbed (N-S6, C10) |
| R4 | Semantic-recovery over-claim — a successful repair-probe parse read as "content recovered" | OPEN (documented) | §2 item 2; output-format-m54d6.md §5 L88–91 (repairability bounded); contract will scope recovery as syntactic viability with explicit no-guarantee marker |
| R5 | `done_reason` fidelity — without `done_reason`, truncated bodies classify as `json-malformed` (N3 contract §5 L99) misread as a contradiction | OPEN (documented) | Suite pins both classifications on a truncated body; caveat inherited and documented in the contract |
| R6 | Failed-row usage — the 4 D-6 `status=="failed"` rows (empty outputs) treated as acceptance-corpus rows would break corpus discipline | OPEN (documented) | They are edge-condition inputs only (§4 item 3); acceptance counts remain over `status=="ok"` rows per N3/N4 precedent (`_rows` filter, n4-replay-derivation.py L47) |
| R7 | Label-style caveat inherited from N3 (`**label:**` colon-inside classifies toward prose) misread as a parser defect | OPEN (documented) | structured-consumption-contract.md §5 L97; inherited and documented in the contract |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Parsing-robustness module (`chorais/runtime/parsing_robustness.py`) — consumer-side, observational-only: robustness report composing the N3 projection + N4 flags; parse-failure classification; recovery-viability reporting (syntactic, no-semantic-guarantee); edge-condition flags; failure-mode summary | Implementation reviewed against C6/C7/C10; exercised by the validation suite (O3) |
| O2 | Consumer-facing contract — `conversation_history/HITL-3/Batch-N/parsing-robustness-contract.md` (`-contract.md` suffix; programme-record placement per N-R7): posture, API, report schema, failure-class taxonomy (corpus-derived), recovery semantics and non-guarantees, edge conditions, oracle baselines | Contract reviewed against the implemented module and cited sources (parity review) |
| O3 | Validation suite — `tests/test_hitl_3_batch_n_n5_parsing_robustness.py`: F-corpus classification/repair replay vs the N3 contract §5 table and §7 derivation; D-6 recorded-oracle replay (container table + recoverable 29/39) over 336 ok rows incl. 122 `done_reason="length"`; N4 flag parity; edge conditions (D-6 empty-output rows + synthetic edges; `done_reason` both ways); consumer composition incl. normalisation identity over materialised `response.txt` outputs; determinism/totality | Suite passes; results recorded under tests/results/HITL-3/Batch-N/ |
| O4 | Evidence artefacts — `n5-parsing-robustness-pytest.txt` + `n5-parsing-robustness-evidence.json` (+ derivation provenance script) under tests/results/HITL-3/Batch-N/ | Files exist and carry the corpus/edge outcomes |
| O5 | Certified-surface cross-check — N2 governance-ingress suite re-run this session, no interference | Cross-check transcript under tests/results/HITL-3/Batch-N/ |
| O6 | Records — this work unit (status transitions), N5_PROCESS_REPORT.md, session-log.md §6 N.8 entry, FUGUE_BASELINE.md FM-item appends (Directive 2 update rule) | Records exist and are internally consistent (three-point status sync, FM-1) |

Verification outcomes (2026-10-07, session N.8 — all outputs delivered):

- **O1 DELIVERED** — `chorais/chorais/runtime/parsing_robustness.py` (372 lines): posture docstring (§2 binding posture, provenance, oracles); `JSON_FAILURE_CONTAINERS` L73; `FAILURE_CLASSES` L80–84; `ParseFailure` L87–95; `RecoveryOutcome` L98–124 (`semantic_guarantee` always `False`, L114); `classify_parse_failure` L152–178; `recover_json` L181–202; `RobustnessReport` L205–242; `robustness_report` L245–291 (composes the N4 `conform_output`; failure layer applies exactly on JSON-failure containers, L265); `FailureModeSummary` L294–321; `failure_mode_summary` L324–372 (loud `ValueError` on unknown container L344 / unknown failure class L357). Module-level smoke verification against the real D-6 corpus preceded suite authoring (oracle parity confirmed pre-suite; one test-side detail-string expectation corrected — module unchanged).
- **O2 DELIVERED** — `conversation_history/HITL-3/Batch-N/parsing-robustness-contract.md` (§1–§10; `-contract.md` suffix per N-R7; programme-record placement; posture/API/schema/taxonomy/recovery/edges/oracles/guarantees/provenance).
- **O3 DELIVERED** — `tests/test_hitl_3_batch_n_n5_parsing_robustness.py`: **51 passed** in 0.56s (`tests/results/HITL-3/Batch-N/n5-parsing-robustness-pytest.txt`) — TestRecoveryPrimitives, TestParseFailureClassification, TestFCorpusReplay, TestD6RecordedOracleReplay, TestEdgeConditions, TestConsumerComposition, TestFailureModeGovernance; corpus replays read-only over the accepted Batch M artefacts incl. the user-directed materialised cells.
- **O4 DELIVERED** — `tests/results/HITL-3/Batch-N/n5-parsing-robustness-evidence.json` (`oracle_replay_outcome.all_matches = true`; `derived_first_time` failure-class distributions) + derivation provenance `n5-recovery-derivation.py` / `n5-recovery-derivation-output.txt` (every oracle match flag true; probe/recovered parity 0 mismatches; 1008/1008 materialised-cell byte-identity and normalisation identity; full 1012-report failure-mode summary).
- **O5 DELIVERED** — certified-surface cross-check: N2 governance-ingress suite re-run, **6 passed** (`n5-session-n2-crosscheck-pytest.txt`); no interference from the N5 module (nothing certified imports it).
- **O6 DELIVERED** — this unit (ACTIVE → COMPLETE, three-point sync: header, §1, §12); `session-log.md` §6 N.8 entry; `N5_PROCESS_REPORT.md`; `FUGUE_BASELINE.md` → v1.5 (FM items from FM-16; Directive 2 update rule).

Remaining risks at completion (disclosed, non-gating): §9 R1 (mitigated — composition-only posture held; no N3/N4 duplication introduced), R2 (standing — no certified surface touched), R4/R5/R6/R7 (documented — scoped by the contract's non-guarantees NG2/NG5 and the §7 pins). §8 In-Recovery Posture remains OPEN — non-gating (work-model §5/§11); fourth Complete-with-open-decision exercise (after N3, N1, N4).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (N-S1, N-R7).
- Real-wired tests preferred (N-S5): corpus replays read accepted Batch M artefacts read-only (ledgers + materialised `response.txt` cells, user-directed basis); edge conditions include real corpus edge rows (D-6 failed-row empty outputs); no live provider calls are required by this unit.
- Every claim cites `<artefact path> <locator>`, verified at point of use; locators recovered from prior artefacts are re-checked (N-S6).
- The oracles are: the accepted F corpus classification/repair outcomes (N3 contract §5 table; §7 derivation) and the recorded D-6 analysis (output-format-m54d6.md §2 container table; §3 L59 recoverable 29 of 39). Deviations are contradictions and are surfaced, never absorbed (N-S6, C10).
- The frozen baseline is not modified (Directive 1, C8); methodology observations are FM items only (C9).
- No commits without explicit user direction (N-S4).
- Session narrative → session-log.md §6; governance state → this unit.

## 12. Session Linkage and Mutation Record

- Work session N.8 (2026-10-07 — per system clock): unit authored (status ACTIVE); authority verified (charter session-log.md §4 L101; DECOR routed row DECOR.md L69 — charter addition, no predecessor routing, no A3 grant applies, §2; A2 binding context session-log.md §5 L194–201); user validation-source direction recorded (§2 — `response.txt`/Batch M materialisations as test basis; 1008/1008 `response.txt` ↔ ledger-output identity verified); evidence recovered and verified at point of use (N3 probe provenance D-6 L81–109 + N3 module L104–136; F-2 parse profile, recovery matrix, truncation matrix; D-6 ledger 340 rows incl. done_reason distribution and 4 empty-output failed rows; recorded D-6 oracle tables; derived D-6 and F replays reproducing the recorded distributions and recovery counts exactly); definitional clarifications recorded (§7: two "truncated" meanings; container-class count lineage); posture resolution recorded (§2, evidence-derived, no authority event consumed); in-recovery-posture fork recorded OPEN (§8). Runtime certified surfaces not mutated; no Batch M artefact modified.
- Work session N.8 (2026-10-07 — per system clock): unit COMPLETED (ACTIVE → COMPLETE). Implementation delivered (O1: `parsing_robustness.py` authored; module-level smoke verification against the real D-6 corpus preceded suite authoring — `done_reason` extraction path `raw_summary.done_reason` established at smoke time and pinned in the suite); contract delivered (O2: `parsing-robustness-contract.md`); validation suite authored and green (O3: 51 passed, `n5-parsing-robustness-pytest.txt`); evidence recorded (O4: `n5-parsing-robustness-evidence.json` — all oracle match flags true, probe/recovered parity 0 mismatches, 1008/1008 materialised-cell byte-identity and normalisation identity; derivation provenance `n5-recovery-derivation.py` / `-output.txt`); certified-surface cross-check green (O5: N2 suite 6 passed); records updated (O6: session-log.md §6 N.8, `N5_PROCESS_REPORT.md`, `FUGUE_BASELINE.md` → v1.5). §7 unknown (failure-class distribution) RESOLVED by derivation — resolution appended in §7, first derivation of the taxonomy (no prior oracle). §9 R3 RESOLVED (oracle fidelity validated; zero deviations). §8 In-Recovery Posture remains OPEN — non-gating (work-model §5/§11); fourth Complete-with-open-decision exercise (after N3, N1, N4). Remaining risks disclosed in §10 verification outcomes. No certified surface mutated; no Batch M artefact modified; frozen baseline untouched (Directive 1); no commits (N-S4). RECONCILED not attempted (tranche-level activity).