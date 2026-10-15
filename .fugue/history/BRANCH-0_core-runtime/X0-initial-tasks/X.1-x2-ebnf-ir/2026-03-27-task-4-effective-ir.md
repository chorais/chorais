# Task 4: Effective IR (Semantic Resolution)

Date: 2026-03-27
Status: In Progress
Owner: AST->IR pipeline workstream

## Purpose
Task 4 is the semantic transition point where Chord becomes executable.
This phase transforms validated raw IR into Effective IR that is fully resolved,
fully merged, and normalized for execution.

## Semantic Compiler Responsibilities
The Effective IR Builder is the semantic compiler for Chord. It must perform:
- override application
- cognition/config merging
- reference resolution
- alias resolution
- NameVersionRef resolution
- node providers/models/memory merging
- graph normalization (structural only, not execution ordering)
- metadata propagation
- persona/cluster inheritance rules (if and where defined)

## Inputs
- Raw IR from builder (`chord/ir/builder.py`)
- Validated IR from Task 3 (`chord/ir/validator.py`)
- IR types (`chord/ir/types.py`)
- EBNF grammar (`spec/chord.ebnf`)
- Task 3 tracking artifact (`conversation_history/2026-03-27-task-3-ir-validator.md`)

## Outputs
- Effective IR for assemblies and referenced components
- Overrides applied deterministically
- Resolved references and concrete component bindings
- Execution-ready, normalized assembly graph state

## Task 4 Scope (Resolver Must)
- Construct Effective IR from validated `ChordFileIR`
- Resolve all `uses` aliases and NameWithVersion references
- Materialize effective persona/cluster payloads
- Apply assembly overrides in deterministic order
- Produce merged effective node configuration
- Merge node providers/models/memory with deterministic precedence
- Propagate metadata into effective assembly output
- Apply persona/cluster inheritance semantics where defined
- Normalize graph structure (without execution-order transforms)
- Preserve deterministic output for identical input IR

## Task 4 Non-Scope (Handled Later)
- Runtime execution and scheduling implementation
- Engine-side side effects or IO behavior
- Post-resolution execution optimization passes

## Working Model
Resolver should consume validated `ChordFileIR` and produce deterministic Effective IR:
- stable merge semantics
- stable override precedence
- no unresolved references in output
- machine-checkable readiness for execution

## Candidate Resolution Domains
1. Effective entity projection (`PersonaEffectiveIR`, `ClusterEffectiveIR`)
2. Uses alias expansion and binding
3. Node `using` resolution to concrete targets
4. Override target matching and application
5. Field merge policy and precedence
6. Providers/models/memory merge semantics
7. Metadata propagation semantics
8. Inheritance rule application (persona/cluster)
9. Effective graph normalization (structural only)
10. Effective assembly output contract
11. Error signaling for resolution conflicts

## Ticket Log
- [x] Task 4.1 - Resolver skeleton + public entrypoints
- [x] Task 4.2 - Implement override resolution engine
- [x] Task 4.3 - Merge cognition/config into unified field maps
- [x] Task 4.4 - Resolve NameVersionRef and aliases in assemblies
- [x] Task 4.5 - Resolve node using references to canonical NameVersionRef
- [x] Task 4.6 - Resolve references inside ValueIR
- [x] Task 4.7 - Merge node-level args/routing/providers/models/execution/memory
- [x] Task 4.8 - Build fully resolved EffectiveAssemblyIR
- [x] Task 4.9 - Metadata propagation rules (persona/cluster/assembly/node)
- [x] Task 4.10 - Structured Effective IR error types + surfaced conflicts
- [x] Task 4.11 - End-to-end Effective IR fixtures

## Explicit Semantic Guarantees (Target)
- Fully resolved aliases and NameVersionRef targets
- Fully merged cognition/config with stable precedence
- Fully merged node providers/models/memory with stable precedence
- Structurally normalized graph suitable for execution preparation
- Metadata propagation into Effective IR surfaces
- No unresolved semantic references in Effective IR output

