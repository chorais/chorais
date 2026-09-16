# Branch 0 - Task X.5.2: Expansion Engine (Session Log)

Date: April 4, 2026
Status: Session active, X.5.1 complete and stable, X.5.2.0-X.5.2.9 complete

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
Task X.5.2 defines deterministic macro expansion semantics for scena.
It transforms validated semantic structure into expanded semantic structure by resolving overlays, expansions, inheritance, and composition while preserving provenance and deterministic ordering guarantees.

## Scope Summary

X.5.2 includes expansion-layer work only:
- Expansion engine architecture and entrypoint
- Deterministic overlay and expansion application
- Inheritance and metadata merge resolution
- Expansion trace/origin modeling
- Expansion error aggregation and deterministic sorting
- Expansion determinism and ordering rules
- Expansion regression suite and snapshots

X.5.2 excludes canonical lowering logic (X.5.3) and runtime execution policy implementation (X.6), except where X.5.2 must define preconditions those later stages rely on.

## Input Status
- X.5.1.0-X.5.1.9 are complete and stable with deterministic validation outputs.
- Validation preconditions, error model, ordering helpers, and regression safety net are in place.
- Precedence lattice and suggested-fix quality baseline are now explicit and test-backed entering X.5.2.

## Read-Only Starting Preamble

This section records the agreed baseline for X.5.2 before implementation begins.

X.5.2 - Expansion Engine
Purpose:
The Expansion Engine transforms a ValidatedScena into an ExpandedScena by applying overlays, expansions, inheritance rules, and macro-level transformations. This is where scena composition, reuse, and structural abstraction occur.

Expansion is not canonicalisation - it is the step before canonicalisation that resolves all user-authored macro constructs into a fully expanded scena.

Input:
ValidatedScena (from X.5.1)

Output:
ExpandedScena (from X.5.0.3)

What Expansion Must Guarantee:
- Apply overlays deterministically
- Apply expansions deterministically
- Resolve inheritance and composition
- Detect cycles and illegal expansion patterns
- Preserve metadata and origin information
- Produce a scena with no overlays, no expansions, no macros
- Produce a scena that is ready for canonicalisation (X.5.3)

Expansion must be:
- deterministic
- stable
- schema-driven
- order-independent
- governance-safe

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Keep expansion as a pure transformation stage with explicit boundaries.
- Input contract: ValidatedScena only.
- Output contract: ExpandedScena only.
- Avoid hidden mutation of input structures; preserve immutability conventions.

2. Treat overlays and expansions as deterministic graph operations.
- Build explicit dependency/application graphs before applying transforms.
- Resolve graph in stable order with reproducible tie-breakers.
- Emit trace entries for every transform decision.

3. Make merge and inheritance semantics policy-driven and test-visible.
- Encode precedence/merge rules in shared helpers (not ad-hoc in pass bodies).
- Every conflict path should have deterministic error behavior and fix guidance.

4. Preserve provenance as a first-class output.
- Expanded artifacts must carry origin chains linking to validated source nodes.
- Provenance should be sufficient for diagnostics, audits, and canonicalisation explainability.

5. Detect cycles early and classify them precisely.
- Distinguish direct, indirect, and recursive macro cycles.
- Emit typed cycle diagnostics with path evidence to support governance and debugging.

6. Keep expansion output canonical-ready.
- Ensure expanded stages/transitions/metadata/trace are deterministically ordered.
- Ensure expanded output can be consumed by X.5.3 without additional semantic repair.

## Considerations

### Technical Considerations
- Define deterministic overlay application order when multiple overlays target the same entity.
- Define deterministic expansion instantiation order for equivalent dependency graphs.
- Ensure inheritance/merge conflicts are deterministic across nested expansion chains.
- Preserve metadata schema constraints while merging defaults, inherited fields, and overrides.
- Ensure expansion trace model captures enough detail without introducing order instability.
- Keep expansion logic independent from canonical hashing logic (that belongs to X.5.3).

### Testing Considerations
- Add focused tests for each expansion primitive (overlay patch, expansion substitution, inheritance merge).
- Add negative suites for direct/indirect/multi-node cycles and illegal expansion references.
- Add deterministic replay tests: same input -> byte-stable expanded snapshot.
- Add order-independence fixtures: syntactic ordering variants collapse to same expanded output.
- Add trace snapshots to detect provenance drift.
- Keep fixture diffs human-readable with precise expected-vs-actual diagnostics.

### Operational Considerations
- Expansion errors must stay typed, severity-normalized, and governance-friendly.
- Expansion traces should be auditable by CI and suitable for change-review workflows.
- Regression suite should fail loudly on drift but provide actionable mismatch output.
- Expansion stage should avoid hidden dependence on runtime registry side effects.

## Risks and Mitigations

1. Risk: Ambiguous overlay/expansion precedence in nested compositions.
Mitigation: Lock one precedence lattice and validate it with layered fixture families and golden snapshots.

2. Risk: Non-deterministic graph traversal causing output drift.
Mitigation: Canonical ordering in traversal queues, stable sorting keys, and determinism regression tests.

3. Risk: Provenance loss during transform chaining.
Mitigation: Require origin propagation in every transform helper and enforce via trace snapshot assertions.

4. Risk: Cycle diagnostics become too generic to debug quickly.
Mitigation: Emit cycle class + participating nodes + edge path in structured errors.

