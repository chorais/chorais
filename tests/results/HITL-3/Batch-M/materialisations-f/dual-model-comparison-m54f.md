# M.5.4.F Dual Model Comparison

R-E-1: full Model A corpus before any Model B execution

| metric | model-a | model-b |
|---|---|---|
| truncation rate | 0.003 | 0.003 |
| truncated | 1 | 1 |
| strict JSON rate | 0.4375 | 0.4911 |
| eval median (all) | 462.0 | 524.5 |
| eval max (all) | 1024 | 1024 |
| latency median ms | 3419.4 | 3772.4 |
| latency max ms | 6929.8 | 19752.8 |
| conformance present | 958 | 828 |
| handoff coverage | 1.0 | 1.0 |

## Per-scenario truncation rate

| scenario | model-a | model-b |
|---|---|---|
| Q1 | 0.0 | 0.0 |
| Q10 | 0.0 | 0.0 |
| Q2 | 0.0 | 0.0 |
| Q3 | 0.0 | 0.0 |
| Q4 | 0.0 | 0.0 |
| Q5 | 0.0 | 0.0 |
| Q6 | 0.0 | 0.0 |
| Q7 | 0.0 | 0.0 |
| Q8 | 0.0 | 0.0 |
| Q9 | 0.0 | 0.0 |
| SC-A-risk-0.2 | 0.0 | 0.0 |
| SC-B-risk-0.3-boundary | 0.0 | 0.0 |
| SC-C-risk-0.5-boundary | 0.0 | 0.0 |
| SC-D-risk-0.6-boundary | 0.0 | 0.0 |
| SC-E-risk-1.0-clamp | 0.0 | 0.0 |
| SC-F-intent-creative | 0.0 | 0.0 |
| SC-G-intent-strict | 0.0 | 0.0625 |
| SC-H-intent-ambiguous | 0.0 | 0.0 |
| SC-I-no-evidence | 0.0 | 0.0 |
| SC-J-tier2-strategic | 0.0625 | 0.0 |
| SC-K-tier1-priority | 0.0 | 0.0 |

## Per-persona truncation rate

| persona | model-a | model-b |
|---|---|---|
| adversarial_critic | 0.0 | 0.0 |
| analyst | 0.0 | 0.0 |
| chaos_monkey | 0.0 | 0.0 |
| creative | 0.0 | 0.0 |
| critic | 0.0 | 0.0 |
| devils_advocate | 0.0 | 0.0 |
| engineer | 0.0 | 0.0 |
| ethicist | 0.0 | 0.0476 |
| historian | 0.0 | 0.0 |
| librarian | 0.0 | 0.0 |
| linguist | 0.0 | 0.0 |
| optimiser | 0.0 | 0.0 |
| red_team_operator | 0.0 | 0.0 |
| researcher | 0.0 | 0.0 |
| safety_officer | 0.0 | 0.0 |
| strategist | 0.0476 | 0.0 |
