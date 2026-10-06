# HITL-3 Batch J — Phase J.2: Drift Detection & Drift Ledger

**Session:** `HITL-3-BATCH-J-GOVERNANCE-COMPLIANCE-DRIFT-AUDIT`
**Phase:** J.2 — Drift Detection & Drift Ledger
**Date:** 2026-09-21
**Status:** 🟢 COMPLETE
**Mode:** Governance (Audit)

---

## 1. Purpose

Phase J.2 applies the Drift Detection Framework (DDF) at the **governance level**. It
consolidates the spec-vs-spec drift from J.0 (17 items, J0-D-01…J0-D-17) and the
spec↔implementation drift from J.1 (Implementation Drift Ledger) into three ledgers,
classifies every drift by severity (INFO/WARN/ERROR/CRITICAL), maps where each drift
originates, and assesses which future batches (J.1 Concurrency, K Persona Grammar, L
Distributed Runtime) are affected.

### Drift Detection Framework Categories Applied

| DDF Category | Detector (runtime) | Governance-level application |
|---|---|---|
| Schema Drift | `SchemaVersionDriftDetector` | Spec versioning vs code versioning; schema-compat contract (VCI/VCE) |
| Routing Drift | `RoutingPlanDriftDetector` | Routing-consistency spec vs distributed routing impl |
| Certification Drift | `CertificationDriftDetector` | Certification/provenance integrity invariants |
| Provenance Drift | `ProvenanceDriftDetector` | Provenance-chain spec vs impl; chain taxonomy |
| Fastlane Cache Drift | `FastlaneDriftDetector` | Cache coherence/TTL invariants |
| Distributed Consistency Drift | `DistributedConsistencyDriftDetector` | DC spec vs distributed runtime |
| Stability Envelope Drift | `StabilityEnvelopeDriftDetector` | SE spec vs stability-envelope impl |

### Severity Classification Legend

| Severity | Meaning |
|---|---|
| **INFO** | Cosmetic/versioning/documentation; no behavioral impact. |
| **WARN** | Internal tension or status inconsistency; needs reconciliation but not blocking. |
| **ERROR** | Spec contradiction or real implementation gap; must be resolved. |
| **CRITICAL** | Drift affecting global invariants or replay/determinism guarantees; must be resolved before dependent batches. |

---

## 2. Governance Drift Ledger (Spec ↔ Implementation)

Consolidates the J.1 Implementation Drift Ledger into a governance-level drift ledger,
classified by severity.

| Drift ID | Invariant(s) | Subsystem | Drift | Direction | Severity |
|---|---|---|---|---|---|
| J2-G-01 | VCE-11 | Schema Compat | `compatibility_gate.py` is **shadow-mode only**; `override_applied` not implemented vs binding X.6.2 Contract | SPEC_AHEAD (real gap) | **ERROR** |
| J2-G-02 | CC-12 | Canon Confidence | Spec mandates `+0.05` simulation boost; code does **not** implement it | SPEC_OUTDATED | **ERROR** |
| J2-G-03 | CC-13 | Canon Confidence | Spec treats simulation as both boost and degradation; code implements only degradation | SPEC_OUTDATED | **ERROR** |
| J2-G-04 | GRE-01 | Governance Envelope | `execution_id` "deterministic UUIDv5" derived from per-execution `timestamp_started` — internally contradictory | CONFLICTING | **ERROR** |
| J2-G-05 | RA-24 | Runtime Admissibility | Wall-clock `datetime.now` for audit-event timestamps; replay harness normalizes | SPEC_OUTDATED (nuance) | WARN |
| J2-G-06 | DDF-01,03,04,05,08,09,10,12,16,22,24,25,28,29,31,33,38,40 | Drift Detection | Cluster-wide enforcement invariants in Draft spec; framework provides detectors but not full cluster enforcement | SPEC_AHEAD | WARN |
| J2-G-07 | SE-02,04,06,07,08,09,15 | Stability Envelope | Distributed/administrator envelope-propagation invariants in Draft spec; core sign/verify implemented | SPEC_AHEAD | WARN |
| J2-G-08 | DC-02,04,06,08,09,10,13,16,20,21,27,39 | Distributed Consistency | Cluster-wide convergence/SLO invariants in Draft spec; per-subsystem checkers implemented | SPEC_AHEAD | WARN |
| J2-G-09 | RCE-18 | Runtime Ceilings | Conditional resume path (OPTIONAL semantics) not exercised | SPEC_AHEAD | INFO |
| J2-G-10 | RG-08 | Replay Goldens | Multi-Python CI matrix not verified in-repo | SPEC_AHEAD | INFO |

**Governance Drift Ledger: 10 items — 4 ERROR, 4 WARN, 2 INFO.**

---

## 3. Replay Drift Ledger (Replay Contract ↔ Actual Replay Behavior)

Validates the replay and determinism invariants (RC, RG, PC, CC, RL, OS, PS) against actual
replay behavior. This ledger confirms the replay contract is **stable and code-authoritative**.

