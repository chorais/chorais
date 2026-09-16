# Branch 0 - Task 9: Minor Chord and Expansions (Baseline)

Date: March 28, 2026
Status: Tickets 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, and 9.9 complete

## Task Purpose
Implement the Minor Chord profile and Expansion System as foundational language/runtime capabilities for the next Chorus phase.

## Input Status
- Ticket preamble: received and integrated.
- Ticket list: pending from user.

## Read-Only Starting Design Breakdown (From Preamble)

This section is intentionally read-only baseline context and records the agreed start-state design before ticket execution. It will be compared against end-state implementation for recommendations and gap analysis.

### Baseline Specification Snapshot
- Task 9 introduces two core capabilities:
  - Minor Chord: constrained minimal language profile for lightweight personas, clusters, and assemblies.
  - Expansion System: new top-level artifact (`expansion >`) for declarative, composable, versioned operational overlays and Minor -> Major upgrade.
- Language pipeline impact is explicit and mandatory:
  - EBNF change.
  - Grammar regeneration.
  - AST updates.
  - IR and Effective IR updates.
- End-to-end objective:
  - Keep Chorus Chord-native for epistemic + operational semantics.
  - Remove reliance on external YAML-style config fragmentation.

### Baseline Motivation
- Chord currently lacks first-class Chord-native operational defaults/overrides and upgrade semantics.
- Required native capabilities include:
  - operational defaults
  - provider configuration
  - memory/safety/cognition defaults
  - execution flags
  - enterprise/workspace/developer override layers
  - Minor -> Major expansion
  - toolchain/pipeline composition
- Task 9 resolves this by combining Minor profile + Expansion artifacts + deterministic IR expansion + emitter support.

### Baseline Architecture

1. Minor Chord (profile `minor`)
- Enforced minimal subset via validator.
- Minor artifacts intentionally omit operational details and rely on expansions for full execution shape.

2. Expansion Artifacts (`expansion >`)
- New top-level declaration form:
  - `expansion > <category> <Name>@<version> { ... uses { ... } }`
- Supported categories:
  - providers
  - memory
  - safety
  - cognition
  - persona
  - cluster
  - assembly
  - composition
  - general
- Layer precedence baseline:
  - workspace > plugins > standard_library

3. Expansion Engine (IR -> IR)
- Deterministic merge semantics applying expansions onto Effective IR.

4. Minor -> Major Upgrade Pipeline
- Baseline pipeline target:
  - Parse -> IR -> Effective IR -> Expansion IR -> Expanded IR -> Emit Full Chord 

5. ChordEmitter
- Canonical mode: deterministic, machine-friendly output.
- Developer mode: readable, scaffolded, commented output.

### Baseline Task 9 Scope
- Minor profile semantics.
- Expansion grammar.
- Expansion IR.
- Expansion engine.
- Expansion layering.
- Minor validator.
- Minor -> Major upgrade.
- ChordEmitter.
- Regression suite for Minor + Expansion.

### Baseline Risks to Compare Later
- Pipeline drift: grammar accepts constructs that AST/IR/Effective IR cannot represent.
- Merge nondeterminism in expansion engine and layer precedence behavior.
- Profile leakage where `minor` constraints are not consistently enforced.
- Emitter divergence where canonical/developer outputs are inconsistent with Expanded IR.
- Documentation/ledger drift from implemented semantics.

### Final Comparison Template (for End-of-Task Recommendations)
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Ledger (Task 9)

Use one section per ticket as it arrives.

### 9.1 - Minor Profile Semantics (Detailed Ticket)
Status: Completed

Goal coverage:
- Added `profile` as first-class metadata on top-level IR types with optional semantics (`minor` | `major` | `None`).
- Enabled profile declaration syntax across persona, cluster, and assembly declarations.
- Enforced Minor profile constraints through post-IR validation pass (without integrating expansions in this ticket).
- Preserved profile metadata into Effective IR objects.

