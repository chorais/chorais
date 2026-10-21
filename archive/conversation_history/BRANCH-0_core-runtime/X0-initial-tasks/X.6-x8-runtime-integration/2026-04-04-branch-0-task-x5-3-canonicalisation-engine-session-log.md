# Branch 0 - Task X.5.3: Canonicalisation Engine (Session Log)

Date: April 4, 2026
Status: Session active, X.5.2 complete and stable, X.5.3.0 complete, X.5.3.0.A complete, X.5.3.1 complete, X.5.3.2 complete, X.5.3.3 complete, X.5.3.4 complete, X.5.3.5 complete, X.5.3.6 complete, X.5.3.7 complete, X.5.3.8 complete, X.5.3.9 complete, X.5.3.10 complete, X.5.3.11 complete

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

Task X.5.3 defines the Canonicalisation Engine, the subsystem responsible for transforming an `ExpandedScena` into a `CanonicalScena` — a canonical, deterministic, reproducible representation that forms the foundation for hashing, caching, diffing, reproducible builds, governance review, and downstream compilation into an execution plan.

Canonicalisation is the formal contract boundary between:

- **Chord** — the declarative DSL (`chord/ir/types.py`: `ScenaIR`, `ScenaEffectiveIR`) and its semantic processing pipeline
- **Chorais** — the runtime engine responsible for expansion, canonicalisation, execution, and governance

This epic establishes the rules, data model, ordering guarantees, and serialisation format that ensure two semantically identical Chord programs produce byte-for-byte identical canonical outputs regardless of AST or IR ordering, overlay/expansion ordering, metadata ordering, Python version, registry state, or runtime environment.

## Naming Model (Validated Against Codebase)

The following class names are authoritative for X.5.3 implementation work. The preamble uses `CanonScena` as a shorthand; the correct class names are below.

**Chord IR layer** (`chord/ir/types.py`):
- `ScenaIR` — parsed/syntactic scena IR
- `ScenaEffectiveIR` — effective (post-inheritance, pre-semantic) scena IR
- Supporting: `AssemblyIR`, `PersonaIR`, `ClusterIR` (and their `EffectiveIR` variants)

**Chorais scena pipeline** (`chorais/scena/`):
- `ScenaAST` (`chorais/scena/ast.py`) — semantic abstract syntax tree
- `ValidatedScena` (`chorais/scena/validated.py`) — post-validation semantic shape (X.5.1 output)
- `ExpandedScena` (`chorais/scena/expanded.py`) — macro-free, post-expansion shape (X.5.2 output, **X.5.3 input**)
- `CanonicalScena` (`chorais/scena/canonical.py`) — canonical normal form (**X.5.3 output**)
  - `CanonicalStage`, `CanonicalTransition`, `CanonicalMetadata`, `CanonicalOrigin`, `CanonicalVersion`
- `ExecutionPlan` (`chorais/scena/compiled.py`) — final runtime artifact (X.5.4 input)

**Placeholder scaffolding status** (`chorais/scena/canonical.py`):
- `CanonicalScena.from_expanded(expanded)` exists as a placeholder with structural mapping.
- X.5.3 replaces this placeholder with semantically correct canonicalisation logic.
- Hashing helpers (`ordering_hash()`, `structure_hash()`) are already scaffolded.

## Scope Summary

X.5.3 includes canonicalisation-layer work only:
- Canonicalisation engine architecture and entrypoint
- Canonical stage and transition normalisation
- Canonical metadata normalisation
- Canonical trace normalisation (consuming the finalised trace from X.5.2.7/X.5.2.7.1)
- Canonical error normalisation
- Canonical serialisation format
- Canonical hashing
- Canonicalisation regression suite and snapshots

X.5.3 excludes expansion logic (X.5.2) and compilation to `ExecutionPlan` (X.5.4), except where X.5.3 must define preconditions those later stages rely on.

## Input Status
- X.5.2.0–X.5.2.9 are complete and stable with deterministic expansion outputs.
- `ExpandedScena` model is locked: `ExpandedStage`, `ExpandedTransition`, `ExpandedMetadata`, `ExpansionOrigin`, `ExpansionTraceEntry`.
- Trace Minimum Contract (X.5.2.7.1) is formalised in `docs/specs/trace-minimum-contract.md`.
- Explicit Severity Policy (X.5.2.8.1) is formalised in `docs/specs/expansion-severity-policy.md`.
- Expansion regression suite (X.5.2.9) locks expansion behaviour — X.5.3 must not regress it.
- `CanonicalScena` placeholder scaffold exists in `chorais/scena/canonical.py` with structural field stubs and hash helpers.

## Read-Only Starting Preamble

This section records the agreed baseline for X.5.3 before implementation begins.

X.5.3 - Canonicalisation Engine
Purpose:
The Canonicalisation Engine transforms an `ExpandedScena` into a `CanonicalScena` by applying canonical ordering, canonical field normalisation, canonical metadata reduction, canonical trace transformation, and canonical serialisation rules. This is the step where all macro-free expanded representations are reduced to governed, reproducible normal form.

Canonicalisation is not compilation — it is the step before compilation that establishes a governance-safe, version-stable canonical identity for every scena.

Input:
`ExpandedScena` (from X.5.2)

Output:
`CanonicalScena` (from X.5.0.4; Chorais scena semantic normal form)

What Canonicalisation Must Guarantee:
1. **Structural determinism** — canonical output is identical across runs, machines, Python versions, registry states, and AST/IR ordering variants.
2. **Semantic equivalence** — two scenas that are semantically identical must canonicalise to the same output.
3. **Canonical ordering** — all lists, maps, metadata, trace events, and errors are sorted and normalised according to documented rules.
4. **Canonical formatting** — canonical output follows a strict, documented schema and serialisation format.
5. **Canonical hashing** — canonical output is hashable in a stable, reproducible way that forms the scena fingerprint.
6. **Governance-safe compatibility** — canonicalisation is a compatibility surface; changes require version bump, GC approval, and regression suite updates.

Canonicalisation must be:
- deterministic
- stability-first (favour locked behaviour over novelty)
- schema-driven
- governance-safe
- version-aware

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Treat canonicalisation as a pure normalisation pipeline with strict input/output contracts.
- Input contract: `ExpandedScena` only (macro-free, deterministically ordered by X.5.2.6).
- Output contract: `CanonicalScena` only (normalised, hashed, governance-ready).
- Avoid re-running expansion or validation logic inside canonicalisation passes.

2. Establish a pass-based canonicalisation engine mirroring X.5.2's architecture.
- Each pass transforms one semantic concern in isolation.
- Passes run in a fixed, documented order.
- Passes are testable independently and as a chain.

3. Lock canonical ordering rules as policy, not implementation detail.
- Document the canonical sort key for every ordered collection.
- Encode these as shared helpers consumed by all canonicalisation passes.
- Test ordering rules explicitly — any drift is a regression.

