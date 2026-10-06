# M.5.4.D-4 Implementation Report — Deterministic Context Derivation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D-4 (DP-D4-1 Option A) |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-02) |
| Mode | Implementation and Infrastructure (context layer built, not consumed) |

Authoritative inputs: D-4 directive; DP-D4-1 Option A as ratified by the
M.5.4.D-3 review; R-D3-1..R-D3-5 rulings; D-2 accepted baseline and gating
precedent; G-2 sequence. Companion contract:
companion contract:
`docs/design/cognition/m5s4d4-context-derivation-design.md` (Context
Derivation Design §1, Classification Contract §2, Intent Derivation Report
§3, Risk Derivation Report §4, Updated Ownership Report §5).

---

## Tech-Lead Acceptance (2026-10-02)

| Field | Value |
| --- | --- |
| M.5.4.D-4 | **ACCEPTED — COMPLETE — CLOSED** |

**Review rulings (verbatim):**

> Context echoing within REALISED EXECUTION STATE is accepted and does not
> constitute trigger activation or context consumption.
>
> risk_score and risk_level remain separate ownership domains.
>
> intent_class and risk_score are now authoritative engine-owned derived
> context surfaces.

Recording: these rulings ratify the interpretation flagged in §7 below — the
adopted reading (echo is materialisation, not activation/consumption) is the
authoritative one; the alternative no-threading reading is retired.
`intent_class` and `risk_score` are authoritative engine-owned derived
surfaces; the `risk_score` / `risk_level` ownership separation is ratified
as stated in the Updated Ownership Report (§5 of the companion design doc).
No trigger activation is authorised by this acceptance (R-D3-1 dual gate
remains: a validation corpus must be authorised and executed); D-5 remains
unauthorised.

---

## 1. Scope Executed

Implemented the engine-owned deterministic context derivation layer
(DP-D4-1 Option A: Context Derivation Only):

- **Derived intent** (`intent_class`) — categorical classification
  (strict / creative / exploratory / strategic) from the existing
  `context.user_intent` via a two-tier explicit/implicit term contract
  (first-match fixed by contract; within-tier category collision →
  fail-closed `ambiguous`).
- **Derived risk** (`risk_score`) — additive evidence-lexicon score
  (sorted-category summation, 1.0 clamp, `no-evidence` absence semantics —
  never 0.0), emitted as a **separate surface**; governance-owned
  `risk_level` untouched (D-3 risk-overload finding honoured).
- **Materialisation integration** (D4-5) — the bundle threads to the prompt
  builder only when at least one surface produced a classification/score
  (D-2 gating precedent); the prompt carries an echo view (digest-bound,
  query never re-carried) projected into REALISED EXECUTION STATE.
- **Explainability** (D4-4) — full machine-readable surface records
  (result/outcome/applied rules/matched terms/decision path/skips) and a
  `derive_context` trace event streamed by the execution caller.
- **Replay** (D4-6) — bundles are pure functions of the query; replay from
  the recorded `source_input` is byte-exact (demonstrated per scenario).

NOT executed (per directive): trigger activation, action execution,
behaviour-mode changes, provider execution, validation-corpus generation,
tier implementation, governance redesign, cluster/arbiter activation.

---

## 2. Mutation Inventory

| # | File | Mutation | Nature |
| --- | --- | --- | --- |
| 1 | `cognition/context/__init__.py` | NEW — package surface re-exporting the derivation contract | Additive |
| 2 | `cognition/context/derivation.py` | NEW — classification contract data + pure derivation functions (`canonicalise_query`, `derive_intent_class`, `derive_risk_score`, `derive_context`, `echo_view`, `has_surfaced_result`), `DERIVATION_VERSION = "1.0.0"` | Additive |
| 3 | `cognition/engine/orchestrator.py` | `PersonaPromptStage` gains trailing field `derived_context: Mapping \| None = None`; derivation step inserted between before-hooks and behaviour evaluation (G-2 position); builder receives `echo_view` under the surfaced-result gate; `_execute_personas` records the gated `derive_context` trace event; module docstring sequence updated | Additive (single NamedTuple field, keyword-constructed sites only) |
| 4 | `cognition/prompt_builder/persona.py` | `build(...)` gains optional `derived_context=None` kwarg; canonicalised carriage after `dynamic_rule_trace`; docstring updated | Additive optional kwarg |
| 5 | `cognition/provider/render.py` | `_realisation_json` projects `derived_context` into REALISED EXECUTION STATE; docstrings updated | Additive prompt-key projection |
| 6 | `tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py` | NEW — 77 tests covering AC-D4-1..10 and RG-1..RG-8 | Test |
| 7 | `tests/results/HITL-3/Batch-M/m5s4d4-context-derivation-evidence.py` | NEW — evidence script (corpus regeneration, matrices, comparisons, regression run) | Evidence |
| 8 | `tests/results/HITL-3/Batch-M/materialisations-d4/` + `matrix-d4.json`, `determinism-evidence-d4.json`, `comparison-d4-vs-d2.json/.md`, `derivation-matrix-d4.json`, `explainability-evidence-d4.json`, `m5s4d4-context-derivation-evidence.txt` | NEW — tranche evidence artefacts | Evidence |

