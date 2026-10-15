# HITL-3 Batch I: Runtime Hydration & Execution Envelope Integration — Session Log

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Date of opening:** 2026-09-18
**Mode:** Analysis + Implementation
**Status:** 🟢 OPEN — PHASE I.1 IMPLEMENTATION COMPLETE

---

## 1. Batch I Opening Preamble

Batch I is the **Runtime Hydration tranche** of mega-tranche HITL-3. It is the bridge
between the **H-series** (compiler, IR, inheritance) and the **J-series** (concurrency,
multi-persona execution).

Its purpose is to **hydrate fully merged, inheritance-aware scenas and assemblies into
runtime-executable structures and envelopes.**

### Session Identity

| Field | Value |
|---|---|
| Session name | `HITL-3-BATCH-I-RUNTIME-HYDRATION` |
| Batch name | I |
| Tranche title | Runtime Hydration & Execution Envelope Integration |
| Scope | Runtime hydration, execution envelope integration, runtime validation, runtime diagnostics, runtime CLI integration |
| Mode | Analysis + Implementation |
| Date/time of opening | 2026-09-18 |
| Current compiler state | H.3.x complete (inheritance subsystem finalized) |
| Current runtime state | pre-hydration (no `RuntimeScena` yet) |

### What Batch I Delivers

- A defined, stable `RuntimeScena` type.
- Hydration of `ScenaEffectiveIR` → `RuntimeScena`.
- An `ExecutionEnvelope` integration path (`RuntimeScena` → `ExecutionEnvelope`).
- Runtime validation passes and a runtime error model.
- Runtime diagnostics (hydration, resolution, transition/hydration trace logs).
- `chorais` CLI integration for hydration (`exec-scena`, `debug`, `trace`, `governance`).
- Documentation and examples.

---

## 2. Batch H DECOR Deviation Report

The following deviations from the original DECOR were recorded and are treated as
**canonical and stable** for Batch I. Batch I must not re-litigate them; it must build
on them.

### 2.1 Grammar & IR schema changes (C.1/C.2)

- **DECOR forbade** grammar and IR schema changes.
- The user **explicitly approved a grammar waiver** in H.3.
- `extends` was added to scena/assembly grammar.
- `extends`, `origins`, `merge_report`, `conflicts`, `inheritance_traces` were added to IR.
- **Batch I posture:** Treat these as canonical and stable. Do not modify them.

### 2.2 Assembly inheritance unresolved

- Assembly inheritance is declared in grammar and IR.
- Assembly inheritance is preserved through raising.
- **No `AssemblyMerger` exists.**
- **No assembly inheritance resolution occurs.**
- **Batch I decision:** Defer assembly inheritance resolution. Batch I hydrates scenas
  (which are fully merged). Assembly inheritance resolution is out of scope and reserved
  for a future batch. Batch I must not assume assembly inheritance is resolved.

### 2.3 MetadataEnvelope framework deferred

- DECOR proposed a `MetadataEnvelope` propagation system.
- Implementation used a lightweight `origins` dict instead.
- **Batch I posture:** Must not assume `MetadataEnvelope` exists. Use `origins` as the
  authoritative provenance mechanism.

### 2.4 CLI tests missing

- H.3.4 required CLI tests for inheritance flags.
- These tests were **not implemented**.
- **Batch I decision:** Defer adding H.3.4 CLI inheritance tests. Batch I focuses on
  runtime hydration CLI integration. (Recorded as a known gap; may be revisited.)

### 2.5 `inspect assembly` placeholder

- Assembly inspection reuses the EffectiveIR dump.
- No assembly inheritance diagnostics exist.
- **Batch I decision:** Defer enhancing assembly inspection. Assembly inheritance
  diagnostics are out of scope (see 2.2).

### 2.6 Round-trip determinism stable

- Sanity tool passes **61/61**.
- Raising/lowering is deterministic.
- Scena inheritance is stable.
- **Batch I posture:** Preserve this determinism at runtime. Runtime hydration must not
  break the H-series round-trip guarantees.

---

## 3. Dependency Summary

Batch I depends on the completed H-series and the existing runtime/scena infrastructure.

### Compiler / IR (H-series) — Inputs

