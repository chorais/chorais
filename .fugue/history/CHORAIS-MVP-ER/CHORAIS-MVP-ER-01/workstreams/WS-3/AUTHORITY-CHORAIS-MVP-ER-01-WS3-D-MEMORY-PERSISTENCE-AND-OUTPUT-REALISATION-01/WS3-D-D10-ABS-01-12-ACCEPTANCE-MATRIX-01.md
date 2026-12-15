# WS3-D D10 — ABS-01..ABS-12 Acceptance Matrix (Gate ABS-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` — **25 passed /
2 subtests** (re-verified live 2026-12-15). Semantic contract: D5.

| ID | Scenario | Test(s) | Result | Key evidence |
|---|---|---|---|---|
| ABS-01 | `default` on missing value | `test_abs_01_default_on_missing_returns_fallback` | PASS | accepted fallback returned |
| ABS-02 | `default` on present value | `test_abs_02_default_on_present_retains_original` | PASS | original retained |
| ABS-03 | `default` on null | `test_abs_03_default_on_null_is_explicit` | PASS | explicit contract behaviour (no silent substitution) |
| ABS-04 | `default` on empty | `test_abs_04_default_on_empty_retains_empty` | PASS | explicit contract behaviour (retains empty) |
| ABS-05 | `default` on refused value | `test_abs_05_default_on_governance_refusal_preserves_refusal`; `test_abs_05_root_refusal_never_becomes_default` | PASS | refusal preserved; never converted to fallback (commission §8.4 safety rule) |
| ABS-06 | `exists` on present value | `test_abs_06_exists_on_present_true` | PASS | true |
| ABS-07 | `exists` on missing value | `test_abs_07_exists_on_missing_false` | PASS | false |
| ABS-08 | `exists` on refused value | `test_abs_08_exists_on_refused_preserves_refusal` | PASS | refusal preserved; no prohibited-existence disclosure |
| ABS-09 | Operational retrieval failure ≠ absence | `test_abs_09_unknown_scope_is_failure_not_absence`; `test_abs_09_backend_failure_is_failure_not_absence` | PASS | unknown scope / backend failure stay explicit failures |
| ABS-10 | Filter chain | `test_abs_10_chain_order_after_default` | PASS | declared order preserved after `default` |
| ABS-11 | Typed fallback | `test_abs_11_typed_numeric_fallback` | PASS | type contract honoured |
| ABS-12 | Replay | `test_abs_12_replay_identical_event_ids` | PASS | absence decision attributable; identical event ids |

Additional absence conformance (beyond the ABS matrix): whole-marker typed absence
carriage (`test_missing_whole_marker_typed_none_carriage`), embedded-marker loud failure
(`test_missing_embedded_marker_fails_loudly`), unsupported filter on missing fails
(`test_unsupported_filter_on_missing_fails`), `default` arity failures
(`test_default_arity_failures`), stored-null ≠ missing
(`test_stored_null_reads_as_null_not_missing`).

## RC-WS3C-1 closure posture

Per the acceptance disposition §3, RC-WS3C-1 may be **recommended for closure** only when
both filters execute through the canonical WS3-C chain, absence semantics are accepted,
invalid inputs fail explicitly, governance refusal remains distinct from absence,
fixtures and System Probe end-to-end tests pass, and provenance/replay evidence is
retained. All conditions above are evidenced; the closure recommendation is recorded in
D17/D18 for **Authority determination** — the Executor does not self-certify closure.
