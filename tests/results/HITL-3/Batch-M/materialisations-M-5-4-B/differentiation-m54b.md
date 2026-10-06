# M.5.4.B Persona Differentiation (lexical, evidence-only)

Token-set Jaccard similarity on lowercased word tokens (stopwords
removed). Record-only: no ranking judgment, no redesign proposal.

## Persona distinctiveness (1 - mean pairwise similarity)

| persona | mean_similarity | distinctiveness | n |
|---|---|---|---|
| chaos_monkey | 0.112 | 0.888 | 150 |
| devils_advocate | 0.1288 | 0.8712 | 150 |
| creative | 0.1328 | 0.8672 | 150 |
| ethicist | 0.1398 | 0.8602 | 150 |
| red_team_operator | 0.1457 | 0.8543 | 150 |
| adversarial_critic | 0.1533 | 0.8467 | 150 |
| historian | 0.1597 | 0.8403 | 150 |
| critic | 0.163 | 0.837 | 150 |
| optimiser | 0.1705 | 0.8295 | 150 |
| librarian | 0.1715 | 0.8285 | 150 |
| engineer | 0.176 | 0.824 | 150 |
| strategist | 0.176 | 0.824 | 150 |
| analyst | 0.1762 | 0.8238 | 150 |
| safety_officer | 0.1805 | 0.8195 | 150 |
| linguist | 0.1835 | 0.8165 | 150 |
| researcher | 0.1855 | 0.8145 | 150 |

## Most similar persona pairs (potential collisions)

- linguist ~ researcher: mean_similarity=0.2364 (n=10)
- researcher ~ safety_officer: mean_similarity=0.2355 (n=10)
- librarian ~ researcher: mean_similarity=0.2353 (n=10)
- optimiser ~ strategist: mean_similarity=0.2239 (n=10)
- engineer ~ optimiser: mean_similarity=0.2208 (n=10)
- librarian ~ safety_officer: mean_similarity=0.2194 (n=10)
- analyst ~ linguist: mean_similarity=0.2186 (n=10)
- linguist ~ safety_officer: mean_similarity=0.2184 (n=10)
- engineer ~ safety_officer: mean_similarity=0.2179 (n=10)
- analyst ~ researcher: mean_similarity=0.2179 (n=10)

## Least similar persona pairs (strongest differentiation)

- chaos_monkey ~ librarian: mean_similarity=0.1003 (n=10)
- chaos_monkey ~ safety_officer: mean_similarity=0.1018 (n=10)
- chaos_monkey ~ ethicist: mean_similarity=0.1018 (n=10)
- chaos_monkey ~ researcher: mean_similarity=0.1049 (n=10)
- chaos_monkey ~ engineer: mean_similarity=0.1064 (n=10)
- chaos_monkey ~ optimiser: mean_similarity=0.1078 (n=10)
- chaos_monkey ~ creative: mean_similarity=0.1084 (n=10)
- chaos_monkey ~ linguist: mean_similarity=0.1109 (n=10)
- chaos_monkey ~ strategist: mean_similarity=0.1115 (n=10)
- chaos_monkey ~ historian: mean_similarity=0.1117 (n=10)

## Pairs at or above 0.5 mean similarity (collision candidates): 0


## Per-question most-similar pairs

- Q1: linguist~researcher=0.2751; librarian~linguist=0.2565; librarian~researcher=0.248
- Q2: librarian~safety_officer=0.2648; researcher~safety_officer=0.2625; analyst~researcher=0.2491
- Q3: researcher~safety_officer=0.2756; librarian~researcher=0.2739; librarian~safety_officer=0.2673
- Q4: adversarial_critic~critic=0.2556; optimiser~strategist=0.2521; researcher~strategist=0.2365
- Q5: linguist~optimiser=0.2971; engineer~linguist=0.2917; linguist~safety_officer=0.2667
- Q6: engineer~researcher=0.3348; engineer~optimiser=0.3262; researcher~safety_officer=0.3156
- Q7: librarian~researcher=0.2771; linguist~researcher=0.2658; engineer~librarian=0.2543
- Q8: researcher~safety_officer=0.2431; linguist~researcher=0.2336; engineer~optimiser=0.2295
- Q9: optimiser~strategist=0.3274; analyst~researcher=0.2881; researcher~safety_officer=0.2832
- Q10: linguist~researcher=0.2743; librarian~linguist=0.2629; librarian~researcher=0.2532