5. Risk: Expansion output remains partially macro-encoded.
Mitigation: End-of-stage invariant tests asserting no overlays/expansions/macros remain in ExpandedScena runtime shape.

6. Risk: Error aggregation order drifts under high error volume.
Mitigation: Deterministic error aggregation and ordering tests in X.5.2.8 and X.5.2.9.

## Opportunities

1. Expansion traces can become the primary explainability artifact for semantic governance.
2. Deterministic expanded snapshots can support PR-level semantic change impact review.
3. Reusable merge/inheritance primitives can reduce complexity in X.5.3 canonical lowering.
4. Strong cycle diagnostics can significantly reduce authoring/debugging time.
5. Expansion determinism can improve cache hit rates for downstream canonicalisation and execution planning.

## Final Comparison Template
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Intake Board

Use this section to drop upcoming X.5.2 tickets as they are provided. Keep all X.5.2 bundles in this dedicated session log.

| Ticket | Title | Status | Scope Notes | Dependencies | Exit Criteria |
|---|---|---|---|---|---|
| X.5.2.0 | Expansion Engine Architecture & Entry Point | Complete | Implemented expansion package scaffold, immutable expanded contracts, mutable context, deterministic pass orchestration, and API entrypoint (no semantic expansion logic yet) | X.5.0.3, X.5.1.0-X.5.1.9 | Engine entrypoint implemented, pass orchestration deterministic, and baseline architecture tests passing |
| X.5.2.1 | Overlay Application Engine | Complete | Implemented deterministic overlay pass with target resolution, schema-aware config/metadata patching, conflict/error emission, origin chaining, and trace events | X.5.2.0, X.5.1.4, X.5.2.4, X.5.2.5 | Overlay application deterministic and traceable with conflict/error coverage |
| X.5.2.2 | Expansion Application Engine | Complete | Implemented deterministic expansion application pass with stage-level usage resolution, body instantiation, transition materialization, target-stage mutation, origin/trace updates, and typed error emission | X.5.2.0, X.5.2.3, X.5.2.4, X.5.2.5 | Expansion application deterministic, complete, and trace-consistent |
| X.5.2.2.1 | Nested Expansion Resolution (Fixed-Point Expansion Loop) | Complete | Extended expansion application to fixed-point nested resolution with deterministic site discovery, recursion/cycle safeguards, and no-macro-residue pass behavior | X.5.2.2, X.5.2.3 | Nested expansions fully resolved with deterministic termination and cycle-safe behavior |
| X.5.2.3 | Expansion Cycle Detection | Complete | Implemented deterministic expansion dependency and expansion-structural cycle detection with cycle state persistence, typed cycle diagnostics, and trace emission | X.5.2.0 | Cycle detection complete with precise diagnostics and deterministic ordering |
| X.5.2.4 | Inheritance Resolution | Complete | Implemented deterministic inheritance pass covering scena defaults, stage inheritance, transition inheritance, inheritance-cycle detection, schema-aware merge rules, provenance, and trace emission | X.5.2.0, X.5.1.3, precedence decision | Inheritance merge semantics deterministic and conflict-tested |
| X.5.2.5 | Expansion Metadata Resolution | Complete | Implemented deterministic metadata resolution for scena/stage/transition with layered merge, schema/default enforcement, conflict diagnostics, cycle-taint policy, and metadata trace emission | X.5.2.0, X.5.2.4, X.5.1.3 | Metadata output schema-correct, deterministic, and provenance-rich |
| X.5.2.6 | Expansion Determinism & Ordering Rules | Complete | Implemented deterministic ordering/index normalization for stages, transitions, metadata, trace events, and errors with immutable context rewrites | X.5.2.1-X.5.2.5, X.5.1.7 | Expanded output stable across runs and input ordering variants |
| X.5.2.7 | Expansion Trace Model | Complete | Implemented deterministic trace finalisation pass with event normalization, semantic enrichment, grouping, ordering, deduplication, and immutable final trace replacement | X.5.0.3, X.5.2.0 | Trace model implemented and consumed by expansion passes |
| X.5.2.7.1 | Trace Minimum Contract Specification | Complete | Defined minimum canonical trace contract and aligned trace finalisation output/schema to contract invariants | X.5.2.7 | Trace contract stable and governance-safe for X.5.3/X.5.2.9 |
| X.5.2.8 | Expansion Error Aggregation | Complete | Implemented deterministic error aggregation pass with normalization, AST->semantic anchoring, category/group enrichment, severity enforcement, sorting, deduplication, and final attachment readiness | X.5.2.1-X.5.2.7, X.5.0.6, X.5.1.6 | Expansion errors normalized, grouped, sorted, and attached deterministically |
| X.5.2.8.1 | Explicit Severity Policy Table | Complete | Replaced heuristic severity escalation with explicit prefix policy table, resolver helpers, governance-visible unmapped-code warning emission, and policy documentation | X.5.2.8 | Expansion severity classification deterministic, explicit, and auditable |
| X.5.2.9-prep | Parking-Lot Cleanup | Complete | Cleaned stale/resolved parking-lot items, synced references to implementing tickets, and aligned risk board with decision log before regression lock | X.5.2.2.1, X.5.2.6, X.5.2.7.1, X.5.2.8.1 | Parking-lot contains only genuine unresolved risks and explicit deferrals |
| X.5.2.9 | Expansion Regression Suite | Complete | Added full expansion regression harness (cases/snapshots/contracts), end-to-end snapshot tests, determinism runs, trace/severity contract checks, and governance surface checks | X.5.2.0-X.5.2.8.1, X.5.2.9-prep | Regression suite green and drift-diagnostic quality validated |

