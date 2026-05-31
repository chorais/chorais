"""X.8.2.G — Compatibility evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.compatibility import CompatibilityEvaluator
from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)


def _compatibility_contract(**overrides: Any) -> dict[str, Any]:
    base = {
        "required_capabilities": ["streaming", "tool_calling"],
        "provided_capabilities": ["streaming", "tool_calling", "multi_turn_memory", "json"],
        "capability_versions": {"streaming": "2.0.0", "tool_calling": "1.1.0"},
        "capability_version_rules": {"streaming": "1.5.0", "tool_calling": "1.0.0"},
        "scena_step_compatibility_rules": {
            "required_step_capabilities": ["deterministic"],
        },
        "persona_provider_compatibility_rules": {"enabled": True},
        "pipe_provider_compatibility_rules": {"enabled": True},
        "persona_pipe_compatibility_rules": {"enabled": True},
        "scena_parameter_compatibility_rules": {
            "required_parameters": {"temperature": "float"},
            "disallowed_parameters": ["unsafe_mode"],
        },
        "federated_compatibility_rules": {
            "allow_federated_assets": True,
            "required_federated_capabilities": ["streaming"],
            "require_version_prefix_match": True,
        },
        "version_compatibility_rules": {
            "min_provider_version": "2.0.0",
            "min_persona_version": "1.0.0",
            "min_pipe_version": "1.0.0",
            "require_scena_provider_major_match": True,
        },
        "deprecation_rules": {
            "deprecated_capabilities": ["legacy_mode"],
            "allow_deprecated_capabilities": False,
            "deprecated_versions": {"provider": "1.0.0"},
            "allow_deprecated_versions": False,
        },
        "environment_compatibility_rules": {
            "required_execution_capabilities": ["network"],
        },
        "metadata_compatibility_rules": {
            "must_match_fields": ["modality"],
            "contradiction_pairs": [
                {"field": "tenant", "left_scope": "scena", "right_scope": "federated"},
            ],
        },
        "allow_failed_execution": False,
    }
    base.update(overrides)
    return base


def _metadata(
    *,
    compatibility: dict[str, Any] | None = None,
    lifecycle: dict[str, Any] | None = None,
    capability_contracts: dict[str, Any] | None = None,
) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"compatibility_contract": compatibility or _compatibility_contract()},
        lifecycle_metadata=lifecycle or {"state": "ACTIVE"},
        capability_contracts=capability_contracts or {},
    )


def _context() -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 18, 0, tzinfo=timezone.utc),
    )


def _subject(**overrides: Any) -> dict[str, Any]:
    base = {
        "id": "run-1",
        "name": "run-1",
        "category": "scenas",
        "operation": "scena_execution",
        "provided_capabilities": ["streaming", "tool_calling", "multi_turn_memory", "json", "legacy_mode"],
        "provider_capabilities": ["streaming", "tool_calling"],
        "persona_capabilities": ["multi_turn_memory"],
        "pipe_capabilities": ["json"],
        "execution_environment": {
            "gpu_available": True,
            "capabilities": ["network", "cpu"],
        },
        "scena_steps": [
            {
                "requires_streaming": True,
                "requires_multi_turn_memory": True,
                "required_pipe_data_type": "json",
                "requires_gpu": False,
                "required_execution_context_capabilities": ["network"],
                "capabilities": ["deterministic"],
            }
        ],
        "scena_parameters": {"temperature": 0.2},
        "scena_metadata": {"modality": "text", "tenant": "t1"},
        "provider_metadata": {"modality": "text"},
        "persona_metadata": {"style": "analyst"},
        "pipe_metadata": {"format": "json"},
        "federated_metadata": {"tenant": "t1"},
        "provider_version": "2.1.0",
        "persona_version": "1.2.0",
        "pipe_version": "1.0.0",
        "scena_version": "2.0.0",
        "federated_version": "2.9.0",
        "is_federated": True,
        "federated_capabilities": ["streaming", "json"],
        "capability_versions": {"streaming": "2.1.0", "tool_calling": "1.1.0"},
        "compatibility_ambiguous": False,
    }
    base.update(overrides)
    return base


class _PassthroughEvaluator:
    def __init__(self, name: str, calls: list[str]) -> None:
        self.evaluator_name = name
        self._calls = calls

    def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self._calls.append(self.evaluator_name)
        return EvaluatorResult(allowed=True)


def test_missing_compatibility_contract_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    result = evaluator.evaluate(subject=_subject(), metadata=EvaluatorMetadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP01" for d in result.diagnostics)


def test_malformed_compatibility_contract_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(compatibility={"required_capabilities": []}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7CP03" for d in result.diagnostics)


def test_missing_required_capability_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(provided_capabilities=["streaming"])
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP10" for d in result.diagnostics)


def test_incompatible_capability_version_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(capability_versions={"streaming": "1.0.0", "tool_calling": "1.1.0"})
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP11" for d in result.diagnostics)


def test_deprecated_capability_disallowed_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    result = evaluator.evaluate(subject=_subject(), metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP12" for d in result.diagnostics)


def test_step_requires_streaming_blocks_when_provider_lacks_support() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(provider_capabilities=["tool_calling"])
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP22" for d in result.diagnostics)


def test_step_requires_gpu_blocks_when_env_cpu_only() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(
        execution_environment={"gpu_available": False, "capabilities": ["network", "cpu"]},
        scena_steps=[
            {
                "requires_streaming": False,
                "requires_multi_turn_memory": False,
                "required_pipe_data_type": "json",
                "requires_gpu": True,
                "required_execution_context_capabilities": [],
                "capabilities": ["deterministic"],
            }
        ],
    )
    contract = _compatibility_contract(
        required_capabilities=["streaming"],
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        },
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP25" for d in result.diagnostics)


def test_missing_required_parameter_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(scena_parameters={})
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP30" for d in result.diagnostics)


def test_metadata_contradiction_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(scena_metadata={"modality": "text", "tenant": "A"}, federated_metadata={"tenant": "B"})
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP43" for d in result.diagnostics)


def test_incompatible_major_versions_block() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(scena_version="3.0.0", provider_version="2.1.0")
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP53" for d in result.diagnostics)


def test_federated_assets_disallowed_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    subject = _subject(is_federated=True)
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        },
        federated_compatibility_rules={
            "allow_federated_assets": False,
            "required_federated_capabilities": [],
            "require_version_prefix_match": False,
        },
    )
    result = evaluator.evaluate(subject=subject, metadata=_metadata(compatibility=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7CP60" for d in result.diagnostics)


def test_lifecycle_archived_execution_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution", provided_capabilities=["streaming", "tool_calling", "multi_turn_memory", "json"]),
        metadata=_metadata(compatibility=contract, lifecycle={"state": "ARCHIVED"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7CP63" for d in result.diagnostics)


def test_ambiguous_compatibility_state_blocks() -> None:
    evaluator = CompatibilityEvaluator()
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    result = evaluator.evaluate(
        subject=_subject(
            compatibility_ambiguous=True,
            provided_capabilities=["streaming", "tool_calling", "multi_turn_memory", "json"],
        ),
        metadata=_metadata(compatibility=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7CP65" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = CompatibilityEvaluator()
    contract = _compatibility_contract(
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        }
    )
    subject = _subject(provided_capabilities=["streaming", "tool_calling", "multi_turn_memory", "json"])
    metadata = _metadata(compatibility=contract)
    context = _context()
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_compatibility_runs_fifth_and_blocks() -> None:
    calls: list[str] = []

    class _GovernancePass:
        evaluator_name = "governance"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("governance")
            return EvaluatorResult(allowed=True)

    class _SecurityPass:
        evaluator_name = "security"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("security")
            return EvaluatorResult(allowed=True)

    class _PrecedencePass:
        evaluator_name = "precedence"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del metadata
            del context
            calls.append("precedence")
            transformed = dict(subject)
            transformed["selected_candidate"] = {"source_type": "workspace"}
            return EvaluatorResult(allowed=True, transformed_subject=transformed)

    class _FederationPass:
        evaluator_name = "federation"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("federation")
            return EvaluatorResult(allowed=True)

    compat = CompatibilityEvaluator()
    replay = _PassthroughEvaluator("replay_sealing", calls)

    contract = _compatibility_contract(
        required_capabilities=["streaming", "tool_calling"],
        deprecation_rules={
            "deprecated_capabilities": [],
            "allow_deprecated_capabilities": True,
            "deprecated_versions": {},
            "allow_deprecated_versions": True,
        },
    )

    subject = _subject(
        provided_capabilities=["streaming"],
        is_federated=False,
        federated_capabilities=[],
    )

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
        evaluators=(_GovernancePass(), _SecurityPass(), _PrecedencePass(), _FederationPass(), compat, replay),
        subject=subject,
        metadata=_metadata(compatibility=contract),
        context=_context(),
    )

    assert result.allowed is False
    assert trace.executed_evaluators == (
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
    )
    assert calls == ["governance", "security", "precedence", "federation"]
