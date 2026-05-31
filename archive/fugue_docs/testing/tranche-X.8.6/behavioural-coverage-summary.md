# Behavioural Coverage Summary — Tranche X.8.6

Generated: 2026-04-21
Ticket: X.8.6.10
Persona: Implementer

---

## Coverage by Category

### 1. Regression (tests/runtime/test_regression_x86.py)

Tests: 1

| Test | Description | Result |
|---|---|---|
| `test_regression_runtime_execution_still_allows_baseline_flow` | Baseline runtime invocation flow still produces `allowed=True`, non-null `pipeline_trace`, `precedence_arbitration`, and `behavioural_matrix_binding` surfaces. | PASS |

**Behavioural surface covered:** Forward compatibility of runtime invocation output shape post X.8.6 changes.

---

### 2. Golden (tests/runtime_validation/test_golden_x86.py)

Tests: 1

| Test | Description | Result |
|---|---|---|
| `test_golden_authoritative_binding_snapshot` | Authoritative binding produces mode=authoritative with stable outcome payload shape: `evaluator_name`, `severity`, `boundary_class`, `terminal_state=dominant`. | PASS |

**Behavioural surface covered:** Deterministic and stable golden-path behavioural-matrix binding payload contract.

---

### 3. Dark / Failure (tests/runtime_failure/test_dark_x86.py)

Tests: 1

| Test | Description | Result |
|---|---|---|
| `test_dark_divergence_escalates_and_propagates_payload` | Divergence across provider/persona/node signals within a single evaluator triggers ESCALATE terminal state, mode=escalate binding, and expected escalation payload surface. | PASS |

**Behavioural surface covered:** Divergence ambiguity path; ESCALATE signal propagation to behavioural matrix binding.

---

### 4. Compatibility (tests/compatibility/test_compat_x86.py)

Tests: 2

| Test | Description | Result |
|---|---|---|
| `test_compat_required_tranche_artifacts_exist` | All required ticket files, fill files, implementation logs, DECOR files, and conceptual artefact files are present on disk. | PASS |
| `test_compat_decor_and_fill_alignment_tokens_present` | Alignment token checks: `precedence` in DECOR day-0, `metadata` in fill/conceptual X.8.6.3, `ordering` in fill/conceptual X.8.6.4. | PASS |

**Behavioural surface covered:** Artefact completeness; DECOR/conceptual alignment token traceability.

---

### 5. Metadata Propagation (tests/runtime_metadata/test_metadata_x86.py)

Tests: 2

| Test | Description | Result |
|---|---|---|
| `test_metadata_source_order_workspace_over_remote` | When a key appears in both `remote` and `workspace`-sourced contract extensions, `workspace` wins; resolved key reflects workspace value. | PASS |
| `test_metadata_ambiguous_conflict_triggers_escalation_surface` | A same-source conflicting boolean key across governance_contract and security_contract produces ESCALATE terminal state, and both `suppressed_keys` and `ambiguous_keys` surfaces carry that key. | PASS |

**Behavioural surface covered:** Metadata normalisation ordering; ambiguous-conflict escalation semantics.

---

### 6. Evaluator Precedence (tests/routing/test_precedence_x86.py)

Tests: 2

| Test | Description | Result |
|---|---|---|
| `test_precedence_security_block_dominates_federation_block` | Security BLOCK signal ranks higher than federation BLOCK; terminal state is DOMINANT and authoritative outcome evaluator is security. | PASS |
| `test_precedence_suppressed_ambiguous_not_in_authoritative_payload` | On the authoritative path, suppressed/ambiguous fields are not present in the authoritative_outcome payload dict. | PASS |

**Behavioural surface covered:** Security-over-federation category precedence; authoritative payload surface cleanliness.

---

### 7. Restartability (tests/runtime_restart/test_restart_x86.py)

Tests: 1

| Test | Description | Result |
|---|---|---|
| `test_restartability_reconstructed_context_yields_same_binding` | Two independently constructed equivalent contexts produce identical `input_fingerprint`, `output_fingerprint`, and `behavioural_matrix_binding` dicts. | PASS |

**Behavioural surface covered:** Determinism and restart-stability of runtime evaluator invocation + precedence arbitration pipeline.

---

### 8. Behavioural Boundary (tests/runtime_behaviour/test_behavioural_x86.py)

Tests: 2

| Test | Description | Result |
|---|---|---|
| `test_behavioural_authoritative_or_escalate_only` | Canonical pass path produces binding mode in `{authoritative, escalate}`. | PASS |
| `test_behavioural_blocking_path_still_produces_binding_contract` | Blocking evaluator still emits a behavioural matrix binding; allowed=False is consistent with binding mode `{authoritative, escalate}`. | PASS |

**Behavioural surface covered:** Binding contract invariant; blocking path boundary contract.

---

## Aggregate

| Metric | Value |
|---|---|
| Total tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Categories covered | 8 |
| Behavioural surfaces | Regression, Golden, Dark, Compatibility, Metadata, Precedence, Restart, Behavioural |