## Decision Log

- 2026-04-04: Created dedicated X.5.2 session log to keep expansion-ticket tracking isolated from completed X.5.1 validation history and reduce session-log drift risk.
- 2026-04-04: X.5.2 preamble accepted as the baseline contract for expansion-layer scope and guarantees.
- 2026-04-04: X.5.2.0 architecture implemented as a protocol-driven pass engine with explicit no-op placeholder passes to lock deterministic orchestration before semantic pass logic in later tickets.
- 2026-04-04: ExpansionContext seeds stage/transition indexes from ValidatedScena on initialization, ensuring architecture-only bundle outputs stable expanded structure even before overlay/expansion logic is added.
- 2026-04-04: X.5.2.1 introduced `OverlayApplicationPass` as the first default-engine pass and moved overlay behavior from placeholder state to deterministic schema-aware stage mutation via immutable replacements.
- 2026-04-04: Overlay ordering policy for X.5.2.1 fixed to `(target, overlay_identifier, declared_index)` with conflict reporting (`SCENA_OVERLAY_CONFLICT`) instead of silent last-writer wins.
- 2026-04-04: X.5.2.2 introduced `ExpansionApplicationPass` as the second default-engine pass, immediately after overlay application, to consume stage-level expansion usage and materialize expanded structures.
- 2026-04-04: Expansion-site determinism policy locked to `(target_stage_name, expansion_name, semantic_path, ast_path)` with normalized site paths (`stages.<name>.uses.<expansion>[n]`) to avoid ordering drift from input list positions.
- 2026-04-04: X.5.2.2.1 extended expansion application to a deterministic fixed-point loop over all current stages, enabling nested expansion resolution while preserving termination and no-macro-residue guarantees.
- 2026-04-04: Nested recursion/cycle policy now blocks recursive re-application on expansion-generated stages and emits `SCENA_EXPANSION_CYCLE_NESTED` without stalling unaffected expansion sites.
- 2026-04-04: X.5.2.3 introduced `ExpansionCycleDetectionPass` after expansion application with deterministic cycle enumeration for both expansion dependency graph and expansion-structural stage graph.
- 2026-04-04: Cycle analysis artifacts are now persisted in `ExpansionContext.cycle_state` (`expansion_graph`, `stage_graph`, `expansion_cycles`, `stage_cycles`) for downstream passes and diagnostics.
- 2026-04-04: X.5.2.4 introduced `InheritanceResolutionPass` after cycle detection; inheritance now resolves scena defaults, stage extends-relations, and transition template inheritance with immutable/non-overridable conflict enforcement.
- 2026-04-04: Inheritance analysis now persists `inheritance_graph` and `inheritance_cycles` in `cycle_state` and emits `SCENA_INHERITANCE_CYCLE` before skipping resolution for cycle-tainted stage nodes.
- 2026-04-04: X.5.2.5 introduced `MetadataResolutionPass` after inheritance resolution and switched root metadata handling to context-owned mutable `scena_metadata` so metadata transforms survive to `ExpandedScena` output.
- 2026-04-04: Metadata resolution policy finalized as deterministic merge layers + schema/default enforcement + cycle-taint warnings (`SCENA_METADATA_CYCLE_TAINTED`) with trace events per entity.
- 2026-04-04: X.5.2.6 introduced `ExpansionDeterminismPass` after metadata resolution to canonicalize ordering-sensitive expansion structures without changing semantic meaning.
- 2026-04-04: Determinism policy now includes stable index assignment for stages/transitions and recursive metadata normalization across scena/stage/transition metadata payloads.
- 2026-04-04: X.5.2.7 introduced `TraceFinalisationPass` after determinism to produce a governance-ready final trace with normalized schema, semantic context enrichment, deterministic grouping/sorting, and duplicate suppression.
- 2026-04-04: Trace finalisation now canonicalizes optional trace fields (`overlay_name`, `expansion_name`, `target_stage`, `from_path`, `to_path`, `origin`) for every event to stabilize downstream audit and canonicalisation surfaces.
- 2026-04-04: X.5.2.7.1 formalized the minimum trace contract (schema, ordering, grouping, invariants, compatibility guarantees) and aligned `TraceEvent`/`TraceFinalisationPass` output to expose stable top-level governance fields.
- 2026-04-04: X.5.2.8 introduced `ExpansionErrorAggregationPass` after trace finalisation so the engine now finalizes diagnostics in one deterministic boundary pass before `ExpandedScena` materialization.
- 2026-04-04: Error aggregation policy finalized as: normalize + AST->semantic anchoring + category/group enrichment + non-downgrading severity rules + deterministic sort + duplicate suppression keyed by `(code, semantic_path, ast_path, details)`.
- 2026-04-04: X.5.2.8.1 replaced heuristic severity escalation with explicit `SEVERITY_POLICY` prefix table in `expansion/errors.py` and resolver-based assignment in `ExpansionErrorAggregationPass`.
- 2026-04-04: Unmapped expansion error codes now emit governance-visible `SCENA_SEVERITY_POLICY_MISSING` warnings while still receiving deterministic fallback severity (`error`).
- 2026-04-04: X.5.2.9-prep cleaned the governance parking-lot and synchronized resolved-risk references with implementing tickets, establishing the authoritative risk board for X.5.2.9 regression locking.
- 2026-04-04: X.5.2.9 established the frozen regression surface for expansion via canonical snapshots, permutation-based determinism checks, contract suites (trace/severity), and governance consistency tests.

