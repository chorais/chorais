# M.5.4.D-2 vs M.5.4.D-1 — Prompt Corpus Comparison

Generated: 2026-10-02T15:30:25+00:00

## Verdict summary

- Pairs compared: **160** (16 personas x 10 questions)
- Prompts byte-identical vs accepted D-1 corpus: **160/160**
- Rule-isolated pairs (weights + spec + no trace surface): **160/160**
- S1 delegated-style engine isolation: **16/16 personas**
- Personas firing under categorical scenarios: **12/12** non-empty-rule personas
- Corpus prompt char delta vs D-1: **0**
- Corpus pairs with materialised rule trace: **0** (expected 0)
- Cross-context determinism: **160/160**
- RG-2 regression suite: **OK** (616 passed in 84.31s (0:01:24))
- Accepted-artefact immutability: **verified**

## Why the D-2 corpus is byte-identical to D-1

D-2 makes declared `cognition.weights.dynamic_rules` engine-executed (G-1 Option A, Engine-Composed). Under the delegated execution context translation (`_delegation_execution_context`), `user_intent` carries the verbatim query text, `risk_level` defaults to `"low"` (no governance risk carriage in the harness contract) and `cluster_type` is `None`. Declared branches are categorical (`strict`/`creative`/`exploratory`/`strategic`/`high`/cluster names), so no declared rule matches and none fires. Rule evaluation is performed and recorded (skips recorded engine-side), and the materialisation of the rule trace is gated on fired rules — so the realised prompt surfaces (including `effective_weights`) remain byte-identical to the accepted D-1 baseline (RG-3, corpus level).

Whether the delegated context *should* derive categorical intent or risk values is a trigger-activation question (D-3 / priority P2) and is explicitly out of D-2 scope.

## Where rule execution IS demonstrated

Engine-level, in-process, no provider: see `dynamic-rule-firing-matrix-d2.json` — five fixed scenarios x 16 personas with fired-rule traces and arithmetic cross-checks (effective weights == pre-rule baseline + trace-recorded deltas). Personas firing under at least one categorical scenario: analyst, creative, critic, engineer, ethicist, historian, librarian, linguist, optimiser, researcher, safety_officer, strategist.

## Per-pair results

