# HITL-3 Batch J.0-REMEDIATION: Blocker Resolution — Remediation Report

**Session:** `HITL-3-BATCH-J-REMEDIATION-BLOCKER-RESOLUTION`
**Date:** 2026-09-21
**Mode:** HITL-3 (Governance + Reconciliation + Pre-Concurrency Preparation)
**Status:** 🟢 COMPLETE — ALL SIX BLOCKERS RESOLVED

---

## 1. Remediation Execution Plan

Per blocker: required action, location, complexity, dependency.

| Blocker | Required Action | Location | Complexity | Dependency | Status |
|---|---|---|---|---|---|
| **VCE-11** | Implement override contract in shadow-mode gate; surface `override_applied` | `chorais/compatibility_gate.py` + `tests/unit/test_compatibility_gate_override_x62.py` | Low | None | ✅ Resolved |
| **CC-12 / CC-13** | Remove `+0.05` simulation boost; keep `simulation_fallback_used` degradation only | `docs/spec/runtime/canon-confidence.md` | Low (spec) | None | ✅ Resolved |
| **GRE-01** | Derive `execution_id` from deterministic inputs only (scena_id + effective_ir_hash) | `docs/spec/runtime/governance-runtime-envelope.md` + `chorais/runtime/admissibility.py` | Low | None | ✅ Resolved |
| **RA-24** | Normalize wall-clock audit timestamps via deterministic logical clock | `chorais/runtime/admissibility.py` | Medium | None | ✅ Resolved |
| **RCE-18** | Exercise conditional resume path (OPTIONAL semantics) | `tests/runtime_validation/test_restart_conditional_resume_x5910.py` | Low (test) | None | ✅ Resolved |
| **RG-08** | Add multi-Python CI matrix for replay goldens | `.github/workflows/replay-goldens-matrix.yml` | Low (CI) | None | ✅ Resolved |

**Methodology applied:**
- **Code-authoritative** for determinism (GRE-01, RA-24) and override semantics (VCE-11).
- **Spec-first correction** for outdated/contradictory governance contracts (CC-12/13, GRE-01 spec).
- **Minimal code changes** — only VCE-11 and RA-24 required code; RCE-18 required a test; RG-08 required CI config.

---

## 2. Spec Correction Bundle

### 2.1 CC-12 / CC-13 — Canon Confidence (spec corrected)

**File:** `docs/spec/runtime/canon-confidence.md`

- **CC-12 (removed):** The former `score += 0.05` simulation boost block was removed. Simulation is **not** a determinism boost.
- **CC-13 (kept):** `simulation_fallback_used` remains a **degradation** (impact `-0.05`). Using a simulated outcome reduces confidence in determinism guarantees; it never increases it.
- A comment in the `calculate_determinism_guarantees_factor` section documents the correction and the rationale (the implementation never applied the boost; the semantics were contradictory).

**No code change** — `canon_confidence.py` already implements only the degradation.

### 2.2 GRE-01 — Governance Envelope IR `execution_id` (spec corrected)

**File:** `docs/spec/runtime/governance-runtime-envelope.md`

- **Corrected invariant:** `execution_id` is a deterministic UUIDv5 derived from `scena_id + effective_ir_hash` **only**.
- It must **NOT** depend on `timestamp_started` (a per-execution wall-clock value), because a deterministic `execution_id` must be reproducible across executions.
- A note documents the former `scena_id + timestamp_started + effective_ir_hash` derivation as contradictory.

**Code change (matching):** `chorais/runtime/admissibility.py` `_build_runtime_identity` now uses `seed = f"{scena_id}|{effective_ir_hash}"`. `timestamp_started` is still assigned and used for the envelope's `timestamp_started` field — only the seed changed.

---

## 3. Code Remediation Bundle

### 3.1 VCE-11 — Override contract in shadow-mode gate

**File:** `chorais/compatibility_gate.py`

The authoritative contract (`chorais/execution/registry_version_compatibility_contract.py`) already implements the override contract with `override_applied`. The gap was that the shadow-mode gate did not surface it. Added:

- `CompatibilityOverride` — lightweight override dataclass mirroring the X.6.2 policy knobs (`allow_major_mismatch`, `allow_minor_mismatch`, `allow_patch_mismatch`) without importing the authoritative module (avoids import cycles).
- `CompatibilityShadowResult` — result dataclass with `compatible`, `diagnostics`, `override_applied`.
- `evaluate_compatibility_shadow_contract(...)` — implements the X.6.2 override contract: when an override permits a mismatch that would otherwise reject, `override_applied=True` is set in the output. Handles major/minor/patch mismatch, hard deprecation (override permits), and removed (always rejects).
- `evaluate_compatibility_shadow(...)` — refactored to delegate to the contract function, preserving the existing `(bool, list[dict])` return for backward compatibility.

