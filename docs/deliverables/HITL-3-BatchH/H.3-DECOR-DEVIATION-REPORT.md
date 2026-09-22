# Batch H — DECOR Deviation Report

**Date:** 2026-09-18
**Author:** Governance Compiler (GC), HITL-3 mode
**Source of truth:** `conversation_history/HITL-3-BATCH-H/01-DECOR-ANALYSIS.md`
**Scope:** Comparison of the initial DECOR (Designs, Extensions, Constraints, Opportunities, Risks) against the final Batch H design and implementation.

---

## Executive Summary

Batch H is functionally complete: scena inheritance is fully implemented, tested, and surfaced through the `chord` CLI; the sanity tool now passes **61/61** files (it was 22/61 at the start of the conversation); and round-trip determinism is verified. However, the implementation **deviates from the original DECOR in several material ways**. The two most significant are:

1. **The two HARD constraints (C.1 "No Grammar Changes", C.2 "No IR Schema Changes") were both violated** — deliberately and with explicit user approval (the "grammar waiver in H.3"). `extends` was added to the scena/assembly grammar, and `extends`/`origins`/`merge_report`/`conflicts`/`inheritance_traces` were added to the IR schema.
2. **Assembly inheritance is carried but never resolved.** The DECOR Design D.1 and the H.3.1 prompt both called for an `AssemblyMerger`. No such component exists. Assembly `extends` flows through `AssemblyIR` → `EffectiveAssemblyIR` and is reconstructed on raising, but no parent assembly's graph/nodes/metadata are ever merged in.

The remaining deviations are smaller: the `MetadataEnvelope` framework (E.3/O.1) was never built (a lighter `origins` dict was used instead), the `inspect assembly` CLI target is a placeholder that reuses the effective-IR dump, and the H.3.4-required CLI tests were not written.

---

## 1. Designs

| ID | DECOR intent | Status | Notes |
|----|--------------|--------|-------|
| **D.1** | Four-layer lowering architecture; single-pass, metadata-preserving, round-tripable, immutable IR layers | **Implemented with deviation** | The DECOR's idealized pipeline (`Assembly → AssemblyIR → PersonaIR → ScenaIR → StageIR → EffectiveIR`) was **not** followed literally. Per explicit user correction, `ScenaMerger` was injected at the **IR level** (`IRBuilder → ScenaIR → ScenaMerger → EffectiveIRBuilder`), keeping `IRBuilder`/`EffectiveIRBuilder` as the primary path. Metadata preservation is achieved via an `origins` dict rather than a per-node `MetadataEnvelope`. The "immutability" principle is not strictly enforced — `ScenaMerger` copies/mutates `ScenaIR`. Round-tripability **is** implemented (`chord/ir/raising.py` reconstructs `extends`). |
| **D.2** | Persona inheritance model (three-tier: definition → usage → resolution) | **Implemented** | `resolve_personas()` in `pipeline_v2/assembly_lowering.py` handles transitive inheritance, type-conflict detection, and default injection. Note: native `persona extends` grammar is **deferred to Batch K**; H.2 uses dictionary-based resolution. |
| **D.3** | Scena merging & conflict resolution (dedup / extend / conflict) | **Implemented** | `ScenaMerger` in `chord/lowering/scena_merge.py` implements stage dedup, override, and conflict detection with the `SCENA_INHERITANCE_*` codes. |
| **D.4** | Governance envelope construction (global → persona → scena → effective) | **Implemented** | `_resolve_governance_envelope` in `chord/ir/effective_builder.py` implements the four-layer merge plus posture `requires`/`forbids`/`compatibility` validation. The DECOR's suggested `governance_envelope.runtime_hooks` reserved field was **not** added (deferred to Batch I). |

---

## 2. Extensions

| ID | DECOR intent | Status | Notes |
|----|--------------|--------|-------|
| **E.1** | Expanding IR node types (TimeoutMetadata, AggregateMetadata, GovernanceEnvelope runtime hooks) | **Deferred (as planned)** | Correctly deferred to Batch J. No IR node-type expansion was done. |
| **E.2** | Persona inheritance depth (transitive `persona extends persona`) | **Implemented** | `resolve_personas()` resolves transitive chains recursively. |
| **E.3** | Metadata propagation framework (`MetadataEnvelope` class) | **Not implemented as specified** | The `MetadataEnvelope` class was **never created**. A lighter-weight `origins: dict[str, str]` tracking was implemented instead. The DECOR explicitly marked this "not required for Batch H… document as Batch J opportunity," so this is a documented deferral, but the origins dict is only a partial substitute for the proposed framework. |

---

## 3. Constraints

| ID | DECOR intent | Status | Notes |
|----|--------------|--------|-------|
| **C.1** | **No Grammar Changes** (HARD) | **VIOLATED — user-approved** | `extends` was added to the scena/assembly grammar in H.3.0 (see `chord/grammar/Chord.g4`, `scripts/generate_chord_g4_from_spec.py`). This was an explicit, deliberate waiver granted by the user ("grammar waiver in H.3"). It is the single largest deviation from the DECOR. |
| **C.2** | **No IR Schema Changes** (HARD) | **VIOLATED — user-approved** | `extends`, `origins`, `merge_report`, `conflicts`, and `inheritance_traces` were added to `ScenaIR`, `ScenaEffectiveIR`, and `EffectiveAssemblyIR` in `chord/ir/types.py`. The user explicitly directed this ("add `extends` to ValidatedScena… Don't hide it in a separate IR"). |
| **C.3** | Deterministic lowering (SOFT) | **Implemented** | Deterministic ordering is enforced throughout (sorted keys, explicit merge order, deterministic JSON). |
| **C.4** | Single-node MVP scope (SOFT) | **Respected** | No distributed/federated semantics were added. |

