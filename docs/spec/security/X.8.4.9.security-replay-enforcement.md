# X.8.4.9 — Security Replay Enforcement

## Status
- Implemented
- Scope: authoritative, deterministic replay-time validation of security surfaces
- Enforcement posture: BLOCK on any replay divergence

## Objective
Establish authoritative replay-time verification for all security-relevant state surfaces so replay cannot silently accept drift, weakening, or non-determinism.

## Requirements Covered
- Deterministic reconstruction of all security surfaces during replay
- Validation of trust classification, provenance chains, security posture, federated trust, diagnostics, evaluator outputs, and envelope hashing/sealing
- Block execution on any replay divergence
- Deterministic replay behavior across nodes and runs
- No weakening of governance/security/precedence/federation/compatibility/sealing posture
- Unit and integration test coverage

## Implementation Artifacts
- Core validator module: `chorais/execution/security_replay_enforcement.py`
- Replay phase integration: `chorais/execution/runtime_replay.py`
- Package exports: `chorais/execution/__init__.py`
- Test suite: `tests/unit/test_security_replay_enforcement_x849.py`

## Replay Security Model
X.8.4.9 adds a dedicated replay-security validation layer which runs alongside the existing 4-phase replay model.

- Phase 2 (metadata reconstruction):
  - Trust classification replay checks
  - Security provenance replay checks
  - Security posture replay checks
  - Federated security replay checks
- Phase 3 (evaluator invocation):
  - Diagnostics determinism and provenance checks
  - Canonical evaluator ordering checks
- Phase 4 (envelope verification):
  - Envelope hash replay checks
  - Sealing hash and security posture hash checks

All checks return canonical divergence records and are converted to replay divergences that preserve phase-based blocking semantics.

## Section 4: Trust Classification Replay Validation
Validator: `validate_trust_replay`

Checks:
- `loader_trust` cannot be untrusted (`0`) for replayed secured execution
- Monotonic trust chain must hold:
  - `loader_trust >= provider_trust >= persona_trust >= pipe_trust`
- Binding trust cannot be weaker than scena trust:
  - `binding_trust >= scena_trust` under canonical trust ranking
- Trust aliases are normalized deterministically (for example `authorized -> trusted`)

Failure behavior:
- Any violation emits `SecurityReplayDivergence` with severity `BLOCK`

## Section 5: Security Provenance Replay Validation
Validator: `validate_security_provenance_replay`

Checks:
- Metadata security provenance chain is canonical (sorted, unique)
- Context security provenance chain is canonical when present
- Metadata and context chains must match when both exist
- Trusted replay cannot proceed with empty provenance chain

Failure behavior:
- Any provenance mismatch or canonicalization failure emits `BLOCK` divergence

## Section 6: Security Posture Replay Validation
Validator: `validate_security_posture_replay`

Checks:
- `security_level` must be canonical/accepted
- Trust-level integer fields remain within bounded canonical range
- Security allowlists (`allowed_providers`, `allowed_personas`, `allowed_pipes`) are canonicalized and ordered
- Security provenance in posture remains canonical
- Posture hash reconstructed from metadata must match recorded runtime context posture hash

Failure behavior:
- Any posture mismatch or hash mismatch emits `BLOCK` divergence

## Section 7: Federated Security Replay Validation
Validator: `validate_federated_security_replay`

Checks (applied when replay is federated):
- Federated node identity must be present
- Federated trust must be at least scena trust
- Federated provenance must be canonical and non-empty
- Routing policy must be in canonical allowed set
- Federated node must be in allowlist when allowlist is declared

Failure behavior:
- Any federated trust/provenance/identity mismatch emits `BLOCK` divergence

## Section 8: Evaluator Output Replay Validation
Evaluator surface validation is enforced through deterministic diagnostics checks and canonical evaluator ordering in replay.

- Canonical evaluator order is verified against deterministic ordering constraints
- Replay validates that evaluator-emitted diagnostics remain stable in count/order/severity/provenance

Failure behavior:
- Any evaluator output drift is represented as diagnostics/evaluator ordering divergences with `BLOCK`

## Section 9: Diagnostics Replay Validation
Validator: `validate_diagnostics_security_replay`

Checks:
- Diagnostic count parity between recorded and replayed diagnostics
- Deterministic code/severity/evaluator/posture-domain matching
- Deterministic provenance matching
- Canonical severity ordering
- Canonical evaluator ordering constraints

Failure behavior:
- Any diagnostics drift emits `BLOCK` divergence

## Section 10: Envelope Hashing and Sealing Replay Validation
Validator: `validate_envelope_security_replay`

Checks:
- Recorded envelope hash must equal replay envelope hash
- Sealing payload envelope hash must match recorded envelope hash
- Sealing payload security posture hash must match runtime context security posture hash

Failure behavior:
- Any hash/sealing mismatch emits `BLOCK` divergence

## Section 11: Divergence Handling
- Divergence type: `SecurityReplayDivergence`
- Result type: `SecurityReplayResult`
- Error type: `SecurityReplayEnforcementError`
- Severity: always `BLOCK`
- Replay integration maps security divergences into runtime replay divergences by phase

Execution is blocked whenever at least one divergence is detected.

## Section 12: Determinism Guarantees
X.8.4.9 preserves deterministic replay across nodes and repeated runs by enforcing:
- Canonical trust normalization and ranking
- Canonical provenance and allowlist ordering
- Canonical diagnostics/evaluator ordering
- Canonical posture and envelope hashing through stable hash reconstruction

No non-deterministic or best-effort replay acceptance path is allowed for security surfaces.

## Non-Weakening Statement
This implementation does not weaken existing enforcement posture:
- Any security divergence at replay time is `BLOCK`
- Existing replay phase blocking semantics remain intact
- Existing governance/security/precedence/federation/compatibility/replay sealing constraints are preserved
- Added validators only tighten replay acceptance to authoritative deterministic parity

## Testing Coverage
Test file: `tests/unit/test_security_replay_enforcement_x849.py`

Coverage includes:
- Data model structure and canonical payload tests
- Validator-level unit tests for trust/provenance/posture/federation/diagnostics/envelope checks
- Master orchestrator tests including aggregated divergence behavior
- Non-weakening checks asserting all violations are `BLOCK`
- Integration tests proving runtime replay phases execute security replay checks

## Notes
- Security replay validators are pure and composable.
- Replay integration keeps phase boundaries explicit while allowing layered enforcement.
- Dead helper cleanup in replay module can be performed separately without behavior change.