Implementation summary:
- Grammar/spec updates:
  - Added `ProfileField` to `spec/chord.ebnf` and wired into persona/cluster/assembly field rules.
  - Updated `scripts/generate_chord_g4_from_spec.py` template for `profile` parser rule and lexer token.
  - Regenerated grammar/parser artifacts via `scripts/rebuild_chord_parser.sh`.
- AST/IR pipeline updates:
  - Added profile extraction visitor in `chord/parser/ast.py`.
  - Added profile plumbing in `chord/ir/builder.py` for personas, clusters, and assemblies.
  - Added `profile` fields in `chord/ir/types.py` for:
    - `PersonaIR`, `ClusterIR`, `AssemblyIR`
    - `PersonaEffectiveIR`, `ClusterEffectiveIR`, `EffectiveAssemblyIR`
  - Preserved profile through effective builds in `chord/ir/effective_builder.py`.
- Minor semantics validator updates:
  - Added typed error `MinorProfileValidationError`.
  - Added profile literal validation (`minor` | `major` | `None`).
  - Added post-IR minor checks for disallowed constructs in personas/clusters/assemblies.
  - Kept expansion integration explicitly out-of-scope for 9.1.

Validation:
- Added parser coverage for profile field extraction:
  - `tests/unit/test_ast.py`
- Added dedicated minor semantics regression module:
  - `tests/unit/test_minor_profile_semantics.py`
  - Covers:
    - valid minor persona
    - invalid minor persona
    - valid minor cluster
    - invalid minor cluster
    - valid minor assembly
    - invalid minor assembly
- Focused suites passed.
- Full unit suite passed (`607` tests).

Notes:
- Constraint applied: current `chord.ebnf` already supports most Minor language surface, so changes were minimized to profile syntax and validator semantics.
- Expansion language/spec integration is intentionally deferred to later Task 9 tickets.

Template:
### 9.x - <Ticket Title>
Status: Not started

Goal coverage:
- 

Implementation summary:
- 

Validation:
- 

Notes:
- 

### 9.3 - Expansion Grammar and Runtime Integration
Status: Completed

Goal coverage:
- Added first-class `expansion >` grammar support with category + body + `uses` semantics.
- Integrated expansion declarations through AST -> IR -> validator -> stdlib loader.
- Extended stdlib namespace discovery/resolution and import graph participation for expansions.

Implementation summary:
- Grammar/spec/parser pipeline:
  - Added expansion grammar rules in `spec/chord.ebnf` and grammar generator updates in `scripts/generate_chord_g4_from_spec.py`.
  - Regenerated parser artifacts in `chord/parser/generated`.
- AST/IR pipeline:
  - Added expansion visitors in `chord/parser/ast.py` (`visitExpansionDecl`, expansion body/uses/category visitors).
  - Added `ExpansionIR` and `ExpansionDependencyIR` in `chord/ir/types.py`.
  - Added expansion build path and file-level expansion collation in `chord/ir/builder.py`.
  - Added expansion validation entrypoints in `chord/ir/validator.py`.
- Loader/namespace/runtime plumbing:
  - Added expansion registry support and load flows in `chord/stdlib/loader.py` for stdlib, plugins, and workspace.
  - Added expansion category/path/identity/policy checks in loader.
  - Extended stdlib discovery and namespace resolution to include expansion trees.
  - Extended import graph extraction/resolution in `chord/stdlib/import_graph.py` so expansions can be sources and targets.

Validation:
- Added/updated tests:
  - `tests/unit/test_stdlib_loader.py`:
    - expansion namespace resolution coverage
    - discovery tuple kind coverage includes expansion
  - `tests/unit/test_stdlib_import_graph.py`:
    - expansion node discovery
    - expansion `uses` dependency edge resolution
- Ran focused suites:
  - `python -m unittest tests.unit.test_stdlib_loader tests.unit.test_stdlib_import_graph`
- Ran full unit suite:
  - `python -m unittest discover -s tests/unit`
  - Result: `610` tests passing.

