# WS3-D D13 — Chord Fixture and Sanity Report (Gate WS3-D9)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D9: SATISFIED.** `scripts/chord-sanity-all` re-verified live 2026-12-15:
**138/138 files pass** (corpus grew 124 → 138 under WS3-D). All intended fixtures are
discovered (`test_fd_ac_04_sanity_checker_discovers_every_fixture`); no fixture is
silently omitted; no unexpected successes.

## 2. Fixture corpus (tests/fixtures/runtime/ws3d/)

| Fixture | Covers |
|---|---|
| fd01_scena_output_literal.chord | single literal declared output |
| fd02_scena_output_multiple.chord | multiple outputs, authored order |
| fd03_scena_output_structured.chord | structured output value |
| fd04_scena_output_join_selected.chord | join-selected output (eligible population) |
| fd05_scena_output_transformed.chord | WS3-C transformed output |
| fd06_memory_write_output_pairing.chord | slot-paired memory write + output (the only write-synthesising fixture) |
| fd07_memory_read_transformed.chord | `memory.session.note \| upper` read → transformation |
| fd08_memory_default_missing.chord | `default` on missing memory value |
| fd09_memory_exists_check.chord | `exists` check |
| fd10_missing_output_reference.chord | missing declared-output reference (negative) |
| fd11_negative_nested_marker_output.chord | nested marker in collection fails loud at lowering |
| fd12_negative_terminal_stage_collision.chord | terminal-stage id collision fails loud |
| fd13_negative_metadata_clobber.chord | metadata clobber fails loud |
| fd14_negative_cyclic_no_sink.chord | cyclic stage graph / no sink fails loud |

## 3. Corpus verification (FD-AC-01..09)

`tests/unit/test_ws3d_fixture_corpus_fd.py` — **7 passed / 21 subtests**
(re-verified live 2026-12-15):

- FD-AC-01/02/03/05: fixtures parse, lower, and preserve output names in authored order.
- FD-AC-04: the sanity checker discovers every fixture.
- FD-AC-06: runtime negatives have executable tests.
- FD-AC-07: System Probe evidence scripts remain linked; provider pin `probe@0.1.0` unchanged.
- FD-AC-08: lowering negatives (fd11–fd14) fail loud **at the `chord_to_scena`/bootstrap
  layer** — these are sanity-positive round-trips by design (sanity `@expect_ir_error`
  applies at the FileIR layer only), enforced by executable tests, not silent skips.
- FD-AC-09: **no unauthorised parser change** — owns the live parser pin
  (`dbaaa60f…` baseline move with Section 5 attribution recorded in the D5 commit).

fd07–fd09 declare no outputs; their scena `outputs` metadata is intentionally absent
(verified by the corpus test) — memory read fixtures must not imply output publication.

## 4. Existing corpus integrity

The pre-existing 124-fixture corpus remains green (contained in the 138 total). No
fixture was modified merely to pass; no unsupported syntax was introduced for readability.
