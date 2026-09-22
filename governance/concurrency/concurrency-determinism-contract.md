# Concurrency Determinism Contract (CDC)

**Governance Contract**
**Version:** 1.0.0
**Status:** Implemented (normative)
**Anchor:** DECOR-X.8.5 (Governance Provenance Model)
**Parent:** Batch J.1 — Concurrency Determinism
**Predecessor:** Concurrency Determinism Model (CDM) — `governance/concurrency/concurrency-determinism-model.md`
**Consumed by:** J.2 (Concurrency IR Extensions), J.3 (Concurrency Runtime Engine), Replay Contract extensions, Drift Detection extensions

---

## 0. Normative Language

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**,
**SHOULD NOT**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this document are to be
interpreted as described in RFC 2119.

This contract is **normative and binding**. Every clause is traceable to one or more
concurrency invariants (CD-01 … CD-62) via the CDC Provenance Block (§14).

---

## 1. Purpose and Scope

This contract defines the **deterministic concurrency model** for Chord/Scena. It governs
parallel execution, ordering, timestamps, identity propagation, envelope propagation,
restart/lowering, admissibility, routing, provenance, mismatch domains, replay, and
determinism scoring.

It applies to all runtime surfaces that execute, replay, or audit concurrent Chord/Scena
workloads. It does **not** introduce new DSL keywords; it defines the determinism rules that
J.2 extends with new concurrency strategies.

---

## 2. Guiding Principles (Contract Invariants)

The following are **global contract invariants** that all other clauses must satisfy:

- **CI-1 (IR-authoritative ordering):** All concurrency ordering SHALL derive from the IR
  (declared order + dependency edges). It MUST NOT derive from wall-clock, OS scheduling, or
  completion timing.
- **CI-2 (Logical-clock timestamps):** All determinism-critical timestamps SHALL use the
  deterministic logical clock. Wall-clock SHALL be confined to the single intentional
  `timestamp_started` field, which MUST NOT feed determinism-critical hashes.
- **CI-3 (Deterministic identity):** Identity propagation SHALL be a pure function of the IR
  and the logical clock. It MUST NOT leak across scena.
- **CI-4 (Replay equivalence):** Identical input contracts SHALL produce identical
  provenance, hashes, equivalence reports, and replay outcomes under any concurrency.

---

## 3. Deterministic Ordering

### 3.1 Ordering Model

- **ORD-1:** The runtime SHALL assign each IR-declared element a deterministic sequence
  number at lowering time. This sequence number SHALL be the sole ordering key.
- **ORD-2:** Completion order MUST NOT be used as an ordering key.

### 3.2 Parallel Actions

- **ORD-3:** Parallel actions SHALL execute with a fixed, IR-declared order.
- **ORD-4:** Parallel action results SHALL be collected in declared order, not completion
  order.
- **ORD-5:** Each parallel action SHALL be isolated; there MUST NOT be cross-action state
  contamination.
- **ORD-6:** The parallel action set SHALL be fixed at lowering (`parallel_actions`); dynamic
  action injection MUST NOT occur.
- **ORD-7:** Per-action provenance events SHALL be emitted in declared order; events MUST
  NOT interleave across actions.

### 3.3 Parallel Stages

- **ORD-8:** Parallel stages SHALL produce identical provenance bundles for identical scena
  regardless of interleaving.
- **ORD-9:** Stage ordering SHALL be stage-declared order, not scheduling order.
- **ORD-10:** Parallel choruses SHALL NOT exceed `max_scena_parallelism`; violation SHALL
  DENY.
- **ORD-11:** Concurrent assemblies SHALL NOT exceed `max_chorus_concurrency`; violation
  SHALL DENY.
- **ORD-12:** Stage identity SHALL be deterministic and MUST NOT leak across stages.

### 3.4 Wait Lists

- **ORD-13:** `wait_for` SHALL form a deterministic dependency graph; cycles SHALL be
  rejected at lowering.
- **ORD-14:** A stage with `wait_for` SHALL NOT begin until all listed stages complete
  (barrier semantics).
- **ORD-15:** Wait-list resolution order SHALL be deterministic and independent of completion
  timing.
- **ORD-16:** Dependency edges SHALL survive lowering and raising (round-trip stable).

