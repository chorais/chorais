"""WU-7 (ECOS-A) tool-invocation convergence conformance suite — x7t.

Conformance checks binding the executed tool-invocation family to the
ratified authority chain (ADR-0094 §5.3, ADR-0078 C1–C5, WU-2 contract
§5.3, checkpoint rulings D1–D6, authority outcomes AO-1…AO-5):

- T1  dispatch-route authority — the executed tool route is the single
      ``run_chord_source → DefaultRuntimeLoop → DefaultStageExecutor →
      DefaultToolInvoker`` wiring (AO-3); no competing v2 path in the
      executed bootstrap.
- T2  recoverability alignment — ``error_registry.classify_recoverability``
      is the single classification authority; the executed failure
      projection in ``DefaultStageExecutor._invoke_tool`` surfaces the
      classification additively. Evidence only — no recovery enforcement
      behaviour is added to the hot path (SC2 boundary).
- T3  provider-adapter binding characterisation — pins the exact
      ``ProviderTarget`` outputs of every ``DefaultProviderAdapter.bind_target``
      branch (intrinsic, MCP, generic-bound, unknown-tool fallback) so the
      WU-7 consolidation is provably behaviour-preserving.
- T4  policy layering — request policies originate only from the plan layer
      (``plan.stage_policies`` / ``plan.tool_policies``).
- T6  registry authority — ``ProviderRegistryEntry`` is the frozen re-export
      of ``ProviderRegistryRecordV1`` (single registry authority type; x140/x141
      export surface preserved).
- T8  call-kind vocabulary — pinned ``call_kind {model, tool, workspace}``
      retained (frozen runtime surface); §5.3 mapping conformance-checked as a
      design mapping; provider selection remains binding/routing material, not
      a semantic invocation kind (G3 / ADR-0094 Open Item 2 / provider-dialect
      ruling).
"""

from __future__ import annotations

import inspect
from pathlib import Path
from types import SimpleNamespace
from typing import Any, get_args, get_type_hints

import pytest

import chorais.runtime as runtime_pkg
from chorais.runtime import error_registry
from chorais.runtime.error_registry import RecoverabilityClass, classify_recoverability
from chorais.runtime.executable_plan import StagePolicy, ToolPolicy
from chorais.runtime.provider_adapter import DefaultProviderAdapter, ProviderTarget
from chorais.runtime.provider_binding_v1 import ProviderRegistryRecordV1, capability_for_tool_id
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeState,
    ToolInvocationRequest,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.tool_invoker import DefaultToolInvoker

REPO_ROOT = Path(__file__).resolve().parents[2]

# G3 / ADR-0094 Open Item 2: closed canonical invocation-kind vocabulary.
SEMANTIC_INVOCATION_KINDS = frozenset({"tool", "persona", "cluster", "memory", "custom"})

# WU-2 contract §5.3 (resolves T8): call_kind → invocation contexts, retained
# as a design mapping and conformance-checked here. "provider-binding" is a
# binding context, not a semantic invocation kind.
CALL_KIND_TO_INVOCATION_CONTEXTS: dict[str, tuple[str, ...]] = {
    "model": ("persona", "cluster"),
    "tool": ("tool", "custom"),
    "workspace": ("memory", "provider-binding"),
}


class _StubInvoker:
    """Minimal ToolInvokerProtocol stand-in for direct executor calls."""

    def __init__(self, result: ToolInvocationResult) -> None:
        self._result = result

    def invoke(self, request: ToolInvocationRequest, *, context: Any = None, state: Any = None) -> ToolInvocationResult:
        return self._result

    def invoke_envelope(self, envelope: Any, *, context: Any = None, state: Any = None) -> ToolInvocationResult:
        raise AssertionError("invoke_envelope not used by _invoke_tool")


class _StubWorkspace:
    """Workspace adapter stand-in returning canned discovery mappings."""

    def __init__(self, providers: dict[str, dict[str, Any]]) -> None:
        self._providers = providers

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> dict[str, Any] | None:
        return self._providers.get(provider_id)

    def execute_tool(self, **kwargs: Any) -> Any:
        raise AssertionError("execute_tool not used by bind_target")


def _runtime_context(providers: tuple[str, ...]) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="persona-1",
        correlation_id="corr-1",
        governance_profile_id="governed",
        trace_id="trace-1",
        capability_profile=CapabilityProfile(providers=providers),
    )