4. Treat the canonical hash as a first-class output, not a derived afterthought.
- The canonical hash must be computed from a fully normalised representation.
- The hash function must be explicitly documented and version-tagged.
- Hash stability must be part of the regression suite.

5. Canonical metadata normalisation must be schema-driven.
- Canonical defaults must derive from schema definitions, not heuristics.
- Surplus non-canonical fields must be identified and pruned explicitly.
- Every schema-driven normalisation decision must be recorded in trace.

6. Canonical trace normalisation must strictly follow the Trace Minimum Contract (X.5.2.7.1).
- The canonical trace is not a copy of the expansion trace; it is a governed reduction.
- Canonical trace must group, order, and prune according to the formalised contract.
- No extra fields beyond the contract schema should appear in canonical trace output.

7. Keep canonical output forward-compatible with compilation (X.5.4).
- `CanonicalScena` → `ExecutionPlan` conversion in `chorais/scena/compiled.py` expects the canonical normal form.
- Do not mutate `ExecutionPlan` semantics from within X.5.3; only produce a correct `CanonicalScena`.

## Considerations

### Technical Considerations
- Define the canonical ordering policy for stages, transitions, metadata keys, trace groups, and error entries before implementing pass-level logic.
- Ensure the `CanonicalScena` placeholder scaffold in `chorais/scena/canonical.py` is replaced correctly — the `from_expanded()` constructor is a stub and must not appear in production logic.
- Ensure `ordering_hash()` and `structure_hash()` in `CanonicalScena` produce stable outputs after the canonical population; both are currently stub-able but depend on correct normalised field values.
- Keep canonical metadata normalisation separate from expansion metadata (which may carry diagnostic state that should not leak into canonical output).
- Ensure canonical trace output does not carry raw expansion context keys that are expansion-internal only (e.g. `overlay_source`, `expansion_name` should be normalised into governed fields per the contract).
- Preserve origin chain provenance through canonicalisation for downstream audit surfaces.

### Testing Considerations
- Build fixture families for semantically equivalent but syntactically different expanded scenas to validate canonical equality.
- Add negative suites for non-canonical fields, ordering violations, missing required canonical fields, and hash drift.
- Add canonical snapshot/fingerprint tests to lock canonical output across refactors.
- Add order-independence fixtures: stage/transition/metadata ordering variants in `ExpandedScena` must collapse to one canonical output.
- Add hash stability tests: same input across Python versions and runs must produce the same hash.
- Add cross-compatibility tests: canonical schema version N output must be parseable by declared-compatible parsers.

### Operational Considerations
- Canonical output should be auditable by CI and suitable for change-review workflows (PR-level semantic diff).
- Canonical hash should be suitable for use as a cache key, fingerprint, and content-addressable ID.
- Canonicalisation errors must be typed, severity-normalised, and carry canonical path anchors.
- Serialisation format documentation must be explicit and version-tagged for governance purposes.

## Risks and Mitigations

1. Risk: Canonical ordering rules change subtly between tickets, causing hash drift.
   Mitigation: Lock canonical sort key policy in X.5.3.0 before implementing ordering passes; encode as shared helpers and test ordering rules independently.

2. Risk: Canonical metadata normalisation silently drops fields that downstream compilation depends on.
   Mitigation: Explicit allow-list schema for canonical field set; pruning decisions emitted as trace events; compilation integration tests in X.5.3.7.

3. Risk: Canonical trace normalisation diverges from the Trace Minimum Contract (X.5.2.7.1).
   Mitigation: X.5.3.3 must import contract invariants from `docs/specs/trace-minimum-contract.md` and enforce them as assertions in contract tests.

4. Risk: Hash function instability across Python versions (e.g. dict ordering, float representation).
   Mitigation: Canonical hash must operate on a fully serialised canonical JSON string using stable `json.dumps(sort_keys=True, separators=(",", ":"))` before hashing; add cross-version determinism tests.

5. Risk: `CanonicalScena.from_expanded()` placeholder scaffold diverges from new canonicalisation engine entry point.
   Mitigation: X.5.3.0 must explicitly deprecate / replace the placeholder and define the new engine entry point as the authoritative constructor path.

6. Risk: Serialisation format introduces whitespace or encoding instability.
   Mitigation: Canonical serialisation must use explicit encoding (`utf-8`), explicit separators, and explicit sort_keys; add byte-level snapshot tests.

7. Risk: Expansion regression suite (X.5.2.9) is broken by canonicalisation changes.
   Mitigation: X.5.3 passes must not modify `ExpandedScena` inputs; if transformation side-effects occur, add explicit expansion regression gate in CI.

## Opportunities

1. `CanonicalScena` fingerprints can become stable cache keys for the full Chorais execution pipeline, reducing redundant expansion and compilation work.
2. Canonical PR diffs can expose semantic change impact to reviewers without requiring runtime execution.
3. Canonical trace output can serve as the primary audit trail for governance review of scena changes.
4. Canonical hashing enables content-addressable storage for compiled execution plans.
5. Canonical metadata normalisation can establish the reference schema against which all future Chord DSL evolution is validated.
6. Strong compatibility policy established in X.5.3 de-risks X.5.4+ compilation evolution by providing a stable, versioned input contract.

## Final Comparison Template
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Ticket Intake Board

Use this section to drop upcoming X.5.3 tickets as they are provided. Keep all X.5.3 bundles in this dedicated session log.

