# M.5.4.D-6 Persona Differentiation (lexical, evidence-only)

Token-set Jaccard similarity on lowercased word tokens (stopwords
removed). Record-only; compared against the accepted M.5.4.B bounds.

- Block 1 max pair mean similarity: 0.252 (baseline 0.2364)
- Block 1 pairs >= 0.5: 0 (baseline 0)
- Block 2 max pair mean similarity: 0.2112
- Block 2 pairs >= 0.5: 0

## Block 1 most similar persona pairs (potential collisions)

- analyst ~ linguist: mean_similarity=0.252 (n=10)
- linguist ~ researcher: mean_similarity=0.2496 (n=10)
- optimiser ~ strategist: mean_similarity=0.2476 (n=10)
- librarian ~ optimiser: mean_similarity=0.2394 (n=10)
- adversarial_critic ~ critic: mean_similarity=0.2333 (n=10)
- analyst ~ librarian: mean_similarity=0.2329 (n=10)
- librarian ~ linguist: mean_similarity=0.2311 (n=10)
- historian ~ linguist: mean_similarity=0.2308 (n=10)
- engineer ~ optimiser: mean_similarity=0.2308 (n=10)
- researcher ~ safety_officer: mean_similarity=0.2296 (n=10)

## Block 1 least similar persona pairs (strongest differentiation)

- chaos_monkey ~ engineer: mean_similarity=0.1249 (n=10)
- analyst ~ chaos_monkey: mean_similarity=0.1279 (n=10)
- chaos_monkey ~ strategist: mean_similarity=0.1284 (n=10)
- devils_advocate ~ safety_officer: mean_similarity=0.1287 (n=10)
- chaos_monkey ~ ethicist: mean_similarity=0.13 (n=10)
- devils_advocate ~ ethicist: mean_similarity=0.1315 (n=10)
- devils_advocate ~ engineer: mean_similarity=0.1328 (n=10)
- creative ~ red_team_operator: mean_similarity=0.133 (n=10)
- chaos_monkey ~ researcher: mean_similarity=0.1375 (n=10)
- devils_advocate ~ librarian: mean_similarity=0.1384 (n=10)