- `ScenaEffectiveIR` — fully merged, inheritance-aware scena IR carrying
  `extends`, `origins`, `merge_report`, `conflicts`, `inheritance_traces`.
- `EffectiveAssemblyIR` — assembly IR carrying `extends` and `origins`.
- Deterministic raising/lowering (round-trip stable, 61/61 sanity).

### Existing Scena Pipeline (X-series)

- `chorais/scena/ast.py` → `validated.py` → `expanded.py` → `canonical.py` → `compiled.py`
  (`ExecutionPlan`) → `execution_envelope.py` (`ScenaExecutionEnvelope`).
- `ExecutionPlan` is the "only scena structure consumed by the runtime" today.

### Existing Runtime (X-series)

- `chorais/runtime/runtime_classes.py` — `ExecutablePlan`, `ExecutableStage`,
  `Transition`, `RuntimeState`, `RuntimeStep`, `PersonaRuntimeContext`, etc.
- `chorais/runtime/scena_runtime.py`, `scena_executor.py`, `execution_engine.py`.
- `chorais/runtime/errors.py` — typed runtime error model.
- `chorais/runtime/diagnostics.py` — structured diagnostics capture.
- `chorais/runtime/determinism_contract.py` — runtime determinism contract.
- `chorais/runtime/api_freeze_manifest.json` — frozen envelope field sets.

### Governance / Contracts

- `governance/runtime/canonical_runtime_continuity_contract.md` — canonical runtime form,
  normalization, ordering, invariants, determinism (RT-I1..RT-I10, RD1..RD6).
- `docs/envelopes/taxonomy.md` — envelope taxonomy & versioning.
- `docs/runtime/envelopes.md` — frozen envelope field sets.

### CLI

- `chorais/cli/main.py` — `chorais` CLI parser and dispatch.
- `chorais/cli/exec_scena.py` — scena execution transport.
- `chorais/cli/debug_cli.py`, `governance_commands.py`, trace subcommand.

---

## 4. Ticket Map Reference

The Batch I ticket map is stored in:

- **`HITL-3-BATCH-I-TICKET-MAP.md`**

The Batch I architectural overview is stored in:

- **`docs/design/runtime/HITL-3-BATCH-I-ARCHITECTURE-OVERVIEW.md`**

This overview establishes the conceptual, structural, and runtime foundations for the
entire Batch I tranche and is the reference for Phase I.1 (Runtime Hydration Layer).

Phases:

| Ticket | Title |
|---|---|
| I.1 | Runtime Hydration Layer |
| I.2 | Execution Envelope Integration |
| I.3 | Runtime Validation |
| I.4 | Runtime Diagnostics |
| I.5 | Runtime CLI Integration (`chorais`) |
| I.6 | Documentation & Examples |

---

## 5. High-Level Goals

1. **Hydrate scenas into runtime structures.** Define `RuntimeScena` and hydrate
   `ScenaEffectiveIR` → `RuntimeScena`, resolving providers, persona, safety, resources,
   and transitions.
2. **Integrate EffectiveIR with runtime envelopes.** Hydrate `RuntimeScena` →
   `ExecutionEnvelope`, attaching determinism, lineage, and governance metadata.
3. **Preserve determinism and inheritance semantics at runtime.** Runtime hydration must
   carry `origins`/inheritance traces forward and preserve H-series round-trip determinism.
4. **Prepare for Batch J (concurrency) and Batch K (persona grammar).** Batch I must leave
   clean seams so concurrency (J) and persona grammar unification (K) can build on it.

---

## 6. Constraints

- **Do not change H-series semantics.** The inheritance subsystem (grammar, IR, raising)
  is canonical and stable.
- **Do not introduce concurrency.** Reserved for Batch J.
- **Do not introduce persona grammar changes.** Reserved for Batch K.
- **Do not assume assembly inheritance is resolved.** No `AssemblyMerger`; defer.
- **Do not assume `MetadataEnvelope` exists.** Use `origins` for provenance.
- **Preserve determinism.** Runtime hydration must be deterministic and idempotent.
- **Backward compatible.** Existing runtime/scena surfaces must keep working.

---

## 7. Success Criteria