Notes:
- Ticket 9.2 was completed after 9.3 per requested ordering.
- Existing parser diagnostic noise in some tests remains unchanged and non-failing.

### 9.2 - Minor Validator (Detailed Ticket)
Status: Completed

Goal coverage:
- Introduced a dedicated minor validator module with explicit entrypoint `validate_minor(ir)`.
- Added typed minor validation errors for disallowed constructs, invalid imports, and advanced feature usage.
- Integrated minor validation into the IR pipeline to run after core IR validation and before effective IR construction paths.

Implementation summary:
- New validation module:
  - Added `chord/validation/minor_validator.py`.
  - Added `chord/validation/__init__.py` exports.
- New error taxonomy in dedicated module:
  - `MinorProfileError`
  - `MinorDisallowedConstructError`
  - `MinorInvalidImportError`
  - `MinorAdvancedFeatureError`
- Validation entrypoint:
  - Added `validate_minor(ir: ChordFileIR) -> None`.
- Pipeline integration:
  - Updated `chord/ir/validator.py` to invoke `validate_minor(file_ir)` only after base IR validation checks pass.
  - Removed legacy inline minor-error coupling from `IRValidator` so dedicated typed minor errors are emitted by the new module.

Validation:
- Updated regression tests in `tests/unit/test_minor_profile_semantics.py` to assert:
  - disallowed provider config
  - disallowed tool usage
  - disallowed pipe usage
  - disallowed imports
  - disallowed cognition fields
  - disallowed memory fields
  - disallowed safety fields
  - allowed minor artifacts pass
  - full/major artifacts remain unaffected
- Focused suites passed:
  - `python -m unittest tests.unit.test_minor_profile_semantics tests.unit.test_ir_validator`
- Full unit suite passed:
  - `python -m unittest discover -s tests/unit`
  - Result: `617` tests passing.

Notes:
- Some ticket examples (for style/tone/persona_traits/provider/safety in parse text) are currently not directly representable via the present grammar surface, so regression assertions are implemented at IR level for deterministic validator coverage.
- Cross-reference: see `conversation_history/detected_concerns_todo.md` entry `DC-2` for follow-up grammar alignment tracking.

### 9.4 - Expansion IR
Status: Completed

Goal coverage:
- Consolidated typed Expansion IR support for category/name/version/fields/uses in the existing IR model.
- Tightened IR builder and validator integration for expansion category correctness.
- Confirmed loader/registry/import-graph/effective-builder expansion participation with explicit regression coverage.

Implementation summary:
- IR types and builder:
  - Kept `ExpansionIR`/`ExpansionDependencyIR` in `chord/ir/types.py` as canonical representation.
  - Added explicit expansion category validation in `chord/ir/builder.py` for both declaration category and `uses` dependency categories.
- Validator typing:
  - Added `ExpansionCategoryValidationError` in `chord/ir/validator.py`.
  - Mapped expansion category issue codes to typed category validation error.
- Effective IR handoff:
  - Added `EffectiveIRBuilder.get_expansions()` in `chord/ir/effective_builder.py` to preserve expansion IR for deterministic downstream merge stages.
- Task history linkage:
  - Added cross-reference from Ticket 9.2 notes to `DC-2` in concerns backlog.

Validation:
- Added parser test coverage for expansion declaration + `uses` shape:
  - `tests/unit/test_ast.py`
- Added IR builder coverage for expansion construction and invalid category rejection:
  - `tests/unit/test_ir_builder.py`
- Added typed validator coverage for invalid expansion categories:
  - `tests/unit/test_ir_validator.py`
- Added import graph cycle coverage for expansion-only cycles:
  - `tests/unit/test_stdlib_import_graph.py`
- Added plugin/workspace expansion loader and namespace lock coverage:
  - `tests/unit/test_stdlib_plugin_loader.py`
- Added effective builder expansion preservation coverage:
  - `tests/unit/test_ir_effective_builder.py`
- Full unit suite passed:
  - `python -m unittest discover -s tests/unit`
  - Result: `627` tests passing.

