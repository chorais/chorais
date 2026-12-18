# WS6-D D2-L5 CHECKLIST-ALIGNMENT ADDENDUM 01

Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D, Milestone D2-L5
Executor: Zed
Date: 2026-12-18
Baseline: HEAD `cecf2896` (unchanged); XM8 SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, LOCKED, untouched.
Controlling instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L5-ORDINAL-INDEXING-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-01

Purpose: reconcile the completed L5 implementation (previously evidenced as
F-L5-01..F-L5-28 under the L4-era numbering) against CHECKLIST-01's mandatory
F-L5-01..F-L5-32 numbering, L5-IMP01..IMP20 checklist, L5-AC01..AC10 gate
mapping, L5-D01..D12 deliverable list, the `${...}` condition-position
assessment and the new-file inventory consideration.

Authority override honoured: because the full unit suite was already executed
for the first L5 pass (final §15 regression: 20,469 passed / 37 skipped / 13
known attributed XM8 lockdown subfailures — artifact `D2L5-full-run-final.txt`),
only targeted tests were run for this alignment. The override stands for this
commission ONLY; any subsequent full-suite findings are reserved for the L6
milestone sweep.

## 1. Change surface

Product source: ZERO modifications (verified — `git status` shows only the
rewritten test file, records and additive evidence).

Changed surfaces:

| Surface | Change | Classification |
|---|---|---|
| `tests/unit/test_ws6d_d2l5_indexing.py` | Rewritten to CHECKLIST-01 fixture numbering F-L5-01..32 (32 fixtures + 12 support tests; 44 tests, 10 subtests) | Targeted test alignment |
| `tests/results/.../AUTHORITY-...-ACCEPTANCE-CHECKLIST-01.md` | Checklist recorded verbatim | Additive evidence |
| `tests/results/.../WS6D-D2-COMM02-L5-CHECKLIST-ALIGNMENT-ADDENDUM-01.md` | This addendum | Additive evidence |
| Drift ledger | L5 alignment addendum appended (zero new drift entries) | Additive record |

## 2. Fixture renumbering reconciliation (CHECKLIST-01 §4–§8)

Each CHECKLIST-01 fixture maps to exactly one executable test in
`tests/unit/test_ws6d_d2l5_indexing.py`. Where the earlier suite already
evidenced the behaviour, the proven body was reused; genuinely missing
fixtures were newly implemented. Superseded IDs are listed for traceability.