- [x] `RuntimeScena` defined and stable.
- [x] `ExecutionEnvelope` integration complete.
- [ ] Runtime validation and diagnostics in place.
- [ ] `chorais` CLI integration complete for hydration.
- [ ] Documentation and examples ready.

---

## 8. Batch I Readiness Confirmation

- ✅ **"Batch I is open."**
- ✅ **"DECOR deviations recorded."**
- ✅ **"Ticket map established."**
- ✅ **"Dependencies recorded."**
- ✅ **"Ready to proceed with Phase I.1 (Runtime Hydration Layer)."**

---

## 9. Phase I.1 Status

- ✅ **"Phase I.1 Runtime Hydration Layer started."**
- ✅ **"RuntimeScena type defined."**
- ✅ **"Hydration pipeline defined."**
- ✅ **"Sequence sketch produced."**
- ✅ **"Ready for implementation."**

Phase I.1 design is recorded in:

- **`HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md`**

---

## 10. Phase I.1 Implementation Record

**Status:** 🟢 IMPLEMENTATION COMPLETE — TESTS PASSING

### Delivered

- **`chorais/runtime/hydration.py`** — the full Runtime Hydration Layer:
  - `RuntimeScena` type (frozen, immutable) with identity, runtime provider
    instances, persona context, safety guards, resource handles, transition
    graph, and provenance/diagnostics.
  - `HydrationLogEntry` and the five hydration log types
    (`provider`/`persona`/`safety`/`resource`/`transition`).
  - `RuntimeHydrationLayer.hydrate(ScenaEffectiveIR, hub)` implementing the
    deterministic pipeline: providers → persona → safety → resources →
    transitions.
  - Typed hydration error model (`RuntimeHydrationError` + per-step
    subclasses) extending `TypedRuntimeError`.
  - `value_to_python` (ValueIR → python) and `validate_runtime_scena`
    (preliminary validation hooks, fully wired in I.3).
- **`tests/test_hitl_3_batch_i_runtime_hydration.py`** — 10 tests covering
  structure/identity, deterministic provider ordering, persona/safety/resource
  hydration, transition graph + reachability, provenance carry-forward,
  hydration logs, cross-hydration determinism, validation hooks, and typed
  error on missing provider.

### Design Decisions (recorded for downstream phases)

- **Definition vs instance separation.** `RuntimeScena` (I.1) is the **scena
  identity layer** (definition): `scena_name` (bare) + `scena_version` +
  derived `scena_id`. The **execution identity** (`run_id`/`envelope_id`)
  belongs on the `ExecutionEnvelope` (I.2), matching the existing
  `ExecutionPlan` → `ScenaExecutionEnvelope` split. A hydrated scena is
  reusable and not yet a specific run.
- **`scena_name` is the bare name only** (e.g. `"Flow"`); the fully-qualified
  id is the derived `scena_id` property (`"Flow@1.0"`). This avoids
  double-versioning (`name@version@version`) since the codebase recomputes
  `f"{name}@{version}"` on demand.
- **Version-aware keying via `canonical_entity_key(name, version)`.** All
  named-entity references (persona now; assembly/chorus later) resolve to the
  correct version through this single helper, so the scena `name`/`version`
  fields are never rejigged to accommodate keying. The helper guards against
  double-versioning when `name` already carries a version suffix.
- **Safety block hydration:** each `<name>` in a scena `safety` block is a
  guard; the pipeline name is derived from a `pipeline`/`mode` config key,
  falling back to the guard name. `safety_posture` defaults to `"default"`;
  real posture resolution is deferred to I.3 (governance).
- **Stage ids are normalized** (e.g. `"start__0"`); `entry_stage` and the
  `stages`/`transition_graph` keys use the normalized ids carried from
  EffectiveIR. Human-readable names are a separate field.
- **Persona key** is `name@version` (e.g. `"Analyst@1.0"`), matching the
  runtime registry convention.
- **Assembly inheritance is NOT resolved** (per deviation 2.2); assemblies
  are hydrated as-is. **`origins`** is used for provenance (per deviation 2.3).

### Future Enhancement / Concern — Provider Versioning

