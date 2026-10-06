# M.5.4.D-4 vs M.5.4.D-2 — Prompt Corpus Comparison

Generated: 2026-10-02T16:48:45+00:00

## Verdict summary

- Pairs compared: **160** (16 personas x 10 questions)
- Prompts byte-identical vs accepted D-2 corpus: **128/160**
- Changed pairs: **32** (proven derived-context-only: **32/32**)
- Changed pairs concentrated on questions: **[3, 6]** (expected [3, 6])
- Derived-context materialised pairs: **32** (Q3: 16, Q6: 16)
- USER section identical (RG-2 ingress lineage): **160/160**
- Derivation matrix scenarios passing: **17/17**
- Cross-context determinism: **160/160**
- RG-2 regression suite: **OK** (693 passed in 88.82s (0:01:28))
- Accepted-artefact immutability: **verified**
- Grammar carries no derived-context production: **True**
- Derivation layer purity (no env/network/provider): **True**

## What changed, and only what

D-4 adds an engine-owned deterministic context derivation layer (DP-D4-1 Option A). Under the delegated corpus context the layer surfaces exactly two question-level realised states:

- **Q3** — `intent_class` classified `strategic` via the tier-1 explicit rule `solution strategy` (risk surface: `no-evidence`).
- **Q6** — `risk_score` scored `0.3` from `production_impact` evidence (`production`; intent surface: `no-match`).

Those 32 pairs differ from the accepted D-2 corpus ONLY by the `derived_context` block inside REALISED EXECUTION STATE. The comparison proves this structurally: the realised section gains exactly the `derived_context` key; every other realised key and every other section (PERSONA SPECIFICATION, IO CONTRACT, TASK CONTEXT, USER) is byte-canonically identical. All other 128 pairs are byte-identical. The prompt echo binds the derivation to the input by SHA-256 digest only — the canonical query itself is never re-carried in the prompt body (DR-S6-5: the USER section alone carries the query verbatim).

## What did NOT change

Derived surfaces have no cognitive consumer (R-D3-1/R-D3-3): effective weights equal the pre-D-4 baseline (base + deterministic biases, no dynamic-rule firing) and `triggered_modes` remain engine-evaluated and empty for every corpus pair. No trigger activation, no action execution, no behaviour-mode change, no grammar change.

## Where derivation IS demonstrated

Engine-level, in-process, no provider: see `derivation-matrix-d4.json` — the 10 accepted corpus questions plus 7 synthetic scenarios (ambiguity fail-closed, tier-2 implicit classification, tier priority, score clamping, word-boundary matching, blank input, invalid input), each pinned to the classification contract and replayed from its recorded source input.

## Per-pair results

