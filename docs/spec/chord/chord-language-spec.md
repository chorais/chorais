# Chord Language Specification (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Purpose
Define the authoritative Chord language contract for MVP preparedness. This file freezes syntax and semantics as implemented.

## Canonical Sources of Truth
- Executable grammar: `chord/grammar/Chord.g4`
- Human-readable EBNF: `spec/chord.ebnf`
- Parser/AST mapping: `chord/parser/ast.py`
- File IR mapping: `chord/ir/builder.py`
- Effective IR mapping: `chord/ir/effective_builder.py`
- Chord to scena bridge: `chord/bootstrap/chord_to_scena.py`
- Runtime entrypoint: `chord/bootstrap/run_chord.py`
- Loader and resolution layers: `chord/stdlib/loader.py`

## Language Surface (Top-Level Declarations)
The parser accepts these declarations at file scope:
- `persona > cognition Name@Version { ... }`
- `persona > config Name@Version { ... }`
- `cluster > cognition Name@Version { ... }`
- `cluster > config Name@Version { ... }`
- `assembly Name@Version { ... }`
- `chorus > Name@Version { ... }`
- `scena > Name@Version { ... }`
- `expansion > Category Name@Version { ... }`
- `profile Name@Version { ... }`
- `posture Name@Version { ... }`

## Value Model
Accepted value families:
- primitives: string, number, boolean, null
- lists: `[value, ...]`
- maps: `{ key: value, ... }`
- references: dotted names including reserved map-key terms
- strings and heredocs (with interpolation extraction via parser helpers)

Notes:
- Interpolation is extracted from string/heredoc text by parser-side regex scanning, then normalized into IR interpolation/reference forms.
- Heredoc payloads are represented structurally (`type=heredoc`, `terminator`, `content`, `interpolations`) before IR conversion.

## Semantic Pipeline (Frozen)
1. Parse Chord text to AST (`parse_chord_text`)
2. Convert AST to `ChordFileIR` (`IRBuilder.build_file_ir`)
3. Convert `ScenaIR` to `ScenaEffectiveIR` (`EffectiveIRBuilder.build_scena_effective_ir`)
4. Convert effective IR to `ScenaAST` (`ScenaAST.from_effective_ir`)
5. Validate, expand, canonicalise scena
6. Build deterministic runtime context and executable plan

Error wrapping at the bridge boundary is canonical and mandatory (see Error Taxonomy below).

## Determinism Contract (Frozen)
The following deterministic guarantees are required by implementation:
- file IR declaration collation is keyed by deterministic `name@version`
- stage, invocation, and transition ordering is sorted by `(source_order, stable tie-breakers)`
- scena resource categories use a fixed canonical order with sorted fallback for custom categories
- map projections are sorted by key whenever converted to runtime/canonical forms
- canonical scena and runtime outputs are hash-stable for identical input

## Metadata and Governance Propagation (Frozen)
Metadata path:
- Chord field blocks -> AST dictionaries
- AST dictionaries -> ValueIR maps
- ValueIR maps -> Effective IR governance envelope
- Governance envelope + overlays -> runtime governance metadata bridge

Governance blocks supported at effective merge time:
- `identity`
- `governance`
- `behavioral`
- `lifecycle`
- `forensics`
- `ethics`
- `compatibility`
- `metadata`

Profile/posture merge and validation behavior is frozen to:
- profile references resolve first
- default profile injection applies when explicit refs absent
- posture defaults applied
- posture requires/forbids validated and blocking on violations

## Error Taxonomy (Frozen)
Canonical ingestion family:
- `ChordParseError` (`chord.parse_error`)
- `ChordIRError` (`chord.ir_error`)
- `ChordScenaValidationError` (`chord.scena_validation_error`)
- `ChordExpansionError` (`chord.expansion_error`)
- `ChordCanonicalisationError` (`chord.canonicalisation_error`)

Runtime failure family:
- `ChordRuntimeError` (`chord.runtime_error`)

The bridge (`chord_to_scena`) must not leak internal exception types.

## Parser Diagnostics Contract (X.M.2)
Structured parser diagnostics are produced by ANTLR error listeners in the parser layer and surfaced as canonical `ChordParseError` objects.

Frozen parse diagnostic fields:
- `line` (1-based)
- `column` (0-based)
- `error_kind` (one of `missing_token`, `unexpected_token`, `mismatched_input`, `no_viable_alternative`, `syntax_error`)
- `offending_token`
- `expected_tokens` (sorted, deterministic)
- `snippet` (line excerpt with caret marker)

Deterministic formatting requirements:
- Stable prefix format from ingestion error family.
- Deterministic diagnostic suffix in fixed key order.
- No memory addresses in output.
- No platform-specific newline variance in snippet rendering.

Deterministic parser recovery requirements:
- Explicit fallback synchronization points for block boundaries.
- Explicit fallback synchronization points for map entries.
- Explicit fallback synchronization points for value expressions.
- Explicit fallback synchronization points for governance blocks.
- No silent broad token skipping.

## Adjacent Frozen Specs
- Governance blocks: `fugue_docs/specs/chord/chord-governance-blocks.md`
- Profiles and postures: `fugue_docs/specs/chord/chord-profiles-and-postures.md`
- Effective IR: `fugue_docs/specs/chord/chord-effective-ir.md`
- IR semantic contract: `fugue_docs/specs/chord/chord-ir-semantic-contract-frozen-xm3.md`
- Scena semantic contract: `fugue_docs/specs/chord/chord-scena-semantic-contract-frozen-xm3.md`
- Lowering contract: `fugue_docs/specs/chord/chord-lowering-contract-frozen-xm3.md`
- Governance and metadata contract: `fugue_docs/specs/chord/chord-governance-metadata-contract-frozen-xm3.md`
- Semantic golden/dark plan: `fugue_docs/specs/chord/chord-semantic-golden-dark-test-plan-xm3.md`
- Default profile injection: `fugue_docs/specs/chord/chord-default-profile-injection.md`
- EBNF freeze: `fugue_docs/specs/chord/chord-ebnf-frozen.md`
- Drift and required changes: `fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md`
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`

## X.M.3 Freeze Gate
- X.M.3 is documentation and validation freeze only.
- No syntax mutation.
- No IR/scena/runtime shape mutation.
- No approval hold required.

## Canonical Examples
Persona:
```chord
persona > cognition Analyst@1.0 {
	description: "Provides concise analysis"
}
```

Cluster:
```chord
cluster > cognition ReviewCluster@1.0 {
	description: "Coordinates review perspectives"
}
```

Chorus:
```chord
chorus > Suite@1.0 {
	assemblies {
		main Main@1.0
	}
	routing {
		default: "main"
	}
}
```

Scena:
```chord
scena > HostEnv@1.0.0 {
	resources {
		compute {
			cores: 2
		}
	}
	run {
		chorus: Suite@1.0
	}
}
```

## Example Validation Linkage (X.M.7)
- Documentation example validation suite: `tests/mvp/test_xm7_documentation_examples.py`
- Full-system MVP validation suite: `tests/mvp/test_xm7_full_system_validation.py`
