"""DRE Routing Rules - 9 routing rule sets."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple, Callable
import uuid
from datetime import datetime

from cognition.runtime_orchestration.dre_routing_context import DRERoutingContext


@dataclass
class RoutingRule:
    """Single routing rule."""
    rule_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    rule_name: str = ""
    dimension: str = ""
    priority: int = 0
    condition: str = ""
    target_subsystem: str = ""
    enabled: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "rule_id": self.rule_id,
            "rule_name": self.rule_name,
            "dimension": self.dimension,
            "priority": self.priority,
            "condition": self.condition,
            "target_subsystem": self.target_subsystem,
            "enabled": self.enabled
        }


@dataclass
class PersonaRoutingRules:
    """Persona routing rules (CEPS)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate persona rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            # Simple condition check - can be extended
            if context.persona_state.lifecycle_stage:
                return rule.target_subsystem
        
        return None


@dataclass
class SafetyRoutingRules:
    """Safety routing rules (SIT)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate safety rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.safety_state.safety_level in ["nominal", "restricted"]:
                return rule.target_subsystem
        
        return None


@dataclass
class MemoryRoutingRules:
    """Memory routing rules (CMC)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate memory rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.memory_state.retention_policy == rule.condition:
                return rule.target_subsystem
        
        return None


@dataclass
class ToolRoutingRules:
    """Tool routing rules (CTC-R)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate tool rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.tool_state.available_tools:
                return rule.target_subsystem
        
        return None


@dataclass
class ProviderRoutingRules:
    """Provider routing rules (PEC + MPDC)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate provider rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.provider_state.certification_status == "certified":
                return rule.target_subsystem
        
        return None


@dataclass
class InvariantRoutingRules:
    """Invariant routing rules (PWI)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate invariant rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.invariant_state.invariants_verified:
                return rule.target_subsystem
        
        return None


@dataclass
class FaultRoutingRules:
    """Fault routing rules (FIM)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate fault rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.fault_state.fault_count < context.fault_state.fault_threshold:
                return rule.target_subsystem
        
        return None


@dataclass
class StressRoutingRules:
    """Stress routing rules (DST)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate stress rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.stress_state.stress_level < context.stress_state.stress_threshold:
                return rule.target_subsystem
        
        return None


@dataclass
class ReplayRoutingRules:
    """Replay routing rules (RDBC)."""
    rules: List[RoutingRule] = field(default_factory=list)
    
    def add_rule(self, rule: RoutingRule) -> None:
        """Add routing rule."""
        self.rules.append(rule)
    
    def evaluate(self, context: DRERoutingContext) -> Optional[str]:
        """Evaluate replay rules and return target subsystem."""
        for rule in sorted(self.rules, key=lambda r: r.priority, reverse=True):
            if not rule.enabled:
                continue
            
            if context.replay_state.determinism_score >= 0.80:
                return rule.target_subsystem
        
        return None


class DRERoutingRuleEngine:
    """DRE routing rule evaluation engine."""
    
    def __init__(self):
        """Initialize rule engine."""
        self.persona_rules = PersonaRoutingRules()
        self.safety_rules = SafetyRoutingRules()
        self.memory_rules = MemoryRoutingRules()
        self.tool_rules = ToolRoutingRules()
        self.provider_rules = ProviderRoutingRules()
        self.invariant_rules = InvariantRoutingRules()
        self.fault_rules = FaultRoutingRules()
        self.stress_rules = StressRoutingRules()
        self.replay_rules = ReplayRoutingRules()
    
    def evaluate_all_rules(self, context: DRERoutingContext) -> Dict[str, Optional[str]]:
        """Evaluate all rule sets."""
        return {
            "persona": self.persona_rules.evaluate(context),
            "safety": self.safety_rules.evaluate(context),
            "memory": self.memory_rules.evaluate(context),
            "tool": self.tool_rules.evaluate(context),
            "provider": self.provider_rules.evaluate(context),
            "invariant": self.invariant_rules.evaluate(context),
            "fault": self.fault_rules.evaluate(context),
            "stress": self.stress_rules.evaluate(context),
            "replay": self.replay_rules.evaluate(context)
        }
    
    def resolve_conflicts(self, decisions: Dict[str, Optional[str]]) -> Optional[str]:
        """Resolve routing conflicts among multiple rule evaluations."""
        # Priority: persona > invariant > safety > provider > tool > memory > fault > stress > replay
        priority_order = [
            "persona", "invariant", "safety", "provider", "tool",
            "memory", "fault", "stress", "replay"
        ]
        
        for dimension in priority_order:
            if decisions.get(dimension):
                return decisions[dimension]
        
        return None


class RoutingRuleValidator:
    """Validates routing rules."""
    
    @staticmethod
    def validate_rule_count(engine: DRERoutingRuleEngine) -> Tuple[bool, Optional[str]]:
        """Validate all 9 rule sets present."""
        rule_sets = [
            engine.persona_rules, engine.safety_rules, engine.memory_rules,
            engine.tool_rules, engine.provider_rules, engine.invariant_rules,
            engine.fault_rules, engine.stress_rules, engine.replay_rules
        ]
        
        if len(rule_sets) != 9:
            return False, f"Expected 9 rule sets, got {len(rule_sets)}"
        
        return True, None
    
    @staticmethod
    def validate_rules_enabled(engine: DRERoutingRuleEngine) -> Tuple[bool, Optional[str]]:
        """Validate rules are enabled."""
        rule_sets = [
            engine.persona_rules, engine.safety_rules, engine.memory_rules,
            engine.tool_rules, engine.provider_rules, engine.invariant_rules,
            engine.fault_rules, engine.stress_rules, engine.replay_rules
        ]
        
        for rule_set in rule_sets:
            for rule in rule_set.rules:
                if not rule.enabled:
                    return False, f"Rule {rule.rule_id} is disabled"
        
        return True, None