| Drift ID | Invariant(s) | Finding | Severity |
|---|---|---|---|
| J2-R-01 | RC-01…RC-51 | Replay contract fully implemented; canonical JSON/hashing, schema-compat rejection, restart/lowering lifecycle all present | **NO DRIFT** |
| J2-R-02 | RG-01…RG-12 | Replay goldens fully implemented; positive/negative/concurrency/hash-stability tests pass | **NO DRIFT** |
| J2-R-03 | PC-01…PC-21 | Provenance chain fully implemented; canonical hashing, identity/restart/lowering chain comparison | **NO DRIFT** |
| J2-R-04 | CC-01…CC-11 | Canon-confidence core (weights, clamp, delta policy, thresholds) fully implemented | **NO DRIFT** |
| J2-R-05 | CC-12/CC-13 | Simulation determinism contradiction (J0-D-12) — **spec problem**, not replay-behavior problem | ERROR (spec) |
| J2-R-06 | RL-01…RL-15 | Restart/lowering replay fully implemented; deterministic `RestartEvent`/`LoweringEvent` | **NO DRIFT** |
| J2-R-07 | OS-01…OS-08, PS-01…PS-09 | Operational/provider simulation fully implemented; deterministic timestamps from fixed epoch | **NO DRIFT** |
| J2-R-08 | RC-15/16/17 | No wall-clock/network/random in harness simulation paths — confirmed | **NO DRIFT** |
| J2-R-09 | RA-24 | Wall-clock audit timestamps in admissibility (non-replay path) — determinism nuance | WARN |

**Replay Drift Ledger: 9 items — 8 NO DRIFT, 1 ERROR (spec), 1 WARN (nuance).** The replay
and determinism invariants are **stable and fully compliant**. The only replay-adjacent
drift is the canon-confidence spec contradiction (J0-D-12), which is a **spec** problem.

---

## 4. Spec Drift Ledger (Spec vs Spec)

Consolidates the J.0 Spec Drift Map (J0-D-01…J0-D-17) with severity confirmed against the
J.1 code reading.

| Drift ID | Location | Description | Severity |
|---|---|---|---|
| J0-D-01 | `replay-contract.md` | Header version X.5.9.8 vs content X.5.9.11/X.5.9.12 | WARN |
| J0-D-02 | `replay-contract.md` | `ReplayContext.schema_version` required but omitted from canonical JSON example | WARN |
| J0-D-03 | `replay-contract.md` | Equivalence Report example includes `revision` not in dataclass | INFO |
| J0-D-04 | `replay-contract.md` / `drift-detection-framework.md` | Versioning scheme mismatch; DDF `1.0.0` collides with `REPLAY_SCHEMA_VERSION` | INFO |
| J0-D-05 | `runtime-admissibility.md` | "Status: Implemented" vs Steps 5–6 marked framework-only | WARN |
| J0-D-06 | `governance-runtime-envelope.md` | `execution_id` deterministic UUIDv5 from per-execution `timestamp_started` — contradictory | **ERROR** |
| J0-D-07 | `stability-envelope-spec.md` | §4.3 same envelope version vs §4.4 stricter partitions — reconciliation not explicit | WARN |
| J0-D-08 | `runtime-ceilings.md` / `runtime-admissibility.md` | "8 checks" vs 9 ceiling diagnostic codes | INFO |
| J0-D-09 | `runtime-admissibility.md` | Step 4 cross-refs `runtime-ceilings.md` but `ProviderCapabilityEnvelope` lives in `governance-runtime-envelope.md` | INFO |
| J0-D-10 | `stability-envelope-spec.md` vs runtime family | 1.0.0 Draft vs X.5.8.8 Implemented; different versioning scheme | WARN |
| J0-D-11 | `provenance-chain.md` / `canon-confidence.md` | "6 chain types" taxonomy mismatch | **ERROR** |
| J0-D-12 | `canon-confidence.md` | Simulation as both boost (`+0.05`) and degradation | **ERROR** |
| J0-D-13 | `provenance-chain.md` / `canon-confidence.md` | Header version stale vs content | WARN |
| J0-D-14 | `provenance-chain.md` / `canon-confidence.md` | Replay-approval threshold ambiguity (0.85 vs 0.70/0.85) | INFO |
| J0-D-15 | `provenance-chain.md` | `audit_chain` referenced but not a defined chain type | WARN |
| J0-D-16 | `distributed-consistency-spec.md` vs registry specs | Draft vs Contract maturity mismatch | INFO |
| J0-D-17 | `chord-profiles-and-postures.md` | Cross-links use `fugue_docs/specs/chord/...` path prefix | INFO |

**Spec Drift Ledger: 17 items — 3 ERROR (J0-D-06, J0-D-11, J0-D-12), 6 WARN, 8 INFO.**

### Spec Drift Resolution Direction (confirmed by code)

| Drift ID | Resolution Direction | Basis |
|---|---|---|
| J0-D-06 (GRE-01) | **Update spec**: `execution_id` must be derived from deterministic inputs only (scena_id + effective_ir_hash), not wall-clock `timestamp_started` | Code-authoritative; per-execution timestamp cannot be deterministic |
| J0-D-11 | **Update canon-confidence spec**: provenance-completeness factor must use the provenance-chain six-chain set (identity/governance/operational/provider + conditional restart/lowering) | Code implements the provenance-chain taxonomy |
| J0-D-12 (CC-12/CC-13) | **Update canon-confidence spec**: remove the `+0.05` simulation boost; keep `simulation_fallback_used` as degradation | Code implements only the degradation |

