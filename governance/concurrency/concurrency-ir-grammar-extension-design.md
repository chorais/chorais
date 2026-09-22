# HITL-3 Batch J.2 — Phase J.2.1: IR & Grammar Extension Design Document (IRGEDD)

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Phase:** J.2.1 — IR & Grammar Extension Design (Preparation Only)
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — IRGEDD PRODUCED, GATE PASS

---

## 1. Purpose

This document is the **IR & Grammar Extension Design Document (IRGEDD)**. It designs the IR
extensions and grammar extensions required to support the concurrency semantics defined in
the Concurrency Determinism Contract (CDC). It records all required IR fields, node types,
qualifiers, determinism metadata, replay metadata, drift metadata, and grammar keywords.

**This is a design-only document. No implementation occurs in J.2.** All implementation is
deferred to **Batch J.3**.

---

## 2. Governance Hygiene

This deliverable is stored in `governance/concurrency/` per the mandatory governance-hygiene
rule. Root-level storage is prohibited.

---

## 3. IR Field Definitions

### 3.1 Deterministic Sequence Numbers

The CDC requires IR-authoritative ordering (ORD-1, ORD-20). Each concurrency-relevant IR
element carries a deterministic sequence number assigned at lowering.

**`StageIR` additions:**

```python
@dataclass(slots=True)
class StageIR:
    # ... existing fields ...
    # J.2 determinism metadata (design only):
    seq: int = 0                    # Deterministic stage sequence number (ORD-1)
    canonical_order: int = 0        # Canonical topological order index (ORD-20)
    logical_tick: int = 0           # Logical-clock tick at stage dispatch (TS-1)
```

**`InvocationIR` additions:**

```python
@dataclass(slots=True)
class InvocationIR:
    # ... existing fields ...
    seq: int = 0                    # Deterministic action sequence number (ORD-3, ORD-4)
    logical_tick: int = 0           # Logical-clock tick at action dispatch (TS-1)
```

### 3.2 Dependency-Graph Canonical Order (IR-EP-03)

The canonical topological order of the stage dependency graph is serialized into the IR so it
is reproduced identically on every run and Python version (ORD-20, ORD-21).

**`ScenaIR` addition:**

```python
@dataclass(slots=True)
class ScenaIR:
    # ... existing fields ...
    stage_order: list[str] = field(default_factory=list)  # Canonical stage order (ORD-20)
```

### 3.3 Concurrency Determinism Metadata (IR-EP-05)

The CDC requires concurrency determinism scoring (SC-1…SC-7). The IR carries the metadata
needed to compute the score.

**`ScenaIR` / `ChorusIR` addition:**

```python
concurrency_determinism: dict[str, ValueIR] = field(default_factory=dict)
# Keys: "expected_runs", "expected_unique_hashes", "determinism_score"
```

### 3.4 Replay/Drift Metadata (IR-EP-06)

The CDC requires replay mismatch domains (RPL-1…RPL-8) and drift detection. The IR carries
replay/drift metadata.

**`StageIR` / `ScenaIR` addition:**

```python
replay_metadata: dict[str, ValueIR] = field(default_factory=dict)
# Keys: "mismatch_domains", "equivalence_expected", "provenance_hash_expected"
```

---

## 4. IR Node Type Definitions

### 4.1 `DependencyEdgeIR` (new node type)

The current `wait_for: list[str]` is a list of stage names. To support deterministic barrier
semantics (ORD-13…ORD-16) and canonical ordering, a typed dependency edge is designed:

```python
@dataclass(slots=True)
class DependencyEdgeIR:
    """Typed dependency edge for wait-list barriers."""
    target_stage: str          # Stage name to wait for
    seq: int = 0               # Deterministic edge sequence number
    barrier: bool = True        # Barrier semantics (ORD-14)
    source_order: int = 0
```

**`StageIR` addition:**

```python
dependency_edges: list[DependencyEdgeIR] = field(default_factory=list)
```

