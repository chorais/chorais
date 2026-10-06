# M.5.4.B Output Conformance Report

| | |
|---|---|
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE — observation only (ruling C-2 / R-2) |

Ruling C-2 applied: outputs remain probabilistic; conformance was observed,
never enforced. **No output was rejected, re-prompted, or repaired** and no
deterministic enforcement was introduced.

## 1. Methodology (documented, conservative)

For each of the 530 declared-field observations (declared fields per pair from
the accepted `matrix-a2.json`), the response was classified:

- **present** — the field is identifiable with an associated value: a JSON key
  with non-empty value, or the field label followed by a separator whose
  association window (up to the next field label, 600-char cap) is non-empty —
  including multi-line list/object values. Markdown-emphasised labels
  (`**field**:`) are handled.
- **partial** — the field is mentioned but no value association is visible
  (this includes values announced as "Confidence Score:" / "Risk Score:",
  which the conservative classifier does not attribute).
- **absent** — the field is not identifiable.

Present rates are therefore **conservative lower bounds**. Evidence snippets
per observation: `materialisations-M-5-4-B/conformance-m54b.json`.

## 2. Totals

| classification | count | share |
|---|---|---|
| present | 470 | 88.7% |
| partial | 16 | 3.0% |
| absent | 44 | 8.3% |

## 3. Directive-highlighted fields

| persona.field | present | partial | absent | present_rate |
|---|---|---|---|---|
| historian.precedents_used | 9 | 0 | 1 | 0.9 |
| ethicist.ethical_score | 8 | 1 | 1 | 0.8 |
| ethicist.ethical_notes | 8 | 1 | 1 | 0.8 |
| devils_advocate.adversarial_notes | 9 | 0 | 1 | 0.9 |
| creative.confidence | 7 | 2 | 1 | 0.7 |
| creative.dissent | 7 | 1 | 2 | 0.7 |

## 4. Strongest and weakest contract surfaces

Perfect (10/10 present): `analyst.{argument,confidence,dissent}`,
`critic.{confidence,dissent}`. Weakest (present_rate ≤ 0.5):
`strategist.{confidence,dissent,scenario_scores,argument}` (0.4–0.5),
`engineer.feasibility_score` (0.4), `researcher.evidence_used` (0.1),
`red_team_operator.threat_analysis` (0.0 present, 8 partial, 2 absent).

## 5. Truncation interaction (material finding)

32 of the 44 absent observations occur in the 60 truncated responses
(`done_reason=length`): absent rate **15.7% in truncated vs 3.7% in complete**
responses (4.2×). Truncation at the provider output budget — not contract
rejection — drives most missing declared fields. Recorded; no repair applied.

## 6. IO contract review conclusion

Declared output contracts **do influence response structure**: models emit
labelled field blocks shaped by the A-2 IO CONTRACT section at a 88.7%
conservative present rate. Contract elements that appear least effective are
scores and multi-field structures on strategist/engineer/researcher/
red_team_operator — evidence for M.5.4.C consideration only.

---

**Prepared By:** Zed (GC)