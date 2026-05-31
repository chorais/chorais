# Runtime Replay Contract

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.9.8
Status: Implemented

## Purpose
Define the Deterministic Replay Contract (DRC) for runtime governance replay, equivalence validation, canonical provenance serialization, and foundational replay dataclass contracts.

## Deterministic Replay Invariants
Replay must be deterministic across:
- governance decisions
- identity transitions
- operational behavior
- provider selection
- restart/lowering/permission drift behavior
- audit and trace overlays
- final scena outcome
- concurrency
- time (canonicalized)

Replay must not depend on:
- wall-clock runtime behavior
- live provider/network variability
- nondeterministic randomness

## Foundational Types
Implemented in:
- `chorais/runtime/replay_contract.py`

Key dataclass families:
- Replay context and result:
  - `ReplayContext`
  - `ReplayResult`
  - `ReplayEquivalenceReport`
  - `ReplayMismatch`
  - `ReplayMismatchDomain`
- Identity and provenance:
  - `IdentityRef`
  - `OwnershipEvent`
  - `ExecutionIdentityEvent`
  - `IdentityChain`
  - `ProvenanceBundle`
- Simulation and replay planning:
  - `ReplaySimulationPlan`
  - `RetrySchedule`
  - `BackoffSchedule`
  - `StasisWindow`
  - `ProviderSimulationPlan`
  - `ProviderSimulationEvent`
- Confidence scaffolding:
  - `CanonConfidenceFactor`
  - `CanonConfidenceDegradation`
  - `CanonConfidenceScore`
- Failures:
  - `ReplayFailureType`
  - `ReplayFailure`

## Serialization Contract
Canonical JSON serialization uses:
- stable key ordering (`sort_keys=True`)
- stable separators (`","` and `":"`)
- canonical UTC timestamp format (`YYYY-MM-DDTHH:MM:SSZ`)
- fixed float precision (normalized to 6 decimal places)
- explicit null preservation
- enum serialization by value
- dataclass normalization by structural field content

Implementation helpers:
- `canonical_json_bytes(payload)`
- `canonical_json(payload)`
- `canonical_hash(payload)`

Provenance bundle wire format helpers:
- `serialize_provenance_bundle(bundle)`
- `deserialize_provenance_bundle(data)`

Replay contract wire format helpers:
- `serialize_replay_result(result)`
- `serialize_replay_context(context)`
- `serialize_simulation_plan(plan)`

## Hashing Contract
Deterministic hashing surfaces:
- `hash_effective_ir(payload)`
- `hash_runtime_governance_envelope(payload)`
- `hash_provenance_bundle(bundle)`
- `hash_replay_result(result)`
- `hash_replay_context(context)`

All hashes are SHA-256 over canonical JSON bytes.

## Replay Equivalence Rules
Replay equivalence requires canonical equality across domains:
- governance decisions
- identity chain transitions
- operational sequence
- provider selection
- audit record
- trace overlay
- final outcome

Mismatch domains are represented by `ReplayMismatchDomain` and reported in `ReplayEquivalenceReport`.

X.5.9.8 hash metadata wiring:
- `ReplayEquivalenceReport.original_provenance_hash`
- `ReplayEquivalenceReport.replay_provenance_hash`
- `ReplayEquivalenceReport.provenance_hash_equal`

When structural provenance comparison succeeds, provenance hashes are expected to match.

## Canon Confidence Wiring (X.5.9.1)

Canon Confidence is computed from:
- `ReplayResult`
- `ProvenanceBundle`
- `ReplayEquivalenceReport`

Wiring contract:
- `ReplayEquivalenceReport.confidence` carries computed `CanonConfidenceScore`.
- `ProvenanceBundle.canon_confidence` carries the same computed score.

Implementation reference:
- `chorais/runtime/canon_confidence.py`

Detailed model:
- [docs/specs/runtime/canon-confidence.md](canon-confidence.md)

## Runtime Provenance Chain (X.5.9.2)

Runtime provenance capture is implemented by mapping runtime audit records into canonical provenance chain elements.

Implementation references:
- `chorais/runtime/provenance_chain.py`
- `RuntimeAdmissibilityEngine.last_provenance_bundle` in `chorais/runtime/admissibility.py`

Replay equivalence extension:
- `compare_provenance_bundles(original, replay, prior_report=...)`

Detailed chain semantics:
- [docs/specs/runtime/provenance-chain.md](provenance-chain.md)

