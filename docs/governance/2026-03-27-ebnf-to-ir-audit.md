# Restored from Fugue Archive

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Source: archive/fugue_docs/audits/2026-03-27-ebnf-to-ir-audit.md

# EBNF to IR Audit

Date: 2026-03-27
Context: Chord language parser and IR foundation work
Sources:
- Grammar source of truth: ../spec/chord.ebnf
- IR type definitions: ../chord/ir/types.py

## Purpose
Capture a durable audit of how well current IR entities cover the canonical EBNF grammar before building AST->IR constructors.

## Summary
Current IR coverage is strong for core declarations and value types, but there are important normalization and fidelity gaps that must be addressed in the IR builder contract.

## Areas with Good Coverage
- Top-level semantic IR entities exist:
  - AssemblyIR
  - PersonaIR
  - ClusterIR
- Effective/runtime entities exist:
  - PersonaEffectiveIR
  - ClusterEffectiveIR
  - EffectiveAssemblyIR
- Value hierarchy exists:
  - ValueIR, StringIR, NumberIR, BooleanIR, NullIR
  - ListIR, MapIR, ReferenceIR, InterpolatedStringIR, HeredocIR
- Graph and composition entities exist:
  - UseIR, NodeIR, GraphIR, EdgeIR
  - GraphDirectiveIR, EventRouteIR, ErrorRouteIR
  - OverrideIR, HookIR, SignalIR

## Audit Findings (Gaps / Risks)

### 1) Missing root file container IR
**STATUS: RESOLVED in Task 2.1**

EBNF has:
- ChordFile ::= { TopLevelDecl }

Solution:
- ChordFileIR now defined in chord/ir/types.py with three fields:
  - personas: dict[str, PersonaIR]
  - clusters: dict[str, ClusterIR]
  - assemblies: dict[str, AssemblyIR]
- IRBuilder.build_file_ir() produces ChordFileIR as primary entrypoint

Impact:
- ✅ Root container is now explicit and type-safe
- ✅ Builder API clarity is maximized

### 2) Persona/Cluster declaration kind is not explicit
**STATUS: RESOLVED in Task 2.5**

EBNF distinguishes:
- cognition declarations
- config declarations

Solution:
- Updated `PersonaIR` to: `name`, `version`, `cognition`, `config`
- Updated `ClusterIR` to: `name`, `version`, `cognition`, `config`
- Implemented `IRBuilder.build_persona_ir()` and `IRBuilder.build_cluster_ir()`
- Added `build_persona_fields()` and `build_cluster_fields()` helpers
- Builder preserves declaration type by populating only the matching field map

Impact:
- ✅ Cognition/config distinction is explicit in IR shape
- ✅ No early merge is performed (deferred to Effective IR)

### 3) MapEntry structural forms are richer than MapIR
**STATUS: ACCEPTED BY DESIGN (NON-BLOCKER)**

EBNF MapEntry supports multiple forms, including:
- key/value
- dotted keys
- reference-related forms
- arrow forms

Current IR:
- MapIR(entries: dict[str, ValueIR])

Decision:
- IR is semantic, not syntactic.
- Ordering is intentionally not preserved.
- Duplicate keys intentionally collapse (last one wins).
- Arrow/dotted/reference key forms are intentionally normalized.

Impact:
- ✅ Accepted and correct for Chord IR design
- ✅ Not a blocker and no IR change required

### 4) Interpolation format metadata is not represented
**STATUS: RESOLVED in Task 2.2**

EBNF supports interpolation format spec:
- ${ reference : formatSpec }

Solution:
- Added InterpolationIR dataclass to chord/ir/types.py with fields:
  - reference: ReferenceIR
  - format: str | None
- Updated InterpolatedStringIR to use `list[str | InterpolationIR]` instead of `list[str | ReferenceIR]`
- IRBuilder.convert_string() extracts interpolations with format specs
  - `${foo.bar:json}` → format "json"
  - `${foo.bar}` → format None
  - `{{foo.bar}}` → format None

Impact:
- ✅ Format metadata is now fully preserved in IR
- ✅ InterpolatedStringIR parts are semantically richer