**Not mutated** (verified by accepted-artefact immutability digests and the
accepted 24-file regression suite): grammar (`Chord.g4`), weight engine,
behaviour engine, IO validator, memory, hooks, consensus, metadata, adapters,
registry, `cognition/engine/runtime.py`, `compose_cluster_weights`, all
accepted corpora (`materialisations/`, `-a2/`, `-M-5-4-B/`, `-d1/`, `-d2/`),
all accepted matrices/comparisons/determinism artefacts.

---

## 3. Validation and Evidence

Primary artefact: `tests/results/HITL-3/Batch-M/m5s4d4-context-derivation-evidence.txt`
(**VERDICT: PASS**, 0 failures). Key accepted numbers:

| Check | Result |
| --- | --- |
| Corpus pairs generated / deterministic / review-ready | 160 / 160 / 160 |
| Derived-context materialised pairs | 32 (Q3: 16 intent_class=strategic; Q6: 16 risk_score=0.3) — exactly as predicted |
| Byte parity vs accepted D-2 corpus | 128/160 byte-identical |
| Changed pairs proven derived-context-only (section-split structural proof) | 32/32 — realised section gains exactly `derived_context`; every other section byte-identical |
| USER section identical (RG-2 ingress lineage) | 160/160 |
| `triggered_modes` empty (R-D3-2, no activation) | 160/160 |
| Effective weights == pre-D-4 baseline (no derived consumption, no rule firing) | 160/160 |
| Derivation matrix scenarios (pinned outcomes + replay + fields) | 17/17 (10 corpus questions + 7 synthetic) |
| Bundle determinism (repeated derivation) + replay from recorded source input | OK / byte-exact per scenario |
| Cross-context determinism (alternate execution ids) | 160/160 byte-identical |
| Regression suite (24 accepted files + D-4 module) | 693 passed, 0 failed |
| Accepted-artefact immutability (15 paths, digests before/after) | verified unchanged |
| Grammar digest pinned (RG-8) + no derived productions in grammar | `e61c737d…cf260`, clean |
| Derivation layer purity (no env/network/provider tokens) | clean |

Unit coverage: `tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py` —
77 passed (tier priority, ambiguity fail-closed per tier, no-evidence ≠ 0.0,
word boundaries, clamping, sorted-order arithmetic, blank/invalid inputs,
per-surface error isolation, orchestrator fail-closed byte-parity, echo
reduction, builder/renderer carriage, trace-event gating and ordering,
ingress lineage, corpus-wide persona independence, grammar/purity guards).

---

## 4. Rollback Gates — Evidence Mapping

| Gate | Requirement | Evidence | Result |
| --- | --- | --- | --- |
| RG-1 | Same inputs → same classifications/derived context, always | Triple-derivation bundle digest equality; 160/160 same-context + cross-context prompt determinism; 17/17 replay-identical scenarios | PASS |
| RG-2 | Ingress lineage byte-identical (`query → user_intent`) | USER section identical 160/160 vs accepted D-2; `user_intent`/`input_payload` equality asserted pre/post preparation; echo binds by digest only | PASS |
| RG-3 | Replayability | `derivation-matrix-d4.json`: every scenario re-derived from its recorded `source_input.query` reproduces the bundle byte-canonically | PASS |
| RG-4 | Explainability | Full field sets asserted per surface per outcome class (`explainability-evidence-d4.json`); decision paths, applied rules, matched terms, skips recorded; trace event streamed by execution caller | PASS |
| RG-5 | No trigger activation | `triggered_modes` empty 160/160; modes remain always-active; no trigger execution code written | PASS |
| RG-6 | No behaviour mutation | Effective weights == pre-D-4 baseline 160/160; behaviour engine untouched; no action execution path | PASS |
| RG-7 | No provider dependency | Derivation is pure over the query string; purity token scan clean; no provider/env surface in the layer or the evidence run | PASS |
| RG-8 | No grammar change | `Chord.g4` digest pinned and verified; no derived-context productions in grammar | PASS |

---

## 5. Acceptance Criteria Mapping