## Effective Output Contract (Draft)
Use deterministic output shape based on `EffectiveAssemblyIR`:
- name/version preserved
- uses resolved to concrete NameVersionRef bindings
- nodes fully merged and resolved
- graph execution-ready (no unresolved node targets)
- overrides_applied = true

## Implementation Notes
- Keep Task 4 separate from parsing and Task 3 validation concerns.
- Do not mutate source `ChordFileIR`; produce new effective structures.
- Prefer pure/deterministic transforms with comprehensive unit coverage.
- Record each ticket completion in the append log below.

## Session Append Log
- 2026-03-27: Task 4 tracker created.
  - Defined semantic purpose, scope, candidate domains, and initial ticket breakdown.
- 2026-03-27: semantic compiler context integrated.
  - Added explicit responsibilities for override application, resolution, merge semantics,
    graph normalization (structural), metadata propagation, and inheritance handling.
- 2026-03-27: Task 4.1 completed.
  - Added `chord/ir/effective_builder.py` with `EffectiveIRBuilder`.
  - Implemented required public methods:
    - `build_effective_persona(persona_ir: PersonaIR) -> PersonaEffectiveIR`
    - `build_effective_cluster(cluster_ir: ClusterIR) -> ClusterEffectiveIR`
    - `build_effective_assembly(assembly_ir: AssemblyIR) -> EffectiveAssemblyIR`
  - Builder assumes validated IR input, does not mutate source IR, and returns new Effective IR objects.
  - Added tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.2 completed.
  - Added override resolution and application engine to `EffectiveIRBuilder`:
    - `apply_overrides(base_fields, overrides)`
    - `resolve_persona_overrides(persona_ir, overrides)`
    - `resolve_cluster_overrides(cluster_ir, overrides)`
  - Implemented rules:
    - overrides apply in declaration order
    - later override fields replace earlier values
    - override fields must be `ValueIR`
    - target matching supports kind-specific name and name+version
    - untyped targets (`target_kind=None`) resolve against persona/cluster declarations
  - Added resolution errors:
    - `UnknownOverrideTargetError`
    - `AmbiguousOverrideTargetError`
    - `InvalidOverrideFieldTypeError`
  - Wired persona/cluster effective build paths to apply resolved overrides from file assemblies.
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.3 completed.
  - Added `merge_cognition_and_config(cognition, config)` to `EffectiveIRBuilder`.
  - Implemented rules:
    - config overrides cognition on key collisions
    - missing cognition/config maps are allowed
    - nested `MapIR` values are merged recursively
    - nested metadata-style maps are preserved with deterministic override precedence
  - Wired `build_effective_persona` and `build_effective_cluster` to use merged base fields
    before override application.
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.4 completed.
  - Added `resolve_uses(assembly_ir)` to resolve aliases into `dict[str, NameVersionRef]`.
  - Implemented rules:
    - alias -> NameVersionRef resolution
    - NameVersionRef must match known persona/cluster declarations by kind
    - unknown alias usage in nodes raises resolution error
    - unknown NameVersionRef in uses or node `using` raises resolution error
  - Wired `build_effective_assembly` to:
    - resolve uses
    - resolve node `using` values from alias to concrete `NameVersionRef`
  - Added resolution errors:
    - `UnknownAliasReferenceError`
    - `UnknownNameVersionRefError`
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.5 completed.
  - Added `resolve_node_using(node_ir, uses) -> NameVersionRef` to `EffectiveIRBuilder`.
  - Implemented rules:
    - alias/raw string `using` resolves via `uses`
    - `NameVersionRef` `using` validates against known persona/cluster declarations
    - unknown alias or unknown `NameVersionRef` raises resolution error
  - Wired assembly node resolution path to canonicalize each node `using` field to `NameVersionRef`.
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.6 completed.
  - Added `resolve_value(value_ir, context) -> ValueIR` with recursive resolution behavior.
  - Added `ResolutionContext` to provide assembly inputs, node IDs, uses, and alias field maps.
  - Implemented reference resolution rules for:
    - `ReferenceIR`
    - `InterpolatedStringIR` interpolations
    - `HeredocIR` interpolations (skipped when `raw=True`)
    - nested `ListIR` and `MapIR`
  - Reference targets supported:
    - assembly inputs (`inputs.<key>...`)
    - node outputs (`<node_id>.<field>...` structural check)
    - persona/cluster fields via alias references (canonicalized to `Name@Version` root)
  - Added resolution errors:
    - `UnknownReferenceResolutionError`
    - `InvalidReferencePathError`
    - `ReferenceToNonValueError`
  - Wired `build_effective_assembly` to resolve ValueIR across node blocks,
    assembly inputs/outputs/memory/metadata, and generic blocks.
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.7 completed.
  - Added `merge_node_fields(node_ir, persona_fields, cluster_fields) -> NodeIR`.
  - Implemented inheritance/precedence rules:
    - persona defaults + cluster defaults + node values, where node values win
    - missing node block fields inherit from defaults
    - merged blocks: args, routing, providers, models, execution, memory
    - generic blocks remain preserved as authored
  - Integrated node-field merge into `build_effective_assembly` prior to value-resolution pass.
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.8 completed.
  - Finalized `build_effective_assembly(assembly_ir)` as the orchestration pipeline:
    - resolve uses
    - resolve node `using` targets
    - merge node inherited/default fields
    - resolve ValueIR references in node blocks and assembly maps
    - resolve graph directive references/params
    - construct final `EffectiveAssemblyIR`
  - Updated output semantics:
    - `overrides_applied=True` on final effective assembly output
    - graph directive references are canonicalized through resolution context
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.9 completed.
  - Added `propagate_metadata(assembly_ir, persona_fields, cluster_fields) -> dict`.
  - Implemented metadata precedence:
    - persona/cluster propagated metadata (rule-filtered)
    - assembly metadata overrides persona/cluster
    - node metadata overrides all
  - Implemented metadata propagation rule handling from persona/cluster fields via
    `metadata_propagation` map support (`enabled`, `include/fields`, `exclude`).
  - Integrated propagation into `build_effective_assembly`:
    - propagated metadata attached to node `generic_blocks["metadata"]`
    - node metadata aggregated into assembly metadata as `graph_metadata`
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.10 completed.
  - Added structured Effective IR error hierarchy in `chord/ir/effective_builder.py`:
    - `EffectiveIRError`
    - `ReferenceResolutionError`
    - `OverrideResolutionError`
    - `AliasResolutionError`
    - `MetadataPropagationError`
  - Mapped concrete resolver exceptions onto the new hierarchy:
    - alias conflicts/unknown alias -> alias-resolution branch
    - unknown/invalid reference paths -> reference-resolution branch
    - override target/field-type conflicts -> override-resolution branch
  - Surfaced metadata propagation conflicts:
    - include/exclude key overlap now raises `MetadataPropagationError` with actionable message
  - Added/updated tests in `tests/unit/test_ir_effective_builder.py`.
- 2026-03-27: Task 4.11 completed.
  - Added reusable end-to-end fixtures in `tests/unit/effective_ir_fixtures.py`:
    - happy-path full-resolution fixture
    - metadata conflict fixture
  - Added end-to-end Effective IR tests in `tests/unit/test_ir_effective_builder_e2e.py`:
    - validates fully resolved `EffectiveAssemblyIR` output across uses, node `using`,
      inherited node defaults, reference canonicalization, and metadata propagation
    - validates structured metadata conflict surfacing via `MetadataPropagationError`
  - Integrated fixture tests into full IR-focused test suite.
