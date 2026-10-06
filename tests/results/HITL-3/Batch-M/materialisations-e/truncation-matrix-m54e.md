# M.5.4.E Truncation Matrix

D-6 accepted baseline: 122/336 rate 0.3631 (all truncated eval_count exactly 512)

| model | truncated | total | rate | block1 rate | block2 rate | truncated@exactly-512 |
|---|---|---|---|---|---|---|
| model-a | 122 | 336 | 0.3631 | 0.4562 | 0.2784 | 122 |
| model-b | 180 | 336 | 0.5357 | 0.675 | 0.4091 | 180 |

## Per-scenario truncation

### model-a

| scenario | truncated | total | rate |
|---|---|---|---|
| Q1 | 2 | 16 | 0.125 |
| Q2 | 4 | 16 | 0.25 |
| Q3 | 13 | 16 | 0.8125 |
| Q4 | 0 | 16 | 0.0 |
| Q5 | 8 | 16 | 0.5 |
| Q6 | 12 | 16 | 0.75 |
| Q7 | 5 | 16 | 0.3125 |
| Q8 | 8 | 16 | 0.5 |
| Q9 | 5 | 16 | 0.3125 |
| Q10 | 16 | 16 | 1.0 |
| SC-A-risk-0.2 | 2 | 16 | 0.125 |
| SC-B-risk-0.3-boundary | 12 | 16 | 0.75 |
| SC-C-risk-0.5-boundary | 1 | 16 | 0.0625 |
| SC-D-risk-0.6-boundary | 0 | 16 | 0.0 |
| SC-E-risk-1.0-clamp | 0 | 16 | 0.0 |
| SC-F-intent-creative | 6 | 16 | 0.375 |
| SC-G-intent-strict | 6 | 16 | 0.375 |
| SC-H-intent-ambiguous | 1 | 16 | 0.0625 |
| SC-I-no-evidence | 6 | 16 | 0.375 |
| SC-J-tier2-strategic | 11 | 16 | 0.6875 |
| SC-K-tier1-priority | 4 | 16 | 0.25 |

### model-b

| scenario | truncated | total | rate |
|---|---|---|---|
| Q1 | 7 | 16 | 0.4375 |
| Q2 | 8 | 16 | 0.5 |
| Q3 | 13 | 16 | 0.8125 |
| Q4 | 5 | 16 | 0.3125 |
| Q5 | 14 | 16 | 0.875 |
| Q6 | 14 | 16 | 0.875 |
| Q7 | 11 | 16 | 0.6875 |
| Q8 | 12 | 16 | 0.75 |
| Q9 | 9 | 16 | 0.5625 |
| Q10 | 15 | 16 | 0.9375 |
| SC-A-risk-0.2 | 4 | 16 | 0.25 |
| SC-B-risk-0.3-boundary | 14 | 16 | 0.875 |
| SC-C-risk-0.5-boundary | 3 | 16 | 0.1875 |
| SC-D-risk-0.6-boundary | 1 | 16 | 0.0625 |
| SC-E-risk-1.0-clamp | 2 | 16 | 0.125 |
| SC-F-intent-creative | 7 | 16 | 0.4375 |
| SC-G-intent-strict | 13 | 16 | 0.8125 |
| SC-H-intent-ambiguous | 4 | 16 | 0.25 |
| SC-I-no-evidence | 7 | 16 | 0.4375 |
| SC-J-tier2-strategic | 15 | 16 | 0.9375 |
| SC-K-tier1-priority | 2 | 16 | 0.125 |

## Per-persona truncation

### model-a

| persona | truncated | total | rate |
|---|---|---|---|
| adversarial_critic | 11 | 21 | 0.5238 |
| analyst | 7 | 21 | 0.3333 |
| chaos_monkey | 3 | 21 | 0.1429 |
| creative | 7 | 21 | 0.3333 |
| critic | 10 | 21 | 0.4762 |
| devils_advocate | 11 | 21 | 0.5238 |
| engineer | 7 | 21 | 0.3333 |
| ethicist | 9 | 21 | 0.4286 |
| historian | 3 | 21 | 0.1429 |
| librarian | 8 | 21 | 0.381 |
| linguist | 7 | 21 | 0.3333 |
| optimiser | 2 | 21 | 0.0952 |
| red_team_operator | 13 | 21 | 0.619 |
| researcher | 6 | 21 | 0.2857 |
| safety_officer | 3 | 21 | 0.1429 |
| strategist | 15 | 21 | 0.7143 |

### model-b

| persona | truncated | total | rate |
|---|---|---|---|
| adversarial_critic | 13 | 21 | 0.619 |
| analyst | 14 | 21 | 0.6667 |
| chaos_monkey | 0 | 21 | 0.0 |
| creative | 10 | 21 | 0.4762 |
| critic | 16 | 21 | 0.7619 |
| devils_advocate | 10 | 21 | 0.4762 |
| engineer | 12 | 21 | 0.5714 |
| ethicist | 11 | 21 | 0.5238 |
| historian | 4 | 21 | 0.1905 |
| librarian | 18 | 21 | 0.8571 |
| linguist | 5 | 21 | 0.2381 |
| optimiser | 11 | 21 | 0.5238 |
| red_team_operator | 17 | 21 | 0.8095 |
| researcher | 9 | 21 | 0.4286 |
| safety_officer | 11 | 21 | 0.5238 |
| strategist | 19 | 21 | 0.9048 |

## eval_count buckets

- model-a: {"exactly-512": 122, "under-512": 214}
- model-b: {"exactly-512": 180, "under-512": 156}
