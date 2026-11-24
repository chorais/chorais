"""ALPHA-DEMO shared harness ('Denied Before The Model').

Imports ONLY real production modules. The duck-typed registry hub mirrors the
behavioural reference test
tests/dark/test_hitl_3_batch_m_s3_delegation_dark.py (TestGatePrecedence) but
uses the REAL deterministic MockProviderBackend so provider invocation counts
are observable.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

# Persisted evidence lands beside the kit (outputs/ is runtime evidence, never delete).
DEMO_DIR = Path(__file__).resolve().parent / "outputs"
DEMO_DIR.mkdir(parents=True, exist_ok=True)

from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.execution.compat.provider_registry_shim import LegacyProviderAdapterShim
from chorais.execution.mock_engine import MockProviderBackend

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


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


class _ProvidersRegistryStub:
    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != "openai":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    """Hub exposing the REAL deterministic MockProviderBackend (call-counted)."""

    def __init__(self) -> None:
        self._provider_backend = LegacyProviderAdapterShim(
            "openai", MockProviderBackend(response={"text": "PROVIDER_WOULD_RUN"})
        )
        self.personas = _PersonasRegistryStub()
        self.runtime_backend = self._provider_backend
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

    def get_provider(self, name: str) -> Any:
        return self._provider_backend

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def runtime_context(*, allow_provider: str = "openai", **overrides: Any) -> ExecutionContext:
    fields: dict[str, Any] = {
        "request_id": "req-alpha-demo",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-alpha-demo-1",
        "trace_id": "trace-alpha-demo-1",
        "provider_context": ProviderContext(),
        "metadata": {
            "governanceMetadata": {
                "governanceId": "gov-alpha-demo",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": [allow_provider],
            }
        },
    }
    fields.update(overrides)
    return ExecutionContext(**fields)


def make_executor(hub: Any) -> Any:
    from chorais.runtime.persona_executor import PersonaExecutor

    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)