## Bundle Progress Delta

### X.5.2.0 - Completion

Requirement coverage:
- Added new expansion package surface under `chorais/scena/expansion/`:
  - `model.py`: immutable expanded contracts (`ExpandedScena`, `ExpandedStage`, `ExpandedTransition`, metadata/origin)
  - `context.py`: mutable execution context with stage/transition indexes, trace, errors, and helper mutators
  - `engine.py`: pass protocol, `ExpansionEngine`, deterministic default placeholder pass chain, expanded builder
  - `errors.py`: typed expansion diagnostics base/subclasses and severity model
  - `trace.py`: trace event contracts and immutable trace container
  - `api.py`: public `expand_scena(validated, registry)` entrypoint
  - `__init__.py`: package exports
- Added architecture test suite: `tests/scena/expansion/test_expansion_engine_x5200.py`.

Implementation summary:
- Established immutable output model conventions with `to_dict()` serialization helpers and frozen dataclasses.
- Established mutable context mutation surface (`add_error`, `add_trace`, `get/set_stage`, `get/set_transition`) for upcoming semantic passes.
- Established deterministic engine orchestration skeleton and default pass ordering placeholders.
- Established API handoff path from validated semantic output into expansion engine.

Validation evidence:
- Focused suite executed: `python -m pytest -q tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `5 passed`.

Test deltas:
- New tests added: 5 (model immutability/error signaling, context seeding and mutators, pass ordering, placeholder chain integrity, API entrypoint wiring).
- Focused suite status: green.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.1 - Completion

Requirement coverage:
- Added pass package and concrete overlay pass implementation:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/passes/overlay_application.py`
- Registered `OverlayApplicationPass` as the first pass in `default_engine()`.
- Exported `OverlayApplicationPass` through expansion package surface.

Implementation summary:
- Enumerates validated overlays, derives deterministic identifiers, and applies overlays in stable sorted order.
- Rebuilds a deterministic baseline `ExpandedStage` set from validated stages before overlay mutation.
- Resolves overlay targets; emits:
  - `SCENA_OVERLAY_UNKNOWN_TARGET` (`ExpansionReferenceError`)
  - `SCENA_OVERLAY_INVALID_TARGET_TYPE` (`ExpansionSchemaError`)
- Applies config patches with schema-aware checks:
  - unknown field: `SCENA_OVERLAY_CONFIG_UNKNOWN_FIELD` (error or warning based on schema)
  - type mismatch: `SCENA_OVERLAY_CONFIG_TYPE_MISMATCH`
  - immutable field patch: `SCENA_OVERLAY_CONFIG_IMMUTABLE_FIELD`
  - multi-overlay conflict: `SCENA_OVERLAY_CONFLICT` (`ExpansionConflictError`)
- Applies metadata patches with schema-aware checks:
  - unknown field: `SCENA_OVERLAY_METADATA_UNKNOWN_FIELD` (`ExpansionMetadataError`)
  - type mismatch: `SCENA_OVERLAY_METADATA_TYPE_MISMATCH` (`ExpansionMetadataError`)
  - non-overridable/conflicting patch: `SCENA_OVERLAY_CONFLICT` (`ExpansionConflictError`)
- Preserves stage origin paths, appends overlay identifiers to `ExpansionOrigin.overlays`, and emits `OverlayApplicationTrace` per applied overlay.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_expansion_engine_x5200.py tests/scena/expansion/test_overlay_application_x5201.py`
- Result: `12 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_overlay_application_x5201.py`: 7
  - target resolution (unknown + invalid type)
  - config patching (valid merge + type mismatch + unknown field + immutable)
  - metadata patching (valid merge + unknown + type mismatch + conflict)
  - multi-overlay deterministic ordering and conflict handling
  - origin/trace/context integration and immutability preservation
- Updated existing architecture test (`test_expansion_engine_x5200.py`) for new first-pass registration.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.2 - Completion

Requirement coverage:
- Added concrete expansion pass implementation:
  - `chorais/scena/expansion/passes/expansion_application.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_expansion_application_x5202.py`

Implementation summary:
- Enumerates expansion definitions into an index and resolves stage-level usage sites (`config.expansion` / `config.uses`) into deterministic application sites.
- Applies expansion applications in deterministic sorted order and strips macro usage fields from target-stage config after consumption.
- Emits expansion reference/schema errors for:
  - unknown expansion: `SCENA_EXPANSION_UNKNOWN`
  - missing target stage: `SCENA_EXPANSION_TARGET_MISSING`
  - invalid target type: `SCENA_EXPANSION_INVALID_TARGET_TYPE`
  - unknown transition endpoint: `SCENA_EXPANSION_TRANSITION_ENDPOINT_UNKNOWN`
- Instantiates expansion body stages and transitions with deterministic naming (`<target>__<expansion>__<application_index>__<local_name>`), parameter substitution (`${param}`), symbolic endpoint resolution (`self`/`parent`/`target`), and context insertion.
- Applies target-stage config and metadata patches immutably, with conflict detection and typed emissions:
  - `SCENA_EXPANSION_CONFIG_CONFLICT`
  - `SCENA_EXPANSION_STAGE_NAME_CONFLICT`
  - schema/metadata mismatch variants for invalid patches.
- Propagates provenance by appending expansion names to `ExpansionOrigin.expansions` for modified and instantiated nodes.
- Emits `ExpansionApplicationTrace` events per application with instantiated artifacts and parameter details.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_expansion_engine_x5200.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_application_x5202.py`
- Result: `19 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_expansion_application_x5202.py`: 8
  - expansion reference and target resolution
  - body instantiation and deterministic unique naming
  - target-stage immutable mutation + conflict emission
  - transition endpoint resolution and unknown endpoint errors
  - origin/trace correctness and determinism across input order variants and repeated runs
  - default-engine registration order for expansion pass
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert concrete second pass registration (`ExpansionApplicationPass`).
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.3 - Completion

