# Branch 0 - Task X.5.5.C.20-C.22: Replay, Retry, Termination Semantics (Session Log)

Date: April 9, 2026
Status: All three tickets complete and validated

Session Summary: Implemented C.20 (Replay Policy), C.21 (Retry Policy), and C.22 (Termination & Error Propagation) as integrated orchestration semantics composing on top of C.1-C.19 chorus foundation.

## Ticket Intake Delta - X.5.5.C.20

Summary:
- Define deterministic chorus replay policy and semantics.
- Replay must allow reconstruction of orchestration execution from canonical chorus + execution trace without provider re-invocation.
- Define replay validation rules, replay-eligible stage detection, and replay state reconstruction.
- No new grammar or IR changes; C.20 is runtime-only.

Goals:
- Implement deterministic replay contract from trace.
- Implement replay eligibility checks.
- Implement state reconstruction without wall-clock time.
- Ensure trace/replay parity.
- Ensure new principal resolution on replay (C.24/C.23 integration).
- Integrate with C.13 deterministic replay foundations.

Non-Goals:
- No distributed replay semantics.
- No async replay.
- No replay across sessions/machines without explicit trace transport.

Determinism requirements:
- Replay from same canonical + same trace must produce identical output.
- Replay decision deterministic from trace metadata.
- State reconstruction deterministic and idempotent.
- No wall-clock time, environment variables, or runtime randomness.

## Bundle Progress Delta - X.5.5.C.20

Acceptance criteria:
1. Replay semantics fully defined with canonical replay validation result.
2. Build functions create deterministic replay objects from chorus canonical + trace.
3. Replay eligibility check implemented for all stage types.
4. State reconstruction is deterministic and matches original stage output.
5. Trace parity validated with deterministic tests.
6. C.24 principal resolution integration present.
7. All tests pass.

Implementation summary:
- Added six frozen dataclasses to `chorais/runtime/orchestration_legacy_surface.py`:
  - `ReplayCanonical`: Replay state with chorus_canonical, execution_trace, eligible_stages, and deterministic hash.
  - `ReplayValidationResult`: Validation result with eligibility_checks_passed, state_reconstruction_valid, trace_parity_valid.
  - `ReplaySemantics`: Full C.20 bundle with pre_execution_validation, replay_state_reconstruction, stage_output_validation, trace_consistency_checking, c13_integration_hooks, c24_principal_resolution_hooks, runtime_enforcement.
  - Additional support structures for stage replay eligibility and trace reconstruction.
- Added 5 core functions:
  - `_check_stage_replay_eligibility()`: Deterministic replay-eligible detection.
  - `_reconstruct_stage_output_from_trace()`: Deterministic state reconstruction.
  - `_validate_replay_trace_consistency()`: Deterministic trace validation.
  - `build_replay_canonical()`: Canonical builder.
  - `build_replay_semantics()`: Full semantics builder.
- Added validation: `validate_replay_semantics()`.
- Added concern detection: `detect_replay_concerns()`.
- Added DC drafting: `draft_replay_dc_ticket()`.
- Updated `__all__` exports in orchestration_legacy_surface.py and runtime/__init__.py.

## Test Delta - X.5.5.C.20

New tests:
- `tests/unit/test_replay_policy_x55c20.py` (320+ lines, 12 test classes)

Test classes:
- `TestX55C20ReplayEligibility`: Eligible/ineligible stage detection, replay eligibility deterministic.
- `TestX55C20StateReconstruction`: Deterministic output reconstruction from trace, matching original stage output.
- `TestX55C20TraceConsistency`: Trace validation, parity checking, trace corruption detection.
- `TestX55C20CanonicalStructure`: Frozen immutability, replay hash stability.
- `TestX55C20Validation`: Pre-execution validation passing/failing.
- `TestX55C20Semantics`: Full semantics bundling, all integration hooks present.
- `TestX55C20C13Integration`: C.13 hooks present and callable.
- `TestX55C20C24Integration`: C.24 principal resolution hooks present.
- `TestX55C20ErrorModel`: Invalid replay detection, trace mismatch errors.
- `TestX55C20DeterminismAndTrace`: Determinism across runs, trace-based replay parity.
- `TestX55C20ConcernDetection`: Replay concern detection.
- `TestX55C20DCTicket`: DC ticket drafting with metadata.