**Test:** `tests/unit/test_compatibility_gate_override_x62.py` — 9 cases covering major/minor/patch override, hard-deprecation override, removed-always-rejects, no-override-no-attribution, and backward-compat wrapper.

### 3.2 RA-24 — Deterministic audit timestamps

**File:** `chorais/runtime/admissibility.py`

Introduced a per-engine **logical clock** for audit timestamps so admissibility diagnostics are reproducible across replays:

- Module constants `_LOGICAL_EPOCH` (2026-01-01T00:00:00Z) and `_LOGICAL_STEP` (1 ms), plus `_logical_timestamp(tick)`.
- Each engine (`ProviderCapabilityEvaluationEngine`, `CeilingEvaluationEngine`, `RuntimeAdmissibilityEngine`) maintains a `_logical_tick` and a `_next_audit_timestamp()` helper.
- Replaced all `datetime.now(timezone.utc)` audit-event timestamps and `AdmissibilityResult.evaluated_at` with the logical clock.
- Made dataclass defaults deterministic: `RuntimeAuditMetadata.created_at` and `AdmissibilityResult.evaluated_at` default to `_LOGICAL_EPOCH`.

The only remaining wall-clock value is `timestamp_started` in `_build_runtime_identity`, which is intentional (it is the envelope's execution-start field, not a diagnostic; GRE-01 already removed it from the `execution_id` seed).

### 3.3 RCE-18 — Conditional resume path exercised

**File:** `tests/runtime_validation/test_restart_conditional_resume_x5910.py`

The conditional resume path (OPTIONAL semantics) is the `restart_from_stasis` branch where permission drift is detected (epochs changed) but the execution remains admissible, so the scena may resume rather than hard-stop. Added three tests:

- `test_conditional_resume_when_drift_but_still_admissible` — drift detected + still admissible → `allowed=True`, `permission_drift_detected` event recorded, no `RESTART_AUTHORIZATION_LEVEL_CHANGED`.
- `test_no_drift_no_resume_event` — no epoch change → no drift event.
- `test_drift_with_violation_denies_resume` — drift + violation → hard stop.

This is required for concurrency ceiling re-evaluation in Batch J.1.

---

## 4. CI Remediation Bundle

### 4.1 RG-08 — Multi-Python replay-golden matrix

**File:** `.github/workflows/replay-goldens-matrix.yml`

Added a GitHub Actions workflow that runs the replay-golden suite on the full supported Python matrix (`3.10`, `3.11`, `3.12`, `3.13`), matching `requires-python = ">=3.10"`:

- Installs the package (`pip install -e .`) plus `pytest`.
- Runs the full `tests/replay_golden/` suite on each interpreter.
- Runs the determinism-focused tests (`double_run` + `concurrency`) explicitly.

This verifies the replay contract and golden fixtures are byte-stable across Python versions, catching cross-version drift in-repo.

---

## 5. Concurrency Readiness Report

### 5.1 Blocker Resolution Status

| Blocker | Status | Evidence |
|---|---|---|
| VCE-11 | ✅ Resolved | `evaluate_compatibility_shadow_contract` + 9 tests pass |
| CC-12 / CC-13 | ✅ Resolved | Spec corrected; code already authoritative |
| GRE-01 | ✅ Resolved | Spec corrected; code seed deterministic |
| RA-24 | ✅ Resolved | Logical clock; all audit timestamps deterministic |
| RCE-18 | ✅ Resolved | Conditional resume path exercised (3 tests) |
| RG-08 | ✅ Resolved | Multi-Python CI matrix added |

### 5.2 Validation

- `tests/runtime_validation/` — 120 passed
- `tests/replay_golden/` — 5 passed (25 subtests)
- `tests/unit/test_compatibility_gate_override_x62.py` — 9 passed
- `tests/unit/test_compatibility_gate_x73.py` + `test_compatibility_gate_integration_x73.py` — passed
- `tests/unit/test_registry_version_compatibility_contract_x62.py` — passed
- `tests/runtime_restart/` — passed
- **Total: 165 passed, 42 subtests passed**

### 5.3 Declaration

**All six J.1-blocking items are resolved. The governance surface is deterministic and clean. Batch J.1 (Concurrency) is safe to begin.**

---

## 6. Out-of-Scope Confirmation

This tranche did **not** modify:
- replay contract behavior,
- drift detection framework,
- persona grammar,
- distributed consistency,
- stability envelope,
- scena pipeline.

Pre-existing, unrelated failures noted (not caused by this tranche): `tests/unit/runtime/fastlane/test_fastlane_caches_x30.py` (3 tests) fail on a missing `put_certificate_chain` method — a pre-existing fastlane-cache gap outside this tranche's scope.
