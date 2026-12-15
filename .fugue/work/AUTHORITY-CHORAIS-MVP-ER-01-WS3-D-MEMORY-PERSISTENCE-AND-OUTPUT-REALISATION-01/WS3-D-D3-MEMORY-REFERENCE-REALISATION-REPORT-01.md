# WS3-D D3 — `memory.` Reference Realisation Report (Gate WS3-D2)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D2: SATISFIED.** A Chord-authored `memory.` reference retrieves and consumes
the correct governed value through the accepted WS3-A resolver. No second reference
resolver exists.

## 2. Reference contract

- **Authoring form:** `memory.<scope>.<key>[.<field>...]` — scope, key, optional typed
  field path into the stored value.
- **Resolution locus:** `_ws3d_resolve_memory_reference` (`chorais/runtime/stage_executor.py:2751`),
  dispatched from the unchanged WS3-A resolver branch at `:2729`. The read executes
  through `_memory_operation` in **value mode** — the identical governance, adapter
  invocation, postflight sanitisation and memory-counter path as the live `memory_read`
  binding source.
- **Vocabulary gate lifted:** `memory.` removed from `WS3A_VOCABULARY_ONLY_ROOTS`
  (D1 §2.3); it was the only remaining vocabulary-only root (`error.` was already
  operational — D1 §6 correction 1).
- **Field path:** `test_field_path_hit_preserves_type` / `test_field_path_miss_fails`
  (typed hit preserves type; miss fails explicitly, never empty).
- **Short/ malformed references:** fail with the canonical `binding.reference.unresolved_path`
  diagnostic (`test_short_reference_unresolved_path`).
- **Stored null reads as null, not missing:** `test_stored_null_reads_as_null_not_missing`.

## 3. Absence as a typed outcome

Resolution produces a typed absence outcome (Present / Missing / Null / Empty / Refused /
Failed) instead of a silent `""` fallback (see D5 for the full semantic contract).
A whole-marker missing reference carries the typed absence into the WS3-C chain
(`test_missing_whole_marker_typed_none_carriage`); an embedded missing marker fails
loudly (`test_missing_embedded_marker_fails_loudly`).

## 4. WS3-A/B/C compatibility

- Root governance ordering unchanged: governance precedes resolution precedes
  transformation.
- The same resolved value feeds the unchanged WS3-C filter chain
  (`test_fd_memory_references_and_filters_survive_lowering`; fd07 fixture:
  `memory.session.note | upper`).
- Join-result and stage bindings are untouched (`WS3A_VOCABULARY_ONLY_ROOTS` now empty
  of `memory`; WS3-B population unchanged — full regression green, D16).

## 5. Evidence

`tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed / 2 subtests,
re-verified live 2026-12-15) covers the reference contract above; fixtures fd06–fd10
exercise the authored forms; run-level consumption through a real System Probe tool is
proven in `test_run_level_retrieval_transformed_into_tool` and
`test_run_level_missing_memory_key_fails_before_subprocess`
(`tests/unit/test_sqlite_scope_backend_d3.py`, 23 passed).
