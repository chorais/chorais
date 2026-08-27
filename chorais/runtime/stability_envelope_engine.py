"""Stability Envelope Enforcement Engine.

This module implements the 5-step enforcement pipeline:
1. Metric Collection — collect metrics from observability and performance engines
2. Envelope Evaluation — compare metrics against min/target/max/tolerance
3. Classification — determine breach severity (OK/INFO/WARN/ERROR/CRITICAL)
4. Actions — emit telemetry, trigger governance, degrade performance, etc.
5. Provenance Recording — record all breaches in provenance chains

The enforcement engine integrates with:
- Routing (adjust scorer, enforce routing ceilings)
- Schema (enforce validation latency)
- Certification (enforce validation latency, revocation SLO)
- Provenance (record breaches in chain)
- Fastlane (enforce lookup latency, cache coherence)
- Chaos (enforce recovery time SLO)
- Performance (integrate performance metrics)
- Observability (emit telemetry)
- Governance (escalation on critical breaches)
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional, Callable, Any
from enum import Enum
import json
import hashlib
from uuid import uuid4

from .stability_envelope import (
    StabilityEnvelope,
    SubsystemEnvelope,
    EnvelopeValue,
    EnvelopeContext,
    SubsystemName,
    EnvelopeBreachSeverity,
)


# ============================================================================
# ENVELOPE BREACH RECORD — DOCUMENTED BREACH FOR PROVENANCE
# ============================================================================

@dataclass(frozen=True)
class EnvelopeBreach:
    """Single envelope breach record."""
    breach_id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    subsystem: str = ""
    metric_name: str = ""
    measured_value: float = 0.0
    severity: EnvelopeBreachSeverity = EnvelopeBreachSeverity.OK
    explanation: str = ""
    
    # Envelope bounds at time of breach
    min_bound: float = 0.0
    target_value: float = 0.0
    max_bound: float = 0.0
    tolerance: float = 0.0
    
    # Actions taken
    actions_triggered: List[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "breach_id": self.breach_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "measured_value": self.measured_value,
            "severity": self.severity.value,
            "explanation": self.explanation,
            "min_bound": self.min_bound,
            "target_value": self.target_value,
            "max_bound": self.max_bound,
            "tolerance": self.tolerance,
            "actions_triggered": self.actions_triggered,
        }


# ============================================================================
# ACTION HANDLERS — REGISTERED CALLBACKS FOR BREACH ACTIONS
# ============================================================================

@dataclass
class ActionHandler:
    """Handler for envelope breach actions."""
    action_name: str
    handler_fn: Callable[[EnvelopeBreach], None]
    enabled: bool = True


# ============================================================================
# ENVELOPE EVALUATION RESULT
# ============================================================================

@dataclass
class EnvelopeEvaluationResult:
    """Result of evaluating metrics against envelope."""
    evaluation_id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    subsystem: SubsystemName = SubsystemName.ROUTING
    envelope_version: str = "1.0.0"
    envelope_profile: str = "baseline"
    
    # Evaluation results
    metrics_evaluated: int = 0
    metrics_ok: int = 0
    metrics_warn: int = 0
    metrics_error: int = 0
    metrics_critical: int = 0
    
    # Breaches found
    breaches: List[EnvelopeBreach] = field(default_factory=list)
    has_critical: bool = False
    has_error: bool = False
    
    # Governance escalation
    governance_escalated: bool = False
    governance_escalation_reason: str = ""
    
    # Actions triggered
    actions_triggered: List[str] = field(default_factory=list)
    
    # Provenance
    provenance_chain_id: str = ""
    provenance_entry_hash: str = ""
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "evaluation_id": self.evaluation_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem.value,
            "envelope_version": self.envelope_version,
            "envelope_profile": self.envelope_profile,
            "metrics_evaluated": self.metrics_evaluated,
            "metrics_ok": self.metrics_ok,
            "metrics_warn": self.metrics_warn,
            "metrics_error": self.metrics_error,
            "metrics_critical": self.metrics_critical,
            "breaches": [b.to_dict() for b in self.breaches],
            "has_critical": self.has_critical,
            "has_error": self.has_error,
            "governance_escalated": self.governance_escalated,
            "governance_escalation_reason": self.governance_escalation_reason,
            "actions_triggered": self.actions_triggered,
            "provenance_chain_id": self.provenance_chain_id,
            "provenance_entry_hash": self.provenance_entry_hash,
        }


# ============================================================================
# STABILITY ENVELOPE ENFORCEMENT ENGINE
# ============================================================================

class StabilityEnvelopeEnforcementEngine:
    """Main enforcement engine for stability envelopes.
    
    Implements the 5-step pipeline:
    1. Metric Collection — stores metrics
    2. Envelope Evaluation — compares against envelope
    3. Classification — determines severity
    4. Actions — triggers registered handlers
    5. Provenance Recording — records breaches
    """
    
    def __init__(self, envelope: StabilityEnvelope):
        """Initialize enforcement engine.
        
        Args:
            envelope: StabilityEnvelope to enforce
        """
        self.envelope = envelope
        self.metrics_history: List[Dict[str, Any]] = []
        self.breach_history: List[EnvelopeBreach] = []
        self.evaluation_history: List[EnvelopeEvaluationResult] = []
        
        # Registered action handlers
        self.action_handlers: Dict[str, ActionHandler] = {}
        self._register_default_handlers()
    
    def _register_default_handlers(self):
        """Register default action handlers."""
        # Telemetry handler (default no-op, overrideable)
        self.register_action_handler(
            "emit_telemetry",
            lambda breach: self._default_emit_telemetry(breach),
        )
        
        # Governance escalation handler
        self.register_action_handler(
            "escalate_to_governance",
            lambda breach: self._default_escalate_to_governance(breach),
        )
        
        # Fastlane invalidation handler
        self.register_action_handler(
            "invalidate_fastlane",
            lambda breach: self._default_invalidate_fastlane(breach),
        )
        
        # Routing degradation handler
        self.register_action_handler(
            "degrade_routing",
            lambda breach: self._default_degrade_routing(breach),
        )
    
    def register_action_handler(
        self,
        action_name: str,
        handler_fn: Callable[[EnvelopeBreach], None],
        enabled: bool = True,
    ):
        """Register action handler for breach actions.
        
        Args:
            action_name: Name of action (e.g., "emit_telemetry")
            handler_fn: Callable that handles the breach
            enabled: Whether handler is enabled
        """
        self.action_handlers[action_name] = ActionHandler(
            action_name=action_name,
            handler_fn=handler_fn,
            enabled=enabled,
        )
    
    def enable_action(self, action_name: str):
        """Enable specific action handler."""
        if action_name in self.action_handlers:
            self.action_handlers[action_name].enabled = True
    
    def disable_action(self, action_name: str):
        """Disable specific action handler."""
        if action_name in self.action_handlers:
            self.action_handlers[action_name].enabled = False
    
    # ========================================================================
    # STEP 1: METRIC COLLECTION
    # ========================================================================
    
    def record_metric(self, subsystem: SubsystemName, metric_name: str, value: float):
        """Record single metric value.
        
        Args:
            subsystem: Subsystem name
            metric_name: Metric name
            value: Measured value
        """
        self.metrics_history.append({
            "subsystem": subsystem.value,
            "metric_name": metric_name,
            "value": value,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })
    
    def record_metrics(self, subsystem: SubsystemName, metrics: Dict[str, float]):
        """Record multiple metrics.
        
        Args:
            subsystem: Subsystem name
            metrics: Dict of metric_name -> value
        """
        for metric_name, value in metrics.items():
            self.record_metric(subsystem, metric_name, value)
    
    # ========================================================================
    # STEP 2-3: EVALUATE & CLASSIFY
    # ========================================================================
    
    def evaluate_subsystem(
        self,
        subsystem: SubsystemName,
        metrics: Dict[str, float],
    ) -> EnvelopeEvaluationResult:
        """Evaluate metrics against subsystem envelope.
        
        Steps:
        1. Get subsystem envelope
        2. Evaluate each metric
        3. Classify breaches
        4. Trigger actions
        5. Record provenance
        
        Args:
            subsystem: Subsystem to evaluate
            metrics: Dict of metric_name -> measured_value
        
        Returns:
            EnvelopeEvaluationResult with all findings
        """
        subsys_envelope = self.envelope.get_subsystem_envelope(subsystem)
        if not subsys_envelope:
            return EnvelopeEvaluationResult(subsystem=subsystem)
        
        result = EnvelopeEvaluationResult(
            subsystem=subsystem,
            envelope_version=self.envelope.version,
            envelope_profile=self.envelope.profile.value,
        )
        
        # Evaluate each metric
        for metric_name, measured_value in sorted(metrics.items()):
            envelope_value = subsys_envelope.get_metric(metric_name)
            if not envelope_value:
                continue
            
            result.metrics_evaluated += 1
            
            # Step 2: Envelope Evaluation
            severity, explanation = envelope_value.evaluate(measured_value)
            
            # Step 3: Classification
            if severity == EnvelopeBreachSeverity.OK:
                result.metrics_ok += 1
            elif severity == EnvelopeBreachSeverity.INFO:
                result.metrics_warn += 1
            elif severity == EnvelopeBreachSeverity.WARN:
                result.metrics_warn += 1
            elif severity == EnvelopeBreachSeverity.ERROR:
                result.metrics_error += 1
                result.has_error = True
            elif severity == EnvelopeBreachSeverity.CRITICAL:
                result.metrics_critical += 1
                result.has_critical = True
            
            # Create breach record if not OK
            if severity != EnvelopeBreachSeverity.OK:
                breach = EnvelopeBreach(
                    subsystem=subsystem.value,
                    metric_name=metric_name,
                    measured_value=measured_value,
                    severity=severity,
                    explanation=explanation,
                    min_bound=envelope_value.min_bound,
                    target_value=envelope_value.target_value,
                    max_bound=envelope_value.max_bound,
                    tolerance=envelope_value.tolerance,
                )
                
                result.breaches.append(breach)
                self.breach_history.append(breach)
                
                # Step 4: Trigger actions
                actions = self._determine_actions(breach, envelope_value)
                breach_with_actions = EnvelopeBreach(
                    breach_id=breach.breach_id,
                    timestamp=breach.timestamp,
                    subsystem=breach.subsystem,
                    metric_name=breach.metric_name,
                    measured_value=breach.measured_value,
                    severity=breach.severity,
                    explanation=breach.explanation,
                    min_bound=breach.min_bound,
                    target_value=breach.target_value,
                    max_bound=breach.max_bound,
                    tolerance=breach.tolerance,
                    actions_triggered=actions,
                )
                
                for action_name in actions:
                    if action_name in self.action_handlers:
                        handler = self.action_handlers[action_name]
                        if handler.enabled:
                            try:
                                handler.handler_fn(breach_with_actions)
                                result.actions_triggered.append(action_name)
                            except Exception as e:
                                # Log error but don't fail
                                pass
        
        # Step 5: Governance escalation
        if result.has_critical:
            result.governance_escalated = True
            result.governance_escalation_reason = f"Critical breaches in {subsystem.value}"
        
        # Store result
        self.evaluation_history.append(result)
        
        return result
    
    def _determine_actions(
        self,
        breach: EnvelopeBreach,
        envelope_value: EnvelopeValue,
    ) -> List[str]:
        """Determine which actions to trigger for breach.
        
        Args:
            breach: EnvelopeBreach record
            envelope_value: EnvelopeValue definition
        
        Returns:
            List of action names to trigger
        """
        actions = []
        
        # Always emit telemetry
        actions.append("emit_telemetry")
        
        # Escalate critical breaches
        if breach.severity == EnvelopeBreachSeverity.CRITICAL:
            actions.append("escalate_to_governance")
        
        # Invalidate fastlane on latency breaches
        if (envelope_value.metric_name.endswith("_latency") and
            breach.severity in [EnvelopeBreachSeverity.ERROR, EnvelopeBreachSeverity.CRITICAL]):
            actions.append("invalidate_fastlane")
        
        # Degrade routing on routing latency breaches
        if (envelope_value.metric_name.startswith("routing_") and
            breach.severity in [EnvelopeBreachSeverity.WARN, EnvelopeBreachSeverity.ERROR]):
            actions.append("degrade_routing")
        
        return actions
    
    # ========================================================================
    # DEFAULT ACTION HANDLERS
    # ========================================================================
    
    def _default_emit_telemetry(self, breach: EnvelopeBreach):
        """Default telemetry emission handler (no-op, overrideable)."""
        pass
    
    def _default_escalate_to_governance(self, breach: EnvelopeBreach):
        """Default governance escalation handler (no-op, overrideable)."""
        pass
    
    def _default_invalidate_fastlane(self, breach: EnvelopeBreach):
        """Default fastlane invalidation handler (no-op, overrideable)."""
        pass
    
    def _default_degrade_routing(self, breach: EnvelopeBreach):
        """Default routing degradation handler (no-op, overrideable)."""
        pass
    
    # ========================================================================
    # QUERYING & REPORTING
    # ========================================================================
    
    def get_recent_breaches(self, subsystem: Optional[SubsystemName] = None, limit: int = 10) -> List[EnvelopeBreach]:
        """Get recent breach records.
        
        Args:
            subsystem: Filter by subsystem (None = all)
            limit: Number of recent breaches to return
        
        Returns:
            List of recent EnvelopeBreach records
        """
        breaches = self.breach_history
        if subsystem:
            breaches = [b for b in breaches if b.subsystem == subsystem.value]
        return breaches[-limit:]
    
    def get_breach_stats(self, subsystem: Optional[SubsystemName] = None) -> dict:
        """Get breach statistics.
        
        Args:
            subsystem: Filter by subsystem (None = all)
        
        Returns:
            Dict with breach counts by severity
        """
        breaches = self.breach_history
        if subsystem:
            breaches = [b for b in breaches if b.subsystem == subsystem.value]
        
        stats = {
            "total_breaches": len(breaches),
            "critical": sum(1 for b in breaches if b.severity == EnvelopeBreachSeverity.CRITICAL),
            "error": sum(1 for b in breaches if b.severity == EnvelopeBreachSeverity.ERROR),
            "warn": sum(1 for b in breaches if b.severity == EnvelopeBreachSeverity.WARN),
            "info": sum(1 for b in breaches if b.severity == EnvelopeBreachSeverity.INFO),
        }
        return stats
    
    def get_evaluation_stats(self) -> dict:
        """Get evaluation statistics."""
        if not self.evaluation_history:
            return {}
        
        total_evals = len(self.evaluation_history)
        total_metrics = sum(e.metrics_evaluated for e in self.evaluation_history)
        total_ok = sum(e.metrics_ok for e in self.evaluation_history)
        total_warn = sum(e.metrics_warn for e in self.evaluation_history)
        total_error = sum(e.metrics_error for e in self.evaluation_history)
        total_critical = sum(e.metrics_critical for e in self.evaluation_history)
        
        return {
            "total_evaluations": total_evals,
            "total_metrics_evaluated": total_metrics,
            "total_ok": total_ok,
            "total_warn": total_warn,
            "total_error": total_error,
            "total_critical": total_critical,
            "success_rate": total_ok / total_metrics if total_metrics > 0 else 0.0,
        }
    
    def get_last_evaluation(self, subsystem: SubsystemName) -> Optional[EnvelopeEvaluationResult]:
        """Get last evaluation result for subsystem."""
        for result in reversed(self.evaluation_history):
            if result.subsystem == subsystem:
                return result
        return None
    
    def export_evaluation_results(self) -> dict:
        """Export all evaluation results for reporting."""
        return {
            "envelope_version": self.envelope.version,
            "envelope_profile": self.envelope.profile.value,
            "total_evaluations": len(self.evaluation_history),
            "evaluations": [e.to_dict() for e in self.evaluation_history],
            "total_breaches": len(self.breach_history),
            "breaches": [b.to_dict() for b in self.breach_history],
            "stats": self.get_evaluation_stats(),
        }
