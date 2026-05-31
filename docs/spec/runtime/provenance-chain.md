# Runtime Provenance Chain

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.9.8
Status: Implemented

## Purpose
Define a canonical, deterministic, serializable provenance chain that explains runtime behavior and supports replay, confidence scoring, and audit review.

## Chain Types
Implemented in [chorais/runtime/replay_contract.py](chorais/runtime/replay_contract.py):
- GovernanceDecisionChain
- OperationalEventChain
- RestartEventChain
- LoweringEventChain
- ProviderSelectionChain
- IdentityChain

## Runtime Capture Wiring
Implemented in [chorais/runtime/provenance_chain.py](chorais/runtime/provenance_chain.py):
- build_provenance_bundle_from_audit(audit_record, diagnostics, final_outcome)
- compare_provenance_bundles(original, replay, prior_report)

Runtime integration in [chorais/runtime/admissibility.py](chorais/runtime/admissibility.py):
- RuntimeAdmissibilityEngine keeps last_provenance_bundle synchronized with last_audit_record.
- Provenance refresh occurs after admissibility evaluation, restart, ownership transfer, and lowering updates.
- Runtime audit surfaces now include provenance hash snapshots for deterministic audit/replay reconciliation.

## Emission Mapping
GovernanceDecisionChain stages:
- admissibility_step_1
- admissibility_step_2
- ceiling_eval
- provider_capability
- restart_decision
- lowering_decision
- drift_decision

OperationalEventChain kinds:
- retry
- backoff
- stasis_enter
- stasis_exit
- provider_outage

RestartEventChain events:
- restart_triggered
- authorization_level_changed derived from restart authorization failure diagnostics

LoweringEventChain events:
- scena_lowering_detected

ProviderSelectionChain events:
- provider_selected runtime event
- fallback to provider selection record when provider_selected event is absent

IdentityChain events:
- initiator identity from runtime identity envelope
- initial ownership event at execution start
- ownership transfer and execution identity transitions

## Serialization and Hashing
Implemented in [chorais/runtime/replay_contract.py](chorais/runtime/replay_contract.py):
- serialize_provenance_bundle(bundle)
- deserialize_provenance_bundle(data)
- hash_provenance_bundle(bundle)

Hashing uses canonical JSON SHA-256 rules shared with X.5.9.0.

X.5.9.8 equivalence integration:
- compare_provenance_bundles computes canonical hashes for original and replay bundles.
- ReplayEquivalenceReport carries original/replay hash values and boolean equality.
- Hash divergence is surfaced as deterministic audit-domain mismatch evidence.

## Replay and Canon Confidence
Replay provenance comparison:
- compare_provenance_bundles extends ReplayEquivalenceReport with provenance mismatches.

Identity equivalence rules (X.5.9.6):
- initiator identity must match exactly
- ownership event count and order must match
- execution identity event count and order must match
- ownership and execution event payload fields (identity values, scope, reason, timestamp) must match
- identity mismatch produces `ReplayMismatch(domain=IDENTITY_CHAIN)`

Identity drift replay behavior:
- replay reconstructs identity state from `ReplayContext.identity_chain`
- permission drift scenarios trigger restart replay checks
- lowered + permission drift scenarios trigger lowering replay checks
- restart authorization level changes are surfaced deterministically in replay diagnostics and governance decisions

Restart/lowering equivalence rules (X.5.9.7):
- RestartEventChain:
	- event count must match
	- event ordering/timestamps/reasons/details must match
	- `authorization_level_changed` decision flag must match
- LoweringEventChain:
	- event count must match
	- event ordering/timestamps/reasons must match
	- `from_level` and `to_level` transitions must match

Mismatch mapping:
- lifecycle ordering or payload mismatch -> `ReplayMismatchDomain.OPERATIONAL_SEQUENCE`
- lifecycle decision mismatch (`authorization_level_changed`, lowering level transitions) -> `ReplayMismatchDomain.GOVERNANCE_DECISION`

Canon confidence usage:
- compute_canon_confidence consumes provenance completeness and equivalence mismatches.
- attach_canon_confidence wires the computed score to both equivalence and provenance.
- missing identity events and identity-chain mismatches reduce confidence deterministically.

## Audit and Governance Value
The provenance bundle provides a single deterministic artifact for:
- incident response
- governance postmortems
- deterministic replay audits
- confidence scoring traceability

---

## Detailed Chain Semantics

### Governance Decision Chain

Captures all governance policy evaluations:

```python
@dataclass(frozen=True)
class GovernanceChainEvent:
		"""Single governance decision event."""
		stage: str  # e.g., "admissibility_step_1", "ceiling_eval", "provider_capability"
		timestamp: str  # UTC ISO format
		decision: str  # "allowed", "denied", "escalated"
		diagnostics: List[str]  # Policy violation details
		confidence: float  # Confidence in decision (0.0-1.0)
```

Example governance chain:

```json
{
	"governance_chain": [
		{
			"confidence": 1.0,
			"decision": "allowed",
			"diagnostics": [],
			"stage": "admissibility_step_1",
			"timestamp": "2026-04-10T14:30:00Z"
		},
		{
			"confidence": 0.95,
			"decision": "allowed",
			"diagnostics": ["ceiling_limit_approaching"],
			"stage": "ceiling_eval",
			"timestamp": "2026-04-10T14:30:01Z"
		},
		{
			"confidence": 1.0,
			"decision": "allowed",
			"diagnostics": [],
			"stage": "provider_capability",
			"timestamp": "2026-04-10T14:30:02Z"
		}
	]
}
```

### Provider Selection Chain

Captures all provider interactions (simulated in replay):

```python
@dataclass(frozen=True)
class ProviderSelectionEvent:
		"""Single provider selection and outcome."""
		timestamp: str  # UTC ISO format
		provider_id: str  # Provider identifier
		attempt: int  # Attempt number (1-indexed)
		outcome: str  # "success", "transient_failure", "rate_limit", "permanent_failure"
		reason: str  # "provider_selected", "fallback", "replay_simulated_outcome:success", etc.
		latency_ms: Optional[int]  # Response time (None in replay)
```

Example provider chain:

```json
{
	"provider_chain": [
		{
			"attempt": 1,
			"latency_ms": null,
			"outcome": "transient_failure",
			"provider_id": "provider-001",
			"reason": "replay_simulated_outcome:transient_failure",
			"timestamp": "2026-04-10T14:30:02Z"
		},
		{
			"attempt": 2,
			"latency_ms": null,
			"outcome": "success",
			"provider_id": "provider-001",
			"reason": "replay_simulated_outcome:success",
			"timestamp": "2026-04-10T14:30:03Z"
		}
	]
}
```

### Operational Event Chain

Captures retry, backoff, and stasis behavior:

```python
@dataclass(frozen=True)
class OperationalEvent:
		"""Single operational control event."""
		timestamp: str  # UTC ISO format
		kind: str  # "retry", "backoff", "stasis_enter", "stasis_exit", "provider_outage"
		details: dict  # Context-specific details
```

Details structure by kind:

```json
{
	"operational_chain": [
		{
			"details": {"attempt": 1},
			"kind": "retry",
			"timestamp": "2026-04-10T14:30:02Z"
		},
		{
			"details": {"delay_ms": 100},
			"kind": "backoff",
			"timestamp": "2026-04-10T14:30:02.1Z"
		},
		{
			"details": {"window_id": "stasis-001"},
			"kind": "stasis_enter",
			"timestamp": "2026-04-10T14:30:03Z"
		},
		{
			"details": {"window_id": "stasis-001"},
			"kind": "stasis_exit",
			"timestamp": "2026-04-10T14:30:05Z"
		}
	]
}
```

### Identity Chain

Captures ownership and execution identity transitions:

```python
@dataclass(frozen=True)
class OwnershipEvent:
		"""Ownership transfer event."""
		timestamp: str  # UTC ISO format
		scope: str  # "execution", "data", "capability"
		transferee: str  # New owner identity
		reason: str  # Transfer reason

@dataclass(frozen=True)
class ExecutionIdentityEvent:
		"""Execution identity change event."""
		timestamp: str  # UTC ISO format
		execution_id: str  # Execution identifier
		new_identity: str  # New identity (e.g., "role:admin")
		reason: str  # Change reason (e.g., "permission_drift", "escalation")
```

Example identity chain:

```json
{
	"audit_chain": [{"decision": "allowed", ...}],
	"execution_identity_chain": [
		{
			"execution_id": "exec-001",
			"new_identity": "role:viewer",
			"reason": "initial_binding",
			"timestamp": "2026-04-10T14:30:00Z"
		},
		{
			"execution_id": "exec-001",
			"new_identity": "role:editor",
			"reason": "permission_drift",
			"timestamp": "2026-04-10T14:30:30Z"
		}
	],
	"ownership_chain": [
		{
			"reason": "execution_start",
			"scope": "execution",
			"timestamp": "2026-04-10T14:30:00Z",
			"transferee": "user@example.com"
		},
		{
			"reason": "escalation",
			"scope": "execution",
			"timestamp": "2026-04-10T14:30:30Z",
			"transferee": "admin@example.com"
		}
	]
}
```

---

## Forensics Patterns

### Finding Provider Failures

Locate provider issues in incident investigation:

```python
def find_provider_failures(bundle: ProvenanceBundle) -> List[dict]:
		"""Find all provider failures in provenance."""
		failures = []
		for event in bundle.provider_chain:
				if event.outcome in ["transient_failure", "rate_limit", "permanent_failure"]:
						failures.append({
								"provider": event.provider_id,
								"outcome": event.outcome,
								"attempt": event.attempt,
								"timestamp": event.timestamp,
						})
		return failures

def analyze_retry_behavior(bundle: ProvenanceBundle) -> dict:
		"""Analyze retry and backoff behavior."""
		retries = [e for e in bundle.operational_chain if e.kind == "retry"]
		backoffs = [e for e in bundle.operational_chain if e.kind == "backoff"]
    
		return {
				"retry_count": len(retries),
				"backoff_count": len(backoffs),
				"total_delay_ms": sum([
						int(e.details.get("delay_ms", 0)) for e in backoffs
				]),
		}
```

### Governance Decision Audit Trail

Trace all governance decisions in execution:

```python
def audit_governance_decisions(bundle: ProvenanceBundle) -> dict:
		"""Audit all governance decisions."""
		decisions = {
				"admissibility_checks": 0,
				"denials": [],
				"escalations": [],
				"confidence_degradations": [],
		}
    
		for event in bundle.governance_chain:
				if event.stage == "admissibility_step_1":
						decisions["admissibility_checks"] += 1
        
				if event.decision == "denied":
						decisions["denials"].append({
								"stage": event.stage,
								"diagnostics": event.diagnostics,
								"timestamp": event.timestamp,
						})
        
				if event.decision == "escalated":
						decisions["escalations"].append({
								"stage": event.stage,
								"timestamp": event.timestamp,
						})
        
				if event.confidence < 0.9:
						decisions["confidence_degradations"].append({
								"stage": event.stage,
								"confidence": event.confidence,
						})
    
		return decisions
```

### Identity Drift Detection

Identify unexpected identity changes:

```python
def detect_identity_drift(bundle: ProvenanceBundle) -> List[dict]:
		"""Detect unexpected identity transitions."""
		drift_events = []
    
		for event in bundle.execution_identity_chain:
				if event.reason in ["permission_drift", "escalation", "demotion"]:
						drift_events.append({
								"timestamp": event.timestamp,
								"from_identity": "unknown",  # Would need prior event
								"to_identity": event.new_identity,
								"reason": event.reason,
						})
    
		for event in bundle.ownership_chain:
				if event.reason in ["escalation", "override"]:
						drift_events.append({
								"timestamp": event.timestamp,
								"scope": event.scope,
								"new_owner": event.transferee,
								"reason": event.reason,
						})
    
		return drift_events
```

### Replay Equivalence Forensics

Analyze why replay diverged:

```python
def analyze_replay_divergence(
		original: ProvenanceBundle,
		replay: ProvenanceBundle,
		report: ReplayEquivalenceReport,
) -> dict:
		"""Analyze why replay diverged from original."""
    
		analysis = {
				"equivalent": report.equivalent,
				"confidence": report.confidence.score,
				"divergences": [],
		}
    
		# Governance divergence
		if not report.governance_chain_equal:
				analysis["divergences"].append({
						"domain": "governance",
						"original_events": len(original.governance_chain),
						"replay_events": len(replay.governance_chain),
				})
    
		# Provider divergence
		if not report.provider_chain_equal:
				analysis["divergences"].append({
						"domain": "provider",
						"original_outcomes": [e.outcome for e in original.provider_chain],
						"replay_outcomes": [e.outcome for e in replay.provider_chain],
				})
    
		# Identity divergence
		if not report.execution_identity_chain_equal:
				analysis["divergences"].append({
						"domain": "identity",
						"original_transitions": len(original.execution_identity_chain),
						"replay_transitions": len(replay.execution_identity_chain),
				})
    
		return analysis
```

---

## Integration with Audit Storage

Provenance bundles are stored with audit records:

```python
class AuditRecord:
		"""Runtime audit record with provenance."""
    
		execution_id: str
		timestamp: datetime
		decision: str  # "allowed", "denied", "escalated"
    
		# Linked provenance
		provenance_bundle: ProvenanceBundle
		provenance_bundle_hash: str
    
		@property
		def can_replay(self) -> bool:
				"""Check if this execution can be replayed."""
				return (
						self.provenance_bundle is not None
						and self.provenance_bundle.canon_confidence.score >= 0.85
				)
    
		def verify_integrity(self) -> bool:
				"""Verify provenance hasn't been tampered with."""
				computed_hash = hash_provenance_bundle(self.provenance_bundle)
				return computed_hash == self.provenance_bundle_hash
```

---

## Version History

- **X.5.9.2**: Initial provenance chain specification
- **X.5.9.6**: Identity chain integration
- **X.5.9.7**: Restart and lowering event chains
- **X.5.9.11**: Chain semantics details, forensics patterns, audit integration examples