def _discovery(
    *,
    supported_tools: tuple[str, ...] = ("llm_generate",),
    supported_models: tuple[str, ...] = ("model-a", "model-b"),
    supports_streaming: bool = True,
) -> dict[str, Any]:
    return {
        "supported_tools": supported_tools,
        "supported_models": supported_models,
        "supports_streaming": supports_streaming,
        "metadata": {
            "capabilities": ["llm.generate"],
            "enabled": True,
            "provider_name": "Alpha",
            "provider_version": "1.0.0",
        },
    }


def _adapter(providers: dict[str, dict[str, Any]]) -> DefaultProviderAdapter:
    return DefaultProviderAdapter(workspace_adapter=_StubWorkspace(providers))


# ─────────────────────────────────────────────────────────────────────────────
# T1 — dispatch-route authority
# ─────────────────────────────────────────────────────────────────────────────


class TestT1DispatchRouteAuthority:
    def test_bootstrap_wires_exactly_one_stage_executor_with_default_tool_invoker(self) -> None:
        source = (REPO_ROOT / "chord" / "bootstrap" / "run_chord.py").read_text(encoding="utf-8")
        assert source.count("DefaultStageExecutor(") == 1
        block = source[source.index("DefaultStageExecutor(") : source.index("loop = DefaultRuntimeLoop(")]
        assert "tool_invoker=DefaultToolInvoker(" in block
        assert "provider_adapter=DefaultProviderAdapter(" in block
        assert "governance_enforcer=DefaultToolGovernanceEnforcer(" in block

    def test_bootstrap_has_no_competing_execution_path(self) -> None:
        source = (REPO_ROOT / "chord" / "bootstrap" / "run_chord.py").read_text(encoding="utf-8")
        assert "RuntimeLoopV2" not in source
        assert "pipeline_v2" not in source
        assert source.count("DefaultRuntimeLoop(") == 1

    def test_default_tool_invoker_is_the_executed_invoker_surface(self) -> None:
        assert callable(DefaultToolInvoker.invoke)
        assert callable(DefaultToolInvoker.invoke_envelope)
        assert runtime_pkg.DefaultStageExecutor is DefaultStageExecutor
        assert runtime_pkg.DefaultToolInvoker is DefaultToolInvoker


# ─────────────────────────────────────────────────────────────────────────────
# T2 — recoverability alignment
# ─────────────────────────────────────────────────────────────────────────────


class TestT2RecoverabilityClassification:
    @pytest.mark.parametrize(
        ("code", "expected"),
        [
            ("E-PROVIDER-001", "RECOVERABLE_FALLBACK"),
            ("E-ROUTE-404", "RECOVERABLE_FALLBACK"),
            ("E-REPLAY-01", "FAIL_STOP"),
            ("E-PERSONA-07", "FAIL_STOP"),
            ("E-DETERMINISM-3", "FAIL_STOP"),
            ("E-DIST-9", "COMPENSATING_ACTION_REQUIRED"),
            ("runtime.tool.error", "FAIL_STOP"),
            ("runtime.stage.error", "FAIL_STOP"),
            ("e-provider-lowercase", "RECOVERABLE_FALLBACK"),
            ("  E-ROUTE-9  ", "RECOVERABLE_FALLBACK"),
            ("E-UNKNOWN-1", "FAIL_STOP"),
        ],
    )
    def test_prefix_table(self, code: str, expected: str) -> None:
        assert classify_recoverability(code) == expected

    @pytest.mark.parametrize(
        "code",
        [
            "E-PROVIDER-1",
            "E-ROUTE-2",
            "E-REPLAY-3",
            "E-PERSONA-4",
            "E-DETERMINISM-5",
            "E-DIST-6",
            "runtime.tool.error",
            "anything-else",
        ],
    )
    def test_never_returns_retryable_deterministic(self, code: str) -> None:
        assert classify_recoverability(code) != "RETRYABLE_DETERMINISTIC"

    def test_vocabulary_is_canonical(self) -> None:
        assert set(get_args(RecoverabilityClass)) == {
            "FAIL_STOP",
            "RETRYABLE_DETERMINISTIC",
            "RECOVERABLE_FALLBACK",
            "COMPENSATING_ACTION_REQUIRED",
        }
        assert error_registry.classify_recoverability is classify_recoverability


