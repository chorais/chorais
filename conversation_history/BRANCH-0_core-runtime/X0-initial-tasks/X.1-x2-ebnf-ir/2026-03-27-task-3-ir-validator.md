# Task 3: IR Validator

Date: 2026-03-27
Status: In Progress
Owner: AST->IR pipeline workstream

## Purpose
Task 3 is the IR correctness gate between builder output and downstream execution concerns.
This layer validates that built IR is structurally and semantically trustworthy.

## Inputs
- EBNF grammar (spec/chord.ebnf)
- IR types (chord/ir/types.py)
- Normalisation contract (conversation_history/2026-03-27-ir-builder-normalisation-contract.md)
- EBNF->IR audit findings (conversation_history/2026-03-27-ebnf-to-ir-audit.md)
- Task 2 builder output (chord/ir/builder.py)

## Task 3 Scope (Validator Must)
- Validate structural correctness of IR entities
- Validate semantic correctness of declarations and references
- Validate internal consistency across file-level IR
- Validate resolvability preconditions
- Validate execution-safety preconditions (without executing)

## Task 3 Non-Scope (Handled Later)
- Do not apply overrides (Task 4)
- Do not construct Effective IR (Task 4)
- Do not normalize graph execution order (Task 5)

## Working Model
Validator should consume ChordFileIR and produce deterministic validation output:
- pass/fail
- machine-readable issues list
- stable issue codes
- location/context hints where available

## Candidate Validation Domains
1. Top-level declaration integrity
2. Name/version formatting and uniqueness constraints
3. Uses alias integrity and duplicate alias handling
4. Graph consistency (node existence, edge endpoints)
5. Directive payload shape checks
6. Override target admissibility checks (shape-only in Task 3)
7. Hook/signal/memory/metadata schema sanity checks
8. Value-level constraints (reference shape, interpolation references, heredoc shape)

## Ticket Log
- [x] Task 3.1 - IRValidator skeleton
- [x] Task 3.2 - Name + version uniqueness validation
- [x] Task 3.3 - Validate uses blocks in assemblies
- [x] Task 3.4 - Validate NodeIR correctness inside assemblies
- [x] Task 3.5 - Validate graph edges, directives, and routes
- [x] Task 3.6 - Validate override declarations
- [x] Task 3.7 - Validate ValueIR structures recursively
- [x] Task 3.8 - Validate persona/cluster field maps and hook/signal structures
- [x] Task 3.9 - Validate assembly input/output definitions
- [x] Task 3.10 - Add structured IRValidationError types

## Validation Output Contract (Draft)
Use a normalized issue object shape:
- severity: error | warning
- code: string
- message: string
- path: string (logical IR path)
- context: dict[str, Any] | None

## Implementation Notes
- Prefer pure functions where possible for deterministic tests.
- Keep validator independent from override application logic.
- Keep validator independent from execution-order transforms.
- Ensure unit tests cover both valid and invalid IR fixtures.