Requirement coverage:
- Added cycle detection pass:
  - `chorais/scena/expansion/passes/cycle_detection.py`
- Registered and exported cycle pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated cycle suite:
  - `tests/scena/expansion/test_expansion_cycle_detection_x5203.py`

Implementation summary:
- Builds expansion dependency graph from validated expansion bodies by recursively extracting expansion references from common shapes (`uses`, `expansion`, `name`, `source`).
- Builds expansion-relevant stage graph from expanded transitions and stage origins (only edges tied to expansion provenance).
- Performs deterministic cycle enumeration with sorted traversal and canonical cycle normalization.
- Emits dependency cycle diagnostics:
  - `ExpansionCycleError(code="SCENA_EXPANSION_CYCLE_DEPENDENCY", cycle_paths=[...])`
- Emits structural cycle diagnostics when expansion-induced:
  - `ExpansionCycleError(code="SCENA_EXPANSION_CYCLE_STRUCTURAL", cycle_paths=[...])`
- Emits trace events for each cycle kind:
  - `TraceEvent(kind="expansion_cycle_detected", target_path="::expansion_graph"|"::stage_graph", details={...})`
- Persists reusable cycle analysis data in `ctx.cycle_state`:
  - `expansion_graph`, `stage_graph`, `expansion_cycles`, `stage_cycles`.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_expansion_engine_x5200.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py`
- Result: `25 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_expansion_cycle_detection_x5203.py`: 6
  - dependency cycles: self/simple/multi-node + acyclic no-false-positive
  - structural cycle classification and runtime-only cycle allowance
  - cycle_state population and cycle trace event emission
  - determinism across runs and input ordering variants
  - pass registration order in default engine
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert concrete third pass registration (`ExpansionCycleDetectionPass`).
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.4 - Completion

Requirement coverage:
- Added inheritance pass implementation:
  - `chorais/scena/expansion/passes/inheritance_resolution.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_inheritance_resolution_x5204.py`

Implementation summary:
- Collects deterministic inheritance edges from expanded artifacts:
  - stage inheritance via `stage.config.extends` (string or list)
  - transition inheritance via metadata `extends_transition`/`inherits_transition`
- Detects inheritance cycles (`SCENA_INHERITANCE_CYCLE`) with canonical cycle paths and stores:
  - `cycle_state.inheritance_graph`
  - `cycle_state.inheritance_cycles`
- Resolves scena -> stage inheritance defaults from root metadata:
  - `stage_defaults_config` (config defaults)
  - `stage_defaults_metadata` (metadata defaults)
  - applies only to missing fields; detects immutable/non-overridable conflicts as `SCENA_INHERITANCE_SCENA_STAGE_CONFLICT`
- Resolves stage -> stage inheritance:
  - parent lookup + unknown parent diagnostics (`SCENA_INHERITANCE_STAGE_UNKNOWN`)
  - schema-aware config/metadata merge
  - immutable and non-overridable conflict detection (`SCENA_INHERITANCE_CONFIG_CONFLICT`)
  - schema mismatch and metadata mismatch emissions (`SCENA_INHERITANCE_SCHEMA_MISMATCH`, metadata inheritance mismatch codes)
- Resolves transition inheritance:
  - template parent lookup and merge for condition/metadata
  - condition conflict detection (`SCENA_INHERITANCE_TRANSITION_CONFLICT`)
- Updates provenance and observability:
  - appends parent/scena source to `origin.inherited_from`
  - emits `InheritanceTrace(kind="inheritance_application", from_path, to_path, details)` per successful merge.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_engine_x5200.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py`
- Result: `31 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_inheritance_resolution_x5204.py`: 6
  - scena -> stage defaults + conflict/trace/provenance
  - stage -> stage merge + unknown parent + immutable/non-overridable conflicts
  - inheritance cycle detection and unresolved-cycle guard behavior
  - transition inheritance merge + condition conflict handling
  - schema and metadata mismatch emissions for inherited fields
  - determinism across declaration order and repeated runs
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert concrete fourth pass registration (`InheritanceResolutionPass`).
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.5 - Completion

Requirement coverage:
- Added metadata resolution pass:
  - `chorais/scena/expansion/passes/metadata_resolution.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_metadata_resolution_x5205.py`
- Updated context/engine root metadata path:
  - `chorais/scena/expansion/context.py` (adds `scena_metadata` in context)
  - `chorais/scena/expansion/engine.py` (uses `ctx.scena_metadata` in final `ExpandedScena`)