| Q | Persona | Byte-identical | Derived-only delta | Char delta |
| --- | --- | --- | --- | --- |
| 1 | adversarial_critic | yes | n/a | 0 |
| 1 | analyst | yes | n/a | 0 |
| 1 | chaos_monkey | yes | n/a | 0 |
| 1 | creative | yes | n/a | 0 |
| 1 | critic | yes | n/a | 0 |
| 1 | devils_advocate | yes | n/a | 0 |
| 1 | engineer | yes | n/a | 0 |
| 1 | ethicist | yes | n/a | 0 |
| 1 | historian | yes | n/a | 0 |
| 1 | librarian | yes | n/a | 0 |
| 1 | linguist | yes | n/a | 0 |
| 1 | optimiser | yes | n/a | 0 |
| 1 | red_team_operator | yes | n/a | 0 |
| 1 | researcher | yes | n/a | 0 |
| 1 | safety_officer | yes | n/a | 0 |
| 1 | strategist | yes | n/a | 0 |
| 2 | adversarial_critic | yes | n/a | 0 |
| 2 | analyst | yes | n/a | 0 |
| 2 | chaos_monkey | yes | n/a | 0 |
| 2 | creative | yes | n/a | 0 |
| 2 | critic | yes | n/a | 0 |
| 2 | devils_advocate | yes | n/a | 0 |
| 2 | engineer | yes | n/a | 0 |
| 2 | ethicist | yes | n/a | 0 |
| 2 | historian | yes | n/a | 0 |
| 2 | librarian | yes | n/a | 0 |
| 2 | linguist | yes | n/a | 0 |
| 2 | optimiser | yes | n/a | 0 |
| 2 | red_team_operator | yes | n/a | 0 |
| 2 | researcher | yes | n/a | 0 |
| 2 | safety_officer | yes | n/a | 0 |
| 2 | strategist | yes | n/a | 0 |
| 3 | adversarial_critic | NO | yes | 1022 |
| 3 | analyst | NO | yes | 1022 |
| 3 | chaos_monkey | NO | yes | 1022 |
| 3 | creative | NO | yes | 1022 |
| 3 | critic | NO | yes | 1022 |
| 3 | devils_advocate | NO | yes | 1022 |
| 3 | engineer | NO | yes | 1022 |
| 3 | ethicist | NO | yes | 1022 |
| 3 | historian | NO | yes | 1022 |
| 3 | librarian | NO | yes | 1022 |
| 3 | linguist | NO | yes | 1022 |
| 3 | optimiser | NO | yes | 1022 |
| 3 | red_team_operator | NO | yes | 1022 |
| 3 | researcher | NO | yes | 1022 |
| 3 | safety_officer | NO | yes | 1022 |
| 3 | strategist | NO | yes | 1022 |
| 4 | adversarial_critic | yes | n/a | 0 |
| 4 | analyst | yes | n/a | 0 |
| 4 | chaos_monkey | yes | n/a | 0 |
| 4 | creative | yes | n/a | 0 |
| 4 | critic | yes | n/a | 0 |
| 4 | devils_advocate | yes | n/a | 0 |
| 4 | engineer | yes | n/a | 0 |
| 4 | ethicist | yes | n/a | 0 |
| 4 | historian | yes | n/a | 0 |
| 4 | librarian | yes | n/a | 0 |
| 4 | linguist | yes | n/a | 0 |
| 4 | optimiser | yes | n/a | 0 |
| 4 | red_team_operator | yes | n/a | 0 |
| 4 | researcher | yes | n/a | 0 |
| 4 | safety_officer | yes | n/a | 0 |
| 4 | strategist | yes | n/a | 0 |
| 5 | adversarial_critic | yes | n/a | 0 |
| 5 | analyst | yes | n/a | 0 |
| 5 | chaos_monkey | yes | n/a | 0 |
| 5 | creative | yes | n/a | 0 |
| 5 | critic | yes | n/a | 0 |
| 5 | devils_advocate | yes | n/a | 0 |
| 5 | engineer | yes | n/a | 0 |
| 5 | ethicist | yes | n/a | 0 |
| 5 | historian | yes | n/a | 0 |
| 5 | librarian | yes | n/a | 0 |
| 5 | linguist | yes | n/a | 0 |
| 5 | optimiser | yes | n/a | 0 |
| 5 | red_team_operator | yes | n/a | 0 |
| 5 | researcher | yes | n/a | 0 |
| 5 | safety_officer | yes | n/a | 0 |
| 5 | strategist | yes | n/a | 0 |
| 6 | adversarial_critic | NO | yes | 947 |
| 6 | analyst | NO | yes | 947 |
| 6 | chaos_monkey | NO | yes | 947 |
| 6 | creative | NO | yes | 947 |
| 6 | critic | NO | yes | 947 |
| 6 | devils_advocate | NO | yes | 947 |
| 6 | engineer | NO | yes | 947 |
| 6 | ethicist | NO | yes | 947 |
| 6 | historian | NO | yes | 947 |
| 6 | librarian | NO | yes | 947 |
| 6 | linguist | NO | yes | 947 |
| 6 | optimiser | NO | yes | 947 |
| 6 | red_team_operator | NO | yes | 947 |
| 6 | researcher | NO | yes | 947 |
| 6 | safety_officer | NO | yes | 947 |
| 6 | strategist | NO | yes | 947 |
| 7 | adversarial_critic | yes | n/a | 0 |
| 7 | analyst | yes | n/a | 0 |
| 7 | chaos_monkey | yes | n/a | 0 |
| 7 | creative | yes | n/a | 0 |
| 7 | critic | yes | n/a | 0 |
| 7 | devils_advocate | yes | n/a | 0 |
| 7 | engineer | yes | n/a | 0 |
| 7 | ethicist | yes | n/a | 0 |
| 7 | historian | yes | n/a | 0 |
| 7 | librarian | yes | n/a | 0 |
| 7 | linguist | yes | n/a | 0 |
| 7 | optimiser | yes | n/a | 0 |
| 7 | red_team_operator | yes | n/a | 0 |
| 7 | researcher | yes | n/a | 0 |
| 7 | safety_officer | yes | n/a | 0 |
| 7 | strategist | yes | n/a | 0 |
| 8 | adversarial_critic | yes | n/a | 0 |
| 8 | analyst | yes | n/a | 0 |
| 8 | chaos_monkey | yes | n/a | 0 |
| 8 | creative | yes | n/a | 0 |
| 8 | critic | yes | n/a | 0 |
| 8 | devils_advocate | yes | n/a | 0 |
| 8 | engineer | yes | n/a | 0 |
| 8 | ethicist | yes | n/a | 0 |
| 8 | historian | yes | n/a | 0 |
| 8 | librarian | yes | n/a | 0 |
| 8 | linguist | yes | n/a | 0 |
| 8 | optimiser | yes | n/a | 0 |
| 8 | red_team_operator | yes | n/a | 0 |
| 8 | researcher | yes | n/a | 0 |
| 8 | safety_officer | yes | n/a | 0 |
| 8 | strategist | yes | n/a | 0 |
| 9 | adversarial_critic | yes | n/a | 0 |
| 9 | analyst | yes | n/a | 0 |
| 9 | chaos_monkey | yes | n/a | 0 |
| 9 | creative | yes | n/a | 0 |
| 9 | critic | yes | n/a | 0 |
| 9 | devils_advocate | yes | n/a | 0 |
| 9 | engineer | yes | n/a | 0 |
| 9 | ethicist | yes | n/a | 0 |
| 9 | historian | yes | n/a | 0 |
| 9 | librarian | yes | n/a | 0 |
| 9 | linguist | yes | n/a | 0 |
| 9 | optimiser | yes | n/a | 0 |
| 9 | red_team_operator | yes | n/a | 0 |
| 9 | researcher | yes | n/a | 0 |
| 9 | safety_officer | yes | n/a | 0 |
| 9 | strategist | yes | n/a | 0 |
| 10 | adversarial_critic | yes | n/a | 0 |
| 10 | analyst | yes | n/a | 0 |
| 10 | chaos_monkey | yes | n/a | 0 |
| 10 | creative | yes | n/a | 0 |
| 10 | critic | yes | n/a | 0 |
| 10 | devils_advocate | yes | n/a | 0 |
| 10 | engineer | yes | n/a | 0 |
| 10 | ethicist | yes | n/a | 0 |
| 10 | historian | yes | n/a | 0 |
| 10 | librarian | yes | n/a | 0 |
| 10 | linguist | yes | n/a | 0 |
| 10 | optimiser | yes | n/a | 0 |
| 10 | red_team_operator | yes | n/a | 0 |
| 10 | researcher | yes | n/a | 0 |
| 10 | safety_officer | yes | n/a | 0 |
| 10 | strategist | yes | n/a | 0 |