> **Backward compatibility:** `wait_for: list[str]` is retained as a derived convenience view
> over `dependency_edges` to avoid breaking existing consumers.

### 4.2 `ConcurrencyDeterminismIR` (new node type)

Carries the concurrency determinism scoring contract (SC-1…SC-7):

```python
@dataclass(slots=True)
class ConcurrencyDeterminismIR:
    """Concurrency determinism scoring metadata."""
    expected_runs: int = 0
    expected_unique_hashes: int = 1
    determinism_score: float = 1.0
    violations: list[str] = field(default_factory=list)  # e.g. "concurrency_determinism_violation"
```

---

## 5. Concurrency Qualifier & Keyword Definitions

### 5.1 Existing Qualifiers (retained)

The G.3/G.5 qualifiers already exist and are retained unchanged:

- `> parallel [timeout Ns MODE]`
- `> wait A, B, C`
- `> aggregate`
- `with <persona> { ... }`

### 5.2 New Concurrency Strategy Qualifiers (design only — no mutation)

The CDC §1 states J.2 extends with new concurrency strategies. The following qualifiers are
**designed** for J.3 implementation (NOT added to the grammar in J.2):

| Qualifier | Purpose | CDC clause |
|---|---|---|
| `> parallel strategy <name>` | Select a deterministic concurrency strategy | ORD-1…ORD-21 |
| `> barrier <stage>` | Explicit barrier edge | ORD-14 |
| `> deterministic` | Assert stage is determinism-critical | SC-1…SC-7 |

> **Note:** These are design proposals. Whether they become grammar keywords is decided in
> J.3 after the Grammar Change Protocol is executed.

---

## 6. Lowering/Raising Semantics (Design Only)

### 6.1 Lowering (`builder.py`)

- Assign `seq` to each stage and invocation in declared order.
- Compute `canonical_order` via deterministic topological sort of the dependency graph.
- Assign `logical_tick` from the logical clock at dispatch.
- Populate `dependency_edges` from `wait_for`.
- Populate `concurrency_determinism` and `replay_metadata`.

### 6.2 Raising (`raising.py`)

- Reconstruct `> parallel`, `> wait`, `> aggregate`, and with-blocks from IR fields.
- Preserve `seq`, `canonical_order`, `logical_tick` for round-trip stability (ORD-16).
- Do not emit determinism metadata as source syntax (it is IR-internal).

### 6.3 Effective-IR Propagation (`effective_builder.py`)

- Propagate `seq`, `canonical_order`, `logical_tick`, `dependency_edges`,
  `concurrency_determinism`, and `replay_metadata` through `ScenaEffectiveIR` /
  `ChorusEffectiveIR` after inheritance resolution (ENV, ID).

---

## 7. Determinism Metadata Summary

| Metadata | Carrier | CDC clause |
|---|---|---|
| `seq` | `StageIR`, `InvocationIR`, `DependencyEdgeIR` | ORD-1, ORD-3, ORD-4 |
| `canonical_order` | `StageIR` | ORD-20, ORD-21 |
| `logical_tick` | `StageIR`, `InvocationIR` | TS-1…TS-6 |
| `stage_order` | `ScenaIR` | ORD-20 |
| `dependency_edges` | `StageIR` | ORD-13…ORD-16 |
| `concurrency_determinism` | `ScenaIR`, `ChorusIR` | SC-1…SC-7 |
| `replay_metadata` | `StageIR`, `ScenaIR` | RPL-1…RPL-8 |

---

## 8. Replay/Drift Metadata Summary

| Metadata | Carrier | Purpose |
|---|---|---|
| `mismatch_domains` | `replay_metadata` | Six provenance chain domains (RPL-1) |
| `equivalence_expected` | `replay_metadata` | Expected equivalence (RPL-3) |
| `provenance_hash_expected` | `replay_metadata` | Expected provenance hash (RPL-4) |
| `violations` | `ConcurrencyDeterminismIR` | Drift detection (SC-5) |

---

