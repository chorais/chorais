# HITL-3 Batch J.1 — Phase J.1.0: Concurrency Invariant Extraction

**Session:** `HITL-3-BATCH-J.1-CONCURRENCY-DETERMINISM`
**Phase:** J.1.0 — Concurrency Invariant Extraction
**Date:** 2026-09-21
**Status:** ✅ COMPLETE — CONCURRENCY INVARIANT TABLE PRODUCED

---

## 1. Purpose

Phase J.1.0 extracts **all concurrency invariants** from the existing DSL semantics (Batch G.3)
and the implemented runtime governance surfaces, and catalogs them into a single
**Concurrency Invariant Table**. This table is the input to J.1.1 (Concurrency Determinism
Model) and J.1.2 (Concurrency Determinism Contract).

The invariants are drawn from:

- **G.3 semantics** — parallel actions, parallel stages, wait lists, aggregate semantics
  (`conversation_history/HITL/BATCH-G/HITL-3-BATCH-G.3-SESSION-LOG.md`, `chord/ir/types.py`).
- **Runtime Ceilings** — chorus concurrency and scena parallelism ceilings
  (`docs/spec/runtime/runtime-ceilings.md`, RCE-10/RCE-11).
- **Concurrency Determinism** — the six concurrency determinism dimensions
  (`docs/spec/runtime/concurrency-determinism.md`, X.5.9.10).
- **Canon Confidence** — determinism scoring extension
  (`docs/spec/runtime/canon-confidence.md`, X.5.9.1/X.5.9.11).
- **Replay Contract** — replay determinism and mismatch domains
  (`docs/spec/runtime/replay-contract.md`).
- **Runtime Admissibility** — logical clock determinism (RA-24).
- **Governance Runtime Envelope** — `execution_id` determinism (GRE-01), `timestamp_started`
  (GRE-07).

---

## 2. Source Semantics (G.3 Constructs)

The four G.3 concurrency constructs, as lowered into `StageIR`:

| Chord Syntax | IR Fields | Semantics |
|---|---|---|
| `stage X > parallel { ... }` | `parallel_mode=True`, `parallel_actions=[...]` | Parallel invocations within a stage |
| `stage X > parallel` | `parallel_mode=True`, `parallel_actions=[]` | Stage is parallel (no local actions) |
| `stage X > wait A, B, C` | `wait_for=["A","B","C"]` + dependency edges | Stage depends on listed stages |
| `stage X > aggregate` | `aggregate_mode=True` | Collect results into dict |

**Constraint:** No new IR node types — all data fits in `StageIR` fields. No reconstruction of
concurrency groups, sync barriers, fan-out/fan-in, or join semantics (deferred to J.2).

---

## 3. Concurrency Invariant Table

Invariant IDs use the **CD** prefix (Concurrency Determinism). Each invariant records its
source, classification (MANDATORY / OPTIONAL / ASPIRATIONAL), and determinism domain.

### 3.1 Parallel Actions (within-stage)

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-01 | Parallel actions within a stage must execute with deterministic, reproducible ordering semantics independent of OS thread scheduling. | G.3 / X.5.9.10 | MANDATORY |
| CD-02 | Parallel actions must not introduce cross-action state contamination; each action's inputs/outputs are isolated. | X.5.9.10 §3.1 | MANDATORY |
| CD-03 | The set of parallel actions is fixed at lowering time (`parallel_actions`); no dynamic action injection. | G.3 / types.py | MANDATORY |
| CD-04 | Parallel action results must be collected in a deterministic order (stage-declared order), not completion order. | G.3 / aggregate | MANDATORY |
| CD-05 | Parallel actions must not emit interleaved provenance events across actions; per-action event ordering is preserved. | X.5.9.10 §3.2 | MANDATORY |

### 3.2 Parallel Stages

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-06 | Parallel stages must produce identical provenance bundles for identical scena regardless of execution interleaving. | X.5.9.10 §3.1 | MANDATORY |
| CD-07 | Parallel stage ordering must be deterministic (stage-declared order), not scheduling order. | G.3 | MANDATORY |
| CD-08 | Parallel choruses must not exceed `max_scena_parallelism`; violation → DENY. | RCE-11 / runtime-ceilings §5.6 | MANDATORY |
| CD-09 | Concurrent assemblies within a chorus must not exceed `max_chorus_concurrency`; violation → DENY. | RCE-10 / runtime-ceilings §5.5 | MANDATORY |
| CD-10 | Parallel stage identity (persona/cluster/assembly/chorus) must be deterministic and non-leaking across stages. | X.5.9.10 §3.3 | MANDATORY |

### 3.3 Wait Lists

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-11 | Wait-list dependencies (`wait_for`) form a deterministic dependency graph; no cycles permitted. | G.3 | MANDATORY |
| CD-12 | A stage with `wait_for` must not begin until all listed stages have completed (barrier semantics). | G.3 | MANDATORY |
| CD-13 | Wait-list resolution order must be deterministic and independent of completion timing. | G.3 | MANDATORY |
| CD-14 | Wait-list dependency edges must be preserved through lowering and raising (round-trip stable). | G.3 / types.py | MANDATORY |

