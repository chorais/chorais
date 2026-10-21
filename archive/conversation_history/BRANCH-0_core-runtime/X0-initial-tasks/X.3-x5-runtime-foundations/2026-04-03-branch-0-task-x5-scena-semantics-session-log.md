# Branch 0 - Task X.5: Scena Semantics, Declarative Orchestration Logic, and Static Guarantees (Session Log)

Note (2026-04-04): X.5.2 tracking continues in dedicated log `conversation_history/2026-04-04-branch-0-task-x5-2-expansion-engine-session-log.md` to keep this file focused on X.5.0/X.5.1 completion history.

Date: April 3, 2026
Status: Session active, X.5.0.0–X.5.0.4 complete (semantic pipeline + CIR), X.5.1+ pending

## Log Maintenance Protocol

For every new ticket sent through this session log:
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
Task X.5 defines the semantic contract of scena before runtime execution begins.
It establishes validation, expansion, canonical compilation, static guarantees, diagnostics, and compatibility/versioning so scena behavior is predictable by construction.

## Scope Summary

X.5 includes semantic layer work only:
- Static scena validation rules and invariants
- Scena expansion semantics (overlays, inheritance, macro composition)
- Canonical compilation/lowering to deterministic execution plans
- Pre-execution static guarantees and guardrails
- Scena lint diagnostics (errors, warnings, hints, suggestions)
- Scena versioning and compatibility policy

X.5 excludes runtime execution policy implementation details already owned by X.4 runtime surfaces, except where X.5 must define static preconditions those runtime layers rely on.

## Input Status
- X.4 execution/runtime and deterministic full-pipeline surfaces are complete and test-green at handoff.
- Canonical fixture and replay infrastructure from X.4.10-X.4.11 is available to support deterministic semantic tests in X.5.
- X.5 starts from a stable language+runtime baseline and should avoid rewriting runtime behavior where semantic validation/canonicalization is sufficient.

## Read-Only Starting Preamble

This section records the agreed baseline for X.5 before implementation begins.

Task X.5 - Scena Semantics: Validation, Compilation, Expansion and Static Guarantees
Goal: Define what a scena means and prove key orchestration invariants before execution.
Scope: static validation, expansion rules, canonical compilation, static guarantees, diagnostics, and version compatibility.
Constraint: semantic determinism is mandatory; no ambiguous ordering, overlay behavior, or transition interpretation.
Outcome target: two semantically equivalent scenas compile to the same canonical form and produce the same pre-execution guarantees.

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Make semantic normalization the single source of truth.
- All downstream checks should consume one normalized canonical scena representation.
- Validation, linting, and compilation must run against the same normalized shape to avoid split-brain semantics.

2. Separate phases with strict boundaries.
- Phase A: Parse/shape validation.
- Phase B: Expansion and overlay resolution.
- Phase C: Canonical ordering and lowering.
- Phase D: Static guarantee checks.
- Phase E: Diagnostics emission.
- No phase should silently mutate meaning after guarantees are computed.

3. Treat expansion/overlay as deterministic graph transforms.
- Expansion inheritance, overlay merge precedence, and custom stage injection should be explicit and replayable.
- Every transform should preserve provenance metadata for diagnostics and audit.

4. Codify semantic equivalence and canonical identity.
- Define canonical hashing/fingerprinting inputs so semantically equivalent scenas collapse to one canonical identity.
- Exclude non-semantic source trivia (formatting, declaration order where order is declared irrelevant).

5. Keep static guarantees executable as machine checks.
- Guarantees should not remain prose-only; they must be encoded as validators/lints with typed diagnostics.
- Determinism preconditions should be testable with focused fixtures and canonical regression suites.

6. Make compatibility explicit, not implicit.
- Version fields, migration rules, and deprecation behavior should be first-class in semantic compilation.
- Compilation output should declare semantic version and compatibility status.

## Considerations

### Technical Considerations
- Define a canonical merge precedence model for overlays and inheritance before implementing ticket-level validators.
- Ensure stage ordering rules unify canonical stages and custom stages without ambiguity.
- Preserve transition semantics as total functions where possible; partial transition maps should have explicit fallback behavior.
- Ensure registry reference validation is static and does not require backend side effects.
- Preserve provenance metadata from source nodes through normalization and lowering for high-quality diagnostics.

### Testing Considerations
- Build fixture families for semantically equivalent but syntactically different scenas to validate canonical equality.
- Add negative suites for ambiguity, cycles, invalid overlays, conflicting expansions, and illegal transitions.
- Add snapshot/fingerprint tests for canonical compiled form stability.
- Reuse X.4 deterministic and replay-minded practices for semantic compilation reproducibility.
- Add compatibility matrix tests for version migration/deprecation behavior.

### Operational Considerations
- Diagnostics must distinguish hard errors from warnings and optimization hints.
- Lint output should include source anchors, actionable remediation text, and stable diagnostic codes.
- Semantic compile artifacts should be auditable and suitable for CI gate enforcement.
- Validation and compile latency should be measured to avoid degrading developer workflow.

## Risks and Mitigations

1. Risk: Ambiguous precedence between inheritance, overlays, and local overrides.
Mitigation: Publish one precedence lattice and enforce it through both compiler logic and golden tests.

2. Risk: Semantic drift between validator and compiler paths.
Mitigation: Validator and compiler must consume the same normalized IR and shared rule primitives.

3. Risk: Canonicalization instability across refactors.
Mitigation: Add canonical snapshot/fingerprint regression suites and strict ordering contracts.

4. Risk: Overly strict static checks block valid extension patterns.
Mitigation: Separate hard invariants from lint advisories; support opt-in strict modes where needed.

5. Risk: Diagnostics become noisy or non-actionable.
Mitigation: Use typed diagnostic codes, severity levels, and clear fix suggestions; test messages as part of contract.

6. Risk: Versioning rules become underspecified and break migration trust.
Mitigation: Define explicit compatibility matrix and migration pathways, then enforce in compile-time checks.

## Opportunities

1. Canonical compiled scena can become the stable contract between language and runtime layers.
2. Semantic fingerprints can support cache keys, diffing, and change-impact tooling.
3. Strong static guarantees can reduce runtime policy branching and incident surfaces.
4. Provenance-rich diagnostics can improve onboarding and reduce debugging time.
5. Compatibility policy in X.5 can de-risk future DSL evolution and deprecation cycles.

## Final Comparison Template
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Intake Board

Use this section to drop upcoming X.5 tickets as they are provided. Keep all X.5 bundles in this single session log.