## Replay Harness Architecture (X.5.9.3)

Top-level replay API:
- `replay_scena(context, original_provenance) -> (ReplayResult, ProvenanceBundle, ReplayEquivalenceReport)`

Implemented in:
- `chorais/runtime/replay_harness.py`

Core components:
- `ReplayOrchestrator`
  - resolves replay artifacts by hash
  - reconstructs runtime context and identity
  - invokes governance evaluation
  - drives operational/provider simulation
  - builds replay result, replay provenance, and equivalence report
- `OperationalSimulator`
  - deterministic event stream from `ReplaySimulationPlan.retry_schedule`, `backoff_schedule`, and `stasis_windows`
- `ProviderSimulator`
  - deterministic provider outcomes from `ProviderSimulationPlan`
  - emits provider failure diagnostics without calling external providers
- `GovernanceInvoker`
  - executes `RuntimeAdmissibilityEngine` checks for replay governance parity

Artifact lookup surface:
- `ReplayArtifactRegistry`
  - in-memory deterministic registration and resolution for EffectiveIR and RGE by canonical hashes

Replay flow:
1. Resolve EffectiveIR and RGE by hash from replay context.
2. Reconstruct execution identity and runtime ceiling state from snapshots.
3. Run admissibility checks and collect deterministic diagnostics.
4. Execute deterministic operational/provider simulation from replay plan.
5. Build replay provenance and replay result.
6. Compare original vs replay provenance with `compare_provenance_bundles`.
7. Compute and attach canon confidence to equivalence report and replay provenance.

Determinism guarantees:
- no wall-clock access in harness simulation paths
- no real provider or network calls
- no random source usage
- deterministic ordering for generated operational/provider events

## Deterministic Operational Simulation (X.5.9.4)

Operational simulation API implemented in:
- `chorais/runtime/operational_simulation.py`

Primary API:
- `OperationalSimulator(plan)`
- `next_retry_delay_ms()`
- `next_backoff_delay_ms()`
- `current_stasis_window()`
- `record_operational_event(kind, details)`

Semantics:
- Retry schedule:
  - returns retry delays from `RetrySchedule.intervals_ms` up to `RetrySchedule.attempts`
  - returns `None` when exhausted
- Backoff schedule:
  - returns backoff delays from `BackoffSchedule.intervals_ms`
  - returns `None` when exhausted
- Stasis windows:
  - `current_stasis_window()` returns the current logical window
  - recording `stasis_exit` advances to the next stasis window
- Operational event emission:
  - `record_operational_event(...)` appends deterministic events to simulator-owned `OperationalEventChain`
  - stasis enter/exit events use stasis window canonical timestamps
  - other events use deterministic logical timestamps from a fixed epoch

Replay harness integration:
- `replay_scena(...)` now uses `OperationalSimulator` as the only source for retry/backoff/stasis operational behavior.
- replay provenance operational chain is sourced from simulator-recorded events.

Mermaid flow:

```mermaid
flowchart TD
    A[ReplayContext.simulation_plan] --> B[OperationalSimulator]
    B --> C[next_retry_delay_ms]
    B --> D[next_backoff_delay_ms]
    B --> E[current_stasis_window]
    C --> F[record_operational_event retry]
    D --> G[record_operational_event backoff]
    E --> H[record_operational_event stasis_enter and stasis_exit]
    F --> I[OperationalEventChain]
    G --> I
    H --> I
    I --> J[Replay Provenance OperationalEventChain]
    J --> K[ReplayEquivalenceReport and CanonConfidence]
```

## Deterministic Provider Simulation (X.5.9.5)

Provider simulation API implemented in:
- `chorais/runtime/provider_simulation.py`

Primary API:
- `ProviderSimulator(plan)`
- `next_outcome(attempt)`

Strict deterministic policy:
- duplicate `at_attempt` mappings are rejected during simulator initialization
- missing `at_attempt` mapping raises `ProviderSimulationMissingAttemptError`
- no fallback to real providers is allowed in replay

Outcome semantics:
- `success`
  - provider call succeeds and replay proceeds
- `transient_failure`
  - emits provider outage semantics
  - drives retry/backoff and optional stasis via `OperationalSimulator`
- `rate_limit`
  - treated as retryable provider pressure
  - drives retry/backoff and optional stasis via `OperationalSimulator`
- `permanent_failure`
  - emits deterministic escalation semantics
  - replay outcome becomes failed