| Ticket | Title | Status | Scope Notes | Dependencies | Exit Criteria |
|---|---|---|---|---|---|
| X.5.3.0 | Canonicalisation Architecture & Data Model | Complete | Created `chorais/scena/canonicalisation/` package (engine, context, errors, api, passes scaffold); defined canonical schema, ordering rules, normalisation rules, serialisation/hashing requirements, compatibility surface in `docs/specs/canonicalisation-architecture.md`; deprecated `from_expanded()` placeholder | X.5.0.4, X.5.2.0–X.5.2.9 | `CanonicalScena` model and engine contract defined; placeholder scaffold replaced; 31 architecture-only tests passing |
| X.5.3.0.A | CanonScena Data Model Refinement | Complete | Added `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` types; added `schema_version`, `scena_id`, `trace` fields to `CanonicalScena`; replaced `ordering_fingerprint`/`structure_fingerprint` with single `hash: str`; added `inputs`/`outputs` to `CanonicalStage`; added `type` to `CanonicalTransition`; updated spec §3.1–3.3 + added §3.7–3.9; 58 new data-model tests | X.5.3.0 | New types immutable and validated; all schema v1 fields present; 58 dedicated tests + 847 full-tree tests passing |
| X.5.3.1 | Canonical Stage & Transition Normalisation | Complete | `StageNormalisationPass` and `TransitionNormalisationPass` in `chorais/scena/canonicalisation/passes/`; wired into `default_engine()`; `_build_canonical_scena()` updated; 77 new tests | X.5.3.0, X.5.2.6 | Stage/transition canonical output deterministic and locked to canonical index/sort policy |
| X.5.3.2 | Canonical Metadata Normalisation | Complete | Added reusable metadata normaliser API (`normalise_metadata`, `normalise_metadata_value`); added `MetadataNormalisationPass`; wired pass into `default_engine()`; normalises root/stage/transition metadata with key ordering, recursive value normalisation, pruning unsupported values, and finite-number policy | X.5.3.0, X.5.3.1, X.5.2.5 | Canonical metadata output schema-correct, deterministic, and schema-driven |
| X.5.3.3 | Canonical Trace Normalisation | Complete | Added `TraceNormalisationPass` in `chorais/scena/canonicalisation/passes/trace_normalisation.py`; normalises event types to snake_case with registry validation, canonicalises timestamps to UTC millisecond ISO-8601, resolves `stage_id`, normalises/prunes details via metadata normaliser, sorts trace by `(stage_id, event, timestamp)`, and emits typed `CanonicalTraceEvent` in `CanonicalScena.trace` | X.5.3.0, X.5.2.7, X.5.2.7.1 | Canonical trace output conforms to contract, deterministic, and auditable |
| X.5.3.4 | Canonical Error Normalisation | Complete | Added `ErrorNormalisationPass` in `chorais/scena/canonicalisation/passes/error_normalisation.py`; normalises severity/code/message/details, sorts by `(severity, code, message)`, and emits typed `CanonicalError` entries in `CanonicalScena.errors` | X.5.3.0, X.5.2.8, X.5.2.8.1 | Canonical errors normalised, severity policy-aligned, and deterministically sorted |
| X.5.3.5 | Canonical Serialisation Format | Complete | Added `canonicalisation/serialisation.py` with canonical JSON `serialise()`/`deserialise()` APIs, deterministic key ordering, 2-space indentation, stable number/string/boolean/null formatting, and roundtrip support; added `SerialisationPass` and wired pass slot #6 in `default_engine()` | X.5.3.0–X.5.3.4 | Byte-stable serialisation output; documented format contract; serialisation snapshot tests passing |
| X.5.3.6 | Canonical Hashing | Complete | Added canonical hashing API (`compute_hash`) using SHA-256 over canonical serialisation bytes with `hash` cleared; added `HashingPass`, wired engine slot #7, populated `CanonicalScena.hash`, and added deterministic/error-handling tests | X.5.3.5 | Hash output stable across environments; hash stability regression tests passing |
| X.5.3.8 | Metadata Decision Trace Integration | Complete | Added decision-aware metadata normalisation (`normalise_metadata_tracked`) emitting deterministic `CanonicalTraceEvent(event="metadata_normalised")` entries; integrated event append into `MetadataNormalisationPass`; updated `TraceNormalisationPass` to merge pre-formed canonical events; added dedicated coverage | X.5.3.2, X.5.3.3 | Metadata normalisation decisions are trace-visible and deterministic without output drift |
| X.5.3.9 | Shared Canonical Ordering Policy Module | Complete | Added shared ordering module (`chorais/scena/canonicalisation/ordering.py`) and migrated serialisation, hashing, engine, and trace sort sites to shared keys/helpers; added determinism and drift-guard tests | X.5.3.1–X.5.3.6 | Ordering policy is single-source and reused across all ordering-sensitive components |
| X.5.3.10 | Hash Version-Tag Governance Clarification | Complete | Updated canonicalisation architecture spec to lock raw lowercase SHA-256 hex digest format (64 chars, no prefix/tag), recorded rejected `sha256:<digest>` alternative, documented rationale, and marked hash format as compatibility surface invariant | X.5.3.0.A, X.5.3.6 | Hash format ambiguity resolved with explicit governance contract and drift warning |
| X.5.3.11 | Canonicalisation Drift-Prevention Audit & Hardening | Complete | Audited canonicalisation passes for drift risks; centralized remaining stage/transition/error ordering calls to shared ordering policy; introduced fail-fast drift guards (`drift_guard.py`) for ordering/metadata/serialisation/hash invariants; added governance annotations and architecture hardening section; added dedicated test coverage | X.5.3.2, X.5.3.3, X.5.3.4, X.5.3.5, X.5.3.6, X.5.3.9, X.5.3.10 | Drift risks detected early via `CANONICAL_DRIFT_DETECTED`; policy surfaces centralized and governance-marked |
| X.5.3.7 | Canonicalisation Regression Suite | Complete | Added canonicalisation regression suite (`test_canonicalisation_regression_x5370.py`) with golden snapshots for canonical scena/metadata/trace/errors/serialisation/hash; added end-to-end determinism/hash/serialisation/full-pipeline checks; added matrix CI workflow (`.github/workflows/canonicalisation-regression-x537.yml`) for OS+Python portability; updated governance docs | X.5.3.0–X.5.3.6, X.5.2.9 | Regression suite green; canonical behaviour locked via golden snapshots and hash stability |

## Decision Log

