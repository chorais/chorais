# HITL-3 Batch J — Phase J.3: Remediation Plan & Spec Updates

**Session:** `HITL-3-BATCH-J-GOVERNANCE-COMPLIANCE-DRIFT-AUDIT`
**Phase:** J.3 — Remediation Plan & Spec Updates
**Date:** 2026-09-21
**Status:** 🟢 COMPLETE
**Mode:** Governance (Reconciliation)

---

## 1. Purpose

Phase J.3 decides what must be fixed, updated, deprecated, or postponed, and produces a
concrete remediation plan for the replay contract, drift detection framework, governance
envelope IR, persona grammar, assemblies and inheritance, distributed consistency, stability
envelope, and CLI determinism. It updates specs to match reality and desired future behavior,
and defines dependencies for Batch J.1 (Concurrency), Batch K (Persona Grammar), and Batch L
(Distributed Runtime).

### Guiding Principle (per user directive)

> "Some specs and constraints may be out of date — consider dates in the files, the
> placement of which branch/tranches these specs were created in. Deviation from the spec in
> the code or other tranche instructions may indicate that **specs need to be updated rather
> than code made to fit outdated specs**."

The J.1/J.2 finding is decisive: **20 of 24 drift entries originate in the specs, only 1
in the code.** Therefore the remediation is predominantly **spec updates**, with a small
number of targeted code changes.

---

## 2. Remediation Plan (per subsystem and invariant)

### 2.1 Canon Confidence (`CC`) — SPEC OUTDATED (J0-D-12, J2-G-02/03)

| Action | Detail | Type |
|---|---|---|
| **Remove** the `+0.05` simulation boost (CC-12) from `canon-confidence.md` | Code does not implement it; simulation is not a determinism *boost* | Spec update |
| **Keep** `simulation_fallback_used` as a degradation (CC-13) | Code implements it; this is the correct semantics | Spec update |
| **Reconcile** the provenance-completeness factor chain taxonomy (J0-D-11) | Use the provenance-chain six-chain set (identity/governance/operational/provider + conditional restart/lowering) | Spec update |
| Bump `canon-confidence.md` header version to X.5.9.12 (J0-D-13) | Align header with content | Spec update |
| **No code change** | Code is authoritative | — |

### 2.2 Governance Envelope IR (`GRE`) — CONFLICTING (J0-D-06, J2-G-04)

| Action | Detail | Type |
|---|---|---|
| **Update** `governance-runtime-envelope.md` GRE-01 | `execution_id` must be derived from **deterministic inputs only** (scena_id + effective_ir_hash), not wall-clock `timestamp_started` | Spec update |
| Confirm `envelope.py` derives `execution_id` deterministically | Verify the implementation matches the corrected spec | Code verify |
| **No code change** unless verification fails | Code is authoritative | — |

### 2.3 Schema Compatibility (`VCE`) — REAL CODE GAP (J2-G-01)

| Action | Detail | Type |
|---|---|---|
| **Implement** the override contract in `compatibility_gate.py` | Set `override_applied=True` in evaluation output when an override is used (VCE-11) | **Code change** |
| Add a test asserting `override_applied` is set | Extend `tests/compatibility/test_compat_x86.py` | Test |
| This is the **only** genuine code gap found in Batch J | Binding X.6.2 Contract invariant | — |

### 2.4 Runtime Admissibility (`RA`) — DETERMINISM NUANCE (J2-G-05)

| Action | Detail | Type |
|---|---|---|
| **Normalize** wall-clock audit timestamps in `admissibility.py` | Replace `datetime.now(timezone.utc)` with deterministic logical timestamps (or normalize at replay boundary) | Code change (deferred to J.1 Concurrency) |
| Confirm replay harness already normalizes timestamps | Verified in J.1 | — |

### 2.5 Drift Detection Framework (`DDF`) — SPEC AHEAD (J2-G-06)

| Action | Detail | Type |
|---|---|---|
| **Defer** cluster-wide enforcement invariants to Batch L | DDF-01,03,04,05,08,09,10,12,16,22,24,25,28,29,31,33,38,40 | Defer |
| Keep the 7 detectors and 6-step pipeline (already implemented) | No change | — |
| **Update** DDF spec status from Draft to reflect implemented core | Mark the detector/pipeline core as Implemented, cluster enforcement as aspirational | Spec update |

### 2.6 Stability Envelope (`SE`) — SPEC AHEAD (J2-G-07)

| Action | Detail | Type |
|---|---|---|
| **Defer** distributed/administrator envelope-propagation invariants to Batch L | SE-02,04,06,07,08,09,15 | Defer |
| Keep core `StabilityEnvelope`/`EnvelopeValue` sign/verify and hard-bound enforcement | No change | — |
| **Reconcile** §4.3 vs §4.4 (J0-D-07) | Explicitly state global envelope version is the floor; partitions may be stricter | Spec update |

