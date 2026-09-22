# HITL-3 Batch J.2 — Phase J.2.0: IR & Grammar Surface Inventory

**Session:** `HITL-3-BATCH-J.2-CONCURRENCY-IR-EXTENSIONS`
**Phase:** J.2.0 — IR & Grammar Surface Inventory
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — IR & GRAMMAR EXTENSION POINT MAP PRODUCED

---

## 1. Purpose

Phase J.2.0 inventories the existing IR surfaces and grammar surfaces relevant to concurrency,
and identifies the **extension points** required to support the Concurrency Determinism
Contract (CDC). This is a **preparation-only** phase: no grammar, EBNF, generator, parser,
IRBuilder, lowering, raising, or runtime code is modified.

---

## 2. Governance Hygiene

This deliverable is stored in `governance/concurrency/` per the mandatory governance-hygiene
rule. Root-level storage is prohibited.

---

## 3. IR Surface Inventory

### 3.1 Concurrency-Relevant IR Node Types (`chord/ir/types.py`)

| IR Type | Concurrency Relevance | Current Fields |
|---|---|---|
| `StageIR` | Primary concurrency carrier | `parallel_mode`, `parallel_actions`, `wait_for`, `aggregate_mode`, `with_blocks`, `timeout_ms`, `timeout_mode`, `source_order` |
| `InvocationIR` | Parallel action unit | `kind`, `target`, `arguments`, `source_order` |
| `TransitionIR` | Stage ordering edges | `kind`, `target_stage`, `predicate`, `source_order`, `origin` |
| `WithBlockIR` | Aggregate with-block scoping | `target`, `invocations`, `source_order` |
| `ChorusIR` | Chorus concurrency container | `assemblies`, `routing`, `identity`, `governance`, `compatibility` |
| `ScenaIR` | Scena parallelism container | (see §3.2) |
| `ChorusEffectiveIR` | Effective chorus (post-inheritance) | assemblies, routing, identity, governance |
| `ScenaEffectiveIR` | Effective scena | stages, entry, governance |

### 3.2 `StageIR` Current Concurrency Fields (G.3/G.4/G.5)

```python
@dataclass(slots=True)
class StageIR:
    id: str
    name: str
    invocations: list[InvocationIR] = field(default_factory=list)
    transitions: list[TransitionIR] = field(default_factory=list)
    governance: StageGovernanceIR | None = None
    source_order: int = 0
    # G.2 raising metadata
    implicit_next: bool = False
    original_transitions_count: int = 0
    implicit_when_true: bool = False
    implicit_error_fallback: bool = False
    implicit_self_loop: bool = False
    # G.3 parallel/wait/aggregate
    parallel_mode: bool = False
    parallel_actions: list[InvocationIR] = field(default_factory=list)
    wait_for: list[str] = field(default_factory=list)
    aggregate_mode: bool = False
    # G.4 with-blocks
    with_blocks: list[WithBlockIR] = field(default_factory=list)
    origin: str | None = None
    # G.5 timeout/freeze/continue/partial
    timeout_ms: int | None = None
    timeout_mode: str | None = None
```

### 3.3 Lowering Surface (`chord/ir/builder.py`)

| Method | Role | Concurrency Relevance |
|---|---|---|
| `_build_scena_stages` | Builds deterministic stage graph | Calls the three G.3 extractors |
| `_extract_parallel_qualifier` | Extracts `> parallel` + timeout | Returns `(parallel_mode, parallel_actions, timeout_ms, timeout_mode)` |
| `_extract_wait_qualifier` | Extracts `> wait A, B, C` | Returns `wait_for` list |
| `_extract_aggregate_qualifier` | Extracts `> aggregate` | Returns `aggregate_mode` bool |
| `_build_stage_invocations` | Builds invocation IR | Used for parallel actions |

### 3.4 Raising Surface (`chord/ir/raising.py`)

| Function | Role | Concurrency Relevance |
|---|---|---|
| `raise_scena_to_chord` | Reconstructs scena from IR | Iterates sorted stages |
| `_raise_stage_to_chord` | Reconstructs a single stage | Rebuilds `> parallel [timeout Ns MODE]`, `> wait`, `> aggregate`, with-blocks |

### 3.5 Effective IR Surface (`chord/ir/effective_builder.py`)

Builds `ChorusEffectiveIR` / `ScenaEffectiveIR` after inheritance resolution. Concurrency
fields must propagate through effective-IR construction.

---

## 4. Grammar Surface Inventory

### 4.1 EBNF (`spec/chord.ebnf`)

The following concurrency-relevant rules already exist:

| Rule | Definition | Status |
|---|---|---|
| `ScenaStageQualifier` | `ScenaParallelQualifier \| ScenaWaitQualifier \| ScenaAggregateQualifier` | Present |
| `ScenaParallelQualifier` | `">" _ "parallel" _ (TimeoutClause)?` | Present |
| `TimeoutClause` | `"timeout" _ Integer "s" _ TimeoutMode` | Present |
| `TimeoutMode` | `"continue" \| "partial" \| "freeze"` | Present |
| `ScenaWaitQualifier` | `">" _ "wait" _ Identifier { _ "," _ Identifier }` | Present |
| `ScenaAggregateQualifier` | `">" _ "aggregate"` | Present |
| `ScenaWithBlock` | `"with" _ (Identifier \| "all") _ ScenaWithBody` | Present |

