# D2: NAMED Aggregate Correction Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Correction summary

A 42-line additive block in `chorais/runtime/runtime_loop.py`
(`_flush_deferred_participants`, aggregate strategy-resolution `else:` branch,
immediately after `parse_strategy` success, before quorum attainability,
timeout resolution, participant fork/exec and `ParallelCoordinator.join()`):

```python
if strategy == "named":
    return (
        {},
        [canonical_error(
            origin="runtime",
            code="runtime.join.aggregate_named_strategy_unsupported",
            message=("stage '<id>' declares > aggregate strategy 'named', but "
                     "the aggregate language provides no authored required-"
                     "participant set; an aggregate join cannot execute under "
                     "NAMED semantics without one, so the composition is "
                     "refused before any participant executes (C-7a)"),
            metadata={"stage_id": …, "parallel_strategy": …,
                      "available_deferred_participants": …, "reason": …},
        )],
        base_evidence,
        True,
    )
```

Full diff preserved in the working tree; base for comparison is HEAD
`c6d2b17b` (digest `45465b54c5c8…` → corrected `0b4dacd9c5df…`).

## 2. Semantic contract realised

| Property | Realisation |
|---|---|
| REJECTED-LOUD (§2.2) | Non-empty-error return with `join_failed=True` → the aggregate stage receives a precomputed error `StageResult`; body never executes (D2 §3 of the WS-4 flush contract) |
| Before participant execution (§4) | Return precedes the participant fork/exec loop and `ParallelCoordinator.join()`; verified by executor call-order assertions (C7A-01) and empty `_sleep_starts` in the probe end-to-end run (C7A-03) |
| Before timeout resolution (§4, C7A-04) | Return precedes `resolve_join_deadlines`; named+timeout produces the same refusal with zero timeout diagnostics |
| No synthetic required set (§2.2) | The coordinator is never reached; nothing fabricates participant keys |
| No fallback to ALL (§4) | Refusal is terminal; no alternate strategy path exists in the branch |
| Attribution (§4) | Diagnostic names the stage, the authored strategy (verbatim raw value), the available deferred participants, and the reason; evidence carries `stage_id` + `deferred_participants` in `join_flush` metadata |
| Determinism (§4) | Pure config-driven branch on normalised strategy; repeated runs produce byte-identical error dicts and evidence (C7A-12) |

## 3. Locus determination (why runtime, not materialisation)

Recorded in D1 §5. `chorais/scena/ast.py` `from_effective_ir` carries the
accepted WS-4 **L-ADMIT** decision: the runtime is the single loud validator
for strategy values; duplicating validation at materialisation would create a
second diagnostic pathway. The authoritative "existing aggregate strategy
validation pathway" (§3.1) is therefore the runtime join path. A
materialisation-time refusal was considered and REJECTED on L-ADMIT grounds —
recorded, not implemented.

## 4. Wait-safety argument (§3.3)

The refusal sits in the aggregate `else:` branch only. The wait branch sets
`strategy = "named"` from `wait_for` WITHOUT calling `parse_strategy` and
already rejects any authored `parallel_strategy` beside it
(`scena.materialisation.ambiguous_join_composition`, present at both populated
and empty-scope loci). Structural unreachability is asserted by C7A-10
(`> wait` NAMED success preserved, named join strategy intact) and by the
full WS-4/LST suites remaining green (D9).

## 5. Excluded surfaces — verification

| Surface | Opening digest | Post-correction digest | Status |
|---|---|---|---|
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7…` | `59cb23b7…` | UNCHANGED (pinned; `_decide_named` untouched) |
| `chorais/scena/ast.py` | `e18a93a4…` | `e18a93a4…` | UNCHANGED (L-ADMIT) |
| `chord/parser/ast.py` | `5dab9f08…` | `5dab9f08…` | UNCHANGED (frozen) |
| `chord/parser/generated/ChordParser.py` | `9d5ba6c2…` | `9d5ba6c2…` | UNCHANGED (frozen; no regeneration) |
| `chord/ir/builder.py` | `2bf83b42…` | `2bf83b42…` | UNCHANGED (frozen) |
| `chord/ir/types.py` | `e6180c07…` | `e6180c07…` | UNCHANGED (frozen) |
| grammar / EBNF / generator | — | — | UNTOUCHED (D1 §4: `named` already parses by design) |
| XM8 manifest | `c29c6aeb…` | `c29c6aeb…` | UNCHANGED |

## 6. Diagnostic family

`runtime.join.aggregate_named_strategy_unsupported` joins the existing
`runtime.join.*` family
(`aggregate_without_participants`, `wait_without_participants`,
`deferral_crossed_termination`, `timeout_partial`, `timeout_freeze`, …).
Origin `runtime`; severity implicitly critical (non-empty errors +
`join_failed=True` → stage error → policy-termination checks apply).