### 2.7 Distributed Consistency (`DC`) — SPEC AHEAD (J2-G-08)

| Action | Detail | Type |
|---|---|---|
| **Defer** cluster-wide convergence/SLO invariants to Batch L | DC-02,04,06,08,09,10,13,16,20,21,27,39 | Defer |
| Keep per-subsystem checkers and non-overridable global invariants (DC-31…38) | No change | — |

### 2.8 Persona Grammar / Assemblies & Inheritance — SPEC (J0-D-11/15/17)

| Action | Detail | Type |
|---|---|---|
| **Reconcile** chain taxonomy (J0-D-11) | See §2.1 | Spec update |
| **Define** `audit_chain` status (J0-D-15) | Add as a first-class chain type or explicitly document as derived | Spec update (Batch K) |
| **Correct** cross-link paths in `chord-profiles-and-postures.md` (J0-D-17) | `fugue_docs/specs/chord/...` → `docs/spec/chord/...` | Spec update |
| Persona grammar implementation is 100% compliant | No code change | — |

### 2.9 CLI Determinism

| Action | Detail | Type |
|---|---|---|
| Confirm CLI surfaces (run/debug/trace/governance) emit deterministic envelopes | Verified in J.1 (exec_scena, governance_commands use `sort_keys=True`) | — |
| **Normalize** any wall-clock timestamps in CLI audit surfaces | Align with RA-24 normalization (J.1 Concurrency) | Code change (deferred) |

### 2.10 Replay Contract & Replay Goldens — STABLE

| Action | Detail | Type |
|---|---|---|
| **No remediation** — replay contract, goldens, provenance chain, restart/lowering, simulation are 100% compliant | Confirmed in J.1/J.2 | — |
| Fix versioning inconsistencies (J0-D-01/02/03/13) | Align header versions and examples | Spec update (cosmetic) |

---

## 3. Spec Update Plan

| Spec | Change | Drift Ref | Priority |
|---|---|---|---|
| `canon-confidence.md` | Remove `+0.05` simulation boost (CC-12); keep `simulation_fallback_used` degradation (CC-13); reconcile chain taxonomy (J0-D-11); bump header to X.5.9.12 | J0-D-11/12/13 | **HIGH** |
| `governance-runtime-envelope.md` | Correct GRE-01 `execution_id` to deterministic inputs only | J0-D-06 | **HIGH** |
| `replay-contract.md` | Align header version (X.5.9.12); fix `schema_version` in canonical JSON example; remove stray `revision` field | J0-D-01/02/03 | MEDIUM |
| `provenance-chain.md` | Bump header to X.5.9.11; define `audit_chain` status | J0-D-13/15 | MEDIUM |
| `stability-envelope-spec.md` | Reconcile §4.3 vs §4.4; mark core implemented vs cluster aspirational | J0-D-07/10 | MEDIUM |
| `drift-detection-framework.md` | Mark detector/pipeline core as Implemented; cluster enforcement aspirational; resolve `1.0.0` naming collision | J0-D-04 | MEDIUM |
| `runtime-admissibility.md` | Resolve "Status: Implemented" vs Steps 5–6 tension; fix Step 4 cross-ref | J0-D-05/09 | LOW |
| `runtime-ceilings.md` | Reconcile "8 checks" vs 9 diagnostic codes | J0-D-08 | LOW |
| `chord-profiles-and-postures.md` | Fix cross-link path prefix | J0-D-17 | LOW |
| `distributed-consistency-spec.md` | Note maturity gap vs registry Contract specs | J0-D-16 | LOW |

**No spec is deprecated.** All 16 scope areas remain valid; the updates are corrections and
maturity clarifications.

---

## 4. Governance Envelope IR Update Plan

| Item | Change | Type |
|---|---|---|
| `execution_id` derivation | Deterministic inputs only (scena_id + effective_ir_hash); remove `timestamp_started` dependency | Spec + verify code |
| `timestamp_started` | Remains UTC and reused by audit surfaces (GRE-07) — unchanged | — |
| Audit-event timestamps | Normalize to deterministic logical timestamps for replay/concurrency determinism | Code (J.1) |
| RGE hash / EffectiveIR hash in trace overlays (GRE-19) | Confirmed implemented — no change | — |

---

## 5. Replay Contract Update Plan