### 3.5 Aggregate Semantics

- **ORD-17:** Aggregate stages SHALL collect results into a deterministic dict keyed by
  stable identifiers.
- **ORD-18:** Aggregate result ordering SHALL be declared order, not completion order.
- **ORD-19:** Aggregate collection MUST NOT introduce cross-stage contamination.

### 3.6 Dependency Graph Ordering

- **ORD-20:** The dependency graph SHALL be a DAG with a canonical topological order computed
  deterministically (stable tie-break by declared sequence number).
- **ORD-21:** This order SHALL be serialized into the IR and reproduced identically on every
  run and Python version.

---

## 4. Deterministic Timestamps

### 4.1 Logical Clock

- **TS-1:** The runtime SHALL use the deterministic logical clock (RA-24):
  `_LOGICAL_EPOCH = 2026-01-01T00:00:00Z`, `_LOGICAL_STEP = 1ms`.
- **TS-2:** All audit-event timestamps and `evaluated_at` fields SHALL use the logical clock.
- **TS-3:** `datetime.now()` MUST NOT appear in determinism-critical paths.

### 4.2 Timestamp Windows

- **TS-4:** Concurrency timestamp windows SHALL be logical windows derived from the tick
  counter, not wall-clock intervals.
- **TS-5:** Windows SHALL be deterministic and reproducible.

### 4.3 Restart/Lowering Timestamps

- **TS-6:** Restart and lowering events SHALL use the logical clock; their timestamps SHALL
  be identical across runs.

### 4.4 Wall-Clock Confinement

- **TS-7:** `timestamp_started` SHALL remain UTC wall-clock (GRE-07) and SHALL be the sole
  intentional wall-clock field.
- **TS-8:** `timestamp_started` MUST NOT feed determinism-critical hashes (execution_id,
  provenance hashes).
- **TS-9:** `execution_id` SHALL derive from deterministic inputs only
  (`scena_id + effective_ir_hash`).

---

## 5. Deterministic Identity Propagation

- **ID-1:** Persona identity SHALL derive from persona declaration + logical tick; it MUST
  NOT leak across scena.
- **ID-2:** Cluster identity SHALL derive from cluster declaration + logical tick; fan-out
  SHALL be deterministic.
- **ID-3:** Assembly identity SHALL derive from assembly declaration + logical tick; nesting
  SHALL be deterministic.
- **ID-4:** Chorus identity SHALL derive from chorus declaration + logical tick; the assembly
  set SHALL be deterministic.
- **ID-5:** Identity chains SHALL be built in declared order with logical-clock ticks.
- **ID-6:** No identity object SHALL be shared across scena.
- **ID-7:** Identity continuity SHALL be preserved across restart and lowering.

---

## 6. Deterministic Envelope Propagation

- **ENV-1:** Governance envelope propagation SHALL be deterministic; decisions SHALL be
  identical under concurrency.
- **ENV-2:** Capability envelope propagation SHALL be deterministic; capability decisions
  SHALL be identical.
- **ENV-3:** Stability envelope propagation SHALL be **local only** in J.1; distributed
  propagation is deferred to Batch L (ASPIRATIONAL).
- **ENV-4:** Envelope decisions (admissibility, ceilings, provider capability) SHALL be
  deterministic under concurrency.
- **ENV-5:** Envelope propagation SHALL follow the IR-declared order and logical clock.

---

## 7. Deterministic Restart/Lowering

- **RL-1:** Restart event sequences SHALL be identical under concurrency.
- **RL-2:** Lowering event sequences SHALL be identical under concurrency.
- **RL-3:** Authorization level changes SHALL be deterministic under concurrency.
- **RL-4:** Conditional resume (OPTIONAL semantics) SHALL be deterministic and SHALL
  re-evaluate ceilings deterministically.
- **RL-5:** Restart/lowering events SHALL be emitted in declared order with logical-clock
  timestamps.
- **RL-6:** The resume decision SHALL be a pure function of (drift state, admissibility,
  ceiling state).

---

## 8. Deterministic Admissibility