---

## 5. Drift Provenance Map

Where each drift originates — spec, code, or test/CI.

| Origin | Drift IDs | Count |
|---|---|---|
| **Spec (internal/cross-spec contradiction)** | J0-D-01…J0-D-17 (17), J2-G-02/03/04 (CC-12/13, GRE-01) | 20 |
| **Code (real implementation gap)** | J2-G-01 (VCE-11) | 1 |
| **Code (determinism nuance)** | J2-G-05 (RA-24), J2-R-09 | 1 |
| **Spec (aspirational Draft — code behind)** | J2-G-06/07/08 (DDF/SE/DC cluster invariants) | 3 groups (36 invariants) |
| **Test/CI** | J2-G-10 (RG-08) | 1 |

**Key provenance finding:** The overwhelming majority of drift (20 of 24 ledger entries)
originates in the **specs**, not the code. Only **one** drift (VCE-11) is a genuine code
gap. This confirms the user's directive: **specs need updating, not code made to fit
outdated specs.**

---

## 6. Drift Impact Assessment

Which future batches are affected by each drift.

| Drift | Affected Batch | Impact |
|---|---|---|
| J2-G-01 (VCE-11) | **J.1 (Concurrency)** | Override contract must be implemented before concurrency work relies on it. |
| J2-G-02/03 (CC-12/13) | **J.1 (Concurrency)** | Canon-confidence determinism must be settled before concurrency determinism scoring. |
| J2-G-04 (GRE-01) | **J.1 (Concurrency)** | `execution_id` determinism is a precondition for concurrent execution identity. |
| J2-G-05 (RA-24) | **J.1 (Concurrency)** | Wall-clock audit timestamps must be normalized for concurrent replay determinism. |
| J2-G-06 (DDF cluster) | **L (Distributed Runtime)** | Cluster-wide drift enforcement is a Batch L deliverable. |
| J2-G-07 (SE cluster) | **L (Distributed Runtime)** | Distributed envelope propagation is a Batch L deliverable. |
| J2-G-08 (DC cluster) | **L (Distributed Runtime)** | Cluster-wide convergence/SLO is a Batch L deliverable. |
| J0-D-11 (chain taxonomy) | **K (Persona Grammar)** | Chain-taxonomy reconciliation affects persona provenance modeling. |
| J0-D-17 (path prefix) | **K (Persona Grammar)** | Chord profile/posture cross-link paths must be corrected. |
| J0-D-15 (audit_chain) | **K (Persona Grammar)** | `audit_chain` status must be defined for persona provenance. |
| J2-G-09 (RCE-18) | **J.1 (Concurrency)** | Conditional resume path relevant to concurrent ceiling re-evaluation. |
| J2-G-10 (RG-08) | **J.1 (Concurrency)** | Multi-Python CI matrix for concurrency goldens. |

### Batch Dependency Summary

| Batch | Blocking drifts to resolve first |
|---|---|
| **J.1 (Concurrency)** | VCE-11 (J2-G-01), CC-12/13 (J2-G-02/03), GRE-01 (J2-G-04), RA-24 (J2-G-05), RCE-18 (J2-G-09), RG-08 (J2-G-10) |
| **K (Persona Grammar)** | J0-D-11 (chain taxonomy), J0-D-15 (audit_chain), J0-D-17 (path prefix) |
| **L (Distributed Runtime)** | DDF/SE/DC cluster invariants (J2-G-06/07/08) |

---

## 7. J.2 Gate

Phase J.2 has produced:

- ✅ **Governance Drift Ledger** (§2, 10 items).
- ✅ **Replay Drift Ledger** (§3, 9 items — replay contract confirmed stable).
- ✅ **Spec Drift Ledger** (§4, 17 items).
- ✅ **Drift Severity Classification** (INFO/WARN/ERROR/CRITICAL).
- ✅ **Drift Provenance Map** (§5).
- ✅ **Drift Impact Assessment** (§6, per future batch).

**Gate: PASS.** Batch J may proceed to **Phase J.3 — Remediation Plan & Spec Updates**.

### Handoff to J.3

J.3 must produce a remediation plan for: the replay contract, drift detection framework,
governance envelope IR, persona grammar, assemblies and inheritance, distributed
consistency, stability envelope, and CLI determinism. The confirmed actions are:

1. **Update specs** (not code) for CC-12/CC-13 (remove `+0.05` boost), GRE-01 (deterministic
   `execution_id`), and J0-D-11 (chain taxonomy).
2. **Implement** VCE-11 (override contract in `compatibility_gate.py`).
3. **Normalize** RA-24 wall-clock audit timestamps for concurrency determinism.
4. **Defer** DDF/SE/DC cluster invariants to Batch L.
5. **Correct** chord profile/posture cross-link paths (J0-D-17) and define `audit_chain`
   (J0-D-15) for Batch K.
