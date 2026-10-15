# Branch 0 - Task X.2: Chorus Language Construct Integration (Baseline)

Date: March 30, 2026
Status: X.2.1 through X.2.7 implemented; X.2.4 has an intentional partial deferred follow-up

## Log Maintenance Protocol

For every new ticket sent through this task log:
- Update the Ticket Intake Board row on receipt: status, dependencies, and exit criteria.
- Add a Bundle Progress delta on completion: requirement coverage, implementation summary, and validation evidence.
- Record explicit test deltas: newly added tests, focused suite results, and updated cumulative totals.
- Update Decision Log entries when architecture or policy decisions are made.
- Update Gap and Opportunity tracking with baseline comparison tags:
	- Matched baseline assumptions
	- Intentional divergence
	- Unintentional divergence
	- Residual gap and next-action proposal

Cadence:
- Intake update: when ticket is accepted.
- Completion update: immediately after implementation and validation.
- End-of-session reconciliation: before closeout, verify status rows match shipped code and test outcomes.

## Task Purpose
Introduce `chorus` as a new top-level Chord construct above `assembly`, with full language-pipeline support across grammar, parser, AST, IR, Effective IR, emitter, and validator.

Constraint:
- This task is language-only.
- No runtime semantics, execution behavior, provider wiring, or deployment handling should be introduced in X.2.

## Input Status
- Task X.1 is complete and regression-green.
- The X.1 regression gate is active and must remain green before any X.2 ticket is marked complete.
- `chorais` is now the runtime namespace, which removes the prior naming conflict with `chorus` as a language construct.
- `scena` remains intentionally deferred for later language/runtime work and should not be coupled into X.2 unless explicitly required by a later ticket.

## Read-Only Starting Preamble

This section records the agreed baseline for X.2 before implementation begins.

```text
Task X.2 — chorus Language Construct Integration (Detailed Ticket Suite)
Goal: Introduce chorus as a new top-level Chord construct, above assembly, with full grammar → parser → AST → IR → Effective IR → emitter → validator support.
Constraint: No runtime semantics yet — this is language-only.
This suite is broken into X.2.1 → X.2.7.
```

## Initial Design Thoughts

1. Preserve the language-only boundary aggressively.
- `chorus` should parse, validate, emit, and round-trip cleanly without introducing executor, registry, deployment, or runtime lifecycle behavior.

2. Treat `chorus` as a first-class top-level artifact, not a post-parse alias.
- The grammar, AST, IR, and Effective IR layers should each represent `chorus` explicitly so later semantics do not depend on hidden lowering shortcuts.

3. Keep the pipeline incremental and parser-safe.
- Expected sequencing should be grammar/spec first, then parser/AST, then IR/effective IR, then emitter and validator, with regression coverage at each layer.

4. Maintain canonical emitter stability.
- Canonical output should gain deterministic `chorus` support without changing existing persona/cluster/assembly emission behavior.

5. Prefer structural validation over semantic overreach.
- X.2 validators should enforce shape, identity, references, and non-runtime invariants while deferring execution/deployment rules to later tickets.

6. Design for `scena` compatibility without implementing it.
- Data structures and validation seams should avoid boxing X.2 into a shape that would make later `scena` integration awkward or duplicative.

## Considerations

### Naming and Surface Clarity
- The runtime rename to `chorais` removes the old package-level ambiguity, but tests, docs, and diagnostics still need to stay precise about `Chord` the language, `chorus` the construct, and `chorais` the runtime.

### Top-Level Hierarchy Expansion
- Existing top-level artifact handling likely assumes persona/cluster/assembly-centric flows.
- Discovery, import graphing, validation passes, and emitter ordering may all need explicit `chorus` inclusion rather than inheriting support indirectly.

### Effective IR Strategy
- X.2 needs an Effective IR representation for `chorus`, but it should remain language-structural.
- Effective IR should not quietly encode runtime defaults or orchestration semantics that have not been specified yet.

### Reference and Dependency Semantics
- If `chorus` references assemblies or defines entry-like declarations, those references need language-level validation only.
- Resolution should stay deterministic, but deployment-time or host-time checks remain out of scope.

### Test Discipline
- Each ticket in X.2 should protect existing Task 9, Task 10, and X.1 behavior while adding focused coverage for the new construct.
- Round-trip, canonical emission, invalid syntax, and invalid structural reference cases should be treated as mandatory coverage areas.

