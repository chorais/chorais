# Chord Profiles and Postures (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Purpose
Define profile and posture declaration semantics, references, defaults, and constraints as currently implemented.

## Profile Declaration Contract
Profile declaration:
- `profile Name@Version { posture: "name@version"; ...governance blocks... }`

Frozen profile behavior:
- Profile body may include `posture` and governance map blocks.
- Governance entries are carried as map values and normalized in effective IR.
- Profile refs are represented canonically as `name@version`.

## Posture Declaration Contract
Posture declaration:
- `posture Name@Version { requires: {...}; forbids: {...}; defaults: {...}; compatibility: {...}; }`

Frozen posture behavior:
- `requires`, `forbids`, and `defaults` are per-governance-block maps.
- `compatibility` is validated as required key/value constraints.
- Invalid block names/shapes are terminal validation errors.

## Resolution and Application Order
For each governed target:
1. Resolve profile refs.
2. Inject default profile when profile refs are empty.
3. Merge profile governance blocks.
4. Apply inline governance overrides.
5. Resolve posture from profile chain.
6. Apply posture defaults to missing keys.
7. Validate posture requires/forbids/compatibility.

## Freeze Constraints
- No implicit coercion of non-map governance block values.
- No silent ignore of unsupported posture block names.
- No best-effort mode on requires/forbids violations.
- No merge-order mutation across profile/posture/governance application.

## Diagnostics and Failure
Failures surface through governance diagnostics with structured fields including:
- stage (`merge`, `posture_validation`, etc.)
- entity kind and reference
- active profile refs
- optional posture ref
- details map

Violations are blocking for effective IR construction.

## Cross-Links
- Governance and metadata contract: `fugue_docs/specs/chord/chord-governance-metadata-contract-frozen-xm3.md`
- IR semantic contract: `fugue_docs/specs/chord/chord-ir-semantic-contract-frozen-xm3.md`
- Lowering contract: `fugue_docs/specs/chord/chord-lowering-contract-frozen-xm3.md`
- Drift report: `fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md`

## X.M.3 Freeze Decision
- No profile/posture dataclass shape changes required.
- No default profile fallback changes required.
- No approval gate hold triggered.

## Canonical Example
```chord
profile AnalystProfile@1.0 {
	posture: "Hardened@1.0"
	governance {
		metadata: {
			owner: "team-analytics"
		}
	}
}

posture Hardened@1.0 {
	defaults: {
		metadata: {
			environment: "production"
		}
	}
	requires: {
		metadata: {
			owner: "team-analytics"
		}
	}
}
```

## Example Validation Linkage (X.M.7)
- Chord example validation: `tests/mvp/test_xm7_documentation_examples.py`
