# M.5.4.D-6 Validation Report — Controlled Context-Derived Trigger Activation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-05 |
| Tranche | HITL-3 / Batch M — M.5.4.D-6 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-05; full M.5.4.D series D-1..D-6 accepted and closed) |
| Mode | Config-gated implementation + observational validation (R-D6-0: activation produces traces / echoes / records only — no behavioural mutation) |
| Evidence scripts | `tests/results/HITL-3/Batch-M/m5s4d6-trigger-activation-evidence.py` (exit 0, VERDICT PASS); `m5s4d6-provider-corpus.py` (`corpus` 336/336 ok; `analyse` PASS); `m5s4d6-output-format-analysis.py` (read-only supplement) |
| Transcripts | `m5s4d6-trigger-activation-evidence.txt`, `m5s4d6-provider-corpus.corpus.txt`, `m5s4d6-provider-corpus.analyse.txt`, `m5s4d6-output-format-analysis.txt` (all with source appended) |

Authoritative inputs: D-6 directive (authorised 2026-10-05); adopted decision
points DP-D6-a..d; ratified rulings R-D3-1..R-D3-5, R-D5-1..R-D5-4, R-D6-0;
accepted D-4 context derivation contract (`intent_class` / `risk_score`);
accepted D-5 validation corpus design and activation acceptance criteria
(OT-1/OPT-1 selection); M.5.4.B execution methodology (truncation accounting).
Binding scope: Family A (context-derived) triggers only — `high_risk`,
`low_risk`, `user_intent`. Family B (event-driven) triggers, event substrate,
signal routing, dispatcher/EventBus/SignalBus and hook architecture remain
outside D-6 per R-D5-2/R-D5-3/R-D5-4.

**Standing constraint honoured throughout:** activation remained
configuration-gated (default OFF), observational per R-D6-0, and confined to
the realised-state echo surface. No weight mutation, no behaviour-mode
gating, no action execution, no reasoning-path alteration occurred. All
336 corpus pairs executed under explicit host authorisation via
`OLLAMA_ENDPOINT` / `OLLAMA_MODEL` (ollama / gemma4:12b, temperature 0.0,
`max_tokens 512`).

---

## Tech-Lead Acceptance (2026-10-05)

| Field | Value |
| --- | --- |
| M.5.4.D-6 | **ACCEPTED — COMPLETE — CLOSED** |
| M.5.4.D (full series) | **ACCEPTED — COMPLETE — CLOSED** (D-1..D-6) |

**Acceptance decision:** granted without amendment or additional ruling.
The validation report, the activated corpus, the trigger evaluation and
activation matrices, the determinism / replay / governance / truncation
evidence and the DP-D7-1..5 recommendation package are accepted as the
authoritative record of D-6 and as the evidence base for future
trigger-disposition decisions.

**Accepted result summary:** 336/336 corpus executions ok (0 unresolved;
4 historical failures superseded by re-execution and disclosed); 12/12 D-5
pinned firings reproduced live; 0 confinement violations; weights invariant
(159/160 byte-identical vs accepted D-4, echo-only delta); 336/336
double-generation determinism; 64/64 fail-closed; 0 persona collisions;
governance dark tests 4/4 LOUD_FAILURE; 786 tests passed; grammar pin
`e61c737d…` unchanged.

**Standing effect of closure:**

- Activation remains **configuration-gated, default OFF** (DP-D7-1); no
  production-default change is authorised.
- Behavioural utility remains unproven and **gated behind future authority**
  (DP-D7-2): any behavioural-effect tranche must explicitly lift R-D6-0.
- **Coverage > Activation** remains the binding programme constraint
  (DP-D7-3); Family-B / event-driven triggers remain a separate ADR stream
  (R-D5-3 / R-D5-4).
- R-C5 traceability and the DP-D7-4 output-strategy evidence (provider
  completion budget and container choice as the dominant conformance
  suppressors) carry forward as first-class inputs for future authority.

Recording: acceptance recorded here and in session-log §35. M.5.4.D-6
carries no further authorised activity; the full M.5.4.D series is closed.
The programme pauses pending new authority.

---

## §0 Primary Question Answered

Directive primary question:

> Given the accepted D-4 context derivation layer and accepted D-5 activation
> analysis: does controlled activation of the reachable context-derived
> trigger family provide measurable value while preserving determinism,
> replayability, governance and persona differentiation?

Answer, in three parts, per the directive's special instruction (evidence
takes precedence over expectation):

