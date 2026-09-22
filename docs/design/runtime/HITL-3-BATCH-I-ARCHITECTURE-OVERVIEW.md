# HITL-3 Batch I: Architectural Overview — Runtime Hydration & Execution Envelope Integration

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Date:** 2026-09-18
**Status:** 🟢 ESTABLISHED — FOUNDATION FOR PHASE I.1
**Audience:** Tech Lead, implementation team, architecture reviewers

---

## 1. Purpose of Batch I (High-Level)

Batch I is the **bridge** between three series of the HITL-3 mega-tranche:

- **H-series** — compiler, IR, inheritance, determinism (complete).
- **J-series** — concurrency, multi-persona execution, runtime scheduling (future).
- **K-series** — persona grammar unification (future).

Batch I is the first batch in which scenas become **executable**. It transforms:

```text
ScenaEffectiveIR → RuntimeScena → ExecutionEnvelope
```

The H-series produced fully merged, inheritance-aware IR. Batch I hydrates that IR into
runtime-executable structures and envelopes, and prepares clean seams for the J-series
(concurrency) and K-series (persona grammar).

---

## 2. Runtime Hydration Architecture

The hydration pipeline is:

```text
ScenaEffectiveIR
    ↓
RuntimeHydrationLayer
    ↓
RuntimeScena
    ↓
EnvelopeHydrationLayer
    ↓
ExecutionEnvelope
```

### 2.1 RuntimeHydrationLayer

The `RuntimeHydrationLayer` transforms a fully merged, inheritance-aware
`ScenaEffectiveIR` into a `RuntimeScena`. It performs the following resolutions:

- **Providers** → runtime provider instances.
- **Persona bindings** → runtime persona contexts.
- **Safety blocks** → runtime safety guards.
- **Resources** → runtime resource handles.
- **Transitions** → runtime control flow.
- **Preserves** `origins`, `conflicts`, and `inheritance_traces` forward into the runtime
  structure so governance and diagnostics can trace every element back to its source.

### 2.2 RuntimeScena

`RuntimeScena` is the **fully hydrated, runtime-ready representation of a scena**. It
contains:

- Runtime provider objects.
- Persona contexts.
- Safety guards.
- Resource handles.
- The transition graph (runtime control flow).
- Preserved provenance (`origins`, `conflicts`, `inheritance_traces`).

It is the first structure in the pipeline that is directly executable by the runtime.

### 2.3 EnvelopeHydrationLayer

The `EnvelopeHydrationLayer` wraps a `RuntimeScena` into an `ExecutionEnvelope`. It adds:

- **Determinism metadata** — stable ordering, fingerprints, replay identity.
- **Lineage metadata** — provenance and inheritance lineage.
- **Governance metadata** — policy context, posture, continuity context.
- **Runtime IDs and execution context** — run identity, execution context.

### 2.4 ExecutionEnvelope

`ExecutionEnvelope` is the **final structure consumed by Chorais runtime tools**:

- `chorais exec-scena`
- `chorais debug`
- `chorais trace`
- `chorais profile`
- `chorais governance`

It is the canonical, deterministic, governance-aware surface that the runtime layer
operates on.

---

## 3. Runtime Validation Architecture

Runtime validation runs **after** hydration and is distinct from compile-time validation.

### Runtime Validation Passes

- **Provider availability validation** — every referenced provider resolves to an
  available runtime provider instance.
- **Persona availability validation** — every persona binding resolves to an available
  runtime persona context.
- **Safety guard compatibility validation** — safety blocks are compatible with the
  resolved runtime posture.
- **Resource availability validation** — every referenced resource resolves to an
  available runtime resource handle.
- **Transition reachability validation** — every transition target is reachable within
  the runtime control-flow graph.
- **Runtime determinism validation** — hydration and envelope construction are
  deterministic and idempotent.
- **Hydration error model** — a typed runtime error model for hydration failures.

### How Runtime Validation Differs from Compile-Time Validation

- **Compile-time validation** operates on the IR and grammar: structure, types, schema,
  inheritance conflicts. It is static and language-level.
- **Runtime validation** operates on the hydrated runtime structures: availability of
  concrete providers/personas/safety/resources, reachability of the runtime transition
  graph, and determinism of the hydration itself. It is dynamic and environment-level.

---

