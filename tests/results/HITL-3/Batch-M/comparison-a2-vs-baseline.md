# M.5.4.A-2 vs M.5.4.A — Prompt Comparison Report

Generated: 2026-10-02T11:17:18+00:00

## Corpus-level results

- Pairs compared: 160 (16 personas x Q1-Q10)
- Declared persona payload byte-identical to baseline: **160/160** — the declared
  specification (differentiation carrier) is unchanged; grammar and
  persona definitions untouched (AC-A2-3).
- Prompt size delta (chars): min 1301, max 1713,
  mean 1542.2 — growth is entirely
  new realised-state / io-contract material.
- Infrastructure surfaces excluded from the A-2 prompt body: **160/160**.
- Baseline prompt bodies carried infrastructure surfaces: execution_id, request_id, routing_metadata, user_intent — A-2 carries none (Area C).

## New-surface presence (pairs)

| Surface | Present |
|---|---|
| effective_weights | 160/160 |
| infrastructure_excluded | 160/160 |
| io_contract | 160/160 |
| memory_snapshot | 160/160 |
| realised_execution_state | 160/160 |
| task_context_restricted | 160/160 |
| triggered_modes_in_realised | 160/160 |

## Full-prompt similarity: baseline vs A-2

Mean pairwise full-prompt similarity across persona pairs
(difflib SequenceMatcher; lower = more differentiated):

| Corpus | Baseline mean | A-2 mean | Delta |
|---|---|---|---|
| Q1-Q5 (baseline corpus) | 0.3071 | 0.3716 | +0.0645 |
| Q6-Q10 (extension corpus) | 0.3388 | 0.3879 | +0.0492 |

Full-prompt similarity increases modestly under A-2: the new
REALISED EXECUTION STATE / IO CONTRACT / TASK CONTEXT sections
share identical scaffold, prose, and structural shape across
personas, adding common material. This is NOT differentiation
loss — the declared persona payload (the primary differentiation
carrier) is byte-identical for every pair, and the new realised
carrier still distinguishes personas (mean realised-carrier
similarity ~0.54-0.57 vs declared ~0.14; see
differentiation-analysis-a2.md).

## Interpretation

- The declared persona specification is projected verbatim and
  unchanged (byte-identical payload) — AC-A2-3 evidence.
- Every A-2 prompt adds REALISED EXECUTION STATE (evaluated
  behaviour incl. triggered_modes, effective weights, memory
  snapshot) and IO CONTRACT material that the baseline omitted,
  while TASK CONTEXT is restricted to cognition-relevant keys.
- Size growth is attributable to the new surfaces only.

**Prepared By:** Zed (GC)
