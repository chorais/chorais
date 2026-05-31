# Chord Lowering Contract (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Scope
Defines authoritative lowering pipeline:
- AST -> IR
- IR -> Effective IR
- Effective IR -> ScenaAST
- ScenaAST -> ValidatedScena -> ExpandedScena -> CanonicalScena
- CanonicalScena -> RuntimeContext / ExecutablePlan / RuntimeResult

## Stage 1: AST -> IR
Entry: IRBuilder.build_file_ir
Key behavior:
- declaration collation into ChordFileIR
- typed conversion to ValueIR and declaration IR families
- deterministic scena stage graph construction
- stage transition target normalization and graph checks

## Stage 2: IR -> Effective IR
Entry: EffectiveIRBuilder.build_scena_effective_ir / build_chorus_effective_ir
Key behavior:
- profile/posture/governance envelope resolution
- resource, ingress, registry overlay deterministic projection
- artifact allow/deny filtering and required-asset enforcement
- deterministic stage copy and argument key ordering

## Stage 3: Effective IR -> ScenaAST
Entry: ScenaAST.from_effective_ir
Key behavior:
- deterministic stage/invocation/transition ordering
- stage-id to stage-name transition projection
- governance stage metadata projection
- overlays/expansions projection from effective registry+uses

## Stage 4: ScenaAST -> ValidatedScena
Entry: validate_scena
Key behavior:
- deterministic pass execution
- error accumulation and deterministic sorting
- validated stage/transition/overlay/expansion materialization

## Stage 5: ValidatedScena -> ExpandedScena
Entry: expand_scena
Key behavior:
- deterministic expansion pass pipeline
- deterministic ordering via stage/transition index maps
- trace and metadata accumulation

## Stage 6: ExpandedScena -> CanonicalScena
Entry: canonicalise
Key behavior:
- canonical ordering policy
- canonical metadata/trace/error normalization
- hash generation

## Stage 7: CanonicalScena -> Runtime Surfaces
Entries:
- build_runtime_context
- _build_executable_plan (run_chord)
- run_chord_source

Key behavior:
- deterministic stage/transition graph projection
- deterministic initial stage resolution
- deterministic provider/tool/memory registry extraction
- no nondeterministic runtime fields in canonical outputs

## Bridge Error Mapping Contract
Entry: chord_to_scena
- parse errors -> ChordParseError
- IR/effective/lowering conversion failures -> ChordIRError
- validation failures -> ChordScenaValidationError
- expansion failures -> ChordExpansionError
- canonicalisation failures -> ChordCanonicalisationError

## Freeze Constraints
- No lowering-stage reorder in X.M.3.
- No implicit coercion changes across stage boundaries.
- No runtime context nondeterminism introduction.