| Item | Change | Type |
|---|---|---|
| Replay contract core | **No behavioral change** — 100% compliant | — |
| Versioning | Align header/content versions (J0-D-01/13) | Spec |
| Canonical JSON example | Include `schema_version`; remove stray `revision` (J0-D-02/03) | Spec |
| Canon-confidence interplay | Reflect CC-12/CC-13 resolution (simulation is degradation, not boost) | Spec |

---

## 6. Drift Detector Update Plan

| Item | Change | Type |
|---|---|---|
| 7 detectors + 6-step pipeline | **No change** — implemented | — |
| Cluster-wide enforcement (DDF-01,03,04,05,08,09,10,12,16,22,24,25,28,29,31,33,38,40) | Defer to Batch L | Defer |
| Drift ledger `runtime.drift.v1` recording (DDF-33) | Confirm full provenance-chain + distributed-chain recording in Batch L | Defer |
| Governance escalation | Confirmed implemented (`escalate_to_governance`, `DistributedDriftConsensus`) | — |

---

## 7. Batch K/L Dependency Map

### Batch J.1 (Concurrency) — must resolve first

| Dependency | Drift Ref | Action |
|---|---|---|
| VCE-11 override contract | J2-G-01 | Implement `override_applied` in `compatibility_gate.py` |
| CC-12/CC-13 resolution | J2-G-02/03 | Update canon-confidence spec (simulation = degradation only) |
| GRE-01 `execution_id` determinism | J2-G-04 | Update envelope spec; verify code |
| RA-24 audit timestamp normalization | J2-G-05 | Normalize wall-clock timestamps |
| RCE-18 conditional resume | J2-G-09 | Exercise resume path |
| RG-08 multi-Python CI | J2-G-10 | Verify CI matrix |

### Batch K (Persona Grammar) — depends on

| Dependency | Drift Ref | Action |
|---|---|---|
| Chain-taxonomy reconciliation | J0-D-11 | Update canon-confidence spec |
| `audit_chain` definition | J0-D-15 | Define chain type |
| Chord profile/posture cross-link paths | J0-D-17 | Fix path prefix |
| Persona grammar implementation | — | Already 100% compliant; Batch K builds on it |

### Batch L (Distributed Runtime) — depends on

| Dependency | Drift Ref | Action |
|---|---|---|
| DDF cluster-wide enforcement | J2-G-06 | Implement 18 cluster invariants |
| SE distributed envelope propagation | J2-G-07 | Implement 7 envelope-propagation invariants |
| DC cluster-wide convergence/SLO | J2-G-08 | Implement 12 convergence/SLO invariants |

---

## 8. J.3 Gate

Phase J.3 has produced:

- ✅ **Remediation Plan** (per subsystem and invariant, §2).
- ✅ **Spec Update Plan** (which specs to change and how, §3).
- ✅ **Governance Envelope IR Update Plan** (§4).
- ✅ **Replay Contract Update Plan** (§5).
- ✅ **Drift Detector Update Plan** (§6).
- ✅ **Batch K/L Dependency Map** (§7).

**Gate: PASS.** Batch J is complete.

---

## 9. Batch J Completion Summary

Batch J (Governance Contract Compliance & Drift Audit) is **complete**. All four phases
passed their gates:

| Phase | Deliverable | Gate |
|---|---|---|
| J.0 | Spec Inventory & Invariant Extraction (414 invariants, 17 spec-drift items) | PASS |
| J.1 | Implementation Mapping & Compliance Matrix (84% runtime compliance) | PASS |
| J.2 | Drift Detection & Drift Ledger (replay contract stable; drift originates in specs) | PASS |
| J.3 | Remediation Plan & Spec Updates (spec-first remediation) | PASS |

### Headline Findings

1. **The codebase is ahead of the specs** in the core governance areas (replay, provenance,
   canon-confidence, admissibility, ceilings, scena pipeline, restart/lowering, simulation,
   persona grammar — all 100% or near-100%).
2. **84% overall runtime compliance** (334/396 runtime-mappable invariants FULLY).
3. **Drift originates in specs, not code** (20 of 24 ledger entries) — confirming the user
   directive that specs need updating rather than code made to fit outdated specs.
4. **One genuine code gap**: VCE-11 (override contract not implemented in shadow-mode
   `compatibility_gate.py`).
5. **Three spec problems to fix**: CC-12/CC-13 (simulation boost must be removed), GRE-01
   (`execution_id` must be deterministic), J0-D-11 (chain taxonomy).
6. **Cluster-wide invariants** (DDF/SE/DC) are aspirational Draft-spec items deferred to
   **Batch L (Distributed Runtime)**.

### Recommended Next Action

Proceed to **Batch J.1 (Concurrency)**, resolving the six J.1-blocking dependencies listed
in §7 first (VCE-11, CC-12/13, GRE-01, RA-24, RCE-18, RG-08).
