# D3 — L-2 Validation Boundary Disposition

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 · Work Unit B
**Outcome:** L-2 ACCEPTED AS AN INTENTIONAL VALIDATION BOUNDARY

## Accepted boundary

Parser validity, AST construction, IR/EffectiveIR validity, domain validation,
runtime materialisation and runtime execution are distinct layers. The sanity
command proves the first four (and is now marker-aware for parse / IR /
validation negatives per D4); it is not required to execute runtime-negative
scenarios.

## Validation-boundary matrix (owners verified by execution, 2026-12-14)

| Negative fixture family | Files | Expected failure layer | Responsible test suite (verified) | Enforcement status |
|---|---|---|---|---|
| Parser negatives (marked) | 7× `tests/golden/errors/*.chord` (`@expect_parse_error`) + `tests/fixtures/expansions/invalid/invalid_category.chord` | parse | `chord-sanity-all` marker enforcement + `tests/unit/test_chord_sanity_negative_conformance.py` (L3-01, L3-02, L3-12; 23 passed) | ENFORCED |
| IR/lowering negative | `tests/golden/errors/ir_error.chord` (re-authored, `@expect_ir_error`) | IR/lowering (`IRBuilder.build_file_ir` raises `ValueError: Duplicate scena stage name`) | sanity marker enforcement + conformance L3-03/L3-04 | ENFORCED (was the L-3 gap) |
| Domain-validation negative (golden) | `tests/golden/errors/validation_error.chord` (re-authored, `@expect_validation_error`) | domain validation (`IRValidator.validate_file` raises `ChorusAssemblyReferenceError`) | sanity marker enforcement + conformance L3-05/L3-06 | ENFORCED (was the L-3 gap) |
| Scena-invalid family | 12× `tests/fixtures/scena/invalid/*.chord` | domain validation (scena issue codes) | `tests/unit/test_scena_end_to_end_validator.py` (37 passed, 10 subtests) + `tests/unit/test_scena_validator.py` (6 passed, 18 subtests) | ENFORCED — verified by execution |
| Chorus-invalid family | `routing_cycle`, `assembly_reference`, `routing_unknown_alias` | domain validation | `tests/unit/test_chorus_validator.py` (5 passed) + `tests/unit/test_ir_validator.py` (130 passed, 12 subtests) | ENFORCED — verified by execution |
| Runtime strategy refusal | `fanout`, `race`, unknown strategies | runtime materialisation | `tests/unit/test_ws4_parallel_coordinator.py` (`parse_strategy` → `StrategyError`) + `tests/unit/test_ws4_stage_executor_parallel.py` (executor loud-failure; extended for fanout/race in D6) | ENFORCED |
| Expansions-invalid (unmarked) | `invalid_name`, `invalid_block`, `invalid_version` (.chord) | expansion schema validation (beyond parse/lower) | **No direct pytest consumer found** for these three fixtures | **GAP — recorded (L2-AC-04)** |
| Golden error outputs | `tests/golden/errors/ir_error.json`, `validation_error.json` | record-only golden outputs | **No consumer found** in `tests/` or `chord/`; both XM8-pinned; stale relative to the re-authored fixtures | **GAP — recorded; returned for Authority disposition (D11)** |

## Acceptance criteria

| ID | Result |
|---|---|
| L2-AC-01 | PASS — every existing semantic-negative family has an identified, executed owner (table above), except the two recorded gaps. |
| L2-AC-02 | PASS — enforcement claims verified by running the named suites (see `EVIDENCE-REGRESSION.txt`); all green. |
| L2-AC-03 | PASS — sanity reports structural conformance only; no runtime execution is claimed or performed by it. |
| L2-AC-04 | PASS — the two gaps (expansions-invalid semantic owner; stale golden `.json` outputs) are explicitly recorded above and routed in D11. |
| L2-AC-05 | PASS — no runtime implementation introduced. |

## Outcome

L-2 is accepted as an intentional boundary with an explicit, evidence-backed
matrix. Two uncovered negative behaviours are recorded as gaps, not silently
absorbed. This is an administrative disposition; it is not a claim that every
possible negative test exists.