Implementation summary:
- Resolves metadata for scena, each stage, and each transition in stable order:
  - scena -> stages (sorted by stage name) -> transitions (sorted by `(from_, to)`)
- Resolves schema from validated artifacts first, then registry fallback candidates.
- Emits missing-schema diagnostics while continuing opaque handling:
  - `SCENA_METADATA_SCHEMA_NOT_FOUND`
- Applies deterministic layered merge with precedence:
  - defaults layer (scena/root defaults) -> explicit entity metadata
- Enforces schema constraints and emits typed metadata diagnostics:
  - unknown field: `SCENA_METADATA_UNKNOWN_FIELD` (error/warning by `additionalProperties`)
  - type mismatch: `SCENA_METADATA_TYPE_MISMATCH`
  - required missing: `SCENA_METADATA_REQUIRED_FIELD_MISSING`
- Enforces non-overridable metadata rules and emits conflicts:
  - `SCENA_METADATA_INHERITANCE_CONFLICT`
  - `SCENA_METADATA_OVERRIDE_CONFLICT`
- Applies defaults from both `schema.defaults` and per-property `default` entries.
- Replaces metadata immutably by creating new `ExpandedMetadata` instances (no in-place mutation).
- Emits per-entity metadata trace events:
  - `TraceEvent(kind="metadata_resolution", target_path=..., details={sources, final_keys})`
