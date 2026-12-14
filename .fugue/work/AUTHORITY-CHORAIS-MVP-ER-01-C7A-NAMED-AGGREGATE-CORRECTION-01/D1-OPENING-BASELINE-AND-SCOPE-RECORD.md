# D1: C-7a Opening Baseline and Scope Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Repository baseline (opening state)

| Item | Value |
|---|---|
| Branch / HEAD | `main` @ `c6d2b17b` — "implement(RC-FCP-1A): aggregate strategy authoring (G4-first, scenaAggregateQualifier only) + empty-scope refusal; evidence D1–D16; FCQR Stream G split disposition recorded; XM8 re-freeze request prepared (NOT executed); no push" |
| Working tree | Clean except ONE pre-existing untracked file: `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md` (duplicate copy of that commission's D1). Left untouched per handoff/Authority preservation rules. |
| Local baseline commit | Not required: HEAD `c6d2b17b` is a clean, committed, recoverable baseline containing the previous commission's complete state. The correction is implemented as a new local commit on top; `c6d2b17b` is the immutable rollback reference. No empty or synthetic baseline commit was created (§4.2 analogue: record equivalent immutable reference instead). |
| Remote push | NONE. Repository remains local-only (8+ commits ahead of origin). |

## 2. Opening digests (SHA-256, first 8 hex recorded; full digests re-recordable from this tree)

| Surface | Digest (prefix) | Status at opening |
|---|---|---|
| `chorais/runtime/runtime_loop.py` | `45465b54` | Pinned; will change under this commission (authorised §3.2 surface) |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7` | Pinned; MUST NOT change (§3.3) |
| `chorais/scena/ast.py` | `e18a93a4` | Pinned; MUST NOT change (L-ADMIT) |
| `chord/parser/ast.py` | `5dab9f08` | Frozen (RC-FCP-1A population) |
| `chord/ir/builder.py` (builder) | `2bf83b42` | Frozen (RC-FCP-1A population) |
| `chord/ir/types.py` | `e6180c07` | Frozen (RC-FCP-1A population) |
| generated `ChordParser.py` | `9d5ba6c2` | Frozen (RC-FCP-1A population) |
| XM8 lockdown manifest | `c29c6aeb` | MUST NOT change (§10) |

## 3. Opening lockdown posture

XM8 lockdown is red at opening with 4 attributable files — the RC-FCP-1A
re-freeze REQUEST population prepared in D15 of
AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
(request only; NOT executed):

1. `chorais/runtime/runtime_loop.py` (RC-FCP-1A: empty-scope refusal)
2. `chorais/parser/chord/parser/ast.py` (RC-FCP-1A: aggregate qualifier strategy carriage)
3. `chorais/parser/chord/parser/build.py` (RC-FCP-1A)
4. generated `ChordParser.py` (RC-FCP-1A)

plus 2 pre-existing D-REQ-1 golden-fixture discrepancies
(`tests/golden/errors/ir_error.chord` `89c15117…`, `validation_error.chord`
`583ab009…`) — pre-existing, out of scope, untouched.

This commission's edit lands in `chorais/runtime/runtime_loop.py`, which is
ALREADY in the prepared re-freeze population; D9 herein extends that same
request population (no new population member is introduced).

## 4. Grammar neutrality determination

`strategy named` is already syntactically accepted on the aggregate qualifier:
`ScenaStrategyQualifier ::= "strategy" Identifier` (spec/chord.ebnf L473) and
the RC-FCP-1A-amended `scenaAggregateQualifier` reuses it verbatim. `named`
parses by design; **no grammar, EBNF, generator, parser-regeneration or AST
change is required or authorised**. The C-7a hole is purely a runtime
admission/semantic hole (§3.1 investigation below).

## 5. Correction locus determination (§3.1): runtime, NOT materialisation

`chorais/scena/ast.py` `from_effective_ir` (~L381–388) carries an accepted
WS-4 **L-ADMIT** decision: materialisation deliberately passes strategy values
through unvalidated — "the runtime remains the single loud validator for
strategy and timeout values; duplicating validation at materialisation would
create a second diagnostic pathway". Adding a materialisation-time refusal for
`named` on aggregate would contradict that accepted decision and create the
second pathway L-ADMIT forbids.

Therefore, per §3.1 ("the existing aggregate strategy validation pathway"), the
authoritative existing validation pathway for aggregate strategies is the
**runtime join path**: `chorais/runtime/runtime_loop.py`
`_flush_deferred_participants`. The correction is implemented there.

### 5.1 Exact insertion point

`_flush_deferred_participants`, the aggregate `else:` branch (strategy
resolution), immediately after `strategy, quorum_n = parse_strategy(strategy_raw)`
succeeds. `parse_strategy` accepts `named` (STRATEGY_VOCABULARY =
{all, first, any, named} in `parallel_coordinator.py` L72) and returns
`("named", None)`. The refusal fires after parse success and BEFORE:

- quorum attainability (irrelevant for named, ordering preserved),
- timeout resolution (`resolve_join_deadlines`) — no timeout bypass,
- participant fork/exec — no participant subprocess starts,
- `ParallelCoordinator.join()` — the coordinator's `_decide_named` empty-set
  silent-success path is never reached (coordinator untouched, pinned).

### 5.2 Why wait is unaffected (§3.3 / ST)

The wait path (`if wait_names:` branch) sets `strategy = "named"` internally
from `wait_for` **without** calling `parse_strategy`, and already rejects any
authored `parallel_strategy` beside `wait_for` with
`scena.materialisation.ambiguous_join_composition` (D3 §4 guard, present at
both the populated and empty-scope loci). The refusal inserted in the
aggregate `else:` branch is structurally unreachable from wait. Level-I
parallel does not route through `_flush_deferred_participants` (Level-S only).

## 6. Coordinator root-cause confirmation (read-only; NOT modified)

`chorais/runtime/parallel_coordinator.py` `_decide_named` (~L358):
`if not required: return JoinDecision(kind=_DECISION_COMPLETE, stage_status="success")`.
An aggregate materialised with `parallel_strategy="named"` produced
`required_set = frozenset()`, so any non-empty deferred buffer joined as a
silent success. Coordinator is pinned (§3.3); the refusal is placed upstream
in the runtime loop instead. Any change to `_decide_named` is a stop condition.

## 7. C7A-02 pre-verification

An aggregate reached with an EMPTY deferral buffer never enters
`_flush_deferred_participants`; it routes to `_refuse_empty_scope_aggregate`
(runtime_loop L425/L1224), which refuses with
`runtime.join.aggregate_without_participants`, names the authored strategy in
the message and metadata, and blocks the body. C7A-02 ("named, empty buffer →
explicit failure") is therefore satisfied by the existing RC-FCP-1 §7.1
mechanism with `authored_strategy: "named"` visible in evidence; verified by
test, not by inspection alone (D3).

## 8. Permitted surfaces for this commission

| Surface | Action |
|---|---|
| `chorais/runtime/runtime_loop.py` | Authorised narrow correction (§3.2) |
| `tests/unit/test_c7a_named_aggregate.py` | Additive acceptance tests (C7A-01..14) |
| `tests/unit/test_aggregate_strategy.py` | Docstring truth-update only (stale "hole not enshrined" note); no behavioural change |
| `tests/fixtures/concurrency/aggregate_strategy_named.chord` | Additive runtime-negative documentation fixture (mirrors aggregate_strategy_unknown.chord treatment; structurally valid, NOT a parser negative) |
| `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/` | Evidence records D1–D11 |
| FCQR Stream G record | Addendum-only disposition update |

Explicitly NOT touched: coordinator, scena/ast.py, grammar/EBNF/generator,
chord parser AST/builder, ir/types.py, System Probe, XM8 manifest, D-REQ-1
fixtures, the untracked duplicate file above.

## 9. Diagnostic convention

New canonical code follows the `runtime.join.*` family:

`runtime.join.aggregate_named_strategy_unsupported` (origin="runtime").

Message names the stage, the authored strategy, and the reason; metadata
carries `stage_id`, `parallel_strategy`, `available_deferred_participants`,
`reason`. No synthetic required set; no fallback to ALL; non-empty errors ⇒
`join_failed=True` ⇒ aggregate body never executes.

## 10. Regression baseline at opening

- Fixture corpus: 104 `.chord` files; `chord-sanity-all` and
  `.venv/bin/python scripts/chord-sanity tests` both green, repeat-stable
  (RC-FCP-1A D11 baseline).
- Aggregate-strategy unit family: `tests/unit/test_aggregate_strategy.py` green
  at HEAD `c6d2b17b`.
- WS-4 and full unit suites: green at HEAD `c6d2b17b` (post-commit state of
  the previous commission).