class TestT2FailureProjection:
    def _executor(self, result: ToolInvocationResult) -> DefaultStageExecutor:
        return DefaultStageExecutor(
            tool_invoker=_StubInvoker(result),
            memory_adapter=object(),  # type: ignore[arg-type]
            predicate_evaluator=object(),  # type: ignore[arg-type]
        )

    def _invoke(self, code: str) -> tuple[Any, list[Any], Any]:
        result = ToolInvocationResult(
            tool_id="t1",
            status="error",
            error={"code": code, "message": "boom", "origin": "tool_invoker", "metadata": {"attempt": 1}},
        )
        executor = self._executor(result)
        request = ToolInvocationRequest(tool_id="t1", provider_id="provider.alpha", call_kind="tool", persona_id="persona-1", stage_id="s1")
        state = RuntimeState(current_stage_id="s1")
        context = _runtime_context(providers=())
        return executor._invoke_tool(request, context, state, "s1")

    def test_projected_error_surfaces_recoverability_class_additively(self) -> None:
        _, events, error = self._invoke("E-PROVIDER-404")
        assert error is not None
        assert error["code"] == "E-PROVIDER-404"
        assert error["metadata"]["recoverability_class"] == "RECOVERABLE_FALLBACK"
        assert error["metadata"]["recoverability_class"] == classify_recoverability("E-PROVIDER-404")

    def test_projection_preserves_prior_metadata_contract(self) -> None:
        _, events, error = self._invoke("runtime.tool.error")
        assert error is not None
        metadata = error["metadata"]
        assert metadata["tool_id"] == "t1"
        assert metadata["provider_id"] == "provider.alpha"
        assert metadata["error"]["code"] == "runtime.tool.error"
        assert metadata["upstream_metadata"] == {"attempt": 1}
        assert metadata["recoverability_class"] == "FAIL_STOP"
        # Additive-only: prior key set preserved, exactly one new key.
        assert set(metadata) == {"tool_id", "provider_id", "error", "upstream_metadata", "recoverability_class"}

    def test_error_path_event_shape_unchanged(self) -> None:
        _, events, _ = self._invoke("E-ROUTE-500")
        assert len(events) == 3  # tool_invocation, tool_result, error

    def test_success_path_projects_no_error(self) -> None:
        executor = self._executor(ToolInvocationResult(tool_id="t1", status="success", payload={"ok": True}))
        result = ToolInvocationResult(tool_id="t1", status="success", payload={"ok": True})
        request = ToolInvocationRequest(tool_id="t1", provider_id="provider.alpha", persona_id="persona-1")
        state = RuntimeState(current_stage_id="s1")
        context = _runtime_context(providers=())
        returned, events, error = executor._invoke_tool(request, context, state, "s1")
        assert returned == result
        assert error is None
        assert len(events) == 2


# ─────────────────────────────────────────────────────────────────────────────
# T3 — provider-adapter binding characterisation (consolidation safety net)
# ─────────────────────────────────────────────────────────────────────────────