### 9.5 - Expansion Engine (IR -> IR Merge)
Status: Completed

Goal coverage:
- Implemented deterministic Expansion Engine for IR -> IR merge semantics.
- Added composition support (`uses` dependencies), precedence handling, cycle detection, and typed merge diagnostics.
- Integrated practical Effective IR usage path via direct `apply_expansions(effective_ir, registry)` flow and tests.

Implementation summary:
- New module and API:
  - Added `chord/expansion/engine.py`.
  - Added `chord/expansion/__init__.py` exports.
  - Exposed `apply_expansions(ir: BaseIR, registry: Registry) -> ExpandedIR`.
- Resolution + precedence:
  - Applicable categories are selected per target IR kind (persona/cluster/assembly).
  - Registry expansion sources are precedence-ranked (`workspace > plugins > standard_library`).
  - Deterministic ordering: low precedence first, high precedence last.
- Merge semantics:
  - Scalars: child override.
  - Maps: recursive deep merge + `_remove` support for key removal.
  - Lists: extend + deduplicate.
  - Lists with remove semantics: `_remove` + `_extend` overlay map support.
  - Nested structures: recursively merged through `ValueIR` semantics.
- Composition and graph safety:
  - Expansion dependencies resolved through `ExpansionIR.uses`.
  - DFS-based topological dependency ordering.
  - Cycle detection raises typed `ExpansionCycleError`.
- Typed errors:
  - `ExpansionMergeError`
  - `ExpansionCycleError`
  - `ExpansionCategoryError`
  - `ExpansionPrecedenceError`

Validation:
- Added dedicated expansion engine regression suite:
  - `tests/unit/test_expansion_engine.py`
  - Covers:
    - scalar merge
    - map merge
    - list merge
    - nested merge
    - remove semantics
    - precedence
    - composition
    - cycles
    - invalid categories
    - determinism
    - effective IR integration usage
- Focused suites passed.
- Full unit suite passed:
  - `python -m unittest discover -s tests/unit`
  - Result: `639` tests passing.

### 9.6 - Expansion Layering (Workspace > Plugins > Stdlib)
Status: Completed

Goal coverage:
- Implemented deterministic layered expansion discovery and registration precedence across standard library, plugins, and workspace trees.
- Enforced namespace locking semantics for stdlib and plugin-locked expansion namespaces.
- Added explicit expansion category/path validation and typed expansion-layering errors.
- Preserved import-graph and expansion engine compatibility with layered expansion discovery.

Implementation summary:
- Loader changes (`chord/stdlib/loader.py`):
  - Added typed expansion-layering errors:
    - `ExpansionNamespaceProtectedError`
    - `ExpansionShadowingError`
    - `ExpansionLoadOrderError` (base for plugin/workspace load order)
    - `ExpansionCategoryEnforcementError`
  - Added expansion path/category validation:
    - unknown expansion category directories now fail fast with typed error
    - invalid expansion path shape, namespace segments, and version directory format now fail with typed error
  - Added plugin namespace lock support:
    - `namespace_locked: true` in expansion fields marks expansion namespace as plugin-locked in registry state
  - Added workspace-over-plugin expansion override behavior:
    - workspace expansion with same key as plugin now overrides plugin expansion
    - workspace override is blocked for plugin-locked namespaces
    - stdlib expansion namespaces remain protected from plugin/workspace override
  - Added registry helper `replace_expansion(...)` and lock tracking set for plugin-locked namespaces.

Validation:
- Expanded loader matrix in `tests/unit/test_stdlib_plugin_loader.py`:
  - workspace overriding plugin expansion succeeds
  - workspace overriding plugin-locked namespace fails with typed protected error
  - invalid expansion category directory fails with typed enforcement error
  - invalid expansion version directory fails with typed enforcement error
  - invalid expansion namespace segment fails with typed enforcement error
  - existing precedence/namespace-lock regression cases remain green