### 4.2 Grammar Generator (`scripts/generate_chord_g4_from_spec.py`)

Converts `spec/chord.ebnf` → `chord/grammar/Chord.g4`. Any EBNF change requires regenerating
`Chord.g4` and the ANTLR parser.

### 4.3 Generated Grammar (`chord/grammar/Chord.g4`)

Generated from EBNF via the generator script. Contains the ANTLR4 grammar consumed by the
parser.

---

## 5. IR & Grammar Extension Point Map

The following extension points are identified for J.2.1 design (NOT implemented in J.2):

### 5.1 IR Extension Points

| # | Extension Point | Location | Purpose (CDC clause) |
|---|---|---|---|
| IR-EP-01 | Deterministic sequence number on `StageIR` | `StageIR` | IR-authoritative ordering (ORD-1, ORD-20) |
| IR-EP-02 | Deterministic sequence number on `InvocationIR` | `InvocationIR` | Parallel action ordering (ORD-3, ORD-4) |
| IR-EP-03 | Dependency-graph canonical order metadata | `StageIR` / `ScenaIR` | Canonical topological order (ORD-20, ORD-21) |
| IR-EP-04 | Logical-clock tick metadata | `StageIR` / `InvocationIR` | Deterministic timestamps (TS-1…TS-6) |
| IR-EP-05 | Concurrency determinism metadata | `ScenaIR` / `ChorusIR` | Determinism scoring (SC-1…SC-7) |
| IR-EP-06 | Replay/drift metadata additions | `StageIR` / `ScenaIR` | Replay mismatch domains (RPL-1…RPL-8) |
| IR-EP-07 | Effective-IR concurrency propagation | `ScenaEffectiveIR` / `ChorusEffectiveIR` | Envelope/identity propagation (ENV, ID) |

### 5.2 Grammar Extension Points

| # | Extension Point | Location | Purpose |
|---|---|---|---|
| GR-EP-01 | New concurrency qualifiers/keywords | `spec/chord.ebnf` | J.2 concurrency strategies (deferred to J.2) |
| GR-EP-02 | Timeout clause extension | `ScenaParallelQualifier` / `TimeoutClause` | Timeout semantics (G.5) |
| GR-EP-03 | Wait-list grammar | `ScenaWaitQualifier` | Wait-list dependencies (ORD-13…ORD-16) |
| GR-EP-04 | Aggregate grammar | `ScenaAggregateQualifier` | Aggregate semantics (ORD-17…ORD-19) |

### 5.3 Lowering/Raising Extension Points

| # | Extension Point | Location | Purpose |
|---|---|---|---|
| LR-EP-01 | Lowering of new IR fields | `builder.py` | Populate new determinism metadata |
| LR-EP-02 | Raising of new IR fields | `raising.py` | Round-trip stability (ORD-16) |
| LR-EP-03 | Effective-IR propagation | `effective_builder.py` | Propagate concurrency fields |

---

## 6. Parser Regeneration Steps (Recorded — Not Executed)

Required steps for any grammar change (per Grammar Change Protocol §5 of the session log):

1. Update `spec/chord.ebnf`.
2. Update `scripts/generate_chord_g4_from_spec.py`.
3. Regenerate `Chord.g4` via the generator.
4. Regenerate the parser via ANTLR4.
5. Run `chord-sanity` (lowering, raising, round-trip, scena syntax, invocation semantics).
6. Run `chord-test-all` (no breaking changes, no semantic regressions, no drift).
7. Commit only after all tests pass.

---

## 7. Test Suite Validation Points

| # | Validation | Purpose |
|---|---|---|
| TS-01 | Round-trip tests (IR → Chord → IR) | Ensure new fields survive raising/lowering (ORD-16) |
| TS-02 | Concurrency determinism tests | Validate CD-01…CD-62 under concurrency |
| TS-03 | Replay golden tests | Validate replay determinism (RPL-6, RPL-7) |
| TS-04 | Multi-Python CI matrix | Validate cross-version determinism (HAR-4) |
| TS-05 | Grammar regression tests | Ensure no breaking changes (Grammar Change Protocol) |

---

## 8. J.2.0 Gate

Phase J.2.0 has produced:

- ✅ **IR Surface Inventory** (§3) — concurrency-relevant IR types, StageIR fields, lowering,
  raising, effective-IR surfaces.
- ✅ **Grammar Surface Inventory** (§4) — EBNF rules, generator, generated grammar.
- ✅ **IR & Grammar Extension Point Map** (§5) — IR-EP-01…07, GR-EP-01…04, LR-EP-01…03.
- ✅ **Parser Regeneration Steps** (§6) — recorded, not executed.
- ✅ **Test Suite Validation Points** (§7).

**Gate: PASS.** Proceed to **Phase J.2.1 — IR & Grammar Extension Design**.