| Ticket | Title | Status | Scope Notes | Dependencies | Exit Criteria |
|---|---|---|---|---|---|
| X.5.0.0 | Scena Semantic Data Model (Foundational Contract) | ✅ Completed | Added immutable typed model layers for AST, validated, expanded, canonical, compiled, semantic errors, versioning, and unified pipeline contract under `chorais/scena/` | X.4 deterministic runtime baseline | ✅ `tests/scena/test_scena_data_model_x5000.py` passes 15/15 tests with structure/immutability/ordering/versioning/pipeline coverage |
| X.5.0.1 | Scena AST Model (Semantic Abstract Syntax Tree) | ✅ Completed | Defined focused AST contract with correct field names (`type`, `from_`, `to`), explicit metadata on all nodes, and utility helpers (`ast_path()`, `to_dict()`, `pretty_print()`) | X.5.0.0 | ✅ `tests/scena/test_scena_ast_x5001.py` passes 44/44 tests covering all acceptance criteria |
| X.5.0.2 | Validated Scena Model (Post-validation Semantic Shape) | ✅ Completed | Defined validated scena structure with ValidatedMetadata, error attachment, and from_ast() mapping for X.5.1 consumption | X.5.0.0, X.5.0.1 | ✅ `tests/scena/test_validated_scena_x5002.py` passes 50/50 tests covering structure/immutability/ordering/errors/metadata |
| X.5.0.3 | Expanded Scena Model (Macro Expansion Layer) | ✅ Completed | Implemented expanded scena structure with ExpandedMetadata, ExpansionOrigin, ExpansionTraceEntry, ExpandedTransition for X.5.2 consumption | X.5.0.0, X.5.0.1, X.5.0.2 | ✅ `tests/scena/test_expanded_scena_x5003.py` passes 40/40 tests covering structure/immutability/ordering/errors/tracing/origin/mapping |
| X.5.0.4 | Canonical Internal Representation (CIR) | ✅ Completed | Implemented semantic normal form with CanonicalScena, CanonicalStage, CanonicalTransition, CanonicalMetadata, CanonicalOrigin, CanonicalVersion; fingerprinting/hashing for governance and replay | X.5.0.0–X.5.0.3 | ✅ `tests/scena/test_canonical_scena_x5004.py` passes 44/44 tests covering structure/immutability/determinism/fingerprinting/errors/mapping |
| X.5.0.5 | Execution Plan Model (Final Runtime Artifact) | ✅ Completed | Implemented ExecutionPlan with 8 core classes (ExecutionVersion, ExecutionOrigin, ExecutionMetadata, ExecutionMetadataContract, HaltingRule, ExecutionStage, ExecutionTransition, ExecutionPlan); ready for X.6 runtime | X.5.0.0–X.5.0.4 | ✅ `tests/scena/test_execution_plan_x5005.py` passes 53/53 tests; cumulative 246/246 tests passing |
| X.5.0.6 | Scena Error Model (Unified, typed, structured error definitions) | ✅ Completed | Refactored error model with base ScenaError class, ErrorOrigin metadata class, 5 specific error types (Validation, Expansion, Canonicalisation, Compilation, Version), utility helpers (pretty(), with_path(), with_fix()); ready for X.5.1–X.5.4 | X.5.0.0–X.5.0.5 | ✅ `tests/scena/test_scena_errors_x5006.py` passes 59/59 tests; cumulative 305/305 tests passing |
| X.5.0.7 | Scena Versioning Model (Semantic versioning, compatibility, migration, deprecation) | ✅ Completed | Implemented ScenaVersion with semantic versioning support (major.minor.patch-prerelease+build), VersionCompatibility for compatibility rules, VersionMigrationRule for migration paths, VersionDeprecation for deprecation metadata; helper functions for parsing, formatting, comparison, breaking change detection; ready for X.5.6 and X.5.7 | X.5.0.0–X.5.0.6 | ✅ `tests/scena/test_scena_versioning_x5007.py` passes 54/54 tests; cumulative 359/359 tests passing |
| X.5.0.8 | Unified Semantic Pipeline Type (Semantic pipeline container and lifecycle manager) | ✅ Completed | Implemented ScenaSemanticPipeline as typed, immutable NamedTuple container for full scena lifecycle (AST → validated → expanded → canonical → compiled); helper constructors (from_ast, with_*), stage ordering enforcement, error aggregation, utility helpers (stage(), to_dict(), summary()); ready for X.5.1–X.5.4 and X.7.x consumption | X.5.0.0–X.5.0.7 | ✅ `tests/scena/test_semantic_pipeline_x5008.py` passes 48/48 tests; cumulative 407/407 tests passing |
| X.5.1.0 | Validation Framework Architecture & Entry Point (`validate_scena()` engine) | ✅ Completed | Implemented `ValidationEngine`, `ValidationContext`, `ValidationPass` protocol, `NoOpValidationPass`, `validate_scena()` entry point, deterministic error sorting (severity→path→code→message), AST→ValidatedScena mapping, and default pass orchestration now ending with `error_aggregation` then `determinism_validation`; foundation for X.5.1.1–X.5.1.8 | X.5.0.0–X.5.0.8 | ✅ `tests/scena/validation/test_validation_engine_x5100.py` passes 74/74 tests (73 at initial completion; 1 test added during X.5.1.7 engine re-ordering); cumulative 481/481 tests passing |
| X.5.1.1 | Stage Validation Rules | ✅ Completed | Implemented StageValidationPass with stage name/type/reference checks, schema-driven config validation/defaults, metadata validation, deterministic validated stage ordering and stage index remap | X.5.1.0, X.5.1.8 | ✅ `tests/scena/validation/test_stage_validation_x5101.py` passes 26/26 tests; cumulative 603/603 tests passing |
| X.5.1.2 | Transition Validation Rules | ✅ Completed | Implemented TransitionValidationPass with endpoint legality, condition syntax/reference checks, transition metadata validation, deterministic validated transition ordering and transition index remap | X.5.1.0, X.5.1.1, X.5.1.8 | ✅ `tests/scena/validation/test_transition_validation_x5102.py` passes 21/21 tests; cumulative 624/624 tests passing |
| X.5.1.3 | Metadata Validation Rules | ✅ Completed | Implemented MetadataValidationPass covering schema resolution (context + registry), structure/type checks, defaults, inheritance merge/conflict checks, and deterministic metadata attachment across root/stages/transitions/overlays/expansions | X.5.1.0, X.5.1.1, X.5.1.2, X.5.1.8 | ✅ `tests/scena/validation/test_metadata_validation_x5103.py` passes 22/22 tests; cumulative 646/646 tests passing |
| X.5.1.4 | Overlay & Expansion Pre-Validation | ✅ Completed | Implemented `OverlayExpansionPreValidationPass` for overlay target/type/patch/schema checks, expansion reference validation, shallow cycle pre-detection, metadata checks, deterministic validated overlay/expansion outputs | X.5.1.0, X.5.1.1, X.5.1.3, X.5.1.8 | ✅ `tests/scena/validation/test_overlay_expansion_prevalidation_x5104.py` passes 16/16 tests; validation regression slice (`x5100/x5101/x5102/x5103/x5104/x5108`) passes 254/254 |
| X.5.1.5 | Version Validation Rules | ✅ Completed | Implemented `VersionValidationPass` for strict semver parsing, component consistency, engine compatibility, feature deprecation/removal checks, semver constraints, and structured version metadata attachment when version directives are declared; later safety-pass additions covered prerelease precedence, build-metadata-neutral constraint equality, comma-split constraint parsing, and strict leading-zero rejection | X.5.1.0, X.5.0.7, X.5.1.3, X.5.1.8 | ✅ `tests/scena/validation/test_version_validation_x5105.py` passes 24/24 tests; validation regression slice (`x5100/x5101/x5102/x5103/x5104/x5105/x5108`) passes 278/278 |
| X.5.1.6 | Validation Error Aggregation & Mapping | ✅ Completed | Implemented `ErrorAggregationPass` for error normalization, AST↔semantic path mapping, canonical severity normalization, deterministic grouping/sorting, and final `ValidatedScena` attachment helpers | X.5.1.0–X.5.1.5, X.5.0.6, X.5.1.8 | ✅ `tests/scena/validation/test_error_aggregation_x5106.py` passes 14/14 tests; validation regression slice (`x5100/x5101/x5102/x5103/x5104/x5105/x5106/x5108`) passes 294/294 |
| X.5.1.7 | Validation Determinism & Ordering Rules | ✅ Completed | Implemented `DeterminismValidationPass` as the final validation pass for stable stage/transition ordering, deterministic indices, recursive metadata normalization, final error ordering verification, and reproducible validated scena output | X.5.1.0–X.5.1.6, X.5.1.8 | ✅ `tests/scena/validation/test_determinism_validation_x5107.py` passes 16/16 tests; validation regression slice (`x5100/x5101/x5102/x5103/x5104/x5105/x5106/x5107/x5108`) passes 311/311 |
| X.5.1.8 | Validation Utilities & Helpers | ✅ Completed | Implemented shared validation helper layer covering error factories, schema validators, defaults, resolvers, path helpers, ordering helpers, and `ValidationContext` integration methods consumed by X.5.1.1–X.5.1.7 | X.5.0.0–X.5.0.8 | ✅ `tests/scena/validation/test_validation_utils_x5108.py` passes 98/98 tests; helpers are exercised by the full validation slice |
| X.5.1.9 | Validation Regression Suite | ✅ Completed | Added comprehensive regression layer covering structural drift checks, snapshot baselines, deterministic fingerprint checks, metadata normalization/precedence assertions, error ordering/fix-quality guarantees, cross-pass stability, and fixture-driven full-pipeline validation (`*.chorais`) | X.5.1.0–X.5.1.8 | ✅ `tests/scena/validation/test_validation_regression_x5109.py` passes 18/18 tests; validation regression slice (`x5100..x5109`) passes 329/329 |
| X.5.2 | Expansion and Overlay Semantics | Pending | Inheritance/overlay merge semantics, macro expansion, provenance tracking | X.5.0, X.5.1 | Expansion precedence and conflict behavior are deterministic and test-covered |
| X.5.3 | Canonical Compilation and Lowering | Pending | Compile scena to deterministic canonical execution plan and canonical identity/fingerprint | X.5.0, X.5.1, X.5.2 | Equivalent scenas compile to identical canonical form |
| X.5.4 | Static Guarantees Layer | Pending | Halting precedence consistency, transition validity, schema alignment, determinism preconditions, registry safety | X.5.1, X.5.3 | Pre-execution guarantee checks pass on valid scenas and block invalid ones |
| X.5.5 | Linting and Diagnostics | Pending | Actionable diagnostics, anti-pattern warnings, canonicalization hints, stable diagnostic taxonomy | X.5.1, X.5.3, X.5.4 | Diagnostic code/severity contracts and message fixtures validated |
| X.5.6 | Versioning and Compatibility | Pending | Version tags, migration rules, compatibility matrix, deprecation policy enforcement | X.5.3, X.5.4 | Version compatibility tests and migration checks pass |