- Ran focused suites:
  - `python -m unittest tests.unit.test_stdlib_plugin_loader -v`
  - `python -m unittest tests.unit.test_expansion_engine tests.unit.test_stdlib_import_graph tests.unit.test_stdlib_loader -v`
- Ran full unit suite:
  - `python -m unittest discover -s tests/unit`
  - Result: `644` tests passing.

### 9.7 - Minor -> Major Upgrade Pipeline
Status: Completed

Goal coverage:
- Added deterministic programmatic upgrade pipeline from minor source IR to expanded major Effective IR for persona/cluster/assembly targets.
- Enforced pipeline stage order: minor profile check -> validation -> effective IR build -> expansion apply -> expanded major IR output.
- Added typed upgrade errors for profile, expansion, and emitter phases.
- Wired canonical emitter validation back into the upgrade path so successful upgrades are guaranteed emit-ready.

Implementation summary:
- New module/package:
  - `chord/upgrade/minor_to_major.py`
  - `chord/upgrade/__init__.py`
- API:
  - `upgrade_minor_to_major(ir, registry) -> BaseIR`
  - Accepts minor `PersonaIR`, `ClusterIR`, `AssemblyIR`, or single-target `ChordFileIR`.
  - Returns expanded Effective IR with profile promoted to `major`.
- Pipeline internals:
  - Validates minor artifact through `IRValidator` (which invokes minor validator).
  - Builds effective IR via `EffectiveIRBuilder`.
  - Applies layered expansions via `apply_expansions` (workspace > plugins > stdlib).
  - Enforces typed expansion failure wrapping (`MinorChordUpgradeExpansionError`).
  - Calls canonical emitter before returning so emitter failures surface as `MinorChordUpgradeEmitterError`.

Integration after Ticket 9.8:
- `emit_major_chord_canonical(...)` now delegates to the canonical emitter implementation.
- Upgrade regressions now assert successful canonical output and deterministic emitted text.

Validation:
- Added dedicated upgrade regression suite:
  - `tests/unit/test_minor_to_major_upgrade.py`
  - Covers:
    - minimal persona upgrade
    - minimal cluster upgrade
    - minimal assembly upgrade
    - expansion application
    - workspace precedence over plugin/stdlib
    - plugin precedence over stdlib
    - stdlib defaults
    - non-minor profile rejection
    - missing expansion rejection
    - merge failure typed rejection
    - deterministic repeated upgrades
    - canonical emitter success
    - canonical emitter failure rewrap
- Focused suite passed:
  - `python -m unittest tests.unit.test_minor_to_major_upgrade -v`
  - Result: `12` tests passing.

### 9.8 - ChordEmitter (Canonical + Developer Modes)
Status: Completed

Goal coverage:
- Added stable canonical emitter for IR -> `.chord` conversion.
- Added developer-oriented emitter with readable spacing and scaffold comments.
- Added support for persona, cluster, assembly, expansion, and file-level IR emission.
- Wired canonical emitter into Minor -> Major upgrade validation path.

Implementation summary:
- New emitter package:
  - `chord/emitter/common.py`
  - `chord/emitter/canonical.py`
  - `chord/emitter/developer.py`
  - `chord/emitter/__init__.py`
- Public APIs:
  - `emit_canonical(ir) -> str`
  - `emit_developer(ir) -> str`
- Canonical mode behavior:
  - deterministic field ordering
  - fixed top-level section ordering
  - no comments
  - minimal whitespace
  - internal assembly metadata field `graph_metadata` omitted from syntax output
- Developer mode behavior:
  - section spacing for readability
  - scaffold comments for missing common sections (provider/memory/safety/hooks/signals/metadata)
  - semantic grouping preserved by artifact/block structure
- Typed errors:
  - `EmitterError`
  - `EmitterUnsupportedIRTypeError`
  - `EmitterFormattingError`

