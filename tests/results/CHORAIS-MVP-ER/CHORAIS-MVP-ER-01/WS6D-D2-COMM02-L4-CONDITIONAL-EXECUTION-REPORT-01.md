# WS6-D D2-L4 Evidence Report — Deterministic Conditional Execution (if / else)

- **Report ID**: WS6D-D2-COMM02-L4-CONDITIONAL-EXECUTION-REPORT-01
- **Programme**: Chorais MVP Execution Realisation
- **Tranche**: CHORAIS-MVP-ER-01
- **Workstream / Phase / Milestone**: WS-6 / WS6-D / D2-L4
- **Instrument**: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §§9–11
- **Executor**: Zed
- **Date**: 2026-12-18
- **Status**: COMPLETE — L4/L5 checkpoint return. No D2-L5 work undertaken.

## 1. Scope of Implementation

D2-L4 implements deterministic, typed `if` / `else` conditional execution on the existing sequential invocation-row execution model, per COMMISSION-02 §9:

- Executable `if` / `else` with exactly-one-branch semantics.
- Boolean-only conditional admissibility with typed, machine-readable rejection of every other scalar category (no implicit truthiness).
- Conditions: Boolean literal, Boolean lexical binding, Boolean WS-3 reference, typed comparison expression, compound Boolean expression, nested conditionals.
- Branch-local lexical scope (child of the stage scope, kind `branch`).
- Condition evidence events (`binding_resolved` / `binding_refused`) with provenance `conditional_condition`.
- Governance admission preserved for selected-branch tool rows.
- Deterministic branch journalling and replay.

The L3 evaluator contract is preserved: operand evaluation remains deterministic and non-short-circuiting; the Boolean-only condition gate is layered on top, not inside the frozen L3 fold.

## 2. Implementation Stages (Steps 1–11)

| Step | Surface | Change |
|---|---|---|
| 1–6 | `chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/validator.py`, `chord/ir/effective_builder.py`, `chorais/scena/ast.py` | `ConditionalIR` type; `if_statements` lowering via builder; validator consistency checks; effective-stage carriage; scena payload materialisation (`_conditional_statement_payload`, branch targets appended to `tool_ids`) |
| 7 | `chorais/runtime/stage_executor.py` | Tuple-return `_evaluate_stage_bindings` (all three return paths return `(error|None, scope)`); `_evaluate_stage_conditionals` (rows list carried whenever `if_statements` present, even empty); `_walk_conditional_statement` (Boolean-only gate `expression.condition_not_boolean`, condition evidence events, branch child scopes `scope.child(scope_id=f"{stage_id}:cond:{branch_path}", scope_kind="branch")`, tool-kind rows `(target, arguments, provider_id)`); `_scan_conditional_branch_invocation_kinds` (strict all-branch scan incl. nested, fail-closed on unknown statement types) |
| 8 | `chorais/runtime/runtime_classes.py` | `_freeze_value` deep-tuple freeze for frozen branch payloads (D2-L4 comment) |
| 9 | `tests/unit/test_ws6d_d2l1_grammar.py` | `test_if_else_fails_closed_at_lowering` → `test_if_else_carriages_at_l4` (asserts ConditionalIR carriage) with written supersession attribution; `test_successful_parse_is_not_execution_authorisation` now asserts the smoke fixture fails lowering on `match="versioned reference"` (its pre-existing unversioned policy ref `highest_compatible` was previously masked by the if/else gate) |
| 10 | `tests/unit/test_ws6d_d2l4_conditionals.py` (new) | 37 tests covering F-C01..F-C32 (+companions) and L4-AC01..AC14 |
| 11 | Regression remediation | Failure-corpus triage of 3 real full-run failures (see §6) |

## 3. F-C01..F-C32 Fixture Execution Matrix

Evidence: `tests/unit/test_ws6d_d2l4_conditionals.py` — 37/37 PASS. Provider-call evidence is recorded via exact invoked-tool-set assertions against the recording invoker (`_requested_tools`); "invoked" below is the asserted set.