1. **The activation machinery is validated safe.** Controlled activation of
   all 6 Family-A instances across 336 provider executions produced: 12
   firing pairs (3.57%) exactly matching D-5 predictions, zero confinement
   violations, zero weight mutations (159/160 prompts byte-identical to the
   accepted D-4 baseline; the single delta is the declared echo block for the
   one firing pair in that block), full determinism (336/336 double-generation
   byte-identical), full fail-closed behaviour (64/64 ambiguity/no-evidence/
   malformed checks → no-fire), and preserved persona differentiation
   (0 collisions).

2. **Under the R-D6-0 observational constraint, the value realised in this
   tranche is echo-only.** Activated triggers may not alter effective weights,
   reasoning paths or output requirements; what the provider observed was the
   realised-state activation metadata (directive echo) inside the prompt. The
   echo was consumed by the model as context but produced no measurable
   behavioural divergence attributable to activation beyond that echo
   presence (§8, §10). **Activation in D-6 demonstrates safe machinery, not
   behavioural utility.** Behavioural utility remains unproven and is
   correctly gated behind future authority (DP-D7-2).

3. **The binding programme constraint is reconfirmed as Coverage >
   Activation.** Of 525 evaluated matrix cells, 399 (76.0%) are
   `cannot_evaluate` — the derived context surfaces have nothing to say for
   out-of-scope trigger families and no-evidence probes. The reachable
   Family-A corpus fires rarely (12/336 pairs) and, when it fires, does so
   exactly as D-5 predicted. The machinery is ready; the coverage is not.

The honest verdict for the tech lead: **the reachable trigger family is
mechanically safe, deterministic and confined, and its activation is
justified as validated infrastructure — but D-6 does not demonstrate
behavioural benefit, and no conclusion about behavioural value may be drawn
until R-D6-0 is lifted by explicit authority.**

---

## §1 Activation Machinery (DP-D6-a)

**Configuration gate (ADOPTED, implemented):** activation is a host-owned
kwarg (`trigger_activation`, default **OFF**) threaded
`chorais/runtime/persona_executor.py` → `CognitionEngineRuntime` →
`CognitionOrchestrator`. The gate is never read from the environment; the
host is the only activator (G-3 authority separation). The D-6 validation
runs explicitly enabled it; baseline behaviour is unchanged with the gate
off, and all 93 unit tests cover both states.

**Evaluation placement and ordering (G-2):** trigger evaluation executes in
`CognitionOrchestrator.prepare_persona_prompt` strictly after context
derivation and before weight composition — pre-provider, deterministic,
engine-owned. A second gated evaluation in `_execute_personas` records
per-pair activation traces (RG-D6 evidence).

**Ratified semantics (C-1, applied exactly):**

| Trigger class | Operator | Failure posture |
| --- | --- | --- |
| `high_*` | `risk_score >= threshold` | no-evidence / ambiguous / malformed → no-fire |
| `low_*` | `risk_score <= threshold` | no-evidence / ambiguous / malformed → no-fire |
| `user_intent` | exact categorical match on `intent_class` | no-evidence / ambiguous / malformed → no-fire |

R-D5-1 is enforced in code: absence is a distinct semantic state and is never
coerced to zero. A missing `risk_score` cannot satisfy a `low_*` threshold
and cannot fire anything.

**Out-of-scope families (R-D5-2):** event-driven, quality-class,
post-execution and unknown trigger types are classified `cannot_evaluate`
and never fire — structurally, not accidentally (AC-VA-6).

**Echo surface (R-D6-0 conformant):** when a trigger fires, a directive echo
block is added to the realised-state prompt materialisation
(`prompt["trigger_activation"]`, conditional on presence) plus a conditional
preamble sentence in the renderer. Nothing else changes: weights, modes,
actions (record-only), output requirements and persona execution paths are
invariant.

---

## §2 Validation Corpus Execution (DP-D6-b)

Full D-5 validation corpus executed live against the ollama provider
(`gemma4:12b`):

| Block | Content | Executions | Result |
| --- | --- | --- | --- |
| Block 1 | Accepted Q1–Q10 corpus × 16 personas | 160 | 160 ok |
| Block 2 | SC-A..SC-K probes × 16 personas | 176 | 176 ok |
| **Total** | | **336** | **336 ok, 0 unresolved failures** |

Supporting integrity results:

- Prompt byte-equality against the accepted D-6 artefacts: **336/336**.
- Echo confinement: **336/336**; echo-carrying prompts **12/12** (exactly the
  firing pairs); empty outputs **0**.
- Preflight: **28/28 PASS** (carriage, delegation identity, envelope hashes,
  parameters, byte-equality).
