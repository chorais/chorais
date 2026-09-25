"""Tests for X.8.8.1 — Bootstrap Governance Integration.

Verifies that:
1. Bootstrap execution cannot proceed without governance approval
2. Scena validation uses authoritative governance, not shadow
3. Bootstrap transitions are subject to lifecycle, precedence, and governance
4. All bypasses and fallback paths are removed
5. Governance metadata is available at bootstrap time
"""

from __future__ import annotations

import unittest
from unittest.mock import MagicMock, patch

from chord.bootstrap.run_chord import (
    _GovernedBootstrapStageExecutor,
    _GovernedBootstrapTransitionRouter,
)
from chord.errors import ChordRuntimeError
from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.precedence_engine import PrecedenceArbitrationEngine
from chorais.governor.models import GovernorDecision, TokenUsage
from chorais.runtime.runtime_classes import PersonaRuntimeContext, RuntimeState, StageResult


def _make_governed_executor(governor: MagicMock) -> tuple:
    """Build a governed executor whose stage work is delegated to a stub.

    Production is gate-then-delegate: gates pass → stage_executor.execute(...);
    denied → canonical error result without delegation. The stub preserves the
    pre-delegation observable shape so assertions cover both contracts.
    """
    stub = MagicMock(name="stage_executor")
    stub.execute.return_value = StageResult(
        status="success",
        outputs={"stage:Start": {"governance_approved": True}},
    )
    return (
        _GovernedBootstrapStageExecutor(governor_runtime=governor, stage_executor=stub),
        stub,
    )


# ── AC1: Bootstrap Governance Enforcement ──────────────────────────────────

class TestBootstrapGovernanceEnforcement(unittest.TestCase):
    """AC1 — Bootstrap execution fails if governance denies execution."""

    def test_governed_executor_blocks_denied_execution(self) -> None:
        """T1: Governed executor prevents execution when governance denies."""
        mock_governor = MagicMock(spec=GovernorRuntime)
        mock_decision = GovernorDecision(
            is_allowed=False,
            reason="token_budget_exceeded",
            token_usage=TokenUsage(
                input_tokens=1000,
                output_tokens=0,
                total_tokens=1000,
                provider_name="test",
            ),
            metadata={"violations": ["token_budget"]},
        )
        mock_governor.check_and_gate.return_value = mock_decision

        executor, stub = _make_governed_executor(mock_governor)

        context = PersonaRuntimeContext(
            persona_id="test:persona",
            correlation_id="test:corr",
            governance_profile_id="strict",
            initial_payload={
                "metadata": {
                    "governance": {
                        "governanceId": "strict",
                        "governance_schema_version": "chorais-governance:1.0.0",
                        "namespace": "chord.bootstrap",
                        "policySet": "strict",
                    }
                }
            },
            initial_memory_handles=(),
            capability_profile=MagicMock(providers=("test",)),
            provider_registry_ref="test:registry",
            randomness_seed="test:seed",
            runtime_clock=MagicMock(),
            trace_id="test:trace",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            governance_metadata={"profile_id": "strict"},
        )
        
        state = RuntimeState(current_stage_id="Start")
        result = executor.execute(context, MagicMock(), state, "Start")

        self.assertEqual(result.status, "error")
        self.assertTrue(len(result.errors) > 0)
        self.assertIn("execution_denied", result.errors[0]["code"])
        stub.execute.assert_not_called()

    def test_governed_executor_allows_approved_execution(self) -> None:
        """T2: Governed executor permits execution when governance allows."""
        mock_governor = MagicMock(spec=GovernorRuntime)
        mock_decision = GovernorDecision(
            is_allowed=True,
            reason="allowed",
            token_usage=TokenUsage(
                input_tokens=10,
                output_tokens=5,
                total_tokens=15,
                provider_name="test",
            ),
            metadata={"violations": []},
        )
        mock_governor.check_and_gate.return_value = mock_decision

        executor, stub = _make_governed_executor(mock_governor)

        context = PersonaRuntimeContext(
            persona_id="test:persona",
            correlation_id="test:corr",
            governance_profile_id="default",
            initial_payload={
                "metadata": {
                    "governance": {
                        "governanceId": "default",
                        "governance_schema_version": "chorais-governance:1.0.0",
                        "namespace": "chord.bootstrap",
                        "policySet": "default",
                    }
                }
            },
            initial_memory_handles=(),
            capability_profile=MagicMock(providers=("test",)),
            provider_registry_ref="test:registry",
            randomness_seed="test:seed",
            runtime_clock=MagicMock(),
            trace_id="test:trace",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            governance_metadata={"profile_id": "default"},
        )

        state = RuntimeState(current_stage_id="Start")
        result = executor.execute(context, MagicMock(), state, "Start")

        self.assertEqual(result.status, "success")
        self.assertEqual(len(result.errors), 0)
        self.assertIn("stage:Start", result.outputs)
        self.assertTrue(result.outputs["stage:Start"]["governance_approved"])
        mock_governor.check_and_gate.assert_called_once()
        stub.execute.assert_called_once()


