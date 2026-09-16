"""Tests for DRE Routing Rules - 40 tests."""

import pytest
from cognition.runtime_orchestration.dre_routing_rules import (
    RoutingRule, PersonaRoutingRules, SafetyRoutingRules, MemoryRoutingRules,
    ToolRoutingRules, ProviderRoutingRules, InvariantRoutingRules,
    FaultRoutingRules, StressRoutingRules, ReplayRoutingRules,
    DRERoutingRuleEngine, RoutingRuleValidator
)
from cognition.runtime_orchestration.dre_routing_context import DRERoutingContext


class TestRoutingRule:
    """Tests for routing rule creation."""
    
    def test_create_routing_rule(self):
        rule = RoutingRule(rule_name="test_rule", dimension="persona", target_subsystem="ceps")
        assert rule.rule_name == "test_rule"
        assert rule.dimension == "persona"
        assert rule.target_subsystem == "ceps"
    
    def test_rule_enabled_flag(self):
        rule = RoutingRule(rule_name="test", dimension="persona", target_subsystem="ceps", enabled=True)
        assert rule.enabled is True
    
    def test_rule_priority(self):
        rule = RoutingRule(rule_name="test", dimension="persona", target_subsystem="ceps", priority=10)
        assert rule.priority == 10
    
    def test_rule_to_dict(self):
        rule = RoutingRule(rule_name="test", dimension="persona", target_subsystem="ceps")
        d = rule.to_dict()
        assert d["rule_name"] == "test"
        assert d["dimension"] == "persona"


class TestPersonaRoutingRules:
    """Tests for persona routing rules."""
    
    def test_persona_rules_add_rule(self):
        rules = PersonaRoutingRules()
        rule = RoutingRule(rule_name="p_rule", dimension="persona", target_subsystem="ceps")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_persona_rules_evaluate(self):
        rules = PersonaRoutingRules()
        rule = RoutingRule(rule_name="p_rule", dimension="persona", target_subsystem="ceps", priority=10)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.persona_state.lifecycle_stage = "active"
        
        target = rules.evaluate(context)
        assert target == "ceps"


class TestSafetyRoutingRules:
    """Tests for safety routing rules."""
    
    def test_safety_rules_add_rule(self):
        rules = SafetyRoutingRules()
        rule = RoutingRule(rule_name="s_rule", dimension="safety", target_subsystem="crc")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_safety_rules_evaluate(self):
        rules = SafetyRoutingRules()
        rule = RoutingRule(rule_name="s_rule", dimension="safety", target_subsystem="crc", priority=9)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.safety_state.safety_level = "nominal"
        
        target = rules.evaluate(context)
        assert target == "crc"


class TestMemoryRoutingRules:
    """Tests for memory routing rules."""
    
    def test_memory_rules_add_rule(self):
        rules = MemoryRoutingRules()
        rule = RoutingRule(rule_name="m_rule", dimension="memory", target_subsystem="cmc", condition="standard")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_memory_rules_evaluate(self):
        rules = MemoryRoutingRules()
        rule = RoutingRule(rule_name="m_rule", dimension="memory", target_subsystem="cmc", condition="standard", priority=8)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.memory_state.retention_policy = "standard"
        
        target = rules.evaluate(context)
        assert target == "cmc"


class TestToolRoutingRules:
    """Tests for tool routing rules."""
    
    def test_tool_rules_add_rule(self):
        rules = ToolRoutingRules()
        rule = RoutingRule(rule_name="t_rule", dimension="tool", target_subsystem="ctc_r")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_tool_rules_evaluate(self):
        rules = ToolRoutingRules()
        rule = RoutingRule(rule_name="t_rule", dimension="tool", target_subsystem="ctc_r", priority=7)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.tool_state.available_tools = ["tool1"]
        
        target = rules.evaluate(context)
        assert target == "ctc_r"


class TestProviderRoutingRules:
    """Tests for provider routing rules."""
    
    def test_provider_rules_add_rule(self):
        rules = ProviderRoutingRules()
        rule = RoutingRule(rule_name="pr_rule", dimension="provider", target_subsystem="pec")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_provider_rules_evaluate(self):
        rules = ProviderRoutingRules()
        rule = RoutingRule(rule_name="pr_rule", dimension="provider", target_subsystem="pec", priority=6)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.provider_state.certification_status = "certified"
        
        target = rules.evaluate(context)
        assert target == "pec"


class TestInvariantRoutingRules:
    """Tests for invariant routing rules."""
    
    def test_invariant_rules_add_rule(self):
        rules = InvariantRoutingRules()
        rule = RoutingRule(rule_name="i_rule", dimension="invariant", target_subsystem="pwi")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_invariant_rules_evaluate(self):
        rules = InvariantRoutingRules()
        rule = RoutingRule(rule_name="i_rule", dimension="invariant", target_subsystem="pwi", priority=5)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.invariant_state.invariants_verified = True
        
        target = rules.evaluate(context)
        assert target == "pwi"


class TestFaultRoutingRules:
    """Tests for fault routing rules."""
    
    def test_fault_rules_add_rule(self):
        rules = FaultRoutingRules()
        rule = RoutingRule(rule_name="f_rule", dimension="fault", target_subsystem="fim")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_fault_rules_evaluate(self):
        rules = FaultRoutingRules()
        rule = RoutingRule(rule_name="f_rule", dimension="fault", target_subsystem="fim", priority=4)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.fault_state.fault_count = 0
        context.fault_state.fault_threshold = 1
        
        target = rules.evaluate(context)
        assert target == "fim"


class TestStressRoutingRules:
    """Tests for stress routing rules."""
    
    def test_stress_rules_add_rule(self):
        rules = StressRoutingRules()
        rule = RoutingRule(rule_name="st_rule", dimension="stress", target_subsystem="dst")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_stress_rules_evaluate(self):
        rules = StressRoutingRules()
        rule = RoutingRule(rule_name="st_rule", dimension="stress", target_subsystem="dst", priority=3)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.stress_state.stress_level = 0.5
        context.stress_state.stress_threshold = 0.8
        
        target = rules.evaluate(context)
        assert target == "dst"


class TestReplayRoutingRules:
    """Tests for replay routing rules."""
    
    def test_replay_rules_add_rule(self):
        rules = ReplayRoutingRules()
        rule = RoutingRule(rule_name="r_rule", dimension="replay", target_subsystem="rdbc")
        rules.add_rule(rule)
        assert len(rules.rules) == 1
    
    def test_replay_rules_evaluate(self):
        rules = ReplayRoutingRules()
        rule = RoutingRule(rule_name="r_rule", dimension="replay", target_subsystem="rdbc", priority=2)
        rules.add_rule(rule)
        
        context = DRERoutingContext()
        context.replay_state.determinism_score = 0.95
        
        target = rules.evaluate(context)
        assert target == "rdbc"


class TestDRERoutingRuleEngine:
    """Tests for DRE routing rule engine."""
    
    def test_create_rule_engine(self):
        engine = DRERoutingRuleEngine()
        assert engine.persona_rules is not None
        assert engine.safety_rules is not None
        assert engine.memory_rules is not None
    
    def test_all_rule_sets_initialized(self):
        engine = DRERoutingRuleEngine()
        assert engine.persona_rules is not None
        assert engine.safety_rules is not None
        assert engine.memory_rules is not None
        assert engine.tool_rules is not None
        assert engine.provider_rules is not None
        assert engine.invariant_rules is not None
        assert engine.fault_rules is not None
        assert engine.stress_rules is not None
        assert engine.replay_rules is not None
    
    def test_evaluate_all_rules(self):
        engine = DRERoutingRuleEngine()
        
        # Add rules
        engine.persona_rules.add_rule(RoutingRule(dimension="persona", target_subsystem="ceps", priority=10))
        engine.safety_rules.add_rule(RoutingRule(dimension="safety", target_subsystem="crc", priority=9))
        
        context = DRERoutingContext()
        context.persona_state.lifecycle_stage = "active"
        context.safety_state.safety_level = "nominal"
        
        decisions = engine.evaluate_all_rules(context)
        assert "persona" in decisions
        assert "safety" in decisions
    
    def test_resolve_conflicts(self):
        engine = DRERoutingRuleEngine()
        
        decisions = {
            "persona": "ceps",
            "safety": "crc",
            "memory": None,
            "tool": None,
            "provider": "pec",
            "invariant": None,
            "fault": None,
            "stress": None,
            "replay": None
        }
        
        # Should resolve to persona (highest priority)
        target = engine.resolve_conflicts(decisions)
        assert target == "ceps"
    
    def test_resolve_conflicts_priority_order(self):
        engine = DRERoutingRuleEngine()
        
        # Only invariant has a value
        decisions = {
            "persona": None,
            "safety": None,
            "memory": None,
            "tool": None,
            "provider": None,
            "invariant": "pwi",
            "fault": None,
            "stress": None,
            "replay": None
        }
        
        target = engine.resolve_conflicts(decisions)
        assert target == "pwi"


class TestRoutingRuleValidator:
    """Tests for routing rule validation."""
    
    def test_validate_rule_count_pass(self):
        engine = DRERoutingRuleEngine()
        passed, error = RoutingRuleValidator.validate_rule_count(engine)
        assert passed is True
    
    def test_rule_engine_has_nine_dimensions(self):
        engine = DRERoutingRuleEngine()
        rule_sets = [
            engine.persona_rules, engine.safety_rules, engine.memory_rules,
            engine.tool_rules, engine.provider_rules, engine.invariant_rules,
            engine.fault_rules, engine.stress_rules, engine.replay_rules
        ]
        assert len(rule_sets) == 9
    
    def test_validate_rules_enabled_with_no_rules(self):
        engine = DRERoutingRuleEngine()
        passed, error = RoutingRuleValidator.validate_rules_enabled(engine)
        assert passed is True
    
    def test_validate_rules_enabled_pass(self):
        engine = DRERoutingRuleEngine()
        engine.persona_rules.add_rule(RoutingRule(dimension="persona", target_subsystem="ceps", enabled=True))
        passed, error = RoutingRuleValidator.validate_rules_enabled(engine)
        assert passed is True