## 9. Grammar Change Plan (Record Only — No Execution)

### 9.1 New Keywords (design)

- `strategy` (concurrency strategy selector)
- `barrier` (explicit barrier edge)
- `deterministic` (determinism-critical assertion)

### 9.2 New Qualifiers (design)

- `> parallel strategy <name>`
- `> barrier <stage>`
- `> deterministic`

### 9.3 Required EBNF Changes

- Add `ScenaStrategyQualifier`, `ScenaBarrierQualifier`, `ScenaDeterministicQualifier` rules
  to `spec/chord.ebnf` (in J.3).

### 9.4 Required Generator Changes

- Update `scripts/generate_chord_g4_from_spec.py` to emit the new rules.

### 9.5 Required Parser Regeneration Steps

1. Regenerate `Chord.g4` via the generator.
2. Regenerate the parser via ANTLR4.

### 9.6 Required Test Suite Validations

- `chord-sanity` (lowering, raising, round-trip, scena syntax, invocation semantics).
- `chord-test-all` (no breaking changes, no semantic regressions, no drift).
- Round-trip tests for new fields (TS-01).
- Concurrency determinism tests (TS-02).
- Replay golden tests (TS-03).
- Multi-Python CI matrix (TS-04).

---

## 10. IR Extension Point Mapping

| Extension Point | Designed Field / Node |
|---|---|
| IR-EP-01 | `StageIR.seq` |
| IR-EP-02 | `InvocationIR.seq` |
| IR-EP-03 | `StageIR.canonical_order`, `ScenaIR.stage_order` |
| IR-EP-04 | `StageIR.logical_tick`, `InvocationIR.logical_tick` |
| IR-EP-05 | `ScenaIR.concurrency_determinism`, `ConcurrencyDeterminismIR` |
| IR-EP-06 | `StageIR.replay_metadata`, `ScenaIR.replay_metadata` |
| IR-EP-07 | Effective-IR propagation rules (§6.3) |

---

## 11A. Governance Clarification (2026-09-22) — Explicit Stage & Invocation Typing Model

Authoritative clarification from the user, ingested into the J.3 implementation scope. This
supersedes any inference-based stage-typing assumptions in earlier design sections and MUST be
implemented in J.3.

### 11A.1 Stage type MUST NOT be inferred from stage names

- Stage names are arbitrary identifiers; Chord MUST NOT infer stage kind from the name or any
  naming pattern.
- Stage kind MUST be determined exclusively by explicit typing anchors:
  - Stage-level: `stage Name : tool/persona/cluster/memory/custom`
  - Block-level: `as tool/persona/cluster/memory/custom { ... }`
  - Invocation-level: `tool WriteFile(...)`, `persona Ask(...)`, etc.
- If no typing anchor is present, the syntax is invalid. Inference from invocation names is
  forbidden.

### 11A.2 Explicit Invocation Typing Model (Canonical)

Three equivalent forms (A: invocation-level, B: block-level, C: stage-level) MUST be treated as
semantically equivalent. Shortcut syntax is permitted ONLY when a typing anchor exists.

Deterministic lowering rules:

1. Explicit invocation prefix → use it.
2. Else inside an `as tool` block → use block type.
3. Else stage has `: tool` → use stage type.
4. Else → error (no inference allowed).

### 11A.3 Implicit Invocation Syntax (CapitalCase) MUST remain supported

- CapitalCase invocation names (`WriteFile(...)`, `Summarize(...)`, etc.) remain supported
  ONLY when a typing anchor exists (stage-level or block-level).
- Implicit invocation syntax MUST NOT trigger type inference.

### 11A.4 Naming Conventions (DSL vs Provider Canonical IDs)

- DSL invocation names MUST use CapitalCase.
- Provider/plugin canonical IDs MAY use any case (snake_case recommended).
- Lowering maps DSL invocation names → provider canonical IDs deterministically.
- Raising preserves DSL CapitalCase names exactly.

### 11A.5 Tool Stages ARE valid transition sources

