"""X.5.4.1.B — ExecutablePlan Builder unit tests.

Acceptance criteria:
  AC-1: Minimal single-stage scena produces a valid ExecutablePlan.
  AC-2: Multi-stage scena wires stages_by_id, transition_graph, and predicate IR correctly.
  AC-3: Entry stage resolution — explicit metadata hint.
  AC-4: Entry stage resolution — single root (no incoming edges).
  AC-5: Entry stage resolution — multiple roots → lexicographic minimum chosen.
  AC-6: Entry stage resolution — full cycle fallback to lowest canonical index.
  AC-7: Predicate IR normalisation covers all four PredicateKind values.
  AC-8: Stage policies derive from governance profile + execution_limits.
  AC-9: Tool policies respect capability_profile allowlist and governance denylist.
  AC-10: Identical inputs produce identical (deterministic) plans.
  AC-11: Error: scena with no stages raises ExecutablePlanValidationError.
  AC-12: Error: transition references unknown stage raises ExecutablePlanValidationError.
  AC-13: Error: governance resolver returns None raises ExecutablePlanGovernanceError.
  AC-14: Error: metadata entry_stage_id points to non-existent stage raises
         ExecutablePlanValidationError.
  AC-15: Error: scena with fatal CanonicalError raises ExecutablePlanValidationError.
"""
from __future__ import annotations

import unittest
from types import MappingProxyType

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalMetadata,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
)
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
)
from chorais.runtime.executable_plan import (
    ExecutablePlanBuildError,
    ExecutablePlanBuilder,
    ExecutablePlanGovernanceError,
    ExecutablePlanValidationError,
    ExecutableTransition,
    PredicateIR,
    PredicateKind,
    StagePolicy,
    ToolPolicy,
)


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

_DEFAULT_GOVERNANCE = {
    "stage_policies": {},
}


def _context(
    *,
    tools: tuple[str, ...] = (),
    exec_limits: dict | None = None,
    governance_profile_id: str = "gov-default",
    governance_metadata: dict | None = None,
) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Tester@1.0",
        correlation_id="corr-test",
        governance_profile_id=governance_profile_id,
        capability_profile=CapabilityProfile(tools=tools),
        trace_id="trace-test",
        execution_limits=exec_limits or {},
        governance_metadata=governance_metadata or {},
    )


def _builder(
    governance: dict | None = None,
    *,
    tool_registry: dict | None = None,
) -> ExecutablePlanBuilder:
    resolved = governance if governance is not None else _DEFAULT_GOVERNANCE
    return ExecutablePlanBuilder(
        governance_resolver=lambda _profile_id: resolved,
        tool_registry=tool_registry or {},
    )


def _stage(stage_id: str, stage_name: str = "", index: int = 0) -> CanonicalStage:
    return CanonicalStage(
        id=stage_id,
        name=stage_name or stage_id,
        type="prompt",
        index=index,
    )


def _transition(
    from_: str,
    to: str,
    *,
    type_: str = "default",
    condition: str | None = None,
    index: int = 0,
) -> CanonicalTransition:
    return CanonicalTransition(from_=from_, to=to, type=type_, condition=condition, index=index)


def _scena(stages: list[CanonicalStage], transitions: list[CanonicalTransition] = ()) -> CanonicalScena:
    return CanonicalScena(name="test-scena", stages=tuple(stages), transitions=tuple(transitions))


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestMinimalScena(unittest.TestCase):
    """AC-1: Single-stage scenario produces a valid ExecutablePlan."""

    def test_single_stage_produces_valid_plan(self) -> None:
        scena = _scena([_stage("s1")])
        plan = _builder().build(scena, _context())

        self.assertEqual(plan.entry_stage_id, "s1")
        self.assertIn("s1", plan.stages_by_id)
        self.assertEqual(plan.stages_by_id["s1"].stage_id, "s1")
        self.assertEqual(plan.stages_by_id["s1"].stage_kind, "prompt")
        self.assertIn("s1", plan.transition_graph)
        self.assertEqual(plan.transition_graph["s1"], ())

    def test_stage_config_is_carried_into_plan(self) -> None:
        stage = CanonicalStage(id="s1", name="s1", type="tool", config={"max": 5})
        scena = _scena([stage])
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.stages_by_id["s1"].payload["max"], 5)


