# Implementation Log - Ticket X.8.6-C.4

Ticket: X.8.6-C.4 — Strengthen Determinism Test
Persona: Implementer
Phase: Correction Tranche — Correctable Defect Repair
Date: 2026-04-21
Status: Completed

## 1. Purpose

Repair a determinism-test weakness identified by the Auditor: a permissive assertion in
`tests/unit/test_precedence_engine_x865.py` accepted either dominant or escalate, which
weakened deterministic guarantees and could mask ordering drift.

## 2. Defect at Intake

The test `test_metadata_conflict_with_equal_source_escalates` contained permissive assertions:

- `result.terminal_state in {DOMINANT, ESCALATE}`
- `result.behavioural_matrix_input.mode in {"authoritative", "escalate"}`

This allowed ambiguous pass conditions and did not enforce a single deterministic outcome.

## 3. Deterministic Outcome Derivation

The scenario uses equal-severity INFO diagnostics for `governance` and `security`, with
metadata values that do not produce irreducible conflict (`operation: scena_execution` in both).

Given the corrected category ordering from X.8.6-C.1:

1. governance
2. security
3. precedence
4. federation
5. performance
6. diagnostic

and no unresolved metadata conflict in this case, the deterministic winner is `governance`.

## 4. Correction Applied

Updated only the determinism test in:
- `tests/unit/test_precedence_engine_x865.py`

### Replaced permissive assertions with strict assertions:

- `result.terminal_state == PrecedenceResultState.DOMINANT`
- `result.behavioural_matrix_input.mode == "authoritative"`
- `result.authoritative_outcome is not None`
- `result.authoritative_outcome.evaluator_name == "governance"`
- `result.escalation_metadata is None`

This enforces:
- single deterministic winner
- no fallback OR-condition
- no ambiguity/escalation acceptance for this resolved case

## 5. Files Modified

| File | Change |
|------|--------|
| `tests/unit/test_precedence_engine_x865.py` | Strengthened determinism test assertions (removed permissive OR-conditions) |
| `fugue_docs/tickets/tranche-X.8.6/implementation-log-X.8.6-C.4.md` | Added correction implementation log |

No implementation code changes were required.

## 6. Test Execution

Executed full X.8.6 domain suite:

```
/home/calum/dev/chorus/.venv/bin/python -m pytest \
  tests/unit/test_precedence_engine_x865.py \
  tests/routing/test_precedence_x86.py \
  tests/runtime_metadata/test_metadata_x86.py \
  tests/runtime/test_regression_x86.py \
  tests/runtime_validation/test_golden_x86.py \
  tests/runtime_failure/test_dark_x86.py \
  tests/runtime_behaviour/test_behavioural_x86.py \
  tests/runtime_restart/test_restart_x86.py \
  tests/compatibility/test_compat_x86.py -q
```

Result: **22 passed**

## 7. Constraints Verification

- DECOR not modified.
- No tests modified except the determinism test.
- No implementation code modified.
- No new tests generated.
- No reconciliation performed.

## 8. Readiness

X.8.6-C.4 is complete. Determinism is now strictly enforced for the corrected ordering
behaviour, with no permissive OR-condition remaining in the targeted test.
