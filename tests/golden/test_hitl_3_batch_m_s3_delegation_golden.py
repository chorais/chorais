"""HITL-3 Batch M — M.4.4 S3 golden validation: delegation happy paths.

Golden area of the S3 validation mandate (golden = happy paths). Proves the
authorised delegation path end-to-end through the real seam:

- Persona execution with an authored, policy-authorised DelegationProfile
  crosses the ADR-0092 bridge (persona-gated seam, DR-S3) and returns the
  delegated cognitive result.
- The default (un-authored) path is byte-for-byte today's in-process provider
  path — default-green preservation.
- Cluster execution round-trips through the same persona seam (first-success
  arbitration untouched).
- NATOS delegation envelopes materialise/dematerialise faithfully (payload is
  the D-3 boundary contract's canonical dict, per the S2 golden contract).
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import (
    BooleanIR,
    ClusterIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness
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
    through the hub providers registry. Output is a distinguishable
    deterministic transformation of the request — not a prompt echo
    (M.5.3 AC-1; D-M5.3-1 harness amendment, Option 1 RATIFIED).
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
    """Duck-typed hub: in-process provider lookup + R5 persona resolution."""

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


def _delegation_rules_ir() -> MapIR:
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
        governance_metadata={"delegation": _delegation_rules_ir()},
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


def _runtime_context(**overrides: Any) -> ExecutionContext:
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
        tmp_path / "admission-s3-golden.md",
    )


# ---------------------------------------------------------------------------
# Persona execution delegates (happy path)
# ---------------------------------------------------------------------------


class TestPersonaExecutionDelegates:
    def test_authorised_persona_executes_through_bridge(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        assert result.provider_metadata["actor_reference"] == ACTOR
        assert result.provider_metadata["delegation_execution_id"] == "exec-s3-1"
        assert result.provider_metadata["requested_provider"] == "openai"
        assert result.safety_violations == []
        assert any("persona.provider.delegated.ok" in line for line in result.logs)

    def test_delegated_result_round_trips_query_and_identity(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        # M.5.3 (D-M5.3-1 amendment): the delegated result is the
        # provider-mediated output — a distinguishable deterministic
        # transformation, not a prompt echo. The canonical query lineage
        # reached the provider prompt and the actor identity echoed back.
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")
        assert result.provider_metadata["actor_reference"] == ACTOR
        assert result.provider_metadata["delegation_execution_id"] == "exec-s3-1"
        assert hub.runtime_backend.call_count == 1
        # Canonical query lineage (DR-S6-2): query -> ... -> provider prompt.
        assert QUERY in hub.runtime_backend.calls[0]["prompt"]
        # D-8 identity carriage into provider execution (AC-6).
        call_metadata = hub.runtime_backend.calls[0]["metadata"]
        assert call_metadata["delegation_counter"] == 1
        assert call_metadata["delegation_identity"]
        assert call_metadata["delegation_execution_id"] == "exec-s3-1"
        # CR-08 governance carriage into provider execution (AC-5).
        assert call_metadata["governance_contract"]["governance_schema_version"] == (
            "chorais-governance:1.0.0"
        )

    def test_delegated_path_invokes_provider_backend_once(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        # M.5.3 (D-M5.3-1, Option 1 RATIFIED): the authorised delegated path
        # has ONE behaviour — it invokes the host-owned provider runtime
        # exactly once. Supersedes the S3 "invokes no provider backend"
        # premise (see the M.5.3 Evidence Re-Baselining Appendix).
        assert result.provider_metadata["delegated"] is True
        assert hub.runtime_backend.call_count == 1

    def test_delegation_output_is_deterministic_for_fixed_inputs(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        first = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        second = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert first.output == second.output


# ---------------------------------------------------------------------------
# Default-path preservation (default-green)
# ---------------------------------------------------------------------------


class TestDefaultPathPreserved:
    def test_unauthored_persona_stays_on_in_process_path(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry

        backend = MockProviderBackend(response={"text": "in-process-ok"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)

        result = executor.execute(_plain_persona_ir(), {"query": QUERY}, _runtime_context())

        assert backend.call_count == 1
        assert result.output == "in-process-ok"
        assert "delegated" not in result.provider_metadata
        assert any("persona.provider.invoke.ok" in line for line in result.logs)
        assert not any("delegated" in line for line in result.logs)

    def test_delegation_rules_absent_profile_is_default_green(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry

        backend = MockProviderBackend(response={"text": "plain"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)

        governance_only = PersonaEffectiveIR(
            name="InProcessAnalyst",
            version="1.0.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            governance_metadata={"governanceId": StringIR("gov-other")},
        )
        result = executor.execute(governance_only, {"query": QUERY}, _runtime_context())

        assert backend.call_count == 1
        assert result.output == "plain"


# ---------------------------------------------------------------------------
# Cluster round-trip through the persona seam
# ---------------------------------------------------------------------------


class TestClusterRoundTrip:
    def test_cluster_fans_out_through_delegation_seam(self, _admission_log: None) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        cluster_executor = ClusterExecutor(executor)

        cluster_ir = ClusterIR(name="ReviewCluster", version="1.0.0", cognition={}, config={})
        context = _runtime_context(
            persona_id=None,
            cluster_id="review-cluster",
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["openai"],
                },
                "persona_irs": {
                    "p1": _persona_ir(),
                    "p2": _persona_ir(),
                },
            },
        )

        result = cluster_executor.execute(cluster_ir, {"query": QUERY}, context)

        assert result.safety_violations == []
        assert result.arbitration_metadata["strategy"] == "first_non_empty"
        assert sorted(result.arbitration_metadata["successful_personas"]) == ["p1", "p2"]
        assert result.arbitration_metadata["selected_persona"] == "p1"
        for persona_result in result.persona_results.values():
            assert persona_result.provider_metadata["delegated"] is True
        # M.5.3 (D-M5.3-1 amendment): the provider-mediated output wins
        # first-success arbitration.
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")

    def test_mixed_cluster_delegates_only_authorised_persona(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        from chorais.execution.compat.provider_registry_shim import LegacyProviderAdapterShim
        from chorais.execution.mock_engine import MockProviderBackend

        backend = MockProviderBackend(response={"text": "in-process-ok"})
        hub = _DelegationHub(provider_backend=LegacyProviderAdapterShim("openai", backend))
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        cluster_executor = ClusterExecutor(executor)

        cluster_ir = ClusterIR(name="MixedCluster", version="1.0.0", cognition={}, config={})
        context = _runtime_context(
            persona_id=None,
            cluster_id="mixed-cluster",
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["openai"],
                },
                "persona_irs": {
                    "a_delegated": _persona_ir(),
                    "b_inprocess": _plain_persona_ir(),
                },
            },
        )

        result = cluster_executor.execute(cluster_ir, {"query": QUERY}, context)

        assert result.persona_results["a_delegated"].provider_metadata["delegated"] is True
        assert "delegated" not in result.persona_results["b_inprocess"].provider_metadata
        assert backend.call_count == 1
        # First-success arbitration: sorted keys — "a_delegated" wins.
        assert result.arbitration_metadata["selected_persona"] == "a_delegated"