# M.5.4.A Extension — Q1–Q10 Cross-Corpus Comparison

Generated: 2026-10-02T09:18:35+00:00

Evidence-only comparison of persona differentiation strength between the accepted baseline corpus (Q1–Q5) and the ratified extension corpus (Q6–Q10). Metric: mean pairwise persona-payload similarity per persona (lower = more differentiated from the rest of the corpus). Findings only — no fixes, no redesign proposals, per the extension directive.

## Per-persona drift

| Persona | baseline mean sim | extension mean sim | delta | baseline rank | extension rank | rank shift |
|---|---|---|---|---|---|---|
| `adversarial_critic` | 0.1475 | 0.1475 | +0.0000 | 11 | 11 | +0 |
| `analyst` | 0.0932 | 0.0932 | +0.0000 | 4 | 4 | +0 |
| `chaos_monkey` | 0.1329 | 0.1329 | +0.0000 | 8 | 8 | +0 |
| `creative` | 0.1031 | 0.1031 | +0.0000 | 5 | 5 | +0 |
| `critic` | 0.1110 | 0.1110 | +0.0000 | 6 | 6 | +0 |
| `devils_advocate` | 0.1152 | 0.1152 | +0.0000 | 7 | 7 | +0 |
| `engineer` | 0.1620 | 0.1620 | +0.0000 | 14 | 14 | +0 |
| `ethicist` | 0.0733 | 0.0733 | +0.0000 | 1 | 1 | +0 |
| `historian` | 0.1446 | 0.1446 | +0.0000 | 10 | 10 | +0 |
| `librarian` | 0.1576 | 0.1576 | +0.0000 | 13 | 13 | +0 |
| `linguist` | 0.1664 | 0.1664 | +0.0000 | 15 | 15 | +0 |
| `optimiser` | 0.1435 | 0.1435 | +0.0000 | 9 | 9 | +0 |
| `red_team_operator` | 0.0889 | 0.0889 | +0.0000 | 3 | 3 | +0 |
| `researcher` | 0.1824 | 0.1824 | +0.0000 | 16 | 16 | +0 |
| `safety_officer` | 0.0801 | 0.0801 | +0.0000 | 2 | 2 | +0 |
| `strategist` | 0.1532 | 0.1532 | +0.0000 | 12 | 12 | +0 |

Rank 1 = most differentiated (lowest mean similarity). Delta = extension mean − baseline mean (positive = moved closer to the corpus centroid, i.e. weaker differentiation).

## Weak-cluster persistence (researcher / linguist / engineer)

- Baseline three weakest-differentiated personas (highest mean similarity): `researcher` (0.1824), `linguist` (0.1664), `engineer` (0.1620).
- Extension three weakest-differentiated personas: `researcher` (0.1824), `linguist` (0.1664), `engineer` (0.1620).
- Same personas still clustered (intersection): `engineer`, `linguist`, `researcher` (3/3 persisted).

## High-similarity pairs (>= 0.8 persona-payload similarity)

- Baseline corpus (Q1–Q5) unique pairs >= 0.8: 0 of 120.
- Extension corpus (Q6–Q10) unique pairs >= 0.8: 0 of 120.
- No new high-similarity clusters emerged.

## Potential persona collapse (>= 0.9 in either corpus)

- None. No pair in either corpus reached persona-payload similarity >= 0.9 in any question; no persona-collapse evidence.

## Drift findings (|delta| >= 0.05)

- No persona moved by >= 0.05 mean similarity between corpora; differentiation strength is stable across the question families.

## Directive questions — answers

- Corpus-mean pairwise persona-payload similarity: baseline 0.1284 vs extension 0.1284 — corpus-mean differentiation is identical.
- Are the same personas still clustered? `engineer`, `linguist`, `researcher` (3/3 of the baseline weak cluster persist as the extension weak cluster).
- Are there new clusters (extension pairs >= 0.8 absent from baseline)? 0.