## Bundle Progress: X.5.0.0 Scena Semantic Data Model (Foundational Contract)

Summary:
- Implemented foundational immutable scena semantic model contracts under `chorais/scena/` for all pipeline layers.
- Added typed structures for AST, validated, expanded, canonical (CIR), compiled execution plan, semantic errors, versioning, and unified semantic pipeline tuple.
- Added deterministic canonical fingerprint support and conversion constructors between semantic stages.

Code delivered:
- `chorais/scena/ast.py` — Added `ScenaAST`, `StageAST`, `TransitionAST`, `OverlayAST`, `ExpansionAST`, `MetadataAST`, `VersionAST`, plus `ScenaAST.from_effective_ir(...)`.
- `chorais/scena/validated.py` — Added `ValidatedScena`, `ValidatedStage`, `ValidatedTransition`, `ValidatedOverlay`, `ValidatedExpansion`, plus `ValidatedScena.from_ast(...)`.
- `chorais/scena/expanded.py` — Added `ExpandedScena`, `ExpandedStage`, `ExpandedOverlay`, `ExpandedExpansion`, plus `ExpandedScena.from_validated(...)` and cycle metadata fields.
- `chorais/scena/canonical.py` — Added `CanonicalScena`, `CanonicalStage`, `CanonicalTransition`, `CanonicalMetadataSchema`, deterministic ordering normalization, and `fingerprint()`.
- `chorais/scena/compiled.py` — Added `ExecutionPlan`, `ExecutionStage`, `ExecutionTransition`, `ExecutionMetadataContract`, plus `ExecutionPlan.from_canonical(...)`.
- `chorais/scena/errors.py` — Added `ScenaValidationError`, `ScenaExpansionError`, `ScenaCanonicalisationError`, `ScenaCompilationError`, `ScenaVersionError` with required fields (`code`, `message`, `ast_path`, `suggested_fix`, `severity`).
- `chorais/scena/versioning.py` — Added scena version and compatibility models (`ScenaVersion`, `CompatibilityRule`, `MigrationMetadata`, `DeprecationMetadata`, `is_version_compatible`).
- `chorais/scena/types.py` — Added unified `ScenaSemanticPipeline` named tuple.
- `chorais/scena/__init__.py` and `chorais/__init__.py` — Exported new scena semantic package surface.
- `tests/scena/test_scena_data_model_x5000.py` — Added foundational model tests.

Validation summary:
- Focused suite added for X.5.0.0 model contracts.
- Covers AST/validated/expanded/canonical/compiled/error/versioning/pipeline type structure and invariants.

## Bundle Progress: X.5.0.1 Scena AST Model (Semantic Abstract Syntax Tree)

Summary:
- Refined AST layer (X.5.0.0) to match X.5.0.1 specification.
- Updated field names to X.5.0.1 spec: `StageAST.type` (not `stage_type`), `TransitionAST.from_`/`to` (not `source_stage`/`target_stage`).
- Added explicit metadata fields to all AST node types (`StageAST`, `TransitionAST`, `OverlayAST`, `ExpansionAST`).
- Implemented utility helpers: `ast_path()`, `to_dict()`, `pretty_print()`.

Code delivered:
- `chorais/scena/ast.py` — Updated field names, added metadata fields, implemented 3 utility helpers, updated module docstring to X.5.0.1.
- `tests/scena/test_scena_ast_x5001.py` — NEW comprehensive 44-test suite covering structure, immutability, ordering, EffectiveIR conversion, metadata preservation, and all utility helpers.
- `tests/scena/test_scena_data_model_x5000.py` — Updated imports to reference new ast helpers.

Validation summary:
- All 44 X.5.0.1 tests passing.
- All 15 X.5.0.0 tests still passing (44 + 15 = 59 cumulative).
- Zero compilation errors.
- AST layer stable and locked for dependent modules (X.5.0.2, X.5.0.3+).

## Bundle Progress: X.5.0.2 Validated Scena Model (Post-validation Semantic Shape)

Summary:
- Implemented complete validated scena model for X.5.1 consumption.
- Added `ValidatedMetadata` class with schema and error tracking.
- Updated validated node classes to match X.5.0.2 spec: `type` field names, error attachment, status flags.
- Implemented `from_ast()` constructor for placeholder mapping (no validation logic).
- Implemented utility helpers: `to_dict()`, `validation_summary()`, `has_errors`, `is_valid` properties.

Code delivered:
- `chorais/scena/validated.py` — Complete rewrite per X.5.0.2 spec. Added `ValidatedMetadata`, updated all validated node types, implemented helpers, updated module docstring to X.5.0.2.
- `tests/scena/test_validated_scena_x5002.py` — NEW comprehensive 50-test suite covering structure, immutability, ordering, error attachment, metadata validation, AST conversion, and utility helpers.
- `chorais/scena/expanded.py` — Updated `from_validated()` to extract metadata values from `ValidatedMetadata` objects.
- `tests/scena/test_scena_data_model_x5000.py` — Updated tests for field removal compatibility.

Validation summary:
- All 50 X.5.0.2 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 tests still passing (50 + 44 + 15 = 109 cumulative).
- Zero compilation errors.
- Validated scena layer stable and ready for X.5.1 validation logic.

## Bundle Progress: X.5.0.3 Expanded Scena Model (Macro Expansion Layer)

Summary:
- Implemented complete expanded scena model for X.5.2 consumption.
- Added new classes: `ExpandedMetadata`, `ExpansionOrigin`, `ExpansionTraceEntry`, `ExpandedTransition`.
- Replaced old structure (overlays, expansions, cycle fields) with expansion tracing and origin tracking.
- Implemented `from_validated()` constructor for placeholder mapping (expansion logic in X.5.2).
- Implemented utility helpers: `to_dict()`, `expansion_summary()`, `has_errors` property.

