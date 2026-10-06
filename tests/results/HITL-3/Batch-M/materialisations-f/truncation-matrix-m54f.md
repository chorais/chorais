# M.5.4.F Truncation Matrix

Budget: 1024 (config-driven, source provider_context_config).

M.5.4.B baseline: 60/160 rate 0.375 (512 budget, Block 1 only)  
D-6 baseline: 122/336 rate 0.3631 (512 budget; all truncated eval_count exactly 512)  
E baseline: model-a 122/336 rate 0.3631; model-b 180/336 rate 0.5357 (512 budget)

| model | truncated | total | rate | block1 rate | block2 rate | truncated@exactly-1024 |
|---|---|---|---|---|---|---|
| model-a | 1 | 336 | 0.003 | 0.0 | 0.0057 | 1 |
| model-b | 1 | 336 | 0.003 | 0.0 | 0.0057 | 1 |

## Per-scenario truncation

### model-a

| scenario | truncated | total | rate |
|---|---|---|---|
| Q1 | 0 | 16 | 0.0 |
| Q2 | 0 | 16 | 0.0 |
| Q3 | 0 | 16 | 0.0 |
| Q4 | 0 | 16 | 0.0 |
| Q5 | 0 | 16 | 0.0 |
| Q6 | 0 | 16 | 0.0 |
| Q7 | 0 | 16 | 0.0 |
| Q8 | 0 | 16 | 0.0 |
| Q9 | 0 | 16 | 0.0 |
| Q10 | 0 | 16 | 0.0 |
| SC-A-risk-0.2 | 0 | 16 | 0.0 |
| SC-B-risk-0.3-boundary | 0 | 16 | 0.0 |
| SC-C-risk-0.5-boundary | 0 | 16 | 0.0 |
| SC-D-risk-0.6-boundary | 0 | 16 | 0.0 |
| SC-E-risk-1.0-clamp | 0 | 16 | 0.0 |
| SC-F-intent-creative | 0 | 16 | 0.0 |
| SC-G-intent-strict | 0 | 16 | 0.0 |
| SC-H-intent-ambiguous | 0 | 16 | 0.0 |
| SC-I-no-evidence | 0 | 16 | 0.0 |
| SC-J-tier2-strategic | 1 | 16 | 0.0625 |
| SC-K-tier1-priority | 0 | 16 | 0.0 |

### model-b

| scenario | truncated | total | rate |
|---|---|---|---|
| Q1 | 0 | 16 | 0.0 |
| Q2 | 0 | 16 | 0.0 |
| Q3 | 0 | 16 | 0.0 |
| Q4 | 0 | 16 | 0.0 |
| Q5 | 0 | 16 | 0.0 |
| Q6 | 0 | 16 | 0.0 |
| Q7 | 0 | 16 | 0.0 |
| Q8 | 0 | 16 | 0.0 |
| Q9 | 0 | 16 | 0.0 |
| Q10 | 0 | 16 | 0.0 |
| SC-A-risk-0.2 | 0 | 16 | 0.0 |
| SC-B-risk-0.3-boundary | 0 | 16 | 0.0 |
| SC-C-risk-0.5-boundary | 0 | 16 | 0.0 |
| SC-D-risk-0.6-boundary | 0 | 16 | 0.0 |
| SC-E-risk-1.0-clamp | 0 | 16 | 0.0 |
| SC-F-intent-creative | 0 | 16 | 0.0 |
| SC-G-intent-strict | 1 | 16 | 0.0625 |
| SC-H-intent-ambiguous | 0 | 16 | 0.0 |
| SC-I-no-evidence | 0 | 16 | 0.0 |
| SC-J-tier2-strategic | 0 | 16 | 0.0 |
| SC-K-tier1-priority | 0 | 16 | 0.0 |

## Per-persona truncation

### model-a

| persona | truncated | total | rate |
|---|---|---|---|
| adversarial_critic | 0 | 21 | 0.0 |
| analyst | 0 | 21 | 0.0 |
| chaos_monkey | 0 | 21 | 0.0 |
| creative | 0 | 21 | 0.0 |
| critic | 0 | 21 | 0.0 |
| devils_advocate | 0 | 21 | 0.0 |
| engineer | 0 | 21 | 0.0 |
| ethicist | 0 | 21 | 0.0 |
| historian | 0 | 21 | 0.0 |
| librarian | 0 | 21 | 0.0 |
| linguist | 0 | 21 | 0.0 |
| optimiser | 0 | 21 | 0.0 |
| red_team_operator | 0 | 21 | 0.0 |
| researcher | 0 | 21 | 0.0 |
| safety_officer | 0 | 21 | 0.0 |
| strategist | 1 | 21 | 0.0476 |

### model-b

| persona | truncated | total | rate |
|---|---|---|---|
| adversarial_critic | 0 | 21 | 0.0 |
| analyst | 0 | 21 | 0.0 |
| chaos_monkey | 0 | 21 | 0.0 |
| creative | 0 | 21 | 0.0 |
| critic | 0 | 21 | 0.0 |
| devils_advocate | 0 | 21 | 0.0 |
| engineer | 0 | 21 | 0.0 |
| ethicist | 1 | 21 | 0.0476 |
| historian | 0 | 21 | 0.0 |
| librarian | 0 | 21 | 0.0 |
| linguist | 0 | 21 | 0.0 |
| optimiser | 0 | 21 | 0.0 |
| red_team_operator | 0 | 21 | 0.0 |
| researcher | 0 | 21 | 0.0 |
| safety_officer | 0 | 21 | 0.0 |
| strategist | 0 | 21 | 0.0 |

## eval_count buckets

- model-a: {"exactly-1024": 1, "under-1024": 335}
- model-b: {"exactly-1024": 1, "under-1024": 335}