### 3.1 Positive scalar-condition fixtures

| Fixture | Condition | Expected | Test | Actual (invoked tools) | PASS |
|---|---|---|---|---|---|
| F-C01 | `if true` | then branch | `test_f_c01_if_true_selects_then_branch` | `["greet"]`; condition event `binding_resolved`, type `boolean`, value `True`, `conditional=0`, `conditional_path="if[0]"` | PASS |
| F-C02 | `if false` | else branch; then branch zero calls | `test_f_c02_if_false_selects_else_branch` | `["bye"]` | PASS |
| F-C02c | `if false` with no else | zero rows (no synthetic fallback) | `test_f_c02_else_absent_executes_nothing` | `[]` | PASS |
| F-C03 | Boolean let binding `true` | then branch | `test_f_c03_boolean_let_binding_condition` | per-branch assertion | PASS |
| F-C03c | Boolean let binding `false` | else branch | `test_f_c03_false_binding_selects_else` | per-branch assertion | PASS |
| F-C04 | Boolean WS-3 reference | then branch | `test_f_c04_boolean_ws3_reference_condition` | per-branch assertion | PASS |
| F-C05 | collective outcome `decision.reached` true | then branch | `test_f_c05_collective_decision_reference_true` | per-branch assertion (adapted: bare dotted WS-3 ref, see §5) | PASS |
| F-C06 | collective outcome `decision.reached` false | else branch | `test_f_c06_collective_decision_reference_false` | per-branch assertion (adapted, see §5) | PASS |
| F-C07 | `0.8 >= 0.75` | then branch | `test_f_c07_numeric_comparison_condition` | then-branch tool | PASS |
| F-C07c | `0.8 < 0.75` | else branch | `test_f_c07_false_comparison_selects_else` | else-branch tool | PASS |
| F-C08 | `3 == 3.0` | then branch (int/float equivalence) | `test_f_c08_mixed_integer_float_equality_condition` | then-branch tool | PASS |
| F-C09 | compound `true and (0.8 >= 0.75)` | then branch | `test_f_c09_compound_boolean_condition` | then-branch tool | PASS |
| F-C09c | compound false side | else branch | `test_f_c09_compound_condition_false_side` | else-branch tool | PASS |
| F-C10 | nested conditional | nested branch | `test_f_c10_nested_conditional` | nested-branch tool | PASS |
| F-C10c | nested with outer false | outer else; nested not executed | `test_f_c10_nested_conditional_unselected_outer` | per-branch assertion | PASS |

### 3.2 Negative scalar-condition fixtures