### 3.4 Aggregate Semantics

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-15 | Aggregate stages collect results into a deterministic dict keyed by stable identifiers. | G.3 | MANDATORY |
| CD-16 | Aggregate result ordering must be deterministic (declared order), not completion order. | G.3 | MANDATORY |
| CD-17 | Aggregate collection must not introduce cross-stage contamination. | G.3 | MANDATORY |

### 3.5 Concurrency Ordering

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-18 | All concurrency ordering is derived from the IR (declared order + dependency edges), never from wall-clock or scheduling. | G.3 / X.5.9.10 | MANDATORY |
| CD-19 | No nondeterministic event ordering may be introduced by concurrency. | X.5.9.10 §3.1 | MANDATORY |
| CD-20 | Ordering must be reproducible across runs and across Python versions. | RG-04/RG-05 | MANDATORY |

### 3.6 Concurrency Timestamps

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-21 | Audit-event timestamps use the deterministic logical clock (RA-24), not wall-clock. | RA-24 / admissibility.py | MANDATORY |
| CD-22 | Concurrency timestamp windows must be deterministic and reproducible. | RA-24 | MANDATORY |
| CD-23 | Restart/lowering timestamps must be deterministic (logical clock), not wall-clock. | RL / RA-24 | MANDATORY |
| CD-24 | `timestamp_started` remains UTC wall-clock (GRE-07) and is the sole intentional wall-clock field; it must not feed determinism-critical hashes. | GRE-07 | MANDATORY |
| CD-25 | `execution_id` is derived from deterministic inputs only (`scena_id + effective_ir_hash`); no wall-clock dependency. | GRE-01 | MANDATORY |

### 3.7 Concurrency Identity Propagation

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-26 | Persona identity propagation under concurrency is deterministic and non-leaking. | X.5.9.10 §3.3 | MANDATORY |
| CD-27 | Cluster identity propagation under concurrency is deterministic and non-leaking. | X.5.9.10 §3.3 | MANDATORY |
| CD-28 | Assembly identity propagation under concurrency is deterministic and non-leaking. | X.5.9.10 §3.3 | MANDATORY |
| CD-29 | Chorus identity propagation under concurrency is deterministic and non-leaking. | X.5.9.10 §3.3 | MANDATORY |
| CD-30 | Identity chains must be identical for identical scena under concurrency. | X.5.9.10 §3.3 | MANDATORY |

### 3.8 Concurrency Envelope Propagation

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-31 | Governance envelope propagation under concurrency is deterministic. | X.5.9.10 §3.4 | MANDATORY |
| CD-32 | Capability envelope propagation under concurrency is deterministic. | X.5.9.10 §3.4 | MANDATORY |
| CD-33 | Stability envelope propagation is **local only** in J.1; distributed propagation deferred to Batch L. | J.3 §2.6 | ASPIRATIONAL |
| CD-34 | Envelope decisions (admissibility, ceilings, provider capability) are deterministic under concurrency. | X.5.9.10 §3.4 | MANDATORY |

### 3.9 Concurrency Restart/Lowering

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-35 | Restart event sequences are identical under concurrency. | X.5.9.10 §3.5 | MANDATORY |
| CD-36 | Lowering event sequences are identical under concurrency. | X.5.9.10 §3.5 | MANDATORY |
| CD-37 | Authorization level changes are deterministic under concurrency. | X.5.9.10 §3.5 | MANDATORY |
| CD-38 | Conditional resume (OPTIONAL semantics) is deterministic and re-evaluates ceilings deterministically. | RCE-18 | MANDATORY |

### 3.10 Concurrency Admissibility

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-39 | Admissibility outcomes are deterministic under concurrency. | X.5.9.10 §3.4 | MANDATORY |
| CD-40 | Ceiling evaluations are deterministic under concurrency. | X.5.9.10 §3.4 | MANDATORY |
| CD-41 | Provider capability decisions are deterministic under concurrency. | X.5.9.10 §3.4 | MANDATORY |
| CD-42 | Admissibility audit timestamps use the logical clock (RA-24). | RA-24 | MANDATORY |

### 3.11 Concurrency Routing

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-43 | Routing decisions are deterministic under concurrency. | X.5.9.10 | MANDATORY |
| CD-44 | Routing must not introduce ordering nondeterminism under concurrency. | X.5.9.10 §3.1 | MANDATORY |

