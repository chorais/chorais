# Tranche Design: developer-experience.cli-diagnostics

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Owner: Implementer persona
Lifecycle: Fast-lane semantic tranche

## Intent

Introduce a unified diagnostics experience in the Chord CLI with the following read-only commands:

- chord explain <file>
- chord inspect scena <file>
- chord inspect ir <file>
- chord inspect effective-ir <file>

The tranche standardizes how developers inspect the scena -> IR -> EffectiveIR pipeline without changing compiler/runtime semantics.

## Scope

In scope:

- CLI command surfaces:
  - chord explain <file>
  - chord inspect scena <file>
  - chord inspect ir <file>
  - chord inspect effective-ir <file>
- Diagnostics adapters wrapping existing test_runner adapters.
- Structured diagnostics dumps (deterministic JSON-first output).
- Diagnostics reporter with color + no-color behavior.
- Diagnostics mode integration into unified CLI pipeline.
- Developer docs and examples for diagnostics commands.

Out of scope:

- No scena/IR/EffectiveIR/runtime internal changes.
- No parser/stdlib changes.
- No distributed execution.
- No VS Code or editor integration.
- No debugger or visualizer runtime tooling.

## Boundaries and Constraints

- Must preserve Beta freeze boundaries.
- Must not duplicate compiler/runtime logic.
- Must be read-only and non-mutating.
- Must support global --no-color behavior.
- Must integrate with unified command path in the Chord CLI.

## Architectural Position

The diagnostics tranche sits in the developer-experience layer above existing adapters and below command projections. It extends the unified CLI path by adding a diagnostics branch that stops before runtime execution.

Layer position:

1. CLI command parser and projection
2. Unified orchestration (test_runner pipeline)
3. Adapter wrappers (loader/scena/ir/effective-ir)
4. Existing compiler/runtime internals (unchanged)

## Integration Points

Required integration calls:

- chord.test_runner.loader.load_chord_file
- chord.test_runner.scena_adapter.build_scena
- chord.test_runner.ir_adapter.build_ir
- chord.test_runner.effective_ir_adapter.build_effective_ir

Forbidden calls:

- chord.bootstrap.run_chord
- chord.cli_helpers.pipeline
- direct internal scena/IR/effective internals

## Command Semantics

### chord explain <file>

- Runs diagnostics stages: load -> scena -> ir -> effective-ir
- Prints stage-by-stage structured summary with deterministic ordering
- Includes high-level counts and stable identifiers only
- No runtime/replay/golden execution

### chord inspect scena <file>

- Runs load + scena stages
- Emits deterministic scena dump payload
- Read-only, no mutation

### chord inspect ir <file>

- Runs load + ir stages
- Emits deterministic IR dump payload

### chord inspect effective-ir <file>

- Runs load + ir + effective-ir stages
- Emits deterministic EffectiveIR dump payload

## Determinism Contract

Diagnostics output determinism is guaranteed by:

- canonical sort_keys serialization
- stable stage ordering
- no timestamps/uuid/random values introduced in diagnostics renderer
- direct pass-through of existing deterministic adapter outputs

## Acceptance Criteria Mapping

A. CLI behavior:

- explain and all inspect subcommands exist and return correct status codes
- global --no-color supported
- output remains structured and stage-consistent

B. Determinism:

- same input file produces byte-identical output for same command and args

C. No freeze drift:

- no modifications to compiler/runtime internals

D. No duplication:

- all data retrieved via wrappers to existing adapters

E. Developer experience:

- consistent headings, sections, and payload shapes

## Diagnostics Data Shapes (Proposed)

Explain payload:

- command: explain
- file: absolute or user-provided path
- stages:
  - load: status + file metadata
  - scena: status + summary
  - ir: status + summary
  - effective_ir: status + summary
- artifacts:
  - scena_summary
  - ir_summary
  - effective_ir_summary

Inspect payloads:

- command: inspect
- target: scena | ir | effective-ir
- file: path
- artifact: deterministic dump object

## Diagram

See [docs/design/diagrams/cli-diagnostics/overview.mmd](docs/design/diagrams/cli-diagnostics/overview.mmd).

## Rationale

- Reuses existing adapters to preserve contract stability.
- Keeps diagnostics read-only to avoid hidden side effects.
- Introduces one consistent diagnostics interface for future debugger/IDE tranches.
- Improves contributor and operator visibility without changing execution semantics.

## Alternatives Considered

1. Add diagnostics by calling direct compiler internals from CLI.
- Rejected: violates no-duplication and integration constraints.

2. Reuse existing legacy explain/inspect path in chorais CLI.
- Rejected: bypasses unified test_runner path and produces semantic drift.

3. Add only a single inspect command with mode flag.
- Rejected: weaker discoverability and poorer UX for explicit targets.

## Risks and Mitigations

Risk: schema drift between explain and inspect payloads.
- Mitigation: shared diagnostics reporter contract and snapshot tests.

Risk: accidental runtime invocation from diagnostics path.
- Mitigation: explicit diagnostics mode in orchestrator that blocks runtime/replay/golden.

Risk: ANSI behavior inconsistency.
- Mitigation: global no-color policy through shared formatter.

## Full Implementation Plan (Prompt B)

### 1. CLI surface updates

- Extend [chord/cli.py](chord/cli.py) with:
  - explain command
  - inspect command with target subparsers: scena, ir, effective-ir
- Route to test_runner diagnostics entrypoint only.
- Preserve existing run/test behavior.

### 2. Diagnostics module scaffold

Create package:

- chord/test_runner/diagnostics/
  - __init__.py
  - explain.py
  - scena_diagnostics.py
  - ir_diagnostics.py
  - effective_ir_diagnostics.py
  - reporter_diagnostics.py

Responsibilities:

- explain.py: staged summary orchestration
- scena_diagnostics.py: scena dump wrapper
- ir_diagnostics.py: IR dump wrapper
- effective_ir_diagnostics.py: EffectiveIR dump wrapper
- reporter_diagnostics.py: deterministic formatting and no-color-aware rendering

### 3. Unified orchestrator integration

- Add diagnostics mode branch in test_runner orchestration.
- Diagnostics branch uses:
  - load_chord_file
  - build_scena
  - build_ir
  - build_effective_ir
- Explicitly bypass runtime/replay/golden logic.

### 4. Reporter behavior

- Add colorized stage headers and artifact labels.
- Respect global --no-color and local fallback behavior.
- Default output format: JSON payload with deterministic key sorting.
- Keep textual headings deterministic (no elapsed-time fields).

### 5. Fastlane tests

Create tests under:

- tests/fastlane/cli_diagnostics/

Test matrix:

- explain smoke test
- inspect scena smoke test
- inspect ir smoke test
- inspect effective-ir smoke test
- determinism tests (repeat outputs)
- no-color tests (no ANSI escapes)
- output schema tests (required keys)
- negative-path status code tests (invalid file, invalid target)

### 6. Documentation updates

- Update CLI docs and command examples in README/docs.
- Add diagnostics command section in contributor docs.
- Add troubleshooting notes for malformed input and target mismatches.

### 7. Validation checklist

- all new commands parse and execute
- deterministic output verified
- no runtime internal modifications
- integration points restricted to approved adapters

## Prompt B Exit Criteria

- Implementation patch complete
- fastlane diagnostics tests passing
- documentation updated
- changelog updated
- no freeze-surface drift