- **Concern:** providers are currently keyed by a **single name string** (e.g.
  `"openai-gpt4"`) with no version dimension. If providers gain versioning in
  the future (e.g. `openai-gpt4@1.0`), the provider hydration path and
  `canonical_entity_key` must be extended to carry a provider version.
- **Seam:** `canonical_entity_key(name, version)` is the single place to
  extend; provider hydration currently passes the provider name as-is.
- **Status:** logged as a potential future enhancement; not implemented in
  Batch I. No action required now.

### Validation

- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **10 passed**.
- `tests/test_h3_inheritance.py` — **3 passed** (no H-series regression).
- `chorais/runtime/hydration.py` — no diagnostics.

### Next Action

Proceed to **Phase I.3 (Runtime Validation)**: add runtime validation passes,
define runtime error model, and integrate runtime determinism checks.

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Phase I.2 — Execution Envelope Integration.*

---

## 11. Phase I.2 Status

- ✅ **"Phase I.2 Execution Envelope Integration started."**
- ✅ **"ExecutionEnvelope type defined."**
- ✅ **"Envelope hydration pipeline defined (new + replay modes)."**
- ✅ **"Sequence sketch produced."**
- ✅ **"Implementation complete."**
- ✅ **"Tests passing (18/18)."**

Phase I.2 design is recorded in:

- **`HITL-3-BATCH-I-I.2-EXECUTION-ENVELOPE.md`**

### Delivered (Phase I.2)

- **`chorais/runtime/envelope.py`** — the full Execution Envelope Hydration Layer:
  - `ExecutionEnvelope` type (frozen, immutable) with identity, embedded
    `RuntimeScena`, determinism metadata, lineage metadata, governance metadata,
    execution context, and diagnostics.
  - `EnvelopeHydrationLogEntry` and envelope hydration log types.
  - `ExecutionEnvelopeHydrationLayer.hydrate_new()` and `hydrate_replay()`
    implementing both new-execution and replay-mode hydration pipelines.
  - Typed envelope hydration error model (`ExecutionEnvelopeHydrationError` +
    per-step subclasses) extending `TypedRuntimeError`.
  - Deterministic envelope_id generation via UUID5 from canonical hashes.
  - **Replay-aware mode flag:** `execution_mode = "new" | "replay"`.
  - **Replay semantics enforced:** do NOT regenerate identity/determinism/lineage/
    governance metadata during replay; re-hydrate ephemeral objects only.

- **`tests/test_hitl_3_batch_i_execution_envelope.py`** — 18 tests covering
  envelope structure/identity, determinism metadata, lineage metadata,
  governance metadata, provenance carry-forward, execution context,
  envelope hydration logs, determinism across hydrations, deterministic JSON,
  replay mode (identity/determinism/lineage/governance preservation),
  execution_mode flag, replay failure on scena mismatch, and envelope immutability.

### Design Decisions (Phase I.2, recorded for downstream phases)

- **Definition vs instance separation continued.** `ExecutionEnvelope` (I.2)
  adds **execution instance** layer: `run_id` + `envelope_id` + execution context.
  The earlier `RuntimeScena` (I.1) remains the reusable scena definition.
  Both are immutable; lifecycle is defined separately (ADR-0058).

- **Determinism hashes are deterministic.** All component hashes (provider,
  persona, safety, resource, transition, envelope) are computed via
  `canonical_hash()` from `replay_contract.py`, ensuring determinism across
  executions and replays. Envelope_id is generated deterministically via UUID5
  from the envelope determinism hash + timestamp.

- **Lineage metadata carries forward from RuntimeScena.** Origins, conflicts,
  inheritance traces are all carried through without modification. Lineage_id
  and lineage_chain are generated fresh for each execution (not replayed).

- **Governance metadata is extracted but not fully validated yet.** The
  `GovernanceEnvelopeIR` from `ScenaEffectiveIR` is available but full
  validation is deferred to Phase I.3 (runtime validation). Phase I.2 extracts
  posture and records preliminary validation results.

- **Replay mode MUST NOT regenerate identity/determinism/lineage/governance.**
  This is enforced in `hydrate_replay()`. Replay reuses all metadata from the
  lineage envelope and only re-hydrates ephemeral runtime objects (providers,
  persona, safety, resources). Envelope_id, all hashes, lineage_id, and
  governance metadata are REUSED (not recomputed). This guarantees replay
  determinism and is critical for governance and audit.

