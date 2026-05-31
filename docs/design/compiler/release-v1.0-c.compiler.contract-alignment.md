# Release v1.0 C.compiler.contract-alignment Compiler Contract

Category: Lane C Macro-Tranche Implementation
Tranche: C.compiler.contract-alignment - Parser/AST Regeneration + Lowering + Projection
Status: Implemented
Date: 2026-05-31

## 1. Scope

C.compiler.contract-alignment defines deterministic regeneration and implementation rules for:
- parser regeneration from spec/chord.ebnf
- AST model regeneration from spec/chord.ebnf
- scena -> IR v2 lowering
- IR v2 -> EffectiveIR v2 projection

Authoritative inputs:
- spec/chord.ebnf
- docs/design/language/release-v1.0-c.language.contract-definition.md

## 2. Parser Regeneration Rules

Regeneration pipeline:
1. Generate ANTLR grammar from EBNF using scripts/generate_chord_g4_from_spec.py.
2. Generate parser artifacts using scripts/rebuild_chord_parser.sh.
3. Parser artifacts must only exist in chord/parser/generated/.
4. Grammar header must carry spec/chord.ebnf sha256 for traceability.

Determinism constraints:
- no manual edits to generated parser artifacts
- no inferred grammar constructs outside EBNF
- no parser artifacts outside chord/parser/generated/

## 3. AST Regeneration Rules

AST model regeneration pipeline:
1. Generate AST model schema from EBNF using scripts/generate_ast_model_from_spec.py.
2. Emit deterministic artifacts:
   - chord/parser/generated/ast_model_v2.json
   - chord/parser/generated/ast_model_v2.py
3. One AST node schema is emitted per grammar production.
4. Optional/repeat structures are preserved from EBNF operators ([] and {}).

Determinism constraints:
- production order is deterministic
- field derivation is deterministic
- schema includes spec hash and production count

## 4. Scena -> IR v2 Lowering Rules

Implementation surface:
- chord/pipeline_v2/lowering.py

Mandatory mapping:
- stages -> StageIRv2 nodes
- transitions -> TransitionIRv2 edges
- invocations -> InvocationIRv2 operation nodes
- scena blocks (resources/providers/memory/safety/ingress/allow/deny/registry/run/uses) -> metadata.extra.scena_surfaces
- persona/capability -> PersonaMetadataV2 and CapabilityMetadataV2
- scena metadata/governance/diagnostics/replay -> MetadataV2

Determinism rules:
- stable stage/invocation/transition sorting
- canonical key ordering in metadata maps
- canonical stage-id and transition-target resolution

Prohibited behavior:
- runtime-only evaluator/provider execution logic in lowering
- non-deterministic ordering or key emission

## 5. IR v2 -> EffectiveIR v2 Projection Rules

Implementation surface:
- chord/pipeline_v2/projection.py

Mandatory enforcement:
- schema_version present and valid
- unique stage ids
- entry-stage and transition targets resolve
- persona_id non-empty
- capability_id non-empty when invocations exist
- provider_candidates required when invocations exist
- determinism profile and ordering profile non-empty
- distributed lineage keys complete

Determinism rules:
- stable stage/invocation/transition ordering
- canonical argument/governance map ordering

Prohibited behavior:
- evaluator/provider runtime logic in projection
- non-deterministic projection behavior

## 6. Determinism Enforcement Rules

Compiler pipeline must preserve:
- deterministic ordering vectors
- canonical JSON/hash surfaces
- stable error-code family mapping
- reproducible equivalent outputs for equivalent inputs

## 7. Distributed Metadata Enforcement Rules

Required distributed metadata fields:
- partition_key
- lease_key
- commit_key
- reconcile_key
- replay_collector

Distributed metadata must be:
- compile-time propagated
- deterministic
- metadata-only (no runtime side-effects)

## 8. Persona/Capability Enforcement Rules

Required:
- persona markers must be complete at projection boundaries
- capability markers must be complete for invocation-bearing stages
- provider candidate surfaces must be present for capability-bound invocations

Failure mode:
- deterministic canonical error envelopes (E-EIR-PERSONA/E-EIR-CAPABILITY families)

## 9. Alignment Notes vs Existing Implementation

Preserved behavior:
- existing ANTLR parser generation workflow and generated artifact location
- existing stage/invocation/transition deterministic ordering behavior
- existing canonical error envelope model and families where unchanged

Corrected divergence from C.language.contract-definition:
- lowering now projects scena operational block surfaces into IR metadata
- projection now enforces persona/capability/distributed/determinism preconditions explicitly
- AST regeneration now has deterministic EBNF-derived production model artifacts

## 10. Verification

Targeted validation run:
- tests/unit/test_compiler_pipeline_v2_b24.py
- result: 22 passed

C.compiler.contract-alignment implementation is deterministic and contract-aligned for parser/AST regeneration, lowering, and projection surfaces.