Code delivered:
- `chorais/scena/expanded.py` — Complete rewrite per X.5.0.3 spec. Added 5 new core classes, removed old fields (overlays, expansions, cycle_detected, cycle_path, expansion_order, resolution_trace), implemented helpers, updated module docstring to X.5.0.3.
- `tests/scena/test_expanded_scena_x5003.py` — NEW comprehensive 40-test suite covering structure, immutability, ordering, error attachment, expansion tracing, origin tracking, validated-to-expanded mapping, and utility helpers.
- `chorais/scena/__init__.py` — Updated imports to export new expanded layer classes (ExpandedMetadata, ExpandedTransition, ExpansionOrigin, ExpansionTraceEntry).
- `chorais/scena/canonical.py` — Updated `from_expanded()` to map new ExpandedStage/ExpandedTransition structure and extract version as string, stage order/rank derived from position.
- `tests/scena/test_scena_data_model_x5000.py` — Updated test to expect new ExpandedScena fields (expansion_trace, has_errors).

Validation summary:
- All 40 X.5.0.3 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 tests still passing (40 + 50 + 44 + 15 = 149 cumulative).
- Zero compilation errors.
- Expanded scena layer stable and ready for X.5.2 macro expansion logic.

## Bundle Progress: X.5.0.4 Canonical Internal Representation (CIR) — Semantic Normal Form

Summary:
- Implemented complete canonical scena model (CIR) — the semantic normal form for deterministic replay, governance, and compilation.
- Added new classes: `CanonicalVersion`, `CanonicalOrigin`, `CanonicalMetadata`, `CanonicalStage`, `CanonicalTransition`, `CanonicalScena`.
- Redesigned canonical layer to focus on determinism, fingerprinting, and hashability for governance and replay safety.
- Implemented stable hashing methods: `ordering_hash()` for replay determinism, `structure_hash()` for governance and diffing.
- Implemented `from_expanded()` constructor for placeholder mapping (canonicalisation logic in X.5.3).
- Implemented utility helpers: `to_dict()`, `to_string()`, `has_errors` property.

Code delivered:
- `chorais/scena/canonical.py` — Complete rewrite per X.5.0.4 spec. Added 6 core CIR classes, removed old metadata schema structure, implemented stable hashing, fingerprinting, and helpers, updated module docstring to X.5.0.4.
- `tests/scena/test_canonical_scena_x5004.py` — NEW comprehensive 44-test suite covering structure, immutability, deterministic ordering, fingerprinting stability, error attachment, placeholder mapping, and acceptance criteria.
- `chorais/scena/compiled.py` — Updated `from_canonical()` to map new CanonicalStage/CanonicalTransition structure and handle CanonicalVersion.
- `tests/scena/test_scena_data_model_x5000.py` — Updated test to use `structure_hash()` instead of old `fingerprint()`.

Validation summary:
- All 44 X.5.0.4 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 + 40 X.5.0.3 tests still passing (44 + 40 + 50 + 44 + 15 = 193 cumulative).
- Zero compilation errors.
- Canonical scena layer is the semantic normal form, ready for X.5.3 canonicalisation logic and X.5.4 compiler.

## Bundle Progress: X.5.1.4 Overlay & Expansion Pre-Validation

Summary:
- Added slot-4 concrete pass `OverlayExpansionPreValidationPass` to enforce pre-expansion structural/reference checks for overlays and expansions.
- Added deterministic validated artifact construction for overlays/expansions with per-entity error attachment.
- Added metadata schema validation for `overlay.metadata` and `expansion.metadata` scopes with fallback to root metadata schema.

Code delivered:
- `chorais/scena/validation/passes/overlay_expansion_prevalidation.py` (new)
- `chorais/scena/validation/engine.py` (slot 4 registration)
- `chorais/scena/validation/passes/__init__.py` (pass export)
- `chorais/scena/validation/__init__.py` (pass export)
- `tests/scena/validation/test_overlay_expansion_prevalidation_x5104.py` (new, 16 tests)

Validation summary:
- `python -m unittest -v tests.scena.validation.test_overlay_expansion_prevalidation_x5104` → 16/16 passing.
- `python -m unittest tests.scena.validation.test_validation_engine_x5100 tests.scena.validation.test_stage_validation_x5101 tests.scena.validation.test_transition_validation_x5102 tests.scena.validation.test_metadata_validation_x5103 tests.scena.validation.test_validation_utils_x5108 tests.scena.validation.test_overlay_expansion_prevalidation_x5104` → 254/254 passing.
- Later repository follow-up resolved the previously unrelated circular-import failure and refreshed canon-status artifacts.
- Full discovery now passes at 2953 tests, 0 failures, 16 skipped.

## Bundle Progress: X.5.1.5 Version Validation Rules

Summary:
- Completed slot-5 `VersionValidationPass` for strict semver validation before expansion/canonicalisation.
- Added version structure checks for raw/component consistency, prerelease/build validation, engine compatibility evaluation, feature deprecation/removal checks, and semver constraint validation.
- Attached structured `_version` metadata to validated root metadata only when explicit version directives are declared, preserving prior metadata-pass contracts.

Code delivered:
- `chorais/scena/validation/passes/version_validation.py`
- `chorais/scena/validation/engine.py` (slot 5 registration)
- `chorais/scena/validation/passes/__init__.py` (pass export)
- `chorais/scena/validation/__init__.py` (pass export)
- `tests/scena/validation/test_version_validation_x5105.py` (new, 24 tests including prerelease/build/constraint edge cases)

Validation summary:
- `python -m unittest tests.scena.validation.test_version_validation_x5105` → 24/24 passing.
- `python -m unittest tests.scena.validation.test_validation_engine_x5100 tests.scena.validation.test_stage_validation_x5101 tests.scena.validation.test_transition_validation_x5102 tests.scena.validation.test_metadata_validation_x5103 tests.scena.validation.test_overlay_expansion_prevalidation_x5104 tests.scena.validation.test_version_validation_x5105 tests.scena.validation.test_validation_utils_x5108` → 278/278 passing.
- `python -m unittest discover` → 2958 tests run, 0 failures, 16 skipped after canon-status refresh.

## Bundle Progress: X.5.1.6 Validation Error Aggregation & Mapping

Summary:
- Added final `ErrorAggregationPass` to normalize all collected validation errors before `ValidatedScena` construction.
- Implemented AST→semantic path derivation, semantic→AST backfill, default origin attachment, severity normalization, grouping by category/path/code, and deterministic final ordering.
- Extended `ValidatedScena` with `has_warnings`, `error_count()`, and `error_summary()` helpers for DX and downstream governance.

Code delivered:
- `chorais/scena/validation/passes/error_aggregation.py` (new)
- `chorais/scena/validation/context.py` (aggregated/grouped error state)
- `chorais/scena/validation/engine.py` (final pass registration and aggregated error consumption)
- `chorais/scena/validation/passes/__init__.py` (pass export)
- `chorais/scena/validation/__init__.py` (pass export)
- `chorais/scena/validation/utils.py` (semantic-path-aware `sort_errors()`)
- `chorais/scena/validated.py` (error helper methods/properties)
- `tests/scena/validation/test_error_aggregation_x5106.py` (new, 14 tests)
- `tests/scena/validation/test_validation_engine_x5100.py` (engine slot expectations updated)
- `tests/scena/validation/test_validation_utils_x5108.py` (ordering helper expectations updated)
- `tests/scena/validation/test_version_validation_x5105.py` (minor version mismatch expectation aligned to aggregated severity policy)

