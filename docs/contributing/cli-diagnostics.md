# Contributor Notes: CLI Diagnostics

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.cli-diagnostics

## Purpose

Diagnostics commands provide read-only inspection of the staged Chord compilation pipeline through adapter wrappers. They are intended for debugging and developer visibility, not execution.

Commands in scope:

- chord explain <file>
- chord inspect scena <file>
- chord inspect ir <file>
- chord inspect effective-ir <file>

## How Diagnostics Work

Diagnostics must route through adapter wrappers only:

1. load_chord_file
2. build_scena
3. build_ir
4. build_effective_ir

No runtime execution should occur in diagnostics mode.
No replay/golden checks should run in diagnostics mode.

## Extending Diagnostics

When adding a new diagnostics command:

- Reuse existing adapter outputs.
- Add a dedicated diagnostics module under chord/test_runner/diagnostics/.
- Keep output deterministic and sorted.
- Keep behavior read-only.
- Update this document and fastlane tests.

Do not:

- call direct internals from CLI command handlers
- add mutable side effects
- bypass global no-color behavior

## Testing Diagnostics

Prompt B test expectations:

- CLI smoke tests for explain/inspect commands.
- Determinism tests for same input + same command.
- no-color tests with ANSI absence assertions.
- Structured output schema checks.
- Error-path tests for missing files and invalid subcommands.

Suggested fastlane directory:

- tests/fastlane/cli_diagnostics/

## Using Diagnostics During Development

### Diagnostics Commands

Examples:

- chord explain examples/chord/basic.chord
- chord inspect scena examples/chord/basic.chord
- chord inspect ir examples/chord/basic.chord
- chord inspect effective-ir examples/chord/basic.chord

Disable color:

- chord --no-color explain examples/chord/basic.chord
- chord --no-color inspect ir examples/chord/basic.chord

## Output Guidelines

- Prefer structured JSON output with deterministic key ordering.
- Keep stage labels stable and concise.
- Avoid timestamps and volatile fields in default output.
- Use shared formatter utilities for color/no-color consistency.

## Unified Pipeline Integration

Diagnostics command routing is integrated with the unified CLI command path and
uses only adapter wrappers. Diagnostics are intentionally read-only and stop at
effective IR inspection without invoking runtime execution.
