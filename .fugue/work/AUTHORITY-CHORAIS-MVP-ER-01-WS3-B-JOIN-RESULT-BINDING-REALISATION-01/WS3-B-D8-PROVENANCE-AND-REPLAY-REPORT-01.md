# WS3-B D8 — Provenance and Replay Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Gate WS3-B4 / WS3-B5 / WS3-B7.

## Provenance recorded on join binding

`binding_resolved` trace events for `joins.` references carry additive metadata
(trace-kind vocabulary unchanged, per commission §5 permitted scope):

- `root` (`joins`), `join_id` (authored), `plan_stage_id`
- `strategy`, `selection_status` (`winner` / `eligible`)
- `participant` (author-facing bare identity) and identity-provenance mapping
  internal key → authored form
- stage-identity provenance for `stages.` references (authored id ↔ plan id)

Evidence tests:
`test_binding_resolved_event_carries_join_provenance`,
`test_binding_resolved_event_carries_stage_identity_provenance`,
subprocess-proven in SP-B1 (eligible) and SP-B5 (winner).

Refusals are equally attributable: `binding_refused` / error metadata carries
root, requested path, join id, participant, and consuming stage (SP-B4:
`participant=delayed_echo#0`, `join_id=Fan`).

## Replay

- `test_c8b_12_replay_reproducible` — re-executing with equivalent join
  evidence reproduces the identical eligible population and identity
  attribution.
- Eligibility is a pure function of recorded evidence (`merge_order`,
  `decision.winner`) — replay cannot introduce a different selected population.
- Join records are keyed by authored join identity, so equivalent executions
  produce equivalent author-facing reference resolutions.

## Replay of join-record storage

The record map under `__ws3b_join_results__` is additive per join id; a
re-executed join overwrites its own join id's record only (same identity ⇒ same
slot), never another join's population.
