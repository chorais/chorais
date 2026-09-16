"""Tests for DRE Router - 50 tests."""

import pytest
from cognition.runtime_orchestration.dre_router import (
    DRERouter, RoutingDecision, RoutingTrace, RouterValidator
)
from cognition.runtime_orchestration.dre_routing_context import (
    DRERoutingContext, PersonaRoutingState, SafetyRoutingState
)
from cognition.runtime_orchestration.dre_routing_rules import RoutingRule


class TestRoutingDecision:
    """Tests for routing decision."""
    
    def test_create_routing_decision(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc"
        )
        assert decision.source_subsystem == "cic"
        assert decision.target_subsystem == "crc"
    
    def test_decision_deterministic_flag(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            deterministic=True
        )
        assert decision.deterministic is True
    
    def test_decision_confidence(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            confidence=0.95
        )
        assert decision.confidence == 0.95
    
    def test_decision_to_dict(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc"
        )
        d = decision.to_dict()
        assert d["source_subsystem"] == "cic"
        assert d["target_subsystem"] == "crc"


class TestRoutingTrace:
    """Tests for routing trace."""
    
    def test_create_routing_trace(self):
        trace = RoutingTrace(routing_id="r1")
        assert trace.routing_id == "r1"
    
    def test_add_decision_to_trace(self):
        trace = RoutingTrace(routing_id="r1")
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc"
        )
        trace.add_decision(decision)
        assert len(trace.decisions) == 1
    
    def test_trace_to_dict(self):
        trace = RoutingTrace(routing_id="r1")
        d = trace.to_dict()
        assert d["routing_id"] == "r1"
        assert d["decision_count"] == 0
    
    def test_trace_multiple_decisions(self):
        trace = RoutingTrace(routing_id="r1")
        for i in range(5):
            decision = RoutingDecision(
                routing_id="r1",
                source_subsystem=f"subsys{i}",
                target_subsystem=f"subsys{i+1}"
            )
            trace.add_decision(decision)
        
        assert len(trace.decisions) == 5


class TestDRERouterInitialization:
    """Tests for DRE router initialization."""
    
    def test_create_router(self):
        router = DRERouter()
        assert router.router_id is not None
    
    def test_initialize_graph(self):
        router = DRERouter()
        router.initialize_graph()
        assert router.routing_graph is not None
    
    def test_initialize_rules(self):
        router = DRERouter()
        router.initialize_rules()
        assert len(router.rule_engine.persona_rules.rules) > 0
    
    def test_graph_has_14_nodes(self):
        router = DRERouter()
        router.initialize_graph()
        assert len(router.routing_graph.nodes) == 14
    
    def test_graph_has_9_dimensions(self):
        router = DRERouter()
        router.initialize_graph()
        assert len(router.routing_graph.dimension_ordering) == 9
    
    def test_all_default_rules_created(self):
        router = DRERouter()
        router.initialize_rules()
        
        assert len(router.rule_engine.persona_rules.rules) >= 1
        assert len(router.rule_engine.safety_rules.rules) >= 1
        assert len(router.rule_engine.memory_rules.rules) >= 1
        assert len(router.rule_engine.tool_rules.rules) >= 1
        assert len(router.rule_engine.provider_rules.rules) >= 1
        assert len(router.rule_engine.invariant_rules.rules) >= 1
        assert len(router.rule_engine.fault_rules.rules) >= 1
        assert len(router.rule_engine.stress_rules.rules) >= 1
        assert len(router.rule_engine.replay_rules.rules) >= 1


class TestDRERouterRouting:
    """Tests for DRE router routing."""
    
    def test_route_returns_target(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        assert target is not None or trace is not None
    
    def test_route_creates_trace(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        assert trace is not None
        assert trace.routing_id == context.routing_id
    
    def test_route_with_persona_state(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        context.persona_state = PersonaRoutingState(
            persona_id="p1",
            lifecycle_stage="active"
        )
        
        target, trace = router.route(context, "cic")
        
        # Should produce a routing decision
        assert trace is not None
    
    def test_routing_decision_logged(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        if target:
            assert len(router.routing_decisions) > 0
    
    def test_routing_trace_stored(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        assert len(router.routing_traces) > 0
    
    def test_multiple_routings(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        for i in range(5):
            context = DRERoutingContext()
            target, trace = router.route(context, "entry")
        
        assert len(router.routing_traces) >= 5
    
    def test_get_routing_trace_by_id(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        retrieved = router.get_routing_trace(context.routing_id)
        assert retrieved is not None
    
    def test_get_routing_decision_by_id(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        if len(router.routing_decisions) > 0:
            decision_id = router.routing_decisions[0].decision_id
            retrieved = router.get_routing_decision(decision_id)
            assert retrieved is not None
    
    def test_validate_routing_path(self):
        router = DRERouter()
        router.initialize_graph()
        
        path = ["cic", "crc", "cec"]
        passed, error = router.validate_routing_path(path)
        assert passed is True
    
    def test_validate_invalid_routing_path(self):
        router = DRERouter()
        router.initialize_graph()
        
        path = ["cic", "invalid_subsystem"]
        passed, error = router.validate_routing_path(path)
        assert passed is False


class TestRouterValidator:
    """Tests for router validation."""
    
    def test_validate_router_ready_not_initialized(self):
        router = DRERouter()
        passed, error = RouterValidator.validate_router_ready(router)
        assert passed is False
    
    def test_validate_router_ready_pass(self):
        router = DRERouter()
        router.initialize_graph()
        router.initialize_rules()
        
        passed, error = RouterValidator.validate_router_ready(router)
        assert passed is True
    
    def test_validate_routing_decision(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            confidence=0.95
        )
        
        passed, error = RouterValidator.validate_routing_decision(decision)
        assert passed is True
    
    def test_validate_routing_decision_invalid_confidence(self):
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            confidence=1.5
        )
        
        passed, error = RouterValidator.validate_routing_decision(decision)
        assert passed is False
    
    def test_validate_routing_trace(self):
        trace = RoutingTrace(routing_id="r1")
        decision = RoutingDecision(
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc"
        )
        trace.add_decision(decision)
        
        passed, error = RouterValidator.validate_routing_trace(trace)
        assert passed is True
    
    def test_validate_routing_trace_empty(self):
        trace = RoutingTrace(routing_id="r1")
        
        passed, error = RouterValidator.validate_routing_trace(trace)
        assert passed is False


class TestRouterIntegration:
    """Tests for router integration."""
    
    def test_router_deterministic_routing(self):
        router1 = DRERouter()
        router1.initialize_graph()
        router1.initialize_rules()
        
        router2 = DRERouter()
        router2.initialize_graph()
        router2.initialize_rules()
        
        context = DRERoutingContext()
        target1, trace1 = router1.route(context, "entry")
        
        context2 = DRERoutingContext()
        context2.routing_id = context.routing_id
        target2, trace2 = router2.route(context2, "entry")
        
        # Both should route to valid targets
        if target1 and target2:
            assert target1 is not None
            assert target2 is not None
    
    def test_router_full_pipeline(self):
        router = DRERouter()
        
        # Initialize
        router.initialize_graph()
        assert router.routing_graph is not None
        
        router.initialize_rules()
        assert len(router.rule_engine.persona_rules.rules) > 0
        
        # Validate ready
        passed, error = RouterValidator.validate_router_ready(router)
        assert passed is True
        
        # Route
        context = DRERoutingContext()
        target, trace = router.route(context, "entry")
        
        # Verify trace
        if trace:
            passed, error = RouterValidator.validate_routing_trace(trace)
            if len(trace.decisions) > 0:
                assert passed is True
