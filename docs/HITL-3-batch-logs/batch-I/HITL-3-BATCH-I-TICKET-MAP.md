# HITL-3 Batch I: Ticket Map — Runtime Hydration & Execution Envelope Integration

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Date:** 2026-09-18
**Status:** 🟢 ESTABLISHED — READY FOR PHASE I.1

---

## Overview

Batch I hydrates fully merged, inheritance-aware scenas and assemblies into
runtime-executable structures and envelopes. It bridges the H-series (compiler, IR,
inheritance) with the J-series (concurrency, multi-persona execution).

**Common inputs (all tickets):** `ScenaEffectiveIR` (inheritance-aware, carrying
`extends`, `origins`, `merge_report`, `conflicts`, `inheritance_traces`).

**Common outputs:** `RuntimeScena`, `ExecutionEnvelope`.

**Common dependencies:** Batch H (H.3.x complete), existing scena pipeline
(`chorais/scena/*`), existing runtime (`chorais/runtime/*`), governance runtime
continuity contract.

**Deviation impacts (apply to all tickets):**
- Assembly inheritance unresolved → defer; do not assume resolved.
- `MetadataEnvelope` deferred → use `origins` for provenance; do not assume it exists.

---

## Ticket I.1 — Runtime Hydration Layer

- **ID:** I.1
- **Title:** Runtime Hydration Layer
- **Scope:**
  - Define the `RuntimeScena` type.
  - Hydrate `ScenaEffectiveIR` → `RuntimeScena`.
  - Resolve providers, persona, safety, resources, transitions.
- **Inputs:** `ScenaEffectiveIR` (merged, inheritance-aware).
- **Outputs:** `RuntimeScena` (runtime-executable scena structure).
- **Dependencies:** Batch H (H.3.x), existing `chorais/scena/*` and `chorais/runtime/*`.
- **Deviation impacts:**
  - Assembly inheritance unresolved → hydrate scenas only; do not resolve assembly inheritance.
  - `MetadataEnvelope` deferred → carry `origins` forward as provenance.

---

## Ticket I.2 — Execution Envelope Integration

- **ID:** I.2
- **Title:** Execution Envelope Integration
- **Scope:**
  - Define the `ExecutionEnvelope` type.
  - Hydrate `RuntimeScena` → `ExecutionEnvelope`.
  - Attach determinism, lineage, and governance metadata.
- **Inputs:** `RuntimeScena` (from I.1).
- **Outputs:** `ExecutionEnvelope` (runtime-executable envelope).
- **Dependencies:** I.1, Batch H, existing `chorais/scena/execution_envelope.py`,
  `docs/envelopes/taxonomy.md`, `docs/runtime/envelopes.md`.
- **Deviation impacts:**
  - `MetadataEnvelope` deferred → attach provenance via `origins`/lineage, not a
    `MetadataEnvelope` system.
  - Assembly inheritance unresolved → envelope lineage reflects scena inheritance only.

---

## Ticket I.3 — Runtime Validation

- **ID:** I.3
- **Title:** Runtime Validation
- **Scope:**
  - Add runtime validation passes.
  - Define the runtime error model.
  - Integrate runtime determinism checks.
- **Inputs:** `RuntimeScena`, `ExecutionEnvelope` (from I.1/I.2).
- **Outputs:** Runtime validation passes, runtime error model, determinism checks.
- **Dependencies:** I.1, I.2, `chorais/runtime/errors.py`, `chorais/runtime/diagnostics.py`,
  `chorais/runtime/determinism_contract.py`, governance runtime continuity contract.
- **Deviation impacts:**
  - Assembly inheritance unresolved → validation must not assume assembly inheritance is resolved.
  - `MetadataEnvelope` deferred → determinism checks operate on `origins`-based provenance.

---

## Ticket I.4 — Runtime Diagnostics

- **ID:** I.4
- **Title:** Runtime Diagnostics
- **Scope:**
  - Add hydration logs.
  - Add provider/persona/safety/resource resolution logs.
  - Add transition/hydration trace logs.
- **Inputs:** `RuntimeScena`, `ExecutionEnvelope`, validation results (from I.1–I.3).
- **Outputs:** Hydration logs, resolution logs, transition/hydration trace logs.
- **Dependencies:** I.1, I.2, I.3, `chorais/runtime/diagnostics.py`.
- **Deviation impacts:**
  - `MetadataEnvelope` deferred → diagnostics reference `origins`/inheritance traces.
  - Assembly inheritance unresolved → no assembly inheritance diagnostics in Batch I.

---

## Ticket I.5 — Runtime CLI Integration (`chorais`)

- **ID:** I.5
- **Title:** Runtime CLI Integration (`chorais`)
- **Scope:**
  - Integrate hydration into `chorais exec-scena`.
  - Integrate hydration views into `chorais debug`, `chorais trace`, `chorais governance`.
- **Inputs:** `RuntimeScena`, `ExecutionEnvelope`, validation, diagnostics (from I.1–I.4).
- **Outputs:** `chorais` CLI hydration integration and views.
- **Dependencies:** I.1–I.4, `chorais/cli/main.py`, `chorais/cli/exec_scena.py`,
  `chorais/cli/debug_cli.py`, `chorais/cli/governance_commands.py`.
- **Deviation impacts:**
  - CLI tests missing (H.3.4) → deferred; Batch I adds runtime hydration CLI coverage.
  - `inspect assembly` placeholder → deferred; not part of Batch I CLI scope.

---

## Ticket I.6 — Documentation & Examples

- **ID:** I.6
- **Title:** Documentation & Examples
- **Scope:**
  - Runtime hydration docs.
  - Execution envelope docs.
  - CLI usage docs.
  - Example scenas and envelopes.
- **Inputs:** All Batch I artifacts (I.1–I.5).
- **Outputs:** Documentation and runnable examples.
- **Dependencies:** I.1–I.5, `docs/runtime/*`, `docs/envelopes/*`, `examples/*`.
- **Deviation impacts:**
  - Assembly inheritance unresolved → docs note assembly inheritance is deferred.
  - `MetadataEnvelope` deferred → docs describe `origins`-based provenance.

---

## Execution Order

Batch I executes sequentially:

```
I.1 → I.2 → I.3 → I.4 → I.5 → I.6
```

Each ticket depends on the prior one. No concurrency (reserved for Batch J).

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Phase I.1 — Runtime Hydration Layer (implementation begins in a subsequent prompt).*
