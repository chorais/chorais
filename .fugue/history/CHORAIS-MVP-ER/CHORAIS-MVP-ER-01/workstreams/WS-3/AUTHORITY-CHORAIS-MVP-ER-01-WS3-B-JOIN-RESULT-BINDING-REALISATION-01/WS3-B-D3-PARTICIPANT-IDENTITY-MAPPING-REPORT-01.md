# WS3-B D3 — Participant Identity Mapping Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14

## 1. Ratified identity model

D5 §3 of the WS-3 design package (`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D5-c8b-participant-join-result-contract.md`) ratifies the Level-I author-facing participant identity as the **bare form**:

| Internal coordinator key | Author-facing identity |
|---|---|
| `tool:<target>#<index>` (repeated target) | `<target>#<index>` (e.g. `delayed_echo#1`) |
| `tool:<target>` / bare `<target>` (unique target) | `<target>` (e.g. `echo-b`) |

## 2. Implementation

`stage_executor.py` builds `pid_by_participant_key` while constructing
participants: internal key `tool:<target>#<index>` → output key
(`<target>` when the target appears once in the block, `<target>#<index>`
otherwise, matching the existing WS-4 output-key convention). Join records,
resolver answers, provenance metadata and error metadata all carry the bare
form; internal keys appear only in join evidence (`merge_order`,
`decision.winner`) and in join-record provenance, which are governance
surfaces, not author-facing values.

**Correction during implementation (SP-B composition):** the initial SP-B
sources used a wrong traversal assumption (authored `identifier` tool argument
treated as participant identity). The ratified D5 §3 model was re-confirmed from
the design package and the compositions rewritten: the authored `identifier`
argument is payload data (echoed verbatim into `output_text`); identity is the
target/index form. Traversal shape corrected to
`participants.<pid>.<output_key>.<field>` (values wrap under the output key).

## 3. Evidence

- `test_c8b_02_two_participants_distinct_identities` — distinct identities
  preserved; `tool:` and `#0` never appear in the author-facing population.
- `test_sp_b1` / `test_sp_b5` — subprocess receives the bare identity; internal
  key `tool:delayed_echo#1` stays in evidence (`merge_order`,
  `decision.winner`).
- `test_nb_02`/`test_c8b_07` — unknown participant (`ghost`,
  `delayed_echo#0`) → `binding.reference.unknown_participant` with
  participant and join_id in error metadata; dependent invocation never runs.
- `test_c8b_11_same_field_two_participants_no_collision` — repeated targets
  keep per-participant separation (`delayed_echo#0` vs `delayed_echo#1`).

## 4. Stage identity mapping (RC-WS3A-1, gate WS3-B5)

- Authored join identity is recovered from the plan stage id by stripping the
  `stage_` prefix (`WS3B_PLAN_STAGE_PREFIX`): authored `Fan` → plan
  `stage_Fan` → `joins.Fan`.
- `test_stage_identity_authored_ref_maps_to_plan_id` — `stages.Fan.…` maps to
  plan id `stage_Fan`.
- `test_stage_identity_exact_plan_id_form_remains_authoritative` — the exact
  plan-id form remains accepted (no breaking change).
- `test_stage_identity_unmapped_authored_id_fails_loudly` — unmapped authored
  id fails explicitly (no silent fallback to arbitrary plan ids).
- `test_join_identity_plan_id_form_maps_to_authored_join` — plan-id join
  reference maps to the authored join key.
- Fixture-level evidence: fb fixtures lower to plan ids (`greetb__1`,
  `greetc__2`); consumer stages resolve authored `joins.Fan` references against
  records keyed by the authored identity. Residual authoring ergonomics of
  lowered stage ids remain recorded under RC-WS3A-1's open portion (D10).
