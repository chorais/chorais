"""HITL-3 Batch M — M.4.4 S8 golden validation: provider authority post-retirement.

Golden area of the S8 validation mandate (golden = happy paths). Proves that
after the R2/R3 provider-invoker authority retirement the authoritative
surfaces are intact and functional:

- The ADR-0092 bridge happy path still runs through the registered Mode B
  CLI core and emits the real V1 delegation response envelope (S7/S5
  harness pattern, re-proven post-retirement).
- ``invoke_provider`` exists ONLY with the authoritative Chorais-runtime
  signature (F1 collision resolved; the CEIT-1.5 shape is gone).
- The canonical provider-backend contract surfaces import and expose their
  authoritative entry points.
- CEIT discipline (R2 "preserve discipline") remains importable and
  deterministic (text renderer byte-stability re-proven).
"""

from __future__ import annotations

import argparse
import inspect
import json
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.cli.cognition_integration import handle_cognition_run
from chorais.cli.versioning import CLIVersionContext

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-s8-golden-1"
TRACE_ID = "trace-s8-golden-1"


# ---------------------------------------------------------------------------
# Harness (mirrors the S5/S7 golden harness)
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
        namespace="exec/exec-s8-golden-1",
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
    )


def _run_args() -> Any:
    return argparse.Namespace(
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
            exit_code = handle_cognition_run(
                _run_args(), version_context=_version_context()
            )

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
# The authoritative provider-execution authority (R3) — honest surfaces
# ---------------------------------------------------------------------------


class TestAuthoritativeProviderAuthoritySurfaces:
    def test_invoke_provider_has_the_authoritative_runtime_signature(self) -> None:
        from chorais.runtime.provider_runtime import invoke_provider

        params = list(inspect.signature(invoke_provider).parameters)
        assert params == ["context", "provider", "request"]

    def test_provider_runtime_exports_the_authority_triple(self) -> None:
        import chorais.runtime.provider_runtime as provider_runtime

        for name in ("invoke_provider", "fallback_to_next_provider", "select_provider"):
            assert name in provider_runtime.__all__, name
            assert callable(getattr(provider_runtime, name))

    def test_invoke_provider_backend_importable_from_all_authoritative_routes(
        self,
    ) -> None:
        from chorais.provider import invoke_provider_backend as from_package
        from chorais.provider.backend import invoke_provider_backend as from_backend
        from chorais.provider.backend.interface import (
            invoke_provider_backend as from_interface,
        )

        assert from_package is from_backend is from_interface

    def test_provider_execution_runtime_exposes_invoke_request(self) -> None:
        from chorais.execution.provider import ProviderExecutionRuntime
        from chorais.execution.provider.execution_runtime import (
            ProviderExecutionRuntime as Concrete,
        )

        assert ProviderExecutionRuntime is Concrete
        assert callable(getattr(ProviderExecutionRuntime, "invoke_request"))

    def test_persona_executor_keeps_the_s3_seam_surface(self) -> None:
        from chorais.runtime.persona_executor import PersonaExecutor

        assert callable(getattr(PersonaExecutor, "_invoke_provider"))


# ---------------------------------------------------------------------------
# R2: preserve discipline
# ---------------------------------------------------------------------------


class TestCeitDisciplinePreserved:
    def test_ceit_discipline_modules_importable(self) -> None:
        import cognition.crc.crc_assembler
        import cognition.crc.execution_wrapper
        import cognition.crc.replay_envelope

    def test_text_renderer_remains_byte_deterministic(self) -> None:
        from cognition.renderer.text_renderer import render_text_mode

        cic = {
            "version": "1.0",
            "query": "hello",
            "persona": {"id": "p1"},
            "context": {},
        }
        first = render_text_mode(cic)
        assert first == render_text_mode(cic)
        assert first == 'System:\n{"id":"p1"}\nUser:\nhello\nAssistant:\n'