| Checklist fixture | Test | Evidence source |
|---|---|---|
| F-L5-01 items[0] first element | `test_f_l5_01_first_element` | Reused (old F-L5-01) |
| F-L5-02 items[1] second element | `test_f_l5_02_second_element` | Reused (old F-L5-03) |
| F-L5-03 items[2] third element | `test_f_l5_03_third_element` | NEW |
| F-L5-04 items[0].value typed nested field | `test_f_l5_04_index_then_field_typed_nested_value` | NEW (extends old F-L5-05 lowering) |
| F-L5-05 items[0].nested.result nested mapping traversal | `test_f_l5_05_nested_mapping_traversal` | NEW |
| F-L5-06 items[0].children[1] nested sequence traversal | `test_f_l5_06_nested_sequence_traversal` | NEW |
| F-L5-07 items[0].value ≡ items.0.value | `test_f_l5_07_bracket_equivalent_to_dotted_index_zero` | Reused (old F-L5-06) |
| F-L5-08 items[1].value ≡ items.1.value | `test_f_l5_08_bracket_equivalent_to_dotted_index_one` | NEW |
| F-L5-09 nested bracket/dotted agreement | `test_f_l5_09_nested_bracket_and_dotted_agreement` | Reused (old F-L5-07) |
| F-L5-10 mapping containing key "0" | `test_f_l5_10_mapping_key_zero_resolves_by_key` | Reused (old F-L5-08) |
| F-L5-11 items[-1] parse/validation failure | `test_f_l5_11_negative_index_rejected_at_parse_both_positions` | Reused (old F-L5-10) |
| F-L5-12 items[1.5] parse/validation failure | `test_f_l5_12_fractional_index_rejected_at_parse_both_positions` | Reused (old F-L5-11) |
| F-L5-13 items[01] explicit invalid-index failure | `test_f_l5_13_leading_zero_index_parses_but_fails_closed_at_runtime` | Reused (old F-L5-13) |
| F-L5-14 items[] parse failure | `test_f_l5_14_empty_brackets_rejected_at_parse_both_positions` | NEW (grammar probe confirmed `ChordParseError`) |
| F-L5-15 items[abc] rejected computed index | `test_f_l5_15_computed_index_rejected_at_parse_both_positions` | NEW (grammar probe confirmed `ChordParseError`) |
| F-L5-16 items[999] out-of-range failure | `test_f_l5_16_out_of_range_binding_fails_closed_with_zero_calls` | Reused (old F-L5-15; index literal updated to 999) |
| F-L5-17 scalar[0] unsupported-container failure | `test_f_l5_17_index_into_scalar_fails_explicitly` | Reused (old F-L5-18) |
| F-L5-18 items[0].missing unresolved-field failure | `test_f_l5_18_missing_field_after_index_fails_explicitly` | NEW |
| F-L5-19 let first = items[0] | `test_f_l5_19_let_indexed_binding_typed_value` | NEW (extends old F-L5-01 evidence) |
| F-L5-20 let result = items[0].result | `test_f_l5_20_let_indexed_nested_binding` | NEW |
| F-L5-21 two indexed bindings, independent immutable values | `test_f_l5_21_two_indexed_bindings_independent_immutable` | NEW |
| F-L5-22 indexed binding in nested scope | `test_f_l5_22_indexed_binding_in_nested_scope` | Reused (old F-L5-23) |
| F-L5-23 if items[0].reached where true → then | `test_f_l5_23_boolean_indexed_reference_true_selects_then` | NEW |
| F-L5-24 if items[0].reached where false → else | `test_f_l5_24_boolean_indexed_reference_false_selects_else` | NEW |
| F-L5-25 if items[0].score >= 0.75 → correct branch | `test_f_l5_25_indexed_comparison_condition_selects_then` | Reused (old F-L5-20) |
| F-L5-26 if items[0].value numeric → typed condition error | `test_f_l5_26_numeric_indexed_reference_condition_fails_typed` | Reused/adapted (old F-L5-22; numeric operand) |
| F-L5-27 alias-indexed multiple-output reference | `test_f_l5_27_alias_indexed_multiple_output_reference` | Reused (old F-L5-28) |
| F-L5-28 repeated evaluation identical | `test_f_l5_28_repeated_evaluation_identical` | Reused (old F-L5-25) |
| F-L5-29 journal-backed indexed replay, zero rediscovery | `test_f_l5_29_journal_backed_replay_zero_rediscovery` | Reused (old F-L5-26) |
| F-L5-30 missing indexed replay value → explicit failure | `test_f_l5_30_missing_indexed_replay_value_fails_explicitly` | NEW |
| F-L5-31 let → indexed reference → conditional branch | `test_f_l5_31_end_to_end_let_indexed_condition_branch` | NEW |
| F-L5-32 legacy execution without brackets byte-compatible | `test_f_l5_32_legacy_execution_without_brackets_byte_compatible` | NEW |

Superseded-ID traceability (old → disposition):

- old F-L5-02 numeric types survive → support `test_support_indexed_numeric_types_survive`
- old F-L5-04 interleaved index/field traversal → support `test_support_interleaved_index_field_traversal`
- old F-L5-05 bracket lowering matches numeric carrier → support `test_support_bracket_lowering_matches_numeric_carrier`
- old F-L5-09 mapping without "0" key fails → support `test_support_mapping_without_index_key_fails_explicitly`
- old F-L5-12 bare `.0` not parseable in code position → support `test_support_bare_numeric_segment_not_parseable_in_code_position`
- old F-L5-14 leading-zero flagged on interpolation carrier → support `test_support_leading_zero_flagged_on_interpolation_carrier`
- old F-L5-16 out-of-range condition fails before branch → support `test_support_out_of_range_condition_fails_before_branch_execution`
- old F-L5-17 index into string fails → support `test_support_index_into_string_fails_explicitly`
- old F-L5-19 lexical deep-walk indexing statically rejected → support `test_support_lexical_deep_walk_indexing_statically_rejected`
- old F-L5-21 indexed comparison selects else → support `test_support_indexed_comparison_condition_selects_else`
- old F-L5-24 single-resolver reconstructed-marker evidence → support `test_support_single_resolver_reconstructed_marker_evidence`
- old F-L5-27 composite scena parse/build/validate → support `test_support_composite_scena_parse_build_validate`

No behaviour was removed; every previously passing assertion remains present.

## 3. Fixture execution result

```
pytest tests/unit/test_ws6d_d2l5_indexing.py -q
44 passed, 10 subtests passed in 0.26s
```

32/32 checklist fixtures PASS + 12/12 support tests PASS. One initial
failure (F-L5-31) was an assertion-ordering error in the new test itself
(the suite confirmed the accepted L4 execution order: direct rows before
selected branch rows); the assertion was corrected to match the recorded
contract — no product change.

## 4. L5-AC01..AC10 acceptance matrix (CHECKLIST-01 §9 mapping)

