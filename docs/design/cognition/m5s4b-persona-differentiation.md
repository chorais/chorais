# M.5.4.B Persona Differentiation Report

| | |
|---|---|
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE — record-only analysis (no ranking judgment) |

Method: token-set Jaccard similarity on lowercased word tokens (stopwords
removed) between persona responses to the same question; persona-level
distinctiveness = 1 − mean similarity across all 150 cross-pairs per persona.
Full data: `materialisations-M-5-4-B/differentiation-m54b.{json,md}`,
per-question matrices included.

## 1. Headline result

Real-model outputs remain **materially differentiated across personas**. The
highest cross-persona mean similarity observed is **0.236**
(linguist~researcher) and no pair exceeds 0.5 — the collision candidate set at
the 0.5 threshold is **empty**.

## 2. Persona distinctiveness (most → least)

| persona | mean_similarity | distinctiveness |
|---|---|---|
| chaos_monkey | 0.112 | 0.888 |
| devils_advocate | 0.129 | 0.871 |
| creative | 0.133 | 0.867 |
| … | | |
| safety_officer | 0.181 | 0.820 |
| linguist | 0.184 | 0.817 |
| researcher | 0.186 | 0.815 |
| analyst | 0.176 | 0.824 |

Strong signatures: `chaos_monkey` (least similar to every other persona; min
pair similarity ~0.10), `devils_advocate`, `creative`. Weak signatures: the
`researcher / linguist / safety_officer / librarian` group (mean similarity
0.181–0.186) and `analyst`.

## 3. Closest pairs (per-question leaders)

| question | most similar pair | similarity |
|---|---|---|
| Q1 | linguist ~ researcher | 0.275 |
| Q2 | librarian ~ safety_officer | 0.265 |
| Q3 | researcher ~ safety_officer | 0.276 |
| Q4 | adversarial_critic ~ critic | 0.256 |
| Q5 | linguist ~ optimiser | 0.297 |
| Q6 | engineer ~ researcher | 0.335 |
| Q7 | librarian ~ researcher | 0.277 |
| Q8 | researcher ~ safety_officer | 0.243 |
| Q9 | optimiser ~ strategist | 0.327 |
| Q10 | linguist ~ researcher | 0.274 |

Recurring near-neighbours: `linguist~researcher` (3 questions), `researcher~
safety_officer` (3), `librarian~researcher` (2). Cross-corpus comparison with
M.5.4.A: the same weak-differentiation cluster (librarian/linguist/researcher/
safety_officer) persists under provider execution, but at low absolute
similarity (≤0.34 per pair-question; ≤0.236 mean) — weak *relative*
differentiation within a strongly differentiated corpus, not persona collapse.

## 4. Apparent collisions

None at the 0.5 mean-similarity threshold. The top pair
(linguist~researcher, mean 0.236) is recorded as the closest approximation.

---

**Prepared By:** Zed (GC)