## Risks

1. Grammar-to-pipeline drift.
- `chorus` could be accepted by the grammar while being incompletely represented in AST, IR, or emitter code paths.

2. Accidental runtime coupling.
- It would be easy to smuggle execution semantics into validators or Effective IR helpers because `chorus` is conceptually system-level.

3. Incomplete top-level artifact registration.
- Stdlib discovery, import graphing, or namespace enumeration may miss `chorus` if they still hardcode the earlier artifact set.

4. Canonical emission regressions.
- Adding a new top-level construct can destabilize deterministic ordering or formatting assumptions for existing artifacts.

5. Forward-compatibility traps.
- If `chorus` is modeled too narrowly now, later `scena` integration may require churn across IR and validation layers.

## Opportunities

1. Establish the system-level language layer cleanly before runtime semantics land.
- This gives later execution work a stable syntax and representation target instead of mixing syntax and runtime changes together.

2. Reuse the X.2 pipeline for `scena` later.
- A disciplined end-to-end artifact integration path here can become the template for X.3 or later `scena` tickets.

3. Improve artifact model consistency.
- Bringing `chorus` into discovery, import graphs, emitters, and validators is an opportunity to reduce remaining assumptions that only older artifact kinds exist.

4. Strengthen round-trip guarantees.
- Adding a new top-level construct now is a good pressure test for whether the grammar -> parser -> IR -> Effective IR -> emitter stack is truly extensible.

## Final Comparison Template
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Ledger (Task X.2)

Use one section per ticket as it arrives.

### X.2.1 - EBNF Specification for chorus
Status: Completed

Goal coverage:
- Added `chorus` as a top-level declaration in the canonical EBNF.
- Added the required `assemblies`, `routing`, and `execution` chorus-only block rules.
- Added the remaining allowed chorus sections for `providers`, `memory`, `safety`, `uses`, and `metadata` so the construct parses as a complete top-level body.
- Regenerated `Chord.g4` and ANTLR parser artifacts through the supported scripts without editing the generated grammar directly.
- Preserved existing persona, cluster, assembly, and expansion parsing behavior in focused regressions.

Implementation summary:
- Updated [spec/chord.ebnf](../spec/chord.ebnf) as the canonical source of truth to include `ChorusDecl`, `ChorusBody`, and chorus section rules.
- Added an explicit `ChorusAssembliesList` / `ChorusAssemblyEntry` form so versioned assembly references parse cleanly without introducing X.2.2 semantics.
- Updated [scripts/generate_chord_g4_from_spec.py](../scripts/generate_chord_g4_from_spec.py) to emit the new parser rules and lexer tokens (`CHORUS`, `ASSEMBLIES`) from the rebuild path.
- Added minimal parser-AST placeholders in [chord/parser/ast.py](../chord/parser/ast.py) so regenerated parser contexts can be visited safely and tested before dedicated node-type work lands in X.2.2.
- Added focused parser coverage for `chorus > ...` declarations in [tests/unit/test_ast.py](../tests/unit/test_ast.py).

Validation:
- `./scripts/rebuild_chord_parser.sh` -> passed.
- `.venv/bin/python -m unittest tests.unit.test_ast` -> passed (`Ran 9 tests`, `OK`).
- `.venv/bin/python -m unittest tests.unit.test_ir_builder` -> passed (`Ran 27 tests`, `OK`).

Notes:
- `Chord.g4` was not edited directly; it was regenerated from the canonical EBNF through the scripted pipeline.
- The VS Code EBNF diagnostics on [spec/chord.ebnf](../spec/chord.ebnf) are editor-language-noise from a different EBNF dialect and do not reflect the project’s actual generation path.
- Dedicated `chorus` IR/effective IR/emitter/validator node work remains intentionally deferred to later X.2 tickets.

### X.2.2 - Parser and AST Integration
Status: Completed

Goal coverage:
- Added explicit `chorus` AST node types in the parser layer rather than leaving `chorus` as an unstructured body list.
- Implemented `chorus` visitor handling for declaration, body, assemblies, routing, providers, memory, safety, execution, uses, and metadata blocks.
- Kept `chorus` integrated into the existing file-level AST shape returned by the parser helpers.
- Added minimal and full `chorus` AST regression coverage without breaking existing AST tests.