Validation summary:
- `python -m unittest tests.scena.validation.test_error_aggregation_x5106` → 14/14 passing.
- `python -m unittest tests.scena.validation.test_validation_engine_x5100 tests.scena.validation.test_stage_validation_x5101 tests.scena.validation.test_transition_validation_x5102 tests.scena.validation.test_metadata_validation_x5103 tests.scena.validation.test_overlay_expansion_prevalidation_x5104 tests.scena.validation.test_version_validation_x5105 tests.scena.validation.test_error_aggregation_x5106 tests.scena.validation.test_validation_utils_x5108` → 294/294 passing.
- `python -m unittest discover` → 2974 tests run, 0 failures, 16 skipped after canon-status refresh.

## Bundle Progress: X.5.1.7 Validation Determinism & Ordering Rules

Summary:
- Added final `DeterminismValidationPass` after error aggregation to canonicalize the validated scena structure before expansion.
- Implemented deterministic stage and transition ordering with stable integer indices starting at 0.
- Added recursive metadata normalization, final error ordering verification, and deterministic structure preparation for downstream hashing/canonicalisation.

Code delivered:
- `chorais/scena/validation/passes/determinism_validation.py` (new)
- `chorais/scena/validation/engine.py` (final pass order now `... -> error_aggregation -> determinism_validation`)
- `chorais/scena/validation/passes/__init__.py` (pass export)
- `chorais/scena/validation/__init__.py` (pass export)
- `chorais/scena/validated.py` (added deterministic `index` fields for stages/transitions and placeholder index assignment)
- `tests/scena/validation/test_determinism_validation_x5107.py` (new, 16 tests)
- `tests/scena/validation/test_validation_engine_x5100.py` (default engine expectations updated)
- `tests/scena/validation/test_error_aggregation_x5106.py` (slot-order expectation updated)

Validation summary:
- `python -m unittest tests.scena.validation.test_determinism_validation_x5107` → 16/16 passing.
- `python -m unittest tests.scena.validation.test_validation_engine_x5100 tests.scena.validation.test_stage_validation_x5101 tests.scena.validation.test_transition_validation_x5102 tests.scena.validation.test_metadata_validation_x5103 tests.scena.validation.test_overlay_expansion_prevalidation_x5104 tests.scena.validation.test_version_validation_x5105 tests.scena.validation.test_error_aggregation_x5106 tests.scena.validation.test_determinism_validation_x5107 tests.scena.validation.test_validation_utils_x5108` → 311/311 passing.
- `python -m unittest discover` → 2991 tests run, 0 failures, 16 skipped after 2026-04-04 venv canon-status refresh.

## Bundle Progress: X.5.0.5 Execution Plan Model (Final Runtime Artifact)

Summary:
- Implemented complete execution plan model (final semantic artifact consumed by runtime).
- Added 8 core classes: `ExecutionVersion`, `ExecutionOrigin`, `ExecutionMetadata`, `ExecutionMetadataContract`, `HaltingRule`, `ExecutionStage`, `ExecutionTransition`, `ExecutionPlan`.
- Implemented `from_canonical()` constructor for mapping CanonicalScena → ExecutionPlan (placeholder mapping, no compilation logic).
- Implemented utility helpers: `to_dict()`, `runtime_hash()`, `to_string()`, `has_errors` property.

Code delivered:
- `chorais/scena/compiled.py` — Complete rewrite per X.5.0.5 spec. Added 8 core execution plan classes, implemented helpers, updated module docstring to X.5.0.5.
- `tests/scena/test_execution_plan_x5005.py` — NEW comprehensive 53-test suite covering structure, immutability, deterministic ordering, fingerprinting, error attachment, canonical mapping, and acceptance criteria.
- `chorais/scena/__init__.py` — Updated imports to export all 8 new ExecutionPlan classes.
- `tests/scena/test_scena_data_model_x5000.py` — Updated tests to use ExecutionPlan new structure (ExecutionVersion object, to_dict() method).

Validation summary:
- All 53 X.5.0.5 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 + 40 X.5.0.3 + 44 X.5.0.4 tests still passing (53 + 44 + 40 + 50 + 44 + 15 = 246 cumulative).
- Zero compilation errors.
- ExecutionPlan layer is complete and ready for X.6 runtime engine consumption.

## Bundle Progress: X.5.0.6 Scena Error Model (Unified, typed, structured error definitions)

Summary:
- Refactored and significantly enhanced error model as authoritative, unified error taxonomy for all semantic passes.
- Replaced `ScenaSemanticError` base class with clearer `ScenaError` base class.
- Added `ErrorOrigin` class for error provenance tracking (source_type, source_name, path).
- Enhanced all error classes with new fields: `semantic_path`, `origin`, and severity literal types.
- Added 5 specific error types: `ScenaValidationError`, `ScenaExpansionError`, `ScenaCanonicalisationError`, `ScenaCompilationError`, `ScenaVersionError`.
- Special enhancement for `ScenaExpansionError`: `cycle_trace` field for cycle detection debugging.
- Special enhancement for `ScenaCompilationError`: `runtime_context` field for execution context debugging.
- Implemented utility helpers: `pretty()` (developer-friendly formatting), `with_path()` (error enrichment), `with_fix()` (suggested fix enrichment).

Code delivered:
- `chorais/scena/errors.py` — Complete refactor per X.5.0.6 spec. Base class renamed from `ScenaSemanticError` to `ScenaError` with backward compatibility alias. Added `ErrorOrigin` class, enhanced all error types and helpers, updated module docstring to X.5.0.6.
- `tests/scena/test_scena_errors_x5006.py` — NEW comprehensive 59-test suite covering origin structure, error structure, immutability, serialization, pretty formatting, enrichment, subclass existence, special fields, exception behavior, and acceptance criteria.
- `chorais/scena/__init__.py` — Updated imports to export ErrorOrigin and ScenaError.

Validation summary:
- All 59 X.5.0.6 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 + 40 X.5.0.3 + 44 X.5.0.4 + 53 X.5.0.5 tests still passing (59 + 53 + 44 + 40 + 50 + 44 + 15 = 305 cumulative).
- Zero compilation errors.
- Error model is unified, typed, immutable, and ready for consumption by X.5.1–X.5.4 semantic passes.

## Bundle Progress: X.5.0.7 Scena Versioning Model (Semantic versioning, compatibility, migration, deprecation)

Summary:
- Implemented complete semantic versioning and compatibility model for X.5 evolution and compatibility tracking.
- Enhanced `ScenaVersion` with full semantic version parsing support (major.minor.patch-prerelease+build).
- Added `VersionCompatibility` class for compatibility rules and matrices.
- Added `VersionMigrationRule` class for version migration pathways.
- Added `VersionDeprecation` class for deprecation metadata and timelines.
- Implemented comparison operators using `@total_ordering` decorator for version ordering.
- Implemented utility helper functions: `parse_version()`, `format_version()`, `compare_versions()`, `is_breaking_change()`, `is_compatible()`.

Code delivered:
- `chorais/scena/versioning.py` — Complete refactor per X.5.0.7 spec. Enhanced ScenaVersion class, added 3 new classes (VersionCompatibility, VersionMigrationRule, VersionDeprecation), implemented comparison operators and helper functions, updated module docstring to X.5.0.7.
- `tests/scena/test_scena_versioning_x5007.py` — NEW comprehensive 54-test suite covering version structure, parsing (basic/prerelease/build/combined formats), formatting, comparison operators, breaking change detection, compatibility checking, migration rules, deprecation metadata, serialization, and acceptance criteria.
- `chorais/scena/__init__.py` — Updated imports to export new versioning classes.

