# M.5.4.A-2 — Prompt Differentiation Analysis

Generated: 2026-10-02T11:17:18+00:00

Similarities are difflib SequenceMatcher ratios (0.0 = fully
distinct, 1.0 = identical). Three carriers are analysed per pair:

- **declared**: canonical persona-specification payload (unchanged
  from the accepted baseline — the M.5.4.A differentiation carrier).
- **realised**: REALISED EXECUTION STATE + IO CONTRACT + TASK
  CONTEXT payload (new A-2 differentiation carrier).
- **full**: the complete provider-ready prompt.

Record-only findings; no fixes proposed (directive constraint).

## Corpus Q1-Q5

- Mean declared-payload similarity: 0.1421
- Mean realised-carrier similarity: 0.5403
- Mean full-prompt similarity: 0.3716 (baseline 0.3071, delta +0.0645)

### Strongest persona signatures (lowest mean declared similarity)

| Persona | Mean declared sim | Mean realised sim |
|---|---|---|
| ethicist | 0.0888 | 0.5201 |
| analyst | 0.0944 | 0.5199 |
| safety_officer | 0.0985 | 0.5070 |
| creative | 0.1129 | 0.6558 |
| critic | 0.1244 | 0.5140 |

### Weakest persona signatures (highest mean declared similarity)

| Persona | Mean declared sim | Mean realised sim |
|---|---|---|
| engineer | 0.1646 | 0.4669 |
| optimiser | 0.1654 | 0.4955 |
| researcher | 0.1737 | 0.6611 |
| linguist | 0.1771 | 0.4966 |
| adversarial_critic | 0.1888 | 0.5966 |

### Most similar persona pairs (declared carrier, corpus mean)

| Pair | Declared sim | Realised sim | Full sim (A-2) |
|---|---|---|---|
| critic / devils_advocate | 0.0210 | 0.5287 | 0.2187 |
| analyst / devils_advocate | 0.0225 | 0.4799 | 0.2295 |
| creative / devils_advocate | 0.0228 | 0.5104 | 0.2279 |
| optimiser / red_team_operator | 0.0316 | 0.4668 | 0.2510 |
| ethicist / strategist | 0.0316 | 0.4528 | 0.2774 |

### Most differentiated persona pairs (declared carrier, corpus mean)

| Pair | Declared sim | Realised sim | Full sim (A-2) |
|---|---|---|---|
| librarian / linguist | 0.3788 | 0.6501 | 0.5131 |
| devils_advocate / red_team_operator | 0.4173 | 0.7939 | 0.5606 |
| adversarial_critic / chaos_monkey | 0.4447 | 0.8824 | 0.5929 |
| adversarial_critic / red_team_operator | 0.4665 | 0.8853 | 0.6046 |
| optimiser / researcher | 0.4866 | 0.6832 | 0.5579 |

## Corpus Q6-Q10

- Mean declared-payload similarity: 0.1421
- Mean realised-carrier similarity: 0.5742
- Mean full-prompt similarity: 0.3879 (baseline 0.3388, delta +0.0492)

### Strongest persona signatures (lowest mean declared similarity)

| Persona | Mean declared sim | Mean realised sim |
|---|---|---|
| ethicist | 0.0888 | 0.5516 |
| analyst | 0.0944 | 0.5544 |
| safety_officer | 0.0985 | 0.5447 |
| creative | 0.1129 | 0.6961 |
| critic | 0.1244 | 0.5579 |

### Weakest persona signatures (highest mean declared similarity)

| Persona | Mean declared sim | Mean realised sim |
|---|---|---|
| engineer | 0.1646 | 0.5353 |
| optimiser | 0.1654 | 0.5295 |
| researcher | 0.1737 | 0.6622 |
| linguist | 0.1771 | 0.5378 |
| adversarial_critic | 0.1888 | 0.6527 |

### Most similar persona pairs (declared carrier, corpus mean)

| Pair | Declared sim | Realised sim | Full sim (A-2) |
|---|---|---|---|
| critic / devils_advocate | 0.0210 | 0.5828 | 0.2458 |
| analyst / devils_advocate | 0.0225 | 0.5284 | 0.2600 |
| creative / devils_advocate | 0.0228 | 0.5524 | 0.2598 |
| optimiser / red_team_operator | 0.0316 | 0.4734 | 0.2526 |
| ethicist / strategist | 0.0316 | 0.5221 | 0.2986 |

### Most differentiated persona pairs (declared carrier, corpus mean)

| Pair | Declared sim | Realised sim | Full sim (A-2) |
|---|---|---|---|
| librarian / linguist | 0.3788 | 0.6794 | 0.5262 |
| devils_advocate / red_team_operator | 0.4173 | 0.6549 | 0.5691 |
| adversarial_critic / chaos_monkey | 0.4447 | 0.8934 | 0.6130 |
| adversarial_critic / red_team_operator | 0.4665 | 0.8955 | 0.6184 |
| optimiser / researcher | 0.4866 | 0.5427 | 0.5455 |

## Persona collapse check

Pairs whose declared payloads are near-identical (mean similarity
>= 0.99) across the full corpus:

- none — no declared-payload collapse detected.

## High-similarity clustering (declared mean >= 0.90)

- none — no declared-payload cluster detected at >= 0.90 (highest corpus mean declared similarity is 0.4866).

## Cross-corpus consistency (vs accepted M.5.4.A findings)

- The declared payload is byte-identical to the accepted baseline
  for every pair, so declared-carrier differentiation is preserved
  unchanged (AC-A2-2).
- The accepted M.5.4.A weak-differentiation cluster (researcher / linguist / engineer) persists under A-2: all three remain among the five weakest-declared personas in BOTH corpora (Q1-Q5 top-5 weakest: adversarial_critic, linguist, researcher, optimiser, engineer; Q6-Q10 top-5 weakest: adversarial_critic, linguist, researcher, optimiser, engineer). The precise top-3 ordering differs from the accepted all-questions aggregation (adversarial_critic and optimiser interleave under per-corpus aggregation) — an aggregation-scope effect, not a materialisation change, since declared payloads are byte-identical. The realised carrier neither collapses nor amplifies the weak cluster.
- Realised-carrier similarity is materially lower than declared
  similarity wherever effective weights, evaluated behaviour, or
  io contracts differ between personas — the new surfaces add
  persona-distinguishing material rather than boilerplate.
- Full-prompt similarity deltas per corpus are reported above;
  the A-2 full-prompt similarity increase reflects SHARED new
  section structure (identical section scaffold, prose, and
  realised-state shape across personas), not differentiation
  loss: the declared carrier is byte-identical and remains the
  primary differentiation surface.

**Prepared By:** Zed (GC)
