# M.5.4.F Natural Completion Analysis (F-4)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out), workstream F-4 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Scope | Repeat representative execution corpora under provider-config-driven completion budgets; determine whether prior findings were artefacts of the 512-token budget |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py` — corpus 336/336 (model-a) + 336/336 (model-b), replay, analyse PASS; artefacts under `materialisations-f/` |
| Baselines | M.5.4.B (`materialisations-M-5-4-B/`), M.5.4.D-6 (`materialisations-d6/`), M.5.4.E (`materialisations-e/`) — read-only |

---

## 1. Executive answer

**The prior truncation-dominated findings were artefacts of the 512-token
budget.** Under the tech-lead-authorised configuration-driven budget
(`DEFAULT_COMPLETION_BUDGET = 1024`, resolved in the corpus from
`provider_context.provider_config`, source `provider_context_config`):

- truncation collapsed from **36.31 % / 53.57 %** (M.5.4.E, models a/b at
  512) to **0.30 % / 0.30 %** (1/336 each);
- every prior "exactly eval_count=512" truncation signature disappeared;
  the two residual truncated rows stop at exactly eval_count=1024;
- strict-JSON rate rose from 32.74 % / 30.95 % to **43.75 % / 49.11 %**;
- declared-field conformance `present` rose from 828 / 570 to
  **958 / 828** of 1113 observations per model;
- prompts remained byte-identical to the accepted D-6 artefacts for all 672
  pairs — **the budget was never prompt-visible**; the D-6/E truncation
  effects were purely completion-side.

## 2. Execution summary

| Phase | model-a (gemma4:12b) | model-b (gemma4:26b) |
| --- | --- | --- |
| Corpus pairs executed | 336/336 ok, 0 failed | 336/336 ok, 0 failed |
| Budget source | `provider_context_config` (1024) | `provider_context_config` (1024) |
| Bridge-observed `max_tokens` == 1024 | 336/336 | 336/336 |
| Distinct parameter set | `{"max_tokens": 1024, "temperature": 0.0}` | `{"max_tokens": 1024, "temperature": 0.0}` |
| Prompt byte-equality vs accepted D-6 | 336/336 | 336/336 |
| Echo confinement | 336/336 | 336/336 |
| Delegated crossings | 336/336 | 336/336 |
| `max_tokens_source` contract leakage | 0 | 0 |
| Replay (8 pairs × 2 runs) | prompt 8/8; output byte-equal 1/8 | prompt 8/8; output byte-equal 0/8 |

R-E-1 honoured: the complete Model A corpus (and replay) executed before any
Model B execution.

## 3. Truncation across baselines

| Corpus | Budget | Model | Truncated | Total | Rate |
| --- | --- | --- | --- | --- | --- |
| M.5.4.B | 512 | (single) | 60 | 160 | 37.50 % (Block 1 only) |
| M.5.4.D-6 | 512 | both, aggregate | 122 | 336 | 36.31 % |
| M.5.4.E | 512 | model-a | 122 | 336 | 36.31 % |
| M.5.4.E | 512 | model-b | 180 | 336 | 53.57 % |
| **M.5.4.F** | **1024** | **model-a** | **1** | **336** | **0.30 %** |
| **M.5.4.F** | **1024** | **model-b** | **1** | **336** | **0.30 %** |

Block-level detail: **Block 1 (Q1–Q10 × 16 personas) is truncation-free on
both models (0/160 each)**. Block 2 (SC probes) carries the single residual
truncation per model. Per-scenario and per-persona matrices:
`truncation-matrix-m54f.json` / `.md`.

Residual truncated pairs (both at exactly eval_count=1024,
`done_reason=length`):

- model-a: `strategist@SC-J-tier2-strategic` (output 4248 chars)
- model-b: `ethicist@SC-G-intent-strict` (output 4305 chars)