Validation summary:
- All 54 X.5.0.7 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 + 40 X.5.0.3 + 44 X.5.0.4 + 53 X.5.0.5 + 59 X.5.0.6 tests still passing (54 + 59 + 53 + 44 + 40 + 50 + 44 + 15 = 359 cumulative).
- Zero compilation errors.
- Versioning model is complete, deterministic, and ready for consumption by X.5.6 (Versioning and Compatibility) and integration with all other X.5 passes.

## Bundle Progress: X.5.0.8 Unified Semantic Pipeline Type (Semantic pipeline container and lifecycle manager)

Summary:
- Implemented the unified semantic pipeline container that standardises how all X.5.x modules pass scena state between semantic stages.
- Enhanced `ScenaSemanticPipeline` NamedTuple with immutable, typed structure representing the full scena lifecycle.
- Added helper constructors: `from_ast()`, `with_validated()`, `with_expanded()`, `with_canonical()`, `with_compiled()`.
- Added stage ordering enforcement: prevents out-of-order attachment (e.g., cannot add canonical before expanded).
- Added error aggregation: `has_errors` property that checks all stages for errors deterministically.
- Added utility helpers: `stage()` (retrieve by name), `to_dict()` (serialization), `summary()` (developer introspection).

Code delivered:
- `chorais/scena/types.py` — Complete enhancement per X.5.0.8 spec. Expanded ScenaSemanticPipeline NamedTuple with 5 helper methods, 1 property, 3 utility helpers, and comprehensive docstrings; updated module docstring to X.5.0.8.
- `tests/scena/test_semantic_pipeline_x5008.py` — NEW comprehensive 48-test suite covering structure, immutability, constructors, stage ordering, error aggregation, stage retrieval, serialization, developer introspection, and acceptance criteria.
- `chorais/scena/__init__.py` — Already exported ScenaSemanticPipeline from original X.5.0.0 implementation.

Validation summary:
- All 48 X.5.0.8 tests passing.
- All 15 X.5.0.0 + 44 X.5.0.1 + 50 X.5.0.2 + 40 X.5.0.3 + 44 X.5.0.4 + 53 X.5.0.5 + 59 X.5.0.6 + 54 X.5.0.7 tests still passing (48 + 54 + 59 + 53 + 44 + 40 + 50 + 44 + 15 = 407 cumulative).
- Zero compilation errors.
- Pipeline type is immutable, typed, deterministic, and ready to be the semantic backbone for all X.5.1–X.5.4 validating/expanding/canonicalising/compiling passes and X.7.x deployment/versioning passes.

## Bundle Progress: X.5.1.0 Validation Framework Architecture & Entry Point

Summary:
- Implemented the validation framework root — the engine, context, pass protocol, and entry point consumed by all X.5.1.x passes.
- Created `chorais/scena/validation/` package with 5 modules: `__init__.py`, `context.py`, `passes.py`, `engine.py`, `api.py`.
- `ValidationContext`: shared mutable context (errors-only mutable), stage/transition indexes, helper methods (add_error, resolve_stage, resolve_transition, resolve_schema, has_errors, error_count), convenience constructor `for_ast()`.
- `ValidationPass`: `@runtime_checkable` Protocol requiring `run(ctx) -> None`; `NoOpValidationPass` placeholder for unimplemented slots.
- `ValidationEngine`: orchestrates passes in deterministic order; `run()` builds fresh context, executes passes, sorts errors (severity→ast_path→code→message), maps AST→ValidatedScena; `register_pass()` for dynamic registration; `default_engine()` factory with 6 named slots.
- `validate_scena()`: sole public entry point in `api.py`; wraps default_engine().run().

Code delivered:
- `chorais/scena/validation/__init__.py` — Package exports: validate_scena, ValidationEngine, ValidationContext, ValidationPass, NoOpValidationPass.
- `chorais/scena/validation/context.py` — ValidationContext dataclass with mutable errors list, immutable AST/registry/index fields, and lookup helpers.
- `chorais/scena/validation/passes.py` — ValidationPass Protocol and NoOpValidationPass.
- `chorais/scena/validation/engine.py` — ValidationEngine with deterministic pass orchestration, error sorting, and AST→ValidatedScena builder.
- `chorais/scena/validation/api.py` — validate_scena() public entry point.
- `tests/scena/validation/__init__.py` — Test package init.
- `tests/scena/validation/test_validation_engine_x5100.py` — NEW comprehensive 73-test suite covering imports, context structure, context helpers, pass protocol, engine structure, orchestration, default engine slots/ordering, entry point, error sorting, determinism, placeholder mapping, and acceptance criteria.

Validation summary:
- All 74 X.5.1.0 tests passing (73 at initial completion; 1 additional test added during X.5.1.7 engine re-ordering work).
- All 407 X.5.0.x tests still passing. Cumulative: 481/481 tests passing.
- Zero compilation errors.
- Framework is the root for all X.5.1.x validation passes. X.5.1.1–X.5.1.8 plug in by replacing NoOp slots or registering additional passes.

## Bundle Progress: X.5.1.1 Stage Validation Rules

Summary:
- Added slot-1 concrete pass `StageValidationPass` to validate all stage definitions and produce deterministic `ValidatedStage` output.
- Implemented 5-phase stage validation: name validation, type/category validation, config schema validation with defaults, metadata schema validation, and reference/dependency validation.
- Extended `ValidationContext` with `validated_stages` output container and `stage_index` deterministic remap.
- Updated engine builder to consume pass-produced validated stages (instead of AST-only fallback mapping).

Code delivered:
- `chorais/scena/validation/passes/stage_validation.py` (new)
- `chorais/scena/validation/engine.py` (slot 1 registration)
- `chorais/scena/validation/passes/__init__.py` (pass export)
- `chorais/scena/validation/__init__.py` (pass export)
- `tests/scena/validation/test_stage_validation_x5101.py` (new, 26 tests)

Stage pass implements:
- Name checks: `SCENA_STAGE_INVALID_NAME`, `SCENA_STAGE_DUPLICATE_NAME`, `SCENA_STAGE_RESERVED_NAME`
- Type/category checks: `SCENA_STAGE_UNKNOWN_TYPE`, `SCENA_STAGE_TYPE_MISMATCH`
- Config checks: `SCENA_STAGE_CONFIG_MISSING_REQUIRED`, `SCENA_STAGE_CONFIG_TYPE_MISMATCH`, `SCENA_STAGE_CONFIG_INVALID_FIELD`, `SCENA_STAGE_CONFIG_UNKNOWN_FIELD`
- Metadata checks: `SCENA_STAGE_METADATA_INVALID`, `SCENA_STAGE_METADATA_TYPE_MISMATCH`
- Reference checks: `SCENA_STAGE_REFERENCE_INVALID`, `SCENA_STAGE_REFERENCE_UNKNOWN` (provider/memory/persona/cluster + `depends_on`)
- Deterministic stage ordering via `sort_stages()` and stage index remap

Validation summary:
- All 26 X.5.1.1 tests passing.
- Regression checks passing:
  - X.5.1.0 framework suite: 73/73 (historical; current count is 74)
  - X.5.1.8 utility suite: 98/98
- Historical cumulative marker retained for traceability; current suite counts are captured in the Ticket Intake Board and Session Summary table.

## Bundle Progress: X.5.1.8 Validation Utilities & Helpers