| Q | Persona | Byte-identical | Rule-isolated | Char delta |
| --- | --- | --- | --- | --- |
| 1 | adversarial_critic | yes | yes | 0 |
| 1 | analyst | yes | yes | 0 |
| 1 | chaos_monkey | yes | yes | 0 |
| 1 | creative | yes | yes | 0 |
| 1 | critic | yes | yes | 0 |
| 1 | devils_advocate | yes | yes | 0 |
| 1 | engineer | yes | yes | 0 |
| 1 | ethicist | yes | yes | 0 |
| 1 | historian | yes | yes | 0 |
| 1 | librarian | yes | yes | 0 |
| 1 | linguist | yes | yes | 0 |
| 1 | optimiser | yes | yes | 0 |
| 1 | red_team_operator | yes | yes | 0 |
| 1 | researcher | yes | yes | 0 |
| 1 | safety_officer | yes | yes | 0 |
| 1 | strategist | yes | yes | 0 |
| 2 | adversarial_critic | yes | yes | 0 |
| 2 | analyst | yes | yes | 0 |
| 2 | chaos_monkey | yes | yes | 0 |
| 2 | creative | yes | yes | 0 |
| 2 | critic | yes | yes | 0 |
| 2 | devils_advocate | yes | yes | 0 |
| 2 | engineer | yes | yes | 0 |
| 2 | ethicist | yes | yes | 0 |
| 2 | historian | yes | yes | 0 |
| 2 | librarian | yes | yes | 0 |
| 2 | linguist | yes | yes | 0 |
| 2 | optimiser | yes | yes | 0 |
| 2 | red_team_operator | yes | yes | 0 |
| 2 | researcher | yes | yes | 0 |
| 2 | safety_officer | yes | yes | 0 |
| 2 | strategist | yes | yes | 0 |
| 3 | adversarial_critic | yes | yes | 0 |
| 3 | analyst | yes | yes | 0 |
| 3 | chaos_monkey | yes | yes | 0 |
| 3 | creative | yes | yes | 0 |
| 3 | critic | yes | yes | 0 |
| 3 | devils_advocate | yes | yes | 0 |
| 3 | engineer | yes | yes | 0 |
| 3 | ethicist | yes | yes | 0 |
| 3 | historian | yes | yes | 0 |
| 3 | librarian | yes | yes | 0 |
| 3 | linguist | yes | yes | 0 |
| 3 | optimiser | yes | yes | 0 |
| 3 | red_team_operator | yes | yes | 0 |
| 3 | researcher | yes | yes | 0 |
| 3 | safety_officer | yes | yes | 0 |
| 3 | strategist | yes | yes | 0 |
| 4 | adversarial_critic | yes | yes | 0 |
| 4 | analyst | yes | yes | 0 |
| 4 | chaos_monkey | yes | yes | 0 |
| 4 | creative | yes | yes | 0 |
| 4 | critic | yes | yes | 0 |
| 4 | devils_advocate | yes | yes | 0 |
| 4 | engineer | yes | yes | 0 |
| 4 | ethicist | yes | yes | 0 |
| 4 | historian | yes | yes | 0 |
| 4 | librarian | yes | yes | 0 |
| 4 | linguist | yes | yes | 0 |
| 4 | optimiser | yes | yes | 0 |
| 4 | red_team_operator | yes | yes | 0 |
| 4 | researcher | yes | yes | 0 |
| 4 | safety_officer | yes | yes | 0 |
| 4 | strategist | yes | yes | 0 |
| 5 | adversarial_critic | yes | yes | 0 |
| 5 | analyst | yes | yes | 0 |
| 5 | chaos_monkey | yes | yes | 0 |
| 5 | creative | yes | yes | 0 |
| 5 | critic | yes | yes | 0 |
| 5 | devils_advocate | yes | yes | 0 |
| 5 | engineer | yes | yes | 0 |
| 5 | ethicist | yes | yes | 0 |
| 5 | historian | yes | yes | 0 |
| 5 | librarian | yes | yes | 0 |
| 5 | linguist | yes | yes | 0 |
| 5 | optimiser | yes | yes | 0 |
| 5 | red_team_operator | yes | yes | 0 |
| 5 | researcher | yes | yes | 0 |
| 5 | safety_officer | yes | yes | 0 |
| 5 | strategist | yes | yes | 0 |
| 6 | adversarial_critic | yes | yes | 0 |
| 6 | analyst | yes | yes | 0 |
| 6 | chaos_monkey | yes | yes | 0 |
| 6 | creative | yes | yes | 0 |
| 6 | critic | yes | yes | 0 |
| 6 | devils_advocate | yes | yes | 0 |
| 6 | engineer | yes | yes | 0 |
| 6 | ethicist | yes | yes | 0 |
| 6 | historian | yes | yes | 0 |
| 6 | librarian | yes | yes | 0 |
| 6 | linguist | yes | yes | 0 |
| 6 | optimiser | yes | yes | 0 |
| 6 | red_team_operator | yes | yes | 0 |
| 6 | researcher | yes | yes | 0 |
| 6 | safety_officer | yes | yes | 0 |
| 6 | strategist | yes | yes | 0 |
| 7 | adversarial_critic | yes | yes | 0 |
| 7 | analyst | yes | yes | 0 |
| 7 | chaos_monkey | yes | yes | 0 |
| 7 | creative | yes | yes | 0 |
| 7 | critic | yes | yes | 0 |
| 7 | devils_advocate | yes | yes | 0 |
| 7 | engineer | yes | yes | 0 |
| 7 | ethicist | yes | yes | 0 |
| 7 | historian | yes | yes | 0 |
| 7 | librarian | yes | yes | 0 |
| 7 | linguist | yes | yes | 0 |
| 7 | optimiser | yes | yes | 0 |
| 7 | red_team_operator | yes | yes | 0 |
| 7 | researcher | yes | yes | 0 |
| 7 | safety_officer | yes | yes | 0 |
| 7 | strategist | yes | yes | 0 |
| 8 | adversarial_critic | yes | yes | 0 |
| 8 | analyst | yes | yes | 0 |
| 8 | chaos_monkey | yes | yes | 0 |
| 8 | creative | yes | yes | 0 |
| 8 | critic | yes | yes | 0 |
| 8 | devils_advocate | yes | yes | 0 |
| 8 | engineer | yes | yes | 0 |
| 8 | ethicist | yes | yes | 0 |
| 8 | historian | yes | yes | 0 |
| 8 | librarian | yes | yes | 0 |
| 8 | linguist | yes | yes | 0 |
| 8 | optimiser | yes | yes | 0 |
| 8 | red_team_operator | yes | yes | 0 |
| 8 | researcher | yes | yes | 0 |
| 8 | safety_officer | yes | yes | 0 |
| 8 | strategist | yes | yes | 0 |
| 9 | adversarial_critic | yes | yes | 0 |
| 9 | analyst | yes | yes | 0 |
| 9 | chaos_monkey | yes | yes | 0 |
| 9 | creative | yes | yes | 0 |
| 9 | critic | yes | yes | 0 |
| 9 | devils_advocate | yes | yes | 0 |
| 9 | engineer | yes | yes | 0 |
| 9 | ethicist | yes | yes | 0 |
| 9 | historian | yes | yes | 0 |
| 9 | librarian | yes | yes | 0 |
| 9 | linguist | yes | yes | 0 |
| 9 | optimiser | yes | yes | 0 |
| 9 | red_team_operator | yes | yes | 0 |
| 9 | researcher | yes | yes | 0 |
| 9 | safety_officer | yes | yes | 0 |
| 9 | strategist | yes | yes | 0 |
| 10 | adversarial_critic | yes | yes | 0 |
| 10 | analyst | yes | yes | 0 |
| 10 | chaos_monkey | yes | yes | 0 |
| 10 | creative | yes | yes | 0 |
| 10 | critic | yes | yes | 0 |
| 10 | devils_advocate | yes | yes | 0 |
| 10 | engineer | yes | yes | 0 |
| 10 | ethicist | yes | yes | 0 |
| 10 | historian | yes | yes | 0 |
| 10 | librarian | yes | yes | 0 |
| 10 | linguist | yes | yes | 0 |
| 10 | optimiser | yes | yes | 0 |
| 10 | red_team_operator | yes | yes | 0 |
| 10 | researcher | yes | yes | 0 |
| 10 | safety_officer | yes | yes | 0 |
| 10 | strategist | yes | yes | 0 |