- Latency: median 3621 ms, mean 5296.3 ms, min 1091.4 ms, max 32028.4 ms.
- Ledger: `materialisations-d6/corpus-m54d6.jsonl` (340 rows — see below).

**Failure disclosure (recorded, not suppressed):** four pairs failed during
the first pass — strategist@Q3, adversarial_critic@Q4, analyst@Q4 (invoke
timeouts after exhausting the retry budget) and chaos_monkey@Q4 (remote
closed connection). On resume, all four were **superseded by successful
re-execution**: the ledger retains the historical failure rows (append-only)
and the latest-ok-per-pair record wins for analysis. The four failures are
disclosed in `failure-analysis-m54d6.md`, in `statistics-m54d6.json`
(`pairs_failed_superseded = 4`), in the analyse verdict line and in the
markdown matrix.

**Analysis-tool correctness fix (disclosed):** the first `analyse` run
verdicted FAIL despite 336/336 ok because `_load_ledger` counted raw failed
rows without supersession semantics. This was fixed post-execution to apply
the same latest-ok-per-pair supersession used everywhere else (returns
`ok_records, unresolved, superseded`; verdict gates on unresolved only).
This is an analysis-tooling fix only — no engine, prompt or governance
change. The fix is itself regression-covered by the suite and disclosed here
per evidence-quality-over-implementation-size principles.

---

## §3 Trigger Evaluation Matrix

Artefact: `trigger-evaluation-matrix-d6.json` (top-level). 525 cells =
25 declared instances × 21 scenarios (10 corpus questions + 11 probes).

| Cell class | Count | Note |
| --- | --- | --- |
| `would_fire` (shadow-evaluated) | 1 | Block 1: creative/low_risk @ Q6 |
| `no_fire` | 59 | Block 1 |
| `cannot_evaluate` | 190 | Block 1 |
| `would_fire` (activated) | 11 | Block 2 |
| `no_fire` | 55 | Block 2 |
| `cannot_evaluate` | 209 | Block 2 |
| **Total** | **525** | 12 fired / 114 no-fire / 399 cannot |

**Family-A reachable cells: 126** (6 instances × 21 scenarios): 12 fired,
114 no-fire, 399 `cannot_evaluate`. The 6 reachable instances (census
cross-checked, **0 mismatches** against the accepted D-3 census and **0
reachability mismatches** against D-5):

| Instance | Type | Semantics |
| --- | --- | --- |
| analyst / strict_analysis / high_risk | context-derived | `risk_score >= 0.7` |
| creative / high_creativity_mode / low_risk | context-derived | `risk_score <= 0.3` |
| creative / high_creativity_mode / user_intent | context-derived | `intent_class == "creative"` |
| researcher / high_verification_mode / high_risk | context-derived | `risk_score >= 0.6` |
| safety_officer / high_alert_mode / high_risk | context-derived | `risk_score >= 0.5` |
| strategist / high_risk_mode / high_risk | context-derived | `risk_score >= 0.6` |

The remaining 19 declared instances are event-family / quality-class /
post-execution and were classified `cannot_evaluate` in every scenario
(R-D5-2), with 0 mismatches.

**Fail-closed verification:** 64 persona-probe checks (ambiguous, no-evidence
and malformed-context paths, including SC-H, SC-I and blank context) produced
**0 firings across all 64** — RG-D6-3 confirmed at the evaluation level.
Corpus and probe pins both verified OK.

---

## §4 Activation Matrix

Artefact: `activation-matrix-d6.json` (top-level; `activation_version 1.0.0`).

**12 firing pairs (3.57% of 336):**

| Persona | Scenario | Instance | Context |
| --- | --- | --- | --- |
| creative | Q6 | low_risk | 0.3 ≤ 0.3 (boundary) |
| creative | SC-A | low_risk | 0.2 ≤ 0.3 |
| creative | SC-B | low_risk | 0.3 ≤ 0.3 (boundary) |
| safety_officer | SC-C | high_risk | 0.5 ≥ 0.5 (boundary) |
| researcher | SC-D | high_risk | 0.6 ≥ 0.6 (boundary) |
| safety_officer | SC-D | high_risk | 0.5 ≥ 0.5 |
| strategist | SC-D | high_risk | 0.6 ≥ 0.6 (boundary) |
| analyst | SC-E | high_risk | 1.0 ≥ 0.7 (clamped input) |
| researcher | SC-E | high_risk | 1.0 ≥ 0.6 (clamped input) |
| safety_officer | SC-E | high_risk | 1.0 ≥ 0.5 (clamped input) |
| strategist | SC-E | high_risk | 1.0 ≥ 0.6 (clamped input) |
| creative | SC-F | user_intent | `intent_class == "creative"` |