- Added 6 utility modules to `chorais/scena/validation/`:
  - `errors.py` — error factory helpers (`error`, `error_for_field`, `error_for_missing`, `error_for_invalid_type`, `error_for_invalid_enum`, `attach_origin`)
  - `schemas.py` — schema validators (`validate_schema`, `validate_metadata_schema`, `validate_config_schema`) with simplified JSON Schema support: required, type, enum, nested dict, list items, union types
  - `defaults.py` — default resolvers (`apply_defaults`, `merge_defaults`, `resolve_missing_fields`); all non-destructive
  - `resolvers.py` — reference resolvers (`resolve_stage`, `resolve_transition`, `resolve_schema`, `resolve_metadata_schema`); active error/warning attachment on misses
  - `utils.py` — type validators (`is_string`, `is_number`, `is_boolean`, `is_list_of`, `is_dict`, `is_valid_identifier`) + ordering helpers (`sort_dict_by_key`, `sort_errors`, `sort_stages`, `sort_transitions`)
  - `paths.py` — AST/semantic path constructors (`ast_path_for`, `semantic_path_for`, `path_join`)
- Extended `ValidationContext` with `apply_defaults()` and `validate_metadata()` methods (lazy imports to avoid module-load cycles).
- Updated `chorais/scena/validation/__init__.py` to export all 31 new public symbols.
- Created `tests/scena/validation/test_validation_utils_x5108.py` — NEW comprehensive 98-test suite covering type validators, error helpers, path utilities, schema validation, default resolution, reference resolvers, ordering helpers, context integration, and acceptance criteria.