Validation:
- Added dedicated emitter regression suite:
  - `tests/unit/test_chord_emitter.py`
  - Covers:
    - canonical deterministic persona emission
    - developer scaffold comments
    - expansion emission with `uses`
    - assembly emission with nodes/uses/graph
    - file-level emission across artifact types
    - unsupported IR type errors
    - invalid value formatting errors
    - canonical parser round-trip for persona
    - canonical parser round-trip for expansion
- Cross-ticket integration validation:
  - `tests/unit/test_minor_to_major_upgrade.py` now asserts canonical emitter success and failure wrapping in upgrade flow.
- Focused suites passed:
  - `python -m unittest tests.unit.test_chord_emitter tests.unit.test_minor_to_major_upgrade tests.unit.test_expansion_engine -v`
  - Result: `33` tests passing.
- Full unit suite passed:
  - `python -m unittest discover -s tests/unit`
  - Result: `665` tests passing.

### 9.9 - Expansion Regression Suite (Detailed Ticket)
Status: Completed

Goal coverage:
- Added a fixture-backed regression suite covering expansion parsing/IR, merge semantics, precedence, namespace locking, import-graph cycle behavior, Minor -> Major upgrade, and emitter output.
- Added fixture directories for valid and invalid expansions plus minimal minor and reference major artifacts.
- Added a CI-invocable regression runner script for the new suite and its related coverage.

Implementation summary:
- Added regression fixtures:
  - `tests/fixtures/expansions/valid/`
  - `tests/fixtures/expansions/invalid/`
  - `tests/fixtures/minor/`
  - `tests/fixtures/major/`
- Added central regression module:
  - `tests/unit/test_expansion_regression_suite.py`
- Added CI-style runner:
  - `scripts/run_expansion_regression_suite.sh`
- Adjusted new fixture expectations to match the current parser and IR shape where scalar fields are presently represented as generic `key` / `value` entries.
- Included explicit matrix coverage for:
  - valid expansion category coverage
  - invalid expansion rejection
  - expansion `uses` extraction
  - merge/remove semantics
  - layered precedence and namespace protection
  - composition and cycle detection
  - fixture-driven minor persona upgrade and emitter determinism

Validation:
- Focused suite passed:
  - `/home/calum/dev/chorus/.venv/bin/python -m unittest tests.unit.test_expansion_regression_suite -v`
  - Result: `11` tests passing.
- CI-style regression script passed:
  - `scripts/run_expansion_regression_suite.sh`
  - Result: `93` tests passing.

Notes:
- Some parser diagnostic noise still appears on known grammar-surface mismatches during negative-fixture and stdlib coverage runs, but the regressions pass deterministically. The backlog note remains tracked in `conversation_history/detected_concerns_todo.md` as `DC-4`.

## Session Log (Task 9)

### 2026-03-28 - Task 9 Baseline Initialization
- Created Task 9 history scaffold.
- Added read-only pre-preamble design baseline.
- Prepared ticket ledger and execution log sections for incremental updates.

### 2026-03-28 - Task 9 Preamble Integrated
- Integrated full preamble specification into the read-only starting design breakdown.
- Recorded required end-to-end impact path (EBNF -> grammar regeneration -> AST -> IR -> Effective IR).
- Captured baseline architecture, scope, and risk model for end-of-task comparison.
- Kept ticket ledger and session log open for incremental ticket entries.

### 2026-03-28 - Ticket 9.1 Execution
- Implemented Minor profile field syntax (`profile`) with minimal EBNF changes and full grammar/parser regeneration.
- Added profile plumbing through AST -> IR -> Effective IR.
- Added typed Minor profile validation and disallowed construct checks.
- Added dedicated regression tests for valid/invalid minor persona, cluster, and assembly flows.
- Confirmed full unit suite passes (`607` tests).

### 2026-03-28 - Ticket 9.3 Execution
- Completed expansion syntax integration (`expansion >`) across EBNF -> generator -> parser artifacts.
- Implemented AST/IR support for expansion declarations and expansion dependencies.
- Integrated expansion loading/discovery/resolution for standard library, plugins, and workspace sources.
- Extended import graph resolution to include expansion nodes and expansion dependency edges.
- Added expansion-focused loader/import-graph tests and confirmed full unit suite passes (`610` tests).

