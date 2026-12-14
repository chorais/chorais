# D9: Regression and Freeze-Digest Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Regression results

| Suite | Command | Result |
|---|---|---|
| C7A acceptance family | `.venv/bin/python -m pytest tests/unit/test_c7a_named_aggregate.py -q` | 15 passed |
| Targeted regression (C7A + aggregate-strategy + WS-4 probe + LST) | `.venv/bin/python -m pytest tests/unit/test_c7a_named_aggregate.py tests/unit/test_aggregate_strategy.py tests/unit/test_ws4_probe_conformance.py tests/unit/test_lst_level_s_timeout.py -q` | **123 passed, 2 subtests passed** (re-verified at D9 writing, 77.81 s) |
| Full unit suite | `.venv/bin/python -m pytest tests/unit -q` (captured post-implementation this session) | **10262 passed, 12 skipped** (327 s) |
| XM8 lockdown | `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q` (re-verified at D9 writing) | 6 failed, 3 passed, 397 subtests passed — full breakdown §3 |
| Fixture sanity | `chord-sanity-all` + `.venv/bin/python scripts/chord-sanity tests` | 105/105 both, repeat-stable (D8) |

All previously green suites remain green; the only new failures are lockdown
subtests, all pre-attributed (§3).

## 2. Digest ledger (SHA-256 prefixes)

Post-correction state of every affected/pinned surface:

| Surface | Opening digest | Post-correction digest | Attribution |
|---|---|---|---|
| `chorais/runtime/runtime_loop.py` | `45465b54c5c8…` | **`0b4dacd9c5df…`** | C-7a correction (authorised §3.2 surface); lands INSIDE the already-prepared RC-FCP-1A re-freeze population — no new population member |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7…` | `59cb23b7…` | UNCHANGED (pinned §3.3; `_decide_named` untouched) |
| `chorais/scena/ast.py` | `e18a93a4…` | `e18a93a4…` | UNCHANGED (L-ADMIT) |
| `chord/parser/ast.py` | `5dab9f08…` | `5dab9f08…` | UNCHANGED (RC-FCP-1A population) |
| `chord/parser/generated/ChordParser.py` | `9d5ba6c2…` | `9d5ba6c2…` | UNCHANGED (RC-FCP-1A population; no regeneration) |
| `chord/ir/builder.py` | `2bf83b42…` | `2bf83b42…` | UNCHANGED (RC-FCP-1A population) |
| `chord/ir/types.py` | `e6180c07…` | `e6180c07…` | UNCHANGED (RC-FCP-1A population) |
| XM8 lockdown manifest | `c29c6aeb…` | `c29c6aeb…` | UNCHANGED (§10: no manifest modification authorised) |
| `tests/golden/errors/ir_error.chord` | `89c15117…` | `89c15117…` | UNCHANGED (pre-existing D-REQ-1; untouched) |
| `tests/golden/errors/validation_error.chord` | `583ab009…` | `583ab009…` | UNCHANGED (pre-existing D-REQ-1; untouched) |

Only ONE pinned-surface digest changed in this commission —
`runtime_loop.py` — and it was already a member of the prepared re-freeze
population (D1 §3).

## 3. XM8 lockdown breakdown (6 subtest failures, all attributed)

Re-verified post-implementation:

| Locked path | Failure class | Attribution |
|---|---|---|
| `chorais/runtime/runtime_loop.py` | digest drift | RC-FCP-1A empty-scope refusal + **this commission's C-7a refusal** — within the prepared 4-surface re-freeze request |
| `chord/ir/builder.py` | digest drift | RC-FCP-1A (pre-existing at opening) |
| `chord/parser/ast.py` | digest drift | RC-FCP-1A (pre-existing at opening) |
| `chord/parser/generated/ChordParser.py` | digest drift | RC-FCP-1A (pre-existing at opening) |
| `tests/golden/errors/ir_error.chord` | digest drift | **D-REQ-1 pre-existing** (predates this commission; D1 §13.1 analogue) |
| `tests/golden/errors/validation_error.chord` | digest drift | **D-REQ-1 pre-existing** |

Same 6-member red set as at opening (D1 §3): the C-7a edit changed a digest
within an already-attributed population member; it introduced no new lockdown
failure.

## 4. Freeze posture

- The **RC-FCP-1A 4-surface re-freeze REQUEST** (parent commission D15)
  remains the operative request; D9 herein extends its evidence with the
  post-C-7a `runtime_loop.py` digest (`0b4dacd9c5df…`) replacing
  `45465b54c5c8…` in the request content. No new surface joins the population.
- **No XM8 manifest modification performed.** Re-freeze EXECUTION is a
  separate Authority act (§13.2 sequence step 8; §10).
- D-REQ-1 remains outside the re-freeze population and separately
  attributable.
- Post-re-freeze verification requirement (separate act): fully green
  lockdown across all 12 surfaces above.

## 5. Preservation assertions

- No fixture removed, weakened or reclassified (D8 §3).
- No excluded surface modified (D2 §5 digest table).
- No remote push; repository remains local-only (D11).
- Original fixture-corpus and parent-commission evidence unchanged.
