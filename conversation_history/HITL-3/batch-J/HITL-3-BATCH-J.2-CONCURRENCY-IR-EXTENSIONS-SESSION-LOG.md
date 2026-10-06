# HITL-3 Batch J.2: Concurrency IR Extensions (Preparation) — Session Log

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Date of opening:** 2026-09-21
**Mode:** HITL-3 (Governance + IR/Grammar Design Only)
**Status:** ✅ COMPLETE — J.2.0, J.2.1, J.2.2 ALL COMPLETE. READY FOR BATCH J.3 (IMPLEMENTATION)

---

## 1. Tranche Identity

| Field | Value |
|---|---|
| Tranche | Batch J.2 |
| Title | Concurrency IR Extensions — Preparation |
| Mode | HITL-3 (Governance + IR/Grammar Design Only) |
| Parent Branch | J — Concurrency & Governance |
| Predecessor Tranche | J.1 — Concurrency Determinism (CDM + CDC complete) |

**Purpose:**

- Prepare GC for the IR and grammar extensions required to support the concurrency semantics
  defined in the Concurrency Determinism Contract (CDC).
- Record the required IR changes, grammar changes, and parser regeneration steps **WITHOUT**
  performing them.
- Define the safe-change protocol for grammar mutation.
- Produce the Concurrency IR Extension Preparation Plan (CIEPP).

---

## 2. Required Inputs (from J.1.x)

Imported governance artifacts:

1. **Concurrency Determinism Model (CDM)** — `governance/concurrency/concurrency-determinism-model.md`
2. **Concurrency Determinism Contract (CDC)** — `governance/concurrency/concurrency-determinism-contract.md`

These documents define the concurrency semantics that IR and grammar must support.

---

## 3. Governance Hygiene (Mandatory)

All IR specifications, grammar specifications, and tranche outputs MUST be stored in:

- `<project root>/governance/<theme>/`
- or `<project root>/docs/spec/<theme>/`

Root-level storage is prohibited. **Recorded.**

---

## 4. Scope Declaration — Batch J.2 (Preparation Only)

Batch J.2 **MUST**:

- Identify required IR extensions (fields, node types, metadata).
- Identify required grammar extensions (new keywords, qualifiers).
- Identify required lowering/raising rule changes.
- Identify required determinism metadata additions.
- Identify required replay/drift metadata additions.
- Identify required parser regeneration steps.
- Identify required test suite validations.

Batch J.2 **MUST NOT**:

- Modify the grammar.
- Modify the EBNF.
- Modify `scripts/generate_chord_g4_from_spec.py`.
- Regenerate the parser.
- Modify IRBuilder, lowering, raising, or runtime code.
- Run chord-sanity or chord-test-all automatically.
- Introduce breaking changes.

All implementation occurs in **Batch J.3**.

---

## 5. Grammar Change Protocol (Record Only — No Execution)

The following mandatory protocol for grammar mutation is **recorded but NOT executed** in J.2:

1. Update the EBNF in `spec/chord.ebnf`.
2. Update the grammar generator `scripts/generate_chord_g4_from_spec.py`.
3. Regenerate `Chord.g4` using the generator script.
4. Regenerate the parser using ANTLR4.
5. Run `chord-sanity` to ensure no regressions in: lowering, raising, round-trip, scena
   syntax, invocation semantics.
6. Run `chord-test-all` to ensure: no breaking changes, no semantic regressions, no drift in
   existing tests.
7. Only after all tests pass may grammar changes be committed.

---

## 6. Phase Structure — Batch J.2 (Preparation)

| Phase | Title | Deliverable |
|---|---|---|
| **J.2.0** | IR & Grammar Surface Inventory | IR & Grammar Extension Point Map |
| **J.2.1** | IR & Grammar Extension Design | IR & Grammar Extension Design |
| **J.2.2** | Concurrency IR Extension Preparation Plan (CIEPP) | CIEPP consumed by J.3 |

- **J.2.0:** Inventory existing IR surfaces and grammar surfaces; identify extension points.
- **J.2.1:** Design new IR fields, qualifiers, node types, determinism metadata, and grammar
  keywords.
- **J.2.2:** Produce the formal CIEPP document consumed by J.3 (implementation tranche).

---

## 7. Required Outputs — Batch J.2 (Preparation)

GC must produce:

1. IR & Grammar Surface Inventory (J.2.0)
2. IR & Grammar Extension Design (J.2.1)
3. Concurrency IR Extension Preparation Plan (CIEPP) (J.2.2)
4. Grammar Change Protocol (recorded, not executed)
5. Session Log Updates

All outputs must be stored in `governance/concurrency/`.

---

## 8. Session Log Entries

- **2026-09-21** — "Batch J.2 — Concurrency IR Extensions (Preparation) opened."
- **2026-09-21** — "Imported CDM and CDC."
- **2026-09-21** — "Governance hygiene enforced."
- **2026-09-21** — "Grammar Change Protocol recorded (no execution)."
- **2026-09-21** — "Phase structure declared: J.2.0, J.2.1, J.2.2."
- **2026-09-21** — "GC instructed to begin Phase J.2.0 — IR & Grammar Surface Inventory."
- **2026-09-21** — "J.2.0 COMPLETE: IR & Grammar Surface Inventory produced — IR-EP-01…07, GR-EP-01…04, LR-EP-01…03 extension points mapped. Deliverable: `governance/concurrency/concurrency-ir-grammar-surface-inventory.md`."
- **2026-09-21** — "J.2.0 Gate: PASS. Proceed to Phase J.2.1 — IR & Grammar Extension Design."
- **2026-09-21** — "J.2.1 COMPLETE: IR & Grammar Extension Design Document (IRGEDD) produced — IR field definitions, node types (DependencyEdgeIR, ConcurrencyDeterminismIR), qualifier/keyword designs, lowering/raising semantics, determinism/replay/drift metadata, effective-IR propagation, grammar change plan (record only). Deliverable: `governance/concurrency/concurrency-ir-grammar-extension-design.md`."
- **2026-09-21** — "J.2.1 Gate: PASS. Proceed to Phase J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)."
- **2026-09-21** — "J.2.2 COMPLETE: Concurrency IR Extension Preparation Plan (CIEPP) produced — IR/grammar/parser sequencing, determinism + replay/drift metadata integration, lowering/raising update plan, effective-IR propagation plan, test-validation matrix, J.3 dependency map. Deliverable: `governance/concurrency/concurrency-ir-extension-preparation-plan.md`."
- **2026-09-21** — "Safe-Change Protocols produced: IR mutation, grammar mutation, parser regeneration, determinism metadata, replay/drift metadata, test-validation."
- **2026-09-21** — "J.3 Implementation Dependency Map produced: IR-EP-01…07, GR-EP-01…04, LR-EP-01…03 → J.3 tasks."
- **2026-09-21** — "J.2.2 Gate: PASS. Batch J.2 (Preparation) complete."
- **2026-09-21** — "Batch J.2 (Preparation) CLOSED. All three phases (J.2.0, J.2.1, J.2.2) complete. No implementation performed. Ready to begin Batch J.3 (Concurrency IR Extensions — Implementation)."

---

## 9. Next Action

**Batch J.2 (Preparation) is complete.** The CIEPP is stored at
`governance/concurrency/concurrency-ir-extension-preparation-plan.md`. Proceed to **Batch J.3
(Concurrency IR Extensions — Implementation)**. GC must not begin J.3 until the user provides the
Batch J.3 spec prompt.