Implementation summary:
- Added dataclass-backed parser AST types in [chord/parser/ast.py](../chord/parser/ast.py): `ASTNode`, `NameVersionAST`, `AssemblyRef`, `RoutingAST`, `ProviderConfigAST`, `MemoryConfigAST`, `SafetyConfigAST`, `ExecutionFlagsAST`, `DependencyAST`, `MetadataAST`, and `ChorusDecl`.
- Added recursive AST serialization helpers so the new node types can be used internally while preserving the existing JSON-friendly `parse_chord_text(...)` and `parse_chord_file(...)` outputs.
- Reworked `chorus` visitors in [chord/parser/ast.py](../chord/parser/ast.py) so `visitChorusDecl` builds a structured `ChorusDecl` node and serializes it back into the file-level AST.
- Added helper visitor methods aligned with the requested chorus blocks: `visitAssembliesBlock`, `visitRoutingBlock`, `visitProvidersBlock`, `visitMemoryBlock`, `visitSafetyBlock`, `visitExecutionBlock`, and `visitMetadataBlock`, with the generated-rule-specific methods delegating into them.
- Expanded [tests/unit/test_ast.py](../tests/unit/test_ast.py) to cover both minimal and full `chorus` declaration parsing.

Validation:
- `.venv/bin/python -m unittest tests.unit.test_ast` -> passed (`Ran 10 tests`, `OK`).
- `.venv/bin/python -m unittest tests.unit.test_ir_builder` -> passed (`Ran 27 tests`, `OK`).

Notes:
- File-level AST consumers remain compatible because `parse_chord_text(...)` still returns the same outer dictionary shape.
- The new dataclasses are currently concentrated on the `chorus` path only; existing persona, cluster, assembly, and expansion AST handling remains dict-based until later tickets require broader normalization.

### X.2.3 - IR Integration (ChorusIR)
Status: Completed

Summary:
- Added first-class `ChorusIR` and related config/reference dataclasses in the IR layer.
- Extended file-level IR collation to include `choruses` in `ChordFileIR`.
- Added chorus build path in IR builder and chorus structural validation in IR validator.

Implementation notes:
- Added `ChorusIR`, `AssemblyRefIR`, `RoutingIR`, `ProviderConfigIR`, `MemoryConfigIR`, `SafetyConfigIR`, `ExecutionFlagsIR`, `DependencyIR`, and `MetadataIR` in [chord/ir/types.py](../chord/ir/types.py).
- Added `build_chorus_ir(...)` and helpers `_build_chorus_assemblies(...)`, `_build_chorus_uses(...)` in [chord/ir/builder.py](../chord/ir/builder.py).
- Added file-level chorus collation in `build_file_ir(...)` in [chord/ir/builder.py](../chord/ir/builder.py).
- Added chorus validation entrypoint and file-level chorus checks in [chord/ir/validator.py](../chord/ir/validator.py).
- Added IR builder and validator chorus coverage in [tests/unit/test_ir_builder.py](../tests/unit/test_ir_builder.py).

Deviations from original ticket:
- Assembly duplicate checks were implemented by target (`name@version`) and alias consistency checks; additional duplicate-name semantics were tightened in X.2.6.

Validation results:
- Focused suites passed (`tests.unit.test_ir_builder`, `tests.unit.test_ast`).
- Full regression suite passed at ticket close (`Ran 821 tests`, `OK`).

Relevant code links:
- [chord/ir/types.py](../chord/ir/types.py)
- [chord/ir/builder.py](../chord/ir/builder.py)
- [chord/ir/validator.py](../chord/ir/validator.py)

### X.2.4 - Effective IR Integration (ChorusEffectiveIR)
Status: Implemented (Partial)

Summary:
- Added `ChorusEffectiveIR` and effective builder support for resolving chorus assembly references into effective assemblies.
- Extended import graph extraction to include chorus `uses` references for persona/cluster dependencies.

Implementation notes:
- Added `ChorusEffectiveIR` in [chord/ir/types.py](../chord/ir/types.py).
- Added `build_chorus_effective_ir(...)` in [chord/ir/effective_builder.py](../chord/ir/effective_builder.py).
- Added chorus dependency edge extraction in [chord/stdlib/import_graph.py](../chord/stdlib/import_graph.py).
- Added effective builder chorus coverage in [tests/unit/test_ir_effective_builder.py](../tests/unit/test_ir_effective_builder.py).

