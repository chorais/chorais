# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-full-system-mvp-validation-report-xm7.md.

# Full-System MVP Validation Report
Version: X.M.7
Status: Final

## Scope
Validation-only tranche covering end-to-end MVP behavior across frozen syntax/semantics, diagnostics, fenced runtime surfaces, CLI, stdlib, replay, conformance, and documentation examples.

## Validation Categories
- Unified end-to-end pipeline harness
- Golden end-to-end pipelines
- Dark end-to-end pipelines
- Determinism validation
- Runtime surface validation
- CLI and ergonomics validation
- Documentation example validation
- Conformance and replay output validation

## Test Assets Delivered

### New Suites
- `tests/mvp/test_xm7_full_system_validation.py`
- `tests/mvp/test_xm7_documentation_examples.py`

### New Fixtures
- `tests/fixtures/mvp/golden_artifact_fingerprints.json`
- `tests/fixtures/mvp/dark/governance_metadata_error.chord`

## Golden Coverage (X.M.7)
Golden pipeline checks validated in the new suite include:
- valid Chord -> canonical scena -> runtime context -> executable plan -> runtime result
- governance scenario (`tests/golden/governance/input.chord`)
- multi-stage scenario (`tests/golden/multi_stage/input.chord`)
- expansion-stage scenario (`tests/golden/expansions/input.chord`)
- deterministic artifact fingerprints for:
  - canonical scena
  - effective IR
  - runtime context
  - executable plan
  - runtime result
  - X.8 conformance report
  - X.9 replay payload
  - X.9 conformance report

## Dark Coverage (X.M.7)
Dark pipeline checks validated in the new suite include:
- syntax parse error (`tests/golden/errors/parse_error.chord`)
- IR error (`tests/golden/errors/ir_error.chord`)
- scena validation error (`tests/golden/errors/validation_error.chord`)
- governance metadata contract error (`tests/fixtures/mvp/dark/governance_metadata_error.chord`)
- runtime execution error (patched runtime loop failure)
- CLI I/O failure surface
- stdlib missing-root warning surface

## Determinism Results
Repeated-run determinism validated for:
- scena AST and canonical scena payloads
- effective IR payload
- runtime context payload
- executable plan payload
- runtime result payload
- X.8 conformance report payload
- X.9 replay payload
- X.9 conformance report payload

Determinism status: pass.

## Runtime Surface Results
Validated expected runtime surface behavior:
- supported modes:
  - `sync` execution engine creation passes
  - `mock` execution engine creation passes
- fenced non-MVP surfaces raise deterministic structured errors:
  - `ExecutionEngineFactory.create(mode='async')`
  - `ExecutionEngineFactory.create(mode='distributed')`
  - `ChorusExecutor.execute()`
  - `RuntimeRegistryHubBuilder.with_distributed_scena_manifest(...)`

Runtime surface status: pass.

## Documentation Example Results
Validated documentation examples in:
- `fugue_docs/specs/chord/chord-language-spec.md`
- `fugue_docs/specs/chord/chord-governance-blocks.md`
- `fugue_docs/specs/chord/chord-profiles-and-postures.md`
- `fugue_docs/specs/chord/chord-cli.md`

Validation method:
- chord fenced examples are transformed into runnable harness inputs and validated through deterministic parse/IR checks.
- scena-bearing examples additionally run through runtime execution and determinism checks.
- CLI bash examples (`chord run ...`) are executed against a deterministic fixture and output-stability checked.

Documentation example status: pass.

## Validation Execution Evidence
Primary X.M.7 suite run:
- `tests/mvp/test_xm7_full_system_validation.py`
- `tests/mvp/test_xm7_documentation_examples.py`
- Result: `17 passed, 18 subtests passed`

Targeted regression slice:
- `tests/test_golden_ingestion.py`
- `tests/test_golden_errors.py`
- `tests/unit/test_cli_run_chord_x5410e.py`
- `tests/chord/ergonomics/test_ergonomics_xm5.py`
- `tests/unit/test_runtime_surface_fencing_xm4.py`
- Result: `21 passed, 14 subtests passed`

## Drift and Contract Integrity
No drift detected in:
- grammar / EBNF
- IR dataclasses
- scena AST shape contracts
- governance semantics
- metadata propagation semantics
- deterministic ordering semantics
- runtime behavior contracts
- ergonomics behavior contracts

X.M.7 introduced tests, fixtures, and documentation only.

## Remaining Gaps
- No unresolved MVP blockers were identified in this validation tranche.
- Non-runnable narrative snippets outside the Chord spec set remain intentionally out-of-scope for execution validation.

## X.M.8 Recommendations
1. Freeze X.M.7 artifact fingerprints as lockdown references for release gates.
2. Add CI gate target that always runs both `tests/mvp/` suites plus the targeted regression slice.
3. Use this report as the readiness evidence input for X.M.8 final verdict and lockdown.
4. Publish the X.M.8 readiness verdict at [MVP Readiness Verdict](chord-mvp-readiness-verdict-xm8.md) and treat it as the lockdown reference.

## Approval Gate
No semantic or runtime change was required by X.M.7 findings.
No approval hold triggered.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-full-system-mvp-validation-report-xm7.md