| Fixture | Condition | Expected | Test | Actual | PASS |
|---|---|---|---|---|---|
| F-C11 | `if 1` | typed condition error | `test_f_c11_integer_one_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C12 | `if 0` | typed condition error (no zero-false) | `test_f_c12_integer_zero_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C13 | `if 0.8` | typed condition error | `test_f_c13_float_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C14 | `if 0.0` | typed condition error | `test_f_c14_float_zero_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C15 | `if -0.0` | typed condition error | `test_f_c15_negative_zero_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C16 | `if "true"` | typed condition error | `test_f_c16_string_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C17 | `if ""` | typed condition error (no empty-false) | `test_f_c17_empty_string_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C18 | `if nil` | typed condition error | `test_f_c18_null_condition_rejected` | `expression.condition_not_boolean` | PASS |
| F-C19 | missing reference | explicit reference error | `test_f_c19_missing_reference_condition_fails_explicitly` | `binding.reference.unresolved_path` | PASS |
| F-C20 | `"a" < 1` | explicit expression-type error | `test_f_c20_invalid_comparison_types_fail_explicitly` | typed comparison error (L3 oracle) | PASS |
| F-C21 | non-finite `1e400` | finite-number rejection | `test_f_c21_non_finite_condition_rejected` | rejected at parse (finite validation, L1 contract) | PASS |
| F-C22 | `true == 1` | no numeric equivalence | `test_f_c22_boolean_integer_equality_has_no_numeric_equivalence` | `expression.typed_comparison_invalid` (typed-error policy per frozen L3 oracle) | PASS |

### 3.3 Branch-isolation, governance and replay fixtures

| Fixture | Requirement | Test | Actual | PASS |
|---|---|---|---|---|
| F-C23 | unselected branch zero provider calls (even though its target is carried in `tool_ids`) | `test_f_c23_unselected_branch_makes_zero_provider_calls` | invoked `["bye"]` only; `greet` absent | PASS |
| F-C24 | unselected branch no side effects / zero rows | `test_f_c24_unselected_branch_produces_no_side_effects` | `invoker.requests == 0` | PASS |
| F-C25 | branch-local binding does not leak | `test_f_c25_branch_local_binding_does_not_leak` | sibling conditional reading branch binding → `binding.reference.unknown_root` (pinned in-test with comment) | PASS |
| F-C26 | nested shadowing preserves outer binding | `test_f_c26_nested_shadowing_preserves_outer_binding` | inner `y`=4; sibling `z`=3 from stage scope; nested paths `if[0].then.if[1]` vs sibling `if[1]` disambiguated by `conditional_path` | PASS |
| F-C27 | invalid condition prevents both branches | `test_f_c27_invalid_condition_prevents_both_branches` | stage fails before branch execution; zero invocations | PASS |
| F-C28 | governance refusal not bypassable by branching | `test_f_c28_governance_refusal_cannot_be_bypassed_by_branching` | governance refusal surfaces for selected-branch tool | PASS |
| F-C29 | branch selection journalled deterministically | `test_f_c29_branch_selection_journalled_deterministically` | typed condition evidence events | PASS |
| F-C30 | replay same branch, zero provider rediscovery | `test_f_c30_replay_selects_same_branch_with_zero_rediscovery` | same branch; zero rediscovery | PASS |
| F-C31 | valid collective non-convergence is ordinary data | `test_f_c31_valid_non_convergence_is_ordinary_conditional_data` | ordinary conditional logic | PASS |
| F-C32 | existing sequential invocation ordering preserved | `test_f_c32_sequential_invocation_ordering_preserved` | direct rows execute in authored order BEFORE branch rows | PASS |

**F-C01..F-C32: individually evidenced, 32/32 PASS** (+10 companion tests; 37 total in file).

## 4. L4-AC01..AC14 Acceptance Matrix

| Gate | Evidence | Result |
|---|---|---|
| L4-AC01 | F-C01, F-C02 | PASS |
| L4-AC02 | F-C03 (+companion) | PASS |
| L4-AC03 | F-C04..F-C06 | PASS |
| L4-AC04 | F-C01, F-C03, F-C04 (single-scalar conditions) | PASS |
| L4-AC05 | F-C11..F-C18 (all five scalar categories parsed and typed before rejection) | PASS |
| L4-AC06 | F-C11..F-C19 typed failures | PASS |
| L4-AC07 | F-C11..F-C18: `0`, `0.0`, `-0.0`, `""`, nil acquire no false semantics | PASS |
| L4-AC08 | F-C07, F-C07c, F-C08 | PASS |
| L4-AC09 | F-C09 (+companion) | PASS |
| L4-AC10 | F-C01..F-C05, F-C23, F-C24 | PASS |
| L4-AC11 | F-C25, F-C26 | PASS |
| L4-AC12 | F-C28; governance admission preserved | PASS |
| L4-AC13 | F-C29..F-C31 | PASS |
| L4-AC14 | F-C01..F-C32 + targeted regression (§7) | PASS |

**L4-AC01..AC14: 14/14 PASS.**

## 5. Design Decisions and Contracts

1. **Execution-order contract**: stage bindings → conditional pre-pass (`_evaluate_stage_conditionals`) → direct invocation rows → branch rows. Direct rows execute in authored order before branch rows (F-C32).
2. **Event-vocabulary reuse**: no new event kinds (`RUNTIME_TRACE_EVENT_KINDS` remains identical to the schema enum, `determinism_contract.py:389`). Condition evidence reuses `binding_resolved` / `binding_refused` with provenance `conditional_condition` and additive metadata: `conditional` (int index) and `conditional_path` (e.g. `if[0]`, `if[0].then.if[1]`).
3. **Nested index collision**: nested conditionals use branch-relative indices (`if[0].then.if[1]`) which can collide numerically with stage-level sibling indices (`if[1]`); disambiguation is by `conditional_path`. Documented, not changed without Authority.
4. **Fail-closed boundaries**: non-tool stage kinds and parallel stages with conditionals fail closed (`runtime.stage.conditional_rows_unsupported_stage_type`). The conditional pre-pass skips non-tool kinds — the EBC-1A scan owns that diagnostic. `_scan_conditional_branch_invocation_kinds` scans ALL branches strictly (including nested) and fails closed on unknown statement types.
5. **Synthetic-fallback suppression**: unselected-branch `tool_ids` are prevented from executing via the `conditional_rows_carried` carriage marker — the synthetic tool_ids fallback must not fire for conditional-carriage stages (F-C23 depends on this).
6. **Boolean-only gate**: `expression.condition_not_boolean` raised before any branch execution (F-C27: both branches prevented).
7. **`_type_category` collapses int → `"number"`** in condition_type metadata — consistent with the frozen L3 numeric model.
8. **Grammar adaptation for conditions**: `${...}` interpolation and `.0` index segments do not parse in condition position; bare dotted WS-3 refs (`stages.src.reached`) are the supported reference form. F-C05/F-C06/F-C19 are exercised in the adapted form; the matrix's literal `${decision.reached}` syntax remains a grammar-level follow-up (§8).
9. **Builder fail-closed on undeclared condition roots**: `decision` is not a WS-3 root (roots: error, inputs, joins, memory, stages); undeclared roots fail at lowering.

## 6. Regression Remediation (Failure-Corpus Approach)

Targeted suites were green before the full run; the first full run recorded **16 failed** (3 real + 13 XM8 subfailures). The 3 real failures were remediated in corpus groups with targeted re-runs only:

1. **EH-06 deterministic replay** — pinned `tests/ecos_hello/expected/lowered_scena.yaml` regenerated. Unified diff verified **purely additive** (one `if_statements: []` per stage, zero removals/modifications). Replay digest unmoved. Test PASS.
2. **CLI diagnostics snapshot** — ir pin `7e71aea0…` → `946b8a40…`; effective-ir pin `dda8e22a…` → `e397671b…`; scena pin **unchanged** (`d40faff6…`). Attribution proven by digest inversion: stripping ONLY `if_statements` from the pytest-context payloads reproduces both previous pins exactly. Module 5/5 PASS.
3. **XM7 golden fingerprints** — `effective_ir.fingerprint` `3d4c176b…` → `accc54eb…`; all other projection fingerprints unchanged. Digest inversion proof identical (strip only `if_statements` → previous pin reproduced exactly). Test PASS.

Post-remediation full regression (single run, log at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L4-full-run.txt`): **20,441 passed, 37 skipped, 13 failed — every failure an XM8 lockdown member subfailure. Zero non-lockdown failures.**

