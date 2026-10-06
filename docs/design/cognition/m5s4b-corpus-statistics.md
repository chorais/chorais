# M.5.4.B Corpus Statistics Report

| | |
|---|---|
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE |

Full data: `materialisations-M-5-4-B/statistics-m54b.json`, execution matrix
`matrix-m54b.md`, evidence ledger `corpus-m54b.jsonl`.

## 1. Execution outcome

| metric | value |
|---|---|
| pairs executed | 160 / 160 (16 personas × Q1–Q10) |
| failures | 0 |
| prompt byte-equality vs accepted A-2 | 160/160 |
| integrity mismatches | 0 |
| empty outputs | 0 |
| safety violations | 0 |

## 2. Timing and tokens (provider-reported)

| metric | n | min | median | mean | max |
|---|---|---|---|---|---|
| latency_ms | 160 | 1695.5 | 3937.2 | 3806.3 | 4522.1 |
| output_chars | 160 | 863 | 2267 | 2201 | 2679 |
| prompt_chars | 160 | — | — | — | — |
| prompt_eval_count | 160 | — | — | — | — |
| eval_count | 160 | — | — | — | — |

## 3. Completion reasons

| done_reason | count |
|---|---|
| stop | 100 |
| length (truncated at provider output budget) | 60 |

Truncated responses: 60/160 (37.5%). The delegated default budget
(`num_predict=512`, persona-derived routing surface) was used unchanged — token
budget work was not authorised in M.5.4.B. Truncation is recorded, never
repaired.

## 4. Truncation impact (cross-reference)

Absent declared-field rate: **15.7%** in truncated responses vs **3.7%** in
complete responses. See the output conformance report.

## 5. Per-question and per-persona highlights

- Slowest responses: adversarial_critic (multiple >4.4s); fastest: Q4
  red_team_operator (1.70s, shortest output 863 chars).
- Q10 shows the heaviest truncation concentration (13/16 responses
  `done_reason=length`); Q4 none.
- Every pair in the execution matrix carries latency, output size,
  done_reason, and integrity flags: `matrix-m54b.md`.

---

**Prepared By:** Zed (GC)