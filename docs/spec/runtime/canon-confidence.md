# Durable Extraction

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)

Extracted from archive/fugue_docs/specs/runtime/canon-confidence.md.

# Runtime Canon Confidence
Version: X.5.9.1
Status: Implemented

## Purpose
Define Canon Confidence as a first-class governance signal derived from replay evidence.

Canon Confidence quantifies how reproducible and trustworthy a scena execution is using:
- replay result semantics
- provenance completeness
- replay equivalence consistency
- determinism guarantees
- identity continuity
- governance adherence

## Range and Interpretation
- Score range: [0.0, 1.0]
- Higher score means stronger deterministic replay confidence.
- Score is deterministic for identical input contracts.

## Input Contracts
Scoring inputs:
- `ReplayResult`
- `ProvenanceBundle`
- `ReplayEquivalenceReport`

Scoring output:
- `CanonConfidenceScore`

## Factor Model
Current factor weights (sum = 1.0):
- `provenance_completeness`: 0.25
- `replay_equivalence`: 0.25
- `determinism_guarantees`: 0.20
- `identity_continuity`: 0.15
- `governance_adherence`: 0.15

Each factor emits `CanonConfidenceFactor` with:
- key
- weight
- contribution

## Degradation Model
Degradations provide explicit confidence-reduction reasons and impacts, including:
- `missing_provenance_segment:*`
- `replay_mismatch_*`
- `determinism_violation`
- `simulation_fallback_used`
- `replay_admissibility_failure`

Each degradation emits `CanonConfidenceDegradation` with:
- reason
- impact (negative contribution)

Final score is computed as:
- sum(factor contributions) + sum(degradation impacts)
- clamped to [0.0, 1.0]

## Implementation
Implemented in:
- `chorais/runtime/canon_confidence.py`

Core functions:
- `compute_canon_confidence(replay_result, provenance, equivalence) -> CanonConfidenceScore`
- `attach_canon_confidence(...) -> (ReplayEquivalenceReport, ProvenanceBundle)`

Properties:
- pure
- deterministic
- no I/O
- no clock/random dependencies

## Wiring Contract
X.5.9.1 provides score computation and structural wiring helper:
- `ReplayEquivalenceReport.confidence` must carry computed score
- `ProvenanceBundle.canon_confidence` must carry computed score

Behavioral replay harness integration continues in X.5.9.3.

## Testing
Deterministic synthetic tests validate:
- perfect equivalence/provenance -> high score
- missing provenance chains -> degraded score
- governance mismatch -> degraded score
- identity mismatch -> degraded score
- determinism violation -> strongly degraded score
- score wiring into equivalence/provenance surfaces

---

## Detailed Scoring Algorithm

### Factor Calculations

#### Provenance Completeness (0.25 weight)

Measures presence of all provenance chains:

```python
def calculate_provenance_completeness_factor(
	provenance: ProvenanceBundle,
) -> CanonConfidenceFactor:
	"""Calculate provenance completeness factor."""
    
	score = 0.0
	required_chains = 6  # All 6 chain types
	present_chains = 0
    
	# Check all required chains
	chains = [
		("governance", provenance.governance_chain),
		("provider", provenance.provider_chain),
		("operational", provenance.operational_chain),
		("ownership", provenance.ownership_chain),
		("execution_identity", provenance.execution_identity_chain),
		("audit", provenance.audit_chain),
	]
    
	for chain_name, chain_events in chains:
		if chain_events and len(chain_events) > 0:
			present_chains += 1
		else:
			# Missing chain is major degradation
			# (handled separately in degradations)
			pass
    
	# Base score: percentage of chains present
	base_score = present_chains / required_chains
    
	# Quality factor: average chain length
	total_events = sum([len(c) for _, c in chains if c])
	avg_chain_length = total_events / max(present_chains, 1)
    
	# Longer chains (more events) increase confidence
	quality_boost = min(0.2, avg_chain_length * 0.02)
    
	score = min(1.0, base_score + quality_boost)
    
	return CanonConfidenceFactor(
		key="provenance_completeness",
		weight=0.25,
		value=score,
		contribution=score * 0.25,
	)
```

#### Replay Equivalence (0.25 weight)

Measures how closely replay matches original:

```python
def calculate_replay_equivalence_factor(
	report: ReplayEquivalenceReport,
) -> CanonConfidenceFactor:
	"""Calculate replay equivalence factor."""
    
	if report.equivalent and report.provenance_hash_equal:
		# Perfect equivalence
		return CanonConfidenceFactor(
			key="replay_equivalence",
			weight=0.25,
			value=1.0,
			contribution=0.25,
		)
    
	# Count matching chain domains
	matching_domains = 0
	total_domains = 6
    
	matching_domains += 1 if report.governance_chain_equal else 0
	matching_domains += 1 if report.provider_chain_equal else 0
	matching_domains += 1 if report.operational_chain_equal else 0
	matching_domains += 1 if report.ownership_chain_equal else 0
	matching_domains += 1 if report.execution_identity_chain_equal else 0
	matching_domains += 1 if report.audit_chain_equal else 0
    
	# Score is percentage of matching domains
	score = matching_domains / total_domains
    
	# If hashes don't match, slight penalty
	if not report.provenance_hash_equal:
		score *= 0.95
    
	return CanonConfidenceFactor(
		key="replay_equivalence",
		weight=0.25,
		value=score,
		contribution=score * 0.25,
	)
```

#### Determinism Guarantees (0.20 weight)

Measures absence of non-deterministic factors:

```python
def calculate_determinism_guarantees_factor(
	result: ReplayResult,
	provenance: ProvenanceBundle,
) -> CanonConfidenceFactor:
	"""Calculate determinism guarantees factor."""
    
	score = 1.0
    
	# Check for non-deterministic indicators
	nondeterministic_events = []
    
	# Wall-clock or timing-based decisions
	for event in provenance.operational_chain:
		if event.kind in ["stasis_enter", "stasis_exit"]:
			# Stasis timing is deterministic but still timing-based
			pass  # No penalty
    
	# Random failure simulation
	for event in provenance.provider_chain:
		if "random" in event.reason.lower():
			nondeterministic_events.append(event)
    
	# If there are nondeterministic events, degrade score
	if nondeterministic_events:
		score -= 0.1 * len(nondeterministic_events)
    
	# Simulation is NOT a determinism boost.
	# Simulation fallback is a degradation (see Degradation Model:
	# `simulation_fallback_used`, impact -0.05). Using a simulated outcome
	# reduces confidence in determinism guarantees; it never increases it.
	# (Corrected in Batch J.0-REMEDIATION: the former `score += 0.05` boost
	# was removed because the implementation does not apply it and the
	# semantics are contradictory.)
    
	# Check replay divergences
	governance_changes = len([e for e in provenance.governance_chain 
							  if e.decision != "allowed"])
	if governance_changes > 3:
		score -= 0.1  # Many governance changes reduce determinism confidence
    
	return CanonConfidenceFactor(
		key="determinism_guarantees",
		weight=0.20,
		value=max(0.0, score),
		contribution=max(0.0, score * 0.20),
	)
```

#### Identity Continuity (0.15 weight)

Measures stable identity transitions:

```python
def calculate_identity_continuity_factor(
	provenance: ProvenanceBundle,
) -> CanonConfidenceFactor:
	"""Calculate identity continuity factor."""
    
	if not provenance.execution_identity_chain:
		# No identity data is neutral but not ideal
		return CanonConfidenceFactor(
			key="identity_continuity",
			weight=0.15,
			value=0.5,
			contribution=0.075,
		)
    
	score = 1.0
    
	# Expected pattern: 1 initial + 0-2 transitions
	identity_events = len(provenance.execution_identity_chain)
    
	# More than 5 identity changes is unusual
	if identity_events > 5:
		score -= 0.1 * (identity_events - 5)
    
	# Check for unexpected drift reasons
	unexpected_reasons = ["escalation", "override", "emergency"]
	for event in provenance.execution_identity_chain:
		if event.reason in unexpected_reasons:
			score -= 0.05  # Minor penalty for unexpected changes
    
	# Check ownership chain for stability
	ownership_transfers = len(provenance.ownership_chain)
	if ownership_transfers > 3:
		score -= 0.1 * (ownership_transfers - 3)
    
	return CanonConfidenceFactor(
		key="identity_continuity",
		weight=0.15,
		value=max(0.0, score),
		contribution=max(0.0, score * 0.15),
	)
```

#### Governance Adherence (0.15 weight)

Measures compliance with governance policies:

```python
def calculate_governance_adherence_factor(
	provenance: ProvenanceBundle,
) -> CanonConfidenceFactor:
	"""Calculate governance adherence factor."""
    
	if not provenance.governance_chain:
		return CanonConfidenceFactor(
			key="governance_adherence",
			weight=0.15,
			value=0.7,  # Missing governance data lowers score
			contribution=0.105,
		)
    
	score = 1.0
    
	# Check for governance violations
	denied_decisions = [e for e in provenance.governance_chain 
					   if e.decision == "denied"]
	escalated_decisions = [e for e in provenance.governance_chain 
						  if e.decision == "escalated"]
    
	# Each denial or escalation is a violation indicator
	violations = len(denied_decisions) + len(escalated_decisions)
	score -= 0.15 * violations
    
	# Check average confidence in governance decisions
	if provenance.governance_chain:
		avg_confidence = sum([e.confidence for e in provenance.governance_chain]) / len(provenance.governance_chain)
        
		if avg_confidence < 0.8:
			score -= 0.2  # Low governance confidence
		elif avg_confidence < 0.9:
			score -= 0.1  # Moderate governance confidence
    
	return CanonConfidenceFactor(
		key="governance_adherence",
		weight=0.15,
		value=max(0.0, score),
		contribution=max(0.0, score * 0.15),
	)
```

### Degradation Model

Degradations provide explicit reasons for confidence reduction:

```python
@dataclass(frozen=True)
class CanonConfidenceDegradation:
	"""Single confidence degradation with reason and impact."""
	reason: str  # e.g., "missing_provenance_segment:governance"
	impact: float  # Negative contribution to score

def compute_degradations(
	report: Optional[ReplayEquivalenceReport],
	provenance: Optional[ProvenanceBundle],
) -> List[CanonConfidenceDegradation]:
	"""Compute all confidence degradations."""
    
	degradations = []
    
	# Missing provenance segments
	if provenance:
		if not provenance.governance_chain:
			degradations.append(CanonConfidenceDegradation(
				reason="missing_provenance_segment:governance",
				impact=-0.10,
			))
		if not provenance.provider_chain:
			degradations.append(CanonConfidenceDegradation(
				reason="missing_provenance_segment:provider",
				impact=-0.08,
			))
    
	# Replay mismatches
	if report and not report.equivalent:
		mismatch_count = len(report.mismatches)
		if mismatch_count == 1:
			degradations.append(CanonConfidenceDegradation(
				reason=f"replay_mismatch:{report.mismatches[0].domain.name}",
				impact=-0.15,
			))
		else:
			degradations.append(CanonConfidenceDegradation(
				reason=f"replay_mismatches:{mismatch_count}",
				impact=-0.25,
			))
    
	# Hash divergence indicates underlying issue
	if report and not report.provenance_hash_equal:
		degradations.append(CanonConfidenceDegradation(
			reason="provenance_hash_divergence",
			impact=-0.05,
		))
    
	return degradations
```

### Final Score Computation

```python
def compute_canon_confidence(
	replay_result: ReplayResult,
	provenance_bundle: ProvenanceBundle,
	equivalence_report: Optional[ReplayEquivalenceReport],
) -> CanonConfidenceScore:
	"""Compute final canon confidence score."""
    
	# Calculate all factors
	factors = [
		calculate_provenance_completeness_factor(provenance_bundle),
		calculate_replay_equivalence_factor(equivalence_report),
		calculate_determinism_guarantees_factor(replay_result, provenance_bundle),
		calculate_identity_continuity_factor(provenance_bundle),
		calculate_governance_adherence_factor(provenance_bundle),
	]
    
	# Sum factor contributions
	base_score = sum([f.contribution for f in factors])
    
	# Apply degradations
	degradations = compute_degradations(equivalence_report, provenance_bundle)
	degradation_impact = sum([d.impact for d in degradations])
    
	# Final score
	final_score = base_score + degradation_impact
	final_score = max(0.0, min(1.0, final_score))  # Clamp to [0, 1]
    
	return CanonConfidenceScore(
		score=final_score,
		provenance_completeness=factors[0].value,
		replay_equivalence=factors[1].value,
		determinism_guarantees=factors[2].value,
		identity_continuity=factors[3].value,
		governance_adherence=factors[4].value,
		factors=factors,
		degradations=degradations,
	)
```

---

## Integration Examples

### Using Confidence in Governance Decisions

```python
def should_approve_execution(confidence: CanonConfidenceScore) -> bool:
	"""Decide whether to approve execution based on confidence."""
    
	# Hard requirement: minimum 0.70 confidence
	if confidence.score < 0.70:
		return False
    
	# Additional checks for critical operations
	if confidence.score < 0.85:
		# Manual escalation required
		return False
    
	# Score >= 0.85: approve
	return True
```

### Confidence-Based Incident Response

```python
def incident_response_priority(confidence: CanonConfidenceScore) -> str:
	"""Determine incident response priority."""
    
	if confidence.score >= 0.95:
		return "LOW"  # High confidence, likely safe
	elif confidence.score >= 0.85:
		return "MEDIUM"  # Good confidence, worth investigating
	elif confidence.score >= 0.70:
		return "HIGH"  # Moderate confidence, requires investigation
	else:
		return "CRITICAL"  # Low confidence, requires immediate action
```

### Audit Reporting with Confidence

```python
def generate_audit_report(execution_record):
	"""Generate audit report with confidence breakdown."""
    
	confidence = execution_record.provenance_bundle.canon_confidence
    
	report = {
		"execution_id": execution_record.id,
		"confidence": {
			"overall_score": confidence.score,
			"provenance_completeness": confidence.provenance_completeness,
			"replay_equivalence": confidence.replay_equivalence,
			"determinism_guarantees": confidence.determinism_guarantees,
			"identity_continuity": confidence.identity_continuity,
			"governance_adherence": confidence.governance_adherence,
		},
		"degradations": [
			{"reason": d.reason, "impact": d.impact}
			for d in confidence.degradations
		],
		"trustworthy": confidence.score >= 0.85,
	}
    
	return report
```

---

## Version History

- **X.5.9.1**: Initial canon confidence framework
- **X.5.9.11**: Detailed scoring algorithm, factor calculations, degradation model, integration examples

---

## Confidence Model Versioning and Regression Policy (X.5.9.12)

### Version Field

Canon Confidence includes explicit model-version metadata:

```python
confidence_model_version: str  # e.g. "1.0.0"
```

Runtime default:

```python
CONFIDENCE_MODEL_VERSION = "1.0.0"
```

### Delta Policy

When confidence scores are compared across model versions:

- If delta $> 0.05$: governance review required
- If delta $> 0.10$: automatic rejection

Policy helpers:

- `confidence_delta(previous, current)`
- `confidence_delta_policy_outcome(previous, current)`

Policy outcomes:

- `allow`
- `review_required`
- `reject`

### Regression Guardrails

Cross-version confidence migration must be evaluated in CI for replay baselines:

1. compute score under old model version
2. compute score under candidate model version
3. apply delta policy
4. require governance review/rejection when threshold is exceeded

### Migration Tests

Implemented tests:

- confidence-model version field wiring
- review-required delta path (`0.07`)
- reject delta path (`0.15`)

Reference:

- `tests/runtime_validation/test_canon_confidence_x591.py`


---
Archival remainder: archive/fugue_docs/specs/runtime/canon-confidence.md