### 5) Routing semantics are normalized in IR but generic in grammar
Current IR has:
- EventRouteIR
- ErrorRouteIR

EBNF uses generic graph/map-like directive forms.

Risk:
- Builder must infer semantics by directive naming and structure.

### 6) GraphDirectiveIR is explicit IR, generic grammar
EBNF graph directive is generic:
- Identifier [Reference] Map

IR directive is structured:
- GraphDirectiveIR(name, reference, params)

Risk:
- Correct extraction depends on robust normalization rules.

### 7) Potential dual-source node representation
**STATUS: RESOLVED in Task 2.6**

Current model contains:
- GraphIR.nodes
- AssemblyIR.nodes

EBNF can express nodes via graph block and nodes block patterns.

Solution:
- Implemented `IRBuilder.build_assembly_ir()` merge policy for graph+nodes sources
- Added `_build_nodes_block()` and `_merge_assembly_nodes()` helpers
- Node IDs are merged into one canonical map
- Duplicate node IDs across graph and nodes blocks raise `ValueError`

Impact:
- ✅ Deterministic merge policy is now implemented
- ✅ Duplicate IDs are detected early in builder stage

## Canonical Decisions Already Confirmed
- IR types live in ../chord/ir/types.py.
- **ChordFileIR is the root container, produced by IRBuilder.build_file_ir()** (gap #1 resolved)
- No RoutingIR type; routing remains dict[str, ValueIR].
- NodeIR.using remains str | NameVersionRef.
- Preserve canonical shapes for ReferenceIR, InterpolatedStringIR, HeredocIR.
- Dataclasses are not frozen; JSON-friendly lists/dicts are used.

## Recommended Next Step Before Builder
Define a written AST->IR normalization contract covering:
1. Root container strategy (introduce ChordFileIR or builder return contract)
2. Cognition/config provenance retention policy
3. MapEntry normalization policy (especially arrow/dotted forms)
4. Interpolation format handling policy
5. Graph directive to EventRouteIR/ErrorRouteIR extraction rules
6. Node merge precedence if represented in more than one assembly structure

## Task 2: AST→IR Builder Implementation Progress

**Status: In Progress**

**Normalization Contract Reference:**
- See: conversation_history/2026-03-27-ir-builder-normalisation-contract.md
- This contract defines all normalization rules and separation-of-concerns boundaries

**Ticket 2.1 Completed:**
- ✅ Added ChordFileIR to chord/ir/types.py (resolves audit gap #1)
- ✅ Created chord/ir/builder.py with IRBuilder class skeleton
- ✅ Defined public entrypoints: build_file_ir, build_persona_ir, build_cluster_ir, build_assembly_ir
- ✅ Added private helper stubs for all normalization patterns (gaps #3-8)

**Ticket 2.2 Completed:**
- ✅ Added InterpolationIR dataclass to chord/ir/types.py (resolves audit gap #4)
- ✅ Updated InterpolatedStringIR to use `list[str | InterpolationIR]`
- ✅ Implemented convert_value() dispatcher for all ValueIR types
- ✅ Implemented all value type converters:
  - convert_string() - plain strings + interpolation extraction
  - convert_number() - int/float handling
  - convert_boolean() - bool handling
  - convert_null() - None handling
  - convert_list() - recursive list conversion
  - convert_map() - dict to MapIR with arrow form normalization
  - convert_reference() - dotted path parsing
  - convert_heredoc() - HeredocIR with full structure preservation
- ✅ Extracted interpolations with format specs: ${ref:format}, ${ref}, {{ref}}
- ✅ Implemented helper methods for reference parsing and interpolation detection
- ✅ Created 20 unit tests in chord/test_ir_builder.py - all passing

**Ticket 2.3 Completed:**
- ✅ Implemented build_node_ir() orchestrator for NodeIR conversion
- ✅ Implemented all node block builders:
  - build_node_args() through build_node_memory() - map blocks
  - build_node_generic_blocks() - unknown block collection
  - build_node_hooks() - HookIR dict construction
  - build_node_signals() - SignalIR dict construction
- ✅ Implemented _normalize_using() for using field (str | NameWithVersion)
- ✅ Supports all NodeIR fields: args, routing, providers, models, execution, memory, generic_blocks, hooks, signals
- ✅ Created 16 unit tests in chord/test_ir_node_builder.py - all passing
- ✅ Total: 36 tests passing (20 value + 16 node)

**Gap Coverage Map (by Task 2 ticket):**
1. ✅ Gap #1 (root container) - RESOLVED via ChordFileIR in 2.1
2. ⏳ Gap #2 (declaration kind) - Will be addressed in persona/cluster builders (Task 2.4)
3. ⏳ Gap #3 (MapEntry forms) - Will be addressed in map normalization (Task 2.2 partial, refined in 2.4+)
4. ✅ Gap #4 (interpolation format) - RESOLVED in 2.2 via InterpolationIR
5. ⏳ Gap #5 (routing semantics) - Will be addressed in directive typing (Task 2.5)
6. ⏳ Gap #6 (GraphDirectiveIR extraction) - Will be addressed in directive typing (Task 2.5)
7. ⏳ Gap #7 (node dual-source) - Will be addressed in assembly builder (Task 2.5+)

**Next Ticket:** Task 2.4 - Implement persona/cluster builders with cognition/config fields


---

## Task 2.4: Graph IR Builder Implementation Progress

**Status: Completed**

**Ticket 2.4 Completed:**
- ✅ Implemented build_graph_ir() orchestrator for GraphIR conversion
- ✅ Implemented all graph builders:
  - build_edge_ir() - EdgeIR construction
  - build_graph_directive_ir() - GraphDirectiveIR with optional reference
  - build_event_route_ir() - EventRouteIR typing for "on event.*" directives
  - build_error_route_ir() - ErrorRouteIR typing for "on_error" directives
- ✅ Implemented directive typing logic per contract section 7:
  - Directives named "on event.*" → EventRouteIR
  - Directives named "on_error" → ErrorRouteIR
  - All others → GraphDirectiveIR
- ✅ Supports mixed graph items: edges, nodes, directives all in single list
- ✅ Created 25 unit tests in chord/test_ir_graph_builder.py - all passing
- ✅ Total: 61 tests passing (20 value + 16 node + 25 graph)

**Gaps Resolved in Task 2.4:**
- ✅ Gap #5 (routing semantics) - RESOLVED via EventRouteIR/ErrorRouteIR typing
- ✅ Gap #6 (GraphDirectiveIR extraction) - RESOLVED via directive parsing and reference extraction

**Remaining gaps:**
- ✅ Gap #2 (declaration kind) - RESOLVED in Task 2.5 via cognition/config fields
- ⏳ Gap #3 (MapEntry forms) - Already handled in Task 2.2 (arrow forms normalized)
- ✅ Gap #7 (node dual-source) - RESOLVED in Task 2.6 via deterministic merge+duplicate detection

**Next Ticket:** Task 2.7 - Implement build_file_ir orchestrator

---

## Task 2.5: Persona and Cluster Builder Skeletons

**Status: Completed**

**Ticket 2.5 Completed:**
- ✅ Implemented `build_persona_ir()` with declaration-kind-aware population
- ✅ Implemented `build_cluster_ir()` with declaration-kind-aware population
- ✅ Implemented `build_persona_fields()` and `build_cluster_fields()`
- ✅ Preserved cognition/config distinction and deferred merge semantics
- ✅ Added unit tests in `tests/unit/test_ir_persona_cluster_builder.py`
- ✅ Total test count now 67 passing (61 previous + 6 new)

---

## Task 2.6: Assembly Builder Skeleton

**Status: Completed**

**Ticket 2.6 Completed:**
- ✅ Implemented `build_assembly_ir()`
- ✅ Implemented helper methods:
  - `build_assembly_uses()`
  - `build_assembly_overrides()`
  - `build_assembly_memory()`
  - `build_assembly_hooks()`
  - `build_assembly_signals()`
  - `build_assembly_metadata()`
- ✅ Added node merge helpers with duplicate detection:
  - `_build_nodes_block()`
  - `_merge_assembly_nodes()`
- ✅ Preserved uses without resolution
- ✅ Parsed overrides without application
- ✅ Added unit tests in `tests/unit/test_ir_assembly_builder.py`

---

## Task 2.7: Shared Utility Methods

**Status: Completed**

**Ticket 2.7 Completed:**
- ✅ Implemented shared utility helpers in IRBuilder:
  - `get_identifier()`
  - `get_name_version()`
  - `get_optional_block()`
  - `map_fields()`
  - `list_values()`
- ✅ Refactored existing builder paths to use shared helpers:
  - persona/cluster/assembly name-version extraction
  - repetitive map conversions across node/assembly blocks
  - list conversion path in `convert_value()`
- ✅ Added unit tests in `tests/unit/test_ir_builder_utils.py`
- ✅ Total test count now 82 passing

---

## Task 2.8: Debug Logging Hooks

**Status: Completed**

**Ticket 2.8 Completed:**
- ✅ Added `IRBuilder.log(message: str)`
- ✅ Routed sparse debug messages through `self.log(...)`
- ✅ Kept logging minimal in core conversion paths

---

## Post-Task 2 Reassessment (Audit Concerns)

### Gap Coverage Status
- ✅ Gap #1 Root container IR type exists (`ChordFileIR`)
- ✅ Gap #2 Persona/Cluster declaration kind preserved (`cognition` vs `config`)
- ⚠️ Gap #3 MapEntry structural fidelity remains partially unresolved
  - Arrow form normalization exists
  - Dotted and reference-based keys are flattened
  - Entry ordering and duplicate-key intent are not preserved by design in `MapIR(entries: dict[...])`
- ✅ Gap #4 Interpolation format metadata preserved (`InterpolationIR`)
- ✅ Gap #5 Routing semantics typed (`EventRouteIR` / `ErrorRouteIR`)
- ✅ Gap #6 Graph directive extraction typed (`GraphDirectiveIR` + reference)
- ✅ Gap #7 Graph/nodes dual-source merge implemented with duplicate detection

### Remaining Practical Work Identified
1. File-level orchestration (`build_file_ir`) is now implemented.

---

## Task 2.11: Structured Heredoc AST Nodes

**Status: Completed**

**Ticket 2.11 Completed:**
- ✅ Parser now emits heredocs as structured AST nodes (not plain strings)
- ✅ Emitted heredoc node fields:
  - `tag` (currently `None` in grammar-emitted token form)
  - `raw` (`False` in current grammar-emitted token form)
  - `terminator`
  - `content`
  - `interpolations` (list of reference AST nodes with `type` + `path`)
- ✅ Added parser test coverage in `tests/unit/test_ast.py`
- ✅ Updated IR builder heredoc conversion to consume parser-provided interpolation reference nodes

---

## Task 2.12: File-Level IR Orchestration

**Status: Completed**

**Completed:**
- ✅ Implemented `IRBuilder.build_file_ir(...)` to collect top-level declarations into `ChordFileIR`
- ✅ Dispatches supported declaration types:
  - `persona_cognition` / `persona_config`
  - `cluster_cognition` / `cluster_config`
  - `assembly`
- ✅ Collates split persona and cluster declarations by `name@version` key while preserving `cognition` vs `config`
- ✅ Stores assemblies by `name@version` key
- ✅ Raises on unknown top-level declaration kinds
- ✅ Added tests in `tests/unit/test_ir_file_builder.py`
- ✅ Total IR unit tests now: 87 passing

---

## Task 2.10: Override AST Emission

**Status: Completed**

**Ticket 2.10 Completed:**
- ✅ Added parser AST emission for assembly override fields:
  - `visitAssemblyOverridesField()`
  - `visitOverridesBlock()`
  - `visitOverrideEntry()`
- ✅ Emitted structured override nodes with fields:
  - `target_kind` (`persona` | `cluster` | `None`)
  - `target_name`
  - `target_version` (optional)
  - `fields` (map AST)
- ✅ Assembly body now includes `{'overrides': [...]}` entries consumable by `IRBuilder.build_assembly_overrides()`
- ✅ Added parser test coverage in `tests/unit/test_ast.py` for all override forms:
  - `Name@Version: { ... }`
  - `persona name { ... }`
  - `cluster name { ... }`