| Gate | Checklist fixtures | Result | Evidence |
|---|---|---|---|
| L5-AC01 | F-L5-01..03 | PASS | zero-based ordering, typed values, no off-by-one |
| L5-AC02 | F-L5-04..06 | PASS | index→field, index→field→field, index→field→index traversal; typed values preserved |
| L5-AC03 | F-L5-07..09 | PASS | bracket ≡ dotted marker dispatch equality (single resolver) |
| L5-AC04 | F-L5-10 | PASS | mapping key "0" resolves by key; no numeric-key reinterpretation |
| L5-AC05 | F-L5-11..15 | PASS | [-1], [1.5], [01], [], [abc] all fail deterministic/machine-readable |
| L5-AC06 | F-L5-16 | PASS | [999] out-of-range explicit, zero provider calls |
| L5-AC07 | F-L5-17..18 | PASS | scalar[0] and items[0].missing explicit unresolved-path failures |
| L5-AC08 | F-L5-19..26, F-L5-31 | PASS | let integration (19–22), conditional integration (23–26), end-to-end (31) |
| L5-AC09 | F-L5-27..30 | PASS | WS6-C alias identity, deterministic repetition, replay zero rediscovery, missing replay value explicit |
| L5-AC10 | F-L5-32 + targeted integration | PASS | legacy dotted execution unchanged; targeted population green (§6) |

L5-AC01..AC10: 10/10 PASS under the CHECKLIST-01 mapping.

## 5. L5-IMP01..IMP20 evidence matrix (CHECKLIST-01 §2)

| IMP | Requirement | Evidence |
|---|---|---|
| IMP01 | Parse literal bracket references | F-L5-01 lowering (`index` segment kind); L1 grammar `reference : mapKey referenceSuffix*` with `LBRACKET NUMBER_LITERAL RBRACKET` |
| IMP02 | Typed field/index segments | F-L5-01/04/05/06 `segment_kinds` assertions |
| IMP03 | Nested paths | F-L5-05/06, support interleaved traversal (`items[0].items[2].value`) |
| IMP04 | Normalise bracket indexing to WS-3 traversal contract | Support bracket-lowering≡numeric-carrier; F-L5-07/08/09 dispatch equality |
| IMP05 | Preserve dotted numeric-segment references | F-L5-27 (WS6-C M2 dotted form), F-L5-32 legacy execution |
| IMP06 | Reject negative/fractional/malformed/leading-zero indices | F-L5-11/12/14/15 (parse), F-L5-13 (runtime fail-closed) |
| IMP07 | Zero-based sequence resolution | F-L5-01/02/03 |
| IMP08 | Preserve selected value's Chord type | F-L5-04 (int preserved, no stringification), support numeric-types-survive |
| IMP09 | Reject out-of-range | F-L5-16 |
| IMP10 | Reject unsupported containers | F-L5-17, support string-container rejection |
| IMP11 | Preserve mapping-key semantics | F-L5-10, support mapping-without-key failure |
| IMP12 | Preserve explicit missing-field errors | F-L5-18 |
| IMP13 | Indexed references in immutable let | F-L5-19/20/21/22 |
| IMP14 | Indexed references in conditional expressions | F-L5-23/24/25/26, F-L5-31 |
| IMP15 | Preserve lexical-scope isolation | F-L5-22 (branch scope), support deep-walk static rejection |
| IMP16 | Preserve WS6-C alias-indexed addressing | F-L5-27, WS6C regression suites (§6) |
| IMP17 | Reuse existing WS-3 resolver exclusively | Support reconstructed-marker evidence (`origin: authored_marker`, single `binding_resolved` per reference); no second resolver introduced (zero product change) |
| IMP18 | Deterministic evaluation and journal-backed replay | F-L5-28/29/30 |
| IMP19 | Reconcile certified surfaces and XM8 drift | Drift ledger addendum; XM8 untouched (zero new entries) |
| IMP20 | Preserve legacy Chord execution compatibility | F-L5-32; targeted WS5/WS6/WS6C population green (§6) |

L5-IMP01..IMP20: 20/20 evidenced.

## 6. Targeted regression population (Authority override)

Per the override, no full-suite re-run was executed. Targeted population:

| Suite | Result |
|---|---|
| `test_ws6d_d2l1_grammar.py` + `d2l2_uses` + `d2l3_expressions` + `d2l4_conditionals` + `d2l5_indexing` + `test_ws6c_alias_binding` + `test_ws6c_r28_multiple_outputs` + `test_chord_sanity_negative_conformance` | 320 passed, 10 subtests |
| `test_ws6d_d1_institutional_identity` + `test_ws6c_emr_collective_replay` + `test_ws6c_governed_agreement` + `test_ws6c_member_resolution_table` + `test_ws6c_m7_fix_native_format_correction` | 138 passed |

