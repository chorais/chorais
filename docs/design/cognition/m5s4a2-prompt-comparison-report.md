# M.5.4.A-2 Prompt Comparison Report — A-2 vs Accepted M.5.4.A Baseline

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5, stage M.5.4.A-2 (AC-A2-8 deliverable) |
| Status | COMPLETE — RECORD-ONLY ANALYSIS |
| Mode | Corpus comparison; no provider execution, no OLLAMA, no grammar changes |

> **Artefacts.** Machine-readable: `tests/results/HITL-3/Batch-M/comparison-a2-vs-baseline.json`,
> `matrix-a2.json`, `determinism-evidence-a2.json`. Human-readable: this report and
> `comparison-a2-vs-baseline.md`, `differentiation-analysis-a2.md`, `materialisation-matrix-a2.md`.
> Baseline corpus: accepted M.5.4.A `materialisations/` (160 prompts, never modified).
> A-2 corpus: `materialisations-a2/` (160 prompts, regenerated under matured materialisation).

---

## 1. Corpus-Level Results

| Measure | Result | AC |
|---|---|---|
| Pairs compared | 160 (16 personas × Q1–Q10; identical inventory to accepted baseline) | — |
| Declared persona payload byte-identical to baseline | **160/160** | AC-A2-3 |
| Prompt size delta (chars) | min +1,301 · max +1,713 · mean +1,542.2 | AC-A2-1 |
| Infrastructure surfaces excluded from runtime projection | **160/160** | AC-A2-6 |
| New-surface presence (`realised_execution_state`, `triggered_modes_in_realised`, `effective_weights`, `memory_snapshot`, `io_contract`, `task_context_restricted`, `infrastructure_excluded`) | **160/160 each** | AC-A2-1 |
| Same-context determinism | 160/160 byte-identical | AC-A2-1 |
| Cross-execution-context determinism | **160/160 byte-identical** (alternate execution/request/trace ids) | AC-A2-1 |
| Baseline prompts carrying infrastructure surfaces in the projected context | 160/160 carried `execution_id`, `request_id`, `routing_metadata`, `user_intent`; A-2 runtime sections carry **none** | AC-A2-6 |

Every new surface is present in every prompt; growth is entirely new realised-state /
io-contract material derived from already-computed cognition state and already-declared
persona configuration. No grammar construct was added.

---

## 2. Full-Prompt Similarity: Baseline vs A-2

Mean pairwise full-prompt similarity (difflib SequenceMatcher; lower = more differentiated):

| Corpus | Baseline mean | A-2 mean | Delta |
|---|---|---|---|
| Q1–Q5 (baseline corpus) | 0.3071 | 0.3716 | +0.0645 |
| Q6–Q10 (extension corpus) | 0.3388 | 0.3879 | +0.0492 |

**Interpretation (record-only).** Full-prompt similarity increases modestly under A-2:
the new REALISED EXECUTION STATE / IO CONTRACT / TASK CONTEXT sections share identical
scaffold, prose, and structural shape across personas, adding common material. This is
**not** differentiation loss — the declared persona payload (the primary differentiation
carrier) is byte-identical for every pair, and the new realised carrier still distinguishes
personas (mean realised-carrier similarity ~0.54–0.57 vs declared ~0.14).

---

## 3. Differentiation Carriers

| Carrier | Mean similarity (both corpora) | Reading |
|---|---|---|
| Declared payload (PERSONA SPECIFICATION) | 0.1421 | Personas strongly distinct; byte-identical to baseline — differentiation fully preserved (AC-A2-2) |
| Realised carrier (REALISED EXECUTION STATE + IO CONTRACT + TASK CONTEXT) | 0.5403 (Q1–Q5) / 0.5742 (Q6–Q10) | Moderately distinct; differentiates capability posture (evaluated behaviour, effective weights, io shapes), not specification nuance |
| Full prompt | 0.3716 / 0.3879 | Net of shared new structure; still well below identity |

Strongest declared signatures: `ethicist` (0.0888), `analyst` (0.0944),
`safety_officer` (0.0985). Weakest: `adversarial_critic` (0.1888), `linguist` (0.1771),
`researcher` (0.1737).

---

## 4. Collapse, Clustering, Weak-Cluster Persistence

- **Collapse (declared mean ≥ 0.99): none.**
- **Clustering (declared mean ≥ 0.90): none** — highest corpus mean pair similarity is 0.4866.
- **Accepted M.5.4.A weak-differentiation cluster (`researcher` / `linguist` / `engineer`)**
  persists: all three remain among the five weakest-declared personas in BOTH corpora
  (Q1–Q5 top-5 weakest: `adversarial_critic`, `optimiser`, `engineer`, `researcher`, `linguist`;
  Q6–Q10: `adversarial_critic`, `linguist`, `researcher`, `optimiser`, `engineer`). The precise
  top-3 ordering differs from the accepted all-questions aggregation — an aggregation-scope
  effect, not a materialisation change, since declared payloads are byte-identical.

---

## 5. What Changed in the Prompt Body

| Surface | Baseline | A-2 |
|---|---|---|
| PERSONA SPECIFICATION | persona JSON (implicit) | Explicit section, verbatim, byte-identical payload |
| Evaluated behaviour (`triggered_modes`) | Present but inert/unexplained in single JSON | Explicit in REALISED EXECUTION STATE with declared-vs-evaluated prose |
| Effective weights (incl. `intent_bias`/`risk_bias`) | NOT projected (dropped) | Projected as `effective_weights` |
| Memory snapshot | NOT projected | Projected as `memory_snapshot` |
| io_schema surfaces | NOT projected (advertised but unconsumed — F-3/F-4) | Interpreted into IO CONTRACT (inputs/outputs/metadata/multiplicity) with advisory conformance framing |
| Runtime metadata (`execution_id`, `request_id`, `routing_metadata`, `user_intent`) | Projected into context JSON | Excluded from runtime projection; carried in request metadata / delegation carriage |
| Query lineage | USER section == query | Unchanged: USER section == question, 160/160 |

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration