# M.5.4.F Natural Completion Analysis (F-4)

Generated: 2026-10-06T09:34:04.378920+00:00

Objective: determine whether the prior truncation-dominated findings were artefacts of the 512-token budget, now that completion length is configuration-driven (1024).

## Truncation across baselines

| corpus | budget | model | truncated | total | rate |
|---|---|---|---|---|---|
| M.5.4.B | 512 | (single) | 60 | 160 | 0.375 |
| M.5.4.D-6 | 512 | (both, aggregate) | 122 | 336 | 0.3631 |
| M.5.4.E | 512 | model-a | 122 | 336 | 0.3631 |
| M.5.4.E | 512 | model-b | 180 | 336 | 0.5357 |
| M.5.4.F | 1024 | model-a | 1 | 336 | 0.003 |
| M.5.4.F | 1024 | model-b | 1 | 336 | 0.003 |

## eval_count shift (E -> F)

- model-a: E(all) {"n": 336, "min": 49, "median": 462.0, "mean": 437.2, "max": 512} -> F(all) {"n": 336, "min": 49, "median": 462.0, "mean": 472.6, "max": 1024}
  E(truncated) null -> F(truncated) {"n": 1, "min": 1024, "median": 1024, "mean": 1024.0, "max": 1024}
  F(complete) {"n": 335, "min": 49, "median": 461, "mean": 471.0, "max": 916}
- model-b: E(all) {"n": 336, "min": 37, "median": 512.0, "mean": 452.9, "max": 512} -> F(all) {"n": 336, "min": 37, "median": 524.5, "mean": 529.4, "max": 1024}
  E(truncated) null -> F(truncated) {"n": 1, "min": 1024, "median": 1024, "mean": 1024.0, "max": 1024}
  F(complete) {"n": 335, "min": 37, "median": 523, "mean": 527.9, "max": 1015}

## Strict JSON rate (E -> F)

- model-a: 0.3274 -> 0.4375
- model-b: 0.3095 -> 0.4911

## Conformance (E -> F)

- model-a: {"present": 828, "partial": 178, "absent": 107} -> {"present": 958, "partial": 100, "absent": 55}
- model-b: {"present": 570, "partial": 334, "absent": 209} -> {"present": 828, "partial": 196, "absent": 89}

## Prompt budget-invariance

- model-a: 336/336 prompts byte-equal the accepted D-6 artefacts at budget 1024 (budget is not prompt-visible)
- model-b: 336/336 prompts byte-equal the accepted D-6 artefacts at budget 1024 (budget is not prompt-visible)