- Handles cycle interaction with deterministic taint warnings:
  - `SCENA_METADATA_CYCLE_TAINTED` on cycle-participating stage/transition nodes.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `37 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_metadata_resolution_x5205.py`: 6
  - schema resolution with/without registry fallback
  - layered merge precedence and non-overridable conflict handling
  - unknown field/type/required/default enforcement
  - immutability/origin preservation + metadata trace emission
  - cycle-taint policy behavior
  - determinism across ordering variants and repeated runs
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` for new pass registration (`MetadataResolutionPass`) and pass list ordering.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.6 - Completion

Requirement coverage:
- Added determinism pass:
  - `chorais/scena/expansion/passes/determinism.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_determinism_x5206.py`

Implementation summary:
- Deterministically sorts expanded stages by `(name, type, origin.semantic_path)` and rewrites `ctx.stage_index` insertion order.
- Assigns deterministic stage indices (`0..N-1`) by sorted order using new immutable `ExpandedStage` instances.
- Deterministically sorts transitions by `(from_, to, origin.semantic_path)` and rewrites `ctx.transition_index` insertion order.
- Assigns deterministic transition indices (`0..M-1`) using new immutable `ExpandedTransition` instances.
- Recursively normalizes metadata key ordering for scena/stage/transition metadata values.
- Deterministically sorts trace events by `(kind, target_path, normalized_details_repr)` and normalizes nested detail maps before sorting.
- Deterministically sorts expansion errors by `(severity_rank, semantic_path, ast_path, code, message)` where severity rank is `error` then `warning`.
- Updates context structures in-place with deterministic/normalized equivalents to feed stable `ExpandedScena` construction.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `43 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_determinism_x5206.py`: 6
  - stage ordering + deterministic index assignment
  - transition ordering + deterministic index assignment
  - recursive metadata key ordering
  - trace event ordering stability
  - error ordering stability
  - full expanded-structure determinism across input order variants and repeated runs
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert `ExpansionDeterminismPass` registration and pass order.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.7 - Completion

Requirement coverage:
- Added trace finalisation pass:
  - `chorais/scena/expansion/passes/trace_finalisation.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_trace_finalisation_x5207.py`

Implementation summary:
- Normalises raw trace events into canonical `TraceEvent` instances:
  - canonical `kind`
  - canonical `target_path`
  - recursively sorted `details`
  - optional fields always present in details (`overlay_name`, `expansion_name`, `target_stage`, `from_path`, `to_path`, `origin`)
- Enriches events with `semantic_context` resolved from expanded structures (stage/transition/scena metadata context).
- Assigns stable trace grouping via `details.group`:
  - overlay, expansion, inheritance, metadata, cycle, other
- Implements deterministic ordering:
  - `group` rank -> `target_path` -> `kind` -> normalized details signature -> `origin`
- Deduplicates redundant events by `(kind, target_path, normalized details)`, retaining earliest deterministic occurrence.
- Finalises trace immutably by replacing `ctx.trace` with a new `ExpansionTrace(events=...)` tuple.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_trace_finalisation_x5207.py tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `49 passed`.

Test deltas:
- New tests added in `tests/scena/expansion/test_trace_finalisation_x5207.py`: 6
  - event normalization and optional field canonicalization
  - semantic enrichment and cycle detail handling
  - group assignment and deterministic multi-key ordering
  - deterministic deduplication behavior
  - final trace immutability
  - cross-order and repeated-run trace determinism
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert `TraceFinalisationPass` registration order after determinism.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.8 - Completion

Requirement coverage:
- Added error aggregation pass:
  - `chorais/scena/expansion/passes/error_aggregation.py`
- Registered and exported pass:
  - `chorais/scena/expansion/passes/__init__.py`
  - `chorais/scena/expansion/engine.py`
  - `chorais/scena/expansion/__init__.py`
- Added dedicated suite:
  - `tests/scena/expansion/test_error_aggregation_x5208.py`
- Updated architecture pass-order assertions:
  - `tests/scena/expansion/test_expansion_engine_x5200.py`

Implementation summary:
- Collects accumulated diagnostics from `ctx.errors` and no-ops deterministically for empty input.
- Normalizes each diagnostic into a canonical `ExpansionError` shape using `normalise_error(...)`:
  - guarantees non-empty `code` and `message`
  - enforces valid `severity` domain (`error`/`warning`)
  - ensures stable `details` mapping with recursively sorted nested data
- Anchors diagnostics in semantic space:
  - resolves `ast_path` -> `semantic_path` for indexed stage/transition paths using validated scena indexes
  - resolves fallback paths for overlay/expansion locations and generic AST paths
  - defaults unresolved diagnostics to semantic root `scena`
- Applies category/group enrichment in `details`:
  - category inference from code families: overlay, expansion, cycle, inheritance, metadata, determinism, other
  - `details.group` aligned to category for governance grouping/sorting
- Applies non-downgrading severity policy:
  - never downgrades existing `error`
  - upgrades warning-level cycle/schema/conflict/unknown/missing/reference diagnostics to `error`
- Finalizes deterministic error output:
  - sort key: severity rank -> group rank -> semantic_path -> ast_path -> code -> message
  - dedup key: `(code, semantic_path, ast_path, normalized details)` retaining first deterministic occurrence
  - writes final list back to `ctx.errors` as the only post-pass error state.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_error_aggregation_x5208.py tests/scena/expansion/test_trace_finalisation_x5207.py tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `55 passed`.
- Diagnostics check on touched files: no editor errors.

Test deltas:
- New tests added in `tests/scena/expansion/test_error_aggregation_x5208.py`: 6
  - collection and normalization coverage
  - AST-only path anchoring + root fallback coverage
  - severity/category/group policy coverage
  - deterministic sorting and cross-order stability coverage
  - duplicate suppression determinism coverage
  - integration coverage confirming final attachment readiness in `ExpandedScena.errors`
- Updated `tests/scena/expansion/test_expansion_engine_x5200.py` to assert `ExpansionErrorAggregationPass` registration after `TraceFinalisationPass`.
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.8.1 - Completion

Requirement coverage:
- Added explicit severity policy surface in expansion errors model:
  - `chorais/scena/expansion/errors.py`
- Updated error aggregation integration to use table-driven severity assignment:
  - `chorais/scena/expansion/passes/error_aggregation.py`
- Added dedicated severity policy suite:
  - `tests/scena/expansion/test_severity_policy_x5208_1.py`
- Updated existing X.5.2.8 expectations to match explicit table semantics:
  - `tests/scena/expansion/test_error_aggregation_x5208.py`
- Added policy documentation:
  - `docs/specs/expansion-severity-policy.md`

Implementation summary:
- Introduced canonical `SEVERITY_POLICY` prefix table with ordered matching and explicit warning/error families.
- Added resolver helpers:
  - `resolve_severity(code)` (deterministic prefix-based resolution with `error` fallback)
  - `has_explicit_severity_policy(code)` (governance coverage check)
- Removed heuristic string-based escalation from aggregation.
- Aggregation now assigns severity solely via policy table and emits `SCENA_SEVERITY_POLICY_MISSING` warnings when codes are not explicitly covered.
- Missing-policy warnings include code/path/origin details for auditability (`origin="severity_policy"`, `details.missing_code`).

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_severity_policy_x5208_1.py tests/scena/expansion/test_error_aggregation_x5208.py tests/scena/expansion/test_nested_expansion_resolution_x5202_1.py tests/scena/expansion/test_trace_finalisation_x5207.py tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `67 passed`.
- Diagnostics check on touched files: no editor errors.

Test deltas:
- New tests added in `tests/scena/expansion/test_severity_policy_x5208_1.py`: 5
  - prefix matching coverage
  - fallback severity behavior for unknown codes
  - integration proving resolver-based policy usage
  - missing policy warning emission coverage
  - determinism across ordering variants
- Updated `tests/scena/expansion/test_error_aggregation_x5208.py` to align expected metadata-family severity with explicit policy (`error`).
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.7.1 - Completion

Requirement coverage:
- Added contract specification:
  - `docs/specs/trace-minimum-contract.md`
- Added contract test suite:
  - `tests/scena/expansion/test_trace_contract_x5207_1.py`
- Updated trace model contract surface:
  - `chorais/scena/expansion/trace.py`
- Updated trace finalisation implementation for contract conformance:
  - `chorais/scena/expansion/passes/trace_finalisation.py`

Implementation summary:
- `TraceEvent` now serializes minimum contract fields at top level:
  - required: `kind`, `target_path`, `group`, `details`
  - optional-nullable (always present in output): `ast_path`, `origin`, `semantic_context`
- `TraceFinalisationPass` now enforces contract-aligned output:
  - canonical kind normalization
  - allowed-group assignment (`overlay`, `expansion`, `inheritance`, `metadata`, `cycle`)
  - deterministic ordering by group -> target_path -> kind -> details signature -> origin
  - duplicate suppression by `(kind, target_path, details)`
  - target path canonicalization from origin-semantic paths to expanded entity semantic IDs
  - sorted `details` keys with compatibility preservation of existing detail fields

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/test_trace_contract_x5207_1.py tests/scena/expansion/test_trace_finalisation_x5207.py tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py tests/scena/expansion/test_error_aggregation_x5208.py tests/scena/expansion/test_severity_policy_x5208_1.py tests/scena/expansion/test_nested_expansion_resolution_x5202_1.py`
- Result: `72 passed`.
- Diagnostics check on touched files: no editor errors.

