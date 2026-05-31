# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-developer-ergonomics-test-plan-xm5.md.

# Developer Ergonomics Test Plan
Version: X.M.5
Status: Active Baseline

## Objective
Lock developer-facing readability, help text, and deterministic error formatting without changing language semantics.

## Coverage Matrix
1. Emitter cleanliness
- developer-mode outputs do not emit TODO scaffolding
- developer-mode outputs do not emit placeholder block comments
- canonical emitter output remains stable

2. CLI UX
- help text contains usage examples
- ingestion/runtime failures use a consistent stderr prefix
- exit codes remain stable

3. Stdlib ergonomics
- missing stdlib roots emit actionable warnings
- invalid stdlib paths emit deterministic warning wording
- clearer scena probe naming remains compatible

4. Error formatting
- ingestion errors retain canonical formatting
- CLI error summaries include the canonical error payload
- warnings and user-facing errors are deterministic across repeated runs

## Baseline Suites
- tests/unit/test_chord_emitter.py
- tests/unit/test_chorus_emitter.py
- tests/unit/test_scena_emitter.py
- tests/unit/test_cli_run_chord_x5410e.py
- tests/unit/test_stdlib_loader.py
- tests/chord/ergonomics/test_ergonomics_xm5.py

## Execution Guidance
- Iterative work: run the focused ergonomics slice while adjusting wording.
- Tranche close: rerun the full baseline suite list above.

## Publication Cross-Links
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`


---
Archival remainder: archive/fugue_docs/specs/chord/chord-developer-ergonomics-test-plan-xm5.md