class TestT3ProviderAdapterBindingCharacterisation:
    def test_intrinsic_path_unbound_target(self) -> None:
        adapter = _adapter({"intrinsic.model": _discovery()})
        context = _runtime_context(providers=("intrinsic.model",))
        target = adapter.bind_target(
            provider_id="intrinsic.model",
            tool_id="llm_generate",
            call_kind="model",
            context=context,
            request_metadata={"model_id": "model-z"},
        )
        assert target == ProviderTarget(
            provider_id="intrinsic.model",
            resolved_tool_id="llm_generate",
            model_id="model-z",
            backend_route="intrinsic.model:llm_generate:model",
            binding_metadata={"call_kind": "model", "supports_streaming": True},
        )

    def test_intrinsic_path_model_falls_back_to_first_supported(self) -> None:
        adapter = _adapter({"intrinsic.model": _discovery()})
        context = _runtime_context(providers=("intrinsic.model",))
        target = adapter.bind_target(
            provider_id="intrinsic.model",
            tool_id="llm_generate",
            call_kind="model",
            context=context,
            request_metadata={},
        )
        assert target.model_id == "model-a"

    def test_intrinsic_path_unsupported_tool_raises(self) -> None:
        adapter = _adapter({"intrinsic.model": _discovery()})
        context = _runtime_context(providers=("intrinsic.model",))
        with pytest.raises(ValueError, match="unsupported tool 'unknown_tool' for provider 'intrinsic.model'"):
            adapter.bind_target(
                provider_id="intrinsic.model",
                tool_id="unknown_tool",
                call_kind="tool",
                context=context,
                request_metadata={},
            )

    def test_mcp_path_binds_with_mcp_route_and_no_model(self) -> None:
        adapter = _adapter({"mcp.alpha": _discovery()})
        context = _runtime_context(providers=("mcp.alpha",))
        target = adapter.bind_target(
            provider_id="mcp.alpha",
            tool_id="llm_generate",
            call_kind="tool",
            context=context,
            request_metadata={"model_id": "must-be-ignored"},
        )
        assert target.provider_id == "mcp.alpha"
        assert target.resolved_tool_id == "llm_generate"
        assert target.model_id is None
        assert target.backend_route == "mcp://mcp.alpha/llm_generate/tool"
        assert target.binding_metadata["call_kind"] == "tool"
        assert target.binding_metadata["supports_streaming"] is True
        assert target.binding_metadata["mcp_provider"] is True
        assert target.binding_metadata["provider_binding"] == {
            "provider_name": "Alpha",
            "provider_version": "1.0.0",
            "capability": "llm.generate",
        }
        assert set(target.binding_metadata) == {
            "call_kind",
            "supports_streaming",
            "provider_binding",
            "mcp_provider",
        }

    def test_mcp_path_unknown_tool_propagates_key_error(self) -> None:
        adapter = _adapter({"mcp.alpha": _discovery()})
        context = _runtime_context(providers=("mcp.alpha",))
        with pytest.raises(KeyError):
            adapter.bind_target(
                provider_id="mcp.alpha",
                tool_id="not_a_known_tool",
                call_kind="tool",
                context=context,
                request_metadata={},
            )

    def test_registry_path_binds_with_envelope_and_model_hint(self) -> None:
        adapter = _adapter({"provider.alpha": _discovery()})
        context = _runtime_context(providers=("provider.alpha",))
        target = adapter.bind_target(
            provider_id="provider.alpha",
            tool_id="llm_generate",
            call_kind="tool",
            context=context,
            request_metadata={"model_id": "model-x", "provider_parameters": {"region": "eu"}},
        )
        assert target == ProviderTarget(
            provider_id="provider.alpha",
            resolved_tool_id="llm_generate",
            model_id="model-x",
            backend_route="provider.alpha:llm_generate:tool",
            binding_metadata={
                "call_kind": "tool",
                "supports_streaming": True,
                "provider_binding": {
                    "provider_name": "Alpha",
                    "provider_version": "1.0.0",
                    "capability": "llm.generate",
                    "provider_parameters": {"region": "eu"},
                },
            },
        )

    def test_registry_path_model_falls_back_to_first_supported(self) -> None:
        adapter = _adapter({"provider.alpha": _discovery()})
        context = _runtime_context(providers=("provider.alpha",))
        target = adapter.bind_target(
            provider_id="provider.alpha",
            tool_id="llm_generate",
            call_kind="tool",
            context=context,
            request_metadata={},
        )
        assert target.model_id == "model-a"

    def test_registry_path_unsupported_bound_tool_raises(self) -> None:
        adapter = _adapter({"provider.alpha": _discovery(supported_tools=("other_tool",))})
        context = _runtime_context(providers=("provider.alpha",))
        with pytest.raises(ValueError, match="unsupported tool 'llm_generate' for provider 'provider.alpha'"):
            adapter.bind_target(
                provider_id="provider.alpha",
                tool_id="llm_generate",
                call_kind="tool",
                context=context,
                request_metadata={},
            )

    def test_registry_path_unknown_tool_falls_back_to_unbound_resolution(self) -> None:
        adapter = _adapter({"provider.alpha": _discovery(supported_tools=("custom_xyz",), supported_models=("m1",))})
        context = _runtime_context(providers=("provider.alpha",))
        target = adapter.bind_target(
            provider_id="provider.alpha",
            tool_id="custom_xyz",
            call_kind="tool",
            context=context,
            request_metadata={},
        )
        # Unknown tool id on a registry provider resolves directly against the
        # provider — no binding envelope in the metadata.
        assert target == ProviderTarget(
            provider_id="provider.alpha",
            resolved_tool_id="custom_xyz",
            model_id="m1",
            backend_route="provider.alpha:custom_xyz:tool",
            binding_metadata={"call_kind": "tool", "supports_streaming": True},
        )

    def test_capability_table_membership(self) -> None:
        assert capability_for_tool_id("llm_generate") == "llm.generate"
        with pytest.raises(KeyError):
            capability_for_tool_id("definitely_not_a_tool")


# ─────────────────────────────────────────────────────────────────────────────
# T4 — policy layering
# ─────────────────────────────────────────────────────────────────────────────