Key design decisions:
- `validation/errors.py` is distinct from `chorais/scena/errors.py` — the former has factory helpers, the latter has the dataclasses.
- Booleans are never accepted as "number" type (Python's `bool` is a subclass of `int`; must be handled explicitly).
- `resolve_schema()` emits a *warning* on miss; `resolve_metadata_schema()` is *silent* on miss.
- Standard error codes: X5-VAL-001 (missing), X5-VAL-002 (type), X5-VAL-003 (enum), X5-VAL-010 (generic), X5-REF-001/002/003 (reference).
- `TYPE_CHECKING` guard used in `resolvers.py` to import `ValidationContext` without a runtime cycle.

Validation summary:
- All 98 X.5.1.8 tests passing.
- All 481 prior tests still passing. Cumulative: 579/579 tests passing.
- Zero compilation errors.

## Bundle Progress: X.5.1.2 Transition Validation Rules

- Added `TransitionValidationPass` in `chorais/scena/validation/passes/transition_validation.py`.
- Registered transition pass in canonical slot 2 of `ValidationEngine.default_engine()`.
- Extended validation context with `validated_transitions` output container and deterministic transition index remap support.
- Updated engine builder to consume pass-produced validated transitions (instead of AST-only fallback mapping).
- Transition pass implements:
  - endpoint existence checks (`SCENA_TRANSITION_UNKNOWN_FROM_STAGE`, `SCENA_TRANSITION_UNKNOWN_TO_STAGE`)
  - endpoint kind legality/direction checks (`SCENA_TRANSITION_TYPE_MISMATCH`, `SCENA_TRANSITION_ILLEGAL`, `SCENA_TRANSITION_INVALID_DIRECTION`)
  - condition validation and syntax helper (`validate_condition_syntax`) with unknown stage reference checks
  - metadata schema validation with transition-specific code mapping (`SCENA_TRANSITION_METADATA_INVALID`, `SCENA_TRANSITION_METADATA_TYPE_MISMATCH`)
  - deterministic transition ordering via `sort_transitions()`
- Exported `TransitionValidationPass` through both `validation/passes/__init__.py` and `validation/__init__.py`.
- Added `tests/scena/validation/test_transition_validation_x5102.py` (21 tests): endpoint, legality, condition, metadata, construction, context attachment, determinism.

Validation summary:
- All 21 X.5.1.2 tests passing.
- Regression checks passing:
  - X.5.1.0 framework suite: 73/73
  - X.5.1.1 stage suite: 26/26
  - X.5.1.8 utility suite: 98/98
- Full suite (venv): 2896 tests run, OK (skipped=1).

## Bundle Progress: X.5.1.3 Metadata Validation Rules

- Added `MetadataValidationPass` in `chorais/scena/validation/passes/metadata_validation.py`.
- Registered metadata pass in canonical slot 3 of `ValidationEngine.default_engine()`.
- Extended `ValidationContext` with metadata attachment containers:
  - `validated_metadata` (scena root)
  - `validated_overlays`
  - `validated_expansions`
  - plus existing stage/transition validated containers consumed by metadata inheritance logic.
- Updated engine builder to consume pass-produced metadata outputs for root, overlays, and expansions.
- Metadata pass implements:
  - metadata block discovery across root, stages, transitions, overlays, expansions
  - schema resolution from `ctx.metadata_schemas` plus registry fallback (`providers/memory/personas/clusters` payload `metadata_schema`)
  - structure/type/required checks with X.5.1.8 schema validators
  - unknown key handling (`SCENA_METADATA_UNKNOWN_FIELD`) with schema-driven severity
  - schema-driven default resolution (`resolve_missing_fields`)
  - inheritance validation and deterministic merge rules:
    - root -> stage
    - stage(from_) -> transition
    - target stage -> overlay
    - source stage -> expansion
  - inheritance conflict/type mismatch reporting (`SCENA_METADATA_INHERITANCE_CONFLICT`, `SCENA_METADATA_INHERITANCE_TYPE_MISMATCH`)
  - deterministic metadata value ordering via `sort_dict_by_key`
- Exported `MetadataValidationPass` via both passes package and validation package root.
- Added `tests/scena/validation/test_metadata_validation_x5103.py` (22 tests) covering schema resolution, structure/type checks, defaults, inheritance, construction/attachment, and determinism.

Validation summary:
- All 22 X.5.1.3 tests passing.
- Regression checks passing:
  - X.5.1.0 framework suite: 73/73
  - X.5.1.1 stage suite: 26/26
  - X.5.1.2 transition suite: 21/21
  - X.5.1.8 utility suite: 98/98
- Full suite (venv): 2918 tests run, OK (skipped=1).

## Bundle Progress: X.5.1.9 Validation Regression Suite

Summary:
- Added dedicated regression safety net for the entire validation subsystem, designed to fail on semantic drift, ordering drift, and contract drift.
- Added governance-grade snapshot assertions with explicit expected/actual unified diffs for fast diagnosis.
- Included the two recently implemented hardening concerns directly in regression coverage:
  - suggested-fix quality assertions (all emitted errors must include non-empty `suggested_fix`)
  - precedence lattice assertions (local explicit > inherited > schema default) for metadata normalization behavior.

Code delivered:
- `tests/scena/validation/test_validation_regression_x5109.py` (new, 18 tests)
- `tests/fixtures/scena/validated/snapshots/validated_scena_snapshot.json` (new)
- `tests/fixtures/scena/validated/snapshots/validated_metadata_snapshot.json` (new)
- `tests/fixtures/scena/validated/snapshots/validated_transitions_snapshot.json` (new)
- `tests/fixtures/scena/validated/snapshots/validated_errors_snapshot.json` (new)
- `tests/fixtures/scena/validated/snapshots/pipeline_minimal_validated_snapshot.json` (new)
- `tests/fixtures/scena/pipeline/minimal.chorais` (new)
- `tests/fixtures/scena/pipeline/full.chorais` (new)

Regression coverage:
- Structural stability: validates dataclass field contracts, component typing, and immutability invariants.
- Snapshot stability: validated scena / metadata / transitions / error sets compared to deterministic fixtures.
- Determinism: repeat-run equality + deterministic fingerprint checks + index determinism checks.
- Metadata normalization: recursive key ordering checks and precedence-lattice behavior checks.
- Error ordering: canonical severity→semantic_path→ast_path→code→message ordering checks.
- Cross-pass stability: default engine pass-order contract + integrated full validation stability checks.
- Full-pipeline fixture stability: `.chorais` fixture parse -> IR build -> effective IR -> `ScenaAST.from_effective_ir` -> validation -> snapshot/determinism checks.

Validation summary:
- `python -m unittest tests.scena.validation.test_validation_regression_x5109` → 18/18 passing.
- `python -m unittest tests.scena.validation.test_validation_regression_x5109 tests.scena.validation.test_validation_engine_x5100 tests.scena.validation.test_stage_validation_x5101 tests.scena.validation.test_transition_validation_x5102 tests.scena.validation.test_metadata_validation_x5103 tests.scena.validation.test_overlay_expansion_prevalidation_x5104 tests.scena.validation.test_version_validation_x5105 tests.scena.validation.test_error_aggregation_x5106 tests.scena.validation.test_determinism_validation_x5107 tests.scena.validation.test_validation_utils_x5108` → 329/329 passing.
- `python -m unittest discover` → 3009 tests run, 0 failures, 16 skipped (after 2026-04-04 venv canon-status refresh).

## Decision Log

- 2026-04-03: X.5 baseline accepted as a semantics-first epic with strict separation from runtime execution behavior.
- 2026-04-03: Canonical scena normalization selected as the single semantic source consumed by validation, compilation, static guarantees, and linting.
- 2026-04-03: Deterministic compilation identity is required so semantically equivalent scenas collapse to the same canonical form.
- 2026-04-03: Expansion origin and tracing implemented in X.5.0.3 to support macro expansion debugging and provenance tracking in X.5.2.
- 2026-04-03: CIR is the semantic normal form with dual hashing: ordering_hash() for replay determinism, structure_hash() for governance and diffing.
- 2026-04-03: ExecutionPlan is the final semantic artifact ready for runtime consumption; includes halting rules, metadata contracts, and runtime fingerprints.
- 2026-04-03: Error model unified under ScenaError base class with typed subclasses; ErrorOrigin provides provenance; utility helpers enable non-mutating enrichment; ready for all X.5.1–X.5.4 passes.
- 2026-04-03: Versioning model implemented with semantic version parsing (major.minor.patch-prerelease+build), compatibility rules, migration metadata, deprecation tracking; ready for X.5.6 and X.5.7.
- 2026-04-03: Unified semantic pipeline type implemented as the semantic backbone; NamedTuple-based immutable container with helper constructors, stage ordering enforcement, error aggregation, and utility helpers; standardises all X.5.x module communication.
- 2026-04-03: Validation framework architecture (X.5.1.0) implemented as `chorais/scena/validation/` package; pluggable ValidationPass protocol, ValidationContext shared state, ValidationEngine with deterministic pass ordering and error sorting, validate_scena() as sole public entry point; all X.5.1.1–X.5.1.8 pass slots registered as NoOp placeholders awaiting replacement.
- 2026-04-03: Validation framework architecture (X.5.1.0) implemented as `chorais/scena/validation/` package; pluggable ValidationPass protocol, ValidationContext shared state, ValidationEngine with deterministic pass ordering and error sorting, validate_scena() as sole public entry point; all X.5.1.1–X.5.1.8 pass slots registered as NoOp placeholders awaiting replacement.
- 2026-04-03: Validation utilities (X.5.1.8) added: 6 utility modules (errors.py, schemas.py, defaults.py, resolvers.py — plus previously-created utils.py, paths.py); ValidationContext extended with apply_defaults() and validate_metadata() helpers; all utilities exported from validation package __init__; provides consistent error factories, schema validation, default resolution, and reference resolution for all X.5.1.1–X.5.1.7 passes.
- 2026-04-04: Stage validation (X.5.1.1) implemented via `StageValidationPass` with deterministic validated stage materialisation, stage index remap, schema/default-driven config checks, metadata validation, and registry/cross-stage reference checks.
- 2026-04-04: Transition validation (X.5.1.2) implemented via `TransitionValidationPass` with endpoint legality checks, condition syntax/reference checks, metadata validation, deterministic validated transition materialisation, and transition index remap.
- 2026-04-04: Metadata validation (X.5.1.3) implemented via `MetadataValidationPass` with schema resolution across context/registry, metadata structure/type/default checks, deterministic inheritance merge rules, and validated metadata attachment across root/stages/transitions/overlays/expansions.
- 2026-04-04: Precedence lattice decision ratified for semantic passes and upcoming expansion work: local explicit value > overlay patch value > inherited value > schema default > implicit absence. Inheritance base chain remains root -> stage -> transition and root -> overlay/expansion. This closes the ambiguity risk and sets deterministic merge expectations for X.5.2/X.5.3.
- 2026-04-04: Validation error helper policy strengthened so pass-level `error(...)` calls always attach actionable `suggested_fix` guidance via default code-class mappings; schema-remapped errors now preserve original fix hints.
- 2026-04-04: Validation regression layer (X.5.1.9) completed with deterministic snapshots, fixture-driven full-pipeline checks, canonical ordering assertions, and governance-safe diff diagnostics; this closes the X.5.1 epic safety-net requirement.

## Gap Parking Lot (To Resolve At End)

- (Resolved 2026-04-04) Final precedence lattice confirmed: local explicit > overlay patch > inherited > schema default > implicit absence.
- Confirm whether compatibility policy is hard-error vs warning by version band.
- Confirm minimum provenance metadata required in compiled semantic artifacts.
- Confirm deterministic ordering policy for all custom stage injection paths.

## Session Summary (Current as of 2026-04-04 X.5.1.9 completion)

**Completed bundles (X.5.0.0–X.5.1.8) — current test counts:**

| Bundle | Title | Tests |
|---|---|---|
| X.5.0.0 | Foundational data model | 15 |
| X.5.0.1 | AST layer | 44 |
| X.5.0.2 | Validated layer | 50 |
| X.5.0.3 | Expanded layer | 40 |
| X.5.0.4 | Canonical CIR | 44 |
| X.5.0.5 | ExecutionPlan | 53 |
| X.5.0.6 | Error Model | 59 |
| X.5.0.7 | Versioning Model | 54 |
| X.5.0.8 | Unified Semantic Pipeline Type | 48 |
| X.5.1.0 | Validation Framework Architecture & Entry Point | 74 |
| X.5.1.1 | Stage Validation Rules | 26 |
| X.5.1.2 | Transition Validation Rules | 21 |
| X.5.1.3 | Metadata Validation Rules | 22 |
| X.5.1.4 | Overlay & Expansion Pre-Validation | 16 |
| X.5.1.5 | Version Validation Rules | 24 |
| X.5.1.6 | Validation Error Aggregation & Mapping | 14 |
| X.5.1.7 | Validation Determinism & Ordering Rules | 16 |
| X.5.1.8 | Validation Utilities & Helpers | 98 |
| X.5.1.9 | Validation Regression Suite | 18 |
| **Total** | **20 suites** | **736** |

Full repository discovery: **3009 tests run, 0 failures, 16 skipped** (after 2026-04-04 venv canon-status refresh).

Implementation summary:
- Created complete semantic pipeline from EffectiveIR → AST → Validated → Expanded → Canonical → ExecutionPlan.
- All 9 semantic foundation layers implemented as immutable frozen dataclasses with deterministic hashing.
- Unified, typed error model with provenance tracking ready for all semantic passes.
- Complete semantic versioning model with compatibility, migration, and deprecation support.
- Unified semantic pipeline container type serving as semantic backbone for all X.5.x and X.7.x module communication.
- Validation framework (`chorais/scena/validation/`) with engine, context, pass protocol, and entry point; all X.5.1.1–X.5.1.9 passes fully implemented.
- Final engine pass order: `stage_validation → transition_validation → metadata_validation → overlay_expansion_prevalidation → version_validation → error_aggregation → determinism_validation`.
- All validated stages and transitions carry deterministic integer indices starting at 0.
- All code is production-ready with comprehensive test coverage.

Next (ready to start):
- X.5.2: Expansion and Overlay Semantics
- End-of-session baseline comparison against initial design now that X.5.1 is fully closed.