Total: 458 passed, 0 failed. Mandatory result met: zero new non-lockdown
failures. The 13 attributed XM8 lockdown subfailures remain recorded from the
final §15 full run (`D2L5-full-run-final.txt`) and are not re-run here.

XM8 verification: manifest SHA-256 recomputed post-alignment —
`88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399
members, LOCKED, unchanged. Zero unexplained drift; no new drift entries.

## 7. `${...}` condition-position assessment (CHECKLIST-01 §6 / D-7)

Assessment conclusion (unchanged from the L4 disposition §6 conclusion,
re-confirmed against CHECKLIST-01):

- `${...}` interpolation is not authored in condition position under the
  accepted L1 grammar (recorded parse contract). Supporting it would require
  a new grammar production for condition-position interpolation markers —
  i.e. a broader grammar extension and a parser-regeneration cycle.
- The bare-reference condition form (`if stages.Src.items[0].reached { ... }`)
  is authorised, parses, and is fully evidenced by F-L5-23/24/26/31. Bracket
  indices in condition position work through the same reference production.
- Therefore: `${items[0].reached}` in condition position CANNOT be accepted
  without a broader grammar extension. Per CHECKLIST-01 D-7 it remains
  assessment-only and is NOT recommended for implementation in D2. The
  accepted bare-reference syntax is the condition-position contract.

Recommendation: record `${...}`-in-condition-position as a documented
language limitation (candidate for WS-LE documentation/compatibility
assessment), not as a defect.

## 8. New-file inventory consideration (CHECKLIST-01 §11)

Both surfaces named by the checklist exist and remain unpinned:

| File | Status | Recommendation |
|---|---|---|
| `chorais/runtime/expression_evaluator.py` | New L3 surface, currently non-XM8-locked (acknowledged at the L3 checkpoint) | PROPOSE for XM8 membership at the D7 re-freeze assessment |
| `chorais/runtime/uses_resolution.py` | New L2 surface, currently non-XM8-locked | PROPOSE for XM8 membership at the D7 re-freeze assessment |

No new XM8 membership is actioned by this addendum (CHECKLIST-01 §11
explicitly reserves this). Both files carry forward into the WS6-D D7
certified-surface and re-freeze proposal alongside the 13 attributed drift
entries.

## 9. L5-D01..D12 deliverable map

| Deliverable | Location |
|---|---|
| L5-D01 implementation and changed-surface report | `WS6D-D2-COMM02-L5-INDEXING-INTEGRATION-REPORT-01.md` + this addendum §1 |
| L5-D02 F-L5-01..32 fixture matrix | This addendum §2–§3 (test file is the executable register) |
| L5-D03 L5-AC01..AC10 acceptance matrix | This addendum §4 (supersedes the report's L4-era-numbering matrix) |
| L5-D04 typed reference-path and normalisation evidence | Report §lowering sections + support bracket-lowering test + F-L5-04..09 |
| L5-D05 lexical-binding and conditional integration | F-L5-19..26, F-L5-31 |
| L5-D06 WS-3 and WS6-C compatibility | F-L5-07/08/09/27, WS6C targeted suites, support reconstructed-marker test |
| L5-D07 replay and provenance evidence | F-L5-28/29/30, report replay sections |
| L5-D08 negative-path and error-classification evidence | F-L5-11..18, support negative tests |
| L5-D09 targeted and full-regression report | Report §regression + `D2L5-full-run-final.txt` + this addendum §6 |
| L5-D10 XM8 drift reconciliation and preservation inventory | Drift ledger (with L5 addendum) + this addendum §6/§8 + completion return D01 |
| L5-D11 COMM02-AC01..AC24 final reconciliation | `WS6D-D2-COMM02-COMPLETION-RETURN-D01-D18-01.md` (AC matrix unchanged by this alignment; AC15/AC20 evidence strengthened by §3/§6 here) |
| L5-D12 final D2 implementation recommendation | Completion return §recommendation; reaffirmed: D2 COMPLETE, recommend closure; D3 NOT commenced |

## 10. Disposition

D2-L5 is COMPLETE and ALIGNED to CHECKLIST-01:

- F-L5-01..F-L5-32: 32/32 PASS (individually evidenced, executable).
- L5-AC01..AC10: 10/10 PASS.
- L5-IMP01..IMP20: 20/20 evidenced.
- Targeted regression: 458 passed, zero new failures.
- XM8: unchanged, zero unexplained drift.
- `${...}` condition position: assessment complete — not implementable
  without broader grammar extension; not recommended.
- New-file inventory: both surfaces proposed for D7 re-freeze assessment.

The D2 completion package (completion return D01–D18, COMM02-AC01..AC24
24/24 PASS with the recorded 13-member XM8 exception) remains accurate and
is now reinforced by this alignment. D3 has NOT commenced. No commit, push,
manifest change or re-freeze has been performed.

STOP before D3.