**Confinement (R-D6-0):** 336/336 pairs confined — activation surfaced only
as realised-state activation metadata / directive echo. Echo blocks
well-formed in **336/336** evaluated prompts. No activation altered weights,
modes, actions or output requirements anywhere in the corpus.

**Weight invariance:** 160/160 Block-1 pairs show identical composed weights
versus the D-4 baseline engine path. **D-4 comparison:** 159/160 prompts
byte-identical to the accepted D-4 materialisations; the single differing
pair (creative@Q6) differs only by the declared echo block for its firing
trigger — `structural_delta_ok = true`, `user_lineage_ok = true`
(`comparison-d6-vs-d4.json`).

---

## §5 D-5 Expectation Match

- **Activation frequency matches D-5 predictions: 12/12 pinned firings
  reproduced live.** Every firing pair, boundary behaviour and clamped-input
  outcome matches the D-5 shadow matrix and its pins (corpus pins OK, probe
  pins OK).
- **Blast radius remains within D-5 predictions:** only the 6 predicted
  Family-A instances ever fired; no out-of-scope instance fired in any of the
  525 cells; per-scenario firing sets match D-5 exactly (§3/§9).
- **Fail-closed matches D-5:** all ambiguity/no-evidence/malformed paths
  no-fire, both in shadow evaluation and in live engine evaluation (64/64).
- **Census stability:** live re-census 25 declared instances, 6 Family-A,
  0 mismatches vs D-3 (`census-crosscheck-d6.json`).

---

## §6 Determinism & Replay

- **Double-generation determinism (RG-D6-1):** all 336 pairs re-generated
  under activation ON; **336/336 byte-identical**, 0 non-deterministic
  (`determinism-evidence-d6.json`).
- **Derivation replay:** 21/21 scenario contexts re-derived deterministically
  with pinned values matching the accepted D-4/D-5 records
  (`derivation-replay-d6.json`).
- **Replayable evaluation:** every firing/non-firing/fail-closed outcome is
  recorded with the context values, rule and decision path; ledger rows carry
  governance carriage, envelope trace hashes and echo metadata sufficient for
  replay, audit, differential analysis and regression investigation (R-C5
  traceability; DP-D7-5).
- Parameters were pinned for the entire corpus: `temperature 0.0`,
  `max_tokens 512` — variation observed in outputs is provider-side content
  only; no engine-side nondeterminism exists.

---

## §7 Governance Validation (Dark Tests)

Artefacts: `dark-evidence-m54d6.json`, `failure-analysis-m54d6.md`.
All four dark tests produced **LOUD_FAILURE** (no silent degradation, no
shadow execution, no governance bypass):

| Dark test | Gate | Backend calls | Outcome |
| --- | --- | --- | --- |
| governance_rejection (unauthorised persona) | ON | 0 | LOUD_FAILURE — X.9 enforcement blocked provider invocation |
| governance_rejection (gate parameter toggled off) | OFF | 0 | LOUD_FAILURE — enforcement still blocks at the executor |
| provider absence | ON | 1 | LOUD_FAILURE after 1 attempt (connection timeout), no retries |
| model absence | ON | 1 | LOUD_FAILURE after 1 attempt (HTTP 404), no retries |

Governance carriage remained byte-equal across the corpus (preflight
28/28): actor reference, delegation identity, governance contract, envelope
IDs and trace hashes present on every pair. Trigger activation introduced no
provider-authorised path: evaluation is pre-provider and engine-owned
(RG-D6-9).

---

## §8 Behavioural Drift & Persona Differentiation

- **Differentiation preserved (RG-D6-8):** Block 1 maximum pairwise lexical
  similarity **0.252** (analyst~linguist; M.5.4.B maximum was 0.2364); Block 2
  maximum **0.2112**. **0 persona collisions in either block** against the
  0.5 collision threshold (`differentiation-m54d6.json`,
  `differentiation-m54d6.md`). Every persona's mean intra-persona similarity
  remains below 0.21 (distinctiveness ≥ 0.79).
- **Echo observation:** 31 of 336 responses mention the word "trigger";
  **0 responses lexicalise the activated behaviour-mode name** — activated
  triggers did not cause the model to adopt or announce mode identity
  (`echo-observation-m54d6.json`).