---

## 4. Opportunities

| ID | DECOR intent | Status | Notes |
|----|--------------|--------|-------|
| **O.1** | Unified metadata propagation framework | **Partially implemented** | The `origins` tracking provides a form of metadata propagation, but the full `MetadataEnvelope` framework (E.3) was not built. Deferred. |
| **O.2** | Governance policy validation framework | **Implemented** | Posture `requires`/`forbids`/`compatibility` validation exists in `effective_builder.py`. |
| **O.3** | Round-trip audit trail | **Partially implemented** | `inheritance_traces`, `merge_report`, and the sanity round-trip provide an audit trail, but the full transformation audit trail (Chord→IR→EffectiveIR→Chord with divergence reporting) was not built as a dedicated framework. |
| **O.4** | Persona inheritance depth support | **Implemented** | Transitive persona inheritance works. |

---

## 5. Risks

| ID | DECOR intent | Status | Notes |
|----|--------------|--------|-------|
| **R.1** | Metadata loss during lowering (HIGH) | **Mitigated** | `origins` tracking preserves provenance through lowering. |
| **R.2** | Semantic ambiguity in scena merging (MEDIUM) | **Mitigated** | `ScenaMerger` + `SCENA_INHERITANCE_*` conflict codes. |
| **R.3** | Persona inheritance ambiguity (MEDIUM) | **Mitigated** | `resolve_personas()` + type-conflict detection. |
| **R.4** | Round-trip non-equivalence (HIGH) | **Mitigated** | `chord-sanity` now passes **61/61** (was 22/61 at conversation start). The `'list' object has no attribute 'name'` raising bug was fixed. |
| **R.5** | Governance envelope complexity (MEDIUM) | **Mitigated** | Posture validation in `effective_builder.py`. |
| **R.6** | Implementation scope creep (LOW) | **Occurred, but user-approved** | Grammar + IR schema changes (C.1/C.2) are scope creep relative to the DECOR, but they were intentional and directed by the user, not accidental. |

---

## 6. Additional deviations (beyond the DECOR, from the H.3.x prompts)

These were required by the H.3.1–H.3.4 prompts but are **not** present in the implementation:

1. **No `AssemblyMerger`.** The H.3.1 prompt and DECOR D.1 explicitly required an `AssemblyMerger` for assembly fragment merging + inheritance resolution. It does not exist. Assembly `extends` is carried through `AssemblyIR` → `EffectiveAssemblyIR` and reconstructed on raising, but **no parent assembly's graph/nodes/metadata are ever merged in**. Assembly inheritance is therefore *declared and preserved but not resolved*.

2. **No assembly inheritance tests.** There are no tests exercising `assembly extends` / assembly merge semantics.

3. **No CLI tests for the new inheritance flags.** H.3.4 §7.4 required tests for `inspect scena --origins/--inheritance/--conflicts/--traces/--round-trip`, `inspect assembly`, and the `inheritance` alias. None exist. The existing fastlane CLI tests only cover `inspect scena/ir/effective-ir` without the new flags.

4. **`chord inspect assembly` is a placeholder.** In `chord/test_runner/cli.py`, the `assembly` target reuses `collect_effective_ir_dump` (the same collection as `effective-ir`), with the comment "Same collection for now." There is no dedicated assembly diagnostics collection.

5. **`chord inspect assembly` / `inheritance` alias are wired but untested.** The CLI parser and dispatch handle them, but no test exercises them.

---

## 7. What was implemented as specified (no deviation)

- Scena inheritance (`extends`) end-to-end: grammar → AST → IR → `ScenaMerger` → EffectiveIR → raising.
- Origin tracking, merge reports, conflict lists, and inheritance traces on `ScenaIR` / `ScenaEffectiveIR`.
- Governance inspection utilities (`chord/lowering/inheritance_inspector.py`).
- CLI formatter with deterministic text/JSON/YAML and `--no-color` (`chord/cli_helpers/inheritance_formatter.py`).
- `chord inspect scena --origins/--inheritance/--conflicts/--traces/--round-trip` and the `chord inheritance` alias.
- Round-trip determinism (sanity 61/61).
- Defaults deferred to the Defaults System (`chord/defaults.py`) — no monkey-patching.

---

## 8. Recommended follow-ups

1. **Implement `AssemblyMerger`** (or explicitly document assembly inheritance as deferred). This is the largest functional gap. Decide whether assembly `extends` should resolve parent graph/nodes/metadata in Batch H or be deferred to Batch I/J, and record the decision.
2. **Add assembly inheritance tests** once the above is decided.
3. **Add CLI tests** for the H.3.4 flags, `inspect assembly`, and the `inheritance` alias.
4. **Give `inspect assembly` a dedicated collection** instead of reusing the effective-IR dump.
5. **Decide on E.3/O.1** — either build the `MetadataEnvelope` framework in a later batch or formally close it as superseded by `origins` tracking.

---

## 9. HITL-3 Session Log Update

- **Completed:** Batch H DECOR deviation review.
- **Confirmed deviations:** C.1/C.2 (grammar + IR schema changes, user-approved); D.1 pipeline shape (IR-level merge, user-directed); E.3/O.1 `MetadataEnvelope` not built; assembly inheritance carried but not resolved; `inspect assembly` placeholder; missing CLI tests.
- **Confirmed implemented:** scena inheritance end-to-end, origins/merge-report/conflicts/traces, governance inspection + CLI, round-trip determinism (sanity 61/61), defaults via Defaults System.
- **Dependencies:** Batch I (runtime hydration) and Batch J (concurrency) depend on a decision about assembly inheritance resolution. Persona grammar changes remain deferred to Batch K.
