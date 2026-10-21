# HITL-3 Batch J.2 — Phase J.2.2: Concurrency IR Extension Preparation Plan (CIEPP)

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Phase:** J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — CIEPP PRODUCED, GATE PASS

---

## 1. Phase Identity

| Field | Value |
|---|---|
| Phase | J.2.2 |
| Title | Concurrency IR Extension Preparation Plan (CIEPP) |
| Parent Tranche | Batch J.2 — Concurrency IR Extensions |
| Mode | HITL-3 (Governance + Implementation Preparation Only) |

**Purpose:**

- Consolidate all IR and grammar extension designs from J.2.1.
- Produce the authoritative preparation plan for J.3 implementation.
- Define the safe-change protocol for IR mutation, grammar mutation, parser regeneration,
  lowering/raising updates, effective-IR propagation, determinism metadata integration,
  replay/drift metadata integration, and test-suite validation.
- Ensure GC is fully prepared for J.3 without performing any implementation.

---

## 2. Required Inputs

Imported:

1. **IR & Grammar Surface Inventory (J.2.0)** — `governance/concurrency/concurrency-ir-grammar-surface-inventory.md`
2. **IR & Grammar Extension Design Document (IRGEDD) (J.2.1)** — `governance/concurrency/concurrency-ir-grammar-extension-design.md`
3. **Concurrency Determinism Contract (CDC)** — `governance/concurrency/concurrency-determinism-contract.md`

These documents define the extension points, designed fields, designed qualifiers, and
determinism rules that J.3 must implement.

---

## 3. Governance Hygiene (Mandatory)

All preparation plans MUST be stored in `<project root>/governance/concurrency/`. Root-level
storage is prohibited. **Recorded.**

---

## 4. Scope Declaration — J.2.2 (Preparation Only)

Phase J.2.2 **MUST**:

- Produce the **Concurrency IR Extension Preparation Plan (CIEPP)**.
- Consolidate all IR extension points (IR-EP-01…IR-EP-07).
- Consolidate all grammar extension points (GR-EP-01…GR-EP-04).
- Consolidate all lowering/raising extension points (LR-EP-01…LR-EP-03).
- Define the safe-change protocol for IR mutation.
- Define the safe-change protocol for grammar mutation.
- Define the safe-change protocol for parser regeneration.
- Define the safe-change protocol for determinism metadata integration.
- Define the safe-change protocol for replay/drift metadata integration.
- Define the sequencing rules for J.3 implementation.
- Define the test-validation matrix required before committing changes.
- Produce the dependency map linking J.3 tasks to J.2 designs.

Phase J.2.2 **MUST NOT**:

- Modify IRBuilder, lowering, raising, or runtime code.
- Modify `spec/chord.ebnf`.
- Modify `scripts/generate_chord_g4_from_spec.py`.
- Modify `Chord.g4`.
- Regenerate the parser.
- Run chord-sanity or chord-test-all.
- Introduce breaking changes.

All implementation occurs in **Batch J.3**.

---

## 5. Required Outputs — J.2.2 (Preparation Only)

GC must produce:

1. **Concurrency IR Extension Preparation Plan (CIEPP)** — IR extension sequencing, grammar
   extension sequencing, parser regeneration sequencing, determinism metadata integration
   plan, replay/drift metadata integration plan, lowering/raising update plan, effective-IR
   propagation plan, test-validation matrix, dependency map for J.3.
2. **Safe-Change Protocols** — IR mutation, grammar mutation, parser regeneration,
   determinism metadata, replay/drift metadata, test-validation.
3. **J.3 Implementation Dependency Map** — IR-EP-01…07 → J.3 tasks, GR-EP-01…04 → J.3 tasks,
   LR-EP-01…03 → J.3 tasks.
4. **Phase Log Updates.**

---

## 6. Phase Log Entries

- **2026-09-21** — "Phase J.2.2 — Concurrency IR Extension Preparation Plan opened."
- **2026-09-21** — "Imported IRGEDD and IR/Grammar Surface Inventory."
- **2026-09-21** — "Governance hygiene enforced."
- **2026-09-21** — "GC instructed to produce the CIEPP."
- **2026-09-21** — "CIEPP produced: IR/grammar/parser sequencing, determinism + replay/drift metadata integration, lowering/raising update plan, effective-IR propagation plan, test-validation matrix, J.3 dependency map."
- **2026-09-21** — "Safe-Change Protocols produced: IR mutation, grammar mutation, parser regeneration, determinism metadata, replay/drift metadata, test-validation."
- **2026-09-21** — "J.3 Implementation Dependency Map produced: IR-EP-01…07, GR-EP-01…04, LR-EP-01…03 → J.3 tasks."
- **2026-09-21** — "J.2.2 Gate: PASS. Batch J.2 (Preparation) complete. Proceed to Batch J.3 (Implementation)."

---

## 7. Next Action

**Batch J.2 (Preparation) is complete.** The CIEPP is stored at
`governance/concurrency/concurrency-ir-extension-preparation-plan.md`. Proceed to **Batch J.3
(Concurrency IR Extensions — Implementation)**.
