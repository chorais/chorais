# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-developer-ergonomics-drift-report-xm5.md.

# Developer Ergonomics Drift Report
Version: X.M.5
Status: Final

## Scope
Ergonomics review across:
- chord/emitter/common.py
- chord/cli.py
- chord/stdlib/loader.py
- chord/errors.py
- chord/bootstrap/run_chord.py
- Chord-facing docs and usage examples

## Confirmed UX Inconsistencies
1. Developer-mode emitter scaffolding
- Finding: developer-mode emissions inserted TODO comments and scaffold text in persona, cluster, chorus, scena, assembly, and expansion emitters.
- Impact: emitted developer output looked unfinished and polluted canonical examples.
- Status: removed.

2. CLI error surface was too raw
- Finding: CLI printed only the raw ingestion/runtime message on stderr.
- Impact: errors lacked a consistent CLI prefix and help text lacked examples.
- Status: improved with structured CLI prefix and example-driven help.

3. Stdlib loader phrasing was implementation-oriented
- Finding: loader warnings used generic malformed/placeholder phrasing.
- Impact: missing roots and invalid paths were harder to read and less actionable.
- Status: improved with stdlib-prefixed, action-oriented warning text.

4. Placeholder scena probe naming
- Finding: stdlib exposed a placeholder-named scena probe method.
- Impact: name suggested scaffolding rather than a stable compatibility probe.
- Status: improved by adding `scan_scena_root` and keeping the legacy alias for compatibility.

## Improvements Made
- Removed developer-mode TODO/scaffold emissions from the emitter.
- Added consistent CLI help text and usage examples.
- Added a stable CLI error prefix for ingestion/runtime failures.
- Reworded stdlib warnings to identify the loader action and failure class.
- Added a clearer stdlib scena probe name.
- Added an ergonomics test suite under `tests/chord/ergonomics/`.

## Remaining Gaps
- Legacy compatibility alias `StandardLibrary.scan_scena_placeholder` remains for backward compatibility.
- Broader stdlib warning-message normalization can continue in later tranches if additional surfaces are tightened.

## Approval Gate
- No syntax, IR, scena, governance, or metadata semantics were changed.
- No approval hold required.

## Publication Cross-Links
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`


---
Archival remainder: archive/fugue_docs/specs/chord/chord-developer-ergonomics-drift-report-xm5.md
