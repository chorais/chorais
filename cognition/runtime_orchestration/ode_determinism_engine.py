"""ODE Determinism Engine - Multi-cycle determinism scoring and certification."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import uuid
from datetime import datetime
import json
from cognition.runtime_orchestration.ode_determinism_model import (
    DeterminismScore, DeterminismEnvelope, DeterminismInvariant, DeterminismModelValidator
)
from cognition.runtime_orchestration.ode_drift_quantifier import (
    ODEDriftQuantifier, DriftQuantification
)
from cognition.runtime_orchestration.ode_invariant_engine import (
    ODEInvariantEngine, InvariantViolation
)


@dataclass
class DeterminismGateResult:
    """Result of determinism gate evaluation."""
    gate_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    gate_type: str = ""
    passed: bool = True
    reason: str = ""
    severity: str = "low"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "gate_id": self.gate_id,
            "gate_type": self.gate_type,
            "passed": self.passed,
            "reason": self.reason,
            "severity": self.severity,
            "timestamp": self.timestamp,
        }


@dataclass
class ExecutionSessionDeterminism:
    """Determinism tracking for execution session."""
    execution_id: str = ""
    cycle_count: int = 0
    average_determinism: float = 0.0
    min_determinism: float = 1.0
    max_determinism: float = 0.0
    determinism_trend: str = "stable"
    gate_failures: int = 0
    invariant_violations: int = 0
    certified: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "cycle_count": self.cycle_count,
            "average_determinism": self.average_determinism,
            "min_determinism": self.min_determinism,
            "max_determinism": self.max_determinism,
            "determinism_trend": self.determinism_trend,
            "gate_failures": self.gate_failures,
            "invariant_violations": self.invariant_violations,
            "certified": self.certified,
            "timestamp": self.timestamp,
        }


class ODEDeterminismEngine:
    """Multi-cycle determinism scoring and gate evaluation."""
    
    def __init__(self):
        """Initialize determinism engine."""
        self.determinism_scores: List[DeterminismScore] = []
        self.drift_quantifier = ODEDriftQuantifier()
        self.invariant_engine = ODEInvariantEngine()
        self.gate_results: List[DeterminismGateResult] = []
        self.current_session = None
    
    def score_cycle_determinism(self, cycle_index: int, routing_score: float, 
                               scheduling_score: float, envelope_score: float,
                               replay_alignment_score: float, drift_score: float) -> DeterminismScore:
        """Score determinism for a single cycle."""
        # Aggregate scores
        determinism_score = (routing_score + scheduling_score + envelope_score + 
                            replay_alignment_score + drift_score) / 5.0
        
        score = DeterminismScore(
            cycle_index=cycle_index,
            determinism_score=determinism_score,
            routing_score=routing_score,
            scheduling_score=scheduling_score,
            envelope_score=envelope_score,
            replay_alignment_score=replay_alignment_score,
            drift_score=drift_score,
        )
        
        self.determinism_scores.append(score)
        return score
    
    def score_replay_alignment(self, replay_enabled: bool, aligned_cycles: int, 
                             total_cycles: int) -> float:
        """Score replay alignment."""
        if not replay_enabled:
            return 1.0
        
        if total_cycles == 0:
            return 1.0
        
        return aligned_cycles / total_cycles
    
    def score_drift(self, drifts: List[DriftQuantification]) -> float:
        """Score drift impact on determinism."""
        if not drifts:
            return 1.0
        
        # Penalty for each drift
        penalty = 0.0
        for drift in drifts:
            if drift.severity == "critical":
                penalty += 0.5
            elif drift.severity == "high":
                penalty += 0.3
            elif drift.severity == "medium":
                penalty += 0.1
            else:
                penalty += 0.05
        
        return max(0.0, 1.0 - penalty)
    
    def evaluate_determinism_score_gate(self, score: float, threshold: float, 
                                       cycle_index: int) -> DeterminismGateResult:
        """Evaluate determinism score gate."""
        passed = score >= threshold
        result = DeterminismGateResult(
            gate_type="determinism_score_gate",
            passed=passed,
            reason=f"Score {score:.2f} {'>' if passed else '<'} threshold {threshold}",
            severity="critical" if not passed else "low",
        )
        self.gate_results.append(result)
        return result
    
    def evaluate_replay_alignment_gate(self, alignment: float, threshold: float,
                                      cycle_index: int) -> DeterminismGateResult:
        """Evaluate replay alignment gate."""
        passed = alignment >= threshold
        result = DeterminismGateResult(
            gate_type="replay_alignment_gate",
            passed=passed,
            reason=f"Alignment {alignment:.2f} {'>' if passed else '<'} threshold {threshold}",
            severity="high" if not passed else "low",
        )
        self.gate_results.append(result)
        return result
    
    def evaluate_drift_gate(self, drifts: List[DriftQuantification],
                           cycle_index: int) -> DeterminismGateResult:
        """Evaluate drift severity gate."""
        critical_drifts = [d for d in drifts if d.severity == "critical"]
        passed = len(critical_drifts) == 0
        
        result = DeterminismGateResult(
            gate_type="drift_gate",
            passed=passed,
            reason=f"Critical drifts: {len(critical_drifts)}",
            severity="critical" if not passed else "low",
        )
        self.gate_results.append(result)
        return result
    
    def evaluate_invariant_gate(self, violations: List[InvariantViolation],
                               cycle_index: int) -> DeterminismGateResult:
        """Evaluate invariant violation gate."""
        blocking_violations = [v for v in violations if v.blocking]
        passed = len(blocking_violations) == 0
        
        result = DeterminismGateResult(
            gate_type="invariant_gate",
            passed=passed,
            reason=f"Blocking violations: {len(blocking_violations)}",
            severity="critical" if not passed else "low",
        )
        self.gate_results.append(result)
        return result
    
    def evaluate_envelope_gate(self, envelope_hash: str, baseline_hash: str,
                              cycle_index: int) -> DeterminismGateResult:
        """Evaluate envelope consistency gate."""
        passed = envelope_hash == baseline_hash
        
        result = DeterminismGateResult(
            gate_type="envelope_gate",
            passed=passed,
            reason="Envelope hash matches baseline" if passed else "Envelope hash mismatch",
            severity="critical" if not passed else "low",
        )
        self.gate_results.append(result)
        return result
    
    def evaluate_all_gates(self, determinism_score: float, replay_alignment: float,
                          drifts: List[DriftQuantification], violations: List[InvariantViolation],
                          envelope_hash: str, baseline_hash: str, cycle_index: int) -> Tuple[bool, List[DeterminismGateResult]]:
        """Evaluate all determinism gates."""
        results = []
        
        # Gate 1: Determinism score
        r1 = self.evaluate_determinism_score_gate(determinism_score, 0.80, cycle_index)
        results.append(r1)
        
        # Gate 2: Replay alignment
        r2 = self.evaluate_replay_alignment_gate(replay_alignment, 0.90, cycle_index)
        results.append(r2)
        
        # Gate 3: Drift
        r3 = self.evaluate_drift_gate(drifts, cycle_index)
        results.append(r3)
        
        # Gate 4: Invariant
        r4 = self.evaluate_invariant_gate(violations, cycle_index)
        results.append(r4)
        
        # Gate 5: Envelope
        r5 = self.evaluate_envelope_gate(envelope_hash, baseline_hash, cycle_index)
        results.append(r5)
        
        # All gates must pass
        all_passed = all(r.passed for r in results)
        
        return all_passed, results
    
    def compute_session_determinism(self, execution_id: str) -> ExecutionSessionDeterminism:
        """Compute determinism metrics for execution session."""
        if not self.determinism_scores:
            session = ExecutionSessionDeterminism(execution_id=execution_id)
            self.current_session = session
            return session
        
        scores = [s.determinism_score for s in self.determinism_scores]
        average = sum(scores) / len(scores)
        min_score = min(scores)
        max_score = max(scores)
        
        # Determine trend
        if len(scores) > 1:
            recent_avg = sum(scores[-3:]) / min(3, len(scores))
            if recent_avg > average + 0.05:
                trend = "improving"
            elif recent_avg < average - 0.05:
                trend = "degrading"
            else:
                trend = "stable"
        else:
            trend = "stable"
        
        gate_failures = len([r for r in self.gate_results if not r.passed])
        invariant_violations = len(self.invariant_engine.invariant_log.entries)
        certified = average >= 0.95 and gate_failures == 0 and invariant_violations == 0
        
        session = ExecutionSessionDeterminism(
            execution_id=execution_id,
            cycle_count=len(self.determinism_scores),
            average_determinism=average,
            min_determinism=min_score,
            max_determinism=max_score,
            determinism_trend=trend,
            gate_failures=gate_failures,
            invariant_violations=invariant_violations,
            certified=certified,
        )
        
        self.current_session = session
        return session


class ODEDeterminismEngineValidator:
    """Validator for determinism engine."""
    
    @staticmethod
    def validate_gate_result(result: DeterminismGateResult) -> tuple:
        """Validate gate result."""
        if not result.gate_type:
            return False, "Gate type required"
        return True, None
    
    @staticmethod
    def validate_session_determinism(session: ExecutionSessionDeterminism) -> tuple:
        """Validate session determinism."""
        if session.cycle_count < 0:
            return False, "Negative cycle count"
        if not 0.0 <= session.average_determinism <= 1.0:
            return False, f"Invalid average determinism: {session.average_determinism}"
        return True, None
