# HITL-3 Batch J.1 — Phase J.1.1: Concurrency Determinism Model (CDM)

**Session:** `HITL-3-BATCH-J.1-CONCURRENCY-DETERMINISM`
**Phase:** J.1.1 — Concurrency Determinism Model
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — CDM PRODUCED, GATE PASS

---

## 1. Purpose

This document is the **Concurrency Determinism Model (CDM)**. It converts the 62 concurrency
invariants (CD-01 … CD-62) extracted in J.1.0 into a coherent, enforceable determinism model
for Chord/Scena. It defines deterministic rules for ordering, timestamps, identity
propagation, envelope propagation, restart/lowering, admissibility, routing, provenance,
mismatch domains, replay, and determinism scoring.

The CDM is the authoritative input to **J.1.2 (Concurrency Determinism Contract, CDC)** and
the runtime engine work in **J.3**.

---

## 2. Guiding Principles

The CDM rests on four non-negotiable principles:

1. **IR-authoritative ordering.** All concurrency ordering derives from the IR (declared
   order + dependency edges), never from wall-clock, OS scheduling, or completion timing.
2. **Logical-clock timestamps.** All audit/determinism-critical timestamps use the
   deterministic logical clock (RA-24). Wall-clock is confined to the single intentional
   `timestamp_started` field (GRE-07), which never feeds determinism-critical hashes.
3. **Deterministic identity.** Identity propagation is a pure function of the IR and the
   logical clock; no cross-scena leakage.
4. **Replay equivalence.** Identical input contracts produce identical provenance, hashes,
   equivalence reports, and replay outcomes under any concurrency.

---

## 3. Deterministic Ordering Specification

### 3.1 Ordering Model

Concurrency ordering is a **total order over IR-declared elements**, derived from two
sources:

- **Declared order** — the order in which actions/stages appear in the source IR.
- **Dependency edges** — wait-list edges (`wait_for`) and stage transitions.

The runtime assigns each element a **deterministic sequence number** at lowering time. This
sequence number is the sole ordering key; completion order is never used.

### 3.2 Parallel Actions (CD-01 … CD-05)

| Rule | Invariant(s) |
|---|---|
| Parallel actions execute with a fixed, IR-declared order; results are collected in declared order, not completion order. | CD-01, CD-04 |
| Each parallel action is isolated; no cross-action state contamination. | CD-02 |
| The action set is fixed at lowering (`parallel_actions`); no dynamic injection. | CD-03 |
| Per-action provenance events are emitted in declared order; no interleaving across actions. | CD-05 |

**Enforcement:** The runtime iterates `parallel_actions` in declared order, dispatching each
action, and collects results into a list indexed by declared position. Provenance events are
buffered per action and flushed in declared order.

### 3.3 Parallel Stages (CD-06 … CD-10)

| Rule | Invariant(s) |
|---|---|
| Parallel stages produce identical provenance bundles for identical scena regardless of interleaving. | CD-06 |
| Stage ordering is stage-declared order, not scheduling order. | CD-07 |
| Parallel choruses must not exceed `max_scena_parallelism`; violation → DENY. | CD-08 |
| Concurrent assemblies must not exceed `max_chorus_concurrency`; violation → DENY. | CD-09 |
| Stage identity is deterministic and non-leaking across stages. | CD-10 |

**Enforcement:** Stage dispatch order is the IR stage order. Ceiling checks (CD-08/CD-09) run
before dispatch and DENY on violation.

### 3.4 Wait Lists (CD-11 … CD-14)

| Rule | Invariant(s) |
|---|---|
| `wait_for` forms a deterministic dependency graph; cycles are rejected at lowering. | CD-11 |
| A stage with `wait_for` does not begin until all listed stages complete (barrier). | CD-12 |
| Wait-list resolution order is deterministic and independent of completion timing. | CD-13 |
| Dependency edges survive lowering and raising (round-trip stable). | CD-14 |

**Enforcement:** The dependency graph is topologically sorted at lowering. A stage's barrier
is satisfied when all `wait_for` predecessors have emitted their completion provenance event.
Cycle detection is a lowering-time validation error.