# ── AC2: No Shadow Governance ──────────────────────────────────────────────

class TestNoShadowGovernance(unittest.TestCase):
    """AC2 — No shadow governance calls appear in bootstrap path."""

    def test_bootstrap_uses_authoritative_governor(self) -> None:
        """Bootstrap must use GovernorRuntime.check_and_gate, not shadow."""
        import inspect
        from chord.bootstrap import run_chord

        source = inspect.getsource(run_chord)
        self.assertIn("GovernorRuntime", source)
        self.assertNotIn("shadow_governor", source)

    def test_bootstrap_executor_calls_check_and_gate(self) -> None:
        """Executor must call authoritative check_and_gate."""
        mock_governor = MagicMock(spec=GovernorRuntime)
        mock_decision = GovernorDecision(
            is_allowed=True,
            reason="allowed",
            token_usage=TokenUsage(
                input_tokens=1,
                output_tokens=0,
                total_tokens=1,
                provider_name="test",
            ),
            metadata={},
        )
        mock_governor.check_and_gate.return_value = mock_decision

        executor, stub = _make_governed_executor(mock_governor)
        context = PersonaRuntimeContext(
            persona_id="test",
            correlation_id="test",
            governance_profile_id="default",
            initial_payload={
                "metadata": {
                    "governance": {
                        "governanceId": "default",
                        "governance_schema_version": "chorais-governance:1.0.0",
                        "namespace": "chord.bootstrap",
                        "policySet": "default",
                    }
                }
            },
            initial_memory_handles=(),
            capability_profile=MagicMock(providers=("test",)),
            provider_registry_ref="test",
            randomness_seed="test",
            runtime_clock=MagicMock(),
            trace_id="test",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            governance_metadata={"profile_id": "default"},
        )
        state = RuntimeState(current_stage_id="Start")

        executor.execute(context, MagicMock(), state, "Start")
        mock_governor.check_and_gate.assert_called_once()
        stub.execute.assert_called_once()


# ── AC3: Precedence Enforcement ────────────────────────────────────────────

class TestPrecedenceEnforcement(unittest.TestCase):
    """AC3 — Bootstrap fails on precedence conflicts."""

    def test_router_integrates_precedence_engine(self) -> None:
        """Router must be initialized with PrecedenceArbitrationEngine."""
        engine = PrecedenceArbitrationEngine()
        router = _GovernedBootstrapTransitionRouter(precedence_engine=engine)
        
        self.assertIsInstance(router.precedence_engine, PrecedenceArbitrationEngine)

    def test_router_handles_single_transition_deterministically(self) -> None:
        """Single transition should proceed without conflict."""
        engine = PrecedenceArbitrationEngine()
        router = _GovernedBootstrapTransitionRouter(precedence_engine=engine)

        mock_plan = MagicMock()
        mock_plan.transition_graph = {"Start": [MagicMock(priority=0, transition_id="t1", to_stage_id="Next")]}
        mock_plan.stages_by_id = {}

        context = MagicMock()
        state = RuntimeState(current_stage_id="Start")
        stage_result = MagicMock()

        result = router.route(context=context, plan=mock_plan, state=state, stage_result=stage_result)

        self.assertEqual(result.kind, "next_stage")
        self.assertEqual(result.next_stage_id, "Next")


