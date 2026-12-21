# Chord Fixture Index

Human-readable companion to the canonical machine-readable fixture manifest:

```
tests/fixtures/chord-fixtures-manifest.json
```

Authoritative inventory under **AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01** (parent: WSLE-M5 Language-Feature Chord Fixture Corpus Addendum). Every in-scope `.chord` file under `tests/fixtures/` is inventoried exactly once — 196 files, 196 entries, no duplicates.

The JSON manifest is the discovery instrument; this index summarises it for humans. Field definitions (`id`, `path`, `title`, `description`, `category`, `features`, `origin`, `expected_outcome`, `expected_error`, `execution_surface`, `test_refs`, `documentation_refs`, `status`) are specified in the addendum and realised in the JSON.

## Preservation boundary (read first)

- The **XM8 lockdown manifest** (`tests/mvp/lockdown_manifest.json`, SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, LOCKED) and the golden-artifact fingerprint registry are **separate instruments**. This fixture manifest does not overlap, modify, or replace them, and no entry here conveys authority over a protected surface.
- Historical fixtures listed here are **not re-verified under LE-M5**; their classification is `historical` or `diagnostic` and their `expected_outcome` strings say so.
- No fixture is labelled production-conformant solely because it parses.

## Categories

| Category | Meaning |
|---|---|
| `golden` | Accepted behaviour demonstrated successfully (WS-LE LE-M5 corpus). |
| `dark` | Unsupported or prohibited behaviour rejected with an expected typed error/refusal. |
| `integration` | Multi-feature executable journeys (WS-LE LE-M5 corpus). |
| `historical` | Pre-existing fixtures preserved unchanged; behaviour not re-verified under LE-M5. |
| `diagnostic` | Pre-existing intentionally invalid / negative-path probes preserved unchanged. |

## Inventory summary

| Fixture root | Golden | Dark | Integration | Historical | Diagnostic | Total |
|---|---|---|---|---|---|---|
| `wsle/` (LE-M5 corpus) | 18 | 16 | 10 | 0 | 0 | 44 |
| `runtime/` | 0 | 0 | 0 | 27 | 9 | 36 |
| `persona/` | 0 | 0 | 0 | 21 | 8 | 29 |
| `scena/` | 0 | 0 | 0 | 10 | 11 | 21 |
| `concurrency/` | 0 | 0 | 0 | 14 | 5 | 19 |
| `expansions/` | 0 | 0 | 0 | 9 | 4 | 13 |
| `cluster/` | 0 | 0 | 0 | 8 | 4 | 12 |
| `chorus/` | 0 | 0 | 0 | 4 | 3 | 7 |
| `hitl_3/` | 0 | 0 | 0 | 5 | 0 | 5 |
| `minor/` | 0 | 0 | 0 | 3 | 0 | 3 |
| `ws6d/` | 0 | 0 | 0 | 3 | 0 | 3 |
| `breakthrough/` | 0 | 0 | 0 | 1 | 1 | 2 |
| `major/` | 0 | 0 | 0 | 1 | 0 | 1 |
| `mvp/` | 0 | 0 | 0 | 0 | 1 | 1 |
| **Total** | **18** | **16** | **10** | **106** | **46** | **196** |

## WS-LE language-feature corpus (LE-M5)

Location: `tests/fixtures/wsle/language_features/` with subdirectories `golden/`, `dark/`, `integration/`, a per-fixture `manifest.json`, and a `README.md` with execution instructions.

Runner: `tests/unit/test_wsle_m5_language_feature_corpus.py` (44 tests). Every corpus `test_ref` points into that runner.

### Golden (accepted behaviour) — LE-M5-CF-G01..G18

| ID | File | Capability demonstrated | Docs mapping |
|---|---|---|---|
| G01 | `g01_basic_execution.chord` | Basic authored Chord execution | DOC-EX-063 |
| G02 | `g02_typed_scalar_expressions.chord` | Typed scalar expressions (immutable `let`) | DOC-EX-064 |
| G03 | `g03_immutable_lexical_let_chain.chord` | Immutable lexical `let` chain | — |
| G04 | `g04_boolean_condition.chord` | Boolean condition evaluation | DOC-EX-065 |
| G05 | `g05_if_else_branching.chord` | `if` / `else` branching | DOC-EX-065 |
| G06 | `g06_numeric_comparison.chord` | Numeric and Boolean comparisons | — |
| G07 | `g07_literal_ordinal_indexing.chord` | Literal ordinal indexing | DOC-EX-066 |
| G08 | `g08_computed_indexing.chord` | Computed indexing (LE-M1) | DOC-EX-067 |
| G09 | `g09_nested_reference_indexing.chord` | Nested reference indexing | — |
| G10 | `g10_immutable_define_publication.chord` | Immutable `define` publication (LE-M2) | DOC-WT-014 |
| G11 | `g11_downstream_define_consumption.chord` | Downstream `define` consumption | DOC-WT-014 |
| G12 | `g12_bounded_foreach.chord` | Bounded `for each` (LE-M3) | DOC-WT-015 |
| G13 | `g13_current_item_references.chord` | Immutable current-item references | DOC-WT-015 |
| G14 | `g14_nested_bounded_iteration.chord` | Nested bounded iteration | DOC-TUT-014 |
| G15 | `g15_persona_scoped_with.chord` | Persona-scoped `with` (LE-M3) | DOC-WT-016 |
| G16 | `g16_with_all_fanout.chord` | `with all` fan-out | DOC-WT-016 |
| G17 | `g17_error_stage_handled_terminated.chord` | Authored `stage ...: error` (LE-M4) | DOC-WT-017 |
| G18 | `g18_on_error_transition.chord` | Existing `on_error` transition (LE-M4) | DOC-WT-017 |