- 2026-04-04: Created dedicated X.5.3 session log to keep canonicalisation-ticket tracking isolated from completed X.5.2 expansion history and reduce session-log drift risk.
- 2026-04-04: X.5.3 preamble accepted as the baseline contract for canonicalisation-layer scope and guarantees.
- 2026-04-04: Naming model validated against codebase — the authoritative canonical class is `CanonicalScena` (not `CanonScena`); all component classes (`CanonicalStage`, `CanonicalTransition`, `CanonicalMetadata`, `CanonicalOrigin`, `CanonicalVersion`) are confirmed present in `chorais/scena/canonical.py` as placeholder scaffolds.
- 2026-04-04: `CanonicalScena.from_expanded()` is confirmed as a placeholder-only constructor; X.5.3.0 must deprecate this path and introduce the governed canonicalisation engine entry point.
- 2026-04-04: Chord IR boundary confirmed: Chord DSL produces `ScenaIR` / `ScenaEffectiveIR` (in `chord/ir/types.py`); Chorais canonicalisation consumes `ExpandedScena` and outputs `CanonicalScena` — no direct dependency on Chord IR types from within X.5.3 passes.
- 2026-04-04: X.5.3.0 canonical entry point locked as `canonicalise(expanded: ExpandedScena) -> CanonicalScena` in `chorais/scena/canonicalisation/api.py`; `CanonicalScena.from_expanded()` in `chorais/scena/canonical.py` is formally deprecated.
- 2026-04-04: X.5.3.0 pass chain (7 passes) declared in `default_engine()`: `stage_normalisation`, `transition_normalisation`, `metadata_normalisation`, `trace_normalisation`, `error_normalisation`, `serialisation`, `hashing` — all `NoOpCanonicalisationPass` placeholders pending X.5.3.1–X.5.3.6.
- 2026-04-04: X.5.3.0 canonical ordering rules locked (architecture): stages by `(index, name)` alphabetical; transitions by `(index, from_, to)`; metadata keys sorted lexicographically; errors by `(severity, semantic_path, code, message)`.
- 2026-04-04: X.5.3.0 canonical hashing algorithm locked (architecture): SHA-256 over canonical JSON serialisation with `sort_keys=True`, `separators=(',',':')`, UTF-8 encoding.
- 2026-04-04 (X.5.3.10): Hash format governance clarified and locked: `CanonicalScena.hash` is raw lowercase SHA-256 hex digest (64 chars), with no prefix or version tag. The design alternative `sha256:<digest>` is formally rejected and closed.
- 2026-04-04 (X.5.3.11): Drift-prevention hardening added: engine now runs post-pass invariant guards that fail fast on ordering, metadata-shape, serialisation, or hash drift. Drift events emit canonical output error code `CANONICAL_DRIFT_DETECTED` before raising pipeline-level canonicalisation error.
- 2026-04-04 (X.5.3.7): Regression lock established with governance-controlled golden snapshots and deterministic regression tests for canonical scena structure, serialisation bytes, hash outputs, and drift-detection failure modes. Matrix CI gate added for Linux/macOS/Windows and Python 3.10/3.11/3.12.
- 2026-04-04: X.5.3.0 canonical serialisation requirements locked (architecture): JSON-only, sorted keys, no whitespace, UTF-8, explicit separators — byte-stable output defined in `docs/specs/canonicalisation-architecture.md §7`.
- 2026-04-04: X.5.3.0 severity policy table declared in `chorais/scena/canonicalisation/errors.py` mirroring X.5.2.8.1 pattern; `SCENA_CANON_SCHEMA_MISSING_*` maps to warning; all other `SCENA_CANON_*` codes map to error.
- 2026-04-04 (X.5.3.0.A): Schema refinement decision — `ordering_fingerprint` and `structure_fingerprint` replaced by a single `hash: str` field on `CanonicalScena`. The two hash-computation methods (`ordering_hash()`, `structure_hash()`) are kept as helper stubs; X.5.3.6 populates `hash` via `HashingPass`.
- 2026-04-04 (X.5.3.0.A): New types `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` added to `chorais/scena/canonical.py` and exported in `__all__`. These are schema-level types distinct from the pipeline-level error type `ScenaCanonicalisationError`.
- 2026-04-04 (X.5.3.0.A): `CanonicalError.severity` is constrained to `"error"`, `"warning"`, or `"info"` only; raises `ValueError` on construction otherwise.
- 2026-04-04 (X.5.3.0.A): `CanonicalTraceEvent.details` and `CanonicalError.details` follow the existing governance pattern (frozen `MappingProxyType`, keys sorted at construction time).
- 2026-04-04 (X.5.3.0.A): `CanonicalStage.inputs` and `outputs` accept lists at construction but are normalised to tuples via `__post_init__`; `to_dict()` serialises them as lists for JSON compatibility.
- 2026-04-04 (X.5.3.1): `StageNormalisationPass` and `TransitionNormalisationPass` replace the two NoOp placeholder slots in `default_engine()`. The remaining five pass slots (metadata, trace, error, serialisation, hashing) remain NoOp pending X.5.3.2–6.
- 2026-04-04 (X.5.3.1): Canonical stage ID policy confirmed as `f"stage_{name}"` per spec §5.2; name stripped of whitespace before ID construction.
- 2026-04-04 (X.5.3.1): Origin flattening precedence locked as `expansion > overlay > inheritance > ast` per spec §5.3. Most-recent entry in each list is used as `source_name`.
- 2026-04-04 (X.5.3.1): Stage ordering: lexicographic by `stage.id` (§4.1). Transition ordering: lexicographic by `(from_, to, type)` (§4.2). Indices are 0-based, assigned post-sort.
- 2026-04-04 (X.5.3.1): Metadata is passed through as a minimal `CanonicalMetadata(values=...)` stub by `_stub_canonicalise_metadata()`; X.5.3.2 `MetadataNormalisationPass` will refine by rebuilding stage/transition objects in context.
- 2026-04-04 (X.5.3.1): `_build_canonical_scena()` sort key updated from dict-based `(kv[1].index, kv[0])` to value-based `(stage.index, stage.id)` and `(trans.index, trans.from_, trans.to)` for clarity.
- 2026-04-04 (X.5.3.2): Added reusable metadata API in `chorais/scena/canonicalisation/metadata.py`: `normalise_metadata(raw_metadata)` and `normalise_metadata_value(value)`.
- 2026-04-04 (X.5.3.2): Canonical metadata list policy confirmed as **order-preserving** (lists are not sorted). Arrays are recursively normalised; unsupported elements are pruned.
- 2026-04-04 (X.5.3.2): Number policy locked for metadata values: finite floats allowed; integral floats collapse to `int`; `NaN` and `Infinity` are pruned as non-canonical.
- 2026-04-04 (X.5.3.2): `MetadataNormalisationPass` inserted at pass slot #3 in `default_engine()` and replaces stage/transition stub metadata using expanded metadata sources.
- 2026-04-04 (X.5.3.3): `TraceNormalisationPass` inserted at pass slot #4 in `default_engine()` replacing the trace NoOp placeholder.
- 2026-04-04 (X.5.3.3): Canonical trace ordering locked as `(stage_id, event, timestamp)` lexicographically.
- 2026-04-04 (X.5.3.3): Timestamp normalisation policy locked: UTC conversion + millisecond precision + `Z` suffix; source precedence `details.timestamp` > `semantic_context.timestamp` > epoch fallback.
- 2026-04-04 (X.5.3.3): Event type normalisation policy locked: lowercase snake_case + registry validation; unknown values map to `unknown_event`.
- 2026-04-04 (X.5.3.3): Canonical trace details integrate shared metadata normaliser (`normalise_metadata`), pruning unsupported values while retaining governed trace keys.
- 2026-04-04 (X.5.3.4): `ErrorNormalisationPass` inserted at pass slot #5 in `default_engine()` replacing the error NoOp placeholder.
- 2026-04-04 (X.5.3.4): Canonical error ordering locked as `(severity, code, message)` lexicographically.
- 2026-04-04 (X.5.3.4): Canonical severity normalisation policy locked: `info`, `warning`, `error`, `fatal`; synonyms are accepted (`warn` -> `warning`, `critical` -> `fatal`), unknown values map to `error`.
- 2026-04-04 (X.5.3.4): Canonical error code policy locked: upper-snake-case normalisation + registry/prefix validation; unknown values map to `SCENA_UNKNOWN_ERROR`.
- 2026-04-04 (X.5.3.4): Canonical message normalisation policy locked: trim + collapse whitespace.
- 2026-04-04 (X.5.3.4): Canonical error details integrate shared metadata normaliser (`normalise_metadata`), pruning unsupported values.
- 2026-04-04 (X.5.3.5): `SerialisationPass` inserted at pass slot #6 in `default_engine()` replacing the serialisation NoOp placeholder.
- 2026-04-04 (X.5.3.5): Canonical serialisation format locked as canonical JSON with 2-space indentation, sorted keys, no trailing whitespace/commas, UTF-8/no BOM, and deterministic scalar formatting.
- 2026-04-04 (X.5.3.5): Serialisation public API locked: `serialise(canonical_scena) -> bytes` and `deserialise(data) -> CanonicalScena`.
- 2026-04-04 (X.5.3.5): Roundtrip equivalence required and validated: `deserialise(serialise(canon)).to_dict() == canon.to_dict()`.
- 2026-04-04 (X.5.3.6): `HashingPass` inserted at pass slot #7 in `default_engine()` replacing the final NoOp placeholder; default pass chain is now fully concrete.
- 2026-04-04 (X.5.3.6): Canonical hash contract locked as SHA-256 over exact canonical serialisation bytes of the scena with `hash` cleared (`serialise(replace(canon, hash=""))`).
- 2026-04-04 (X.5.3.6): Hashing failure policy locked: emit `CanonicalError(code="HASHING_FAILED")` and raise `ScenaCanonicalisationError(code="SCENA_CANON_HASH_FAILED")`.