## Session Append Log
- 2026-03-27: Task 3 artifact created.
- 2026-03-27: Task 3.1 completed.
	- Added `chord/ir/validator.py` with:
		- `IRValidationIssue`
		- `IRValidationError`
		- `IRValidator`
	- Added public entrypoints:
		- `validate_file(file_ir: ChordFileIR)`
		- `validate_persona(persona_ir: PersonaIR)`
		- `validate_cluster(cluster_ir: ClusterIR)`
		- `validate_assembly(assembly_ir: AssemblyIR)`
	- Validator is read-only (no mutation), does not resolve references, and does not apply overrides.
	- Added tests: `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.2 completed.
	- Added file-level uniqueness checks for `(name, version)` per top-level category:
		- personas
		- clusters
		- assemblies
	- Duplicate handling is case-sensitive (matches grammar behavior).
	- Duplicate issue codes:
		- `file.personas.duplicate_name_version`
		- `file.clusters.duplicate_name_version`
		- `file.assemblies.duplicate_name_version`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.3 completed.
	- Added uses validation for each `UseIR` inside assemblies.
	- Enforced rules:
		- kind must be `persona` or `cluster`
		- referenced name must exist in file declarations for that kind
		- referenced version must exist for the referenced name
		- alias must be unique within the assembly
	- Added issue codes:
		- `assembly.uses.unknown_kind`
		- `assembly.uses.unknown_target`
		- `assembly.uses.unknown_version`
		- `assembly.uses.duplicate_alias`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.4 completed.
	- Added node-level validation for `AssemblyIR.nodes` inside file-level validation.
	- Enforced rules:
		- node IDs must be unique within an assembly (based on `NodeIR.id`)
		- `NodeIR.using` must resolve to a valid assembly use alias, or a valid `NameVersionRef` in file declarations
		- known node value blocks (`args`, `routing`, `providers`, `models`, `execution`, `memory`) must be `dict[str, ValueIR]`
		- generic block names must not collide with known block names
	- Added issue codes:
		- `assembly.nodes.duplicate_node_id`
		- `assembly.nodes.unknown_using_reference`
		- `assembly.nodes.invalid_block_type`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.5 completed.
	- Added graph structure validation for assemblies.
	- Enforced rules:
		- edges: source and target must reference known node IDs
		- event routes: event must be non-empty and target must reference known node ID
		- error routes: source must be `any` or known node ID; target must reference known node ID
		- directives: name must be valid identifier; params must be `dict[str, ValueIR]`
		- self-edges are allowed
	- Added issue codes:
		- `assembly.graph.edges.unknown_node`
		- `assembly.graph.event_routes.unknown_node`
		- `assembly.graph.event_routes.invalid_structure`
		- `assembly.graph.error_routes.unknown_node`
		- `assembly.graph.directives.invalid_structure`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.6 completed.
	- Added override target validation for each `OverrideIR` in assemblies.
	- Enforced rules:
		- `target_kind == persona`: target persona must exist; version must match if provided
		- `target_kind == cluster`: target cluster must exist; version must match if provided
		- `target_kind is None`: treated as NameWithVersion and resolved across persona/cluster declarations
		- untyped overrides with matching persona and cluster target are flagged as ambiguous
	- Added issue codes:
		- `assembly.overrides.unknown_target`
		- `assembly.overrides.unknown_version`
		- `assembly.overrides.ambiguous_target`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.7 completed.
	- Added recursive ValueIR validation across file-level IR Value-bearing fields.
	- Enforced rules:
		- `StringIR.value` must be string
		- `NumberIR.value` must be int/float (bool rejected)
		- `BooleanIR.value` must be bool
		- `ListIR.items` must be list of ValueIR
		- `MapIR.entries` must be `dict[str, ValueIR]`
		- `ReferenceIR.path` must be `list[str]`
		- `InterpolatedStringIR.parts` must be `list[str | InterpolationIR]`
		- `InterpolationIR.format` must be string or None
		- `HeredocIR` fields and interpolations must have valid types
	- Added issue codes:
		- `value.invalid_type`
		- `value.invalid_interpolation_structure`
		- `value.invalid_reference_path`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.8 completed.
	- Added explicit validation coverage for persona/cluster cognition/config value maps.
	- Unknown cognition/config field names remain allowed (extensible schema).
	- Added deeper hook/signal structure validation for assembly and node scopes.
	- Enforced rules:
		- cognition/config fields must be valid `ValueIR`
		- hook objects must be valid `HookIR` with non-empty name and `dict[str, ValueIR]` body
		- signal objects must be valid `SignalIR` with non-empty name and string description
		- assembly/node memory maps continue recursive ValueIR validation
	- Added issue codes:
		- `value.invalid_type` (for invalid ValueIR payloads)
		- `ir.hook_signal.invalid_structure`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.9 completed.
	- Added assembly input/output validation hooks at file level.
	- Enforced rules:
		- inputs remain validated recursively as `ValueIR`
		- outputs must be `ReferenceIR` values with `path` shape `[node, field, ...]`
		- output reference source node must exist in assembly node IDs
		- output field-level existence validation is deferred to Task 5
	- Added issue codes:
		- `assembly.outputs.unknown_source_node`
		- `assembly.outputs.invalid_reference_structure`
	- Added/updated tests in `tests/unit/test_ir_validator.py`.
- 2026-03-27: Task 3.10 completed.
	- Added structured validation exception hierarchy in `chord/ir/validator.py`:
		- `IRValidationError`
		- `DuplicateIdentifierError`
		- `UnknownReferenceError`
		- `InvalidValueError`
		- `InvalidGraphError`
		- `InvalidOverrideError`
		- `InvalidStructureError`
	- Added centralized error classification so all validator raise paths emit typed exceptions.
	- Validator methods preserve machine-readable `issues` payload while raising typed exceptions.
	- Added tests asserting typed exceptions for duplicate ID, unknown reference, invalid value, invalid graph, and invalid override scenarios.
