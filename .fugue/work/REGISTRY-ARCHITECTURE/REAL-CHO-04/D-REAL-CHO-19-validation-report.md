# D-REAL-CHO-19 — Validation Report (PC-4, Addressability Layer And Designation)

Commission: REAL-CHO-04 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Validation of D-REAL-CHO-18 implementation against D-REAL-CHO-16/17 design and the commission baselines

---

## 1. Baseline vs post-implementation results

All commands run from the repository root with the project virtualenv. Baselines are the commission-recorded PC-3-close baselines (9022 passed / 12 skipped unit; 307 passed / 19 skipped golden); the post-implementation run is the final recorded run after all edits and the lockdown re-freeze.

| Check | Command | Baseline | Post-implementation | Verdict |
|---|---|---|---|---|
| Unit suite | `.venv/bin/python -m pytest tests/unit -q -m "not slow" -p no:cacheprovider` | 9022 passed / 12 skipped | **9102 passed / 12 skipped** (162.9s; 565 deselected, 236 subtests) | **Delta = +80 passed, exactly the 80 new PC-4 tests (§2); 0 failures, 0 skips delta** |
| Golden suite | `.venv/bin/python -m pytest tests/golden -q -m "not slow" -p no:cacheprovider` | 307 passed / 19 skipped | **307 passed / 19 deselected** (18.1s; 14 subtests) | **Match — zero count delta; no regeneration required** |
| Registry CLI | `.venv/bin/chorais registry inspect` | exit 0 | **exit 0** (21 total entries) | **Match** |
| Full-pipeline pair | `.venv/bin/python -m pytest tests/full_pipeline -q -m "not slow" -p no:cacheprovider -k "494 or 490"` | 10 passed | **10 passed** (84 deselected) | **Match** |
| XM8 lockdown | `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q -p no:cacheprovider` | 3 passed / 403 subtests | **3 passed / 403 subtests** (4.5s) | **Match after re-freeze** (§4) |
| Targeted gate/admission battery | `tests/admission` + `tests/fastlane/test_fastlane_loader_admission.py` + X.7.4 gate unit/integration/golden + X.8.4.1 authoritative + X.8.1h pipe-admission + autoload + X.8.1n scena envelope + the three new PC-4 files | — | **339 passed** (0.8s) | **Pass** |

## 2. Test-suite delta accounting

- **The entire unit delta is the 80 new PC-4 tests** (D-18 §4): `test_addressability_layer_x145.py` (39) + `test_designation_model_x147.py` (26) + `test_designation_reconciliation_x148.py` (15) = 80. No existing test was modified, removed, skipped, or re-purposed; no test-ID outside the three new files changed.
- **Golden delta: none.** No golden record was regenerated — the reconciliation produced byte-identical emitted payloads (comment-only hub-builder edits; token-set re-sourcing with identical frozenset contents), so the commission's regeneration-with-justification clause was never exercised (justification ledger: empty, nothing to record).
- Two intermediate failures during implementation were test-authoring issues (wrong lookup-key assumption for hub-provider metadata; a missing provenance-chain field in a hand-built binding-trust fixture), fixed in the new test files before the recorded run. No production-code fix was required at any point.

## 3. Validation-requirement evidence map

| Commission validation requirement | Evidence |
|---|---|
| Addressability instantiation | x145: tier model, reference-form classification across all six forms, malformed fail-closed matrix; `chorais.addressability` import smoke (D-19 §5) |
| Designation resolution | x147 `TestDesignationResolution` (declared/undeclared split, dedup, `fail_closed`); `resolve_designations` / `require_declared` |
| Designation classification | x147 `TestDesignationClassification` (exact-token DECLARED, case-variant/alias/unknown UNDECLARED, no fallback) |
| Fail-closed behaviour | x145 X7501/X7502/X7503/X7504 paths; x147 arbitration CONFLICT/FAIL_CLOSED, registry-expansion guards; x148 undeclared-authority UNTRUSTED/BLOCK |
| Admission preservation | x148 `TestAdmissionPreservation` (hub-builder manual registration succeeds with `registry-hub`; `trust_authority` payload unchanged and declared); targeted battery 339 passed incl. `tests/admission` |
| Identity preservation | x148 `TestIdentityPreservation` (fail-closed versioning errors, canonical identity, `x13.core.identity.v2`); `core_identity.py` untouched (D-18 §3) |
| Trust preservation | x148 `TestTrustPreservation` (all four declared tokens TRUSTED/ACCEPT at the X.8.4.1 gate; guest posture unchanged; X.8 binding trust unchanged for declared and undeclared tokens; gate case-normalisation legacy behaviour unchanged — recorded A-D-1) |
| Operational validation evidence | `registry inspect` exit 0 (21 entries); full-pipeline pair 10 passed; XM8 lockdown 3 passed / 403 subtests after re-freeze |
| Conformance with ADR-0152 | D-16 §2 tiering realised (identity/reference/locator; discovery expression excluded); D-20 §1 AC-RCHO4-9 |

## 4. Lockdown re-freeze validation

- Pre-freeze audit found exactly **3 mismatched entries** — precisely the three edited files (D-18 §3); no unexpected drift anywhere in the 397-entry manifest.
- Re-freeze (evidence script `xm8-refreeze-REAL-CHO-04.py`): 3 entries re-pinned; no renames; membership 397 → 397; `version`/`status`/`locked_surfaces` asserted unchanged; ledger entry `real_cho_04_addressability_refreeze` recorded with per-entry justification.
- Post-freeze: `tests/mvp/test_xm8_lockdown.py` **3 passed / 403 subtests**.
- New governed modules (`chorais/addressability.py`, `chorais/designation.py`) are **not** manifest-pinned — membership preserved per the REAL-CHO-03 precedent; routed as RQ-D-3 (D-17 §7 A-D-5).

## 5. Static and smoke validation

| Check | Result |
|---|---|
| Import smoke | `import chorais.addressability, chorais.designation, chorais.admission_security_gate, chorais.scena.execution_envelope, chorais.execution.admission` — **ok**; `classify_designation("registry-hub")` → `declared`; chain validation round-trip returns `providers:openai@1.0` |
| Residual allowlist-literal audit | **0 matches** for `"chorus-stdlib"` literals outside `chorais/designation.py` (the declared registry) and the new test files (expected-value literals) across `chorais/ tests/ scripts/ chord/` |
| Diagnostic code-space audit | X7500–X7599 verified unused estate-wide before allocation (X7400–X7499, X7700+ occupied); new codes X7500–X7504 (addressability), X7550–X7553 (designation) |
| No-registry-state proof | x145 `TestLayerBoundary`: the locator lookup is caller-injected and asserted called exactly once with `(category, canonical_id)` — no registry consultation subsystem introduced |
| Golden non-regeneration proof | Golden suite matched baseline exactly with zero file changes under `tests/golden/` and `docs/` (D-18 §5) |
| Static lint (ruff) | **Not run** — `ruff` is not installed in the project virtualenv (no `ruff` binary on PATH or in `.venv/bin`); recorded as an environment limitation, not a pass |
| Cyclic-import check | Import smoke covers the full chain `designation → addressability → core_identity` and both consumer gates; unit + golden suites pass, confirming no import-order regression |

## 6. Known execution incidents (resolved)

- **Filesystem-view lag:** the editor-side file tools briefly served a lagged tree during implementation (one stale read of a PC-3-renamed test file; two new-module writes initially surfaced at the repository root and were moved into `chorais/`). All final states were verified by terminal filesystem inspection before the recorded validation runs; the recorded results reflect the final tree only.