### 3.5 Aggregate Semantics (CD-15 … CD-17)

| Rule | Invariant(s) |
|---|---|
| Aggregate stages collect results into a deterministic dict keyed by stable identifiers. | CD-15 |
| Aggregate result ordering is declared order, not completion order. | CD-16 |
| Aggregate collection does not introduce cross-stage contamination. | CD-17 |

**Enforcement:** Aggregate keys are stable IR identifiers (stage/action names). Values are
inserted in declared order.

### 3.6 Dependency Graph Ordering (CD-18 … CD-20)

| Rule | Invariant(s) |
|---|---|
| All ordering derives from the IR; never from wall-clock or scheduling. | CD-18 |
| No nondeterministic event ordering is introduced by concurrency. | CD-19 |
| Ordering is reproducible across runs and across Python versions. | CD-20 |

**Enforcement:** The dependency graph is a DAG with a canonical topological order computed
deterministically (stable tie-break by declared sequence number). This order is serialized
into the IR and reproduced identically on every run and Python version.

---

## 4. Deterministic Timestamp Specification

### 4.1 Logical Clock (CD-21, CD-42)

The runtime uses the **deterministic logical clock** introduced in RA-24:

- `_LOGICAL_EPOCH` = `2026-01-01T00:00:00Z`
- `_LOGICAL_STEP` = `1ms`
- `_logical_timestamp(tick)` = `_LOGICAL_EPOCH + tick * _LOGICAL_STEP`
- `_next_audit_timestamp()` advances a per-engine tick counter.

All audit-event timestamps and `evaluated_at` fields use this clock. No `datetime.now()`
appears in determinism-critical paths.

### 4.2 Timestamp Windows (CD-22)

Concurrency timestamp windows are **logical windows** derived from the tick counter, not
wall-clock intervals. A window is `[tick_start, tick_start + window_size)`. Windows are
deterministic and reproducible.

### 4.3 Restart/Lowering Timestamps (CD-23)

Restart and lowering events use the logical clock. `RestartEvent`/`LoweringEvent` timestamps
are `_logical_timestamp(tick)` values, identical across runs.

### 4.4 Wall-Clock Confinement (CD-24, CD-25)

| Rule | Invariant(s) |
|---|---|
| `timestamp_started` remains UTC wall-clock (GRE-07) and is the sole intentional wall-clock field. | CD-24 |
| `timestamp_started` must not feed determinism-critical hashes (execution_id, provenance hashes). | CD-24 |
| `execution_id` derives from deterministic inputs only (`scena_id + effective_ir_hash`). | CD-25 |

**Enforcement:** `execution_id` is computed as a hash over `scena_id + effective_ir_hash`
only. `timestamp_started` is stored as an envelope field for audit display but is excluded
from all hash inputs.

---

## 5. Deterministic Identity Propagation Specification (CD-26 … CD-30)

Identity propagation is a **pure function of the IR and the logical clock**. Four identity
scopes are defined:

| Scope | Determinism Rule |
|---|---|
| **Persona identity** | Derived from persona declaration + logical tick; no cross-scena leakage. |
| **Cluster identity** | Derived from cluster declaration + logical tick; deterministic fan-out. |
| **Assembly identity** | Derived from assembly declaration + logical tick; deterministic nesting. |
| **Chorus identity** | Derived from chorus declaration + logical tick; deterministic assembly set. |

**Enforcement:** Identity chains are built in declared order with logical-clock ticks. No
identity object is shared across scena. Identity continuity is preserved across restart and
lowering (see §7).

---

## 6. Deterministic Envelope Propagation Specification (CD-31 … CD-34)

| Envelope | Determinism Rule | Invariant(s) |
|---|---|---|
| **Governance envelope** | Propagated deterministically; decisions identical under concurrency. | CD-31 |
| **Capability envelope** | Propagated deterministically; capability decisions identical. | CD-32 |
| **Stability envelope** | **Local only** in J.1; distributed propagation deferred to Batch L. | CD-33 (ASPIRATIONAL) |
| **Envelope decisions** | Admissibility, ceilings, provider capability are deterministic under concurrency. | CD-34 |