# ── AC4: Shim Lifecycle Enforcement ────────────────────────────────────────

class TestShimLifecycleEnforcement(unittest.TestCase):
    """AC4 — Bootstrap fails on lifecycle violations."""

    def test_router_enforces_shim_lifecycle_active(self) -> None:
        """Active stage should transition normally."""
        engine = PrecedenceArbitrationEngine()
        router = _GovernedBootstrapTransitionRouter(precedence_engine=engine)

        mock_stage = MagicMock()
        mock_stage.lifecycle_stage = "active"
        mock_stage.source_type = "workspace"
        mock_stage.shim_used = False

        mock_plan = MagicMock()
        mock_plan.transition_graph = {"Start": [MagicMock(priority=0, transition_id="t1", to_stage_id="Active")]}
        mock_plan.stages_by_id = {"Active": mock_stage}

        context = MagicMock()
        state = RuntimeState(current_stage_id="Start")
        stage_result = MagicMock()

        result = router.route(context=context, plan=mock_plan, state=state, stage_result=stage_result)

        self.assertEqual(result.kind, "next_stage")

    def test_router_blocks_forbidden_stage(self) -> None:
        """Forbidden stage should terminate with lifecycle error."""
        engine = PrecedenceArbitrationEngine()
        router = _GovernedBootstrapTransitionRouter(precedence_engine=engine)

        mock_stage = MagicMock()
        mock_stage.lifecycle_stage = "forbidden"
        mock_stage.source_type = "shim"
        mock_stage.shim_used = True

        mock_plan = MagicMock()
        mock_plan.transition_graph = {"Start": [MagicMock(priority=0, transition_id="t1", to_stage_id="Forbidden")]}
        mock_plan.stages_by_id = {"Forbidden": mock_stage}

        context = MagicMock()
        state = RuntimeState(current_stage_id="Start")
        stage_result = MagicMock()

        result = router.route(context=context, plan=mock_plan, state=state, stage_result=stage_result)

        self.assertEqual(result.kind, "terminate_error")
        self.assertEqual(result.termination_reason, "lifecycle_violation")


# ── AC5: Metadata Completeness ─────────────────────────────────────────────

class TestMetadataCompleteness(unittest.TestCase):
    """AC5 — Bootstrap enforces canonical governance metadata semantics."""

    def test_executor_allows_ungoverned_flow_without_governance_metadata(self) -> None:
        # B-category test retirement: missing-context hard-fail is obsolete post-P02.
        """Ungoverned bootstrap flow succeeds when governance_metadata is omitted."""
        mock_governor = MagicMock(spec=GovernorRuntime)
        executor, stub = _make_governed_executor(mock_governor)

        context = PersonaRuntimeContext(
            persona_id="test",
            correlation_id="test",
            governance_profile_id="default",
            initial_payload={},
            initial_memory_handles=(),
            capability_profile=MagicMock(),
            provider_registry_ref="test",
            randomness_seed="test",
            runtime_clock=MagicMock(),
            trace_id="test",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            # governance_metadata defaults to {} when not provided
        )

        state = RuntimeState(current_stage_id="Start")
        result = executor.execute(context, MagicMock(), state, "Start")

        self.assertEqual(result.status, "success")
        self.assertEqual(result.errors, [])
        stub.execute.assert_called_once()

    def test_executor_rejects_deprecated_governance_metadata_field(self) -> None:
        """Executor must fail when deprecated metadata['governance_metadata'] is used."""
        mock_governor = MagicMock(spec=GovernorRuntime)
        executor, stub = _make_governed_executor(mock_governor)

        context = PersonaRuntimeContext(
            persona_id="test",
            correlation_id="test",
            governance_profile_id="default",
            initial_payload={"metadata": {"governance_metadata": {"profile_id": "default"}}},
            initial_memory_handles=(),
            capability_profile=MagicMock(),
            provider_registry_ref="test",
            randomness_seed="test",
            runtime_clock=MagicMock(),
            trace_id="test",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            governance_metadata={"profile_id": "default"},
        )

        state = RuntimeState(current_stage_id="Start")
        result = executor.execute(context, MagicMock(), state, "Start")

        self.assertEqual(result.status, "error")
        self.assertIn("invalid_metadata", result.errors[0]["code"])
        stub.execute.assert_not_called()