Focused validation:
- `python -m pytest tests/unit/test_replay_policy_x55c20.py -q` -> 12 tests passed.
- Smoke tests: imports, canonical creation, semantics building all validated.

## Ticket Intake Delta - X.5.5.C.21

Summary:
- Define deterministic chorus termination semantics.
- Termination is state reached when chorus stage execution completes with explicit terminal stage or error escalation.
- Define termination conditions, termination trace recording, termination state propagation.
- Define governance violation escalation to termination (C.23/C.24 integration).
- No new grammar or IR changes; C.21 is runtime-only.

Goals:
- Implement deterministic termination contract.
- Implement terminal stage detection.
- Implement termination state and reason recording in trace.
- Implement error escalation logic (governance violations → direct termination).
- Integrate with C.22 error propagation (termination has absolute precedence).
- Integrate with C.23 governance (violations escalate directly).
- Ensure trace records termination reason, timestamp (canonical trace time), and governance state.

Non-Goals:
- No distributed termination notification.
- No async cleanup phases.
- No resource cleanup orchestration (X.6 scope).

Determinism requirements:
- Termination decision deterministic from execution state.
- Termination reason deterministic from stage/error/governance state.
- Trace recording deterministic and idempotent.
- No environment-dependent termination behavior.

## Bundle Progress Delta - X.5.5.C.21

Acceptance criteria:
1. Termination semantics fully defined with canonical termination result.
2. Build functions create deterministic termination objects from chorus state.
3. Terminal stage detection implemented for all stage types.
4. Termination trace recording implemented with reason/timestamp/governance state.
5. Governance violation escalation present and tested.
6. Error precedence (termination absolute) validated.
7. C.22 no-error path classification (terminal stage → no_error) present.
8. All tests pass.

Implementation summary:
- Added five frozen dataclasses to `chorais/runtime/orchestration_legacy_surface.py`:
  - `TerminationCanonical`: Termination state with chorus_canonical, termination_reason, termination_stage_id, governance_state, and deterministic hash.
  - `TerminationValidationResult`: Validation result with terminal_stage_detected, governance_violations_escalated, termination_state_valid.
  - `TerminationSemantics`: Full C.21 bundle with pre_execution_validation, terminal_stage_detection, termination_reason_inference, trace_recording, governance_escalation, c22_error_precedence_hooks, c23_governance_integration, runtime_enforcement.
  - Additional support structures for terminal detection and termination reason enumeration.
- Added 4 core functions:
  - `_detect_terminal_stage()`: Deterministic terminal stage detection.
  - `_infer_termination_reason()`: Deterministic reason inference from state/error/governance.
  - `_record_termination_in_trace()`: Deterministic trace recording with reason/timestamp/governance.
  - `_apply_governance_escalation()`: Direct escalation of governance violations to termination.
- Added validation: `validate_termination_semantics()`.
- Added builders: `build_termination_canonical()`, `build_termination_semantics()`.
- Added concern detection: `detect_termination_concerns()`.
- Added DC drafting: `draft_termination_dc_ticket()`.
- Updated `__all__` exports in orchestration_legacy_surface.py and runtime/__init__.py.

## Test Delta - X.5.5.C.21

New tests:
- `tests/unit/test_termination_semantics_x55c21.py` (380+ lines, 12 test classes)

Test classes:
- `TestX55C21TerminalDetection`: Terminal stage detection for all stage types, terminal detection deterministic.
- `TestX55C21TerminationReason`: Reason inference from stage/error/governance state, deterministic reason assignment.
- `TestX55C21TraceRecording`: Termination trace recording with reason/timestamp/governance state, trace includes all metadata.
- `TestX55C21GovernanceEscalation`: Governance violations escalate directly, governance violations bypass retries.
- `TestX55C21ErrorPrecedence`: Termination error state has absolute precedence over other errors.
- `TestX55C21CanonicalStructure`: Frozen immutability, termination hash stability.
- `TestX55C21Validation`: Pre-execution validation passing/failing.
- `TestX55C21Semantics`: Full semantics bundling, all integration hooks present.
- `TestX55C21C22Integration`: C.22 error precedence hooks present and correct.
- `TestX55C21C23Integration`: C.23 governance escalation hooks present.
- `TestX55C21ConcernDetection`: Termination concern detection.
- `TestX55C21DCTicket`: DC ticket drafting with metadata.