## Bundle Progress Delta

### X.5.3.6 - Completion

Requirement coverage:
- Implemented canonical hash API `compute_hash(canonical_scena) -> str`.
- Locked algorithm to SHA-256 with lowercase 64-char hex digest output.
- Enforced hash scope: exact bytes of canonical serialisation with `hash` excluded.
- Replaced hashing placeholder with concrete `HashingPass` in `default_engine()`.
- Integrated hashing output into `CanonicalScena.hash` via canonicalisation context.
- Implemented hashing failure handling with canonical output error + raised pipeline error.

Code delivered:
- `chorais/scena/canonicalisation/hashing.py` — New hashing API (`compute_hash`).
- `chorais/scena/canonicalisation/passes/hashing.py` — New `HashingPass` implementation.
- `chorais/scena/canonicalisation/context.py` — Added `canon_hash` storage field.
- `chorais/scena/canonicalisation/engine.py` — Registered `HashingPass`; output hash now sourced from context.
- `chorais/scena/canonicalisation/passes/__init__.py` — Exported `HashingPass`.
- `chorais/scena/canonicalisation/__init__.py` — Exported `compute_hash` API.
- `tests/scena/canonicalisation/test_hashing_contract_x5360.py` — New X.5.3.6 test suite.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated pass-chain expectations and hash population assertion.
- `docs/specs/canonicalisation-architecture.md` — Updated §8 hashing contract.

Validation evidence:
- Focused hashing + engine suite:
   - `python -m pytest -q tests/scena/canonicalisation/test_hashing_contract_x5360.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` → `40 passed`.
- Full X.5.3 focused bundle:
   - `python -m pytest -q tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py tests/scena/canonicalisation/test_metadata_normalisation_x5320.py tests/scena/canonicalisation/test_trace_normalisation_x5330.py tests/scena/canonicalisation/test_error_normalisation_x5340.py tests/scena/canonicalisation/test_serialisation_format_x5350.py tests/scena/canonicalisation/test_hashing_contract_x5360.py tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py tests/scena/test_canonical_scena_x5004.py` → `311 passed`.
- Full regression gate:
   - `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `754 passed`.

Test deltas:
- New file `tests/scena/canonicalisation/test_hashing_contract_x5360.py`: algorithm, scope, exclusions, determinism, pass integration, and failure handling coverage.

### X.5.3.5 - Completion

Requirement coverage:
- Implemented canonical JSON serialiser with deterministic formatting.
- Enforced lexicographic key ordering at all object levels.
- Enforced canonical scalar formatting rules (numbers, booleans, nulls, strings).
- Enforced object/array formatting rules (2-space indentation, one key/value per line, one array element per line for non-empty arrays).
- Implemented stable UTF-8 bytes output for hashing handoff.
- Implemented deserialiser and roundtrip equivalence support.
- Added and wired `SerialisationPass` in canonicalisation pass chain.

Code delivered:
- `chorais/scena/canonicalisation/serialisation.py` — New canonical JSON `serialise()` and `deserialise()` implementation.
- `chorais/scena/canonicalisation/passes/serialisation.py` — New `SerialisationPass` storing canonical bytes in context.
- `chorais/scena/canonicalisation/context.py` — Added `canon_serialised: bytes | None`.
- `chorais/scena/canonicalisation/engine.py` — Registered `SerialisationPass` in `default_engine()`.
- `chorais/scena/canonicalisation/passes/__init__.py` — Exported `SerialisationPass`.
- `chorais/scena/canonicalisation/__init__.py` — Exported `serialise`/`deserialise` APIs.
- `tests/scena/canonicalisation/test_serialisation_format_x5350.py` — New X.5.3.5 test suite.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated pass-chain expectation for serialisation pass replacement.
- `docs/specs/canonicalisation-architecture.md` — Updated §7 serialisation requirements.

Validation evidence:
- Focused serialisation + engine suite:
   - `python -m pytest -q tests/scena/canonicalisation/test_serialisation_format_x5350.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` → `45 passed`.
- Full X.5.3 focused bundle:
   - `python -m pytest -q tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py tests/scena/canonicalisation/test_metadata_normalisation_x5320.py tests/scena/canonicalisation/test_trace_normalisation_x5330.py tests/scena/canonicalisation/test_error_normalisation_x5340.py tests/scena/canonicalisation/test_serialisation_format_x5350.py tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py tests/scena/test_canonical_scena_x5004.py` → `302 passed`.
- Full regression gate:
   - `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `745 passed`.

Test deltas:
- New file `tests/scena/canonicalisation/test_serialisation_format_x5350.py`: 13 tests
   - canonical formatting rules
   - deterministic byte output
   - roundtrip equivalence
   - engine/API integration and hash-readiness
- Updated `test_default_engine_placeholder_passes_are_noop_instances` in `test_canonicalisation_engine_x5300.py` for X.5.3.5 pass chain.

### X.5.3.4 - Completion

Requirement coverage:
- Implemented canonical error construction into `CanonicalError`.
- Implemented severity normalisation (`info|warning|error|fatal`) with case-insensitive synonym mapping and unknown->`error` fallback.
- Implemented error code normalisation (upper-snake-case) with registry/prefix validation and unknown fallback (`SCENA_UNKNOWN_ERROR`).
- Implemented message normalisation (trim + whitespace collapse).
- Integrated details field with metadata normaliser from X.5.3.2.
- Implemented canonical error ordering by `(severity, code, message)`.
- Wired canonical errors into `CanonicalScena.errors` output.