- Stage kind `"tool"` MUST be allowed in transitions.
- The validator MUST include `"tool"` in allowed transition kinds.
- The scena example tests using tool stages are correct and MUST pass.
- This resolves the pre-existing mismatch between scena semantics and the validator.

### 11A.6 Grammar Changes Required in J.3

Grammar MUST support `stage Name : tool/persona/cluster/memory/custom`, `as tool { ... }`,
CapitalCase invocation identifiers, and explicit concurrency qualifiers (parallel, strategy,
barrier, deterministic). Grammar MUST NOT include any syntax requiring inference of stage type
from invocation names.

### 11A.7 Forward Constraint for ECOS (Do NOT implement now)

- Tool invocation syntax MUST remain explicit and stable.
- Provider canonical IDs MUST remain separate from DSL invocation names.
- Tool edges MUST remain exposed in IR for determinism and replay.
- Naming conventions MUST remain consistent across DSL, IR, and provider ecosystem.
- Grammar MUST remain compatible with future provider registry and capability model.

### 11A.8 Summary Directive

Proceed with explicit stage typing, explicit invocation typing, block-level typing, CapitalCase
DSL invocation names, deterministic lowering rules, updated validator allowing `"tool"`
transitions, no inference from names, and grammar aligned with future ECOS constraints.

---

## 11B. Governance Clarification (2026-09-22) — Q1–Q4 Authoritative Resolution

Authoritative resolution of the GC's four blocking questions. Replaces all prior ambiguity.

### 11B.1 Empty stages (Q1)

- "No anchor → invalid" applies ONLY to stages that contain invocations.
- An empty stage (no invocations) is valid and treated as `stage_type = "custom"`.
- Allows terminal stages (`Complete {}`), parser/IR/lowering tests, and scena examples.
- Explicit anchors recommended but not required: `stage Complete : custom {}`.

### 11B.2 Transition kind-equality (Q2)

- The `from_kind == to_kind` requirement is too strict and conflicts with scena semantics.
- A transition is legal if BOTH `from_kind` and `to_kind` are in the allowed set
  `{"persona", "cluster", "custom", "memory", "tool"}`. Equality is NOT required.
- Stages relate by execution order and concurrency, not by type sameness.

### 11B.3 Invocation naming conventions (Q3)

- DSL invocation names MUST use CapitalCase: `WriteFile(...)`, `JsonValidate(...)`, `TextSplit(...)`.
- Provider canonical IDs MAY use any case (snake_case recommended): `"file_read"`, `"json_validate"`.
- Lowering MUST map DSL → provider canonical ID deterministically:
  `WriteFile → "write_file"`, `JsonValidate → "json_validate"`, `TextSplit → "text_split"`.
- Scena examples MUST be updated to CapitalCase invocation names.
- **CapitalCase DSL Invocation Naming Rule:** when no `uses` clause sets a name, the DSL
  invocation name MUST be derived programmatically from the provider canonical ID:
  split on underscores → capitalise each segment → concatenate.
  `file_read → FileRead`, `json_validate → JsonValidate`, `text_split → TextSplit`.
- Short-name collisions MUST be resolved via explicit `uses` bindings. Core tools have
  reserved short names and cannot be overridden implicitly.

### 11B.4 IR carrier for explicit stage type (Q4)

- `StageIR` MUST carry an explicit `stage_type`/`kind` field.
- Populate `stage_type` at lowering using explicit typing anchors (stage-level, block-level,
  invocation-level).
- Propagation: `stage_type` MUST be preserved through `_copy_scena_stages`;
  `from_effective_ir` MUST use `stage_type`; `_stage_kind` MUST use `stage_type` (never infer
  from names).

### 11B.5 Explicit typing model (reaffirmed)

Three equivalent anchors: A. invocation-level `tool WriteFile(...)`; B. block-level
`as tool { ... }`; C. stage-level `stage WriteOutput : tool { ... }`. Lowering order:
explicit prefix → block type → stage type → error. Implicit CapitalCase names allowed ONLY
when an anchor exists.