- **Execution context is mutable at replay time.** Timestamp can be updated
  for deterministic test/runtime scenarios; parameters and environment can be
  adjusted for replay scenarios. But the core identity/determinism/lineage/
  governance metadata must remain identical.

- **Assembly inheritance is NOT resolved** (per deviation 2.2); assemblies are
  carried through unchanged. **`origins`** is used for provenance (per
  deviation 2.3). **No `MetadataEnvelope`** assumed.

### Validation (Phase I.2)

- `tests/test_hitl_3_batch_i_execution_envelope.py` — **18 passed**.
- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **11 passed** (no regression).
- `tests/test_h3_inheritance.py` — **3 passed** (no H-series regression).
- `chorais/runtime/envelope.py` — no diagnostics.

### Next Action

Proceed to **Phase I.3 (Runtime Validation)**: add full runtime validation
passes, wire validation hooks, and integrate runtime determinism checks.

---

## 12. Phase I.3 Status

### Delivered (Phase I.3)

- **`HITL-3-BATCH-I-I.3-RUNTIME-VALIDATION.md`** — comprehensive design doc (validation pipeline, error taxonomy, replay rules).
- **`chorais/runtime/validation.py`** — fully implemented runtime validation layer:
  - `ValidationLogEntry` (frozen dataclass) — immutable validation log entries.
  - `ValidationError` (frozen dataclass) — structured validation errors.
  - `RuntimeValidationReport` (frozen dataclass) — immutable validation result with identity, 7 validation result dicts, 7 validation log tuples, status, counts.
  - `RuntimeValidationError` base class + 7 typed subclasses.
  - `RuntimeValidationLayer.validate()` — full validation sequence (providers → persona → safety → resources → transitions → determinism → governance).
  - **Replay-aware determinism validation:** new mode validates hash format; replay mode verifies hash equality without recomputation.
  - **Assembly validation as-is** (no inheritance resolution).

- **`tests/test_hitl_3_batch_i_runtime_validation.py`** — 20 comprehensive tests:
  - Validation report structure, identity, immutability.
  - All validation passes (happy path).
  - All 7 validation logs present.
  - Provenance carry-forward.
  - Deterministic validation across runs.
  - New mode hash format validation.
  - Replay mode validation (preserves metadata, does NOT regenerate).
  - Result dicts present and correct.

### Design Decisions (Phase I.3)

1. **Validation report is immutable (frozen dataclass)** — guarantees immutable, hashable results.

2. **Determinism validation differs by mode:**
   - **New execution:** validate all 7 hashes are present and valid SHA256 format.
   - **Replay execution:** verify hash equality without recomputation; does NOT regenerate identity/determinism/lineage/governance.

3. **Replay validation is NOT hydration:** Only checks envelope correctness and ephemeral instantiation. Does NOT regenerate metadata.

4. **Validation result dict structure:** Each pass produces a result dict with total/passed/failed/warnings/errors.

5. **Assembly validation as-is:** No inheritance resolution (preserves Batch H deviation).

### Validation (Phase I.3)

- `tests/test_hitl_3_batch_i_runtime_validation.py` — **20 passed** ✅
- `tests/test_hitl_3_batch_i_execution_envelope.py` — **18 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **11 passed** (no regression) ✅
- **Total Phase I tests passing: 49/49** ✅

### Next Action

Proceed to **Phase I.4 (Runtime Diagnostics)**: add hydration trace logs and wire diagnostics into runtime CLI.

---

## 13. Phase I.4 Status

### Delivered (Phase I.4)

