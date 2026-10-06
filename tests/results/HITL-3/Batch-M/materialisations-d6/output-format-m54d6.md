# M.5.4.D-6 Output-Format and Truncation Observation (supplementary, read-only)

generated: 2026-10-05T14:42:02.190177+00:00

Read-only analysis over the completed D-6 ledger (336 ok pairs) and the
accepted M.5.4.B ledger (160 ok pairs). No provider execution. No suite
execution. No accepted artefact modified.

## 1. Truncation (DP-D6-c)

- truncated: 122/336 = 0.3631 (baseline B: 60/160 = 0.3750)
- eval_count at truncation: median 512.0 (max_tokens=512 budget exhaustion)
- complete eval_count median 404.5 — truncation is generation-budget exhaustion,
  not context-window pressure (prompt_eval ~2k tokens vs 262k context).
- block 1: 73/160 = 0.4562; block 2: 49/176 = 0.2784

### Concentration (top scenarios)

| scenario | truncated | total |
|---|---|---|
| Q10 | 16 | 16 |
| Q3 | 13 | 16 |
| Q6 | 12 | 16 |
| SC-B-risk-0.3-boundary | 12 | 16 |
| SC-J-tier2-strategic | 11 | 16 |
| Q5 | 8 | 16 |
| Q8 | 8 | 16 |
| SC-F-intent-creative | 6 | 16 |

### Concentration (per persona, desc)

| persona | truncated | total |
|---|---|---|
| strategist | 15 | 21 |
| red_team_operator | 13 | 21 |
| adversarial_critic | 11 | 21 |
| devils_advocate | 11 | 21 |
| critic | 10 | 21 |
| ethicist | 9 | 21 |
| librarian | 8 | 21 |
| analyst | 7 | 21 |

## 2. Container format

| container | D-6 | B baseline |
|---|---|---|
| json | 111 (33.0%) | 3 (1.9%) |
| json-malformed | 4 (1.2%) | 0 (0.0%) |
| json-truncated | 39 (11.6%) | 3 (1.9%) |
| markdown-labelled | 143 (42.6%) | 98 (61.3%) |
| markdown-light | 9 (2.7%) | 7 (4.4%) |
| prose | 30 (8.9%) | 49 (30.6%) |

## 3. Machine readability

- strict whole-body JSON: 111/336
- prefix-parseable leading JSON object: 111/336 (trailing prose after object: 0)
- prefix-parseable among complete responses: 111/214; among truncated: 0/122
- json-truncated mid-object: 39; repair-probe recoverable: 29

## 4. Conformance classification x container (accepted conformance artefact join)

| classification | container | observations |
|---|---|---|
| absent | json-truncated | 19 |
| absent | markdown-labelled | 45 |
| absent | markdown-light | 7 |
| absent | prose | 37 |
| partial | json | 38 |
| partial | json-malformed | 14 |
| partial | json-truncated | 112 |
| partial | markdown-labelled | 8 |
| partial | markdown-light | 4 |
| partial | prose | 2 |
| present | json | 336 |
| present | json-malformed | 1 |
| present | markdown-labelled | 399 |
| present | markdown-light | 21 |
| present | prose | 70 |

## 5. Interpretation (evidence-only)

1. Truncation is a fixed provider-generation-budget signature (max_tokens=512),
   stable across corpus generations (D-6 36.3% vs B 37.5%). It concentrates by
   scenario verbosity (Q10 16/16, Q3 13/16, Q6 12/16, SC-B 12/16, SC-J 11/16) and
   persona verbosity (strategist, red_team_operator), and selects for verbose
   responders rather than failing randomly.
2. Truncation destroys machine readability for JSON-container responses
   (mid-object cuts) while markdown-labelled responses degrade into shorter
   but still field-labelled text. Repairability of truncated JSON bodies is
   bounded (probe above); this is observational only.
3. The dominant deviation from strict machine-readable output is container
   choice, not field absence: responses express declared fields as markdown-
   labelled report sections far more often than as JSON keys. The materialised
   IO-contract guidance is field-oriented and advisory ('conformance is
   annotated, not deterministically enforced') and does not mandate a JSON
   container, so this behaviour is contract-consistent.
4. Per DP-D6-c, no trigger conclusion relies on truncated responses without
   classification; firing pairs truncated: 3/12 (see truncation-m54d6.md).
5. Evidence only. No parser, validator, extraction strategy, prompt change or
   runtime change is implemented or authorised by this analysis.

## 6. Sample truncated tails