### 11B.6 Tool stages ARE valid transition sources

- `"tool"` MUST be added to allowed transition kinds.
- Scena example tests using tool stages MUST pass.
- Tool stages MUST be treated as first-class operational units.

### 11B.7 Short-name binding & collision avoidance (forward constraint)

- Canonical IDs may be long (e.g., `"com.vendor.plugin.read_file"`).
- DSL short names MUST be CapitalCase (e.g., `ReadFile`).
- Short names MUST be bound explicitly via a future `uses` clause:
  `uses { tool ReadFileA from "com.vendor.plugin.read_file" ... }`.
- Core tools (intrinsic) have reserved canonical IDs and short names.
- Plugin tools MUST NOT silently override core tools. Explicit aliasing required for
  same-named tools.
- Forward constraint for ECOS but MUST be respected now in J.3.

### 11B.8 Summary directive

Implement J.3 with: explicit stage typing, explicit invocation typing, block-level typing,
CapitalCase DSL invocation names, deterministic lowering rules, relaxed transition-kind
validation (membership, not equality), `StageIR.stage_type` populated from anchors, no
inference from names anywhere in the pipeline, and forward constraints for short-name binding
and canonical IDs.

---

## 11C. Governance Clarification (2026-09-22) — Stage Typing Rule (Refinement of 11B.1)

Authoritative refinement of §11B.1 (Q1 empty stages). Supersedes the "no anchor → invalid" rule
for stages with invocations. Binding stage/invocation typing rule for J.3.

### 11C.1 Stage Typing Rule

- If a stage has no explicit type qualifier (`stage Name : tool/persona/cluster/memory/custom`),
  it MUST be assigned `stage_type = "custom"`.
- Applies to ALL stages — empty or with invocations. `stage_type` is determined ONLY by a
  stage-level anchor; if absent, always `"custom"`.

### 11C.2 Invocation Typing Rule

- Inside a stage with `stage_type = "custom"`, every invocation MUST have an explicit invocation
  type anchor: invocation-level prefix (`tool X(...)`, `persona X(...)`, etc.) OR block-level
  typing (`as tool { ... }`).
- Implicit invocation syntax (CapitalCase) is allowed ONLY inside typed blocks or typed stages.
- No inference from invocation names is permitted.

### 11C.3 Validation Rule

- If a stage is untyped (`stage_type = "custom"`) and contains an invocation without an explicit
  invocation type anchor, validation MUST fail.

### 11C.4 Examples

Valid:

    stage A { tool WriteFile(...) }
    stage B { as tool { WriteFile(...) } }

Invalid:

    stage D { WriteFile(...) }   # no stage type, no invocation type

### 11C.5 Effect on Lowering Order (refines 11A.2)

Invocation-kind resolution order:

1. explicit prefix → use it
2. block type (`as tool { ... }`) → use it
3. stage type — ONLY if the stage has an explicit stage-level anchor (`: tool`) → use it
4. else → error (no inference)

Because an untyped stage defaults to `stage_type = "custom"`, an invocation inside it with no
prefix and no block MUST error rather than inherit `"custom"`.

Recorded in full in the J.3 session log (§4C) and the CIEPP (§8A.2).

---

## 12. J.2.1 Gate

Phase J.2.1 has produced:

- ✅ **IR & Grammar Extension Design Document (IRGEDD)** — IR field definitions, node type
  definitions, qualifier/keyword definitions, lowering/raising semantics, determinism
  metadata, replay/drift metadata, effective-IR propagation rules.
- ✅ **Grammar Change Plan** (§9) — new keywords, qualifiers, EBNF/generator/parser changes,
  test validations (record only).
- ✅ **IR Extension Point Mapping** (§10) — IR-EP-01…07 mapped to designed fields.

**Gate: PASS.** Proceed to **Phase J.2.2 — Concurrency IR Extension Preparation Plan (CIEPP)**.