Replay harness integration:
- `replay_scena(...)` now instantiates:
  - `ProviderSimulator(context.simulation_plan.provider_simulation)`
  - `OperationalSimulator(context.simulation_plan)`
- every simulated provider attempt appends a deterministic `ProviderSelectionEvent` with reason:
  - `replay_simulated_outcome:<outcome>`
- provider events are captured in replay provenance `ProviderSelectionChain`

Mermaid flow:

```mermaid
flowchart TD
    A[ProviderSimulationPlan.events] --> B[ProviderSimulator.next_outcome attempt]
    B --> C{Outcome}
    C -->|success| D[Proceed]
    C -->|transient_failure or rate_limit| E[OperationalSimulator retry/backoff/stasis]
    C -->|permanent_failure| F[Operational failure escalation]
    C -->|missing attempt mapping| G[Deterministic policy error path]
    D --> H[ProviderSelectionEvent reason replay_simulated_outcome]
    E --> H
    F --> H
    G --> H
    H --> I[Replay Provenance ProviderSelectionChain]
    I --> J[Replay Equivalence and Canon Confidence]
```

## Identity-Aware Replay Semantics (X.5.9.6)

Identity-aware replay implementation references:
- `chorais/runtime/replay_harness.py`
- `chorais/runtime/provenance_chain.py`

Core identity rules:
- Initiator identity is immutable during replay and must match original provenance.
- Ownership transitions are replayed in deterministic timestamp order.
- Execution identity transitions are replayed in deterministic timestamp order.
- Identity drift flags are derived deterministically from transition reasons.
- Identity mismatches are surfaced as replay identity-chain mismatches and confidence degradations.

Identity reconstruction API:
- `_reconstruct_identity(context, original_provenance=...) -> IdentityState`
- Rebuilds replay runtime identity from `ReplayContext.identity_chain`.
- Validates immutable initiator identity against original provenance.

Identity enforcement integration:
- Reconstructed identity is passed into runtime admissibility evaluation.
- Permission drift scenarios trigger replay restart evaluation.
- Lowering scenarios under permission drift trigger replay lowering evaluation.
- Identity-driven diagnostics (including restart authorization changes) are propagated into replay governance decisions.

Identity equivalence contract:
- `compare_provenance_bundles` now performs detailed identity checks for:
  - initiator mismatch
  - ownership event count mismatch
  - execution identity event count mismatch
  - per-event ordering/value/scope/reason mismatches
- Any of these produce `ReplayMismatch(domain=IDENTITY_CHAIN)`.

Canon confidence integration:
- Missing ownership/execution identity events degrade confidence.
- Identity mismatch diagnostics and identity-chain mismatches degrade confidence.

Mermaid flow:

```mermaid
flowchart TD
    A[ReplayContext.identity_chain] --> B[_reconstruct_identity]
    B --> C[IdentityState runtime_identity]
    B --> D[IdentityState replay_identity_chain]
    C --> E[RuntimeAdmissibilityEngine evaluate]
    E --> F{permission_drift_detected}
    F -->|yes| G[restart_from_stasis]
    F -->|yes and lowered| H[evaluate_scena_lowering]
    D --> I[Replay Provenance IdentityChain]
    I --> J[compare_provenance_bundles identity checks]
    J --> K[ReplayMismatch IDENTITY_CHAIN]
    K --> L[CanonConfidence degradation]
```

  ## Restart and Scena-Lowering Replay Semantics (X.5.9.7)

  Lifecycle replay implementation reference:
  - `chorais/runtime/replay_harness.py`

  Replay lifecycle phases:
  1. initial execution admissibility evaluation
  2. restart handling loop (`scena_snapshot.restart_count`)
  3. lowering handling (`scena_snapshot.lowered`)
  4. post-lifecycle provider and operational simulation

  Restart replay semantics:
  - each replayed restart invokes runtime restart logic via `restart_from_stasis(...)`
  - identity and permission epochs are re-applied deterministically
  - restart replay emits deterministic `RestartEvent` entries into replay provenance
  - authorization-level changes are derived from replay diagnostics (`RESTART_AUTHORIZATION_LEVEL_CHANGED`)

  Lowering replay semantics:
  - lowering is applied through `evaluate_scena_lowering(...)`
  - lowered governance envelope is deterministic and derived from prior envelope
  - replay emits deterministic `LoweringEvent` entries into replay provenance

  Permission drift replay semantics:
  - permission-drift replay sets deterministic drift preconditions before restart handling
  - replay reproduces drift outcomes through restart/lowering governance paths
  - mismatched drift outcomes are surfaced through governance and operational mismatches

  Equivalence and confidence behavior:
  - restart-chain equivalence checks compare count, ordering, payload, and authorization decision flag
  - lowering-chain equivalence checks compare count, ordering, and transition levels
  - restart/lowering timing/ordering mismatches map to `ReplayMismatchDomain.OPERATIONAL_SEQUENCE`
  - restart/lowering decision mismatches map to `ReplayMismatchDomain.GOVERNANCE_DECISION`
  - canon confidence degrades through replay-equivalence mismatch factors for lifecycle divergences

  Mermaid flow:

  ```mermaid
  flowchart TD
    A[ReplayContext.scena_snapshot] --> B[Initial admissibility]
    B --> C[Restart loop restart_count]
    C --> D[restart_from_stasis]
    D --> E[RestartEventChain append]
    E --> F{scena_snapshot.lowered}
    F -->|yes| G[evaluate_scena_lowering]
    G --> H[LoweringEventChain append]
    F -->|no| I[Provider and operational simulation]
    H --> I
    I --> J[Replay ProvenanceBundle]
    J --> K[compare_provenance_bundles]
    K --> L[ReplayMismatch OPERATIONAL_SEQUENCE or GOVERNANCE_DECISION]
    L --> M[Canon Confidence degradation]
  ```