class TestMultiStagePlan(unittest.TestCase):
    """AC-2: Multi-stage wiring."""

    def setUp(self) -> None:
        self.scena = _scena(
            [_stage("s-a"), _stage("s-b"), _stage("s-c")],
            [_transition("s-a", "s-b"), _transition("s-b", "s-c")],
        )
        self.plan = _builder().build(self.scena, _context())

    def test_all_stages_indexed(self) -> None:
        self.assertEqual(set(self.plan.stages_by_id), {"s-a", "s-b", "s-c"})

    def test_transition_graph_connectivity(self) -> None:
        graph = self.plan.transition_graph
        self.assertEqual(len(graph["s-a"]), 1)
        self.assertEqual(graph["s-a"][0].to_stage_id, "s-b")
        self.assertEqual(len(graph["s-b"]), 1)
        self.assertEqual(graph["s-b"][0].to_stage_id, "s-c")
        self.assertEqual(graph["s-c"], ())

    def test_transition_ids_are_stable(self) -> None:
        t = self.plan.transition_graph["s-a"][0]
        self.assertEqual(t.transition_id, "s-a:s-b:0")

    def test_predicate_ir_default_type_is_always(self) -> None:
        t = self.plan.transition_graph["s-a"][0]
        self.assertEqual(t.predicate_ir.kind, "always")
        self.assertIsNone(t.predicate_ir.expression)


class TestEntryStageResolution(unittest.TestCase):
    """AC-3/4/5/6."""

    def test_explicit_metadata_hint(self) -> None:
        meta = CanonicalMetadata(values={"entry_stage_id": "s-b"})
        scena = CanonicalScena(
            name="meta-hint",
            stages=(_stage("s-a"), _stage("s-b")),
            metadata=meta,
        )
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s-b")

    def test_single_root(self) -> None:
        scena = _scena(
            [_stage("s-a"), _stage("s-b")],
            [_transition("s-a", "s-b")],
        )
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s-a")

    def test_multiple_roots_lexicographic_minimum(self) -> None:
        # Both s-a and s-b have no incoming edges.
        scena = _scena([_stage("s-b"), _stage("s-a"), _stage("s-c")], [])
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s-a")

    def test_full_cycle_falls_back_to_index_zero(self) -> None:
        # All stages have incoming edges — cycle.
        scena = _scena(
            [_stage("s-a", index=0), _stage("s-b", index=1)],
            [_transition("s-a", "s-b"), _transition("s-b", "s-a")],
        )
        plan = _builder().build(scena, _context())
        # Lowest canonical index = 0 → s-a
        self.assertEqual(plan.entry_stage_id, "s-a")

    def test_invalid_metadata_hint_raises(self) -> None:
        meta = CanonicalMetadata(values={"entry_stage_id": "ghost-stage"})
        scena = CanonicalScena(name="bad-hint", stages=(_stage("s-a"),), metadata=meta)
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())

    def test_declared_entry_stage_is_consumed(self) -> None:
        # WU-6: the bridge consumes the declared L2 entry stage (S10) rather
        # than re-deriving. The declared value intentionally differs from the
        # fallback derivation (lexicographic-min root would select "s-a").
        scena = CanonicalScena(name="declared", stages=(_stage("s-b"), _stage("s-a")), entry_stage="s-b")
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s-b")

    def test_declared_entry_stage_takes_precedence_over_metadata_hint(self) -> None:
        meta = CanonicalMetadata(values={"entry_stage_id": "s-a"})
        scena = CanonicalScena(name="declared-over-hint", stages=(_stage("s-a"), _stage("s-b")), metadata=meta, entry_stage="s-b")
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s-b")

    def test_declared_entry_stage_unknown_raises(self) -> None:
        scena = CanonicalScena(name="bad-declared", stages=(_stage("s-a"),), entry_stage="ghost-stage")
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())


class TestPredicateIR(unittest.TestCase):
    """AC-7: All four PredicateKind values normalised correctly."""

    def test_default_transition_type_is_always(self) -> None:
        ir = self._ir(_transition("x", "y", type_="default"))
        self.assertEqual(ir.kind, "always")

    def test_always_type(self) -> None:
        ir = self._ir(_transition("x", "y", type_="always"))
        self.assertEqual(ir.kind, "always")

    def test_error_type(self) -> None:
        ir = self._ir(_transition("x", "y", type_="error"))
        self.assertEqual(ir.kind, "error")
        self.assertIsNone(ir.expression)

    def test_conditional_type_with_expression(self) -> None:
        ir = self._ir(_transition("x", "y", type_="conditional", condition="output.ok == true"))
        self.assertEqual(ir.kind, "conditional")
        self.assertEqual(ir.expression, "output.ok == true")
        self.assertEqual(ir.raw, "output.ok == true")

    def test_default_type_with_condition_promotes_to_conditional(self) -> None:
        ir = self._ir(_transition("x", "y", type_="default", condition="x > 0"))
        self.assertEqual(ir.kind, "conditional")
        self.assertEqual(ir.expression, "x > 0")

    def test_predicate_ir_is_frozen(self) -> None:
        ir = PredicateIR(kind="always")
        with self.assertRaises(Exception):
            ir.kind = "never"  # type: ignore[misc]

    def _ir(self, trans: CanonicalTransition) -> PredicateIR:
        scena = _scena([_stage("x"), _stage("y")], [trans])
        plan = _builder().build(scena, _context())
        return plan.transition_graph["x"][0].predicate_ir