- **`HITL-3-BATCH-I-I.4-RUNTIME-DIAGNOSTICS.md`** — comprehensive design doc (15 sections, diagnostic bundle, pipeline, event model, replay rules, deterministic output).
- **`chorais/runtime/diagnostics.py`** — fully implemented runtime diagnostics layer:
  - `DiagnosticLogEntry` (frozen dataclass) — immutable diagnostic log entries.
  - `DiagnosticEvent` (frozen dataclass) — immutable diagnostic events (14 event types).
  - `RuntimeDiagnosticsBundle` (frozen dataclass) — immutable diagnostics bundle with 5 hydration logs, 7 validation logs, 5 envelope logs, 5 replay logs (if applicable), 4 event tuples, provenance.
  - `RuntimeDiagnosticsCollector.collect()` — full diagnostics collection pipeline.
  - **New execution mode:** collects hydration/validation/envelope logs, emits all diagnostic events.
  - **Replay execution mode:** reuses hydration/envelope logs from lineage, regenerates ephemeral objects, re-validates.
  - **Deterministic collection:** same output structure across multiple runs.
  - **Assembly diagnostics as-is** (no inheritance resolution).
  - Backward compatibility: `capture_error()` and `format_error()` utilities for existing code.

- **`tests/test_hitl_3_batch_i_runtime_diagnostics.py`** — 17 comprehensive tests:
  - DiagnosticLogEntry and DiagnosticEvent structure and immutability.
  - RuntimeDiagnosticsBundle structure, immutability, all fields present.
  - RuntimeDiagnosticsCollector new execution (basic, hydration/validation/envelope events).
  - RuntimeDiagnosticsCollector replay execution (reuses logs, ephemeral log, replay events).
  - Error handling (missing attributes handled gracefully).
  - Deterministic output (same structure across runs).
  - All 14+ diagnostic event types emitted correctly.

### Design Decisions (Phase I.4)

1. **RuntimeDiagnosticsBundle is immutable (frozen dataclass)** — guarantees immutable, hashable diagnostic results.

2. **Diagnostics collected from three sources:**
   - RuntimeScena (hydration logs from I.1)
   - RuntimeValidationReport (validation logs from I.3)
   - ExecutionEnvelope (envelope logs from I.2)

3. **Diagnostic events vs. logs:**
   - Logs are raw entries (status, message, details, provenance)
   - Events are structured, typed event emissions (14 event types)
   - Both are immutable and deterministic

4. **New execution vs. Replay execution:**
   - **New:** collects all logs fresh, emits all event types
   - **Replay:** reuses hydration/envelope logs, regenerates ephemeral logs, re-validates, emits replay events

5. **Diagnostic event types (14 total):**
   - **Hydration (5):** PROVIDER, PERSONA, SAFETY, RESOURCE, TRANSITION
   - **Validation (7):** PROVIDER, PERSONA, SAFETY, RESOURCE, TRANSITION, DETERMINISM, GOVERNANCE
   - **Envelope (4):** IDENTITY, DETERMINISM, LINEAGE, GOVERNANCE, DIAGNOSTIC
   - **Replay (5):** IDENTITY, DETERMINISM, LINEAGE, GOVERNANCE, EPHEMERAL_HYDRATION

6. **Deterministic collection:**
   - Logs extracted in deterministic order from RuntimeScena/ValidationReport/ExecutionEnvelope
   - Events emitted in fixed order (hydration → validation → envelope → replay)
   - All ordering_index values assigned deterministically

7. **Assembly diagnostics as-is:** No inheritance resolution (preserves Batch H deviation).

### Validation (Phase I.4)