Deviations from original ticket:
- Partial by design: chorus-level expansion application and richer dependency-graph semantics were deferred.
- Deferred scope recorded in [conversation_history/detected_concerns_todo.md](detected_concerns_todo.md) as `DC-6`.

Validation results:
- Focused effective/IR/parser suites passed (`tests.unit.test_ir_effective_builder`, `tests.unit.test_ir_builder`, `tests.unit.test_ast`).
- Full regression suite passed at ticket close (`Ran 826 tests`, `OK`).

Relevant code links:
- [chord/ir/types.py](../chord/ir/types.py)
- [chord/ir/effective_builder.py](../chord/ir/effective_builder.py)
- [chord/stdlib/import_graph.py](../chord/stdlib/import_graph.py)

### X.2.5 - Emitter Integration (Canonical + Developer)
Status: Completed

Summary:
- Extended canonical and developer emitter paths with explicit chorus support.
- Added dedicated public chorus emitter helpers and file-level dispatch integration.

Implementation notes:
- Added chorus branch in shared emitter dispatcher and file-level emission ordering in [chord/emitter/common.py](../chord/emitter/common.py).
- Added `_emit_chorus_ir(...)`, chorus assemblies block emission, and chorus uses emission in [chord/emitter/common.py](../chord/emitter/common.py).
- Added public helpers `emit_chorus(...)` and `emit_chorus_developer(...)` in [chord/emitter/canonical.py](../chord/emitter/canonical.py) and [chord/emitter/developer.py](../chord/emitter/developer.py), and exported them in [chord/emitter/__init__.py](../chord/emitter/__init__.py).
- Added canonical determinism, developer scaffolding, file dispatch, and round-trip tests in [tests/unit/test_chord_emitter.py](../tests/unit/test_chord_emitter.py).

Deviations from original ticket:
- None functional; canonical output remained deterministic and comment-free as required.

Validation results:
- Focused emitter/IR/parser suites passed (`tests.unit.test_chord_emitter`, `tests.unit.test_ir_builder`, `tests.unit.test_ast`).
- Full regression suite passed at ticket close (`Ran 830 tests`, `OK`).

Relevant code links:
- [chord/emitter/common.py](../chord/emitter/common.py)
- [chord/emitter/canonical.py](../chord/emitter/canonical.py)
- [chord/emitter/developer.py](../chord/emitter/developer.py)
- [tests/unit/test_chord_emitter.py](../tests/unit/test_chord_emitter.py)

### X.2.6 - Validator Integration
Status: Completed

Summary:
- Added chorus-specific validator error taxonomy and expanded chorus validation rules.
- Extended validator coverage for routing references, cycles, assembly references, duplicate names, invalid blocks, and file-level chorus checks.

Implementation notes:
- Added `ChorusValidationError`, `ChorusRoutingError`, `ChorusAssemblyReferenceError` and compatibility layering with `ChorusIRValidationError` in [chord/ir/validator.py](../chord/ir/validator.py).
- Strengthened `validate_chorus(...)` for structure and typed-field checks.
- Added routing alias reference extraction and cycle detection helpers in [chord/ir/validator.py](../chord/ir/validator.py).
- Added file-level chorus cross-reference checks against declared assemblies in [chord/ir/validator.py](../chord/ir/validator.py).
- Added dedicated chorus validator tests in [tests/unit/test_ir_validator.py](../tests/unit/test_ir_validator.py).

Deviations from original ticket:
- Routing cycle detection is implemented via currently supported routing value shapes (string/map/list traversal) rather than a formalized routing schema.

Validation results:
- Focused validator and IR suites passed (`tests.unit.test_ir_validator`, `tests.unit.test_ir_builder`).
- Full regression suite passed at ticket close (`Ran 838 tests`, `OK`).

Relevant code links:
- [chord/ir/validator.py](../chord/ir/validator.py)
- [tests/unit/test_ir_validator.py](../tests/unit/test_ir_validator.py)

### X.2.7 - Regression Suite for chorus
Status: Completed

Summary:
- Added fixture-backed regression coverage across grammar -> parser -> AST -> IR -> effective IR -> emitter -> validator.
- Added dedicated chorus fixture tree and dedicated chorus test modules.

