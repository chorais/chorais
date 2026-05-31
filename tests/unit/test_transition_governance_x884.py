"""Unit tests for X.8.8.4 — Persona/Cluster Transition Governance Enforcement."""

from __future__ import annotations

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    project_governance_metadata,
)
from chorais.execution.orchestrator.runtime import ScenaOrchestratorRuntime
from chorais.orchestrator.models import (
    ExecutionGraph,
    OrchestratorSignal,
    OrchestratorStage,
    TransitionGovernanceError,
)
from chorais.providers.models import ProviderResponse


def _build_valid_governance_metadata(entry_name: str) -> dict[str, object]:
    """Build valid governance metadata dict that passes X.8.8.3 validation."""
    gov_meta = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="transition",
            entry_name=entry_name,
            source_type="entry_point",
            layer="runtime_orchestrator",
        ),
    )
    payload = gov_meta.canonical_payload()
    # Add profile_id which is required by runtime stage enforcement
    payload["profile_id"] = "default"
    return payload


class TestTransitionGovernanceEnforcement:
    """Test X.8.8.4 governance enforcement for persona and cluster transitions."""

    @staticmethod
    def _context(*, include_governance: bool = True) -> SimpleNamespace:
        """Build test execution context."""
        metadata: dict[str, object] = {
            "token_usage": {
                "input_tokens": 5,
                "output_tokens": 0,
                "total_tokens": 5,
                "provider_name": "openai",
            }
        }
        if include_governance:
            # Include valid governance metadata
            metadata["governance"] = _build_valid_governance_metadata("transition")

        return SimpleNamespace(
            scena_context=SimpleNamespace(
                resources_effective_ir=SimpleNamespace(name="TestScena")
            ),
            metadata=metadata,
            persona_id="Persona@A",
            cluster_id="Cluster@A",
        )

    @staticmethod
    def _signal() -> OrchestratorSignal:
        """Build test orchestrator signal."""
        return OrchestratorSignal(
            text="test signal",
            source="user",
            metadata={
                "token_usage": {
                    "input_tokens": 5,
                    "output_tokens": 0,
                    "total_tokens": 5,
                    "provider_name": "openai",
                }
            },
            timestamp=datetime(2026, 5, 18, tzinfo=timezone.utc),
        )

    @staticmethod
    def _runtime(governor: Mock) -> ScenaOrchestratorRuntime:
        """Build test runtime with mocked dependencies."""
        ingress_runtime = Mock()
        ingress_runtime.route.return_value = SimpleNamespace(
            is_allowed=True, policy_applied="default"
        )

        safety_runtime = Mock()
        safety_runtime.evaluate.return_value = SimpleNamespace(
            is_safe=True, violations=tuple(), reason="ok"
        )

        provider_runtime = Mock()
        provider_runtime.invoke.return_value = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4.1",
            output_text="answer",
            raw_output={},
            latency_ms=5.0,
        )

        memory_runtime = Mock()
        memory_runtime.execute.return_value = {"is_success": True, "query": "ok"}

        return ScenaOrchestratorRuntime(
            ingress_runtime=ingress_runtime,
            safety_runtime=safety_runtime,
            governor_runtime=governor,
            provider_runtime=provider_runtime,
            memory_runtime=memory_runtime,
        )

    @staticmethod
    def _allowed_decision() -> SimpleNamespace:
        """Build allowed governance decision."""
        return SimpleNamespace(
            is_allowed=True, reason="allowed", metadata={"violations": []}
        )

    @staticmethod
    def _denied_decision(reason: str = "denied") -> SimpleNamespace:
        """Build denied governance decision."""
        return SimpleNamespace(
            is_allowed=False, reason=reason, metadata={"violations": ["test"]}
        )

    def test_persona_transition_with_governance_metadata_in_context_succeeds(
        self,
    ) -> None:
        """Persona transition should succeed when governance metadata is in context."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._allowed_decision(),  # persona
            self._allowed_decision(),  # cluster
            self._allowed_decision(),  # finalize
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona", "persona", metadata={"transition_to": "Persona@B"}, order=5
            ),
            OrchestratorStage(
                "cluster", "cluster", metadata={"transition_to": "Cluster@B"}, order=6
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is True
        assert ctx.persona_id == "Persona@B"
        assert ctx.cluster_id == "Cluster@B"

    def test_persona_transition_with_governance_metadata_in_stage_succeeds(self) -> None:
        """Persona transition should succeed when governance metadata is in stage (overrides context)."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._allowed_decision(),  # persona
            self._allowed_decision(),  # cluster
            self._allowed_decision(),  # finalize
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)  # Include context governance

        # Add stage-specific governance metadata
        gov_meta_persona = _build_valid_governance_metadata("Persona@B")
        gov_meta_cluster = _build_valid_governance_metadata("Cluster@B")

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona",
                "persona",
                metadata={
                    "transition_to": "Persona@B",
                    "governance": gov_meta_persona,
                },
                order=5,
            ),
            OrchestratorStage(
                "cluster",
                "cluster",
                metadata={
                    "transition_to": "Cluster@B",
                    "governance": gov_meta_cluster,
                },
                order=6,
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is True
        assert ctx.persona_id == "Persona@B"
        assert ctx.cluster_id == "Cluster@B"

    def test_persona_transition_with_missing_governance_metadata_at_stage_uses_context(self) -> None:
        """Persona transition should use context governance metadata when stage metadata is absent."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._allowed_decision(),  # persona
            self._allowed_decision(),  # cluster
            self._allowed_decision(),  # finalize
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona", 
                "persona",
                metadata={"transition_to": "Persona@B"},  # No governance_metadata in stage
                order=5,
            ),
            OrchestratorStage(
                "cluster",
                "cluster",
                metadata={"transition_to": "Cluster@B"},  # No governance_metadata in stage
                order=6,
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is True
        assert ctx.persona_id == "Persona@B"
        assert ctx.cluster_id == "Cluster@B"

    def test_cluster_transition_validates_stage_specific_governance_metadata(self) -> None:
        """Cluster transition should validate stage-specific governance metadata if provided."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._allowed_decision(),  # persona
            self._allowed_decision(),  # cluster (but transition will fail)
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        # Create invalid governance metadata by removing profile_id
        bad_meta = _build_valid_governance_metadata("Cluster@B")
        del bad_meta["profile_id"]  # Remove profile_id

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona",
                "persona",
                metadata={"transition_to": "Persona@B"},
                order=5,
            ),
            OrchestratorStage(
                "cluster",
                "cluster",
                metadata={
                    "transition_to": "Cluster@B",
                    "governance": bad_meta,  # Missing profile_id
                },
                order=6,
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        # Stage passes governance check but transition validation fails
        assert decision.is_allowed is False
        assert ctx.cluster_id == "Cluster@A"  # Not transitioned
        assert decision.metadata["blocked_at_stage"] == "cluster"

        blocked = decision.stage_results[-1]
        assert blocked.stage.stage_type == "cluster"
        assert blocked.is_success is False

    def test_transition_rejects_deprecated_stage_governance_metadata_field(self) -> None:
        """Transition should fail when stage uses deprecated governance_metadata field."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona",
                "persona",
                metadata={
                    "transition_to": "Persona@B",
                    "governance_metadata": _build_valid_governance_metadata("Persona@B"),
                },
                order=5,
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is False
        assert decision.metadata["blocked_at_stage"] == "persona"
        blocked = decision.stage_results[-1]
        assert blocked.stage.stage_type == "persona"
        assert blocked.is_success is False

    def test_transition_prefers_stage_canonical_governance_when_alias_also_present(self) -> None:
        """Transition should succeed when canonical stage governance is present, even if deprecated alias is also present."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
            self._allowed_decision(),
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        gov_meta = _build_valid_governance_metadata("Persona@B")

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona",
                "persona",
                metadata={
                    "transition_to": "Persona@B",
                    "governance": gov_meta,
                    "governance_metadata": {"profile_id": "deprecated"},
                },
                order=5,
            ),
            OrchestratorStage("finalize", "finalize", order=6),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is True
        assert ctx.persona_id == "Persona@B"

    def test_transition_governance_error_has_correct_fields(self) -> None:
        """TransitionGovernanceError should include correct transition details."""
        error = TransitionGovernanceError(
            "Test transition blocked",
            code="X8830",
            transition_type="persona",
            target="Persona@B",
            governance_details={"severity": "error"},
            scena_name="TestScena",
        )

        assert error.code == "X8830"
        assert error.transition_type == "persona"
        assert error.target == "Persona@B"
        assert error.governance_details == {"severity": "error"}
        assert error.scena_name == "TestScena"

    def test_transition_governance_error_inheritance(self) -> None:
        """TransitionGovernanceError should inherit from OrchestratorRuntimeError."""
        from chorais.orchestrator.models import OrchestratorRuntimeError

        error = TransitionGovernanceError(
            "Test",
            code="X8830",
            transition_type="cluster",
            target="Cluster@B",
        )

        assert isinstance(error, OrchestratorRuntimeError)
        assert isinstance(error, RuntimeError)

    def test_both_persona_and_cluster_transitions_blocked_at_persona_stage(self) -> None:
        """Both persona and cluster transitions should be governed in sequence."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._denied_decision("persona_blocked"),  # persona blocked
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona", "persona", metadata={"transition_to": "Persona@B"}, order=5
            ),
            OrchestratorStage(
                "cluster", "cluster", metadata={"transition_to": "Cluster@B"}, order=6
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is False
        assert ctx.persona_id == "Persona@A"
        assert ctx.cluster_id == "Cluster@A"
        assert decision.metadata["blocked_at_stage"] == "persona"

    def test_persona_transitions_allow_cluster_transitions_when_both_governed(self) -> None:
        """Both transitions should succeed when both have governance approval."""
        governor = Mock()
        governor.check_and_gate.side_effect = [
            self._allowed_decision(),  # ingress
            self._allowed_decision(),  # safety
            self._allowed_decision(),  # governor
            self._allowed_decision(),  # provider
            self._allowed_decision(),  # memory
            self._allowed_decision(),  # persona
            self._allowed_decision(),  # cluster
            self._allowed_decision(),  # finalize
        ]

        runtime = self._runtime(governor)
        ctx = self._context(include_governance=True)

        stages = [
            OrchestratorStage("ingress", "ingress", order=0),
            OrchestratorStage("safety", "safety", order=1),
            OrchestratorStage("governor", "governor", order=2),
            OrchestratorStage("provider", "provider", order=3),
            OrchestratorStage("memory", "memory", order=4),
            OrchestratorStage(
                "persona", "persona", metadata={"transition_to": "Persona@B"}, order=5
            ),
            OrchestratorStage(
                "cluster", "cluster", metadata={"transition_to": "Cluster@B"}, order=6
            ),
            OrchestratorStage("finalize", "finalize", order=7),
        ]
        graph = ExecutionGraph(
            stages=stages,
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider"],
                "provider": ["memory"],
                "memory": ["persona"],
                "persona": ["cluster"],
                "cluster": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, self._signal(), graph)

        assert decision.is_allowed is True
        assert ctx.persona_id == "Persona@B"
        assert ctx.cluster_id == "Cluster@B"