| AC | Criterion | Evidence |
| --- | --- | --- |
| AC-D4-1 | Derived intent implemented | `intent_class` surface; corpus + matrix evidence (§3 of design doc) |
| AC-D4-2 | Derived risk surface implemented | `risk_score` surface; separate from `risk_level` (§4) |
| AC-D4-3 | Existing ingress surfaces unchanged | RG-2 evidence; comparison USER lineage 160/160 |
| AC-D4-4 | Classification deterministic | RG-1 evidence; determinism-evidence-d4.json |
| AC-D4-5 | Classification explainable | RG-4 evidence; explainability-evidence-d4.json |
| AC-D4-6 | Replay support demonstrated | RG-3 evidence; per-scenario replay-identical |
| AC-D4-7 | All rollback gates pass | §4 above |
| AC-D4-8 | No trigger activation performed | RG-5 evidence; R-D3-1 honoured |
| AC-D4-9 | No action execution performed | R-D3-3 honoured; no consumer exists |
| AC-D4-10 | Suitable for future validation corpus work | Stable trace schema + `DERIVATION_VERSION`; gated carriage; replayable bundles; comparison baselines established (D-2 ↔ D-4) |

---

## 6. Rollback Assessment (surgical; tree contains authorised tranche work —
`git checkout HEAD --` is prohibited)

The D-4 delta is small and cleanly separable. Surgical rollback, in order:

1. **Orchestrator** — remove the `derived_context` field from
   `PersonaPromptStage` (last field), the derivation block in
   `prepare_persona_prompt`, the `derive_context` trace event in
   `_execute_personas`, and the `cognition.context` import. `prepare_persona_prompt`
   then builds prompts identical to the accepted D-2 path (the D-2 gating
   structure is untouched).
2. **Builder** — drop the `derived_context` kwarg and its carriage block
   (the `dynamic_rule_trace` carriage is untouched).
3. **Renderer** — drop the `derived_context` projection in
   `_realisation_json`.
4. **Package** — delete `cognition/context/` (no other module imports it
   except the orchestrator and the D-4 test/evidence files).
5. **Tests/evidence** — remove `tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py`
   and the D-4 evidence artefacts (all NEW paths; nothing accepted is touched).

Rollback safety properties: no accepted artefact depends on D-4 (immutability
digests verified); the D-2 corpus and matrices remain byte-valid baselines;
the 128 byte-identical corpus pairs and the section-split comparison prove
that D-2 behaviour is recoverable by construction, not by coincidence.
Post-rollback verification: run the 23-file accepted suite (616 tests) and
confirm `materialisations-d2/` digests unchanged.

---

## 7. Materialisation Interpretation — RESOLVED BY TECH-LEAD ACCEPTANCE

The directive contained two clauses that could be read differently; this
tranche committed to one interpretation and flagged it for review
(original analysis preserved below).

**RESOLUTION (2026-10-02 tech-lead acceptance):** the adopted interpretation
is RATIFIED. Context echoing within REALISED EXECUTION STATE is accepted and
does not constitute trigger activation or context consumption. The
alternative no-threading reading is retired. See the Tech-Lead Acceptance
section above.

**Original flagged analysis (for the record):**

- **D4-5** ("Derived context may be surfaced inside REALISED EXECUTION STATE
  … materialisation must reflect realised state, not declared state; prompt
  mutation is permitted only where realised context actually changes"), and
- **SPECIAL INSTRUCTION** ("The purpose of D-4 is to build the context layer.
  The purpose of D-4 is not to use the context layer. Implementation success
  shall be judged on determinism, traceability, explainability and
  replayability. Not on behavioural impact.").

**Interpretation adopted**: "build, not use" means **no cognitive consumer** —
no trigger, weight, action, or behaviour path reads derived values (all
verified unchanged). Prompt echo of realised derivation state is
**materialisation, not activation** — the same principle D-2 applied when it
threaded the dynamic-rule trace on fired rules. Threading follows the D-2
gate pattern exactly: prompts change only where realised derived context
actually emerged (32/160 pairs), everything else is byte-identical to the
accepted D-2 baseline.

**Alternative reading (recorded for the review)**: a stricter construction
would thread nothing at all — stage bundles and traces exist, prompts remain
byte-identical 160/160, and materialisation surfaces derived context only
after D-5 validation authorises it. If the tech lead prefers this reading,
the change is the deletion of step 3 in `prepare_persona_prompt`'s gate plus
the renderer projection (see §6 rollback steps 1/3/5); all determinism,
traceability, explainability and replay evidence is unaffected, because none
of it depends on prompt carriage.

No provider execution occurred in this tranche (AC-A2-5 boundary carried;
AC-D4 evidence is engine-side only).