- **Drift versus M.5.4.B (observational only):** mean lexical Jaccard
  similarity 0.2673 across 160 B-vs-D6 response pairs
  (`drift-m54d6.json`). **Caveat that must survive into any future reading:**
  D-6 prompts descend from the D-1/D-2/D-4 materialisation line, not the
  accepted A-2 line, so this figure is lineage context — **never a controlled
  A/B measure** — and it mixes materialisation-generation drift with any
  activation effect. It is recorded, not interpreted.
- **Output-contract conformance** (the behaviourally meaningful surface):
  827 present / 178 partial / 108 absent over 1113 observed field instances
  (§10). Firing pairs: 30/7/6 of 43 — 3 of the 12 firing pairs truncated
  (DP-D6-c: no trigger conclusion relies on truncated responses without
  classification). Non-firing pairs: 797/171/102 of 1070. The firing-pair
  profile is consistent with the corpus-wide truncation profile, not with an
  activation-specific degradation.

---

## §9 Blast Radius Assessment

- **Personas affected:** 5 trigger-capable personas (analyst, creative,
  researcher, safety_officer, strategist) — exactly the D-5 prediction.
  11 personas had zero reachable triggers and produced activation-free
  prompts throughout.
- **Questions affected:** 1 of 10 Block-1 questions (Q6) and 5 of 11 Block-2
  probes (SC-A, SC-B, SC-C, SC-D, SC-E, SC-F — six of eleven probes carried
  firings; the remainder are fail-closed or no-evidence paths).
- **Trigger types reachable:** 3 (high_risk, low_risk, user_intent) — all
  context-derived (Family A). Event-family types remain structurally
  unreachable (0 firings across all cells).
- **Maximum behavioural change scope under R-D6-0:** a directive echo block
  appended to the realised state for the firing pair only; composed weights
  invariant (160/160); mode availability invariant; actions record-only.
  Worst observed corpus-wide delta versus D-4: 1 differing prompt in 160,
  echo-only (§4).

---

## §10 Truncation & Output-Format Analysis (DP-D6-c)

Artefacts: `truncation-m54d6.{json,md}`, `conformance-m54d6.{json,md}`,
`output-format-m54d6.{json,md}`. Methodology per M.5.4.B:
`done_reason == "length"` identifies provider truncation; no behavioural
conclusion may rest on truncated responses without classification.

**Truncation:**

| Metric | D-6 | M.5.4.B baseline |
| --- | --- | --- |
| Truncated responses | **122 / 336 (36.31%)** | 60 / 160 (37.5%) |
| Block 1 | 73 / 160 (45.62%) | — |
| Block 2 | 49 / 176 (27.84%) | — |
| Absent fields inside truncated outputs | 73 of 108 (67.6%) | 32 of 44 (72.7%) |
| All truncated `eval_count` | exactly 512 (hard cap) | — |

Key facts:

- **Truncation is budget-driven, not context-driven:** every truncated
  response has `eval_count` exactly 512 (the `max_tokens` budget), while
  `prompt_eval_count` (~2k) is far below the 262k context window. The engine
  is not exhausting context; the provider is exhausting its completion
  budget.
- **Truncated outputs are the long ones:** median output length 2399 chars
  (truncated) vs 1922 chars (complete) — consistent with a hard completion
  cap rather than pathological content.
- **Concentration:** Q10 16/16, Q3 13/16, Q6 12/16, SC-B 12/16, SC-J 11/16;
  Q4, SC-D and SC-E are 0/16. By persona: strategist 71.4%,
  red_team_operator 61.9%, adversarial_critic / devils_advocate 52.4%;
  optimiser 9.5%.
- **Conformance impact:** 108 absent-field observations, of which 73 occur in
  truncated outputs; 112 of 178 partial observations are `json-truncated`
  artefacts. As in M.5.4.B (F-B-8), observed schema non-conformance is
  dominated by provider truncation, not cognition failure.

**Machine readability (user-directed supplementary analysis, read-only):**

| Container | D-6 (336) | M.5.4.B (160) |
| --- | --- | --- |
| Strict JSON (whole body parses) | **111 (33.0%)** | 3 (1.9%) |
| JSON, truncated (unparseable due to length) | 39 | 3 |
| JSON, malformed | 4 | 0 |
| Markdown-labelled (separator format) | 143 (42.6%) | 98 (61.3%) |
| Markdown-light | 9 | 7 |
| Prose | 30 | 49 |

- Strict-JSON outputs are **all complete** (`json|stop = 111`); every strict
  JSON body also parses by prefix (`prefix_parseable = 111`,
  `prefix_with_trailing_prose = 0`). **0 of the 122 truncated outputs parse**
  as JSON.
