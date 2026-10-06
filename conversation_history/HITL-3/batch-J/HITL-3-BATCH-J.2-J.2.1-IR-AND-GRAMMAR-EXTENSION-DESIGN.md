# HITL-3 Batch J.2 — Phase J.2.1: IR & Grammar Extension Design

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Phase:** J.2.1 — IR & Grammar Extension Design (Preparation Only)
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — IRGEDD PRODUCED, GATE PASS

---

## 1. Phase Identity

| Field | Value |
|---|---|
| Phase | J.2.1 |
| Title | IR & Grammar Extension Design (Preparation Only) |
| Parent Tranche | Batch J.2 — Concurrency IR Extensions |
| Mode | HITL-3 (Governance + IR/Grammar Design Only) |

**Purpose:**

- Design the IR extensions and grammar extensions required to support the concurrency
  semantics defined in the Concurrency Determinism Contract (CDC).
- Produce the IR & Grammar Extension Design Document (IRGEDD).
- Record all required IR fields, node types, qualifiers, determinism metadata, replay
  metadata, drift metadata, and grammar keywords.
- **DO NOT implement any changes yet.**

---

## 2. Required Inputs

Imported:

1. **IR & Grammar Surface Inventory (J.2.0)** — `governance/concurrency/concurrency-ir-grammar-surface-inventory.md`
2. **Concurrency Determinism Contract (CDC)** — `governance/concurrency/concurrency-determinism-contract.md`

These documents define the extension points and determinism rules that IR and grammar must
support.

---

## 3. Governance Hygiene (Mandatory)

All IR and grammar design artifacts MUST be stored in `<project root>/governance/concurrency/`.
Root-level storage is prohibited. **Recorded.**

---

## 4. Scope Declaration — J.2.1 (Design Only)

Phase J.2.1 **MUST**:

- Design new IR fields (no implementation).
- Design new IR node types (no implementation).
- Design new concurrency qualifiers (no grammar mutation).
- Design new concurrency keywords (no grammar mutation).
- Design lowering/raising semantics (no code changes).
- Design determinism metadata (no code changes).
- Design replay/drift metadata (no code changes).
- Design effective-IR propagation rules (no code changes).
- Produce the IR & Grammar Extension Design Document (IRGEDD).

Phase J.2.1 **MUST NOT**:

- Modify `spec/chord.ebnf`.
- Modify `scripts/generate_chord_g4_from_spec.py`.
- Modify `Chord.g4`.
- Regenerate the parser.
- Modify IRBuilder, lowering, raising, or runtime code.
- Run chord-sanity or chord-test-all.
- Introduce breaking changes.

All implementation occurs in **Batch J.3**.

---

## 5. Required Outputs — J.2.1 (Design Only)

GC must produce:

1. **IR & Grammar Extension Design Document (IRGEDD)** — IR field definitions, IR node type
   definitions, concurrency qualifier definitions, concurrency keyword definitions,
   lowering/raising semantics, determinism metadata, replay/drift metadata, effective-IR
   propagation rules, grammar extension plan (no mutation).
2. **Grammar Change Plan** — new keywords, new qualifiers, required EBNF changes, required
   generator changes, required parser regeneration steps, required test suite validations
   (record only — no execution).
3. **IR Extension Point Mapping** — IR-EP-01 … IR-EP-07 mapped to designed fields.
4. **Phase Log Updates.**

---

## 6. Phase Log Entries

- **2026-09-21** — "Phase J.2.1 — IR & Grammar Extension Design opened."
- **2026-09-21** — "Imported IR & Grammar Surface Inventory (J.2.0)."
- **2026-09-21** — "Imported CDC."
- **2026-09-21** — "Governance hygiene enforced."
- **2026-09-21** — "GC instructed to produce the IR & Grammar Extension Design Document (IRGEDD)."
- **2026-09-21** — "IRGEDD produced: IR field definitions, node types (DependencyEdgeIR, ConcurrencyDeterminismIR), qualifier/keyword designs, lowering/raising semantics, determinism/replay/drift metadata, effective-IR propagation, grammar change plan (record only)."
- **2026-09-21** — "IR Extension Point Mapping produced: IR-EP-01…07 mapped to designed fields."
- **2026-09-21** — "J.2.1 Gate: PASS. Proceed to Phase J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)."

---

## 7. Next Action

**Phase J.2.1 is complete.** The IRGEDD is stored at
`governance/concurrency/concurrency-ir-grammar-extension-design.md`. Proceed to **Phase
J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)**.