Collection-surface verification: 20,477 tests collected at the D2-L4 tree vs 20,439 at the L3 checkpoint commit (`820f2b5f`, temporary worktree) — +38 additive, zero removed. The +1 over the 37 new L4 tests is additive test-surface delta from the step-9 L1 grammar test rewrite. (Observed passed-count variance between full runs is pytest subtest-accounting; the collection counts are the authoritative surface comparison.)

## 7. Targeted Regression Results (final)

| Suite | Result |
|---|---|
| L1 grammar (`test_ws6d_d2l1_grammar.py`) | 49 PASS |
| L2 uses (`test_ws6d_d2l2_uses.py`) | PASS |
| L3 expressions (`test_ws6d_d2l3_expressions.py`) | PASS |
| L4 conditionals (`test_ws6d_d2l4_conditionals.py`) | 37 PASS |
| M7 native-format correction (re-anchored) | PASS |
| CLI diagnostics (re-anchored) | 5 PASS |
| ecos_hello consumer (EH-06 re-pinned) | PASS |
| XM7 golden fingerprints (re-anchored) | PASS |
| **Combined targeted run** | **254 passed, 12 subtests passed, 0 failed** |

Full regression: 20,441 passed / 37 skipped / 13 failed (all attributed XM8 subfailures — see drift ledger addendum WS6D-D2-COMM02-L4-XM8-DRIFT-LEDGER-01).