## Replay-Safe Semantics (Contract Layer)
Replay must preserve and reproduce:
- immutable initiator identity continuity
- ownership and execution identity transitions
- restart and scena-lowering transitions
- permission drift consequences
- deterministic provider and operational simulation plan outcomes

Deterministic operational and provider simulation semantics are implemented in X.5.9.4 and X.5.9.5.

---

## Serialization Examples

### Canonical JSON Format

All replay payloads use canonical JSON with:
- Sorted keys (alphabetical order)
- Fixed separators: `","` and `":"`
- UTC timestamps: `YYYY-MM-DDTHH:MM:SSZ`
- Floats normalized to 6 decimals
- No whitespace

Example ReplayContext serialization:

```json
{
  "effective_ir_hash": "abc123def456abc123def456abc123def456abc123def456abc123def456ab",
  "identity_chain": [
    {
      "execution_id": "exec-001",
      "initiator": "user@example.com",
      "ownership_events": [
        {
          "scope": "execution",
          "timestamp": "2026-04-10T14:30:00Z",
          "transferee": "service@internal"
        }
      ],
      "scenario_hash": "def456abc123def456abc123def456abc123def456abc123def456abc123de"
    }
  ],
  "provenance_snapshot_hash": "ghi789jkl012ghi789jkl012ghi789jkl012ghi789jkl012ghi789jkl012gh",
  "rge_hash": "jkl012ghi789jkl012ghi789jkl012ghi789jkl012ghi789jkl012ghi789jk",
  "runtime_identity_envelope_hash": "mno345pqr678mno345pqr678mno345pqr678mno345pqr678mno345pqr678mn",
  "scena_snapshot_hash": "pqr678mno345pqr678mno345pqr678mno345pqr678mno345pqr678mno345pq",
  "simulation_plan": {
    "backoff_schedule": {
      "intervals_ms": [100, 200, 400]
    },
    "provider_simulation": {
      "events": [
        {
          "at_attempt": 1,
          "outcome": "success",
          "provider_id": "provider-001"
        }
      ]
    },
    "retry_schedule": {
      "attempts": 3,
      "intervals_ms": [50, 100]
    }
  }
}
```

### Provenance Bundle Serialization

ProvenanceBundle uses canonical JSON for deterministic hashing:

```json
{
  "audit_chain": [
    {
      "decision": "allowed",
      "diagnostics": [],
      "timestamp": "2026-04-10T14:30:00Z"
    }
  ],
  "canonical_bytes_hash": "stu901vwx234stu901vwx234stu901vwx234stu901vwx234stu901vwx234st",
  "canon_confidence": {
    "determinism_guarantees": 0.95,
    "identity_continuity": 1.0,
    "provenance_completeness": 0.85,
    "score": 0.9,
    "trust_factors": []
  },
  "execution_identity_chain": [
    {
      "execution_id": "exec-001",
      "new_identity": "role:admin",
      "reason": "permission_drift",
      "timestamp": "2026-04-10T14:29:55Z"
    }
  ],
  "governance_chain": [],
  "operational_chain": [
    {
      "details": {"attempt": 1},
      "kind": "retry",
      "timestamp": "2026-04-10T14:29:50Z"
    }
  ],
  "ownership_chain": [
    {
      "scope": "execution",
      "timestamp": "2026-04-10T14:30:00Z",
      "transferee": "service@internal"
    }
  ],
  "provider_chain": [
    {
      "outcome": "success",
      "provider_id": "provider-001",
      "reason": "replay_simulated_outcome:success",
      "timestamp": "2026-04-10T14:29:52Z"
    }
  ]
}
```

### Equivalence Report with Hash Metadata

ReplayEquivalenceReport includes both structural comparison and hash verification:

```json
{
  "audit_chain_equal": true,
  "confidence": {
    "determinism_guarantees": 0.92,
    "identity_continuity": 0.98,
    "provenance_completeness": 0.88,
    "score": 0.93,
    "trust_factors": [
      {
        "degradation": 0.02,
        "reason": "minor_timing_variance"
      }
    ]
  },
  "equivalent": true,
  "execution_identity_chain_equal": true,
  "governance_chain_equal": true,
  "mismatches": [],
  "operational_chain_equal": true,
  "original_provenance_hash": "xyz789abc012xyz789abc012xyz789abc012xyz789abc012xyz789abc012xy",
  "provider_chain_equal": true,
  "provenance_hash_equal": true,
  "provenance_json_diff": null,
  "replay_provenance_hash": "xyz789abc012xyz789abc012xyz789abc012xyz789abc012xyz789abc012xy",
  "revision": 1
}
```

---

## Integration with Other Subsystems

### X.5.7 - Governance Metadata

Replay contract integrates with governance metadata through:

- **EffectiveIR hashing** for governance policy immutability
- **ReplayConstraints** in GovernanceEnvelopeIR
- **Determinism requirements** in policy validation

Reference: [Governance Model Spec](../specs/chorais/chorais-governance-model.md)

### X.5.8 - Runtime Governance

Replay contract is invoked by runtime governance through:

- **Policy drift detection** in `evaluate_admissibility_with_replay`
- **Identity-aware evaluation** in `evaluate_admissibility`
- **Permission drift restart** in `restart_from_stasis`
- **Audit record integration** in `RuntimeAdmissibilityEngine`

Reference: [Runtime Admissibility Spec](./runtime-admissibility.md)

### X.5.9 Tests and Validation

Replay contract is validated by:

- **X.5.9.10 Concurrency Tests**: 30 test methods validating deterministic replay under 50-200 concurrent workers
- **X.5.9.9 Golden Tests**: 42 test cases validating canonical replay scenarios
- **Smoke Tests**: 5 rapid determinism checks per test module

Reference: [Test Infrastructure Guide](../guides/test-infrastructure-guide.md)

### Audit Integration

Replay bundles are archived and audited through:

- **Provenance archival** with 7-year retention
- **Hash verification** for compliance reporting
- **Incident response** with forensics capabilities

Reference: [Audit Integration Guide](../guides/audit-integration.md)

---

## Replay Contract Python Implementation

### Core Dataclasses

All types are immutable dataclasses with `frozen=True`:

```python
from dataclasses import dataclass, field
from typing import Optional, List
from datetime import datetime

@dataclass(frozen=True)
class ReplayContext:
    """Immutable replay execution context."""
    effective_ir_hash: str
    rge_hash: str
    scena_snapshot_hash: str
    runtime_identity_envelope_hash: str
    provenance_snapshot_hash: str
    identity_chain: List[IdentityRef]
    simulation_plan: ReplaySimulationPlan

@dataclass(frozen=True)
class ProvenanceBundle:
    """Immutable provenance chain bundle."""
    audit_chain: List[AuditChainEvent]
    provider_chain: List[ProviderSelectionEvent]
    operational_chain: List[OperationalEvent]
    ownership_chain: List[OwnershipEvent]
    execution_identity_chain: List[ExecutionIdentityEvent]
    governance_chain: List[GovernanceEvent]
    canon_confidence: CanonConfidenceScore
    canonical_bytes_hash: str

@dataclass(frozen=True)
class ReplayEquivalenceReport:
    """Immutable replay equivalence validation report."""
    equivalent: bool
    confidence: CanonConfidenceScore
    audit_chain_equal: bool
    provider_chain_equal: bool
    operational_chain_equal: bool
    ownership_chain_equal: bool
    execution_identity_chain_equal: bool
    governance_chain_equal: bool
    provenance_hash_equal: bool
    mismatches: List[ReplayMismatch]
    original_provenance_hash: str
    replay_provenance_hash: str
    provenance_json_diff: Optional[str]
```

### Canonical Hashing

```python
import json
import hashlib
from typing import Any

def canonical_json_bytes(payload: Any) -> bytes:
    """Serialize to canonical JSON bytes (sorted keys, fixed separators)."""
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        default=str,  # Handles datetime and other types
    ).encode("utf-8")

def canonical_hash(payload: Any) -> str:
    """Compute SHA-256 hash of canonical JSON."""
    canonical_bytes = canonical_json_bytes(payload)
    return hashlib.sha256(canonical_bytes).hexdigest()

def hash_provenance_bundle(bundle: ProvenanceBundle) -> str:
    """Hash entire provenance bundle."""
    # Convert to dict, excluding the hash field itself
    bundle_dict = {k: v for k, v in bundle.__dict__.items() 
                   if k != "canonical_bytes_hash"}
    return canonical_hash(bundle_dict)
```

### Replay Invocation

```python
from chorais.runtime.replay_harness import replay_scena
from chorais.runtime.replay_contract import (
    ReplayContext, ProvenanceBundle, ReplayEquivalenceReport
)

# Standard replay invocation
result, provenance, report = replay_scena(
    context=replay_context,
    original_provenance=original_provenance_bundle
)

# Verify equivalence
if report.equivalent:
    print(f"Replay equivalent with confidence {report.confidence.score:.2f}")
else:
    print(f"Mismatch in {report.mismatches[0].domain.name}")
    print(f"Confidence degraded to {report.confidence.score:.2f}")
```

---

## Version History

- **X.5.9.0**: Initial replay contract scaffolding
- **X.5.9.1**: Canon confidence scoring integration
- **X.5.9.2**: Runtime provenance chain implementation
- **X.5.9.3**: Replay harness architecture
- **X.5.9.4**: Deterministic operational simulation
- **X.5.9.5**: Deterministic provider simulation
- **X.5.9.6**: Identity-aware replay semantics
- **X.5.9.7**: Restart and scena-lowering replay semantics
- **X.5.9.8**: Hash metadata wiring and replay equivalence reports
- **X.5.9.11**: Serialization examples, integration details, governance binding

---

## Cross-Version Replay Compatibility Contract (X.5.9.12)

### Schema Version Fields

The following replay artifacts include required schema metadata:

- `ReplayContext.schema_version`
- `ReplayResult.schema_version`
- `ProvenanceBundle.schema_version`

Default schema version:

```python
REPLAY_SCHEMA_VERSION = "1.0.0"
```

### Compatibility Matrix

| Schema Version | Compatible With | Notes |
|----------------|-----------------|-------|
| `1.0.0` | `1.0.x` | Fully compatible |
| `1.1.0` | `1.0.x` | Forward-compatible (optional fields only) |
| `2.0.0` | None | Breaking change boundary |

Compatibility is evaluated by:

```python
is_replay_schema_compatible(source_schema_version, target_schema_version)
```

### Replay Version Negotiation

Replay orchestration must reject incompatible schema pairs before simulation replay:

- emit `ReplayFailure(type=REPLAY_ADMISSIBILITY_FAILURE)` semantics
- add deterministic diagnostic: `replay.admissibility.schema_version_incompatible`
- mark replay as non-equivalent
- force final outcome `failed`
- degrade canon confidence

### Deterministic Failure Surface

Incompatible schema replay returns a deterministic report with:

- `equivalent=False`
- governance-domain mismatch describing schema incompatibility
- confidence score below governance approval threshold

### Version Boundary Tests

Implemented tests:

- compatible replay succeeds: `1.0.x` with `1.0.x`
- incompatible replay fails deterministically: `2.0.0` vs `1.0.0`

Reference:

- `tests/runtime_validation/test_replay_harness_x593.py`
- `tests/runtime_validation/test_replay_contract_x590.py`

## Acceptance Criteria Mapping
- Foundational dataclasses defined: complete
- Invariants and equivalence rules documented: complete
- Canonical serialization and hashing documented: complete
- Ready for X.5.9.7/X.5.9.8 dependency usage: complete
