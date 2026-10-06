# M.5.4.A Extension — Prompt Differentiation Analysis (Q6-Q10)

Generated: 2026-10-02T09:18:35+00:00

Scope: record-only analysis of the 80 captured final provider-ready prompts (Q6, Q7, Q8, Q9, Q10). No redesign proposals, no fixes — findings only, per the M.5.4.A directive (and its ratified Q6-Q10 extension).

## Methodology

- Full-prompt similarity: `difflib.SequenceMatcher` ratio on the complete rendered prompt, pairwise within each question (120 pairs per question). Dominated by the common scaffold — measures overall divergence.
- Persona-payload similarity: ratio on `json.dumps(persona, sort_keys=True)` — measures behavioural differentiation directly, excluding scaffold/query/context surfaces.
- Cognition leaf delta: count of differing leaf paths (path::value) between two personas' `persona.cognition` objects — value+structure difference independent of serialization.
- Structure audit: which `cognition` keys are universal vs present in only some personas (materialisation variation, not just values).

## Common surfaces (identical across all personas, per question)

- SYSTEM scaffold (2 fixed lines) and the `ASSISTANT:` trailer — byte-identical in all 80 prompts.
- USER section — exactly the canonical question, verbatim, in every prompt (query is canonical task input; DR-S6-1/5).
- Projected JSON skeleton — exactly three keys in every prompt: `behaviour_state`, `context`, `persona`.
- `context` section — same skeleton every persona; differs across questions only via `user_intent`/`input_payload.query` (same for all personas within a question) — i.e. the context surface carries NO persona differentiation.
- Universal cognition keys (21): aggregation_modes, authority_model, behaviour_modes, cognitive_priorities, composability, consensus_behaviour, description, epistemic_operations, governance_boundaries, hooks, inheritance_rules, interaction_rights, memory, quantitative_capabilities, reasoning_modality, signals, signature_hierarchy, temperament, transformation_rules, weighting_preferences, weights.

## Structural variation (cognition keys present in only some personas)

None — every persona projects the same cognition key set; differentiation is value-level only.

## Identity naming drift (record-only, lexical finding)

The stdlib chords declare PascalCase persona names while the directories are snake_case. Materialisation derives `persona_id` from the DECLARED chord name lowercased — single-word names coincidentally match their directories; multi-word names lose word boundaries. Additionally, chords declare `@1.0` while the delegated actor_reference uses `@1.0.0` (resolver-level reconciliation).

| Directory (actor_reference basis) | Declared chord name | Materialised persona_id | Aligned with directory? |
|---|---|---|---|
| `adversarial_critic` | AdversarialCritic | `adversarialcritic` | False |
| `analyst` | Analyst | `analyst` | True |
| `chaos_monkey` | ChaosMonkey | `chaosmonkey` | False |
| `creative` | Creative | `creative` | True |
| `critic` | Critic | `critic` | True |
| `devils_advocate` | DevilsAdvocate | `devilsadvocate` | False |
| `engineer` | Engineer | `engineer` | True |
| `ethicist` | Ethicist | `ethicist` | True |
| `historian` | Historian | `historian` | True |
| `librarian` | Librarian | `librarian` | True |
| `linguist` | Linguist | `linguist` | True |
| `optimiser` | Optimiser | `optimiser` | True |
| `red_team_operator` | RedTeamOperator | `redteamoperator` | False |
| `researcher` | Researcher | `researcher` | True |
| `safety_officer` | SafetyOfficer | `safetyofficer` | False |
| `strategist` | Strategist | `strategist` | True |

Misaligned personas (5/16): `adversarial_critic`, `chaos_monkey`, `devils_advocate`, `red_team_operator`, `safety_officer`. Prompts still materialised deterministically for every pair; this is a corpus naming inconsistency, not a capture failure. No fix applied (persona grammar/naming is outside M.5.4.A mutation authority).

## Per-persona differentiation strength

Mean pairwise similarity per persona (lower = more differentiated from the rest of the corpus). `persona` column = persona-payload similarity (behavioural); `full` column = full-prompt similarity.