### 2026-03-28 - Ticket 9.2 Execution
- Added dedicated minor validation module with typed errors and public `validate_minor` entrypoint.
- Hooked minor validation into the IR validation pipeline after core structural validation.
- Reworked minor regression tests to assert required disallowed/allowed behavior and typed error classes.
- Confirmed focused validator suites and full unit suite pass (`617` tests).

### 2026-03-28 - Ticket 9.4 Execution
- Finalized Expansion IR acceptance coverage with explicit parser, IR builder, typed validator, loader, import-graph, and effective-builder tests.
- Added typed expansion-category validation error classification path.
- Added explicit expansion category validation checks in IR builder.
- Confirmed full unit suite passes (`627` tests).

### 2026-03-28 - Ticket 9.5 Execution
- Implemented expansion merge engine module with deterministic precedence-aware merge behavior.
- Added dependency resolution + cycle detection for expansion composition via `uses`.
- Added typed expansion engine diagnostics for merge/category/cycle/precedence failures.
- Added dedicated regression suite for merge semantics, precedence, composition, cycles, invalid categories, and determinism.
- Confirmed full unit suite passes (`639` tests).

### 2026-03-28 - Ticket 9.6 Execution
- Implemented expansion layering hardening for stdlib/plugins/workspace with typed expansion-specific error classes.
- Added strict expansion category/path validation (category directory, namespace segments, semver directory, filename/name match).
- Enabled workspace-over-plugin expansion key overrides while preserving stdlib protections and plugin namespace locking.
- Added plugin namespace lock support via expansion field `namespace_locked: true` with registry lock tracking.
- Expanded test matrix for precedence/locking/invalid category/version/namespace and confirmed full unit suite passes (`644` tests).

### 2026-03-29 - Ticket 9.7 Execution
- Implemented new minor-to-major upgrade module with typed upgrade error taxonomy and deterministic pipeline flow.
- Added regression tests for minimal persona/cluster/assembly upgrades and precedence/failure behavior.
- Wired 9.7 back to real canonical emitter after Ticket 9.8 implementation, so upgrades now verify emit-ready output before returning.
- Added concern backlog entry for CLI command integration (`chord upgrade <file.chord> --to-major`).
- Confirmed focused Ticket 9.7 suite passes (`12` tests).

### 2026-03-29 - Ticket 9.8 Execution
- Implemented canonical and developer emitter modes with shared normalization/formatting logic.
- Added typed emitter error taxonomy and file-level/artifact-level emission support.
- Added parser round-trip coverage for canonical persona and expansion output.
- Rewired Ticket 9.7 upgrade path to call canonical emitter successfully and surface emitter failures through typed upgrade errors.
- Confirmed focused emitter + upgrade + expansion suites pass (`33` tests) and full unit suite passes (`665` tests).

### 2026-03-29 - Ticket 9.9 Execution
- Added fixture-backed regression coverage for valid/invalid expansions, minimal minor profiles, and reference major output.
- Added a new central regression suite for expansion IR, merge semantics, precedence/locking, cycle detection, upgrade, and emitter coverage.
- Added a CI-invocable regression runner script and validated it end to end.
- Confirmed focused Ticket 9.9 suite passes (`11` tests) and the CI-style regression run passes (`93` tests).

## Current Task 9 Status

Completed tickets:
- 9.1 - Minor Profile Semantics
- 9.2 - Minor Validator (Detailed Ticket)
- 9.3 - Expansion Grammar and Runtime Integration
- 9.4 - Expansion IR
- 9.5 - Expansion Engine (IR -> IR Merge)
- 9.6 - Expansion Layering (Workspace > Plugins > Stdlib)
- 9.7 - Minor -> Major Upgrade Pipeline
- 9.8 - ChordEmitter (Canonical + Developer Modes)
- 9.9 - Expansion Regression Suite (Detailed Ticket)

Open/deferred:
- None.