# ── AC6: No Bypass Paths ───────────────────────────────────────────────────

class TestNoBypasses(unittest.TestCase):
    """AC6 — Audit confirms no bootstrap path bypasses governance."""

    def test_no_legacy_no_op_executor(self) -> None:
        """Legacy _BootstrapStageExecutor must not exist."""
        from chord.bootstrap import run_chord
        self.assertFalse(hasattr(run_chord, "_BootstrapStageExecutor"))

    def test_no_legacy_no_op_router(self) -> None:
        """Legacy _BootstrapTransitionRouter must not exist."""
        from chord.bootstrap import run_chord
        self.assertFalse(hasattr(run_chord, "_BootstrapTransitionRouter"))

    def test_all_executors_are_governed(self) -> None:
        """All stage executors must be governed versions."""
        import inspect
        from chord.bootstrap import run_chord

        source = inspect.getsource(run_chord.run_chord_source)
        self.assertIn("_GovernedBootstrapStageExecutor", source)
        self.assertNotIn("_BootstrapStageExecutor()", source)

    def test_all_routers_are_governed(self) -> None:
        """All transition routers must be governed versions."""
        import inspect
        from chord.bootstrap import run_chord

        source = inspect.getsource(run_chord.run_chord_source)
        self.assertIn("_GovernedBootstrapTransitionRouter", source)
        self.assertNotIn("_BootstrapTransitionRouter()", source)


# ── AC7: Deterministic Behaviour ───────────────────────────────────────────

class TestDeterministicBehaviour(unittest.TestCase):
    """AC7 — Given identical scena + metadata, governance decisions are deterministic."""

    def test_same_governance_produces_same_result_shape(self) -> None:
        """Same scena with same governance should produce same result shape."""
        mock_governor_1 = MagicMock(spec=GovernorRuntime)
        mock_decision_1 = GovernorDecision(
            is_allowed=True,
            reason="allowed",
            token_usage=TokenUsage(
                input_tokens=1,
                output_tokens=0,
                total_tokens=1,
                provider_name="test",
            ),
            metadata={},
        )
        mock_governor_1.check_and_gate.return_value = mock_decision_1

        mock_governor_2 = MagicMock(spec=GovernorRuntime)
        mock_decision_2 = GovernorDecision(
            is_allowed=True,
            reason="allowed",
            token_usage=TokenUsage(
                input_tokens=1,
                output_tokens=0,
                total_tokens=1,
                provider_name="test",
            ),
            metadata={},
        )
        mock_governor_2.check_and_gate.return_value = mock_decision_2

        executor_1, stub_1 = _make_governed_executor(mock_governor_1)
        executor_2, stub_2 = _make_governed_executor(mock_governor_2)

        context = PersonaRuntimeContext(
            persona_id="test",
            correlation_id="test",
            governance_profile_id="default",
            initial_payload={},
            initial_memory_handles=(),
            capability_profile=MagicMock(providers=("test",)),
            provider_registry_ref="test",
            randomness_seed="test",
            runtime_clock=MagicMock(),
            trace_id="test",
            execution_limits={},
            provider_bindings={},
            memory_bindings={},
            governance_metadata={"profile_id": "default"},
        )

        state = RuntimeState(current_stage_id="Start")

        result_1 = executor_1.execute(context, MagicMock(), state, "Start")
        result_2 = executor_2.execute(context, MagicMock(), state, "Start")

        self.assertEqual(result_1.status, result_2.status)
        self.assertEqual(len(result_1.errors), len(result_2.errors))
        if "stage:Start" in result_1.outputs:
            self.assertEqual(
                result_1.outputs["stage:Start"]["governance_approved"],
                result_2.outputs["stage:Start"]["governance_approved"],
            )
        stub_1.execute.assert_called_once()
        stub_2.execute.assert_called_once()


if __name__ == "__main__":
    unittest.main()
