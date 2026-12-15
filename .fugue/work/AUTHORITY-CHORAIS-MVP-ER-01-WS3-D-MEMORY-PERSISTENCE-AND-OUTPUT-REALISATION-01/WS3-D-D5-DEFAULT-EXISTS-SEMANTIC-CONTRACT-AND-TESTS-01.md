# WS3-D D5 — `default` / `exists` Semantic Contract and Tests (Gate WS3-D4)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

This deliverable realises **RC-WS3C-1** (routed to WS3-D by the acceptance disposition
AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01 §3).

## 1. Determination

**Gate WS3-D4: SATISFIED.** Both filters execute through the existing WS3-C transformation
chain with accepted absence semantics, governance and provenance.

## 2. Absence model (commission §8.1)

The resolver produces a typed absence outcome; the six conditions are **not conflated**:

| Condition | Meaning | Established by |
|---|---|---|
| Present | value exists and is accessible | normal resolution |
| Missing | no value exists at the requested reference | `test_missing_whole_marker_typed_none_carriage`, `test_stored_null_reads_as_null_not_missing` (null ≠ missing) |
| Null | value exists with explicit null value | `test_abs_03_default_on_null_is_explicit`, `test_stored_null_reads_as_null_not_missing` |
| Empty | value exists but is empty string/collection | `test_abs_04_default_on_empty_retains_empty` |
| Refused | governance prohibits access | `test_abs_05_default_on_governance_refusal_preserves_refusal` |
| Failed | retrieval/resolution failed operationally | `test_abs_09_unknown_scope_is_failure_not_absence`, `test_abs_09_backend_failure_is_failure_not_absence` |

Unknown scope and backend failure are **failures, not absence** (ABS-09): they never
reach `default` or `exists` as missing values.

## 3. `default` contract (commission §8.2)

Preferred rule adopted: **`default` applies to an eligible Missing value only.**

| Case | Behaviour | Test |
|---|---|---|
| Missing | accepted fallback returned | `test_abs_01_default_on_missing_returns_fallback` |
| Present | original value retained | `test_abs_02_default_on_present_retains_original` |
| Null | explicit contract behaviour (retains null; no silent substitution) | `test_abs_03_default_on_null_is_explicit` |
| Empty | explicit contract behaviour (retains empty; no substitution) | `test_abs_04_default_on_empty_retains_empty` |
| Refused | **refusal preserved — never becomes the fallback** | `test_abs_05_default_on_governance_refusal_preserves_refusal`, `test_abs_05_root_refusal_never_becomes_default` |
| Failed | failure preserved | ABS-09 pair above |

- **Arity/type validation:** `test_default_arity_failures` (invalid arguments fail explicitly, INT-10 class).
- **Typed fallback:** `test_abs_11_typed_numeric_fallback` (numeric fallback honours the type contract).
- **Chaining:** `test_abs_10_chain_order_after_default` (filters after `default` apply to the
  fallback value in authored order).

## 4. `exists` contract (commission §8.3)

| Case | Behaviour | Test |
|---|---|---|
| Present and authorised | `true` | `test_abs_06_exists_on_present_true` |
| Missing | `false` | `test_abs_07_exists_on_missing_false` |
| Refused | **refusal preserved** — the filter must not reveal prohibited information by indicating existence | `test_abs_08_exists_on_refused_preserves_refusal` |
| Operational failure | explicit failure (not `false`) | ABS-09 pair |

## 5. Mandatory safety rule (commission §8.4)

**A governance refusal SHALL NEVER become a successful default value** — enforced
structurally (refusal raises before any absence outcome is produced) and verified by
`test_abs_05_root_refusal_never_becomes_default` and, at composition-output level,
`test_governance_refusal_never_becomes_output`.

## 6. Provenance and replay

- `test_abs_12_replay_identical_event_ids` — absence decisions are attributable and
  replay-stable (identical event ids across repeat runs).
- Absence events carry the reference metadata; refusal events remain typed as refusals
  (never re-typed as absence) — see D15.

## 7. Executable evidence

`tests/unit/test_ws3d_memory_absence_realisation.py` — **25 passed / 2 subtests**
(re-verified live 2026-12-15). ABS-01..12 all covered; fixtures fd08 (`default` on
missing) and fd09 (`exists`) are parsed, lowered and round-tripped by the FD corpus
(FD-AC-01..09) and enforced at the runtime layer.