## 8. Changed-Surface Inventory

XM8 manifest members (drift ledger D2L4-1..D2L4-8): `chorais/runtime/runtime_classes.py` (new member), `chorais/runtime/stage_executor.py`, `chorais/scena/ast.py`, `chord/ir/builder.py`, `chord/ir/types.py`, `chord/ir/validator.py`, `chord/ir/effective_builder.py`, `tests/fixtures/mvp/golden_artifact_fingerprints.json` (7 superseded digests). Unchanged carried forward: `chord/parser/ast.py`, 3 generated parser files, `chord/emitter/common.py`.

Non-member changes: `tests/unit/test_ws6d_d2l4_conditionals.py` (new), `tests/unit/test_ws6d_d2l1_grammar.py`, `tests/unit/test_ws6c_m7_fix_native_format_correction.py` (M7 exempt-surfaces re-anchor `25e475ff…` → `2d4385db…` with written D2-L4 attribution; digest-inversion proof via `git diff 820f2b5f -- chorais/runtime/stage_executor.py` showing changes confined to additive conditional pre-pass code), `tests/ecos_hello/expected/lowered_scena.yaml`, `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py`, evidence artifacts.

**Not touched**: XM8 manifest (SHA-256 `88747390c108…922` recomputed exact; 399 members; locked), Registry stewardship, consensus engine, frozen error registry, standing pauses, L3 evaluator semantics.

## 9. Residual Risks and Required Authority Decisions

1. **Smoke fixture (diagnostic-only, Authority-reserved)**: `tests/fixtures/ws6d/d2l1_smoke.chord` carries an unversioned policy ref (`highest_compatible`, now surfacing in the rewritten L1 test) and a hyphenated provider key (`mock-llm` → `validate_scena` `scena.providers.invalid_key`). Not remediated — Authority-reserved.
2. **Condition-position grammar follow-ups**: `${...}` interpolation and `.0` literal index segments do not parse in condition position; F-C05/F-C06 are exercised via bare dotted WS-3 refs. Recommend recording as a D2-L5 or WS-LE grammar candidate.
3. **Nested conditional index collision** (`if[0].then.if[1]` vs `if[1]`): disambiguated by `conditional_path`; documented, unchanged.
4. **XM8 drift**: 13 attributed subfailures (1 new member `chorais/runtime/runtime_classes.py`, 7 superseded digests, 5 unchanged) — re-freeze remains D7 Authority-reserved.
5. **Open follow-ups carried from prior milestones**: docs-corpus update for new language/cluster changes (post-D2 deliverable); version-equivalence `1.0`/`1.0.0` was completed in L2; `stage Fan : tool` fixture prefix behaviour (`tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord:18-24`) assessed as per-row explicit authored kind overrides consistent with `_build_stage_invocations(default_kind=...)` — no grammar-level ambiguity found; recorded for the L4 checkpoint return.

## 10. Checkpoint Disposition

D2-L4 is complete: F-C01..F-C32 individually evidenced (32/32 PASS), L4-AC01..AC14 (14/14 PASS), targeted regression green, full regression clean of non-lockdown failures, drift ledger addendum recorded, XM8 manifest untouched.

**Zed STOPS at the D2-L4/D2-L5 boundary.** No D2-L5 implementation, no commit, no remote push, no D3 progression until explicit Authority acceptance.
