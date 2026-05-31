# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-syntax-golden-dark-test-plan-xm1.md.

# Chord Golden/Dark Syntax Test Plan
Version: X.M.3
Status: Active Baseline

## Objective
Define a deterministic syntax and semantics test matrix that protects the frozen X.M.1 Chord contract.

X.M.3 note:
- This file remains the syntax-focused baseline.
- Semantic lowering coverage is now frozen separately at:
	- `fugue_docs/specs/chord/chord-semantic-golden-dark-test-plan-xm3.md`

## Golden (Positive) Coverage Matrix
1. Top-level declarations
- persona cognition/config
- cluster cognition/config
- assembly
- chorus
- scena
- expansion
- profile
- posture

2. Scena stage semantics
- ordered stage emission
- invocation ordering
- transition ordering (`goto`, `when`, `on_error`)
- stage governance annotation parsing (`@ policy(profile)`)

3. Value model
- scalar values
- map and list nesting
- references and dotted paths
- heredoc payloads
- interpolation extraction through string/heredoc conversion paths

4. Governance/profile/posture
- profile resolution
- default profile injection
- posture defaults/requires/forbids success path
- compatibility merge path

5. Runtime determinism
- canonical scena stability across repeated runs
- runtime context stability across repeated runs
- executable plan stability across repeated runs

## Dark (Negative) Coverage Matrix
1. Parse errors
- malformed declarations
- unclosed blocks
- malformed stage governance annotation
- invalid heredoc terminator structure
- malformed identifiers
- malformed literals
- malformed maps
- malformed profile declarations
- malformed posture declarations
- malformed scena declarations

2. Structured parser diagnostics
- missing token diagnostics
- unexpected token diagnostics
- mismatched input diagnostics
- no viable alternative diagnostics
- deterministic snippet extraction and caret positioning
- deterministic expected-token reporting

3. Validation errors
- invalid stage graph references
- duplicate stage names
- invalid transition targets

4. IR/effective IR errors
- invalid governance block shapes
- unsupported posture block names
- requires/forbids violations
- unresolved profile/posture references

5. Runtime guard failures
- invalid registry/provider surfaces
- security/replay enforcement failures linked to malformed governance context

## Test Layout Recommendations
- Keep existing deterministic fixture corpus under `tests/golden/` as baseline.
- Add new fixture families for profile/posture constraint failure cases.
- Add dedicated malformed syntax fixture families under `tests/golden/errors/`.
- Keep parser diagnostics suite under `tests/chord/syntax/test_parser_diagnostics_xm2.py` as tranche baseline.
- Ensure CLI and runtime ingestion surfaces consume formatted `ChordParseError` unchanged.

## Execution Guidance
- Iterative work: targeted pytest slices for modified fixture families.
- Tranche close: full file-level golden ingestion/runtime suite and governance gate suite.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-syntax-golden-dark-test-plan-xm1.md
