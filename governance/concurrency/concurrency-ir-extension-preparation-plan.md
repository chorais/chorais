# HITL-3 Batch J.2 — Phase J.2.2: Concurrency IR Extension Preparation Plan (CIEPP)

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Phase:** J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — CIEPP PRODUCED, GATE PASS

---

## 1. Purpose

This document is the **Concurrency IR Extension Preparation Plan (CIEPP)**. It consolidates
all IR and grammar extension designs from J.2.1 into the authoritative preparation plan for
**Batch J.3** implementation. It defines safe-change protocols, sequencing rules, the
test-validation matrix, and the J.3 dependency map.

**This is a preparation-only document. No implementation occurs in J.2.** All implementation
is deferred to **Batch J.3**.

---

## 2. Governance Hygiene

This deliverable is stored in `governance/concurrency/` per the mandatory governance-hygiene
rule. Root-level storage is prohibited.

---

## 3. Consolidated Extension Points

### 3.1 IR Extension Points (IR-EP-01…07)

| EP | Design (from IRGEDD) | CDC clause |
|---|---|---|
| IR-EP-01 | `StageIR.seq` | ORD-1 |
| IR-EP-02 | `InvocationIR.seq` | ORD-3, ORD-4 |
| IR-EP-03 | `StageIR.canonical_order`, `ScenaIR.stage_order` | ORD-20, ORD-21 |
| IR-EP-04 | `StageIR.logical_tick`, `InvocationIR.logical_tick` | TS-1…TS-6 |
| IR-EP-05 | `ScenaIR.concurrency_determinism`, `ConcurrencyDeterminismIR` | SC-1…SC-7 |
| IR-EP-06 | `StageIR.replay_metadata`, `ScenaIR.replay_metadata` | RPL-1…RPL-8 |
| IR-EP-07 | Effective-IR propagation rules | ENV, ID |

### 3.2 Grammar Extension Points (GR-EP-01…04)

| EP | Design (from IRGEDD) | Purpose |
|---|---|---|
| GR-EP-01 | New concurrency strategy qualifiers | J.2 concurrency strategies |
| GR-EP-02 | Timeout clause extension | Timeout semantics (G.5) |
| GR-EP-03 | Wait-list grammar | Wait-list dependencies (ORD-13…16) |
| GR-EP-04 | Aggregate grammar | Aggregate semantics (ORD-17…19) |

### 3.3 Lowering/Raising Extension Points (LR-EP-01…03)

| EP | Design (from IRGEDD) | Purpose |
|---|---|---|
| LR-EP-01 | Lowering of new IR fields | Populate determinism metadata |
| LR-EP-02 | Raising of new IR fields | Round-trip stability (ORD-16) |
| LR-EP-03 | Effective-IR propagation | Propagate concurrency fields |

---

## 4. Sequencing Rules for J.3 Implementation

J.3 MUST implement in the following order to preserve backward compatibility and avoid
breaking changes:

1. **IR type extensions** (IR-EP-01…06) — add fields with safe defaults (backward
   compatible).
2. **New IR node types** — `DependencyEdgeIR`, `ConcurrencyDeterminismIR`.
3. **Lowering updates** (LR-EP-01) — populate new fields.
4. **Raising updates** (LR-EP-02) — preserve new fields for round-trip.
5. **Effective-IR propagation** (LR-EP-03, IR-EP-07).
6. **Grammar extensions** (GR-EP-01…04) — via the Grammar Change Protocol.
7. **Parser regeneration** — via the Parser Regeneration Protocol.
8. **Determinism metadata integration** — wire new fields into runtime.
9. **Replay/drift metadata integration** — wire into replay/drift surfaces.
10. **Test-suite validation** — run the full validation matrix.

---

## 5. Safe-Change Protocols

### 5.1 IR Mutation Protocol

- Add new fields with safe defaults (`False`, `0`, `[]`, `None`) to preserve backward
  compatibility.
- Do not remove or rename existing fields.
- Keep `wait_for: list[str]` as a derived view over `dependency_edges`.
- Run round-trip tests after each IR change.

### 5.2 Grammar Mutation Protocol

1. Update `spec/chord.ebnf`.
2. Update `scripts/generate_chord_g4_from_spec.py`.
3. Regenerate `Chord.g4` via the generator.
4. Regenerate the parser via ANTLR4.
5. Run `chord-sanity`.
6. Run `chord-test-all`.
7. Commit only after all tests pass.

### 5.3 Parser Regeneration Protocol

- Regenerate `Chord.g4` and the parser only after EBNF + generator are updated.
- Verify no parse errors on existing G.3 syntax.
- Verify round-trip stability.

### 5.4 Determinism Metadata Protocol