class TestT4PolicyLayering:
    def test_policies_originate_from_plan_layers_only(self) -> None:
        executor = DefaultStageExecutor(
            tool_invoker=_StubInvoker(ToolInvocationResult(tool_id="t1", status="success")),
            memory_adapter=object(),  # type: ignore[arg-type]
            predicate_evaluator=object(),  # type: ignore[arg-type]
        )
        plan = SimpleNamespace(
            stage_policies={"s1": StagePolicy(stage_id="s1", max_retries=2)},
            tool_policies={"t1": ToolPolicy(tool_id="t1", allowed=False)},
        )
        policies = executor._request_policies(plan, "s1", "t1")  # type: ignore[arg-type]
        assert policies["stage"]["stage_id"] == "s1"
        assert policies["stage"]["max_retries"] == 2
        assert policies["tool"]["tool_id"] == "t1"
        assert policies["tool"]["allowed"] is False

    def test_mapping_policies_pass_through(self) -> None:
        executor = DefaultStageExecutor(
            tool_invoker=_StubInvoker(ToolInvocationResult(tool_id="t1", status="success")),
            memory_adapter=object(),  # type: ignore[arg-type]
            predicate_evaluator=object(),  # type: ignore[arg-type]
        )
        plan = SimpleNamespace(
            stage_policies={"s2": {"max_retries": 1}},
            tool_policies={},
        )
        policies = executor._request_policies(plan, "s2", "t1")  # type: ignore[arg-type]
        assert policies == {"stage": {"max_retries": 1}}

    def test_missing_policies_yield_empty_mapping(self) -> None:
        executor = DefaultStageExecutor(
            tool_invoker=_StubInvoker(ToolInvocationResult(tool_id="t1", status="success")),
            memory_adapter=object(),  # type: ignore[arg-type]
            predicate_evaluator=object(),  # type: ignore[arg-type]
        )
        plan = SimpleNamespace(stage_policies={}, tool_policies={})
        assert executor._request_policies(plan, "s1", "t1") == {}  # type: ignore[arg-type]

    def test_policy_source_reads_no_other_layer(self) -> None:
        source = inspect.getsource(DefaultStageExecutor._request_policies)
        assert "plan.stage_policies" in source
        assert "plan.tool_policies" in source
        assert "context" not in source
        assert "config" not in source


# ─────────────────────────────────────────────────────────────────────────────
# T6 — registry authority
# ─────────────────────────────────────────────────────────────────────────────


class TestT6RegistryAuthority:
    def test_registry_entry_is_frozen_reexport_of_record_v1(self) -> None:
        from chorais.runtime import ProviderRegistryEntry, ProviderRegistryRecordV1

        assert ProviderRegistryEntry is ProviderRegistryRecordV1
        assert ProviderRegistryRecordV1 is ProviderRegistryRecordV1

    def test_frozen_export_surface_preserved(self) -> None:
        assert "ProviderRegistryEntry" in runtime_pkg.__all__
        assert "ProviderRegistryRecordV1" in runtime_pkg.__all__

    def test_builtin_registry_entries_use_the_authority_type(self) -> None:
        from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter

        adapter = ProviderBackedWorkspaceAdapter()
        for provider_id, entry in adapter.registry.items():
            assert isinstance(entry, ProviderRegistryRecordV1), provider_id


# ─────────────────────────────────────────────────────────────────────────────
# T8 — call-kind vocabulary
# ─────────────────────────────────────────────────────────────────────────────


class TestT8CallKindVocabulary:
    def test_pinned_call_kind_vocabulary_retained(self) -> None:
        hints = get_type_hints(ToolInvocationRequest)
        assert get_args(hints["call_kind"]) == ("model", "tool", "workspace")
        assert ToolInvocationRequest.__dataclass_fields__["call_kind"].default == "tool"

    def test_contract_mapping_covers_the_closed_call_kind_set(self) -> None:
        hints = get_type_hints(ToolInvocationRequest)
        assert set(CALL_KIND_TO_INVOCATION_CONTEXTS) == set(get_args(hints["call_kind"]))

    def test_semantic_contexts_stay_inside_closed_invocation_vocabulary(self) -> None:
        for call_kind, contexts in CALL_KIND_TO_INVOCATION_CONTEXTS.items():
            for context_kind in contexts:
                if context_kind == "provider-binding":
                    # Provider selection is binding/routing material, never a
                    # semantic invocation kind (G3 / ADR-0094 Open Item 2).
                    assert context_kind not in SEMANTIC_INVOCATION_KINDS
                else:
                    assert context_kind in SEMANTIC_INVOCATION_KINDS, (call_kind, context_kind)

    def test_default_requests_use_the_tool_call_kind(self) -> None:
        request = ToolInvocationRequest(tool_id="t1", provider_id="provider.alpha", persona_id="persona-1")
        assert request.call_kind == "tool"