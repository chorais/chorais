# WS3-D D2 — Memory Governance and Admission Report (Gate WS3-D1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D1: SATISFIED.** Memory access is operational through the existing governed
contracts. No competing admission mechanism was introduced; no memory architecture
was created.

## 2. Architecture consumed (not replaced)

Per the opening record (D1) §2.1 opening decision, WS3-D binds the `memory.` root to the
**canonical runtime memory stack** — the already-governed, already-live path:

| Component | Surface | Status |
|---|---|---|
| Adapter | `DefaultMemoryAdapter` over `InMemoryBackend` / opt-in `SQLiteMemoryBackend` | consumed unchanged |
| Governance | `chorais/runtime/memory_governance.py` (scope allowlist/denylist, sensitive-pattern checks, redaction, rate limits, retention) | consumed unchanged (XM8-pinned; digest preserved this commission) |
| Execution pathway | `_memory_operation` / `_invoke_memory_adapter` (`stage_executor.py`), incl. postflight sanitisation and memory-counter increments | consumed unchanged |
| Hub/provider estate (`chorais/memory/`) | untouched; remains authoritative for its own consumers | no bridge created |

## 3. Governance-before-consumption ordering

For every `memory.` reference consumption (WS3-D2) and every slot-paired memory write
(WS3-D5 lowering), the MVP-GOV1-01 ordering is preserved:

1. WS3-A root governance check on the `memory.` reference (unchanged locus).
2. Governance evaluation of the memory operation (read or write) through
   `memory_governance.py` — refusal **skips the adapter entirely**
   (`test_mem_06_refusal_skips_adapter`).
3. Only post-governance does resolution/retrieval proceed, feeding the unchanged
   WS3-C transformation chain.

Evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed / 2 subtests,
re-verified 2026-12-15): `test_mem_06_refusal_skips_adapter`,
`test_abs_05_default_on_governance_refusal_preserves_refusal`,
`test_abs_05_root_refusal_never_becomes_default`, `test_abs_08_exists_on_refused_preserves_refusal`,
`test_unknown_scope_adapter_refusal`, `test_supports_canonical_scopes_only`.

## 4. Admission semantics established

- **Scope admission:** only canonical scopes are accepted
  (`test_supports_canonical_scopes_only`); unknown scopes fail loudly at the adapter
  (`test_unknown_scope_adapter_refusal`) and are **never** treated as absence (ABS-09).
- **Scope-keyed normalisation (EBC-1A):** slot-declared memory scopes are normalised to
  the accepted slot shape in `chorais/scena/ast.py` (a root-cause fix for memory write
  governance, committed in `12e9ceee`); legacy metadata-embedded memory values
  (e.g. `{"session": "rw"}`) normalise to the same slot shape — accepted contract
  (`test_memory_scopes_normalised_through_full_pipeline`, `test_null_scope_falls_back_to_session`,
  `test_defaults_session_scope_writable`, `test_explicit_scope`, `test_writable_false`).
- **Write admission:** memory writes are synthesised **only** for slot-paired declared
  outputs; an output without a paired slot never persists
  (`test_output_without_slot_never_persists`, `test_memory_write_binding_lowered_for_slot_paired_output`).
- **Retrieval without write:** read-only retrieval leaves no mutation
  (`test_mem_13_retrieval_without_write_does_not_mutate`,
  `test_retrieval_without_write_leaves_no_mutation`).

## 5. Prohibited-value protection

- A governance refusal raises **before** any absence outcome is produced, so refusal can
  never be converted into a `default` fallback value (commission §8.4 safety rule —
  structurally enforced, verified by ABS-05 tests).
- Memory postflight sanitisation (shared with `memory_read`) prevents restricted values
  from reaching tool arguments or declared outputs (D15).
- Reserved runtime keys (`__ws3b_join_results__`, `__last_error__`, synthesized
  `_<name>_memory_write` keys) are excluded from output presentation
  (`test_fallback_excludes_synthesized_memory_write_keys`,
  `test_resolved_values_and_memory_write_exclusion`).

## 6. Unauthorised-surface confirmation

`chorais/runtime/memory_governance.py` and `chorais/runtime/memory_adapter.py` are XM8-pinned
surfaces: digests recorded in the interim ledger (G1/G2/G3 gate records) and confirmed
unchanged at the G3 close-out. No new memory namespace doctrine was introduced.