### Dark (expected typed rejection) — LE-M5-CF-D01..D16

| ID | File | Rejection demonstrated | Expected error (abridged) |
|---|---|---|---|
| D01 | `d01_duplicate_let.chord` | Duplicate `let` binding | `ChordIRError` at lowering |
| D02 | `d02_non_boolean_condition.chord` | Non-Boolean condition | `expression.condition_not_boolean` |
| D03 | `d03_invalid_numeric_comparison.chord` | Invalid numeric comparison | `expression.typed_comparison_invalid` |
| D04 | `d04_negative_index.chord` | Negative computed index | `binding.index.negative_rejected` |
| D05 | `d05_non_integer_index.chord` | Non-integer literal index | `chord.parse_error` (malformed literal index) |
| D06 | `d06_out_of_range_index.chord` | Out-of-range index | `binding.reference.unresolved_path` |
| D07 | `d07_duplicate_define_cross_stage.chord` | Duplicate `define` publication | `definition.duplicate_publication` |
| D08 | `d08_forward_publication_reference.chord` | Forward publication reference | `binding.reference.unresolved_path` |
| D09 | `d09_non_iterable_collection.chord` | Non-iterable `for each` | `foreach.collection_not_iterable` |
| D10 | `d10_iteration_ceiling.chord` | Iteration ceiling exceeded | `foreach.ceiling_exceeded` |
| D11 | `d11_unknown_persona.chord` | Unknown persona target | `with.target.unknown` (lowering) |
| D12 | `d12_with_unsupported_stage_kind.chord` | Unsupported `with` stage kind | `scena.materialisation.unsupported_with_blocks` (lowering) |
| D13 | `d13_error_stage_body_foreach.chord` | `for each` inside ERROR-stage body | `scena.stage.error_stage_body_disallowed` (lowering) |
| D14 | `d14_unsupported_recovery_strategy.chord` | Unsupported recovery strategy (dual form) | Form 1: `chord.parse_error`; Form 2 (runner-executed runtime half): `runtime.stage.recovery_strategy_unsupported` |
| D15 | `d15_governance_refusal.chord` | Governance refusal cannot be intercepted | `runtime.policy.tool_disallowed`; run status `error`, reason `policy_violation`, governance disposition `refused` |
| D16 | `d16_try_catch_finally.chord` | `try`/`catch`/`finally` remains rejected | `chord.parse_error` (mismatched input near the `try` block) |

Exact canonical error codes and phase expectations for each dark fixture are recorded in `tests/fixtures/wsle/language_features/manifest.json` (`expected_error`) and asserted in the corpus runner. `expected_error` is populated for dark entries only.

### Integration (multi-feature journeys) — LE-M5-CF-I01..I10

| ID | File | Journey demonstrated | Docs mapping |
|---|---|---|---|
| I01 | `i01_stage_output_reference.chord` | Stage output → WS-3 reference → typed result | — |
| I02 | `i02_conditional_tool_invocation.chord` | Typed expression → conditional → tool invocation | — |
| I03 | `i03_computed_index_define_downstream.chord` | Computed index → `define` → downstream binding | DOC-EX-068 |
| I04 | `i04_collection_foreach_typed.chord` | Returned collection → `for each` → typed results | DOC-WT-018 |
| I05 | `i05_nested_iteration_current_item.chord` | Nested iteration → current-item references | DOC-WT-019 |
| I06 | `i06_persona_roster_with.chord` | Persona roster → `with` → deterministic outputs | DOC-EX-069 |
| I07 | `i07_error_handling_journey.chord` | Tool failure → `on_error` → authored ERROR stage | DOC-TUT-013 |
| I08 | `i08_failed_but_complete.chord` | Failed-but-complete execution (status `error`, reason `unhandled_error`, journalled `error_raised` + `termination`) | — |
| I09 | `i09_journal_replay.chord` | Journalled execution → recorded replay (zero reinvocation) | — |
| I10 | `i10_multi_feature_journey.chord` | Combined `let`, `if/else`, computed indexing, `define`, bounded `for each` | DOC-EX-070 |

### Corpus documentation status

All corpus fixtures carry documentation-matrix mappings where assigned (see tables above). Every mapped requirement remains **EVIDENCE-PENDING**; fixture completion does not complete documentation requirements. Documentation generation remains separately governed under the accepted P1/P2/P3 backlog.

## Historical and diagnostic fixtures

Entries under `runtime/`, `persona/`, `scena/`, `concurrency/`, `expansions/`, `cluster/`, `chorus/`, `hitl_3/`, `minor/`, `ws6d/`, `breakthrough/`, `major/`, and `mvp/` predate WS-LE. They are inventoried with:

- stable IDs of the form `CF-<path-derived-id>`,
- descriptions derived from directory conventions and file headers where available (empty header comments are noted honestly),
- `expected_outcome` = `historical golden (not re-verified under LE-M5)` or the diagnostic equivalent,
- `test_refs` recorded only where a repository reference was actually found by grep of the fixture path/stem within `tests/unit` (excluding results directories); 36 entries have **empty `test_refs`**, meaning **unverified mappings**, not absence of tests.

Historical and diagnostic fixtures remain unchanged; their behaviour is owned by their originating workstreams.

## Verification policy

As recorded in the JSON manifest: `test_refs` are recorded only where a repository reference was actually found by grep; entries with empty `test_refs` are unverified mappings and say so via status `historical` or `diagnostic`. No fixture is labelled production-conformant solely because it parses.

## Maintenance

This manifest and index are additive instruments. Extend rather than fork: new fixtures should be appended to `chord-fixtures-manifest.json` (and summarised here) rather than catalogued in competing inventories. XM8-protected surfaces and the lockdown manifest are governed separately and are never touched through fixture-catalogue authority.