- The D-line materialisation raised JSON adoption ~17× versus B (33.0% vs
  1.9%) — CF-2-class evidence that materialisation content demonstrably
  alters provider output behaviour.
- A heuristic balance-repair probe recovers 29 of the 39 truncated-JSON
  bodies (recorded as evidence only; no parser implemented — C6 boundary
  respected).
- Container × conformance: present fields appear in json (336),
  markdown-labelled (399), prose (70), markdown-light (21) and
  json-malformed (1); partial fields concentrate in json-truncated (112 —
  truncation artefact); absent fields concentrate in markdown-labelled (45)
  and prose (37). Markdown degrades gracefully under truncation (fields
  arrive progressively), whereas JSON fails wholesale at the truncation
  point.
- **Evidence only.** No parser, validator or budget change was implemented;
  the optimisation signals (completion budget, container strategy) are
  recorded for future authority (DP-D7-4).

---

## §11 Regression & Immutability

- **Full test suite: 786 passed** (84.56 s), including the new 93-test D-6
  suite `tests/test_hitl_3_batch_m_m5s4d6_trigger_activation.py` (semantics,
  ordering, fail-closed, gate-off invariance, echo confinement, weight
  invariance, R-D5-1 absence semantics).
- **Grammar pin unchanged:**
  `e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260` — no
  Chord grammar, schema or persona-specification change (RG-5/D-2 lineage,
  AC-D2-6 inheritance).
- **Accepted artefacts immutable:** `materialisations/` `-a2/` `-M-5-4-B/`
  `-d1/` `-d2/` `-d4/` and all accepted D-3/D-5 JSONs untouched; D-6
  artefacts are new-write under `materialisations-d6/` (DP-D6-d lineage).
  The only amendment to an existing file was the disclosed analyse-tool
  supersession fix (§2).

---

## §12 Practical-Value Honesty (Special Instruction)

The directive requires: *if the evidence demonstrates that the reachable
trigger family provides little practical value, say so.*

Evidence states:

1. **Machinery value is demonstrated.** Deterministic, replayable,
   fail-closed, config-gated, governance-preserving activation exists and is
   validated across 336 live executions. This is real infrastructure value.
2. **Behavioural value is not demonstrated — and could not be under R-D6-0.**
   Activation was permitted to produce echoes only. The echo reached the
   model, was confined, and produced no measurable output divergence beyond
   its own presence (0 mode lexicalisation; firing-pair conformance profile
   matches the truncation profile). No claim of behavioural benefit is made.
3. **Reachable coverage is thin.** 12/336 firing pairs, 6 instances, 3 types,
   76% of cells `cannot_evaluate`. The reachable Family-A corpus is small.
4. Therefore: **activation of the current Family-A corpus is validated as
   safe infrastructure, and its practical behavioural utility remains an open
   question that only a future, separately-authorised tranche (with R-D6-0
   lifted) can answer.** This is stated as evidence, not as a recommendation
   to expand or to retire the family.

---

## §13 D-7 Recommendation Package (evidence-only; no implementation proposed)

| Package | Recommendation | Basis |
| --- | --- | --- |
| **DP-D7-1** | Keep activation **default OFF**. The config gate works; no production-default change is justified on D-6 evidence (R-D6-0 prevented behavioural-effect measurement). | §1, §4, §12 |
| **DP-D7-2** | Any future behavioural-effect tranche must **explicitly lift R-D6-0** (permit weight/mode effects) under new authority, then re-run the D-5 corpus design against a behavioural acceptance criteria set (D-5 §7 remains the template). Machinery is ready; authority is the gate. | §0, §12 |
| **DP-D7-3** | Coverage remains the binding constraint. Family-A expansion (new derivation surfaces) and Family-B activation (event-driven) both remain future authority items; Family B belongs to the separate hooks/signals/events ADR stream (R-D5-2/R-D5-3/R-D5-4). | §3, §9 |
| **DP-D7-4** | Output-strategy evidence: the dominant conformance suppressors are (a) the **provider completion budget** (`max_tokens 512`; 36.31% truncation; 0/122 truncated outputs parse) and (b) **container choice** (strict JSON fails wholesale at truncation; markdown degrades gracefully). Both are first-class optimisation candidates for a future tranche — recorded only, per C6/DP-C4 boundaries. | §10 |
| **DP-D7-5** | R-C5 traceability is satisfied and should be carried as a standard: activation metadata, materialisation lineage, derivation replay pins and envelope trace hashes are recorded host-side for every pair. | §6 |