Test deltas:
- New tests added in `tests/scena/expansion/test_trace_contract_x5207_1.py`: 5
  - schema compliance
  - ordering compliance
  - grouping compliance
  - invariant compliance (dedup/path validity/details sorting/no macro residue in target paths)
  - determinism across runs and ordering variants
- Cumulative project totals: not recomputed in this bundle.

### X.5.2.9 - Completion

Requirement coverage:
- Added full regression harness structure:
  - `tests/scena/expansion/regression/cases/`
  - `tests/scena/expansion/regression/snapshots/`
  - `tests/scena/expansion/regression/contracts/`
- Added curated canonical regression cases:
  - `tests/scena/expansion/regression/cases/case_definitions.py`
- Added required regression test modules:
  - `tests/scena/expansion/regression/test_end_to_end.py`
  - `tests/scena/expansion/regression/test_determinism.py`
  - `tests/scena/expansion/regression/test_trace_contract.py`
  - `tests/scena/expansion/regression/test_severity_policy.py`
  - `tests/scena/expansion/regression/test_governance_surface.py`
- Added canonical snapshot goldens:
  - `tests/scena/expansion/regression/snapshots/combined_feature_set.json`
  - `tests/scena/expansion/regression/snapshots/dependency_cycle.json`
  - `tests/scena/expansion/regression/snapshots/inheritance_cycle.json`
  - `tests/scena/expansion/regression/snapshots/metadata_violation.json`
  - `tests/scena/expansion/regression/snapshots/overlay_conflict.json`

Implementation summary:
- End-to-end snapshot locking now serializes canonical outputs for expanded scena, trace, and errors and fails with readable unified diffs on drift.
- Determinism suite now runs each case across 10 permutations (stage/transition/overlay/expansion ordering shuffles) and verifies stable output for expanded scena + trace + errors.
- Contract suites validate:
  - trace minimum contract expectations on regression fixtures,
  - severity policy enforcement and missing-policy governance visibility,
  - governance surface consistency in the X.5.2 session log.
- Determinism hardening included in final lock:
  - overlay application diagnostics now use deterministic apply-order paths,
  - overlay ordering tie-break no longer depends on declaration index,
  - cycle graph sentinel trace target paths are canonicalized to semantic global path.

Validation evidence:
- Focused suites executed:
  - `python -m pytest -q tests/scena/expansion/regression/test_end_to_end.py tests/scena/expansion/regression/test_determinism.py tests/scena/expansion/regression/test_trace_contract.py tests/scena/expansion/regression/test_severity_policy.py tests/scena/expansion/regression/test_governance_surface.py tests/scena/expansion/test_nested_expansion_resolution_x5202_1.py tests/scena/expansion/test_trace_contract_x5207_1.py tests/scena/expansion/test_trace_finalisation_x5207.py tests/scena/expansion/test_severity_policy_x5208_1.py tests/scena/expansion/test_error_aggregation_x5208.py tests/scena/expansion/test_determinism_x5206.py tests/scena/expansion/test_metadata_resolution_x5205.py tests/scena/expansion/test_inheritance_resolution_x5204.py tests/scena/expansion/test_expansion_cycle_detection_x5203.py tests/scena/expansion/test_expansion_application_x5202.py tests/scena/expansion/test_overlay_application_x5201.py tests/scena/expansion/test_expansion_engine_x5200.py`
- Result: `80 passed`.
- Diagnostics check on touched files: no editor errors.

Test deltas:
- New regression tests added in `tests/scena/expansion/regression/`: 5 modules.
- New canonical snapshot files added: 5.
- Existing focused X.5.2 suites remain green with regression layer enabled.
- Cumulative project totals: not recomputed in this bundle.

## Gap Parking Lot (To Resolve During X.5.2)

This parking-lot has been cleaned as part of X.5.2.9-prep.
All entries reflect the state of the system after X.5.2.8.1.
This is the authoritative risk board for X.5.2.9 regression locking.

- (Resolved 2026-04-04, X.5.2.1 and reinforced by X.5.2.6) Same-target multi-overlay tie-break policy is fixed and deterministic: `(target, overlay_identifier, declared_index)`.
- (Resolved 2026-04-04, X.5.2.2.1 with X.5.2.6 ordering guarantees) Expansion ordering strategy for disconnected/nested expansion surfaces is deterministic under fixed-point discovery + stable site sorting.
- (Resolved 2026-04-04, X.5.2.7.1) Minimum trace schema for X.5.3 canonicalisation is now formalized in `docs/specs/trace-minimum-contract.md`.
- (Resolved 2026-04-04, X.5.2.8.1) Conflict/severity policy is explicit via `SEVERITY_POLICY` table and resolver-based aggregation.

Remaining unresolved items:
- None in X.5.2 scope. All previously tracked X.5.2 parking-lot concerns are now resolved or superseded with implementing ticket references.

## Session Summary (In Progress)

Current phase:
- X.5.2 complete; regression lock established and governance surface synchronized.

Ready next:
- X.5.3 canonicalisation implementation.
- End-of-bundle reconciliation after each ticket completion.