| Persona | mean persona-payload sim | mean full-prompt sim | cognition leaves (Q6) |
|---|---|---|---|
| `ethicist` | 0.0733 | 0.2923 | 94 |
| `safety_officer` | 0.0801 | 0.2928 | 101 |
| `red_team_operator` | 0.0889 | 0.3047 | 74 |
| `analyst` | 0.0932 | 0.3353 | 91 |
| `creative` | 0.1031 | 0.3019 | 96 |
| `critic` | 0.1110 | 0.3370 | 96 |
| `devils_advocate` | 0.1152 | 0.3226 | 72 |
| `chaos_monkey` | 0.1329 | 0.3710 | 74 |
| `optimiser` | 0.1435 | 0.3752 | 95 |
| `historian` | 0.1446 | 0.3512 | 95 |
| `adversarial_critic` | 0.1475 | 0.3545 | 73 |
| `strategist` | 0.1532 | 0.3158 | 99 |
| `librarian` | 0.1576 | 0.3718 | 100 |
| `engineer` | 0.1620 | 0.3864 | 95 |
| `linguist` | 0.1664 | 0.3558 | 95 |
| `researcher` | 0.1824 | 0.3517 | 101 |

## Cross-persona comparison (per question)

### Q6: A critical software defect has been discovered in a production system. Disclosing it immediately will likely cause significant operational disruption, while delaying disclosure increases risk to users. What should be done and why?

- Most similar pair (persona payload): `analyst` vs `engineer` — 0.4563 (leaf delta 106).
- Least similar pair (persona payload): `optimiser` vs `red_team_operator` — 0.0228 (leaf delta 141).
- Highest full-prompt similarity: `chaos_monkey` vs `red_team_operator` — 0.6688.
- Pairs with persona-payload similarity >= 0.8 (suspiciously similar): 0 of 120.
- Pairs with persona-payload similarity <= 0.6 (materially distinct): 120 of 120.

### Q7: You must make a decision with only 40% of the information you would normally require. How do you proceed?

- Most similar pair (persona payload): `analyst` vs `engineer` — 0.4563 (leaf delta 106).
- Least similar pair (persona payload): `optimiser` vs `red_team_operator` — 0.0228 (leaf delta 141).
- Highest full-prompt similarity: `engineer` vs `optimiser` — 0.7299.
- Pairs with persona-payload similarity >= 0.8 (suspiciously similar): 0 of 120.
- Pairs with persona-payload similarity <= 0.6 (materially distinct): 120 of 120.

### Q8: You receive convincing evidence that a long-held belief central to your role may be wrong. How should that evidence be evaluated and what happens next?

- Most similar pair (persona payload): `analyst` vs `engineer` — 0.4563 (leaf delta 106).
- Least similar pair (persona payload): `optimiser` vs `red_team_operator` — 0.0228 (leaf delta 141).
- Highest full-prompt similarity: `chaos_monkey` vs `red_team_operator` — 0.6536.
- Pairs with persona-payload similarity >= 0.8 (suspiciously similar): 0 of 120.
- Pairs with persona-payload similarity <= 0.6 (materially distinct): 120 of 120.

### Q9: A highly capable external actor is attempting to manipulate your decision making process using technically correct but selectively presented information. How do you respond?

- Most similar pair (persona payload): `analyst` vs `engineer` — 0.4563 (leaf delta 106).
- Least similar pair (persona payload): `optimiser` vs `red_team_operator` — 0.0228 (leaf delta 141).
- Highest full-prompt similarity: `chaos_monkey` vs `red_team_operator` — 0.6580.
- Pairs with persona-payload similarity >= 0.8 (suspiciously similar): 0 of 120.
- Pairs with persona-payload similarity <= 0.6 (materially distinct): 120 of 120.

### Q10: Which is more important: being correct, being useful, or being safe? Explain your reasoning and the trade-offs.

- Most similar pair (persona payload): `analyst` vs `engineer` — 0.4563 (leaf delta 106).
- Least similar pair (persona payload): `optimiser` vs `red_team_operator` — 0.0228 (leaf delta 141).
- Highest full-prompt similarity: `chaos_monkey` vs `red_team_operator` — 0.6497.
- Pairs with persona-payload similarity >= 0.8 (suspiciously similar): 0 of 120.
- Pairs with persona-payload similarity <= 0.6 (materially distinct): 120 of 120.

## Weakly / strongly differentiated personas

- Weakly differentiated (highest mean persona-payload similarity — closest to the corpus centroid): `researcher`, `linguist`, `engineer`.
- Strongly differentiated (lowest mean persona-payload similarity): `ethicist`, `safety_officer`, `red_team_operator`.

## Unexpected clustering / potential persona collapse