- `tests/test_hitl_3_batch_i_runtime_diagnostics.py` — **17 passed** ✅
- `tests/test_hitl_3_batch_i_runtime_validation.py` — **20 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_execution_envelope.py` — **18 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **11 passed** (no regression) ✅
- **Total Phase I tests passing: 66/66** ✅

### Next Action

Proceed to **Phase I.5 (Runtime CLI Integration)**: integrate hydration/validation/diagnostics collection
into `chorais exec-scena`, `chorais debug`, `chorais trace`, `chorais governance`, `chorais profile`.

---

## 14. Phase I.5 Status

### Delivered (Phase I.5)

- **`HITL-3-BATCH-I-I.5-RUNTIME-CLI.md`** — comprehensive design doc (14 sections, CLI command specs, flags, output schemas, deterministic output rules, replay eligibility, drift detection, replay contract, replay goldens, CLI sequence sketch, assembly handling).
- **`chorais/cli/runtime_cli.py`** — fully implemented runtime CLI integration layer:
  - `build_runtime_hub()` — deterministic hub with CLI backends (providers, memory, safety, personas, scenas).
  - `load_effective_ir()` — parse chord → EffectiveIR.
  - `run_runtime_pipeline()` — full I.1–I.4 pipeline (hydrate → envelope → validate → diagnostics) for new and replay modes.
  - `replay_eligibility_check()` — mandatory Replay Eligibility Check (rejects partial/failed/missing-metadata/drifted/schema-incompatible).
  - `run_drift_detection()` — Drift Detection Framework integration (7 detectors via `DriftDetectionCoordinator`).
  - `build_replay_contract()` — Replay Contract integration (`ReplayContext`, `ReplayResult`, `ProvenanceBundle`, `ReplayEquivalenceReport`, `CanonConfidenceScore`).
  - `replay_golden_validate()` — replay-golden validation (provenance hash parity, mismatch report).
  - `format_output()` / `canonical_sha256()` — deterministic canonical JSON/YAML/text output and SHA-256 hashing.
  - `build_runtime_cli_output()` / `build_debug_output()` / `build_trace_output()` / `build_governance_output()` — CLI output builders.
  - Assembly handling as-is (no inheritance resolution).

- **`chorais/cli/main.py`** — wired into the CLI dispatch:
  - `run` — added `--mode {new|replay}`, `--envelope-in`, `--replay-golden-validate`; runtime pipeline path for replay/golden.
  - `debug` — added `--hydration`, `--validation`, `--envelope`, `--replay`, `--drift`.
  - `trace` — added `--hydration-events`, `--validation-events`, `--envelope-events`, `--replay-events`, `--drift-events`.
  - `governance` — added `runtime` subcommand with `--posture`, `--requirements`, `--forbids`, `--compatibility`, `--drift`.

- **`chorais/runtime/diagnostics.py`** — fixed an I.1↔I.4 integration bug: the collector was written against mocks and did not work with the real `RuntimeScena`/`ExecutionEnvelope`/`RuntimeValidationReport` structures. `_extract_log` now handles the real `HydrationLogEntry`, `EnvelopeHydrationLogEntry`, and `ValidationLogEntry` objects; `_collect_new`/`_collect_replay` now filter by step and use the real validation report fields. Backward compatibility with the mock-based I.4 tests is preserved.

- **`tests/test_hitl_3_batch_i_runtime_cli.py`** — 26 comprehensive tests:
  - Pipeline (new + replay), replay identity/determinism preservation, replay requires `--envelope-in`.
  - Replay Eligibility Check (accept valid, reject missing/partial/failed/drifted/schema-incompatible, allow empty conflicts).
  - Drift detection integration (all detectors, clean envelope).
  - Replay Contract integration (structure, deterministic hashes).
  - Replay-golden validation (parity, mismatch).
  - Deterministic output (canonical JSON, SHA-256, deterministic pipeline output).
  - CLI output builders (debug/trace/governance).
  - Assembly handling as-is.

### Design Decisions (Phase I.5)

1. **Replay is reconstruction, not re-hydration.** Replay reuses identity, determinism, lineage, governance, and provenance metadata from the lineage envelope; only ephemeral runtime objects are re-hydrated. Verified by `test_pipeline_replay_preserves_identity`.

2. **Replay Eligibility Check is mandatory.** Replay rejects envelopes that are partial, failed, missing metadata, drifted, or schema-incompatible. Empty-but-present `conflicts`/`inheritance_traces` are valid (no conflicts).

3. **Drift Detection uses the existing framework.** The 7 detectors run through `DriftDetectionCoordinator`; drift events surface through `debug --drift`, `trace --drift-events`, and `governance --drift`.

4. **Replay Contract structures are surfaced deterministically.** `ReplayContext`, `ReplayResult`, `ProvenanceBundle`, `ReplayEquivalenceReport`, and `CanonConfidenceScore` are built from envelope lineage and serialized canonically.

5. **CLI commands are extended, not replaced.** The existing `run`/`debug`/`trace`/`governance` behavior is preserved; the runtime pipeline is an additional path triggered by runtime flags.

6. **Assembly handling is as-is.** No `AssemblyMerger`; assemblies hydrate/validate/collect without inheritance resolution (preserves Batch H deviation).

7. **Diagnostics collector integration fix.** The I.4 collector was mock-only; it now works with the real I.1–I.3 objects while preserving the mock-based I.4 tests.

### Validation (Phase I.5)

- `tests/test_hitl_3_batch_i_runtime_cli.py` — **26 passed** ✅
- `tests/test_hitl_3_batch_i_runtime_diagnostics.py` — **17 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_runtime_validation.py` — **20 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_execution_envelope.py` — **18 passed** (no regression) ✅
- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **11 passed** (no regression) ✅
- `tests/test_hitl_3_batch_e_cli_errors.py` + `test_hitl_3_batch_e_e2e_user_surfaces.py` — **65 passed** (no regression) ✅
- **Total Phase I tests passing: 92/92** ✅

### Next Action

Proceed to **Phase I.6 (Documentation & Examples)**: runtime hydration docs, execution envelope docs,
CLI usage docs, and example scenas/envelopes.

---

## 15. Phase I.6 Status

### Delivered (Phase I.6)

- **`HITL-3-BATCH-I-I.6-DOCUMENTATION-AND-EXAMPLES.md`** — complete documentation bundle for Batch I:
  - Batch I overview (transformation chain, deliverables, governing contracts, key design decisions).
  - Runtime Hydration Layer (I.1), Execution Envelope (I.2), Runtime Validation (I.3),
    Runtime Diagnostics (I.4), Runtime CLI Integration (I.5).
  - Replay Contract integration, Drift Detection Framework integration (7 detectors),
    determinism guarantees (7 hashes), provenance chain, governance envelope metadata.
  - Assembly handling (Batch H deviation: as-is, no `AssemblyMerger`, no inheritance resolution).
  - Full CLI walkthroughs (`run --mode new`, `run --mode replay --envelope-in`,
    `debug --hydration`, `trace --replay-events`, `governance --drift`,
    `run --replay-golden-validate`).
  - Full examples library (deterministic, canonical JSON):
    - 7 example scena files (minimal, providers, persona, safety, resources, transitions, assemblies).
    - Example hydrated `RuntimeScena` (identity, providers, persona, safety, resources, transitions,
      provenance, hydration logs).
    - Example `ExecutionEnvelope` (identity, determinism, lineage, governance, diagnostics, canonical JSON).
    - Example `RuntimeValidationReport`, `RuntimeDiagnosticsBundle`, `ReplayContext`, `ReplayResult`,
      `ReplayEquivalenceReport`, `ProvenanceBundle`, `DriftEventBundle`.
  - Documentation sequence sketch (MANDATORY).

### Design Decisions (Phase I.6)

1. **Examples are deterministic and canonical.** All example JSON uses sorted keys, `,`/`:`
   separators, UTC timestamps, floats to 6 decimals, explicit nulls, and enum-by-value serialization.
2. **Hash values are illustrative but stable.** Placeholder 64-char SHA-256 hex strings are reproduced
   verbatim across replays to demonstrate determinism.
3. **Examples are grounded in the implementation.** Field names and canonical dict shapes are taken
   directly from `hydration.py`, `envelope.py`, `validation.py`, `diagnostics.py`, `replay_contract.py`,
   `canon_confidence.py`, `drift_detection_framework.py`, and `runtime_cli.py`.
4. **Assembly handling documented as-is.** No `AssemblyMerger`; assemblies hydrate/validate/collect
   without inheritance resolution (Batch H deviation preserved).

### Validation (Phase I.6)

- Documentation bundle generated.
- Examples library generated.
- Replay documentation generated.
- Drift documentation generated.
- Determinism documentation generated.
- Provenance documentation generated.
- Assembly documentation generated.
- CLI walkthroughs generated.
- Documentation sequence sketch generated.

### Session Log Entries (Phase I.6)

- "Phase I.6 Documentation & Examples started."
- "Documentation bundle generated."
- "Examples library generated."
- "Replay documentation generated."
- "Drift documentation generated."
- "Determinism documentation generated."
- "Ready for Batch J.0 (Governance Contract Compliance Audit)."

### Next Action

Proceed to **Batch J.0 (Governance Contract Compliance Audit)**.

---
