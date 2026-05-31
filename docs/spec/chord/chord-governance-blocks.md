# Chord Governance Blocks (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Scope
Defines supported governance block names and merge semantics as implemented by parser, IR builder, and effective IR builder.

## Supported Block Names
The following block names are accepted and merged for governed entities:
- `identity`
- `governance`
- `behavioral`
- `lifecycle`
- `forensics`
- `ethics`
- `compatibility`
- `metadata`

Unknown governance block names are rejected during normalization/validation in effective IR build.

## Entity Surfaces
Governance blocks can appear on:
- `persona` declarations
- `cluster` declarations
- `chorus` declarations
- `scena` declarations

Scena stages additionally support stage governance annotation:
- `@ policy(profile)`

## Shape Rules
- Governance blocks are map-shaped.
- Nested values are represented via `ValueIR` variants.
- Non-map governance block values are invalid.
- Posture constraint blocks (`requires`, `forbids`, `defaults`) must each be maps of governance block names to maps.

## Merge Rules (Frozen)
Merge order for governed entities:
1. Start with resolved profile governance blocks.
2. Apply inline governance block overrides.
3. Resolve posture reference from profile chain.
4. Apply posture defaults.
5. Validate posture requires.
6. Validate posture forbids.
7. Validate posture compatibility constraints.

Failure at any validation step is terminal and raised as governance validation error diagnostics.

## Conflict Semantics
- Last-write-wins for flat map overlay when merging profile chain and inline blocks.
- Posture `defaults` only fill missing keys.
- Posture `requires` and `forbids` are hard constraints and do not mutate values.

## Diagnostics
Effective IR governance merge emits structured diagnostics for:
- unsupported governance block name
- invalid governance block shape
- invalid posture block name/shape
- requires violation
- forbids violation
- compatibility violation

The diagnostics surface is part of freeze behavior and should remain stable for X.M.3.

## Cross-Links
- Governance and metadata contract: `fugue_docs/specs/chord/chord-governance-metadata-contract-frozen-xm3.md`
- IR semantic contract: `fugue_docs/specs/chord/chord-ir-semantic-contract-frozen-xm3.md`
- Lowering contract: `fugue_docs/specs/chord/chord-lowering-contract-frozen-xm3.md`
- Drift report: `fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md`

## X.M.3 Freeze Decision
- No governance block-name set changes required.
- No governance merge-order changes required.
- No approval gate hold triggered.

## Canonical Example
```chord
persona > config Analyst@1.0 {
	governance {
		identity: {
			owner: "team-analytics"
		}
		metadata: {
			environment: "production"
		}
	}
}
```

This is representative of the frozen governance map shape only; it does not introduce new syntax or semantics.

## Example Validation Linkage (X.M.7)
- Chord example validation: `tests/mvp/test_xm7_documentation_examples.py`