- Wire `seq`, `canonical_order`, `logical_tick` into lowering and runtime.
- Ensure logical-clock timestamps (RA-24) are used; no wall-clock in determinism-critical
  paths.
- Validate determinism scoring (SC-1…SC-7).

### 5.5 Replay/Drift Metadata Protocol

- Wire `replay_metadata` and `ConcurrencyDeterminismIR.violations` into replay/drift
  surfaces.
- Validate mismatch domains (RPL-1…RPL-8).

### 5.6 Test-Validation Protocol

- Run the full test-validation matrix (§6) before committing.
- No breaking changes, no semantic regressions, no drift.

---

## 6. Test-Validation Matrix

| # | Validation | Required Before | Purpose |
|---|---|---|---|
| TS-01 | Round-trip tests (IR → Chord → IR) | Each IR change | New fields survive raising/lowering (ORD-16) |
| TS-02 | Concurrency determinism tests | Metadata integration | CD-01…CD-62 under concurrency |
| TS-03 | Replay golden tests | Replay metadata | Replay determinism (RPL-6, RPL-7) |
| TS-04 | Multi-Python CI matrix | All changes | Cross-version determinism (HAR-4) |
| TS-05 | Grammar regression tests | Grammar changes | No breaking changes |
| TS-06 | `chord-sanity` | Grammar changes | Lowering/raising/round-trip/scena/invocation |
| TS-07 | `chord-test-all` | All changes | No breaking changes, no drift |

---

## 7. J.3 Implementation Dependency Map

### 7.1 IR-EP-01…07 → J.3 Tasks

| EP | J.3 Task | Depends On |
|---|---|---|
| IR-EP-01 | Add `StageIR.seq` | — |
| IR-EP-02 | Add `InvocationIR.seq` | — |
| IR-EP-03 | Add `StageIR.canonical_order`, `ScenaIR.stage_order` | IR-EP-01 |
| IR-EP-04 | Add `logical_tick` fields | IR-EP-01, IR-EP-02 |
| IR-EP-05 | Add `ConcurrencyDeterminismIR` + `concurrency_determinism` | IR-EP-03 |
| IR-EP-06 | Add `replay_metadata` | IR-EP-03 |
| IR-EP-07 | Effective-IR propagation | IR-EP-01…06 |

### 7.2 GR-EP-01…04 → J.3 Tasks

| EP | J.3 Task | Depends On |
|---|---|---|
| GR-EP-01 | Add strategy qualifiers | Grammar Change Protocol |
| GR-EP-02 | Extend timeout clause | GR-EP-01 |
| GR-EP-03 | Wait-list grammar | GR-EP-01 |
| GR-EP-04 | Aggregate grammar | GR-EP-01 |

### 7.3 LR-EP-01…03 → J.3 Tasks

| EP | J.3 Task | Depends On |
|---|---|---|
| LR-EP-01 | Lowering updates | IR-EP-01…06 |
| LR-EP-02 | Raising updates | IR-EP-01…06 |
| LR-EP-03 | Effective-IR propagation | IR-EP-07 |

---

## 8. J.3 Sequencing Summary

```
IR types (IR-EP-01..06)
  → new node types (DependencyEdgeIR, ConcurrencyDeterminismIR)
  → lowering (LR-EP-01)
  → raising (LR-EP-02)
  → effective-IR (LR-EP-03, IR-EP-07)
  → grammar (GR-EP-01..04) via Grammar Change Protocol
  → parser regeneration via Parser Regeneration Protocol
  → determinism metadata integration
  → replay/drift metadata integration
  → test-validation matrix (TS-01..07)
```

---

## 8A. Governance Clarification (2026-09-22) — Explicit Stage & Invocation Typing Model

Authoritative clarification from the user, ingested into the J.3 implementation scope. This
adds a stage/invocation typing dimension to the J.3 sequencing and MUST be implemented in J.3.

- **Stage type MUST NOT be inferred from stage names.** Stage kind is determined exclusively by
  explicit typing anchors: stage-level `stage Name : tool/persona/cluster/memory/custom`,
  block-level `as tool { ... }`, or invocation-level `tool WriteFile(...)`. No inference from
  names; no anchor → invalid.
- **Explicit Invocation Typing Model (canonical):** invocation-level, block-level, and
  stage-level typing are semantically equivalent. Deterministic lowering order: explicit
  prefix → block type → stage type → error.
- **Implicit CapitalCase invocation syntax** (`WriteFile(...)`) remains supported ONLY when a
  typing anchor exists; it MUST NOT trigger type inference.
- **Naming:** DSL invocation names MUST be CapitalCase; provider canonical IDs MAY be any case
  (snake_case recommended). Lowering maps DSL → provider IDs deterministically; raising
  preserves DSL CapitalCase exactly.