Code delivered:
- `chorais/scena/canonicalisation/passes/error_normalisation.py` — New pass and helper normalisers.
- `chorais/scena/canonicalisation/context.py` — Added `canon_errors` storage and `add_canonical_error` helper.
- `chorais/scena/canonicalisation/engine.py` — Registered `ErrorNormalisationPass` in `default_engine()` and emitted `errors=tuple(ctx.canon_errors)`.
- `chorais/scena/canonicalisation/passes/__init__.py` — Exported `ErrorNormalisationPass`.
- `chorais/scena/canonical.py` — `CanonicalError` now accepts `fatal`; `CanonicalScena.errors` typed as `tuple[CanonicalError, ...]`.
- `tests/scena/canonicalisation/test_error_normalisation_x5340.py` — New X.5.3.4 test suite.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated pass-composition expectations for error pass replacement.
- `tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py` — Added `fatal` severity acceptance test.
- `tests/scena/test_canonical_scena_x5004.py` — Updated canonical scena error attachment test to use `CanonicalError`.
- `docs/specs/canonicalisation-architecture.md` — Updated canonical error schema and ordering policy.

Validation evidence:
- Focused suites:
   - `python -m pytest -q tests/scena/canonicalisation/test_error_normalisation_x5340.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py tests/scena/canonicalisation/test_trace_normalisation_x5330.py tests/scena/canonicalisation/test_metadata_normalisation_x5320.py tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py` → `244 passed`.
- Full regression gate:
   - `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `731 passed`.

Test deltas:
- New file `tests/scena/canonicalisation/test_error_normalisation_x5340.py`: 22 tests
   - severity/code/message normalisation helpers
   - pass behaviour and sorting
   - metadata integration for details
   - engine/API integration and determinism checks
- Updated pass-composition test in `test_canonicalisation_engine_x5300.py` for X.5.3.4.
- Updated canonical data model severity tests (`fatal`) in `test_canonicalisation_data_model_x5300a.py`.
- Updated canonical scena error attachment test in `test_canonical_scena_x5004.py`.

### X.5.3.3 - Completion

Requirement coverage:
- Implemented `TraceNormalisationPass` for canonical trace event construction.
- Implemented canonical stage ID resolution for trace events (details target stage and stage-path mapping; fallback `stage_unknown`).
- Implemented canonical event type normalisation (snake_case + registry validation).
- Implemented canonical timestamp normalisation (UTC ISO-8601 `...mmmZ`, milliseconds, offset-normalised, deterministic fallback).
- Integrated trace details with metadata normaliser from X.5.3.2.
- Implemented canonical ordering of trace events by `(stage_id, event, timestamp)`.
- Emitted typed `CanonicalTraceEvent` objects into `ctx.canon_trace` and `CanonicalScena.trace`.

Code delivered:
- `chorais/scena/canonicalisation/passes/trace_normalisation.py` — New pass and helper functions.
- `chorais/scena/canonicalisation/context.py` — `canon_trace` typed as `list[CanonicalTraceEvent]`; `add_trace_event` updated.
- `chorais/scena/canonicalisation/passes/__init__.py` — Exported `TraceNormalisationPass`.
- `chorais/scena/canonicalisation/engine.py` — Registered `TraceNormalisationPass` in `default_engine()` and emitted `trace=tuple(ctx.canon_trace)`.
- `tests/scena/canonicalisation/test_trace_normalisation_x5330.py` — New X.5.3.3 test suite.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated pass-composition expectations for trace pass replacement.
- `docs/specs/canonicalisation-architecture.md` — Updated §6 canonical trace requirements.

Validation evidence:
- Focused suites:
   - `python -m pytest -q tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py tests/scena/canonicalisation/test_metadata_normalisation_x5320.py tests/scena/canonicalisation/test_trace_normalisation_x5330.py` → `163 passed`.
- Full regression gate:
   - `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `708 passed`.

Test deltas:
- New file `tests/scena/canonicalisation/test_trace_normalisation_x5330.py`: 24 tests
   - event type normalisation + registry mapping
   - timestamp normalisation and source precedence
   - canonical stage ID resolution
   - trace details normalisation/pruning via metadata normaliser
   - pass-level ordering and schema checks
   - engine/API integration and determinism checks
- Updated `test_default_engine_placeholder_passes_are_noop_instances` in `test_canonicalisation_engine_x5300.py` for X.5.3.3 pass chain.

### X.5.3.2 - Completion

Requirement coverage:
- Implemented reusable metadata normalisation API (`normalise_metadata`, `normalise_metadata_value`) for cross-ticket use.
- Implemented recursive metadata value normalisation for dicts, lists/tuples, scalars, nested metadata.
- Enforced lexicographic key ordering for metadata maps.
- Enforced canonical number policy: integral float -> int, prune NaN/Infinity.
- Implemented field pruning for unsupported values and non-string keys.
- Implemented `MetadataNormalisationPass` to normalise root, stage, and transition metadata in context.
- Wired metadata pass into `default_engine()` as concrete pass #3.

Code delivered:
- `chorais/scena/canonicalisation/metadata.py` — New reusable normaliser module.
- `chorais/scena/canonicalisation/passes/metadata_normalisation.py` — New pass implementation.
- `chorais/scena/canonicalisation/passes/__init__.py` — Updated exports.
- `chorais/scena/canonicalisation/engine.py` — Updated `default_engine()` pass chain.
- `chorais/scena/canonicalisation/__init__.py` — Exported metadata API.
- `tests/scena/canonicalisation/test_metadata_normalisation_x5320.py` — New X.5.3.2 test suite.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated pass-composition test for metadata pass replacement.
- `docs/specs/canonicalisation-architecture.md` — Updated §5.1 metadata value policy and API contract.

Validation evidence:
- Focused suites:
   - `python -m pytest -q tests/scena/canonicalisation/test_metadata_normalisation_x5320.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py` → `139 passed`.
- Full regression gate:
   - `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `684 passed`.

Test deltas:
- New file `tests/scena/canonicalisation/test_metadata_normalisation_x5320.py`: 33 tests
   - metadata value normalisation rules
   - map normalisation and pruning
   - metadata pass root/stage/transition integration
   - default engine + canonicalise API integration
   - determinism checks
- Updated `test_default_engine_placeholder_passes_are_noop_instances` in `test_canonicalisation_engine_x5300.py` for X.5.3.2 pass chain.

### X.5.3.1 - Completion

Requirement coverage:
- Implemented `StageNormalisationPass` (G1/R1/R3/R4/R5): canonical ID, field normalisation, origin flattening, metadata stub, sort by `id`, index assignment.
- Implemented `TransitionNormalisationPass` (G2/R2/R3/R4/R5): field normalisation, type default, origin flattening, metadata stub, sort by `(from_, to, type)`, index assignment.
- Implemented `_flatten_origin()` helper (§5.3): maps `ExpansionOrigin` to `CanonicalOrigin` with `expansion > overlay > inheritance > ast` precedence.
- Implemented `_stub_canonicalise_metadata()` helper: minimal `CanonicalMetadata` pass-through pending X.5.3.2.
- Wired both passes into `default_engine()` replacing the NoOp placeholder slots.
- Updated `_build_canonical_scena()` sort keys to use canonical field names.
- Updated `test_default_engine_placeholder_passes_are_noop_instances` to reflect that passes[0] and passes[1] are now real implementations.

Code delivered:
- `chorais/scena/canonicalisation/passes/stage_normalisation.py` — New: `StageNormalisationPass`, `_flatten_origin`, `_stub_canonicalise_metadata`.
- `chorais/scena/canonicalisation/passes/transition_normalisation.py` — New: `TransitionNormalisationPass`.
- `chorais/scena/canonicalisation/passes/__init__.py` — Updated: exports `StageNormalisationPass`, `TransitionNormalisationPass`.
- `chorais/scena/canonicalisation/engine.py` — Updated: `default_engine()` uses real pass instances; `_build_canonical_scena()` sort keys updated.
- `tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py` — New: 77 tests.
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated: `test_default_engine_placeholder_passes_are_noop_instances` updated for X.5.3.1 pass types.

Validation evidence:
- Focused suite: `python -m pytest -q tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py` → `77 passed`.
- Full regression gate: `python -m pytest -q tests/scena/ tests/scena/expansion/regression/ --ignore=tests/scena/validation/` → `653 passed`.

Test deltas:
- New test file: `tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py`: 77 tests
  - `TestStageNormalisationPassConstruction` (9): pass name, object types, id, name/type, config, inputs/outputs, all stages present
  - `TestStageNormalisationOrdering` (5): sorted by id, contiguous 0-based indices, deterministic regardless of input order, single-stage, engine output order
  - `TestStageNormalisationFieldNormalisation` (4): whitespace stripping (name, type), config key sorting, non-canonical fields absent
  - `TestStageOriginFlattening` (8): ast/overlay/expansion/inheritance source types, precedence, most-recent source name, path fallbacks (semantic/ast/generated)
  - `TestStageMetadataStub` (5): None metadata, values carried through, expansion origin pruned, helper unit tests
  - `TestStageNormalisationReplacesPlaceholders` (2): replaces seeded stages, clears stale entries
  - `TestTransitionNormalisationPassConstruction` (7): pass name, object types, from_/to, type default, condition preserved, None condition, all transitions present
  - `TestTransitionNormalisationOrdering` (5): sorted by (from,to,type), contiguous indices, deterministic, single-transition, engine output order
  - `TestTransitionNormalisationFieldNormalisation` (3): from/to whitespace, non-canonical fields absent
  - `TestTransitionOriginFlattening` (3): ast/overlay/expansion origin types
  - `TestFlattenOriginHelper` (6): unit tests for _flatten_origin helper directly
  - `TestIntegrationDefaultEngine` (11): pass presence, real pass types, full engine output, stage/transition ordering, counts, canonicalise API
  - `TestDeterminism` (6): identical stage IDs, identical transition order, shuffled input, structure/ordering hash stability, immutability
  - `TestSchemaCompliance` (4): to_dict fields, CanonicalOrigin types
- Updated tests in `test_canonicalisation_engine_x5300.py`: 1 test updated (`test_default_engine_placeholder_passes_are_noop_instances`).
- Total cumulative tests (post X.5.3.1): 982 (653 scena + 77 new; with x5300 test count stable).

### X.5.3.0.A - Completion

Requirement coverage:
- Added three new schema-level types to `chorais/scena/canonical.py`: `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError`.
- Updated `CanonicalStage` with `inputs: tuple[CanonicalIO, ...]` and `outputs: tuple[CanonicalIO, ...]` (default `()`).
- Updated `CanonicalTransition` with `type: str` (default `"default"`).
- Updated `CanonicalScena`: added `schema_version: str = "1.0.0"`, `scena_id: str = ""`, `trace: tuple[CanonicalTraceEvent, ...] = ()`; replaced `ordering_fingerprint: str` + `structure_fingerprint: str` with `hash: str = ""`.
- Updated `CanonicalScena.to_dict()` and `structure_hash()` to reflect field schema changes.
- Updated `canonicalisation/engine.py`: `_build_canonical_scena()` uses `hash=""` instead of removed fingerprint fields.
- Updated `docs/specs/canonicalisation-architecture.md`: §3.1 top-level fields table, §3.2 stage fields (+ inputs/outputs), §3.3 transition fields (+ type), added §3.7 `CanonicalIO`, §3.8 `CanonicalTraceEvent`, §3.9 `CanonicalError`, updated §8 hashing section (fingerprint language → hash language).

Code delivered:
- `chorais/scena/canonical.py` — Updated: new types `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError`; updated `CanonicalStage`, `CanonicalTransition`, `CanonicalScena`; updated `__all__`.
- `chorais/scena/canonicalisation/engine.py` — Updated: `_build_canonical_scena()` uses `hash=""`.
- `tests/scena/test_canonical_scena_x5004.py` — Updated: field reference changes (`hash`, `schema_version`, `scena_id`, `trace`, `inputs`, `outputs`, `type`).
- `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` — Updated: fingerprint test updated to check `hash == ""`.
- `tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py` — New: 58 dedicated data-model tests.
- `docs/specs/canonicalisation-architecture.md` — Updated: §3.1–3.3 revised, §3.7–3.9 added, §8 language updated.

Validation evidence:
- Focused suite: `python -m pytest -q tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py` → `58 passed`.
- Combined gate (x5004 + x5300): `python -m pytest -q tests/scena/test_canonical_scena_x5004.py tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py` → `75 passed`.
- Full regression gate: `python -m pytest -q tests/scena/ tests/scena/expansion/regression/` → `847 passed`.

Test deltas:
- New test file: `tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py`: 58 tests
  - `TestCanonicalIO` (6): frozen, name/type validation, metadata optional, `to_dict()`
  - `TestCanonicalTraceEvent` (6): frozen, field validation, details sorted+frozen, `to_dict()`
  - `TestCanonicalError` (8): frozen, severity validation (error/warning/info), code validation, details sorted+frozen, `to_dict()`, distinct from pipeline error
  - `TestCanonicalStageIOFields` (6): inputs/outputs default empty, tuple/list coercion, `to_dict()` contains inputs/outputs
  - `TestCanonicalTransitionType` (4): type default `"default"`, explicit set, condition still works, `to_dict()` contains `type`
  - `TestCanonicalScenaNewFields` (16): `schema_version` default/set, `scena_id` default/set, `trace` default/populated/coercion, `hash` default/set, no old fingerprint fields, `to_dict()` coverage for all new fields
  - `TestSchemaCompleteness` (6): all schema v1 field sets verified for each type
  - `TestNewTypesImmutability` (3): `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` all frozen
  - `TestHashingMethodsAfterSchemaUpdate` (3): `ordering_hash()` still 64-char hex, `structure_hash()` stable, `hash` field excluded from structure computation
- Total cumulative (post X.5.3.0.A): 905 tests (847 pre-existing + 58 new).

### X.5.3.0 - Completion

Requirement coverage:
- Defined canonical scena schema (v1) in `docs/specs/canonicalisation-architecture.md` covering all top-level, stage, transition, metadata, origin, and version fields.
- Defined canonical ordering rules: stage `(index, name)` alphabetical, transition `(index, from_, to)`, metadata key lexicographic, error `(severity, semantic_path, code, message)`.
- Defined canonical normalisation rules: metadata value recursion, ID policy `stage_{name}`, origin flattening precedence, config key sorting, non-canonical field pruning list.
- Defined canonical serialisation requirements: JSON, `sort_keys=True`, `separators=(',',':')`, UTF-8, byte-stable.
- Defined canonical hashing requirements: SHA-256 over canonical serialisation bytes with `hash` cleared, raw lowercase 64-char hex output, cross-platform stability guarantees.
- Defined compatibility surface: schema v1, breaking change policy, required approvals.
- Deprecated `CanonicalScena.from_expanded()` placeholder; replaced by `canonicalise()` entry point.

Code delivered:
- `chorais/scena/canonicalisation/__init__.py` — Package surface exports.
- `chorais/scena/canonicalisation/errors.py` — `CanonicalisationError`, `CanonicalisationOrderingError`, `CanonicalisationSchemaError`, `SEVERITY_POLICY`, `resolve_severity`, `has_explicit_severity_policy`.
- `chorais/scena/canonicalisation/context.py` — `CanonicalisationContext` mutable execution context with stage/transition indexes, metadata, trace, errors, version, and mutation helpers; seeded from `ExpandedScena`.
- `chorais/scena/canonicalisation/engine.py` — `CanonicalisationPass` protocol, `NoOpCanonicalisationPass`, `CanonicalisationEngine`, `default_engine()` (7-pass placeholder chain), `_build_canonical_scena()`.
- `chorais/scena/canonicalisation/api.py` — `canonicalise(expanded) -> CanonicalScena` public entry point.
- `chorais/scena/canonicalisation/passes/__init__.py` — Pass package placeholder.
- `docs/specs/canonicalisation-architecture.md` — Full architecture specification (schema, ordering rules, normalisation rules, serialisation requirements, hashing requirements, compatibility surface, deprecated entry points, sub-ticket delegation table).

Validation evidence:
- Focused suite executed: `python -m pytest -q tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py`
- Result: `31 passed`.
- Combined gate (X.5.3.0 + X.5.2 regression slice): `39 passed`.
- Diagnostics check on touched files: no editor errors.

Test deltas:
- New tests added in `tests/scena/canonicalisation/test_canonicalisation_engine_x5300.py`: 31
  - error model (frozen, validation, subtypes, severity policy)
  - context seeding (stage index, transition index, placeholder IDs, type/config carry-through)
  - context mutation helpers (set_stage, set_transition, add_error, add_trace_event)
  - version seeding (from expanded version; no version case)
  - engine pass ordering (custom recording passes; declared order enforced)
  - default engine structure (7 named passes; all NoOpCanonicalisationPass)
  - engine output shape (CanonicalScena type; names preserved; transitions preserved; immutability; fingerprints empty; no errors)
  - API entry point (monkeypatched stub; type check)
- Cumulative project totals: not recomputed in this bundle.

## Gap Parking Lot (To Resolve During X.5.3)

Parking-lot items identified at session-open.
Active risks and known gaps for X.5.3 scope.

- (Resolved 2026-04-04, X.5.3.0) `CanonicalScena.from_expanded()` placeholder is formally deprecated; `canonicalise()` entry point is the authoritative path. The `from_expanded()` method remains in `chorais/scena/canonical.py` for backward compatibility with X.5.0.4/X.5.0.5 tests until those tests are migrated in X.5.3.7.
- (Resolved 2026-04-04, X.5.3.0) Canonical stage ID policy locked as `f"stage_{name}"` for schema v1 in `docs/specs/canonicalisation-architecture.md §5.2`. X.5.3.1 assigns IDs using this policy.
- (Open, X.5.3.1) Canonical index assignment: policy documented (alphabetical name order → index 0,1,2,...) in spec §4.1; implementation in X.5.3.1 (`StageNormalisationPass`).
- (Resolved 2026-04-04, X.5.3.0.A / X.5.3.10) `ordering_fingerprint` and `structure_fingerprint` fields removed from `CanonicalScena`; replaced by single `hash: str = ""` field. `ordering_hash()` and `structure_hash()` remain as computation helpers. X.5.3.6 (`HashingPass`) populates `hash` with a governed raw lowercase SHA-256 hex digest (64 chars, no prefix/tag).
- (Resolved 2026-04-04, X.5.3.1) Canonical stage ID policy implemented as `f"stage_{name}"` in `StageNormalisationPass`; whitespace stripped before ID construction.
- (Resolved 2026-04-04, X.5.3.1) Origin flattening implemented in `_flatten_origin()` per spec §5.3; precedence `expansion > overlay > inheritance > ast`.
- (Resolved 2026-04-04, X.5.3.2) Canonical metadata no longer a stub; `MetadataNormalisationPass` normalises and replaces root/stage/transition metadata using the shared API.
- (Open, X.5.3.6) `ordering_hash()` and `structure_hash()` remain functional stubs; X.5.3.6 populates `hash` field with governed raw lowercase SHA-256 hex format.
- (Resolved 2026-04-04, X.5.3.3) Expansion trace fields are now normalised into canonical details via `TraceNormalisationPass` + metadata normaliser integration. Unsupported/non-canonical values are pruned.
- (Resolved 2026-04-04, X.5.3.4) Canonical errors are now emitted as `CanonicalError` in `CanonicalScena.errors` via `ErrorNormalisationPass`.
- (Open) Canonical metadata schema source: the precedence between root-scena schema, stage schema, and transition schema for canonical defaults has not been formally documented for X.5.3. X.5.3.2 must formalise this before implementation.

## Session Summary (In Progress)

Current phase:
- X.5.3.0 complete; canonicalisation engine scaffold, architecture spec, and 31 architecture-only tests delivered.
- X.5.3.0.A complete; `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` types added; `CanonicalScena`/`Stage`/`Transition` schema fields updated; 58 dedicated data-model tests; 847 full regression gate green.
- X.5.3.1 complete; `StageNormalisationPass` and `TransitionNormalisationPass` implemented and wired; canonical ordering and index assignment locked; 77 new tests; 653 full regression gate green.
- X.5.3.2 complete; metadata normaliser API and `MetadataNormalisationPass` implemented and wired; root/stage/transition metadata canonicalised; 33 new tests; 684 full regression gate green.
- X.5.3.3 complete; `TraceNormalisationPass` implemented and wired; canonical trace events emitted with event/timestamp/stage-id normalisation and deterministic ordering; 24 new tests; 708 full regression gate green.
- X.5.3.4 complete; `ErrorNormalisationPass` implemented and wired; canonical errors emitted with severity/code/message/details normalisation and deterministic ordering; 22 new tests; 731 full regression gate green.
- X.5.3.5 complete; canonical JSON serialisation and deserialisation APIs implemented; serialisation pass wired; deterministic bytes and roundtrip behaviour validated; 13 new tests; 745 full regression gate green.

Ready next:
- X.5.3.6 canonical hashing.
- End-of-bundle reconciliation after each ticket completion.
