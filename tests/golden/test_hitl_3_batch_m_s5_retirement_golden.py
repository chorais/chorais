"""HITL-3 Batch M — M.4.4 S5 golden validation: retirement replacement surfaces.

Golden area of the S5 validation mandate (golden = happy paths). Proves that
after the D-10 pseudo-envelope retirement the authoritative replacements are
intact and functional:

- The ADR-0092 bridge happy path still runs through the registered Mode B CLI
  core and emits the real V1 delegation response envelope (S7 harness
  pattern, re-proven post-retirement).
- The six live observability tools (the R9 replacements for the retired
  pseudo-envelope command handlers) import, instantiate, and identify
  themselves honestly.
"""

from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.cli.cognition_integration import handle_cognition_run
from chorais.cli.versioning import CLIVersionContext

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-s5-golden-1"
TRACE_ID = "trace-s5-golden-1"


# ---------------------------------------------------------------------------
# Harness (mirrors the S7 golden harness)
# ---------------------------------------------------------------------------


class _PersonaEntry:
    def __init__(self, adapter: Any) -> None:
        self.adapter = adapter


class _PersonasRegistryStub:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}

    def register(self, key: str, adapter: Any) -> None:
        self._entries[key] = _PersonaEntry(adapter)

    def get(self, key: str) -> Any:
        return self._entries.get(key)


class _RuntimeProviderBackend:
    """New-protocol deterministic backend for the delegated provider path.

    Conforms to the runtime ``ProviderBackend`` protocol so the CLI
    delegated path's host-owned provider execution (``invoke_provider``)
    resolves it through the hub providers registry. Output is a
    distinguishable deterministic transformation of the request — not a
    prompt echo (M.5.3 AC-1; D-M5.3-1 harness amendment, Option 1
    RATIFIED).
    """

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        from chorais.providers.models import ProviderResponse

        text = request.signal.text
        self.calls.append(
            {
                "prompt": text,
                "provider_name": request.provider_name,
                "model_name": request.model_name,
                "parameters": dict(request.parameters),
                "metadata": dict(request.metadata),
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=(
                f"PROVIDER_EXECUTED::{request.model_name}::{len(text)}::{text[:24]}"
            ),
            raw_output={"usage": {"prompt_tokens": len(text), "completion_tokens": 13}},
            metadata={"deterministic": True},
        )


class _ProvidersRegistryStub:
    """Duck-typed runtime providers registry resolved by the CLI provider path.

    Satisfies both surfaces the delegated path consumes: the loud-resolution
    availability gate (``ProviderContext._provider_names`` via
    ``list_providers``) and backend resolution (``invoke_provider`` via
    ``get``/``get_capabilities``).
    """

    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def list_providers(self) -> list[str]:
        return ["mock"]

    def get(self, name: str) -> Any:
        if name != "mock":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        return self._backend.capabilities()


class _DelegationHub:
    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()
        # Mode B provider path: the hub exposes the runtime providers
        # registry surface that the loud-resolution gate and
        # ``invoke_provider`` resolve through (ECOS-D:5 real-wired shape).
        self.providers = _ProvidersRegistryStub(_RuntimeProviderBackend())

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _version_context() -> CLIVersionContext:
    return CLIVersionContext(
        envelope_version=1,
        namespace="exec/exec-s5-golden-1",
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
    )


def _run_args() -> Any:
    import argparse as argparse_module

    return argparse_module.Namespace(
        query=QUERY,
        persona=ACTOR,
        provider="mock",
        model="mock-model",
        output_format="json",
        envelope_version=1,
        namespace=None,
    )


# ---------------------------------------------------------------------------
# Bridge happy path — post-retirement
# ---------------------------------------------------------------------------


class TestBridgeHappyPathPostRetirement:
    def test_mode_b_still_emits_the_real_response_envelope(
        self, capsys: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(_run_args(), version_context=_version_context())

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["natos_version"] == "1.0.0"
        assert envelope["envelope_kind"] == "delegation"
        assert envelope["envelope_type"] == "delegation.response"
        assert envelope["envelope_version"] == 1
        assert envelope["trace_hash"]

        payload = envelope["payload"]
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["actor_reference"] == ACTOR
        assert payload["replay_metadata"]["delegation_counter"] == 1
        assert payload["replay_metadata"]["delegation_identity"]
        # Provider-path contract (ECOS-D:5 real-wired shape): outputs carry
        # the interpreted provider response — the deterministic backend's
        # transformation and the provider/model echo — not the
        # deterministic-path selected_persona_id.
        assert payload["outputs"]["output"].startswith(
            "PROVIDER_EXECUTED::mock-model::"
        )
        assert payload["outputs"]["provider"]["provider_name"] == "mock"
        assert payload["outputs"]["provider"]["model_name"] == "mock-model"
        assert isinstance(payload["traces"], list)
        assert isinstance(payload["governance_outcomes"], dict)
        assert isinstance(payload["adjudication_outcomes"], dict)
        assert payload["memory_outputs"] == []


# ---------------------------------------------------------------------------
# The six live observability tools — the R9 replacements
# ---------------------------------------------------------------------------


class TestLiveObservabilityReplacements:
    @pytest.mark.parametrize(
        ("module_name", "class_name", "expected_tool_name"),
        [
            ("trace_viewer_v1", "TraceViewerV1", "trace_viewer_v1"),
            ("profiler_v1", "ProfilerV1", "profiler_v1"),
            ("replay_inspector_v1", "ReplayInspectorV1", "replay_inspector_v1"),
            (
                "determinism_visualiser_v1",
                "DeterminismVisualiserV1",
                "determinism_visualiser_v1",
            ),
            ("lineage_debugger_v1", "LineageDebuggerV1", "lineage_debugger_v1"),
            (
                "distributed_visualiser_v1",
                "DistributedVisualiserV1",
                "distributed_visualiser_v1",
            ),
        ],
    )
    def test_replacement_tool_is_importable_and_honest(
        self, module_name: str, class_name: str, expected_tool_name: str
    ) -> None:
        import importlib

        module = importlib.import_module(f"chorais.observability.{module_name}")
        tool_class = getattr(module, class_name)
        tool = tool_class()
        assert tool.tool_name == expected_tool_name
        assert tool.display_name