class TestStagePolicies(unittest.TestCase):
    """AC-8: Stage policies bind from governance + exec_limits."""

    def test_default_stage_policy_has_no_timeout(self) -> None:
        scena = _scena([_stage("s1")])
        plan = _builder().build(scena, _context())
        self.assertIn("s1", plan.stage_policies)
        self.assertIsNone(plan.stage_policies["s1"].timeout_ms)

    def test_exec_limits_timeout_applied_to_all_stages(self) -> None:
        scena = _scena([_stage("s1"), _stage("s2")])
        ctx = _context(exec_limits={"timeout_ms": 3000})
        plan = _builder().build(scena, ctx)
        self.assertEqual(plan.stage_policies["s1"].timeout_ms, 3000)
        self.assertEqual(plan.stage_policies["s2"].timeout_ms, 3000)

    def test_per_stage_governance_override(self) -> None:
        governance = {
            "stage_policies": {
                "s-slow": {"timeout_ms": 9000, "max_retries": 3},
            }
        }
        scena = _scena([_stage("s-slow"), _stage("s-fast")])
        ctx = _context(exec_limits={"timeout_ms": 1000})
        plan = _builder(governance).build(scena, ctx)
        self.assertEqual(plan.stage_policies["s-slow"].timeout_ms, 9000)
        self.assertEqual(plan.stage_policies["s-slow"].max_retries, 3)
        # s-fast falls back to execution_limits
        self.assertEqual(plan.stage_policies["s-fast"].timeout_ms, 1000)

    def test_circuit_breaker_flag(self) -> None:
        governance = {"stage_policies": {"s1": {"circuit_breaker_enabled": True}}}
        scena = _scena([_stage("s1")])
        plan = _builder(governance).build(scena, _context())
        self.assertTrue(plan.stage_policies["s1"].circuit_breaker_enabled)


class TestToolPolicies(unittest.TestCase):
    """AC-9: Tool policies respect allowlist and denylist."""

    def _tool_builder(self, tools: dict) -> ExecutablePlanBuilder:
        return ExecutablePlanBuilder(
            governance_resolver=lambda _: _DEFAULT_GOVERNANCE,
            tool_registry=tools,
        )

    def test_empty_capability_profile_allows_all_tools(self) -> None:
        builder = self._tool_builder({"tool-a": {}, "tool-b": {}})
        scena = _scena([_stage("s1")])
        plan = builder.build(scena, _context(tools=()))
        # Empty tools = no restriction → all allowed
        self.assertTrue(plan.tool_policies["tool-a"].allowed)
        self.assertTrue(plan.tool_policies["tool-b"].allowed)

    def test_explicit_allowlist_blocks_unlisted_tools(self) -> None:
        builder = self._tool_builder({"tool-a": {}, "tool-b": {}})
        scena = _scena([_stage("s1")])
        plan = builder.build(scena, _context(tools=("tool-a",)))
        self.assertTrue(plan.tool_policies["tool-a"].allowed)
        self.assertFalse(plan.tool_policies["tool-b"].allowed)

    def test_governance_denylist_blocks_tool(self) -> None:
        builder = self._tool_builder({"tool-a": {}, "tool-b": {}})
        scena = _scena([_stage("s1")])
        ctx = _context(governance_metadata={"tool_denylist": ["tool-a"]})
        plan = builder.build(scena, ctx)
        self.assertFalse(plan.tool_policies["tool-a"].allowed)
        self.assertTrue(plan.tool_policies["tool-b"].allowed)

    def test_tool_rate_limit_from_registry(self) -> None:
        builder = self._tool_builder({"tool-x": {"rate_limit_per_stage": 5}})
        scena = _scena([_stage("s1")])
        plan = builder.build(scena, _context())
        self.assertEqual(plan.tool_policies["tool-x"].rate_limit_per_stage, 5)

    def test_empty_tool_registry_produces_no_tool_policies(self) -> None:
        scena = _scena([_stage("s1")])
        plan = _builder(tool_registry={}).build(scena, _context())
        self.assertEqual(plan.tool_policies, {})


class TestDeterminism(unittest.TestCase):
    """AC-10: Same inputs → identical plans."""

    def test_same_scena_produces_identical_entry(self) -> None:
        scena = _scena(
            [_stage("s-a"), _stage("s-b"), _stage("s-c")],
            [_transition("s-a", "s-b"), _transition("s-b", "s-c")],
        )
        ctx = _context()
        plan1 = _builder().build(scena, ctx)
        plan2 = _builder().build(scena, ctx)
        self.assertEqual(plan1.entry_stage_id, plan2.entry_stage_id)

    def test_stage_index_ordering_is_lexicographic(self) -> None:
        scena = _scena([_stage("z-stage"), _stage("a-stage"), _stage("m-stage")], [])
        plan = _builder().build(scena, _context())
        ids = list(plan.stages_by_id.keys())
        self.assertEqual(ids, sorted(ids))

    def test_transition_graph_outgoing_sorted(self) -> None:
        # Two outgoing edges from s-a — both transition_ids must be sorted.
        scena = _scena(
            [_stage("s-a"), _stage("s-b"), _stage("s-c")],
            [_transition("s-a", "s-c", index=1), _transition("s-a", "s-b", index=0)],
        )
        plan = _builder().build(scena, _context())
        ids = [t.transition_id for t in plan.transition_graph["s-a"]]
        self.assertEqual(ids, sorted(ids))


class TestErrorCases(unittest.TestCase):
    """AC-11/12/13/14/15: Error handling."""

    def test_no_stages_raises_validation_error(self) -> None:
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(CanonicalScena(name="empty", stages=()), _context())

    def test_unknown_transition_source_raises(self) -> None:
        scena = _scena([_stage("s1")], [_transition("ghost", "s1")])
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())

    def test_unknown_transition_target_raises(self) -> None:
        scena = _scena([_stage("s1")], [_transition("s1", "ghost")])
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())

    def test_governance_resolver_returns_none_raises(self) -> None:
        builder = ExecutablePlanBuilder(
            governance_resolver=lambda _: None,
            tool_registry={},
        )
        scena = _scena([_stage("s1")])
        with self.assertRaises(ExecutablePlanGovernanceError):
            builder.build(scena, _context())

    def test_invalid_metadata_entry_stage_raises(self) -> None:
        meta = CanonicalMetadata(values={"entry_stage_id": "no-such-stage"})
        scena = CanonicalScena(name="bad", stages=(_stage("s1"),), metadata=meta)
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())

    def test_fatal_scena_error_raises(self) -> None:
        err = CanonicalError(severity="fatal", code="SCHEMA_VIOLATION", message="bad schema")
        scena = CanonicalScena(name="broken", stages=(_stage("s1"),), errors=(err,))
        with self.assertRaises(ExecutablePlanValidationError):
            _builder().build(scena, _context())

    def test_non_fatal_scena_error_does_not_raise(self) -> None:
        err = CanonicalError(severity="warning", code="WARN_001", message="minor issue")
        scena = CanonicalScena(name="warn", stages=(_stage("s1"),), errors=(err,))
        # Should not raise — warnings are tolerated.
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.entry_stage_id, "s1")


class TestTransitionByName(unittest.TestCase):
    """Transitions may reference stages by name rather than id."""

    def test_transition_by_stage_name_resolves(self) -> None:
        stage_a = CanonicalStage(id="sid-a", name="alpha", type="prompt")
        stage_b = CanonicalStage(id="sid-b", name="beta", type="prompt")
        # Transition references by name, not id.
        trans = _transition("alpha", "beta")
        scena = CanonicalScena(name="by-name", stages=(stage_a, stage_b), transitions=(trans,))
        plan = _builder().build(scena, _context())
        self.assertEqual(plan.transition_graph["sid-a"][0].to_stage_id, "sid-b")


class TestPlanInvariants(unittest.TestCase):
    """Basic structural invariants of the produced ExecutablePlan."""

    def test_stage_policies_keyed_by_stage_id(self) -> None:
        scena = _scena([_stage("s1"), _stage("s2")])
        plan = _builder().build(scena, _context())
        self.assertEqual(set(plan.stage_policies), {"s1", "s2"})

    def test_entry_stage_exists_in_stages_by_id(self) -> None:
        scena = _scena([_stage("s1"), _stage("s2")], [_transition("s1", "s2")])
        plan = _builder().build(scena, _context())
        self.assertIn(plan.entry_stage_id, plan.stages_by_id)

    def test_all_transition_targets_in_stage_index(self) -> None:
        scena = _scena(
            [_stage("s-a"), _stage("s-b"), _stage("s-c")],
            [_transition("s-a", "s-b"), _transition("s-b", "s-c")],
        )
        plan = _builder().build(scena, _context())
        stage_ids = set(plan.stages_by_id)
        for transitions in plan.transition_graph.values():
            for t in transitions:
                self.assertIn(t.to_stage_id, stage_ids)


if __name__ == "__main__":
    unittest.main()
