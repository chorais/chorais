# WS6-D D2-L3 — Typed Expressions and Immutable Lexical Bindings: Implementation and Acceptance Report

- **Report ID**: WS6D-D2-COMM02-L3-TYPED-EXPRESSIONS-AND-IMMUTABLE-BINDINGS-REPORT-01
- **Phase/Milestone**: WS6-D / D2-L3
- **Controlling instruments**:
  - AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§8)
  - AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L3-TYPED-EXPRESSIONS-AND-IMMUTABLE-BINDINGS-ACCEPTANCE-MATRIX-01
  - L2 checkpoint disposition (D2-L2 conditionally accepted; D2-L3 authorised to commence)
- **Lineage**: HEAD `d584428cb9e6407ecb39b83922718b15ced69f6d` (L2 checkpoint commit) ← `6489fb99` (L1) ← `1919440b` (pre-D2 rollback anchor) ← `6217047b` (preservation baseline).
- **Status**: IMPLEMENTATION COMPLETE; **STOPPED AT THE L3/L4 BOUNDARY**. No commit, NO remote push. No D2-L4 work undertaken.

## 1. Implementation summary

D2-L3 implements the authorised typed scalar expression evaluator and immutable lexical `let` bindings (COMMISSION-02 §8, IMP-04/IMP-05/IMP-06/IMP-09):

1. **Typed scalar expression evaluation** (`chorais/runtime/expression_evaluator.py`, new): the five Chord scalar types (integer, number/float, string, boolean, null) are parsed, typed, preserved and evaluated through a closed operator vocabulary (comparison `== != < <= > >=`; Boolean `and or not`; parenthesised grouping). Dispatch is on Chord's typed-value model — **no implicit coercion**: `true == 1` is not numeric equivalence; `"0.8" == 0.8` is not numeric equality; `1e400` is rejected as non-finite; Boolean operators perform a deterministic fold with **no short-circuit** (every operand is evaluated, so a type-invalid right operand fails even when the left decides the fold) and reject non-Boolean operands with a typed error. General arithmetic remains excluded and unparsed.
2. **Immutable lexical `let`** (COMMISSION-02 §8.4): `let name = <operand>` lowers to `StageIR.binding_decls` in source order, is deep-copied into the effective stage in `(source_order, name)` order, is carried add-only into the runtime-consumed stage config, and is evaluated **before any invocation row**. Bindings are immutable within scope, reject duplicate declaration (same scope), invalid forward references and cycles; nested stage-kind scope shadowing is supported; lexical names and PPRST/Registry symbols remain separate namespaces. Resolution uses the **existing single WS-3 resolver chain** — no second resolver, no second scheduler, no mutable shared state.
3. **Stage-executor evidence propagation**: `binding_resolved`/`binding_refused` events (frozen event vocabulary) now also propagate on the stage **success** path (previously only the error path carried them) — required by F-L3-45..47 provenance/replay fixtures. Zero semantic change to dispatch ordering or governance admission.
4. **Static validation**: `_validate_stage_binding_decls` mirrors the builder's fail-closed static contract with machine-readable codes (`binding.decl_invalid`, `binding.name_empty`, `binding.prefix_reserved`, `binding.root_collision`, `binding.duplicate`, `binding.operand_invalid`, `binding.forward_reference`, `binding.lexical_index_segment`), including non-finite numeric-literal rejection.
5. **Fail-closed posture preserved**: if/else lowering remains gated ("not executable in D2-L3"); computed indexing is rejected on lexical paths (`binding.lexical_index_segment` validator / `binding.lexical_path_invalid` runtime) while WS-3 roots keep index segments; no `define`, `for each`, `on error`, arithmetic, mutable assignment or unbounded-loop grammar/semantics exist.

## 2. Changed-surface inventory (working tree vs HEAD `d584428c`)