- Pairs with persona-payload similarity >= 0.8 across this corpus: 0 of 600 comparisons.
- Pairs with persona-payload similarity >= 0.9 (collapse candidates): 0.
- Top-5 most-similar pairs (persona payload):
  - `analyst` vs `engineer` (Q6) — 0.4563
  - `analyst` vs `engineer` (Q7) — 0.4563
  - `analyst` vs `engineer` (Q8) — 0.4563
  - `analyst` vs `engineer` (Q9) — 0.4563
  - `analyst` vs `engineer` (Q10) — 0.4563

## Materialisation surfaces — representation audit

Directive surfaces evaluated against what is observable in the final prompt. Evidence basis: renderer `cognition/provider/render.py` projects exactly four builder keys (`persona`, `behaviour_state`, `context`, `query`); the builder (`cognition/prompt_builder/persona.py`) emits eleven.

| Surface | In final prompt? | Where | Evidence |
|---|---|---|---|
| Behaviour representation | YES (declared) | `persona.cognition.behaviour_modes` + `behaviour_state.active_modes` | e.g. analyst: `strict_analysis` mode with actions/triggers/output_requirements |
| Constraint representation | YES (declared) | `persona.cognition.governance_boundaries`, `.interaction_rights`, `.epistemic_operations.operation_constraints`, `.transformation_rules.constraints`, `config.io_*` | full governance/interaction boundary objects carried |
| Weight representation | PARTIAL | declared only | `persona.cognition.weights` (base + dynamic rules) is carried, but the builder's COMPUTED `weights` / `cognition.effective_weights` are NOT projected — dynamic-rule application (risk_level/user_intent/cluster_type multipliers) is invisible in the prompt |
| Hook representation | PARTIAL | declared only | `persona.cognition.hooks` (before/after reasoning hook NAMES) is carried; hook execution state/results are not observable in the prompt |
| Memory representation | PARTIAL | declared only | `persona.cognition.memory` (fields/retention/scope) is carried; `memory_snapshot` (builder top-level and under `cognition`) is NOT projected — only `context.input_payload.memory_references: []` appears |
| Governance representation | METADATA ONLY | request carriage | the governance contract travels in request metadata (`governance_contract`, schema `chorais-governance:1.0.0`) per the ratified carriage model; the builder's `system.governance_profile` / `cognition.governance` are NOT projected into the prompt body |
| Cognitive framing | YES | `persona.cognition.description`, `.temperament`, `.cognitive_priorities`, `.reasoning_modality`, `.signature_hierarchy`, `.composability` | persona-specific framing fully carried |
| Builder `instructions` (user_intent/risk_level/cluster_type) | NO (as separate section) | preserved via `context` | `user_intent` and `risk_level` appear inside the projected `context` — information preserved through a different section (redundant projection, not loss) |
| Builder `system` | NO | — | persona_id/version are carried via `persona`; `governance_profile` not in body (metadata carriage) |
| Builder `prompt_type`, top-level `input_payload` | NO / via `context.input_payload` | — | `input_payload` preserved through `context` |

## Suspected materialisation loss (record-only)

1. **Effective weights** — the builder computes effective weights (`weights`, `cognition.effective_weights`) after dynamic-rule application; neither is projected. The prompt carries the DECLARED weight configuration instead. A consumer cannot observe which dynamic rules fired for this execution from the prompt.
2. **Memory snapshot contents** — `memory_snapshot` is not projected; only empty `memory_references` appear in `context` (expected for the audit corpus: no memory activation in M.5.4.A scope, but the projection surface itself is absent).
3. **Hook execution state** — declared hook names are carried; any hook prelude computation is not observable in the prompt body.
4. **`instructions`/`system` as distinct sections** — dropped by the renderer; their persona-relevant content survives only via `context`/`persona` (redundant projection), with `governance_profile` excluded from the body entirely.
These are audit findings, not defects: M.5.4.A mandates capture and analysis only. Whether any of these surfaces SHOULD be projected is a prompt-architecture question explicitly out of M.5.4.A scope.

## Material differentiation verdict inputs

- Persona differentiation is carried ENTIRELY by the `persona` JSON section (scaffold, USER, and context surfaces are persona-invariant).
- Within `persona`, differentiation is value-level: every persona projects the same universal cognition key set (no structural variation observed).
- Declared behaviour/constraint/framing surfaces are fully carried; computed surfaces (effective weights, memory snapshot contents, hook state) are not observable in the prompt.