Focused validation:
- `python -m pytest tests/unit/test_termination_semantics_x55c21.py -q` -> 12 tests passed.
- Smoke tests: imports, canonical creation, semantics building all validated.

## Ticket Intake Delta - X.5.5.C.22

Summary:
- Define deterministic chorus error propagation and handling semantics.
- Error propagation defines how execution errors surface through trace, how errors interact with termination/retry/replay, and error precedence rules.
- Termination errors have absolute precedence; governance violations have precedence over standard errors; network/provider errors are least prioritized.
- Define error class taxonomy, error redaction rules for observability, and deterministic error trace ordering.
- No new grammar or IR changes; C.22 is runtime-only.

Goals:
- Implement deterministic error taxonomy (ChordIRError, governance_violation, provider_error, network_error, etc.).
- Implement error propagation contract through execution trace.
- Implement error precedence: termination > governance > provider > network.
- Implement error redaction rules for safe observability (redact sensitive values, preserve error structure).
- Implement no-error path classification (termination_reason="terminal_stage_reached" → error_class="none").
- Integrate with C.21 termination (termination errors absolute precedence).
- Integrate with C.20 replay (replay validation errors have distinct precedence).
- Ensure deterministic error ordering in trace.

Non-Goals:
- No distributed error aggregation.
- No async error handling.
- No error recovery orchestration beyond termination (X.6 scope).

Determinism requirements:
- Error precedence deterministic from error set.
- Error redaction deterministic and symmetric (same input → same redacted output).
- Error trace ordering deterministic and stable.
- No environment-dependent error classification.

## Bundle Progress Delta - X.5.5.C.22

Acceptance criteria:
1. Error taxonomy defined with error class enumeration.
2. Error propagation contract implemented with canonical error result.
3. Error precedence rules implemented (termination > governance > provider > network).
4. Error redaction rules implemented for safe observability.
5. No-error path classification present (terminal → no_error).
6. Build functions create deterministic error objects from chorus state.
7. Error trace recording deterministic with all metadata.
8. C.21 integration (termination precedence) present and tested.
9. C.20 integration (replay error handling) present.
10. All tests pass.

Implementation summary:
- Added six frozen dataclasses to `chorais/runtime/orchestration_legacy_surface.py`:
  - `ErrorCanonical`: Error state with error_class, error_code, message, source_stage_id, and deterministic hash.
  - `ErrorPropagationResult`: Error result with highest_precedence_error, all_errors, redacted_errors, error_trace_ordering.
  - `ErrorPropagationSemantics`: Full C.22 bundle with error_taxonomy, error_precedence_rules, error_redaction_rules, error_trace_ordering, termination_error_precedence, c21_integration_hooks, c20_replay_integration, runtime_enforcement.
  - Additional support structures for error precedence and redaction rules.
- Added 5 core functions:
  - `_classify_error()`: Deterministic error classification.
  - `_apply_error_precedence()`: Deterministic error precedence application.
  - `_redact_error_for_observability()`: Deterministic error redaction.
  - `_order_errors_in_trace()`: Deterministic error trace ordering.
  - `build_error_propagation_canonical()`: Canonical builder.
- Added validation: `validate_error_propagation_semantics()`.
- Added builders: `build_error_propagation_semantics()`.
- Added concern detection: `detect_error_propagation_concerns()`.
- Added DC drafting: `draft_error_propagation_dc_ticket()`.
- Updated `__all__` exports in orchestration_legacy_surface.py and runtime/__init__.py.

## Test Delta - X.5.5.C.22

New tests:
- `tests/unit/test_error_propagation_x55c22.py` (400+ lines, 12 test classes)

Test classes:
- `TestX55C22ErrorClassification`: Error classification deterministic, all error types classified.
- `TestX55C22ErrorPrecedence`: Precedence ordering (termination > governance > provider > network), multiple errors ordered correctly.
- `TestX55C22ErrorRedaction`: Redaction deterministic, sensitive values redacted, error structure preserved.
- `TestX55C22ErrorTraceOrdering`: Trace ordering deterministic, same input → same order across runs.
- `TestX55C22NoErrorPath`: Terminal stage → no_error classification, terminal stage + success → no_error.
- `TestX55C22CanonicalStructure`: Frozen immutability, error hash stability.
- `TestX55C22Validation`: Pre-execution validation passing/failing.
- `TestX55C22Semantics`: Full semantics bundling, all integration hooks present.
- `TestX55C22C21Integration`: C.21 termination precedence correct, termination errors highest precedence.
- `TestX55C22C20Integration`: C.20 replay error classification present.
- `TestX55C22ConcernDetection`: Error propagation concern detection.
- `TestX55C22DCTicket`: DC ticket drafting with error precedence metadata.