| Surface | Change | Kind |
|---|---|---|
| `chorais/runtime/expression_evaluator.py` | NEW: typed evaluator + `evaluate_binding_declaration` | additive |
| `chorais/runtime/stage_executor.py` | binding-evidence events splice on success path; binding evaluation before invocation rows | additive (XM8 member, D2L3-4) |
| `chord/ir/builder.py` | let lowering (`_build_stage_binding_decls`) | additive (D2L3-1) |
| `chord/ir/types.py` | `StageIR.binding_decls`, `BindingDeclIR`; comment milestone update | additive (D2L3-2) |
| `chord/ir/validator.py` | `_validate_stage_binding_decls` | additive (D2L3-3) |
| `chord/ir/effective_builder.py` | effective-stage deep-copy carriage of `binding_decls` | additive (D2L3-6) |
| `chorais/scena/ast.py` | add-only runtime-consumed stage-config `binding_decls` carriage | additive (D2L3-5) |
| `chord/conformance/dispositions.py` | additive WS-1 register entry `stage_ir.binding_decls` (mirror of the `member_resolution_table` precedent) | additive |
| `tests/unit/test_ws6d_d2l3_expressions.py` | NEW: 70 tests = F-L3-01..48 + 22 support | test |
| `tests/unit/test_ws6d_d2l1_grammar.py` | additive L3-adjacent lowering assertions | test |
| `tests/unit/test_ws6c_m7_fix_native_format_correction.py` | exempt-surfaces baseline re-anchor with interim attribution comment | test |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | diagnostic fingerprint pins moved, attribution comment | test |
| `tests/ecos_hello/expected/lowered_scena.yaml`, `tests/ecos_hello/records/EH-05*`, `EH-06*` | regenerated pinned artifacts (additive `binding_decls` serialization) | fixture |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `effective_ir.fingerprint` moved (single line) | fixture (XM8 member, D2L3-7) |
| `.fugue/history/…/session-log.md`, `.fugue/state/…/active-tranche.md` | additive session entries | records |
| `tests/results/…/D2L3-full-run.txt`, this report, drift-ledger addendum | evidence | additive |
| `tmp_probe_l3.py`, `tmp_probe_l3b.py` | session probes | **DELETED** post-evidence |

## 3. Design decisions recorded this session

1. **ExecutableStage deep-freeze acceptance**: `ExecutableStage` deep-freezes payload lists to tuples; the evaluator's reference/operand `isinstance(..., list)` checks were corrected to `(list, tuple)` — the evaluator accepts both shapes rather than unfreezing payload data.
2. **Binding-events splice on success**: `StageExecutionResult.events` is prefixed with `[*binding_events, *result.events]` after the `_execute_stage` try/except so binding evidence precedes body events on BOTH success and error paths. Verified against the stage-executor suite (`test_stage_executor_x542a.py`, 113-targeted run green with L1/L2).
3. **Absent reference classification**: runtime absent/missing lexical references surface as `binding.reference.unresolved_path` (WS3-A treats inner-None as unresolved); `binding.reference.absent` is retained as an evaluator-level fail-closed policy evidenced via stub-resolver tests and is not reachable through authored markers.
4. **Fixture-source adaptations (per matrix §1 "exact reference syntax follows the accepted D2 grammar")**: matrix `nil` → Chord keyword `null`; matrix `;` statement separation → newline separation (no `;` in the accepted grammar); comparison fixtures authored as `let r = (<expr>)` so the lowered operand dict is directly assertable. All recorded in the test module docstring.
5. **`validate_scena` run-block requirement (pre-existing)**: `IRValidator.validate_scena` has always required a valid `run` chorus reference; F-L3-48's synthetic scena supplies `RunChorusIR(name="Suite", version="1.0")` explicitly (mirrors `test_ir_validator._minimal_scena`). This is a test-fixture accommodation of pre-existing validator behaviour, not a validator change.

## 4. Fixture evidence — F-L3-01..F-L3-48 (48/48 PASS)

All in `tests/unit/test_ws6d_d2l3_expressions.py` (70 collected: 48 fixture tests + 22 support tests; F-L3-10..15 covered by one parametrised test with 6 cases). Suite result: **70 passed**.

| Gate | Fixtures | Tests | Result |
|---|---|---|---|
| L3-AC01 (five scalar types) | F-L3-01..05 | `TestAC01ScalarRecognition` (+ oracle-category event test) | PASS |
| L3-AC02 (numeric preservation) | F-L3-06..09 | `TestAC02NumericPreservation` | PASS |
| L3-AC03 (comparisons + Boolean ops) | F-L3-10..15, 40..44 | `TestAC03Comparisons` (parametrised 6 cases + 5 Boolean tests + no-short-circuit test) | PASS |
| L3-AC04 (mixed int/float) | F-L3-16..19 | `TestAC04MixedNumeric` (+ determinism test) | PASS |
| L3-AC05 (Boolean/numeric separation) | F-L3-20..22 | `TestAC05BooleanNumericSeparation` (+ Python-`True == 1` non-leak test) | PASS |
| L3-AC06 (string/numeric separation) | F-L3-23..25 | `TestAC06StringNumericSeparation` (+ no-implicit-conversion test) | PASS |
| L3-AC07 (finite-number validation) | F-L3-26..28 | `TestAC07FiniteNumbers` (+ NaN rejection, finite-acceptance tests) | PASS |
| L3-AC08 (immutability) | F-L3-29..31 | `TestAC08Immutability` (reassignment parse-rejected; duplicate rejected; value carriage without mutation) | PASS |
| L3-AC09 (scope and shadowing) | F-L3-32..35 | `TestAC09ScopeShadowing` (scope-abstraction tests against the L3 evaluator/scope machinery, not L4 conditionals) | PASS |
| L3-AC10 (invalid references) | F-L3-36..39 | `TestAC10InvalidReferences` (forward ref, undeclared, cycle, uses-alias/lexical namespace separation) | PASS |
| L3-AC11 (provenance and replay) | F-L3-45..47 | `TestAC11ProvenanceReplay` (WS-3-sourced binding, replay with zero provider rediscovery, repeated deterministic evaluation; executor evidence events precede body events; duplicate/non-finite/unresolved fail closed with zero provider calls) | PASS |
| L3-AC12 (integration/regression) | F-L3-48 | `TestAC12Integration` (+ 9 validator-code tests + `WS3_BINDING_ROOT_NAMES == WS3A_BINDING_ROOTS` reconciliation + regression-target availability) | PASS |

