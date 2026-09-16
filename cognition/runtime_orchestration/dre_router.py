"""DRE Router - Deterministic routing decision engine."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
import uuid
from datetime import datetime

from cognition.runtime_orchestration.dre_routing_graph import DRERoutingGraph, DRERoutingGraphBuilder
from cognition.runtime_orchestration.dre_routing_context import DRERoutingContext, DRERoutingContextBuilder
from cognition.runtime_orchestration.dre_routing_rules import DRERoutingRuleEngine, RoutingRule


@dataclass
class RoutingDecision:
    """Routing decision result."""
    decision_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    routing_id: str = ""
    source_subsystem: str = ""
    target_subsystem: str = ""
    routing_dimension: str = ""
    confidence: float = 1.0
    deterministic: bool = True
    replay_stable: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "decision_id": self.decision_id,
            "routing_id": self.routing_id,
            "source_subsystem": self.source_subsystem,
            "target_subsystem": self.target_subsystem,
            "routing_dimension": self.routing_dimension,
            "confidence": self.confidence,
            "deterministic": self.deterministic,
            "replay_stable": self.replay_stable,
            "timestamp": self.timestamp
        }


@dataclass
class RoutingTrace:
    """Routing trace for debugging and replay."""
    trace_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    routing_id: str = ""
    decisions: List[RoutingDecision] = field(default_factory=list)
    rule_evaluations: Dict[str, Any] = field(default_factory=dict)
    conflicts_resolved: int = 0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_decision(self, decision: RoutingDecision) -> None:
        """Add routing decision to trace."""
        self.decisions.append(decision)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "trace_id": self.trace_id,
            "routing_id": self.routing_id,
            "decision_count": len(self.decisions),
            "conflicts_resolved": self.conflicts_resolved,
            "decisions": [d.to_dict() for d in self.decisions],
            "timestamp": self.timestamp
        }


class DRERouter:
    """Deterministic routing engine."""
    
    def __init__(self):
        """Initialize router."""
        self.router_id = str(uuid.uuid4())
        self.routing_graph: Optional[DRERoutingGraph] = None
        self.rule_engine = DRERoutingRuleEngine()
        self.routing_decisions: List[RoutingDecision] = []
        self.routing_traces: List[RoutingTrace] = []
    
    def initialize_graph(self) -> None:
        """Initialize routing graph."""
        builder = DRERoutingGraphBuilder()
        self.routing_graph = builder.generate_canonical_routing().build()
    
    def initialize_rules(self) -> None:
        """Initialize routing rules."""
        # Create default rules for each dimension
        
        # Persona rules
        persona_rule = RoutingRule(
            rule_name="persona_default",
            dimension="persona",
            priority=10,
            target_subsystem="ceps"
        )
        self.rule_engine.persona_rules.add_rule(persona_rule)
        
        # Safety rules
        safety_rule = RoutingRule(
            rule_name="safety_default",
            dimension="safety",
            priority=9,
            target_subsystem="crc"
        )
        self.rule_engine.safety_rules.add_rule(safety_rule)
        
        # Memory rules
        memory_rule = RoutingRule(
            rule_name="memory_default",
            dimension="memory",
            priority=8,
            target_subsystem="cmc"
        )
        self.rule_engine.memory_rules.add_rule(memory_rule)
        
        # Tool rules
        tool_rule = RoutingRule(
            rule_name="tool_default",
            dimension="tool",
            priority=7,
            target_subsystem="ctc_r"
        )
        self.rule_engine.tool_rules.add_rule(tool_rule)
        
        # Provider rules
        provider_rule = RoutingRule(
            rule_name="provider_default",
            dimension="provider",
            priority=6,
            target_subsystem="pec"
        )
        self.rule_engine.provider_rules.add_rule(provider_rule)
        
        # Invariant rules
        invariant_rule = RoutingRule(
            rule_name="invariant_default",
            dimension="invariant",
            priority=5,
            target_subsystem="pwi"
        )
        self.rule_engine.invariant_rules.add_rule(invariant_rule)
        
        # Fault rules
        fault_rule = RoutingRule(
            rule_name="fault_default",
            dimension="fault",
            priority=4,
            target_subsystem="fim"
        )
        self.rule_engine.fault_rules.add_rule(fault_rule)
        
        # Stress rules
        stress_rule = RoutingRule(
            rule_name="stress_default",
            dimension="stress",
            priority=3,
            target_subsystem="dst"
        )
        self.rule_engine.stress_rules.add_rule(stress_rule)
        
        # Replay rules
        replay_rule = RoutingRule(
            rule_name="replay_default",
            dimension="replay",
            priority=2,
            target_subsystem="rdbc"
        )
        self.rule_engine.replay_rules.add_rule(replay_rule)
    
    def route(self, context: DRERoutingContext, source_subsystem: str = "") -> Tuple[Optional[str], RoutingTrace]:
        """Route to next subsystem based on context."""
        trace = RoutingTrace(routing_id=context.routing_id)
        
        # Evaluate all rules
        decisions_by_dimension = self.rule_engine.evaluate_all_rules(context)
        trace.rule_evaluations = decisions_by_dimension
        
        # Resolve conflicts
        target = self.rule_engine.resolve_conflicts(decisions_by_dimension)
        
        if target:
            decision = RoutingDecision(
                routing_id=context.routing_id,
                source_subsystem=source_subsystem or "entry",
                target_subsystem=target,
                routing_dimension="multi-dimensional",
                confidence=1.0,
                deterministic=True,
                replay_stable=True
            )
            trace.add_decision(decision)
            self.routing_decisions.append(decision)
        
        self.routing_traces.append(trace)
        return target, trace
    
    def get_routing_trace(self, routing_id: str) -> Optional[RoutingTrace]:
        """Get routing trace by ID."""
        return next((t for t in self.routing_traces if t.routing_id == routing_id), None)
    
    def get_routing_decision(self, decision_id: str) -> Optional[RoutingDecision]:
        """Get routing decision by ID."""
        return next((d for d in self.routing_decisions if d.decision_id == decision_id), None)
    
    def validate_routing_path(self, path: List[str]) -> Tuple[bool, Optional[str]]:
        """Validate routing path through graph."""
        if not self.routing_graph:
            return False, "Routing graph not initialized"
        
        for i in range(len(path) - 1):
            current = path[i]
            next_node = path[i + 1]
            
            current_node = next((n for n in self.routing_graph.nodes if n.subsystem == current), None)
            next_subsystem = next((n for n in self.routing_graph.nodes if n.subsystem == next_node), None)
            
            if not current_node or not next_subsystem:
                return False, f"Invalid subsystem in path: {current} or {next_node}"
        
        return True, None


class RouterValidator:
    """Validates router state and decisions."""
    
    @staticmethod
    def validate_router_ready(router: DRERouter) -> Tuple[bool, Optional[str]]:
        """Validate router ready for routing."""
        if not router.routing_graph:
            return False, "Routing graph not initialized"
        
        if len(router.rule_engine.persona_rules.rules) == 0:
            return False, "No routing rules initialized"
        
        return True, None
    
    @staticmethod
    def validate_routing_decision(decision: RoutingDecision) -> Tuple[bool, Optional[str]]:
        """Validate routing decision."""
        if not decision.target_subsystem:
            return False, "target_subsystem required"
        
        if decision.confidence < 0 or decision.confidence > 1.0:
            return False, "confidence must be between 0 and 1"
        
        return True, None
    
    @staticmethod
    def validate_routing_trace(trace: RoutingTrace) -> Tuple[bool, Optional[str]]:
        """Validate routing trace."""
        if not trace.routing_id:
            return False, "routing_id required"
        
        if len(trace.decisions) == 0:
            return False, "trace has no decisions"
        
        return True, None
    
    @staticmethod
    def validate_rule_conflict_resolution(engine: DRERoutingRuleEngine, decisions: Dict[str, Optional[str]]) -> Tuple[bool, Optional[str]]:
        """Validate rule conflict resolution."""
        non_none_decisions = [d for d in decisions.values() if d is not None]
        
        if len(non_none_decisions) == 0:
            return False, "No routing rules produced valid decisions"
        
        return True, None
