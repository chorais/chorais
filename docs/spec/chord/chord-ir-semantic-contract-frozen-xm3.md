# Chord IR Semantic Contract (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Scope
Defines the authoritative IR contract implemented by:
- chord/ir/types.py
- chord/ir/builder.py
- chord/ir/effective_builder.py

## IR Shape Families
Core value layer:
- ValueIR variants: StringIR, NumberIR, BooleanIR, NullIR, ListIR, MapIR, ReferenceIR, InterpolatedStringIR, HeredocIR

File-level declarations (ChordFileIR):
- personas
- clusters
- assemblies
- profiles
- postures
- expansions
- choruses
- scenas

Scena-facing IR:
- ScenaIR
- StageIR
- InvocationIR
- TransitionIR
- StageGovernanceIR

Effective IR surfaces:
- ScenaEffectiveIR
- ChorusEffectiveIR
- EffectiveAssemblyIR
- PersonaEffectiveIR
- ClusterEffectiveIR
- GovernanceEnvelopeIR

## Builder Invariants (AST -> IR)
- build_file_ir rejects unknown top-level declaration type.
- persona/cluster cognition+config declarations are collated by name@version.
- scena stage ids are canonicalized to slug__source_order when id omitted.
- duplicate stage id and duplicate stage name are hard errors.
- transition targets are normalized from stage names to stage ids.
- entry_stage must be None when no stages, and valid when stages exist.

## Value Conversion Invariants
- map values are normalized to MapIR entries.
- interpolation strings become InterpolatedStringIR when interpolation markers exist.
- heredoc structures map to HeredocIR.
- scalar-only fields enforce ScalarIR via convert_scalar_value.

## Deterministic IR Rules
- stage rows sorted by (source_order, stage_name) before stage-map materialization.
- invocations sorted by (source_order, kind, target).
- transitions sorted by (source_order, target_stage).
- stage id canonicalization is deterministic.

## Effective IR Invariants
- build_scena_effective_ir validates run target chorus via registry/file data.
- resource categories in effective IR use fixed canonical order then sorted custom categories.
- ingress/resource/maps are copied with sorted keys.
- artifact allow/deny candidate filtering is deterministic and conflicts are blocking.
- stages are copied into effective IR with deterministic sorting and deep-copy semantics.

## Error Taxonomy (IR Layer)
IR build and effective build can raise:
- ValueError (internal build validation)
- EffectiveIRBuilderError family
- GovernanceValidationError with structured GovernanceDiagnostic entries
- ScenaArtifactDeniedError / ScenaArtifactMissingError / ScenaArtifactFilterConflictError

Bridge surface maps these to canonical ingestion errors (see chord-language-spec.md).

## Freeze Constraints
- No IR dataclass field additions/removals/retyping in X.M.3.
- No ordering-key changes in sorting rules.
- No governance envelope block-name set changes.
