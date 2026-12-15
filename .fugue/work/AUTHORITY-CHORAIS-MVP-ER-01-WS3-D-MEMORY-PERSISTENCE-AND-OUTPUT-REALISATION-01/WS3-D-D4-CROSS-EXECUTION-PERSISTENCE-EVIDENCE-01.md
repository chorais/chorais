# WS3-D D4 — Cross-Execution Persistence Evidence (Gate WS3-D3)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D3: SATISFIED.** A value produced in one execution is demonstrably available
through authorised retrieval in a subsequent independent execution. Committed in
`350b75be` ("WS3-D D3: cross-execution memory persistence via opt-in SQLite backend with
fail-closed selection").

## 2. Persistence mechanism (no new backend authored)

- The **existing** `SQLiteMemoryBackend` (`chorais/memory/backends/sqlite_memory.py`,
  tables `memory_entries` + `memory_kv`) is wired as an **opt-in** durable backend.
- `InMemoryBackend` remains the **default** (commission §20; preserves existing
  execution behaviour): `test_default_path_remains_in_memory`.
- Selection is **fail-closed**: unknown backend name fails loudly
  (`test_unknown_backend_name_fails_loudly`); SQLite without a db path fails loudly
  (`test_sqlite_without_db_path_fails_loudly`); db path without backend fails loudly
  (`test_db_path_without_backend_fails_loudly`); db path with a non-SQLite backend fails
  loudly (`test_db_path_with_non_sqlite_backend_fails_loudly`);
  `test_run_chord_file_forwards_backend_kwargs` (wiring veracity).

## 3. Required demonstration (commission §7.1)

| Requirement | Evidence |
|---|---|
| Store a value produced through System Probe | slot-paired declared output lowers a governed `memory_write` binding; resolved (not literal) value persisted to the SQLite KV store (`ws3d_p1p2_probe.py` P1 probe; `test_fd_memory_references_and_filters_survive_lowering`; fd06 fixture) |
| Terminate the execution; start a separate execution | backend close/reopen cycle: `test_value_persists_across_backend_reopen` |
| Retrieve the stored value | `test_scalar_round_trip_value_mode_and_records`; `test_missing_read_maps_to_not_found` (absence preserved across reopen) |
| Verify value identity and provenance | `test_scalar_write_read_roundtrip_types` (type preserved), `test_mapping_value_structure_preserved` (structure preserved), records carry source attribution (`_memory_postflight_payload` sanitisation shared with `memory_read`) |
| Continuity across generations | `test_continuity_across_three_generations` (three sequential independent backend generations) |
| Durable storage / database file | `test_database_file_created_durable` |

A second stage within the same runtime process is **not** relied upon for persistence
claims: every cross-execution test exercises a backend reopen (MEM-03, MEM-12).

## 4. Persistence integrity (commission §7.2)

- Retrieval never mutates: `test_retrieval_without_write_leaves_no_mutation` (MEM-13).
- Scope isolation honoured: `test_scope_isolation_same_key`, `test_key_contains_search_sorted`.
- Absence semantics survive persistence: `test_missing_read_maps_to_not_found`,
  `test_backend_missing_read_raises_keyerror`, `test_empty_key_loud_failures`.
- Delete round-trip: `test_delete_roundtrip`.

## 5. Gate record

XM8 interim ledger gate record **WS3-D-G2** (ledger ~L530, 2026-12-14) records the D3
implementation baseline and drift reconciliation for this gate.