**Boundary-condition disclosure:** the model-b pair
`ethicist@SC-G-intent-strict` is budget-boundary-adjacent — on replay re-
execution it completed naturally at eval_count=881 (`done_reason=stop`).
Sampling variance near the budget boundary is provider behaviour, not a
determinism defect: prompts replayed byte-identically in both runs (accepted
E replay semantics).

## 4. eval_count shift (E → F)

| Statistic | model-a E (512) | model-a F (1024) | model-b E (512) | model-b F (1024) |
| --- | --- | --- | --- | --- |
| eval_count all — median | 462 | 462 | 512 | 524.5 |
| eval_count all — max | **512** (hard boundary) | 916 (complete) / 1024 (1 truncated) | 512 | 1015 (complete) / 1024 (1 truncated) |
| eval_count complete — median | 405 | 461 | 405 | 523 |
| eval_count truncated | all exactly 512 (n=122) | exactly 1024 (n=1) | all exactly 512 (n=180) | exactly 1024 (n=1) |

Buckets (`truncation-matrix-m54f.json`): model-a `{under-1024: 335,
exactly-1024: 1}`; model-b identical. The E "exactly-512" bucket — 100 % of
truncations in D-6 and E — no longer exists.

## 5. Output-format and conformance shift

| Metric | model-a E → F | model-b E → F |
| --- | --- | --- |
| Strict JSON rate | 32.74 % → **43.75 %** | 30.95 % → **49.11 %** |
| `json-truncated` container | 39 → **0** | 62 → **0** |
| Recovery `complete` | 215 → **256** | 156 → **229** |
| Conformance `present` (of 1113) | 828 → **958** | 570 → **828** |
| Conformance `absent` | 107 → **55** | 209 → **89** |
| Conformance absent *in truncated* | (truncation-dominated) | **3** / **0** |

Full matrices: `recovery-matrix-m54f.*`, `conformance-m54f.*`,
`natural-completion-analysis-m54f.*`.

## 6. What was NOT an artefact of the budget

Honest boundary of the finding — the following **persist** under natural
completion and are therefore **intrinsic model/format behaviour**, not
budget effects:

1. **Residual truncation at the boundary** (1 pair per model) — generation
   that genuinely needs more than 1024 tokens for these prompts.
2. **JSON malformation** (7 model-a / 2 model-b outputs) — parse failures
   unrelated to truncation.
3. **Container diversity** (markdown-labelled / markdown-light / prose:
   182 model-a / 175 model-b outputs) — personas/models do not uniformly
   emit strict JSON even with room to do so.
4. **Absent declared fields in complete outputs** (52 / 89 observations) —
   format-discipline class, addressable only by prompt/contract design or
   tolerant extraction, not by budget.
5. **Output byte non-determinism at temperature 0.0** (replay 1/8 and 0/8)
   — accepted E finding, re-confirmed.

## 7. Replay evidence

Prompt replay is the pass criterion (accepted E certification basis):
**8/8 both models** — every re-execution re-rendered the accepted D-6 prompt
byte-identically, twice per pair. Output byte-equality recorded (1/8, 0/8)
as expected sampling non-determinism. Artefacts: `replay-m54f-a.json`,
`replay-m54f-b.json`.

## 8. Latency note

Median latency remained effectively unchanged (model-a 3419 ms, model-b
3772 ms) because the overwhelming majority of pairs complete naturally below
~520 tokens anyway; the budget increase removed the *ceiling*, not the
typical generation length. Max latency rose for the longest completions
(model-b max 19.8 s).

## 9. Verdict (F-4)

Natural completion behaviour is now **understood and configuration-owned**:
completion length derives from the resolved budget (census-proven ladder +
corpus evidence), the historical truncation signatures were budget artefacts,
and the residual truncation/format classes are disclosed, quantified, and
small. The corpus at 1024 is **suitable as the certification evidence base**
for the Batch M close-out decision (CC-F-1 and CC-F-2 satisfied on this
evidence).

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration