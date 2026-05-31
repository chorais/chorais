# Restored from Fugue Archive

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Source: archive/fugue_docs/concerns/detected_concerns_todo.md

# Detected Concerns — Deferred Cleanup Backlog

This file tracks concerns flagged during active development that were consciously deferred for final polish and cleanup. Each entry includes the context in which it was discovered, the technical details, and a draft ticket description ready to action.

---

## DC-5 — Runtime registry divergence should be rationalised into one authoritative runtime registry

**Detected during:** Task X.4.2 — Provider Runtime  
**Severity:** High (architectural duplication; runtime integration risk)  
**Status:** Open (tagged 2026-03-31)

### Concern Summary

The system currently has:

- one artifact-resolution registry for compile-time / Effective IR work
- two separate runtime-facing registry abstractions for execution-time behavior

This creates a divergence in runtime lookup semantics and risks entrenching compatibility code instead of converging on a single runtime contract.

### What Is In Each Registry

1. `chord/stdlib/loader.py::StdlibRegistry`
- expansions
- merged registry overlay entries
- artifact and source registration for resolution-time workflows
- chorus/scena effective-resolution helpers

2. `chorais/execution/registry.py::ProviderRegistry`
- legacy runtime backend lookup via `get_backend()`
- persona payload lookup
- cluster payload lookup
- broader execution-engine coupling surface

3. `chorais/providers/registry.py::ProviderRegistry`
- provider adapter lookup via `get()`
- provider capability lookup
- cleaner provider-runtime invocation abstraction

### Why This Matters

- Runtime code has to branch between `get_backend()` and `get()` semantics.
- Provider capability metadata and execution payload lookup live in different registry shapes.
- Future X.4 work for memory and safety could repeat the split if not corrected.
- Governance and distributed runtime layers will want a single runtime dependency boundary.

### Recommended Direction

- Keep artifact registry separate from runtime registry.
- Introduce or rationalise toward a single authoritative runtime registry entity.
- Wrap or migrate legacy `chorais/execution/registry.py` responsibilities behind the unified runtime surface.
- Standardize lookup semantics, capabilities, and runtime dependency access under one contract.

### Draft Follow-up Ticket

**DC-5 — Rationalise runtime registries into a single runtime registry contract**

*Business Requirements*
- Runtime execution must depend on one clear registry contract.
- Provider, persona, cluster, and future runtime dependencies must be resolved through one authoritative runtime surface.

*Technical Requirements*
- Define a unified runtime registry interface.
- Migrate provider runtime to depend on that interface only.
- Deprecate duplicate lookup paths (`get_backend()` vs `get()`) behind adapters or wrappers.
- Preserve backward compatibility during migration.

*Acceptance Criteria*
- Runtime code no longer contains branching for multiple registry lookup styles outside migration wrappers.
- Provider execution, persona lookup, and cluster lookup resolve through one runtime registry contract.
- Existing runtime test coverage remains green.

---

## DC-6 — IAM roles and authorization model should be formalized across runtime entities

**Detected during:** X.4 registry architecture work
**Severity:** High (security and governance boundary definition)
**Status:** Open (tagged 2026-03-31)

### Concern Summary

Authorization requirements are currently implicit and scattered. A unified IAM model
for runtime and artifact operations has not yet been specified.

The design needs to define role/permission boundaries for, at minimum:

- registries and registry categories
- assemblies
- personas
- clusters
- access points and invocation surfaces
- administrative and operator workflows

### Why This Matters

- Governance and distributed execution layers require explicit policy boundaries.
- Multi-tenant or environment-scoped deployments need deterministic access control rules.
- Future plugin categories and runtime extension points should inherit a consistent
    authorization contract instead of introducing ad hoc checks.
- Auditability depends on stable role and authorization semantics.

### Deferred Scope Note

This concern is intentionally recorded for future consideration only. No IAM design or
implementation is in scope for the current ticket bundle.

### Draft Follow-up Ticket

**DC-6 — Define IAM roles and authorization model for runtime and artifact surfaces**

*Business Requirements*
- Define clear role-based access expectations for core entities and execution surfaces.
- Ensure policy definitions are compatible with governance and future distributed runtime layers.

*Technical Requirements*
- Define IAM primitives (roles, permissions, scopes, bindings).
- Map permissions to registries, assemblies, personas, clusters, and access points.
- Specify authorization decision points in runtime orchestration and registry access.
- Define audit event shape for allow/deny decisions.
- Provide migration strategy for existing code paths with minimal breaking changes.

*Acceptance Criteria*
- A documented IAM authorization model exists and is approved.
- Entity-level permission matrix is defined for registries, assemblies, personas, clusters,
    and access points.
- Runtime and governance layers can consume a shared authorization contract.

---

## DC-1 — `reasoning_modality` silently dropped from cluster IR

**Detected during:** Ticket 8.1 — Standard Library Loader  
**Severity:** Medium (silent data loss; no load error, but field is not in cluster IR)  
**Status:** Resolved (2026-03-28)

### Resolution Summary

- Updated canonical grammar source in `spec/chord.ebnf` first, then fully regenerated grammar/parser artifacts via `scripts/rebuild_chord_parser.sh`.
- Updated generated grammar template in `scripts/generate_chord_g4_from_spec.py` to keep generator output aligned with spec.
- Added `ReasoningModalityField` to cluster fields and expanded cluster field parity for cognition fields already used by current stdlib cluster files.
- Added regression assertion in `tests/unit/test_stdlib_loader.py` to verify loaded cluster cognition retains `reasoning_modality`.
- Validation:
    - Parser-focused unit suites passed.
    - Full unit suite passed (`598` tests).

Result: cluster cognition fields are no longer silently dropped due to this grammar gap.

### Background

When running the stdlib loader baseline health check, ANTLR emitted the following warning for all five cluster chord files:

```
line 5:2 mismatched input 'reasoning_modality' expecting '}'
```

ANTLR's error-recovery continues parsing, so validation passes and the cluster registers successfully — but the `reasoning_modality` field is **silently dropped** from the cluster's `ClusterIR.cognition` dict.

### Root Cause

The grammar's `clusterFieldList` rule does not include `reasoningModalityField` as a valid `clusterField`. The field is currently only defined as a `personaCognitionField`:

```antlr
// chord/grammar/Chord.g4
personaCognitionField
    : ...
    | reasoningModalityField
    | ...
    ;

clusterField
    : ...
    // reasoningModalityField is NOT listed here
    ;
```

All five cluster cognition files in the standard library declare `reasoning_modality`:

- `clusters/arbiter/1.0.0/arbiter.chord`
- `clusters/divergent_explorer/1.0.0/divergent_explorer.chord`
- `clusters/mediator/1.0.0/mediator.chord`
- `clusters/outcome_reviewer/1.0.0/outcome_reviewer.chord`
- `clusters/synthesiser/1.0.0/synthesiser.chord`

### Options

1. **Add `reasoningModalityField` to `clusterField`** — clusters are specialised personas and the field is semantically valid for them. This is likely the correct fix. Requires grammar recompile and regeneration of `ChordLexer.py` / `ChordParser.py`.
2. **Remove `reasoning_modality` from all five cluster chord files** — if the design decision is that clusters should not carry this field. Less likely given the content of the files.

Option 1 is the recommended path.

### Draft Ticket

**DC-1 — Add `reasoning_modality` to cluster grammar field list**

*Business Requirements*
- Cluster cognition definitions may declare `reasoning_modality`.
- The field must survive the parse → IR pipeline without silent loss.

*Technical Requirements*
- Add `reasoningModalityField` to the `clusterField` rule in `chord/grammar/Chord.g4`.
- Regenerate ANTLR parser artefacts (`ChordLexer.py`, `ChordParser.py`, `ChordVisitor.py`, `ChordListener.py`) from the updated grammar.
- Copy regenerated files into `chord/parser/generated/`.
- Verify the five cluster stdlib files no longer emit the `mismatched input 'reasoning_modality'` ANTLR warning.

*Acceptance Criteria*
- `python -m unittest discover -s tests/unit` passes with no regressions.
- Loading any of the five cluster stdlib files produces a `ClusterIR` whose `cognition` dict contains a `reasoning_modality` key with the correct `StringIR` value.
- No ANTLR parse warnings are emitted for the five cluster stdlib files.
- A regression test in `test_stdlib_loader.py` asserts `reasoning_modality` is present in at least one loaded cluster IR (e.g. `Arbiter@1.0`).

---

## DC-2 — Minor validator rule surface exceeds current parseable grammar surface

**Detected during:** Ticket 9.2 — Minor Validator (Detailed Ticket)  
**Severity:** Medium (validator coverage exists, but some rule paths are IR-level only)  
**Status:** Open (tagged 2026-03-28)

### Concern Summary

Minor validator constraints are implemented and enforced, but several requested examples for rejection/acceptance cannot currently be represented directly through the present grammar surface. Those paths are covered by IR-level regression fixtures instead of parse-text fixtures.

### What Was Preserved

- Dedicated minor validator module is in place and integrated into IR validation pipeline.
- Typed errors and disallowed-rule enforcement are active in runtime validation.
- Regression suite includes required disallowed categories, with some checks expressed via direct IR fixtures where parse forms are unavailable.

### Why This Matters

This creates a temporary gap between language-level authoring examples and parser-level testability for some minor constraints. Behavior is enforced, but not all examples can be authored as canonical `.chord` snippets yet.

### Draft Follow-up Ticket

**DC-2 — Align grammar surface with Minor validator rule examples**

*Business Requirements*
- Minor profile examples in docs/spec should be representable as valid parse inputs when intended, and invalid parse inputs should fail deterministically at the expected layer.

*Technical Requirements*
- Audit Minor validator rule set against `spec/chord.ebnf` and identify missing/ambiguous grammar affordances.
- Add or refine grammar rules where needed, regenerate parser artifacts, and update AST/builder paths.
- Convert IR-only minor regression fixtures to parse-text fixtures where grammar support becomes available.

*Acceptance Criteria*
- Required minor disallowed/allowed examples are testable from parse-text inputs where intended by spec.
- No drift between grammar, validator, and regression expectations.
- Full unit suite passes.

---

## DC-3 — CLI integration for Minor -> Major upgrade command

**Detected during:** Ticket 9.7 — Minor -> Major Upgrade Pipeline  
**Severity:** Medium (pipeline exists in code, but no user-facing command surface)  
**Status:** Open (tagged 2026-03-29)

### Concern Summary

The upgrade pipeline is available programmatically, but CLI workflow is not yet implemented.
Required command:

`chord upgrade <file.chord> --to-major`

### Why This Matters

Without a first-class CLI command, developer tooling and enterprise automation cannot invoke Minor -> Major upgrade consistently.

### Draft Follow-up Ticket

**DC-3 — Add CLI command for Minor -> Major upgrade**

*Business Requirements*
- Provide a single command entrypoint to upgrade a `.chord` file from Minor to Major profile.
- Support deterministic output and clear typed diagnostics on failure.

*Technical Requirements*
- Add CLI command handler for `chord upgrade <file.chord> --to-major`.
- Wire parser -> IR builder -> validator -> effective builder -> expansion apply -> canonical emitter pipeline.
- Return non-zero exit code and typed error messaging on profile/expansion/emitter failures.

*Acceptance Criteria*
- Command upgrades valid minor persona/cluster/assembly inputs.
- Output is deterministic across repeated runs.
- Failure modes map to typed upgrade errors.

---

## DC-4 — Existing parser warning noise from nested stdlib map keys

**Detected during:** Repeated full-suite validation across Tickets 9.4 through 9.8  
**Severity:** Medium (non-failing, but persistent parser warning noise masks real parser regressions)  
**Status:** Open (tagged 2026-03-29)

### Concern Summary

The full unit suite still emits repeated ANTLR parser warnings of the form:

```text
line 60:8 mismatched input 'safety' expecting '}'
line 69:6 mismatched input 'risk_level' expecting '}'
```

Tests still pass and the suite exits cleanly, but the warning noise is printed many times and makes it harder to distinguish new parser regressions from known background issues.

### Where It Arises

Confirmed source patterns are nested map keys inside authored `.chord` files, especially under `weights.dynamic_rules` structures. Representative examples:

- `standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord`
    - line 60: `safety {`
    - line 69: `risk_level {`
- `standard_library/personas/core/strategist/1.0.0/strategist.chord`
    - line 64: `safety {`
    - line 69: `risk_level {`

Similar `risk_level { ... }` blocks also appear across many other stdlib personas/clusters and test fixtures.

### Current Working Theory

This appears to be a grammar/parsing ambiguity around nested generic map keys when those keys overlap with reserved language field names or other special tokens. In practice, authoring patterns like:

```chord
cluster_type {
    safety {
        ...
    }
}

risk_level {
    high {
        ...
    }
}
```

are intended as plain nested map/object keys, but the parser is not consistently accepting them in that position and falls back to error recovery.

### Why This Has Not Been Fixed Yet

- The warnings are non-failing, so they have not blocked ticket completion.
- The exact intended grammar rule is not yet fully pinned down:
    - Should reserved field names like `safety` be legal as generic nested map keys everywhere?
    - Is `risk_level` meant to be parsed as an ordinary identifier in these contexts, or should those sections use a different canonical syntax?
    - Is the issue in `spec/chord.ebnf`, the generator, the generated parser artifacts, or an AST visitor assumption after parse recovery?
- Fixing it safely likely requires a grammar change plus parser regeneration and targeted regression tests, not just a loader/validator patch.

### Suggested Actions

1. Add a focused parser regression test using the minimal failing nested-map shape extracted from `safety_officer.chord`.
2. Audit `spec/chord.ebnf` for how nested map keys are tokenized/parsed when they collide with reserved field names.
3. Confirm whether `safety`, `strategy`, `risk_level`, and similar labels are intended to be valid generic nested keys in all map contexts.
4. If yes, widen grammar support and regenerate parser artifacts.
5. If no, define the canonical syntax migration and update affected stdlib/testdata files.
6. After the fix, assert full-suite parser output is quiet for these known files.

### Draft Follow-up Ticket

**DC-4 — Eliminate known parser warning noise from nested stdlib map keys**

*Business Requirements*
- Full test runs should not emit known-background parser warnings for valid stdlib/test fixtures.
- Parser warning output should remain meaningful so new regressions are easy to spot.

*Technical Requirements*
- Identify the exact grammar ambiguity causing parse recovery on nested keys like `safety` and `risk_level`.
- Update grammar/spec/generator/generated parser artifacts as needed.
- Add focused parser regression tests for the failing nested-map pattern.
- Verify affected stdlib and fixture files parse without warning noise.

*Acceptance Criteria*
- `python -m unittest discover -s tests/unit` passes with the known `safety` / `risk_level` parser warnings removed.
- A focused regression test covers the previously noisy nested-map shape.
- Any grammar or syntax migration is documented if authoring changes are required.

---

## DC-5 — Persistent memory backend is stubbed in runtime hooks

**Detected during:** Ticket 10.6 — Safety & Memory Runtime Hooks  
**Severity:** Medium (functionality gap is intentional and isolated)  
**Status:** Open (tagged 2026-03-29)

### Concern Summary

`memory_writeback` now supports both `ephemeral` and `persistent` modes at the rule layer, but persistent storage is intentionally stubbed.
In persistent mode, entries are queued under runtime state (`persistent_queue`) and not written to an external durable store.

### Why This Matters

Runtime semantics are complete for rule resolution and mode dispatch, but production persistence guarantees (durability, replay, retention policy, isolation) are not yet implemented.

### Current Behavior

- `ephemeral` mode: writes directly to in-context `memory_state.entries` (bounded by `max_entries`).
- `persistent` mode: writes to `memory_state.persistent_queue` and logs `memory.writeback.persistent.stubbed`.
- No external datastore I/O is performed.

### Draft Follow-up Ticket

**DC-5 — Implement persistent memory backend for runtime hooks**

*Business Requirements*
- Persistent memory mode must store entries durably beyond process lifetime.
- Retrieval should support scoped recall (persona/cluster/assembly/request) with deterministic behavior.

*Technical Requirements*
- Add pluggable persistence adapter interface (e.g., file/db/cloud-backed provider).
- Implement write/read paths for `memory_writeback` and `memory_retrieve` in persistent mode.
- Define retention and pruning policy compatible with `max_entries` semantics.
- Add failure isolation and typed persistence errors.

*Acceptance Criteria*
- Persistent mode no longer uses the in-memory stub queue as final storage.
- Memory survives process restart in integration tests.
- Retrieval ordering and pruning are deterministic.
- Unit and integration tests cover persistent read/write paths and failure modes.

---

## DC-6 — Chorus Effective IR does not yet apply expansions or full dependency graph semantics

**Detected during:** Ticket X.2.7 — Chorus Regression Suite  
**Severity:** Medium (core resolution works, but X.2.4 scope is only partially implemented)  
**Status:** Open (tagged 2026-03-30)

### Concern Summary

The chorus regression suite now covers grammar -> parser -> AST -> IR -> validator -> effective IR -> emitter for valid and invalid chorus fixtures, but it intentionally does **not** assert expansion application on chorus artifacts because that behavior is not implemented yet.

Current `build_chorus_effective_ir` behavior resolves assembly references into `EffectiveAssemblyIR` instances and carries authored config blocks through, but it does not yet:

- apply expansions to chorus-level fields or referenced assemblies in a chorus-specific pass,
- participate in a dedicated chorus expansion/dependency graph beyond basic file import edges,
- expose deterministic chorus-level dependency resolution semantics comparable to the assembly pipeline.

### Why This Matters

Ticket X.2.4 explicitly called for expansion application and dependency-resolution participation for chorus artifacts. The current implementation is sufficient for structural resolution and emission, but the effective layer is still missing the policy-driven merge stage that expansions use elsewhere.

### What Was Preserved

- Chorus declarations parse, build, validate, emit, and round-trip correctly.
- File-level validator rejects invalid routing and missing assembly references.
- Effective IR can resolve chorus assembly aliases into concrete effective assemblies deterministically.
- The new regression suite exercises the implemented chorus pipeline end to end without introducing Task 9 / Task 10 regressions.

### Draft Follow-up Ticket

**DC-6 — Complete chorus expansion application and dependency graph semantics**

*Business Requirements*
- Chorus effective IR must support deterministic expansion application comparable to other artifact classes.
- Chorus artifacts must participate in dependency graph construction and resolution semantics beyond same-file assembly lookup.

*Technical Requirements*
- Extend `build_chorus_effective_ir` with an expansion application phase for chorus-level config blocks.
- Define how chorus `uses` entries map into dependency resolution and graph edges.
- Add regression fixtures demonstrating expansion application on chorus-level `providers`, `memory`, `safety`, and `execution` fields.
- Update effective IR and graph tests to assert deterministic merge order and error handling.

*Acceptance Criteria*
- Chorus effective IR applies expansions deterministically across repeated runs.
- Chorus dependency graph participation is test-covered.
- Full unit suite passes with new chorus expansion fixtures and no regressions.

 **DC-7 - Conceptual renaming of Effective IR → Score IR, and AST IR → Sketch IR**
**Severity:** Low  
**Category:** Naming / Conceptual Model  
**Description:**  
The conceptual architecture now distinguishes between Sketch IR (syntactic) and Score IR (semantic). Current code uses implicit IR layers (AST + ValidatedScena) without explicit naming. No immediate refactor required, but a future naming alignment pass may be desirable for clarity.  
**Proposed Action:**  
Evaluate whether to introduce explicit `SketchIR` and `ScoreIR` classes in the Chord package, or keep the naming conceptual only.  
**Dependencies:**  
- X.5.3.0 Canonicalisation Architecture  
- GC review of naming spec  
**Status:** Open  

---

## DC-8 — Wire disk-based stdlib pipe manifest discovery into runtime bootstrap

**Detected during:** Ticket X.8.1.H — Pipe Discovery and Stdlib Integration
**Severity:** Medium (integration completeness / DX)
**Status:** Open (tagged 2026-04-14)

### Concern Summary

Pipe ingestion now supports stdlib/workspace manifests via builder APIs, but stdlib pipe manifests are not yet auto-discovered from disk in the runtime bootstrap path.

Current behavior requires callers to provide manifest mappings to `with_stdlib_pipe_manifest(...)` explicitly, which leaves a manual gap between packaged stdlib assets on disk and runtime registration.

### Why This Matters

- Stdlib pipe onboarding should be zero-manual where stdlib assets are present on disk.
- Runtime startup should have one canonical ingestion path for stdlib artifacts.
- Reduces risk of partially loaded stdlib where personas/clusters are present but stdlib pipes are unintentionally omitted.

### Draft Follow-up Ticket

**DC-8 — Add disk discovery for stdlib pipe manifests and wire into builder bootstrap**

*Business Requirements*
- Runtime bootstrap should auto-discover stdlib pipe manifests from canonical disk locations.
- Discovered stdlib pipes must be registered through `PipeRegistry.register` with canonical metadata and diagnostics.

*Technical Requirements*
- Define canonical stdlib pipe manifest locations and filename patterns.
- Add manifest loading utility (YAML/JSON/Python mapping) with deterministic parse and typed error diagnostics.
- Wire auto-loaded manifests into `RuntimeRegistryHubBuilder` bootstrap path before final `build()`.
- Ensure ingestion still flows through existing `with_stdlib_pipe_manifest(...)` normalization path.
- Add diagnostics for missing manifests, malformed files, and import/factory resolution failures.

*Acceptance Criteria*
- Given stdlib pipe manifests on disk, runtime bootstrap registers them without manual API calls.
- `hub.get_pipe(...)` and `hub.list_entries("pipes")` include auto-discovered stdlib pipes.
- Diagnostics capture malformed disk manifests without crashing unrelated category loading.
- Existing regression suite remains green.
