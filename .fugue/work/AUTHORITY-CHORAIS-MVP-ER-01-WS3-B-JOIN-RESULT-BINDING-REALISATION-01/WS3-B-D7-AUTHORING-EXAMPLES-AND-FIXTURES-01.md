# WS3-B D7 — Authoring Examples and Chord Fixtures

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Gate WS3-B3.

## Fixtures (`tests/fixtures/runtime/ws3b/`, additive)

| Fixture | Purpose | Author-facing behaviour |
|---|---|---|
| `fb01_any_winner_reference.chord` | ANY winner reference | `${joins.Fan.winner}` → winning participant identity (`delayed_echo#1`); internal key stays evidence-only |
| `fb02_quorum_selected_results.chord` | QUORUM(2) selected results | Both quorum members addressable via `${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text}` / `#2`; late participant A not referenced |
| `fb03_participant_qualified_reference.chord` | Participant-qualified value (ALL) | `${joins.Fan.participants.delayed_echo#2.delayed_echo#2.output_text}` → C's actual echoed value |
| `fb04_join_to_tool_handoff.chord` | Join-to-tool hand-off | ANY winner's actual result value handed to `greet` — never a marker or internal key |

All fixtures are positive, parser-valid, use currently accepted Chord syntax,
and follow the ws3a FA fixture shape (probe provider, delayed_echo/greet).

## Runtime-negative mapping (FA-AC-06 pattern)

Runtime-negative scenarios cannot be parser-negative (sanity is parse→IR
round-trip); they map to executable tests, asserted structurally by
`test_fb_ac_06_runtime_negatives_have_executable_tests` in
`tests/unit/test_ws3b_fixture_corpus_fb.py` (NB-01..NB-10 plus preserved
aggregate-body refusal coverage) and demonstrated at subprocess level by
`test_sp_b4`. A fixture-level executable negative (unknown participant through
the ratified traversal form, refusal before dependent execution) runs in
`test_fb_missing_participant_reference_fails_before_execution`.

## Authoring explanations (commission §9)

Each fixture's header comment explains the reference. Consolidated author view:

- **What the reference means.** `${joins.<join_id>…}` addresses the results of a
  completed parallel join stage; `${stages.<stage_id>…}` addresses a completed
  stage's output; `${inputs.<name>…}` addresses composition inputs.
- **Which participant produced it.** The participant identity is the block's
  target, indexed (`<target>#<index>`) when the target repeats in the block.
- **Why it is eligible.** Only participants that completed successfully under
  the join decision are addressable; failed, refused, abandoned and late
  participants stay evidence-only.
- **When it becomes available.** After the join stage completes; a consumer
  stage referencing the join before completion fails explicitly (NB-10).
- **How to inspect provenance.** `binding_resolved` trace events carry root,
  join id, participant, selection status and identity mappings (D8).

## Sanity corpus

`scripts/chord-sanity-all` → **118 passed, 0 failed** (accepted WS3-A baseline
114 + 4 new fixtures). Cross-checked with the canonical underlying invocation
`scripts/chord-sanity tests` (the acceptance disposition's `scripts/chord_sanity
tests` spelling does not exist in this repository; both hyphen forms agree at
118/118). No fixture silently skipped: `test_fb_ac_04` asserts the checker
discovers exactly the four fixtures, and `test_fb_ac_01_02_03_05` asserts the
exact file set.

The stage-output reference requirement of commission §10 is covered by the
existing WS3-A fixture `fa02_stage_output_reference.chord` (FA-02) and its
executable test; no duplicate fixture was created.