Implementation notes:
- Added fixtures:
	- [tests/fixtures/chorus/minimal.chord](../tests/fixtures/chorus/minimal.chord)
	- [tests/fixtures/chorus/full.chord](../tests/fixtures/chorus/full.chord)
	- [tests/fixtures/chorus/invalid/routing_unknown_alias.chord](../tests/fixtures/chorus/invalid/routing_unknown_alias.chord)
	- [tests/fixtures/chorus/invalid/routing_cycle.chord](../tests/fixtures/chorus/invalid/routing_cycle.chord)
	- [tests/fixtures/chorus/invalid/assembly_reference.chord](../tests/fixtures/chorus/invalid/assembly_reference.chord)
- Added test modules:
	- [tests/unit/test_chorus_parser.py](../tests/unit/test_chorus_parser.py)
	- [tests/unit/test_chorus_ir.py](../tests/unit/test_chorus_ir.py)
	- [tests/unit/test_chorus_effective_ir.py](../tests/unit/test_chorus_effective_ir.py)
	- [tests/unit/test_chorus_emitter.py](../tests/unit/test_chorus_emitter.py)
	- [tests/unit/test_chorus_validator.py](../tests/unit/test_chorus_validator.py)

Deviations from original ticket:
- Fixture assemblies were simplified to avoid unrelated parser-recovery noise while preserving chorus coverage goals.
- Canonical round-trip and invalid semantic cases are covered as required.

Validation results:
- Dedicated chorus modules passed (`Ran 15 tests`, `OK`).
- Full regression suite passed at ticket close (`Ran 853 tests`, `OK`).

Relevant code links:
- [tests/fixtures/chorus](../tests/fixtures/chorus)
- [tests/unit/test_chorus_parser.py](../tests/unit/test_chorus_parser.py)
- [tests/unit/test_chorus_ir.py](../tests/unit/test_chorus_ir.py)
- [tests/unit/test_chorus_effective_ir.py](../tests/unit/test_chorus_effective_ir.py)
- [tests/unit/test_chorus_emitter.py](../tests/unit/test_chorus_emitter.py)
- [tests/unit/test_chorus_validator.py](../tests/unit/test_chorus_validator.py)

### X.2.IR.1 - Normalize Literal Typing in Chorus Blocks
Status: Completed

Summary:
- Normalized unquoted primitive literal typing in chorus block maps so `true`/`false`/`null` and numeric literals flow to typed IR values.
- Added fixture-backed regression coverage for literal matrices in chorus providers/memory/execution, including nested maps/lists and quoted-string preservation.
- Verified effective IR and canonical emitter round-trip preserve literal types.

Implementation notes:
- Updated lexer token precedence in [scripts/generate_chord_g4_from_spec.py](../scripts/generate_chord_g4_from_spec.py) so `BOOLEAN_LITERAL` and `NULL_LITERAL` are declared before `IDENTIFIER`.
- Regenerated [chord/grammar/Chord.g4](../chord/grammar/Chord.g4) and parser artifacts via `./scripts/rebuild_chord_parser.sh`.
- Added [tests/fixtures/chorus/literals.chord](../tests/fixtures/chorus/literals.chord) covering booleans, nulls, ints/floats, quoted strings, nested maps, and mixed lists.
- Added [tests/unit/test_chorus_ir_literals.py](../tests/unit/test_chorus_ir_literals.py) with IR typing, effective IR preservation, and canonical emitter round-trip assertions.
- Updated chorus expectations to typed boolean in:
	- [tests/unit/test_chorus_ir.py](../tests/unit/test_chorus_ir.py)
	- [tests/unit/test_chorus_effective_ir.py](../tests/unit/test_chorus_effective_ir.py)

Validation results:
- Focused chorus suites passed (`Ran 13 tests`, `OK`).
- Full regression suite passed (`Ran 856 tests`, `OK`).

## Intentional Partial Implementation

1. X.2.4 expansion and dependency semantics were intentionally deferred.
- Chorus effective IR currently resolves assembly references and carries authored config blocks.
- Full expansion application and richer dependency graph participation are deferred to `DC-6` in [conversation_history/detected_concerns_todo.md](detected_concerns_todo.md).

2. Routing schema remains non-formalized.
- Routing validation currently infers edges from supported value shapes; it is not yet backed by a dedicated routing schema contract.

## Unexpected Divergences

1. Heuristic routing validation.
- Routing cycle/reference checks currently rely on key-based extraction heuristics for map/list/string value shapes.

2. Fixture simplification due to parser recovery noise.
- Some fixture structures were reduced to keep chorus regression outcomes deterministic while broader parser noise (`DC-4`) remains open.

## Residual Gaps