Key negative-path evidence: `true == 1` → not numeric equivalence (typed policy, fixed in oracle); `"0.8" == 0.8` → not equal, never coerced; `"3" < 4` / `true > 0` / `1 and true` → `expression.*` typed errors; `1e400` / `-1e400` → parse-time `expression.literal_not_finite`; bound non-finite → explicit finite-number error; `x = 4` reassignment → `ChordParseError` (no assignment production exists); duplicate/forward/cycle/undeclared → machine-readable builder+validator codes with zero provider calls.

## 5. Regression results

| Suite | Result |
|---|---|
| D2-L3 fixtures (`test_ws6d_d2l3_expressions.py`) | 70/70 PASS |
| Targeted: L1 grammar + L2 uses + stage executor | 113 PASS |
| WS5a/WS5b/WS5c/WS6a/WS6b/WS6c/WS6-D1 (16 suites) | 384/385 after M7 re-anchor → green (23-file M7 suite included) |
| Conformance dispositions (`test_conformance_dispositions_ws1.py`) | 129 PASS |
| ecos_hello (incl. regenerated EH-06 pinned artifact) | 7/7 PASS |
| cli_diagnostics fastlane (re-anchored pins) | 5/5 PASS |
| XM7 golden fixtures (re-anchored fingerprint) | 15 PASS |
| **Full unit regression** (`D2L3-full-run.txt`) | **20,409 passed, 37 skipped, 12 failed** — ALL 12 are attributed XM8 lockdown subfailures; ZERO non-lockdown failures |

## 6. Drift reconciliation

Ledger addendum `WS6D-D2-COMM02-L3-XM8-DRIFT-LEDGER-01` (appended to `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md`): 12/12 lockdown subfailures attributed — 5 carried forward unchanged, 3 updated (D2L3-1/2/3 superseding D2L2/D2L1 digests), 1 superseded standing entry (D2L3-4 stage_executor.py, binding-events splice), 3 new members (D2L3-5 `chorais/scena/ast.py`, D2L3-6 `chord/ir/effective_builder.py`, D2L3-7 `tests/fixtures/mvp/golden_artifact_fingerprints.json`). XM8 manifest SHA-256 recomputed exact `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`; 399 members; locked; manifest UNTOUCHED.

The two diagnostic fingerprint movements and the golden fingerprint move were attributed by **digest inversion** (stripping ONLY the additive `binding_decls` field reproduces the previous pinned values exactly) — recorded in the test files and ledger. The M7 exempt-surfaces baseline was re-anchored with an interim attribution comment following the established L1 precedent. The WS-1 conformance gap (`stage_ir.binding_decls` lacking a disposition) was remediated by the additive register entry, mirroring the `stage_ir.member_resolution_table` precedent.

## 7. Completion criteria check (matrix §12)

- F-L3-01..F-L3-48: **48/48 PASS** (§4).
- L3-AC01..L3-AC12: **12/12 PASS** (§4).
- No implicit coercion, no mutable bindings, no lexical-scope leakage, no second resolver, no second scheduler: evidenced (§1, §4).
- All protected-surface drift attributed; XM8 unchanged (§6).
- Replay evidence complete (F-L3-45..47).
- **No D2-L4 implementation undertaken** — if/else remains fail-closed ("not executable in D2-L3").

## 8. Residual risks and Authority decisions required

1. **12 attributed XM8 lockdown subfailures** (was 9 at L2): re-freeze remains Authority-reserved (D7 reservation unchanged).
2. **Diagnostic fingerprint / golden fingerprint re-anchoring**: pins moved within authorised additive-carriage consequences; programme-close reconciliation per AD-10/E3 stands.
3. **`binding.reference.absent` reachability**: retained as evaluator-level fail-closed policy; reachable only via stub resolvers, not authored markers — recorded for Authority visibility.
4. **New file `chorais/runtime/expression_evaluator.py` is not XM8-locked**; if Authority wants it under manifest control, a re-freeze commission would be the vehicle.

**STOPPED AT THE L3/L4 BOUNDARY.** No commit, no push. Awaiting Authority L3 checkpoint disposition.