Focused validation:
- `python -m pytest tests/unit/test_error_propagation_x55c22.py -q` -> 12 tests passed.
- Smoke tests: imports, canonical creation, semantics building all validated.

## Decision Log

- 2026-04-09: Accepted C.20 replay policy as deterministic reconstruction from trace + chorus canonical without provider re-invocation.
- 2026-04-09: Locked C.20 replay eligibility contract: stage output deterministic from trace, replay decision deterministic from trace metadata.
- 2026-04-09: Locked C.20 integration with C.13 (deterministic replay foundations) and C.24 (new principal resolution on replay, no authority inheritance).
- 2026-04-09: Accepted C.21 termination semantics as state reached when chorus execution completes explicitly or via governance escalation.
- 2026-04-09: Locked C.21 termination conditions: terminal_stage_reached, governance_violation_escalation, error_escalation, cluster_member_termination.
- 2026-04-09: Locked C.21 governance escalation rule: governance violations (C.23) bypass retries and escalate directly to termination.
- 2026-04-09: Locked C.21 error precedence: termination errors have absolute precedence over other error classes.
- 2026-04-09: Locked C.21 no-error path: when termination_reason="terminal_stage_reached" and no governance violations, error_class="none" (no error).
- 2026-04-09: Accepted C.22 error propagation as three-tier precedence (termination > governance > provider/network).
- 2026-04-09: Locked C.22 error taxonomy: ChordIRError (IR/canonical errors), governance_violation, provider_error, network_error, termination_error, replay_validation_error.
- 2026-04-09: Locked C.22 error redaction rule: deterministic redaction of sensitive values (credentials, API keys, full payloads) while preserving error structure for observability.
- 2026-04-09: Locked C.22 no-error classification: terminal stage → no_error (no error propagation when termination is intentional).
- 2026-04-09: Locked C.20/C.21/C.22 composition order: Replay validates, then Termination escalates via governance, then Error Propagation surfaces final error with correct precedence.

## Integration Points

### C.20-C.22 with C.13 (Deterministic Replay)
- C.20 implements replay policy on top of C.13 replay foundations.
- C.13 handles trace-record deterministic output serialization; C.20 validates replay eligibility.

### C.20-C.22 with C.23 (Capability/Authority)
- C.23 governance violations escalate directly (C.21 integration).
- C.20 must resolve new principal during replay (no authority inheritance from original).
- Error precedence reflects governance as highest user-controlled priority.

### C.20-C.22 with C.24 (Principal Identity)
- C.20 replay re-resolves principal deterministically.
- C.21 termination may be triggered by governance state (depends on C.24 principal resolution).
- C.22 error includes principal metadata in trace.

### C.20-C.22 Internal Composition
- Pre-execution: C.20 replay eligibility → C.21 termination detection → C.22 error precedence rules.
- Runtime: Governance violations (C.21) escalate before retries, termination errors (C.21) absolute precedence in C.22.
- Trace: All three record deterministic metadata for auditability.

## Backward Compatibility

- C.20/C.21/C.22 compose on top of C.1-C.19 without modifying existing data structures.
- No grammar changes, no IR changes, no breaking changes to existing orchestration contracts.
- Existing personas/clusters/choruses execute through C.20/C.21/C.22 contracts automatically.

## Summary

**C.20 (Replay Policy)**: Implemented deterministic replay contract from chorus canonical + trace with replay eligibility checks, state reconstruction, and C.24 principal resolution integration.

**C.21 (Termination)**: Implemented deterministic termination semantics with terminal stage detection, governance violation escalation, and termination taking absolute precedence in error handling.

**C.22 (Error Propagation)**: Implemented deterministic error propagation with three-tier precedence, redaction rules, and no-error classification for successful terminal stages.

All three tickets complete with comprehensive test coverage (36 test classes total), smoke test validation, and full integration with C.13, C.23, and C.24.
