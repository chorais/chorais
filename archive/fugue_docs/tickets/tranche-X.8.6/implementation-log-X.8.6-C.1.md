# Implementation Log - Ticket X.8.6-C.1

Ticket: X.8.6-C.1 — Align DECOR Ordering With Implementation
Persona: Implementer
Phase: Correction Tranche — Material Defect Repair
Date: 2026-04-21
Status: Completed

## 1. Defect Summary

The Auditor identified a material inconsistency in evaluator category ordering across:
- `X.8.6.4-fill.md` (fill-phase ordering artefact)
- `chorais/execution/precedence_engine.py` (`_CATEGORY_RANK` map)

Both diverged from the authoritative ordering defined in the DECOR conceptual artefact:
`fugue_docs/decors/tranche-X.8.6/conceptual-artefacts/X.8.6.4-precedence-ordering-rules.md`

## 2. Authoritative DECOR Ordering (Section 4)

The canonical evaluator category ordering from `X.8.6.4-precedence-ordering-rules.md`:

| Rank | Category    |
|------|-------------|
| 0    | governance  |
| 1    | security    |
| 2    | precedence  |
| 3    | federation  |
| 4    | performance |
| 5    | diagnostic  |

Implementation-level categories not present in DECOR (placed at tail by convention):

| Rank | Category      |
|------|---------------|
| 6    | compatibility |
| 7    | replay_sealing|

## 3. Pre-Correction State

### precedence_engine.py `_CATEGORY_RANK` (pre-correction):
```python
_CATEGORY_RANK = {
    "security": 0,
    "federation": 1,
    "governance": 2,
    "compatibility": 3,
    "performance": 4,
    "diagnostic": 5,
    "precedence": 6,
    "replay_sealing": 7,
}
```

### X.8.6.4-fill.md Evaluator Category Priority (pre-correction):
1. Security
2. Federation
3. Governance
4. Compatibility
5. Performance
6. Diagnostic

## 4. Post-Correction State

### precedence_engine.py `_CATEGORY_RANK` (post-correction):
```python
_CATEGORY_RANK = {
    "governance": 0,
    "security": 1,
    "precedence": 2,
    "federation": 3,
    "performance": 4,
    "diagnostic": 5,
    "compatibility": 6,
    "replay_sealing": 7,
}
```

### X.8.6.4-fill.md Evaluator Category Priority (post-correction):
1. Governance
2. Security
3. Precedence
4. Federation
5. Performance
6. Diagnostic

## 5. Files Modified

| File | Change |
|------|--------|
| `chorais/execution/precedence_engine.py` | `_CATEGORY_RANK` updated to DECOR ordering |
| `fugue_docs/tickets/tranche-X.8.6/X.8.6.4-fill.md` | Evaluator category priority list corrected |

## 6. Test Impact Analysis

### Why no BLOCK-level tests are affected

The arbitration sort key is:
```
(boundary_rank, category_rank, severity_rank, source_rank, key_rank, compatibility_rank)
```

`boundary_rank` precedes `category_rank` in the vector. BLOCK/ERROR signals receive
`boundary_rank` values 0 (security hard deny) or 1 (federation hard deny). All non-BLOCK
signals receive `boundary_rank` 4 (unconstrained allow).

Category rank only resolves ties among candidates with equal `boundary_rank`. Therefore:
- All BLOCK/ERROR-level precedence assertions are unaffected by category rank changes.
- All assertions involving `test_security_hard_deny_outranks_federation_hard_deny` and
  `test_precedence_security_block_dominates_federation_block` pass unchanged.
- All INFO/PASS-level determinism tests check only stability, not specific winner identity.

### Tests reviewed and confirmed unaffected

| Test File | Tests | Impact |
|-----------|-------|--------|
| `tests/unit/test_precedence_engine_x865.py` | 10 | None |
| `tests/routing/test_precedence_x86.py` | 2 | None |
| `tests/runtime_metadata/test_metadata_x86.py` | 2 | None |
| `tests/runtime/test_regression_x86.py` | 1 | None |
| `tests/runtime_validation/test_golden_x86.py` | 1 | None |
| `tests/runtime_failure/test_dark_x86.py` | 1 | None |
| `tests/runtime_behaviour/test_behavioural_x86.py` | 2 | None |
| `tests/runtime_restart/test_restart_x86.py` | 1 | None |
| `tests/compatibility/test_compat_x86.py` | 2 | None |

No test logic modifications required.

## 7. Execution Evidence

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

22 passed in 0.26s
```

## 8. Constraints Verified

- DECOR conceptual artefact NOT modified.
- Evaluator categories NOT redefined.
- No new ordering rules introduced.
- No evaluator semantics changed.
- No ticket definitions modified.
- No reconciliation performed.
- No new tests generated.

## 9. Readiness

Correction X.8.6-C.1 is complete. All ordering sources are aligned. No behavioural drift
introduced. Conductor may proceed to Reconciliation Phase.
