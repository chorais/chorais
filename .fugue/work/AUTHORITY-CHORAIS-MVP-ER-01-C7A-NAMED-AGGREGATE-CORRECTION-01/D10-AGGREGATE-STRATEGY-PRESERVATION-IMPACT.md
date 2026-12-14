# D10: Aggregate-Strategy Preservation Impact Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

Assessment of RC-FCP-1A realised behaviour (AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01)
against this commission's correction.

## 1. Behavioural impact: NONE on realised aggregate strategies

| Realised behaviour (RC-FCP-1A) | Verification under C-7a | Status |
|---|---|---|
| `> aggregate` default ALL (§2.2) | C7A-05 | PRESERVED |
| `strategy ALL` | C7A-06 | PRESERVED |
| `strategy first` | C7A-07 (winner attribution intact) | PRESERVED |
| `strategy any` | C7A-08 | PRESERVED |
| `strategy quorum_2` | C7A-09 (`join_strategy="quorum"`, `quorum_n=2`) | PRESERVED |
| Empty-scope refusal (`runtime.join.aggregate_without_participants`, §7.1) | C7A-02 reuses the same mechanism for named with an empty buffer | PRESERVED |
| `> wait A, B, C` NAMED semantics (D3 §4) | C7A-10 (`join_strategy="named"`, success, both named participants merged); wait branch structurally unreachable from the refusal (D1 §5.2, D2 §4) | PRESERVED |
| AG-01..18 strategy matrix | `tests/unit/test_aggregate_strategy.py` green in the targeted run (D9 §1) | GREEN |

The C-7a refusal is strictly additive: it fires on a strategy value
(`named` at the aggregate locus) that previously produced an incorrect
successful join. No previously-correct path can reach it.

## 2. Test-file impact: docstring truth-update only

`tests/unit/test_aggregate_strategy.py` received ONE change: the stale
docstring bullet in the coordinator-test header stating that the NAMED hole
was "deliberately NOT enshrined" was updated to record the C-7a correction.
No test body, assertion, expectation or pin was modified. All pins —
including the AB binding pins (AB-02, AB-09) that guard against
unauthorised binding-surface changes — remain byte-identical in behaviour
and green.

## 3. Diagnostic family: additive only

`runtime.join.aggregate_named_strategy_unsupported` joins the existing
`runtime.join.*` family without altering any existing code. Existing
diagnostics (`aggregate_without_participants`, `wait_without_participants`,
`ambiguous_join_composition`, `timeout_partial`, `timeout_freeze`,
quorum attainability, unknown/malformed strategy) are untouched; C7A-01
confirms the refusal produces the named-specific diagnostic alone (no
fallback diagnostics, no `AGG_EMPTY`).

## 4. Surfaces: none beyond the authorised one

Digest verification (D2 §5, D9 §2): coordinator, scena/ast.py, chord parser
AST, generated parser, IR builder, IR types, grammar/EBNF/generator and the
XM8 manifest are all unchanged. The single changed pinned surface —
`chorais/runtime/runtime_loop.py` — is the §3.2-authorised correction
surface and was already inside the RC-FCP-1A re-freeze population.

## 5. Conclusion

RC-FCP-1A's realised aggregate-strategy authorability is fully preserved;
its acceptance/preservation posture (Authority acceptance + XM8 re-freeze
request) is unchanged except that the re-freeze request's `runtime_loop.py`
digest is superseded by the post-C-7a value (D9 §4). The correction
strengthens the realised behaviour set: the one known silent-success hole
is closed with zero behavioural cost to accepted strategies.