- **ADM-1:** Admissibility outcomes SHALL be deterministic under concurrency.
- **ADM-2:** Ceiling evaluations SHALL be deterministic under concurrency.
- **ADM-3:** Provider capability decisions SHALL be deterministic under concurrency.
- **ADM-4:** Admissibility audit timestamps SHALL use the logical clock (RA-24).
- **ADM-5:** The admissibility pipeline SHALL run with logical-clock timestamps and
  IR-derived state.
- **ADM-6:** Ceiling evaluation SHALL be a pure function of `RuntimeContext` +
  `RuntimeCeilings`.
- **ADM-7:** Provider capability SHALL be a pure function of provider declaration + logical
  tick.

---

## 9. Deterministic Routing

- **RTE-1:** Routing decisions SHALL be deterministic under concurrency.
- **RTE-2:** Routing MUST NOT introduce ordering nondeterminism under concurrency.
- **RTE-3:** Routing SHALL be a pure function of the IR routing plan and logical clock; it
  MUST NOT use scheduling or wall-clock input.

---

## 10. Deterministic Provenance

- **PRV-1:** Concurrent provenance capture SHALL produce identical canonical hashes.
- **PRV-2:** Concurrent provenance capture SHALL produce identical event ordering per scena.
- **PRV-3:** Concurrent provenance capture SHALL produce identical (canonicalized)
  timestamps.
- **PRV-4:** Provenance events MUST NOT interleave across scena.
- **PRV-5:** Provenance bundles SHALL be identical for identical scena under concurrency.
- **PRV-6:** Provenance events SHALL be buffered per scena and flushed in declared order.
- **PRV-7:** Canonical hashing SHALL use `canonical_json` over the ordered event list.
- **PRV-8:** Provenance timestamps SHALL be logical-clock values.

---

## 11. Deterministic Replay

### 11.1 Mismatch Domains

- **RPL-1:** Replay mismatch domains SHALL be the six provenance chain domains: governance,
  provider, operational, ownership, execution_identity, audit.
- **RPL-2:** Each domain SHALL be compared deterministically; mismatch classification SHALL
  be a pure function of chain equality.

### 11.2 Equivalence, Provenance, Outcomes

- **RPL-3:** Replay equivalence reports SHALL be identical under concurrency.
- **RPL-4:** Replay provenance SHALL be identical under concurrency.
- **RPL-5:** Replay results SHALL be identical under concurrency.

### 11.3 Replay Determinism

- **RPL-6:** Replay SHALL be deterministic across concurrency (RC-01).
- **RPL-7:** Concurrency determinism SHALL be validated in replay goldens (RG-04/RG-05).
- **RPL-8:** Replay SHALL compare the six domains in fixed order and compute equivalence from
  chain equality + provenance hash equality.

---

## 12. Determinism Scoring Extension

- **SC-1:** A concurrency determinism score SHALL be computed as a pure function of the
  concurrency run results (`unique_hashes`, `total_runs`).
- **SC-2:** If all concurrent runs produce identical hashes, the score SHALL be 1.0.
- **SC-3:** If hashes diverge, the score SHALL degrade proportionally to the number of
  distinct hashes.
- **SC-4:** The concurrency determinism score SHALL feed the `determinism_guarantees` factor
  (weight 0.20) of canon-confidence.
- **SC-5:** A concurrency determinism violation SHALL add a degradation
  `concurrency_determinism_violation` (negative impact). There SHALL be no boost
  (CC-12/CC-13).
- **SC-6:** The score SHALL be deterministic for identical input contracts.
- **SC-7:** Concurrency simulation paths MUST NOT use wall-clock, network, or random.

---

## 13. Concurrency Harness & Stress

- **HAR-1:** Concurrency harness functions (`run_concurrent`, `run_concurrent_with_hash_fn`,
  `assert_concurrent_determinism`) SHALL be deterministic.
- **HAR-2:** Stress tests (200 concurrent executions/replays, 10 repetitions) SHALL detect
  provenance corruption.
- **HAR-3:** Concurrency tests SHALL be marked `slow` and SHALL be excluded from fast runs.
- **HAR-4:** Concurrency determinism SHALL be validated across the multi-Python CI matrix
  (RG-08).

---

## 14. CDC Provenance Block

Mapping of concurrency invariants (CD-01 … CD-62) to contract clauses:

| Invariant(s) | Contract Clause(s) |
|---|---|
| CD-01, CD-04 | ORD-3, ORD-4 |
| CD-02 | ORD-5 |
| CD-03 | ORD-6 |
| CD-05 | ORD-7 |
| CD-06 | ORD-8 |
| CD-07 | ORD-9 |
| CD-08 | ORD-10 |
| CD-09 | ORD-11 |
| CD-10 | ORD-12 |
| CD-11 | ORD-13 |
| CD-12 | ORD-14 |
| CD-13 | ORD-15 |
| CD-14 | ORD-16 |
| CD-15 | ORD-17 |
| CD-16 | ORD-18 |
| CD-17 | ORD-19 |
| CD-18 | ORD-1, ORD-2, CI-1 |
| CD-19 | ORD-2, ORD-7 |
| CD-20 | ORD-20, ORD-21 |
| CD-21 | TS-1, TS-2, TS-3 |
| CD-22 | TS-4, TS-5 |
| CD-23 | TS-6 |
| CD-24 | TS-7, TS-8 |
| CD-25 | TS-9 |
| CD-26 | ID-1 |
| CD-27 | ID-2 |
| CD-28 | ID-3 |
| CD-29 | ID-4 |
| CD-30 | ID-5, ID-6 |
| CD-31 | ENV-1 |
| CD-32 | ENV-2 |
| CD-33 | ENV-3 |
| CD-34 | ENV-4, ENV-5 |
| CD-35 | RL-1, RL-5 |
| CD-36 | RL-2, RL-5 |
| CD-37 | RL-3 |
| CD-38 | RL-4, RL-6 |
| CD-39 | ADM-1, ADM-5 |
| CD-40 | ADM-2, ADM-6 |
| CD-41 | ADM-3, ADM-7 |
| CD-42 | ADM-4 |
| CD-43 | RTE-1, RTE-3 |
| CD-44 | RTE-2 |
| CD-45 | PRV-1, PRV-7 |
| CD-46 | PRV-2, PRV-6 |
| CD-47 | PRV-3, PRV-8 |
| CD-48 | PRV-4 |
| CD-49 | PRV-5 |
| CD-50 | RPL-1, RPL-2 |
| CD-51 | RPL-3 |
| CD-52 | RPL-4 |
| CD-53 | RPL-5 |
| CD-54 | RPL-6 |
| CD-55 | RPL-7 |
| CD-56 | SC-4 |
| CD-57 | SC-6 |
| CD-58 | SC-7 |
| CD-59 | HAR-1 |
| CD-60 | HAR-2 |
| CD-61 | HAR-3 |
| CD-62 | HAR-4 |

**All 62 invariants (CD-01 … CD-62) are mapped to contract clauses.**

---

## 15. Enforcement Semantics

- **Violation handling:** Any violation of a MUST/SHALL clause SHALL be treated as a
  determinism violation and SHALL degrade canon-confidence (SC-5).
- **Replay goldens:** Concurrency determinism SHALL be enforced by replay goldens
  (RPL-7, HAR-4).
- **Drift detection:** Concurrency determinism violations SHALL be detectable by the drift
  detection framework (consumed by J.2/J.3).
- **IR extensions (J.2):** The IR SHALL carry the deterministic sequence numbers and
  dependency edges required by ORD-1, ORD-20, ORD-21.
- **Runtime engine (J.3):** The runtime SHALL implement the logical clock (TS-1…TS-3),
  per-scena provenance buffering (PRV-6), and deterministic dispatch (ORD-1…ORD-21).

---

## 16. Version History

- **1.0.0** — Initial normative Concurrency Determinism Contract (Batch J.1.2).

---

## 17. Gate

The CDC has produced:

- ✅ **Concurrency Determinism Contract** — 13 sections matching CDM, MUST/SHALL normative
  rules, determinism guarantees, enforcement semantics, contract invariants.
- ✅ **CDC Provenance Block** (§14) — all 62 invariants mapped to clauses.
- ✅ **CDC Storage** — `governance/concurrency/concurrency-determinism-contract.md`.

**Gate: PASS.** Batch J.1 is complete. Proceed to **J.2 (Concurrency IR Extensions)**.