### 3.12 Concurrency Provenance

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-45 | Concurrent provenance capture produces identical canonical hashes. | X.5.9.10 §3.2 | MANDATORY |
| CD-46 | Concurrent provenance capture produces identical event ordering per scena. | X.5.9.10 §3.2 | MANDATORY |
| CD-47 | Concurrent provenance capture produces identical (canonicalized) timestamps. | X.5.9.10 §3.2 | MANDATORY |
| CD-48 | No interleaved events across scena in provenance capture. | X.5.9.10 §3.2 | MANDATORY |
| CD-49 | Provenance bundles are identical for identical scena under concurrency. | X.5.9.10 §3.2 | MANDATORY |

### 3.13 Concurrency Mismatch Domains (Replay)

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-50 | Replay mismatch domains are deterministic under concurrency (governance, provider, operational, ownership, execution_identity, audit). | canon-confidence / replay-contract | MANDATORY |
| CD-51 | Replay equivalence reports are identical under concurrency. | X.5.9.10 §3.6 | MANDATORY |
| CD-52 | Replay provenance is identical under concurrency. | X.5.9.10 §3.6 | MANDATORY |
| CD-53 | Replay results are identical under concurrency. | X.5.9.10 §3.6 | MANDATORY |

### 3.14 Concurrency Replay Determinism

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-54 | Replay is deterministic across concurrency (RC-01). | RC-01 | MANDATORY |
| CD-55 | Concurrency determinism is validated in replay goldens (RG-04/RG-05). | RG-04/RG-05 | MANDATORY |
| CD-56 | Concurrency determinism scoring extends canon-confidence determinism guarantees. | canon-confidence X.5.9.11 | MANDATORY |
| CD-57 | Concurrency determinism score is deterministic for identical input contracts. | canon-confidence | MANDATORY |
| CD-58 | No wall-clock/network/random in concurrency simulation paths. | RC-15/16/17 | MANDATORY |

### 3.15 Concurrency Stress & Harness

| ID | Invariant | Source | Class |
|---|---|---|---|
| CD-59 | Concurrency harness (`run_concurrent`, `run_concurrent_with_hash_fn`, `assert_concurrent_determinism`) is deterministic. | X.5.9.10 | MANDATORY |
| CD-60 | Stress tests (200 concurrent executions/replays, 10 repetitions) detect provenance corruption. | X.5.9.10 | MANDATORY |
| CD-61 | Concurrency tests are marked `slow` and excluded from fast runs. | X.5.9.10 | MANDATORY |
| CD-62 | Concurrency determinism is validated across the multi-Python CI matrix (RG-08). | RG-08 | MANDATORY |

---

## 4. Invariant Classification Summary

| Class | Count | Meaning |
|---|---|---|
| **MANDATORY** | 61 | Must hold for concurrency determinism; enforced in J.1.1/J.1.2 |
| **OPTIONAL** | 0 | Conditional semantics (resume) folded into MANDATORY via CD-38 |
| **ASPIRATIONAL** | 1 | CD-33 (distributed stability envelope) — deferred to Batch L |

**Total invariants extracted: 62** (CD-01 … CD-62).

---

## 5. Invariant Provenance Map

| Source | Invariants |
|---|---|
| G.3 semantics (parallel/wait/aggregate) | CD-01…CD-17 |
| Runtime Ceilings (RCE-10/RCE-11) | CD-08, CD-09 |
| Concurrency Determinism X.5.9.10 | CD-01…CD-07, CD-10, CD-18…CD-20, CD-26…CD-32, CD-34…CD-37, CD-39…CD-53, CD-59…CD-61 |
| Runtime Admissibility (RA-24) | CD-21…CD-23, CD-42 |
| Governance Envelope (GRE-01/GRE-07) | CD-24, CD-25 |
| Canon Confidence (X.5.9.11) | CD-50, CD-56, CD-57 |
| Replay Contract (RC-01, RC-15/16/17) | CD-54, CD-58 |
| Replay Goldens (RG-04/RG-05, RG-08) | CD-20, CD-55, CD-62 |
| Runtime Ceilings (RCE-18) | CD-38 |
| J.3 Remediation (SE deferral) | CD-33 |

---

## 6. Spec Completeness Note

- The G.3 semantics are **implemented** (StageIR fields, lowering, raising, round-trip tests).
- The concurrency-determinism spec (X.5.9.10) is **implemented** (6 dimensions + stress).
- The concurrency ceilings (RCE-10/RCE-11) are **implemented**.
- The determinism-scoring extension (CD-56/CD-57) is a **J.1.1/J.1.2 design extension** of the
  implemented canon-confidence model — no code change in J.1.0.
- Distributed stability-envelope propagation (CD-33) is **aspirational** and deferred to Batch L.

---

## 7. J.1.0 Gate

Phase J.1.0 has produced:

- ✅ **Concurrency Invariant Table** (62 invariants, CD-01…CD-62).
- ✅ **Invariant Classification** (61 MANDATORY, 1 ASPIRATIONAL).
- ✅ **Invariant Provenance Map** (source → invariants).
- ✅ **Spec Completeness Note** (implemented vs aspirational).

**Gate: PASS.** Proceed to **Phase J.1.1 — Concurrency Determinism Model**.
