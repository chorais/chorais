# M.5.4.E Dual Model Comparison

R-E-1: full Model A corpus before any Model B execution

| metric | model-a | model-b |
|---|---|---|
| truncation rate | 0.3631 | 0.5357 |
| truncated | 122 | 180 |
| strict JSON rate | 0.3274 | 0.3095 |
| eval median (all) | 462.0 | 512.0 |
| eval max (all) | 512 | 512 |
| latency median ms | 3428.7 | 3460.8 |
| latency max ms | 4181.0 | 5135.9 |
| conformance present | 828 | 570 |

## Per-scenario truncation rate

| scenario | model-a | model-b |
|---|---|---|
| Q1 | 0.125 | 0.4375 |
| Q10 | 1.0 | 0.9375 |
| Q2 | 0.25 | 0.5 |
| Q3 | 0.8125 | 0.8125 |
| Q4 | 0.0 | 0.3125 |
| Q5 | 0.5 | 0.875 |
| Q6 | 0.75 | 0.875 |
| Q7 | 0.3125 | 0.6875 |
| Q8 | 0.5 | 0.75 |
| Q9 | 0.3125 | 0.5625 |
| SC-A-risk-0.2 | 0.125 | 0.25 |
| SC-B-risk-0.3-boundary | 0.75 | 0.875 |
| SC-C-risk-0.5-boundary | 0.0625 | 0.1875 |
| SC-D-risk-0.6-boundary | 0.0 | 0.0625 |
| SC-E-risk-1.0-clamp | 0.0 | 0.125 |
| SC-F-intent-creative | 0.375 | 0.4375 |
| SC-G-intent-strict | 0.375 | 0.8125 |
| SC-H-intent-ambiguous | 0.0625 | 0.25 |
| SC-I-no-evidence | 0.375 | 0.4375 |
| SC-J-tier2-strategic | 0.6875 | 0.9375 |
| SC-K-tier1-priority | 0.25 | 0.125 |

## Per-persona truncation rate

| persona | model-a | model-b |
|---|---|---|
| adversarial_critic | 0.5238 | 0.619 |
| analyst | 0.3333 | 0.6667 |
| chaos_monkey | 0.1429 | 0.0 |
| creative | 0.3333 | 0.4762 |
| critic | 0.4762 | 0.7619 |
| devils_advocate | 0.5238 | 0.4762 |
| engineer | 0.3333 | 0.5714 |
| ethicist | 0.4286 | 0.5238 |
| historian | 0.1429 | 0.1905 |
| librarian | 0.381 | 0.8571 |
| linguist | 0.3333 | 0.2381 |
| optimiser | 0.0952 | 0.5238 |
| red_team_operator | 0.619 | 0.8095 |
| researcher | 0.2857 | 0.4286 |
| safety_officer | 0.1429 | 0.5238 |
| strategist | 0.7143 | 0.9048 |
