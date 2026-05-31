# X.8.4.7 — Security Diagnostics Model

## Classification
- Implementation Ticket: Yes
- Documentation Required: Yes

## Objective
Define the canonical security diagnostics vocabulary and deterministic behavior for all security-relevant enforcement surfaces: loader discovery, binding trust, runtime security enforcement, federated security enforcement, provenance validation, and replay validation.

## Canonical Structure

```python
@dataclass(frozen=True)
class SecurityDiagnostic:
    code: str
    severity: SecuritySeverity
    message: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...]
    timestamp_recorded: str
```

Properties:
- Immutable (`frozen=True`)
- Deterministic canonical payload
- Replay-safe serialization
- Envelope-hash integrated

## Severity Model
- `INFO`: trusted authority, valid provenance, valid trust boundaries
- `WARN`: guest trust, non-trusted authority, degraded trust posture
- `ERROR`: invalid metadata, invalid trust configuration, invalid routing configuration
- `BLOCK`: invalid signature/provenance, expired/revoked authority, trust mismatch, untrusted/unknown component, federated trust violation, replay divergence

Canonical ranking:
1. `BLOCK`
2. `ERROR`
3. `WARN`
4. `INFO`

## Provenance Model
Diagnostics preserve immutable canonical provenance including:
- evaluator identity
- authority and trust-chain breadcrumbs
- scena/registry/workspace/execution provenance anchors

Rules:
- Provenance is tuple-normalized and deduplicated
- Provenance is included in canonical payloads
- Provenance is replay-compared for divergence

## Ordering Rules
Primary sort (evaluator order):
1. `security`
2. `governance`
3. `precedence`
4. `federation`
5. `compatibility`
6. `replay_sealing`

Secondary sort:
1. `BLOCK`
2. `ERROR`
3. `WARN`
4. `INFO`

Tertiary sort:
- Diagnostic code lexicographic

Quaternary sort:
- `timestamp_recorded`

## Determinism Rules
- Deterministic construction: identical input yields identical diagnostics
- Deterministic severity mapping: canonical normalization and rule mapping
- Deterministic ordering: canonical comparator across evaluator/severity/code/timestamp
- Deterministic envelope integration: diagnostics included in envelope hash payload
- Deterministic replay: replay reconstructs diagnostics and validates code/severity/provenance/order

Replay divergence semantics:
- Any mismatch in code/severity/provenance/order => `BLOCK`

## Integration Surfaces

### Evaluator and Runtime
- Runtime projection uses canonical security severity normalization
- Runtime ordering is security-first per X.8.4.7
- Runtime security enforcement results expose canonical `security_diagnostics`

### Envelope
- Envelope payload includes:
  - `diagnostics` (runtime diagnostics)
  - `security_diagnostics` (canonical security projection)
- Hash and seal are computed over canonical security diagnostics payloads

### Replay
Replay validates:
- Diagnostic codes
- Diagnostic severities
- Diagnostic provenance
- Canonical ordering (X.8.4.7 comparator)

Any replay diagnostic divergence is emitted as replay metadata/evaluator divergence and blocks execution.

## Non-Weakening Statement
X.8.4.7 is additive. It does not weaken governance/security/precedence/federation/compatibility/sealing posture. It only canonicalizes security diagnostics structure, severity mapping, ordering, and replay/hash integration.

## Implemented Artifacts
- `chorais/execution/security_diagnostics.py`
- `chorais/execution/runtime_evaluator_invocation.py` (ordering + severity normalization)
- `chorais/execution/runtime_security_enforcement.py` (canonical security diagnostics projection)
- `chorais/scena/execution_envelope.py` (security diagnostics hash integration)
- `chorais/execution/runtime_replay.py` (provenance/order replay validation)
- `tests/unit/test_security_diagnostics_x847.py`
- `tests/unit/test_runtime_diagnostics_x837.py` (ordering expectation updates)