**Enforcement:** Envelope propagation follows the IR-declared order and logical clock.
Stability envelope enforcement is local (per-engine) in J.1; cluster-wide propagation is
explicitly out of scope (Batch L).

---

## 7. Deterministic Restart/Lowering Specification (CD-35 … CD-38)

| Rule | Invariant(s) |
|---|---|
| Restart event sequences are identical under concurrency. | CD-35 |
| Lowering event sequences are identical under concurrency. | CD-36 |
| Authorization level changes are deterministic under concurrency. | CD-37 |
| Conditional resume (OPTIONAL semantics) is deterministic and re-evaluates ceilings deterministically. | CD-38 |

**Enforcement:** Restart/lowering events are emitted in declared order with logical-clock
timestamps. The conditional resume path (RCE-18) re-evaluates ceilings using the logical
clock and IR state; the resume decision is a pure function of (drift state, admissibility,
ceiling state).

---

## 8. Deterministic Admissibility Specification (CD-39 … CD-42)

| Rule | Invariant(s) |
|---|---|
| Admissibility outcomes are deterministic under concurrency. | CD-39 |
| Ceiling evaluations are deterministic under concurrency. | CD-40 |
| Provider capability decisions are deterministic under concurrency. | CD-41 |
| Admissibility audit timestamps use the logical clock (RA-24). | CD-42 |

**Enforcement:** The admissibility pipeline (7-step) runs with logical-clock timestamps and
IR-derived state. Ceiling evaluation (8 checks) is a pure function of `RuntimeContext` +
`RuntimeCeilings`. Provider capability is a pure function of provider declaration + logical
tick.

---

## 9. Deterministic Routing Specification (CD-43 … CD-44)

| Rule | Invariant(s) |
|---|---|
| Routing decisions are deterministic under concurrency. | CD-43 |
| Routing does not introduce ordering nondeterminism under concurrency. | CD-44 |

**Enforcement:** Routing is a pure function of the IR routing plan and logical clock. No
scheduling or wall-clock input.

---

## 10. Deterministic Provenance Specification (CD-45 … CD-49)

| Rule | Invariant(s) |
|---|---|
| Concurrent provenance capture produces identical canonical hashes. | CD-45 |
| Concurrent provenance capture produces identical event ordering per scena. | CD-46 |
| Concurrent provenance capture produces identical (canonicalized) timestamps. | CD-47 |
| No interleaved events across scena in provenance capture. | CD-48 |
| Provenance bundles are identical for identical scena under concurrency. | CD-49 |

**Enforcement:** Provenance events are buffered per scena and flushed in declared order.
Canonical hashing uses `canonical_json` over the ordered event list. Timestamps are
logical-clock values. Per-scena buffers prevent cross-scena interleaving.

---

## 11. Deterministic Replay Specification (CD-50 … CD-55)

### 11.1 Mismatch Domains (CD-50)

Replay mismatch domains are the six provenance chain domains:

- governance
- provider
- operational
- ownership
- execution_identity
- audit

Each domain is compared deterministically; mismatch classification is a pure function of
chain equality.

### 11.2 Equivalence Reports, Provenance, Outcomes (CD-51 … CD-53)

| Rule | Invariant(s) |
|---|---|
| Replay equivalence reports are identical under concurrency. | CD-51 |
| Replay provenance is identical under concurrency. | CD-52 |
| Replay results are identical under concurrency. | CD-53 |

### 11.3 Replay Determinism (CD-54, CD-55)

| Rule | Invariant(s) |
|---|---|
| Replay is deterministic across concurrency (RC-01). | CD-54 |
| Concurrency determinism is validated in replay goldens (RG-04/RG-05). | CD-55 |

**Enforcement:** Replay compares the six domains in fixed order, computes equivalence from
chain equality + provenance hash equality, and produces a deterministic report. Goldens
assert concurrency determinism per case.

---

## 12. Determinism Scoring Extension (CD-56 … CD-58)

### 12.1 Concurrency Determinism Score

The CDM extends canon-confidence with a **concurrency determinism score** that measures
whether concurrent execution preserved determinism. It is computed as a pure function of the
concurrency run results:

```
concurrency_determinism_score = f(unique_hashes, total_runs)
```

- If all concurrent runs produce identical hashes → score = 1.0.
- If hashes diverge → score degrades proportionally to the number of distinct hashes.

### 12.2 Integration with Canon-Confidence

The concurrency determinism score feeds the **determinism_guarantees** factor (weight 0.20)
of canon-confidence. A concurrency determinism violation adds a degradation
`concurrency_determinism_violation` (negative impact), consistent with the degradation-only
model (CC-12/CC-13 — no boost).

| Rule | Invariant(s) |
|---|---|
| Concurrency determinism scoring extends canon-confidence determinism guarantees. | CD-56 |
| Concurrency determinism score is deterministic for identical input contracts. | CD-57 |
| No wall-clock/network/random in concurrency simulation paths. | CD-58 |

**Enforcement:** The score is computed from the `ConcurrencyEqualityReport` (unique_hashes,
total_runs). It is pure, deterministic, and feeds the existing canon-confidence factor model
without modifying the factor weights.

---

## 13. Concurrency Stress & Harness (CD-59 … CD-62)

| Rule | Invariant(s) |
|---|---|
| Concurrency harness functions are deterministic. | CD-59 |
| Stress tests (200 concurrent executions/replays, 10 repetitions) detect provenance corruption. | CD-60 |
| Concurrency tests are marked `slow` and excluded from fast runs. | CD-61 |
| Concurrency determinism is validated across the multi-Python CI matrix (RG-08). | CD-62 |

---

## 14. Invariant Coverage Matrix

| CDM Section | Invariants Covered |
|---|---|
| §3 Ordering | CD-01…CD-20 |
| §4 Timestamps | CD-21…CD-25, CD-42 |
| §5 Identity | CD-26…CD-30 |
| §6 Envelope | CD-31…CD-34 |
| §7 Restart/Lowering | CD-35…CD-38 |
| §8 Admissibility | CD-39…CD-42 |
| §9 Routing | CD-43…CD-44 |
| §10 Provenance | CD-45…CD-49 |
| §11 Replay | CD-50…CD-55 |
| §12 Scoring | CD-56…CD-58 |
| §13 Harness/Stress | CD-59…CD-62 |

**All 62 invariants (CD-01 … CD-62) are covered.** CD-33 is marked ASPIRATIONAL (deferred to
Batch L) but is still specified as local-only in J.1.

---

## 15. J.1.1 Gate

Phase J.1.1 has produced:

- ✅ **Concurrency Determinism Model (CDM)** — 13 sections covering all 10 dimensions.
- ✅ **Deterministic Ordering Specification** (§3).
- ✅ **Deterministic Timestamp Specification** (§4).
- ✅ **Deterministic Identity Propagation Specification** (§5).
- ✅ **Deterministic Envelope Propagation Specification** (§6).
- ✅ **Deterministic Restart/Lowering Specification** (§7).
- ✅ **Deterministic Admissibility Specification** (§8).
- ✅ **Deterministic Routing Specification** (§9).
- ✅ **Deterministic Provenance Specification** (§10).
- ✅ **Deterministic Replay Specification** (§11).
- ✅ **Determinism Scoring Extension** (§12).
- ✅ **Invariant Coverage Matrix** (§14) — all 62 invariants covered.

**Gate: PASS.** Proceed to **Phase J.1.2 — Concurrency Determinism Contract (CDC)**.

---

## 16. Phase Log Entries

- **2026-09-21** — "Phase J.1.1 — Concurrency Determinism Model opened."
- **2026-09-21** — "Imported 62 concurrency invariants from J.1.0."
- **2026-09-21** — "Scope declared for deterministic concurrency model."
- **2026-09-21** — "GC instructed to produce the Concurrency Determinism Model (CDM)."
- **2026-09-21** — "CDM produced: 13 sections covering all 10 concurrency dimensions + determinism scoring extension; all 62 invariants (CD-01…CD-62) covered."
- **2026-09-21** — "J.1.1 Gate: PASS. Proceed to Phase J.1.2 — Concurrency Determinism Contract (CDC)."