## 4. Runtime Diagnostics Architecture

Runtime diagnostics produce structured, deterministic outputs:

- **Hydration logs** — steps of the hydration pipeline.
- **Provider resolution logs** — how each provider resolved.
- **Persona resolution logs** — how each persona binding resolved.
- **Safety guard logs** — how each safety block resolved.
- **Resource resolution logs** — how each resource resolved.
- **Transition resolution logs** — how each transition resolved into control flow.
- **Hydration trace events** — ordered trace of the hydration process.

These feed into:

- **`chorais debug`** — hydration steps and resolution detail.
- **`chorais trace`** — hydration trace events and envelope lineage.
- **`chorais governance`** — governance metadata from the envelope.

---

## 5. CLI Integration Architecture (Runtime Layer)

Batch I integrates hydration into the runtime CLI (`chorais`).

### 5.1 `chorais exec-scena`

- Hydrates the scena into a `RuntimeScena`.
- Produces an `ExecutionEnvelope`.
- Prints the envelope or executes the scena.

### 5.2 `chorais debug`

- Shows hydration steps.
- Shows provider/persona/safety/resource resolution.
- Shows the transition graph.

### 5.3 `chorais trace`

- Shows hydration trace events.
- Shows envelope lineage.

### 5.4 `chorais governance`

- Shows governance metadata from the envelope.

---

## 6. Determinism Architecture

Batch I preserves determinism end-to-end:

- **Deterministic hydration order** — hydration steps run in a stable, ordered sequence.
- **Deterministic provider resolution** — providers resolve in a stable order.
- **Deterministic persona resolution** — persona bindings resolve in a stable order.
- **Deterministic safety/resource resolution** — safety and resource resolution is stable.
- **Deterministic envelope construction** — envelopes are built from canonical, ordered
  payloads.
- **Deterministic JSON/YAML output** — output is canonical (sorted keys, stable
  serialization).

This preserves the H-series round-trip determinism (61/61 sanity) at runtime.

---

## 7. Assembly Inheritance (Deviation Handling)

### Recorded Batch H Deviation

- Assembly inheritance is **declared** in grammar and IR.
- Assembly inheritance is **preserved** through raising.
- **No `AssemblyMerger` exists.**
- Assembly inheritance is **not merged** (unresolved).

### How Batch I Handles This

- Batch I will **NOT resolve assembly inheritance**.
- Batch I will **hydrate assemblies as-is**.
- Assembly inheritance resolution is **deferred to Batch J or K**.
- Batch I records this constraint in its architecture and does not assume assembly
  inheritance is resolved.

---

## 8. MetadataEnvelope (Deferred)

### Recorded

- DECOR proposed a `MetadataEnvelope` framework.
- Implementation used a lightweight `origins` dict instead.
- Batch I will **continue using `origins`** for provenance.
- `MetadataEnvelope` remains a **future opportunity**.

---

## 9. Inputs & Outputs of Batch I

### Inputs

- `ScenaEffectiveIR`
- `EffectiveAssemblyIR`
- `GovernanceEnvelope`
- Provider registry
- Persona registry
- Safety registry
- Resource registry

### Outputs

- `RuntimeScena`
- `ExecutionEnvelope`
- Hydration logs
- Validation logs
- Diagnostics
- CLI output

---

## 10. Batch I Constraints

- Do not modify H-series semantics.
- Do not introduce concurrency (Batch J).
- Do not introduce persona grammar changes (Batch K).
- Do not resolve assembly inheritance.
- Preserve determinism.
- Preserve inheritance semantics at runtime.

---

## 11. Batch I Success Criteria

- `RuntimeScena` type complete.
- `ExecutionEnvelope` type complete.
- Hydration pipeline complete.
- Runtime validation complete.
- Runtime diagnostics complete.
- `chorais` CLI integration complete.
- Documentation complete.

---

## 12. Finalize Architectural Overview

This overview establishes the conceptual, structural, and runtime foundations for the
entire Batch I tranche. It is the reference for Phase I.1 (Runtime Hydration Layer) and
all subsequent Batch I phases.

**Reference:** Recorded in the Batch I session log
(`HITL-3-BATCH-I-SESSION-LOG.md`).

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Phase I.1 — Runtime Hydration Layer (implementation begins in a subsequent prompt).*