- **Tool stages ARE valid transition sources.** The validator MUST include `"tool"` in allowed
  transition kinds. Scena example tests using tool stages are correct and MUST pass.
- **Grammar** MUST support stage-level typing, block-level typing, CapitalCase invocation
  identifiers, and explicit concurrency qualifiers. No inference-based syntax.
- **Forward ECOS constraints** (tool syntax explicit/stable, provider IDs separate from DSL
  names, tool edges exposed in IR, consistent naming, grammar compatible with future provider
  registry) are embedded but NOT implemented now.

This clarification is recorded in full in the J.3 session log (§4A) and the IRGEDD (§11A).

### 8A.1 Q1–Q4 Authoritative Resolution (2026-09-22)

- **Q1 Empty stages:** "no anchor → invalid" applies ONLY to stages with invocations. An empty
  stage is valid and treated as `stage_type = "custom"` (terminal stages, tests, examples).
- **Q2 Transition kind-equality:** relaxed to membership, not equality. A transition is legal
  if BOTH `from_kind` and `to_kind` are in `{"persona", "cluster", "custom", "memory", "tool"}`.
  Allows `tool → custom`, `persona → custom`, `tool → persona`, etc.
- **Q3 Invocation naming:** DSL invocation names MUST be CapitalCase; provider canonical IDs
  MAY be any case (snake_case recommended). Lowering maps DSL → provider canonical ID
  deterministically (`WriteFile → "write_file"`). Scena examples MUST be updated to CapitalCase.
  CapitalCase DSL Invocation Naming Rule: derive DSL name from provider canonical ID by
  splitting on underscores, capitalising each segment, concatenating
  (`file_read → FileRead`). Short-name collisions resolved via explicit `uses` bindings.
- **Q4 IR carrier:** `StageIR` MUST carry an explicit `stage_type`/`kind` field, populated at
  lowering from explicit anchors, preserved through `_copy_scena_stages`, used by
  `from_effective_ir` and `_stage_kind` (never inferred from names).
- **Forward constraint (short-name binding):** canonical IDs may be long; DSL short names
  CapitalCase; short names bound via future `uses` clause; core tools reserved; plugin tools
  MUST NOT silently override core tools.

Recorded in full in the J.3 session log (§4B) and the IRGEDD (§11B).

### 8A.2 Stage Typing Rule (Refinement of 8A.1 Q1) — 2026-09-22

Authoritative refinement of the Q1 empty-stage rule. Supersedes the "no anchor → invalid" rule
for stages with invocations. Binding stage/invocation typing rule for J.3.

- **Stage Typing Rule:** a stage with no explicit type qualifier
  (`stage Name : tool/persona/cluster/memory/custom`) MUST be assigned `stage_type = "custom"`.
  Applies to ALL stages — empty or with invocations. `stage_type` is determined ONLY by a
  stage-level anchor; if absent, always `"custom"`.
- **Invocation Typing Rule:** inside a `custom` stage, every invocation MUST have an explicit
  invocation type anchor — invocation-level prefix (`tool X(...)`, `persona X(...)`) OR
  block-level typing (`as tool { ... }`). Implicit CapitalCase is allowed ONLY inside typed
  blocks or typed stages. No inference from invocation names.
- **Validation Rule:** if a stage is untyped (`stage_type = "custom"`) and contains an
  invocation without an explicit invocation type anchor, validation MUST fail.
- **Examples:** valid `stage A { tool WriteFile(...) }`, `stage B { as tool { WriteFile(...) } }`;
  invalid `stage D { WriteFile(...) }`.
- **Lowering order (refines 8A):** explicit prefix → block type → stage type (ONLY if explicit
  stage-level anchor) → error. An untyped stage defaults to `custom`, so an invocation with no
  prefix and no block MUST error rather than inherit `"custom"`.

Recorded in full in the J.3 session log (§4C) and the IRGEDD (§11C).

---

## 9. J.2.2 Gate

Phase J.2.2 has produced:

- ✅ **Concurrency IR Extension Preparation Plan (CIEPP)** — IR/grammar/parser sequencing,
  determinism + replay/drift metadata integration, lowering/raising update plan, effective-IR
  propagation plan, test-validation matrix, J.3 dependency map.
- ✅ **Safe-Change Protocols** (§5) — IR mutation, grammar mutation, parser regeneration,
  determinism metadata, replay/drift metadata, test-validation.
- ✅ **J.3 Implementation Dependency Map** (§7) — IR-EP-01…07, GR-EP-01…04, LR-EP-01…03 → J.3
  tasks.

**Gate: PASS.** Batch J.2 (Preparation) is complete. Proceed to **Batch J.3 (Concurrency IR
Extensions — Implementation)**.