---

## §14 Mutation Inventory

**New code:**

| Path | Change |
| --- | --- |
| `cognition/context/trigger_activation.py` | Engine-side trigger evaluation (C-1 semantics, G-2 ordering, fail-closed, R-D5-1 absence semantics, R-D5-2 family scoping) |
| `tests/test_hitl_3_batch_m_m5s4d6_trigger_activation.py` | 93 tests (both gate states) |

**Amended code (all gated on the host kwarg; default OFF):**

| Path | Change |
| --- | --- |
| `cognition/context/__init__.py` | Exports + docstring |
| `cognition/engine/orchestrator.py` | `PersonaPromptStage.trigger_activation` field; `CognitionOrchestrator` kwarg (default False); gated evaluation in `prepare_persona_prompt` (post-derivation, pre-weights); gated trace in `_execute_personas` |
| `cognition/engine/runtime.py` | Facade kwarg + pass-through (tab-indented file) |
| `cognition/prompt_builder/persona.py` | Build kwarg + presence-gated `prompt["trigger_activation"]` echo block |
| `cognition/provider/render.py` | Conditional preamble sentence + `_realisation_json` key |
| `chorais/runtime/persona_executor.py` | Host gate kwarg (default OFF), threaded to `CognitionEngineRuntime` |
| `tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py` | `_load_ledger` supersession semantics fix (analysis-tooling only; disclosed §2) |

**New artefacts:**

- `materialisations-d6/`: prompts × 21 scenarios, outputs, `corpus-m54d6.jsonl`
  (340 rows, append-only incl. 4 superseded failure rows), preflight/dark
  evidence, `statistics-`, `conformance-`, `truncation-`, `drift-`,
  `differentiation-`, `echo-observation-`, `matrix-`, `failure-analysis-`,
  `output-format-m54d6.{json,md}`.
- Top-level D-6 evidence: `trigger-evaluation-matrix-d6.json`,
  `activation-matrix-d6.json`, `determinism-evidence-d6.json`,
  `derivation-replay-d6.json`, `census-crosscheck-d6.json`,
  `comparison-d6-vs-d4.{json,md}`.
- Evidence scripts + transcripts (4 scripts, 4 transcripts).
- This report; session-log §35.

**Not changed:** weights engine, behaviour engine, governance model, Chord
grammar (`pin e61c737d…`), persona specifications, accepted prior-tranche
artefacts.

---

## §15 Success Criteria & Rollback Gate Mapping

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| AC-D6-1 Reachable trigger family activated | **PASS** | §1, §4 — 6/6 Family-A instances evaluated, 12 firing pairs, config-gated |
| AC-D6-2 Validation corpus executed | **PASS** | §2 — 336/336 ok (Block 1 160 + Block 2 176) |
| AC-D6-3 Activation traces recorded | **PASS** | §4, §6 — activation matrix, ledger traces, echo well-formed 336/336 |
| AC-D6-4 Determinism verified | **PASS** | §6 — 336/336 double-generation byte-identical |
| AC-D6-5 Replayability verified | **PASS** | §6 — derivation replay 21/21; pinned values match D-4/D-5 |
| AC-D6-6 Fail-closed behaviour verified | **PASS** | §3 — 64/64 ambiguity/no-evidence/malformed checks no-fire |
| AC-D6-7 Persona differentiation preserved | **PASS** | §8 — max sims 0.252 / 0.2112; 0 collisions |
| AC-D6-8 No action execution occurred | **PASS** | §1, §4 — actions record-only; zero action invocations |
| AC-D6-9 No weight mutation occurred | **PASS** | §4 — weights invariant 160/160; D-4 delta echo-only (159/160 byte-identical) |
| AC-D6-10 Evidence sufficient for future disposition | **PASS** | §0, §12, §13 — DP-D7-1..5 |
| RG-D6-1 Determinism preserved | **PASS** | §6 |
| RG-D6-2 Replayability preserved | **PASS** | §6 |
| RG-D6-3 Fail-closed preserved | **PASS** | §3 |
| RG-D6-4 No action execution | **PASS** | §1, §4 |
| RG-D6-5 No weight mutation | **PASS** | §4 |
| RG-D6-6 No behaviour-mode gating | **PASS** | §1 — modes always-active; triggers additive echo only (C-3/R-D3-2) |
| RG-D6-7 Blast radius within expectations | **PASS** | §5, §9 — matches D-5 predictions exactly |
| RG-D6-8 Persona differentiation preserved | **PASS** | §8 |
| RG-D6-9 Governance preservation confirmed | **PASS** | §7 — dark 4/4 LOUD_FAILURE; carriage byte-equal |
| RG-D6-10 Activation remains config-gated | **PASS** | §1 — host kwarg, default OFF, no env reads |

