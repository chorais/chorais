"""HITL-3 Batch M — M.4.4 S6 integration validation: delegation query lineage.

Integration area of the S6 validation mandate. Proves the ratified canonical
lineage (DR-S6-2) end-to-end through the REAL ADR-0092 seam (S3):

    DelegationRequest.query            (bridge request contract)
        → ExecutionContext.user_intent (facade translation)
        → PersonaPromptBuilder `query` key (DR-S6-1/2 producer repair)
        → renderer USER section        (terminal projection)

M.5.3 amendment (D-M5.3-1, Option 1 RATIFIED): delegated execution is
provider-backed, so the lineage evidence here is the rendered prompt the
provider actually received (egress projection, captured by the deterministic
harness backend). The builder-prompt carriage is pinned by the M.5.2
assembly golden tests. Also proves the Chorais in-process default path is
untouched by the repair (default-green preservation, S3 carriage).
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.execution.mock_engine import (
    MockProviderBackend,
    MockProviderRegistry,
)
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3 integration scaffolding)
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

    Conforms to the runtime ``ProviderBackend`` protocol so the delegated
    path's host-owned provider execution (``invoke_provider``) resolves it
    through the hub providers registry. Captures the rendered prompt it
    receives — the egress lineage-evidence surface (M.5.3 amendment).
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
    """Duck-typed runtime providers registry resolved by ``invoke_provider``."""

    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != "openai":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    """Duck-typed hub standing in for the RuntimeRegistryHub."""

    def __init__(self, provider_backend: Any = None, providers_backend: Any = None) -> None:
        self._provider_backend = provider_backend
        self.personas = _PersonasRegistryStub()
        # M.5.3 amendment (D-M5.3-1): the delegated path now exercises the
        # host-owned provider runtime, so the hub exposes the runtime
        # providers registry surface that ``invoke_provider`` resolves through.
        self.runtime_backend = providers_backend or _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

    def get_provider(self, name: str) -> Any:
        if self._provider_backend is None:
            raise KeyError(name)
        return self._provider_backend

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _rules_ir() -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(ACTOR)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="DelegatedAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={"delegation": _rules_ir()},
    )


def _plain_persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="InProcessAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
    )


def _engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(**overrides: Any) -> Any:
    from chorais.runtime.context import ExecutionContext, ProviderContext

    fields: dict[str, Any] = {
        "request_id": "req-s3",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-s3-1",
        "trace_id": "trace-s3-1",
        # M.5.3 amendment (D-M5.3-1): the delegated path exercises the host
        # provider runtime, which requires the production provider-context
        # infrastructure (retired S3/S4 harness assumption; see the M.5.3
        # Evidence Re-Baselining Appendix).
        "provider_context": ProviderContext(),
        "metadata": {
            "governanceMetadata": {
                "governanceId": "gov-s3",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": ["openai"],
            }
        },
    }
    fields.update(overrides)
    return ExecutionContext(**fields)


def _executor(hub: Any) -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-s6-integration.md",
    )


def _user_section(rendered: str) -> str:
    """Extract the USER-section payload from the renderer's fixed format."""
    return rendered.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]


def _delegated_provider_prompt(hub: Any) -> str:
    """The rendered prompt the delegated provider actually received."""
    return hub.runtime_backend.calls[0]["prompt"]


# ---------------------------------------------------------------------------
# Canonical lineage through the real seam
# ---------------------------------------------------------------------------


class TestDelegationQueryLineage:
    def test_delegation_query_projects_to_renderer_user_section(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        # M.5.3 amendment: the lineage evidence is the rendered prompt the
        # provider received — the terminal projection of the canonical query.
        rendered = _delegated_provider_prompt(hub)
        assert _user_section(rendered) == QUERY

    def test_lineage_is_verbatim_never_stripped(self, _admission_log: None) -> None:
        # The S1 contract stores query verbatim (strip is validation-only);
        # the projection must preserve that verbatim carriage end to end.
        padded = "  Summarise the incident  "
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": padded}, _runtime_context())

        assert _user_section(_delegated_provider_prompt(hub)) == padded

    def test_lineage_holds_for_every_prompt_the_engine_builds(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        # One delegated crossing → the provider received exactly one prompt;
        # every prompt the engine builds for the crossing projects the query
        # into the USER section (DR-S6-2).
        prompts = [
            hub.runtime_backend.calls[i]["prompt"]
            for i in range(hub.runtime_backend.call_count)
        ]
        assert prompts
        assert all(_user_section(p) == QUERY for p in prompts)


# ---------------------------------------------------------------------------
# Default-path preservation (default-green, S3 carriage)
# ---------------------------------------------------------------------------


class TestDefaultPathPreserved:
    def test_in_process_path_unchanged_by_repair(self, _admission_log: None) -> None:
        backend = MockProviderBackend(response={"text": "in-process-ok"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)

        result = executor.execute(_plain_persona_ir(), {"query": QUERY}, _runtime_context())

        assert backend.call_count == 1
        assert result.output == "in-process-ok"
        assert "delegated" not in result.provider_metadata
        assert any("persona.provider.invoke.ok" in line for line in result.logs)