1. `DC-4` parser recovery noise.
- See [conversation_history/detected_concerns_todo.md](detected_concerns_todo.md) (`DC-4`).

2. `DC-6` chorus effective IR expansion/dependency semantics.
- See [conversation_history/detected_concerns_todo.md](detected_concerns_todo.md) (`DC-6`).

## Final Validation Summary

1. Test outcomes.
- Dedicated chorus suites passed.
- Full unit suite passed after X.2.IR.1 closeout (`Ran 856 tests`, `OK`).

2. Canonical emitter stability.
- Canonical chorus output is deterministic and round-trip tested.
- Existing persona/cluster/assembly/emitter behavior remained stable in regression runs.

3. IR and effective IR correctness.
- `ChorusIR` and `ChorusEffectiveIR` are integrated and validated for the implemented scope.
- Assembly reference resolution is deterministic.

4. Validator correctness.
- Chorus validator rejects invalid routing references and cycles, rejects unknown assembly references, and accepts valid chorus declarations.
- Existing persona/cluster/assembly validator surfaces remained regression-green.

## Final Comparison (Completed)

- What matched baseline assumptions:
	- Language-only boundary preserved.
	- First-class artifact integration across grammar, parser, AST, IR, effective IR, emitter, validator.
	- Canonical emitter stability preserved.
- What diverged intentionally:
	- X.2.4 scope partial: expansion/dependency semantics deferred (`DC-6`).
- What diverged unexpectedly:
	- Routing validation implemented heuristically pending schema formalization.
	- Fixture simplification required due to parser recovery noise (`DC-4`).
- Residual gaps by severity:
	- Medium: `DC-4`, `DC-6`.
- Recommendations:
	- Resolve `DC-6` before layering X.3 semantic/runtime coupling.
	- Resolve `DC-4` to remove parser warning noise and permit richer fixture coverage.

## Session Log

### 2026-03-30 - X.2 Baseline Capture
- Created Task X.2 conversation history baseline.
- Recorded the language-only constraint for `chorus` integration.
- Captured initial design thoughts, considerations, risks, and opportunities before ticket execution.
- Established a placeholder ledger entry for X.2.1 through X.2.7 follow-on work.

### 2026-03-30 - X.2.1 Complete
- Added `chorus` declaration support to the canonical EBNF and parser generation template.
- Rebuilt generated grammar/parser artifacts through the supported scripts.
- Added minimal parser-AST support and focused coverage to prove `chorus` declarations parse cleanly without altering runtime semantics.

### 2026-03-30 - X.2.2 Complete
- Added dedicated `chorus` parser AST dataclasses and serialization helpers.
- Wired `chorus` declaration and block visitors through the new AST node types while preserving existing file-level parse output.
- Added minimal and full `chorus` AST regression tests and kept adjacent parser-builder checks green.

### 2026-03-30 - X.2.3 Complete
- Added `ChorusIR` and chorus-specific config/reference types to IR.
- Added chorus IR build path and file-level collation.
- Added initial chorus validator integration and chorus IR tests.

### 2026-03-30 - X.2.4 Implemented (Partial)
- Added `ChorusEffectiveIR` and effective builder resolution of chorus assemblies.
- Added initial chorus participation in import graph dependency extraction.
- Deferred full expansion/dependency semantics (`DC-6`).

### 2026-03-30 - X.2.5 Complete
- Added canonical and developer chorus emitter support.
- Added file-level emitter dispatch for choruses.
- Added deterministic and round-trip emitter coverage for chorus.

### 2026-03-30 - X.2.6 Complete
- Added chorus typed validator errors and expanded structural/routing validation.
- Added file-level chorus cross-reference validation.
- Added dedicated validator regression cases for chorus valid/invalid paths.

### 2026-03-30 - X.2.7 Complete
- Added fixture-backed chorus regression matrix and dedicated chorus test modules.
- Covered minimal/full/invalid chorus paths and canonical round-trip.
- Recorded remaining deferred concerns (`DC-4`, `DC-6`, literal typing gap) for follow-up.

### 2026-03-30 - X.2.IR.1 Complete
- Normalized lexer token precedence so boolean/null literals are tokenized as primitives instead of identifiers.
- Added literal-focused chorus fixture/test coverage, including effective IR and canonical emitter round-trip checks.
- Updated chorus literal expectations to typed booleans and verified focused and full regression suites (`Ran 856 tests`, `OK`).