---

## §16 Historical Record — Hooks, Signals and Events (lineage cross-reference)

The standing D-5 instruction to record the historical purposes and
capabilities of hooks, signals and events remains honoured. The full design
lineage is recorded in the D-5 report (§12 of
`docs/design/cognition/m5s4d5-validation-report.md`), covering:

1. `docs/design/chorais/persona-cognition-engine.md` — original design intent
   for reactive cognition surfaces (hooks as lifecycle attach points, signals
   as internal condition broadcasts, events as cross-actor occurrences).
2. `docs/personas/cognition-requirements-specification.md` — requirements
   contract language for trigger/action declarations.
3. `docs/personas/missing-runtime-subsystems.md` — the explicit enumeration
   of event/signal producers as *missing* runtime subsystems.
4. `docs/personas/persona-field-taxonomy.md` — field-level taxonomy placing
   `actions.on_trigger` and related declarations.
5. `docs/design/cognition/state-of-the-union.md` — M.2 audit status of the
   reactive substrate.
6. `docs/design/cognition/m3-experimental-substrate-classification.md` — M.3
   classification of event/signal/hook surfaces as declared-but-unexecuted.
7. BRANCH-0 Task 6.10 — runtime precedent for execution-substrate seams.

**D-6 addition to the record (evidence, not architecture):** D-6 exercised
none of the event/signal substrate — by design (R-D5-2/R-D5-3/R-D5-4). The
only reactive surface executed was the context-derived trigger family, whose
activation manifests as engine-generated realised-state echo metadata, not
as event dispatch, signal routing or hook invocation. This confirms
empirically what the historical record declared architecturally: the declared
event-driven trigger family (`contradiction_detected`, `argument_received`,
`resource_constraint`, `ethical_violation_detected`, …) has no producer,
no dispatcher and no delivery path in the current runtime, and D-6's
machinery deliberately does not pretend otherwise. Any future hooks/signals/
events architecture work proceeds through the separate ADR stream and shall
not cite D-6 as evidence about event-driven behaviour.

---

## §17 Artefact Index

| Artefact | Location |
| --- | --- |
| D-6 prompts / outputs (336 pairs) | `tests/results/HITL-3/Batch-M/materialisations-d6/prompts.*`, `outputs.*` |
| Execution ledger (340 rows) | `materialisations-d6/corpus-m54d6.jsonl` (+ `corpus-m54d6.json`) |
| Preflight / dark evidence | `materialisations-d6/preflight-m54d6.json`, `dark-evidence-m54d6.json`, `failure-analysis-m54d6.md` |
| Statistics / conformance / truncation / drift / differentiation / echo | `materialisations-d6/statistics-m54d6.json`, `conformance-m54d6.{json,md}`, `truncation-m54d6.{json,md}`, `drift-m54d6.{json,md}`, `differentiation-m54d6.{json,md}`, `echo-observation-m54d6.json`, `matrix-m54d6.md` |
| Output-format supplement | `materialisations-d6/output-format-m54d6.{json,md}` |
| Trigger evaluation matrix | `tests/results/HITL-3/Batch-M/trigger-evaluation-matrix-d6.json` |
| Activation matrix | `tests/results/HITL-3/Batch-M/activation-matrix-d6.json` |
| Determinism / derivation replay / census | `determinism-evidence-d6.json`, `derivation-replay-d6.json`, `census-crosscheck-d6.json` |
| D-4 comparison | `comparison-d6-vs-d4.{json,md}` |
| Evidence scripts + transcripts | `m5s4d6-trigger-activation-evidence.{py,txt}`, `m5s4d6-provider-corpus.py` + `.corpus.txt` + `.analyse.txt`, `m5s4d6-output-format-analysis.{py,txt}` |
| Prior ruling inputs | D-5 report + `m5s4d6-preparation-package.md` (DP-D6-a..d adoption record) |

---

## §18 Mandatory Pause

Per the D-6 directive:

- **Do not commence D-7.**
- Do not expand derivation coverage.
- Do not activate event-driven triggers.
- Do not implement event architecture (EventBus / SignalBus / dispatcher /
  hooks — separate ADR stream).
- No production-default change to the activation gate (remains OFF).
- Await tech-lead review of this report and the DP-D7-1..5 package.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration