# Branch 0 - Task X.3: Scena Language Construct Integration (Baseline)

Date: March 30, 2026
Status: X.3.1 through X.3.3 completed; X.3.SCHEMA.1 through X.3.SCHEMA.7 completed; X.3.4 completed; X.3.5 completed; X.3.6 completed; X.3.7 completed; X.3.8 through X.3.9 pending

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
Introduce `scena` as the declarative substrate/container definition for running a `chorus` on a Chorais host.

Scope:
- Grammar -> Parser -> AST -> IR -> Effective IR -> Validator -> Emitter -> Registry Overlay -> Artifact Filtering.

Constraint:
- Must not break any existing tests or semantics.
- This is language-only for X.3; runtime execution semantics are deferred to X.4.

Intervening prerequisite:
- Task `X.3.SCHEMA` now sits between `X.3.3` and `X.3.4` to replace current open-map scena block placeholders with typed schemas across the language pipeline.

## Input Status
- Task X.2 is complete and regression-green at handoff.
- Chorus is already integrated as a first-class language construct and is expected to be the main referenced substrate target for scena.
- Existing deferred concerns (for non-X.3 areas) remain tracked separately in the detected concerns backlog.

## Read-Only Starting Preamble

This section records the agreed baseline for X.3 before implementation begins.

```text
Task X.3 — scena Language Construct Integration (Full Ticket Suite)
Goal: Introduce scena as the declarative substrate/container definition for running a chorus on a Chorais host.
Scope: Grammar -> Parser -> AST -> IR -> Effective IR -> Validator -> Emitter -> Registry Overlay -> Artifact Filtering.
Constraint: Must not break any existing tests or semantics.
This suite is broken into X.3.1 -> X.3.9.
This suite introduces scena as a first-class Chord construct, including grammar, parser, AST, IR, Effective IR, validator, emitter, registry overlay, and artifact filtering.
This is the language-only phase. No runtime execution semantics yet — those come in X.4.
```

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Keep X.3 language-only despite host/container framing.
- Scena should model declarative structure and references only; no scheduling, deployment, lifecycle, or execution policy behavior should be embedded in X.3.

2. Represent scena explicitly across all layers.
- Grammar, AST, IR, and Effective IR should all have first-class scena forms rather than implicit lowering into assembly/chorus structures.

3. Treat registry overlay and artifact filtering as deterministic language infrastructure.
- Overlay/filter behavior should be static, reproducible, and validation-friendly, without introducing runtime coupling or side effects.

4. Preserve backward compatibility as a hard gate.
- Persona, cluster, assembly, chorus, expansion behavior and canonical emission ordering must remain stable unless a specific X.3 ticket requires change.

5. Build for X.4 handoff intentionally.
- X.3 structures should carry the declarative information X.4 runtime semantics will need, but must not speculate or pre-implement runtime behavior.

## Considerations

### Construct Boundaries and Ownership
- Scena likely references chorus and possibly supporting artifacts; ownership and allowed reference directions need to remain unambiguous at language level.
- Avoid circular representation where scena and chorus become mutually implicit.

### Top-Level Artifact Expansion
- Top-level declaration handling will expand again beyond persona/cluster/assembly/chorus/expansion.
- Discovery/indexing/namespace checks, emit ordering, and file-level artifact collation need explicit scena support.

### Effective IR Shape and Fidelity
- Effective scena output should be normalized enough for downstream consumers while preserving authored intent.
- Overlay/filter outcomes should be deterministic and inspectable in Effective IR.

### Validator Surface
- Validators should enforce structure, references, duplicate detection, and shape invariants.
- Host/runtime checks (availability, deployment constraints, execution readiness) are out of scope in X.3.

### Emitter and Round-Trip Stability
- Canonical scena emission should be deterministic.
- Developer emission should scaffold scena consistently without regressing existing artifact output.

### Registry Overlay and Artifact Filtering Scope
- Overlay/filter semantics must be constrained to language-level representation and static resolution.
- Avoid hidden precedence rules; if precedence exists, make it explicit and test-covered.

## Risks

1. Accidental runtime semantic leakage.
- Because scena is host/container-flavored, there is high risk of introducing runtime assumptions prematurely.

2. Cross-artifact resolution complexity.
- New scena references plus overlay/filtering can create subtle aliasing, precedence, and duplicate-resolution bugs.

3. Pipeline drift across layers.
- Grammar acceptance without full AST/IR/effective/emitter/validator parity is a common integration risk.

4. Registry overlay ambiguity.
- If overlay merge/override rules are underspecified, behavior can become non-deterministic across files/environments.

5. Artifact filtering regressions.
- Filtering logic may accidentally hide required artifacts or break existing load/discovery assumptions.

6. Canonical emission instability.
- New construct plus overlay/filter blocks may destabilize deterministic ordering or formatting.

## Opportunities

1. Establish a clean declarative host substrate before runtime semantics.
- X.3 can provide a stable contract for X.4 runtime implementation instead of coupling syntax and runtime changes.

2. Harden multi-artifact language architecture.
- Adding scena can improve consistency across top-level artifact collation, indexing, and validation.

3. Formalize static overlay/filter behavior.
- Deterministic overlay/filter modeling in X.3 can reduce ambiguity for later runtime and tooling.

4. Improve end-to-end extensibility confidence.
- Successfully integrating scena across nine tickets validates that the language pipeline can absorb major constructs without regressions.

## Final Comparison Template
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Interstitial Task - X.3.SCHEMA

This task was introduced after X.3.3 and before X.3.4.

### Task Overview
Task `X.3.SCHEMA` — Typed Schema for Scena Blocks (EBNF -> AST -> IR -> Effective IR -> Validator -> Emitter)

### Goal
Replace the current open-map placeholders for scena sub-blocks with typed, validated schemas across the full language pipeline.

### Scope
- `resources`
- `providers`
- `memory`
- `safety`
- `ingress`
- `allow`
- `deny`
- `registry`
- `run`

### Constraint
- No runtime semantics yet — language-only.

### Placement
- This suite sits between `X.3.3` and `X.3.4`.
- It is a prerequisite for `X.3.4`.

## Ticket Ledger (Task X.3)

Use one section per ticket as it arrives.

### X.3.1 - EBNF Specification for scena
Status: Completed

Summary:
- Added first-class `scena` declaration support to the canonical EBNF and generated ANTLR grammar.
- Added scena section/block grammar for resources, providers, memory, safety, ingress, allow, deny, registry, run, uses, and metadata.
- Regenerated grammar/parser artifacts and validated no regressions.

Implementation notes:
- Added `ScenaDecl`, `ScenaBody`, `ScenaSection`, and all requested scena block rules in [spec/chord.ebnf](../spec/chord.ebnf).
- Extended top-level declarations to include scena in [spec/chord.ebnf](../spec/chord.ebnf).
- Updated deterministic generator template in [scripts/generate_chord_g4_from_spec.py](../scripts/generate_chord_g4_from_spec.py) with `scena` parser rules and lexer tokens.
- Added `SCENA`, `RESOURCES`, `INGRESS`, `ALLOW`, `DENY`, `REGISTRY`, and `RUN` to generated lexer/map-key support in [scripts/generate_chord_g4_from_spec.py](../scripts/generate_chord_g4_from_spec.py).
- Regenerated [chord/grammar/Chord.g4](../chord/grammar/Chord.g4) and parser bindings with `./scripts/rebuild_chord_parser.sh`.
- Added minimal AST placeholder support and parser coverage for scena in:
	- [chord/parser/ast.py](../chord/parser/ast.py)
	- [tests/unit/test_ast.py](../tests/unit/test_ast.py)

Validation results:
- Focused suites passed: `tests.unit.test_ast`, `tests.unit.test_chorus_parser`, `tests.unit.test_ir_builder` (`Ran 50 tests`, `OK`).
- Full regression suite passed (`Ran 857 tests`, `OK`).
- Existing known parser warning noise (`DC-4`) remains non-blocking and unchanged.

### X.3.2 - Parser and AST Integration
Status: Completed

Summary:
- Added first-class scena AST dataclasses and upgraded scena visitors from placeholder dict passthrough to structured AST composition.
- Added dedicated scena block visitor helpers for resources, ingress, allow, deny, registry, and run.
- Preserved JSON-friendly output shape for downstream compatibility while integrating scena as a file-level declaration.

Implementation notes:
- Added new AST node types in [chord/parser/ast.py](../chord/parser/ast.py):
	- `ResourcesAST`
	- `IngressAST`
	- `AllowAST`
	- `DenyAST`
	- `RegistryOverlayAST`
	- `RunChorusAST`
	- `ScenaDecl`
- Updated `visitScenaDecl` and `visitScenaBody` in [chord/parser/ast.py](../chord/parser/ast.py) to construct and serialize structured scena declarations.
- Added required dedicated visitor helpers in [chord/parser/ast.py](../chord/parser/ast.py):
	- `visitResourcesBlock`
	- `visitIngressBlock`
	- `visitAllowBlock`
	- `visitDenyBlock`
	- `visitRegistryBlock`
	- `visitRunBlock`
- Kept scena integrated into file-level AST via existing top-level declaration traversal and explicit `visitScenaDecl` support.

Validation results:
- Focused parser/AST suites passed: `tests.unit.test_ast`, `tests.unit.test_chorus_parser` (`Ran 14 tests`, `OK`).
- Focused downstream conversion suite passed: `tests.unit.test_ir_builder` (`Ran 36 tests`, `OK`).
- Full regression suite passed (`Ran 857 tests`, `OK`).
- Existing known parser warning noise (`DC-4`) remains non-blocking and unchanged.

### X.3.3 - IR Integration (ScenaIR)
Status: Completed

Summary:
- Added first-class `ScenaIR` and supporting scena block wrapper IR classes.
- Integrated scena collation into file-level IR builder (`ChordFileIR.scenas`) with a dedicated `build_scena_ir(...)` path.
- Added scena-specific validator error classes and scena validation for chorus references, artifact filter patterns, and registry overlay paths.

Implementation notes:
- Added IR types in [chord/ir/types.py](../chord/ir/types.py):
	- `ScenaIR`
	- `ResourcesIR`
	- `IngressIR`
	- `AllowIR`
	- `DenyIR`
	- `RegistryOverlayIR`
	- `RunChorusIR`
- Extended [chord/ir/types.py](../chord/ir/types.py) `ChordFileIR` with `scenas: dict[str, ScenaIR]`.
- Added scena builder support in [chord/ir/builder.py](../chord/ir/builder.py):
	- file-level dispatch for `decl_type == "scena"`
	- `build_scena_ir(...)` block normalization
- Added scena-specific validator errors and checks in [chord/ir/validator.py](../chord/ir/validator.py):
	- `ScenaIRValidationError`
	- `ScenaArtifactFilterError`
	- `ScenaRegistryOverlayError`
	- `validate_scena(...)`
	- file-level scena cross-reference (`scena.run.chorus` must resolve to known file chorus)
	- artifact filter regex pattern validation for allow/deny pattern lists
	- registry overlay path guardrails (`..`, absolute-path forms rejected)
- Added/updated tests:
	- [tests/unit/test_ir_builder.py](../tests/unit/test_ir_builder.py)
	- [tests/unit/test_ir_validator.py](../tests/unit/test_ir_validator.py)

Validation results:
- Focused IR suites passed (`tests.unit.test_ir_builder`, `tests.unit.test_ir_validator`: `Ran 109 tests`, `OK`).
- Full regression suite passed (`Ran 863 tests`, `OK`).
- Existing known parser warning noise (`DC-4`) remains non-blocking and unchanged.

### X.3.SCHEMA - Typed Schema for Scena Blocks
Status: In progress

Summary:
- Interstitial prerequisite suite to replace open-map scena block placeholders with typed schema objects across grammar, AST, IR, effective IR, validator, and emitter layers.

Scope:
- `resources`
- `providers`
- `memory`
- `safety`
- `ingress`
- `allow`
- `deny`
- `registry`
- `run`

Constraints:
- Language-only.
- Must land before `X.3.4`.
- Must not break existing tests or semantics while tightening scena block structure.

#### X.3.SCHEMA.1 - EBNF Definitions for All Scena Sub-Blocks
Status: Completed

Summary:
- Replaced the initial open-map scena grammar with structured sub-block definitions for `resources`, `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `registry`, and `run`.
- Kept `resources` syntactically simple while allowing typed validator enforcement for known categories such as `compute`, `memory`, `gpu`, `npu`, `network`, `tokens`, `concurrency`, `time`, and dotted `custom.*` categories.
- Tightened parser-facing scena tests to the new grammar and preserved end-to-end parse-to-IR behavior.

Implementation notes:
- Updated [spec/chord.ebnf](/home/calum/dev/chorus/spec/chord.ebnf) with explicit scena sub-block productions:
	- `ScenaResourceCategoryName` now accepts reserved and dotted category names via `ReferencePart` composition.
	- `providers`, `memory`, and `safety` entries now require object values (`Map`).
	- `ingress`, `allow`, `deny`, `registry`, and `run` now have dedicated block/entry productions instead of open-map placeholders.
- Updated [scripts/generate_chord_g4_from_spec.py](/home/calum/dev/chorus/scripts/generate_chord_g4_from_spec.py) to emit the matching ANTLR rules and regenerated [chord/grammar/Chord.g4](/home/calum/dev/chorus/chord/grammar/Chord.g4) plus parser bindings.
- Updated [chord/parser/ast.py](/home/calum/dev/chorus/chord/parser/ast.py) visitors to consume the new structured scena grammar, including keyword-aware resource category names and explicit pattern parsing.
- Updated parser-facing regression coverage in [tests/unit/test_ast.py](/home/calum/dev/chorus/tests/unit/test_ast.py) and [tests/unit/test_ir_builder.py](/home/calum/dev/chorus/tests/unit/test_ir_builder.py).

Validation results:
- Focused scena parser/builder tests passed (`tests.unit.test_ast.TestChordAstParser.test_minimal_scena_declaration_parses`, `tests.unit.test_ir_builder.TestScenaIRBuilder.test_build_file_ir_collects_scena`).
- Full regression suite passed (`Ran 863 tests`, `OK`).
- Existing parser warning noise from negative tests remains non-blocking and unchanged.

#### X.3.SCHEMA.2 - AST Nodes for All Scena Blocks
Status: Completed

Summary:
- Replaced the remaining generic scena AST payloads with typed AST node classes for resources, ingress, artifact filters, registry overlays, and run targets.
- Kept the outward serialized AST shape stable so the current IR builder and existing tests continue to consume scena bodies as plain dict/list structures.
- Added focused AST coverage for the new typed scena node classes and their serialization behavior.

Implementation notes:
- Added typed scena AST classes in [chord/parser/ast.py](/home/calum/dev/chorus/chord/parser/ast.py):
	- `ScalarAST`
	- `ResourceCategoryAST`
	- `ResourcesAST.categories`
	- `IngressEntryAST`
	- `IngressAST.entries`
	- `ArtifactPatternAST`
	- `AllowAST.patterns`
	- `DenyAST.patterns`
	- `RegistryOverlayAST.entries`
	- `RunChorusAST(name, version)`
- Updated scena visitors in [chord/parser/ast.py](/home/calum/dev/chorus/chord/parser/ast.py) to construct those typed nodes directly from the parse tree.
- Preserved downstream compatibility by keeping each typed scena node’s `to_dict()` output aligned with the existing builder-facing AST contract.
- Added focused AST serialization coverage in [tests/unit/test_ast.py](/home/calum/dev/chorus/tests/unit/test_ast.py).

Validation results:
- Focused AST and IR builder suites passed (`Ran 50 tests`, `OK`).
- Full regression suite passed (`OK`).
- Existing parser warning noise from negative tests remains non-blocking and unchanged.

#### X.3.SCHEMA.3 - IR Types for All Scena Blocks
Status: Completed

Summary:
- Replaced generic scena IR block payload maps with typed IR structures for resource categories, ingress entries, artifact patterns, registry entries, and run chorus references.
- Kept `providers`, `memory`, and `safety` on their existing typed wrapper classes while tightening the scena-specific blocks around them.
- Updated both builder and validator layers to operate on the new typed scena IR model directly.

Implementation notes:
- Added typed scena IR classes in [chord/ir/types.py](/home/calum/dev/chorus/chord/ir/types.py):
	- `ScalarIR`
	- `ResourceCategoryIR`
	- `ResourcesIR.categories`
	- `IngressEntryIR`
	- `IngressIR.entries`
	- `ArtifactPatternIR`
	- `AllowIR.patterns`
	- `DenyIR.patterns`
	- `RegistryOverlayIR.entries`
	- `RunChorusIR(name, version)`
- Updated [chord/ir/builder.py](/home/calum/dev/chorus/chord/ir/builder.py) to construct typed scena IR blocks from the current serialized AST shape, including scalar conversion guards for resources, ingress, and registry.
- Updated [chord/ir/validator.py](/home/calum/dev/chorus/chord/ir/validator.py) to validate typed scena IR structures directly instead of relying on `.values` maps for every block.
- Updated focused scena IR coverage in [tests/unit/test_ir_builder.py](/home/calum/dev/chorus/tests/unit/test_ir_builder.py) and [tests/unit/test_ir_validator.py](/home/calum/dev/chorus/tests/unit/test_ir_validator.py).

Validation results:
- Focused IR builder and validator suites passed (`Ran 109 tests`, `OK`).
- Full regression suite passed (`Ran 863 tests`, `OK`).
- Existing parser warning noise from negative tests remains non-blocking and unchanged.

#### X.3.SCHEMA.4 - Effective IR Types for All Scena Blocks
Status: Completed

Summary:
- Added first-class effective scena type wrappers that mirror typed scena IR blocks for resources, providers, memory, safety, ingress, allow, deny, registry, and run.
- Added `EffectiveIRBuilder.build_scena_effective_ir(...)` to produce typed effective scena objects from validated `ScenaIR` without mutating source IR.
- Extended expansion merge support to `ScenaEffectiveIR` with block-aware merging for applicable fields.

Implementation notes:
- Added effective scena dataclasses in [chord/ir/types.py](/home/calum/dev/chorus/chord/ir/types.py):
	- `ResourceCategoryEffectiveIR`
	- `ResourcesEffectiveIR`
	- `ProviderConfigEffectiveIR`
	- `MemoryConfigEffectiveIR`
	- `SafetyEffectiveIR`
	- `IngressEntryEffectiveIR`
	- `IngressEffectiveIR`
	- `AllowEffectiveIR`
	- `DenyEffectiveIR`
	- `RegistryOverlayEffectiveIR`
	- `RunChorusEffectiveIR`
	- `ScenaEffectiveIR`
- Updated [chord/ir/effective_builder.py](/home/calum/dev/chorus/chord/ir/effective_builder.py):
	- Added `build_scena_effective_ir(...)`.
	- Added scalar/pattern copy helpers for typed scena effective construction.
- Updated [chord/expansion/engine.py](/home/calum/dev/chorus/chord/expansion/engine.py):
	- Included `ScenaEffectiveIR` in expansion base/expanded unions and category applicability.
	- Added block-aware scena merge logic for `providers`, `memory`, `safety`, `resources`, `ingress`, `allow`, `deny`, `registry`, `run`, and `metadata`.
	- Added typed conversion guards for scalar-only scena fields.
- Added focused regression coverage:
	- [tests/unit/test_ir_effective_builder.py](/home/calum/dev/chorus/tests/unit/test_ir_effective_builder.py)
	- [tests/unit/test_expansion_engine.py](/home/calum/dev/chorus/tests/unit/test_expansion_engine.py)

Validation results:
- Focused suites passed (`tests.unit.test_ir_effective_builder`, `tests.unit.test_expansion_engine`: `Ran 70 tests`, `OK`).
- Full regression suite passed (`Ran 867 tests`, `OK`).
- Existing parser diagnostics from intentionally invalid fixtures remain expected and non-blocking.

#### X.3.SCHEMA.5 - Implement Validator Rules for All Scena Sub-Blocks
Status: Completed

Summary:
- Implemented typed structural and semantic scena validation across resources, providers/memory/safety, ingress, allow/deny, registry, and run blocks.
- Added the new typed scena error taxonomy and mapped scena validation failures to specific typed exceptions.
- Added focused validator coverage for typed resource constraints, ingress required fields, allow/deny contradictions, registry path guardrails, and run chorus version validation.

Implementation notes:
- Updated [chord/ir/validator.py](/home/calum/dev/chorus/chord/ir/validator.py):
	- Added typed scena error classes:
		- `ScenaValidationError`
		- `ScenaResourceError`
		- `ScenaIngressError`
		- `ScenaArtifactPatternError`
		- `ScenaRegistryError`
		- `ScenaRunChorusError`
	- Added semantic resource-category validation for known categories:
		- `compute`: `cores`, `threads` integer >= 1
		- `memory`: `limit` size format validation
		- `gpu`: `count` integer >= 0, `memory` size, `capability` string
		- `npu`: `count` integer >= 0, `memory` size
		- `network`: `bandwidth` and `latency` format validation
		- `tokens`: `max_per_request`, `max_per_minute` integer >= 0
		- `concurrency`: `max_parallel` integer >= 1
		- `time`: `timeout` duration format validation
		- `custom.*`: scalar-only semantic passthrough
	- Added providers/memory/safety block map validation:
		- identifier-only keys
		- values restricted to scalar or object (lists disallowed)
	- Added ingress field validation:
		- required `entrypoint` (string)
		- required `exposure` in `{public, internal, admin}`
	- Replaced regex-style artifact pattern validation with pattern-shape validation for exact/wildcard/versioned forms and added allow/deny contradiction checks.
	- Tightened registry path validation for non-empty, non-absolute, non-parent-traversal, non-malformed paths.
	- Tightened run validation:
		- `name` must be a valid identifier
		- `version` must be a valid version string
- Updated [tests/unit/test_ir_validator.py](/home/calum/dev/chorus/tests/unit/test_ir_validator.py) with focused schema.5 regression cases and updated scena baseline fixtures to satisfy required ingress and resource semantics.

Validation results:
- Focused validator suite passed (`tests.unit.test_ir_validator`: `Ran 77 tests`, `OK`).
- Full regression suite passed (`Ran 873 tests`, `OK`).
- Existing parser diagnostics from intentionally invalid fixtures remain expected and non-blocking.

#### X.3.SCHEMA.6 - Implement Canonical & Developer Emitters for Scena Sub-Blocks
Status: Completed

Summary:
- Added canonical and developer emitter support for typed scena blocks with deterministic block/category ordering.
- Added file-level emitter dispatch support for scena declarations.
- Added focused scena emitter coverage including canonical ordering, scaffolded developer output, and round-trip parsing.

Implementation notes:
- Updated [chord/emitter/common.py](/home/calum/dev/chorus/chord/emitter/common.py):
	- Added `ScenaIR` support to `BaseIR` and emitter dispatch.
	- Added deterministic scena block emission order:
		- `resources`, `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `registry`, `run`, `uses`, `metadata`.
	- Added deterministic resource category ordering:
		- `compute`, `memory`, `gpu`, `npu`, `network`, `tokens`, `concurrency`, `time`, then `custom.*` sorted.
	- Added scena-specific block emit helpers for resources, ingress, artifact patterns, registry, run, and map-value blocks.
	- Added developer scaffolding comments for missing scena sections.
	- Included scena declarations in file-level canonical/developer emission.
- Updated [chord/emitter/canonical.py](/home/calum/dev/chorus/chord/emitter/canonical.py):
	- Added `emit_scena(ir: ScenaIR) -> str`.
- Updated [chord/emitter/developer.py](/home/calum/dev/chorus/chord/emitter/developer.py):
	- Added `emit_scena_developer(ir: ScenaIR) -> str`.
- Updated [chord/emitter/__init__.py](/home/calum/dev/chorus/chord/emitter/__init__.py):
	- Exported `emit_scena` and `emit_scena_developer`.
- Added [tests/unit/test_scena_emitter.py](/home/calum/dev/chorus/tests/unit/test_scena_emitter.py) with canonical/developer/file-dispatch and round-trip checks.

Validation results:
- Focused emitter suite passed.
- Full regression suite passed.

#### X.3.SCHEMA.7 - Regression Suite for Scena Block Schemas
Status: Completed

Summary:
- Added comprehensive fixture-based scena schema regression coverage across parser, IR construction, effective IR, validator, and emitter stages.
- Added valid and invalid scena fixtures for each sub-block family.
- Confirmed scena schema pipeline remains stable with no regressions across the full project suite.

Implementation notes:
- Added fixture corpus under [tests/fixtures/scena](/home/calum/dev/chorus/tests/fixtures/scena):
	- Valid fixtures: `resources.chord`, `providers.chord`, `memory.chord`, `safety.chord`, `ingress.chord`, `allow_deny.chord`, `registry.chord`, `run.chord`, `full.chord`, `minimal.chord`.
	- Invalid fixtures under `invalid/`: resource, ingress, allow/deny, registry, and run reference failures.
- Added dedicated fixture-driven test modules:
	- [tests/unit/test_scena_parser.py](/home/calum/dev/chorus/tests/unit/test_scena_parser.py)
	- [tests/unit/test_scena_ir.py](/home/calum/dev/chorus/tests/unit/test_scena_ir.py)
	- [tests/unit/test_scena_effective_ir.py](/home/calum/dev/chorus/tests/unit/test_scena_effective_ir.py)
	- [tests/unit/test_scena_validator.py](/home/calum/dev/chorus/tests/unit/test_scena_validator.py)
	- [tests/unit/test_scena_emitter.py](/home/calum/dev/chorus/tests/unit/test_scena_emitter.py)
- Added effective IR regression checks for scena expansion application and registry overlay merge behavior.
- Tightened scena emitter regression checks for canonical round-trip stability.

Validation results:
- Scena schema suites passed (`Ran 54 tests`, `OK`).
- Full regression suite passed (`Ran 927 tests`, `OK`).

### X.3.4 - Scena Effective IR Integration
Status: In progress

Preamble (Task Context):
- `scena` is the highest-precedence language-level substrate definition for a `chorus`.
- X.3.1 through X.3.SCHEMA.7 already delivered typed grammar, AST, IR, validators, emitters, and regression coverage.
- X.3.4 connects scena into effective-resolution flow (not runtime execution):
	- expansion application
	- registry overlay merging
	- dependency resolution
	- scena-level artifact filtering
	- scena -> chorus resolution
	- scena -> assembly resolution via chorus

Initial Design Directions:
1. Effective scena model should remain deterministic and merge-safe.
- Preserve stable key ordering and predictable merge precedence so canonical emitter + round-trip output remains reproducible.

2. Keep X.3.4 language-resolution only.
- No runtime provisioning/scheduling semantics; only static resolution artifacts needed for X.4 handoff.

3. Treat scena as an orchestration root for resolved references.
- Effective scena should carry a resolved chorus target and enough link data to derive assembly-level execution graph inputs.

4. Make expansion and overlay behavior explicit and inspectable.
- Expansion and registry overlay outcomes should be visible in effective IR with clear precedence (base -> expansion -> scena-local overrides where applicable).

5. Integrate artifact filters as first-class effective constraints.
- Allow/deny filter results must be represented in effective output so downstream runtime integration is policy-aware without re-deriving language semantics.

Considerations:
- Resolution boundaries: keep persona/cluster/assembly/chorus/scena responsibilities separate to avoid circular inference.
- Precedence contract: scena is highest-precedence declaration layer; this must be reflected consistently in effective merge order.
- Compatibility: existing effective builder and expansion engine behavior for non-scena artifacts must remain regression-green.
- Diagnostics: unresolved chorus/assembly/filter targets should surface structured, typed language-level errors.
- Determinism: all mapping/list merge paths that touch scena should preserve stable ordering guarantees.

Risks:
1. Precedence drift across expansion + overlay + local scena values.
2. Hidden coupling between scena resolution and chorus internals causing non-local regressions.
3. Ambiguous filter semantics when allow/deny overlaps with dependency resolution stages.
4. Effective IR overreach into runtime concerns before X.4.
5. Canonical emission instability after introducing richer resolved scena payloads.

Opportunities:
1. Establish a strict, reusable resolution contract before runtime work in X.4.
2. Improve traceability by making scena -> chorus -> assembly linkage explicit in effective artifacts.
3. Reduce runtime ambiguity by precomputing overlay/filter effects at language level.
4. Reuse expansion/merge infrastructure across top-level artifact kinds with clearer precedence discipline.

Session Setup (X.3.4):
- Step A: Audit current effective builder + expansion engine coverage for unresolved scena-resolution gaps.
- Step B: Define/extend effective scena structures for resolved chorus/assembly linkage and filter-aware views.
- Step C: Implement deterministic merge/resolution path and typed diagnostics.
- Step D: Add focused fixture-driven tests for success + failure cases, then run full regression gate.

#### X.3.4.1 - Implement ScenaEffectiveIR Construction
Status: Completed

Summary:
- Implemented registry-aware scena effective IR construction with deterministic ordering and chorus-reference resolution.
- Converted all typed scena IR blocks into their typed effective equivalents under a stable transformation path.
- Added focused regression coverage for deterministic ordering and unknown-chorus failures.

Implementation notes:
- Updated [chord/ir/effective_builder.py](/home/calum/dev/chorus/chord/ir/effective_builder.py):
	- Extended `build_scena_effective_ir(...)` signature to `build_scena_effective_ir(scena_ir, registry)`.
	- Added `ScenaRegistry` protocol contract for chorus resolution.
	- Added registry-backed run-chorus resolution check (`name@version`) with structured `EffectiveIRBuilderError` on missing targets.
	- Added deterministic ordering rules in construction:
		- resource categories in canonical order (`compute`, `memory`, `gpu`, `npu`, `network`, `tokens`, `concurrency`, `time`, then sorted custom categories)
		- ingress entries sorted by entry name
		- ingress field keys sorted
		- registry entries sorted by key
		- resource entry keys sorted
	- Kept typed block transformation coverage for all scena effective blocks (`resources`, `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `registry`, `run`, `uses`, `metadata`).
- Updated [tests/unit/test_ir_effective_builder.py](/home/calum/dev/chorus/tests/unit/test_ir_effective_builder.py):
	- Added registry test helper for chorus lookup.
	- Updated scena effective builder callsites to pass registry.
	- Added deterministic ordering assertions.
	- Added unknown-chorus failure assertion.
- Updated [tests/unit/test_scena_effective_ir.py](/home/calum/dev/chorus/tests/unit/test_scena_effective_ir.py):
	- Updated all scena effective builder callsites to pass registry.
	- Added unknown run-chorus failure test.

Validation results:
- Focused effective/scena suites passed (`Ran 64 tests`, `OK`; `Ran 49 tests`, `OK`).
- Full regression suite passed (`Ran 930 tests`, `OK`).

#### X.3.4.2 - Implement Expansion Application for ScenaEffectiveIR
Status: Completed

Summary:
- Enabled deterministic scena expansion layering with explicit scena-local precedence support.
- Kept scena as a top-level expansion artifact and extended merge behavior coverage for typed scena blocks.
- Applied registry overlay precedence so scena-local registry entries are layered after expansion-derived registry values.

Implementation notes:
- Updated [chord/expansion/engine.py](/home/calum/dev/chorus/chord/expansion/engine.py):
	- Extended source precedence ranking with scena-local expansion sources (`/scena/`) as highest layer.
	- Preserved scena participation in top-level expansion application path via `ScenaEffectiveIR` in `BaseIR`/`ExpandedIR` and scena-specific merge logic.
	- Enforced registry-overlay-after-expansion semantics for scena by restoring base scena registry entries after expansion merge passes.
	- Retained deterministic merge semantics:
		- maps: deep merge with override semantics
		- lists: append-then-dedupe
		- scalars: override
- Updated [tests/unit/test_expansion_engine.py](/home/calum/dev/chorus/tests/unit/test_expansion_engine.py):
	- Extended scena merge test to validate list append + dedupe for allow patterns.
	- Added precedence test for `standard_library -> plugins -> workspace -> scena-local`.
	- Added explicit test proving scena registry overlays are applied after expansions.
- Updated [tests/unit/test_scena_effective_ir.py](/home/calum/dev/chorus/tests/unit/test_scena_effective_ir.py):
	- Updated registry overlay expectation to align with scena-local-after-expansion precedence.

Validation results:
- Focused expansion/scena suites passed (`Ran 22 tests`, `OK`).
- Full regression suite passed (`Ran 932 tests`, `OK`).

#### X.3.4.3 - Implement Scena Registry Overlay Merging
Status: Completed

Summary:
- Integrated scena registry overlays into the registry resolution pipeline as a first-class highest-precedence layer.
- Added deterministic registry overlay merge APIs in the standard-library registry.
- Exposed merged registry overlays to scena effective IR construction before downstream expansion/filter stages.

Implementation notes:
- Updated [chord/stdlib/loader.py](/home/calum/dev/chorus/chord/stdlib/loader.py):
	- Added registry overlay layer model to `StdlibRegistry`:
		- `registry_overlays` storage by layer
		- `replace_registry_overlay(...)`
		- `merge_registry_overlay(...)`
		- `get_registry_overlay(...)`
		- `merged_registry_entries(...)`
	- Added deterministic layer order constant:
		- `standard_library`, `plugins`, `workspace`, `scena` (highest precedence)
	- Enabled scena in `StandardLibrary.resolution_layers(...)`.
	- Added `StandardLibrary.load_scena_registry(...)` to discover scena files, validate registry entries, and populate the scena overlay layer.
	- Ensured lower registry layers are initialized in `load_all`, `load_plugins`, and `load_workspace`.
- Updated [chord/ir/effective_builder.py](/home/calum/dev/chorus/chord/ir/effective_builder.py):
	- Extended scena registry protocol support with optional `merged_registry_entries()` lookup.
	- Added merged-registry integration in `build_scena_effective_ir(...)` so registry layer overlays are visible during effective IR construction.
	- Enforced scena-local registry entries overriding lower merged layers deterministically.
- Updated tests:
	- [tests/unit/test_stdlib_loader.py](/home/calum/dev/chorus/tests/unit/test_stdlib_loader.py)
		- scena resolution layer now enabled
		- added scena registry layer precedence/override test
		- added invalid scena registry path rejection test
	- [tests/unit/test_scena_effective_ir.py](/home/calum/dev/chorus/tests/unit/test_scena_effective_ir.py)
		- added effective-builder visibility test for merged registry layers with scena-local override precedence

Validation results:
- Focused loader/effective suites passed (`Ran 113 tests`, `OK`).
- Focused scena/expansion dependent suites passed (`Ran 51 tests`, `OK`).
- Full regression suite passed (`Ran 933 tests`, `OK`).

### X.3.5 - In progress
Status: In progress

### X.3.5.1 - Implement Typed Validation for Scena Resources Block
Status: Completed

### X.3.5.2 - Implement Validation for Providers, Memory, and Safety Blocks
Status: Completed

### X.3.5.3 - Implement Validation for Ingress Block
Status: Completed

### X.3.5.4 - Implement Validation for Allow/Deny Blocks
Status: Completed

### X.3.5.5 - Implement Validation for Registry Block
Status: Completed

### X.3.5.6 - Implement Validation for Run Block
Status: Completed

### X.3.5.7 - Integrate Scena Validation into Global Validator Pipeline
Status: Completed

### X.3.6 - Completed
Status: Completed

### X.3.6.1 - Implement Canonical Emitter for Scena
Status: Completed

### X.3.6.2 - Implement Developer Emitter for Scena
Status: Completed

### X.3.6.3 - Integrate Scena Emitters into File-Level Emitters
Status: Completed

### X.3.7 - Completed
Status: Completed

### X.3.7.1 - Add scena fixtures for all sub-blocks and invalid families
Status: Completed

### X.3.7.2 - Add parser tests for scena (including invalid syntax)
Status: Completed

### X.3.7.3 - Add IR tests for scena (typed nodes, scalar typing, category ordering)
Status: Completed

### X.3.7.4 - Add Effective IR Tests for Scena
Status: Completed

### X.3.7.5 - Add Validator Tests for Scena
Status: Completed

### X.3.7.6 - Add Emitter Tests for Scena
Status: Completed

### X.3.8 - Completed
Status: Completed

### X.3.8.1 - Add Scena Validation Entry Point
Status: Completed

### X.3.8.2 - Validate Scena → Chorus Reference
Status: Completed

### X.3.8.3 - Validate Scena Block Presence and Structure
Status: Completed

### X.3.9 - Pending
Status: Not started

## Session Log

### 2026-03-30 - X.3 Baseline Capture
- Created Task X.3 conversation history baseline.
- Recorded the language-only constraint and full pipeline scope for scena integration.
- Captured initial design thoughts, considerations, risks, and opportunities for later post-implementation comparison.
- Established placeholder ledger entries for X.3.1 through X.3.9.

### 2026-03-30 - X.3.1 Complete
- Implemented scena declaration grammar in canonical EBNF and generator template.
- Added requested scena block grammar and updated top-level declaration support.
- Regenerated parser artifacts and verified parser/AST coverage for a minimal scena declaration.
- Confirmed focused and full regression suites remained green.

### 2026-03-30 - X.3.2 Complete
- Added first-class scena AST node/dataclass coverage and dedicated scena block helper visitors.
- Upgraded scena parser visitors to construct structured scena AST while preserving JSON-friendly output shape.
- Verified focused AST/parser checks, IR builder checks, and full regressions remained green.

### 2026-03-30 - X.3.3 Complete
- Added first-class ScenaIR and scena block IR wrappers, and integrated scenas into file-level IR collation.
- Added scena validator typed errors and validation rules for chorus references, artifact filter patterns, and registry overlay paths.
- Added builder/validator regression coverage and confirmed full-suite no-regression gate remained green.

### 2026-03-30 - X.3.SCHEMA.1 Complete
- Replaced open-map scena grammar placeholders with explicit sub-block productions across the canonical EBNF and generated ANTLR grammar.
- Kept `resources` grammar intentionally simple while extending category names to support reserved and dotted forms such as `memory` and `custom.distributed_engine`.
- Updated AST visitors and parser-facing scena tests to the new structured syntax.
- Confirmed focused scena tests and the full regression suite remained green.

### 2026-03-30 - X.3.SCHEMA.2 Complete
- Added typed scena AST node classes for resource categories, ingress entries, artifact patterns, registry entries, scalar wrappers, and run chorus references.
- Updated scena AST visitors to construct typed nodes while preserving the current serialized AST contract used by the IR builder.
- Added focused coverage for typed scena AST node serialization and confirmed AST, IR builder, and full regression suites remained green.

### 2026-03-30 - X.3.SCHEMA.3 Complete
- Added typed scena IR classes for scalar-backed resource categories, ingress entries, artifact patterns, registry entries, and run chorus references.
- Updated the scena IR builder to construct those typed blocks from the current AST shape, including explicit scalar conversion for typed-only fields.
- Updated scena validator paths to validate typed scena IR structures directly instead of generic `.values` maps.
- Confirmed focused IR suites and the full regression suite remained green.

### 2026-03-30 - X.3.SCHEMA.4 Complete
- Added typed scena effective IR classes mirroring typed scena IR block structure.
- Added `build_scena_effective_ir(...)` in the effective builder to construct typed effective scena objects.
- Added expansion-aware scena effective merge behavior for applicable blocks, including typed resource/ingress/pattern/run handling.
- Added focused tests for scena effective IR building and scena expansion merges, and confirmed full-suite regressions remained green.

### 2026-03-30 - X.3.SCHEMA.5 Complete
- Implemented typed scena semantic validator rules for resources, providers/memory/safety, ingress, allow/deny, registry, and run.
- Added new typed scena validator exception classes and mapped scenario-specific failures to those types.
- Added focused validator tests for semantic constraint enforcement and contradiction detection.
- Confirmed focused validator and full regression suites remained green.

### 2026-03-30 - X.3.SCHEMA.6 Complete
- Added canonical and developer emitter support for `ScenaIR` blocks with deterministic block and resource-category ordering.
- Added scena file-level emitter dispatch and exported scena emitter APIs.
- Added and stabilized scena emitter round-trip coverage.

### 2026-03-30 - X.3.SCHEMA.7 Complete
- Added fixture-based scena schema regression suites for parser, IR, effective IR, validator, and emitter.
- Added valid and invalid scena fixture corpus covering all scena sub-block families.
- Confirmed focused scena suites and full project regression remained green.

### 2026-03-30 - X.3.4 Kickoff
- Started X.3.4 using the Scena Effective IR Integration preamble as the implementation baseline.
- Recorded initial design directions, considerations, risks, and opportunities for effective-resolution integration.
- Established a four-step session setup plan covering audit, model updates, implementation, and regression validation.

### 2026-03-30 - X.3.4.1 Complete
- Implemented registry-aware `ScenaEffectiveIR` construction in the effective builder.
- Added deterministic ordering for scena resources, ingress, and registry block materialization.
- Added unknown-chorus resolution guards and regression coverage, then confirmed full-suite green.

### 2026-03-30 - X.3.4.2 Complete
- Enabled scena expansion precedence layering through the expansion engine, including scena-local source precedence.
- Added registry-overlay-after-expansion semantics for scena to preserve local registry overlay intent.
- Added focused regression coverage for scena precedence and deterministic merge behavior, then confirmed full-suite green.

### 2026-03-30 - X.3.4.3 Complete
- Integrated scena registry overlays as an active highest-precedence registry layer in the loader/registry pipeline.
- Added deterministic registry overlay merge APIs and scena registry loading with validation before merge.
- Wired merged registry overlays into scena effective IR construction and confirmed full-suite green.

### 2026-03-30 - X.3.4.4 Complete
- Implemented scena artifact allow/deny filtering in the effective builder with deterministic artifact-graph materialization for personas, clusters, assemblies, and choruses.
- Added typed X.3.4.4 error surfaces: `ScenaArtifactDeniedError`, `ScenaArtifactMissingError`, and `ScenaArtifactFilterConflictError`.
- Enforced required run-target artifact checks (run chorus and referenced assemblies) against filtered visibility and preserved compatibility for externally supplied scena `uses` dependencies.
- Added focused regression coverage for filtered graph output, allow/deny conflict handling, denied run-assembly checks, and missing run-assembly checks; then confirmed full-suite green.

### 2026-03-30 - X.3.4.5 Complete
- Integrated scena as a first-class dependency-graph node in the import/dependency graph layer, including typed nodes for scena, chorus, assembly, and synthetic registry overlays.
- Added and validated scena dependency edges for `scena -> run.chorus`, `chorus -> assemblies`, `assembly -> uses(persona|cluster)`, and `scena -> expansion categories` (`general/providers/memory/safety`) plus `scena -> registry`.
- Extended dependency-resolution target kinds to include `assembly`, `chorus`, and `scena` for dependency-spec extraction paths, with deterministic node indexing and unresolved-reference diagnostics.
- Added regression coverage for scena graph participation and missing run-chorus diagnostics, and confirmed focused + full unit suites green.

### 2026-03-30 - X.3.5.1 Complete
- Implemented ticket-aligned typed validation coverage for scena resource categories: `compute`, `memory`, `gpu`, `npu`, `network`, `tokens`, `concurrency`, `time`, and `custom.*` scalar-only constraints.
- Added scena-specific resource-entry type validation path so invalid resource entry shapes are reported under `scena.resources.*` and map to `ScenaResourceError` consistently.
- Added comprehensive validator tests for valid and invalid typed resource semantics and custom nested-value rejection.
- Confirmed focused validator suites and full unit regression suite remained green (`Ran 943 tests`, `OK`).

### 2026-03-30 - X.3.5.2 Complete
- Validated providers, memory, and safety scena blocks as typed object maps with recursive identifier-key and scalar/object-only value constraints (arrays disallowed).
- Added explicit validator coverage for valid nested object maps across all three blocks and invalid cases for list values, non-object block values, and invalid keys.
- Confirmed typed rejection behavior via `ScenaValidationError` and no regression impact across other validator categories.
- Confirmed focused validator suites and full unit regression suite remained green (`Ran 948 tests`, `OK`).

### 2026-03-30 - X.3.5.3 Complete
- Implemented ingress-specific field type validation to keep ingress scalar/type failures on typed `scena.ingress.*` issue codes.
- Added duplicate ingress entry-name detection and preserved required-field checks for `entrypoint` and `exposure` with strict exposure enum enforcement (`public`, `internal`, `admin`).
- Added explicit unit coverage for valid optional scalar fields, invalid exposure values, non-scalar optional values, and duplicate ingress entry names.
- Confirmed focused validator suites and full unit regression suite remained green (`Ran 952 tests`, `OK`).

### 2026-03-30 - X.3.5.4 Complete
- Extended allow/deny validator checks to reject duplicate artifact patterns within each pattern kind while preserving syntax validation for exact names, wildcards, and version constraints.
- Preserved and validated contradiction detection semantics so deny rules that override or conflict with allow rules are rejected.
- Added explicit unit coverage for valid pattern forms and duplicate allow/deny pattern rejection.

### 2026-03-30 - X.3.5.5 Complete
- Added registry key validation requiring identifier-compliant keys in addition to existing non-empty string value and path-format checks.
- Added explicit unit coverage for invalid registry keys, empty paths, and valid multi-entry registry overlays.

### 2026-03-30 - X.3.5.6 Complete
- Strengthened run validation robustness by guarding run-name/version checks behind `RunChorusIR` type checks in both scena-level and file-level validators.
- Preserved existing run constraints (`name` identifier, `version` syntax, known chorus resolution at file-level) and added explicit unit coverage for invalid run name and invalid run block type.
- Confirmed focused validator suites and full unit regression suite remained green (`Ran 960 tests`, `OK`).

### 2026-03-30 - X.3.5.7 Complete
- Added explicit global-pipeline validation tests proving `validate_file(...)` invokes `validate_scena(...)` for each scena artifact discovered in file-level IR.
- Added integration test coverage that scena validation failures halt pipeline progression before effective scena construction is reached.
- Added guard test proving scena validation failures prevent downstream minor-validation stage execution.
- Confirmed focused validator suites and full unit regression suite remained green (`Ran 963 tests`, `OK`).

### 2026-03-30 - X.3.6.1 Complete
- Confirmed canonical scena emission remains deterministic with required block ordering (`resources`, `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `registry`, `run`, `uses`, `metadata`) and canonical resource-category ordering (`compute`, `memory`, `gpu`, `npu`, `network`, `tokens`, `concurrency`, `time`, then sorted `custom.*`).
- Added strict canonical round-trip assertion for scena IR equality (`scena -> canonical emit -> parse -> IR` yields identical `ScenaIR`).
- Confirmed focused scena emitter suite and full unit regression suite remained green.

### 2026-03-30 - X.3.6.2 Complete
- Updated scena developer scaffolding to emit human-friendly hash-style section hints (`# Resource requirements`, `# Provider configuration`, `# Ingress definitions`, `# Run target`) while preserving deterministic section ordering.
- Preserved developer section spacing and file-level emitter dispatch behavior without regressing non-scena emitter paths.
- Confirmed focused scena emitter suite and full unit regression suite remained green (`Ran 964 tests`, `OK`).

### 2026-03-30 - X.3.6.3 Complete
- Added explicit file-level emitter APIs `emit_file_canonical(...)` and `emit_file_developer(...)` and exported them through the emitter package surface.
- Added file-level regression coverage ensuring scena declarations are emitted through both file-level entrypoints and preserving global artifact order with scena emitted after expansion declarations.
- Confirmed focused scena emitter suite and full unit regression suite remained green (`Ran 964 tests`, `OK`).

### 2026-03-30 - X.3.7.1/.2/.3 Complete
- Added and integrated new invalid fixture families under `tests/fixtures/scena/invalid/` covering duplicate allow patterns, invalid run version, invalid resource memory format, and ingress invalid field typing.
- Expanded parser fixture tests to enforce valid/invalid fixture inventory and added an explicit invalid-scena-syntax parser error-count assertion.
- Expanded fixture-driven IR tests to assert typed block materialization per sub-block fixture and deterministic resource category ordering (`compute`, `memory`, `gpu`) in built `ScenaIR`.
- Expanded validator fixture tests to cover the new invalid resource/ingress/allow-deny/run fixtures with typed exception expectations.
- Confirmed focused scena parser/IR/validator suites passed and full regression suite passed (`Ran 968 tests`, `OK`).

### 2026-03-30 - X.3.7.4/.5/.6 Complete
- Strengthened scena Effective IR regression coverage with explicit determinism assertions for repeated transformation on identical input and deterministic key ordering checks on resources/ingress.
- Strengthened scena validator fixture coverage by asserting typed `scena.resources.*` issue-code surfaces on invalid resource fixtures.
- Fixed file-level scena emitter regression test discovery by un-nesting canonical/developer dispatch and canonical artifact-order tests so they run under unittest.
- Confirmed focused X.3.7.4/.5/.6 suites passed (`tests.unit.test_scena_effective_ir`, `tests.unit.test_scena_validator`, `tests.unit.test_scena_emitter`: `Ran 47 tests`, `OK`).
- Confirmed broader related suites passed (`Ran 209 tests`, `OK`) and full unit regression remained green (`Ran 972 tests`, `OK`).

### 2026-03-30 - X.3.8.1/.2/.3 Complete
- Confirmed X.3.8.1 entry-point implementation: `validate_scena` method exists as public callable, integrated into `validate_file` pipeline, errors halt processing before minor validation.
- Confirmed X.3.8.2 chorus reference validation: scena run block validates chorus name exists in file (via `known_chorus_keys`), version string is valid format (via VERSION_RE), and referenced chorus IR is valid (implicitly via key lookup).
- Confirmed X.3.8.3 block presence/structure: added comprehensive tests for required run block (must have non-empty name and version), optional blocks (resources, providers, memory, safety, ingress, allow, deny, registry, metadata) accepted when empty or populated.
- Added 16 explicit X.3.8 tests covering all acceptance criteria:
  - X.3.8.1: 3 tests for entry point (public callable, runs for all scenas, errors halt pipeline)
  - X.3.8.2: 3 tests for chorus reference validation (must exist, accepts valid, version format required)
  - X.3.8.3: 10 tests for block presence/structure (run required non-empty, optional blocks individually tested, full block test)
- Full validator test suite passed (`tests.unit.test_ir_validator`: `Ran 116 tests`, `OK`).
- Full unit regression remained green (`Ran 988 tests`, `OK`).

