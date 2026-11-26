"""HITL-3 Batch N — N2 production governance ingress writer validation.

Work session N.3, work unit N2 (Governance Metadata Materialisation).
Ruling (tech lead, 2026-10-06): ingress posture is "opt-in at the
production-decorated seam" — governance metadata may be authored only where
the delegated execution path already requires governance carriage (CR-08).

Real-wired tests through the real persona seam, the cognition bridge and the
host-owned provider runtime (Batch M S3 golden harness precedent), against
production-gap contexts (``metadata={}`` — the surface Batch M left
ungoverned):

- ingress: a delegation-authorised persona whose authored governance
  decoration carries an authoritative schema authors the execution-context
  ``metadata["governanceMetadata"]`` at the delegated seam — and only there;
- enforcement: the delegated provider crossing is X.9-governed (schema and
  provider allowlist enforced at the provider call site);
- persistence: authored governance survives on the context for subsequent
  executions sharing it (the persona gate becomes governed on the next
  crossing);
- preservation: pre-existing context ``governanceMetadata`` is never
  mutated by the writer;
- fidelity: decorations without an authoritative schema author nothing and
  the CR-08 refusal stays loud; undecorated personas stay in-process
  default-green and author nothing;
- continuity: governance carriage round-trips cognition -> artefact ->
  provider invocation; no legacy governance fields are ever authored.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.execution.admission_contract import ADMISSION_AUTHORIZATION_CODE
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
)
from chorais.governance_metadata_family import (
    CANONICAL_GOVERNANCE_SCHEMA_VERSION,
    find_legacy_governance_fields,
)
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "IngressAnalyst@1.0.0"
QUERY = "Summarise the incident"
GOV_ID = "gov-n2-ingress"


# ---------------------------------------------------------------------------
# Harness — mirrors tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py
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
    """Deterministic new-protocol backend (Batch M S3 golden precedent)."""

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
    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != "openai":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()
        self.runtime_backend = _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

    def get_provider(self, name: str) -> Any:
        raise KeyError(name)

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _delegation_rules_ir(actor: str) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(actor)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _governed_persona_ir() -> PersonaEffectiveIR:
    """Delegation-authorised persona whose decoration carries the envelope."""
    return PersonaEffectiveIR(
        name="IngressAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={
            "delegation": _delegation_rules_ir(ACTOR),
            "governanceId": StringIR(GOV_ID),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR("openai")]),
        },
    )


def _schemaless_delegated_persona_ir() -> PersonaEffectiveIR:
    """Delegation-authorised but without an authoritative schema."""
    return PersonaEffectiveIR(
        name="SchemalessDelegated",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={"delegation": _delegation_rules_ir("SchemalessDelegated@1.0.0")},
    )


def _blocked_allowlist_persona_ir() -> PersonaEffectiveIR:
    """Authorised schema, but the allowlist excludes the requested provider."""
    return PersonaEffectiveIR(
        name="RestrictedIngress",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={
            "delegation": _delegation_rules_ir("RestrictedIngress@1.0.0"),
            "governanceId": StringIR("gov-n2-restricted"),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR("other-provider")]),
        },
    )


def _plain_persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="InProcessAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
    )


def _engine_persona_model(persona_id: str = ACTOR) -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=persona_id,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(**overrides: Any) -> ExecutionContext:
    """Production-gap context: no governance metadata authored."""
    fields: dict[str, Any] = {
        "request_id": "req-n2",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-n2-1",
        "trace_id": "trace-n2-1",
        "provider_context": ProviderContext(),
        "metadata": {},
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
        tmp_path / "admission-n2-ingress.md",
    )


def _persona_decisions(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    return [d for d in snapshot.get("enforcement_decisions") or [] if d.get("call_site") == "persona"]


def _provider_decisions(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    return [d for d in snapshot.get("enforcement_decisions") or [] if d.get("call_site") == "provider"]


# ---------------------------------------------------------------------------
# Ingress authoring
# ---------------------------------------------------------------------------


class TestIngressAuthoring:
    def test_decorated_persona_authors_context_governance_envelope(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n2:ingress-authoring")
        try:
            result = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        assert result.provider_metadata["delegated"] is True

        # O1/O3 — the envelope was authored onto the production-gap context.
        authored = context.metadata["governanceMetadata"]
        assert authored == {
            "governanceId": GOV_ID,
            "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
            "provider_allowlist": ["openai"],
        }
        # C6 — canonical family only; legacy governance fields never authored.
        assert find_legacy_governance_fields(authored) == ()
        # Ingress is observable (traceability-first): the writer emits via
        # _emit_log's context channel, so the line lands in context.logs.
        assert any(
            "persona.governance_ingress.authored" in str(line) for line in context.logs
        )

        # O2/O4 — carriage round-tripped cognition -> artefact -> provider.
        call = hub.runtime_backend.calls[0]
        assert call["metadata"]["governance_contract"]["governance_schema_version"] == (
            CANONICAL_GOVERNANCE_SCHEMA_VERSION
        )
        assert call["metadata"]["governance_contract"]["governanceId"] == GOV_ID

        # Seam ordering: the pre-authorisation persona gate saw the still-
        # ungoverned context (authoring happens inside the delegated seam).
        persona_decisions = _persona_decisions(snapshot)
        assert persona_decisions and persona_decisions[0]["allowed"] is True
        assert "ungoverned" in str(persona_decisions[0]["reason"])

        # The provider crossing was governed, not ungoverned-default.
        provider_decisions = _provider_decisions(snapshot)
        assert provider_decisions and provider_decisions[-1]["allowed"] is True
        assert "accepted" in str(provider_decisions[-1]["reason"])


# ---------------------------------------------------------------------------
# Preservation and fidelity
# ---------------------------------------------------------------------------


class TestIngressPreservation:
    def test_pre_existing_governance_metadata_is_preserved(self, _admission_log: None) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        caller_governance = {
            "governanceId": "gov-caller",
            "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
            "provider_allowlist": ["openai"],
        }
        context = _runtime_context(metadata={"governanceMetadata": dict(caller_governance)})

        result = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)

        assert result.provider_metadata["delegated"] is True
        # The writer must not overwrite caller-authored governance.
        assert context.metadata["governanceMetadata"] == caller_governance
        assert not any(
            "persona.governance_ingress.authored" in line for line in result.logs
        )


class TestIngressFidelity:
    def test_schemaless_decoration_authors_nothing_and_cr08_stays_loud(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register("SchemalessDelegated@1.0.0", _engine_persona_model("SchemalessDelegated@1.0.0"))
        executor = _executor(hub)
        context = _runtime_context()

        with pytest.raises(PersonaExecutionError) as excinfo:
            executor.execute(_schemaless_delegated_persona_ir(), {"query": QUERY}, context)

        # No authoritative schema -> no authoring -> CR-08 refusal unchanged.
        assert "refusing to execute ungoverned" in str(excinfo.value)
        assert "governanceMetadata" not in context.metadata
        assert hub.runtime_backend.call_count == 0

    def test_undecorated_persona_stays_in_process_and_authors_nothing(
        self, _admission_log: None
    ) -> None:
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry

        backend = MockProviderBackend(response={"text": "in-process-ok"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)
        context = _runtime_context()

        result = executor.execute(_plain_persona_ir(), {"query": QUERY}, context)

        assert result.output == "in-process-ok"
        assert "delegated" not in result.provider_metadata
        assert not any(
            "persona.governance_ingress.authored" in line for line in result.logs
        )
        assert "governanceMetadata" not in context.metadata


# ---------------------------------------------------------------------------
# Governed enforcement at the seam
# ---------------------------------------------------------------------------


class TestIngressEnforcement:
    def test_allowlist_blocks_unauthorised_provider_at_provider_gate(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register("RestrictedIngress@1.0.0", _engine_persona_model("RestrictedIngress@1.0.0"))
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n2:allowlist-block")
        try:
            with pytest.raises(PersonaExecutionError) as excinfo:
                executor.execute(_blocked_allowlist_persona_ir(), {"query": QUERY}, context)
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        # The ingress authored the envelope (schema authorised), then the
        # provider gate enforced the allowlist loudly — ungoverned-default
        # would have allowed this crossing.
        assert context.metadata["governanceMetadata"]["governanceId"] == "gov-n2-restricted"
        assert "Persona not authorised for provider" in str(excinfo.value)
        assert hub.runtime_backend.call_count == 0
        diagnostics = context.provider_info.get("admission_enforcement_diagnostics") or []
        assert any(d.get("code") == ADMISSION_AUTHORIZATION_CODE for d in diagnostics)
        provider_decisions = _provider_decisions(snapshot)
        assert provider_decisions
        assert provider_decisions[-1]["allowed"] is False
        assert provider_decisions[-1]["diagnostic_code"] == ADMISSION_AUTHORIZATION_CODE


# ---------------------------------------------------------------------------
# Persistence and propagation across a shared execution context
# ---------------------------------------------------------------------------


class TestIngressPersistence:
    def test_governance_persists_and_next_persona_gate_is_governed(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        first = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)
        assert first.provider_metadata["delegated"] is True
        assert hub.runtime_backend.call_count == 1

        begin_admission_trace_collection(trace_envelope_ref="trace:n2:persistence")
        try:
            second = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        # O3 — the authored envelope persisted on the shared context.
        assert context.metadata["governanceMetadata"]["governanceId"] == GOV_ID
        # O2 — the second crossing's persona gate consumed the persisted
        # governance and was governed (vs ungoverned on the first crossing).
        persona_decisions = _persona_decisions(snapshot)
        assert persona_decisions and persona_decisions[0]["allowed"] is True
        assert "accepted" in str(persona_decisions[0]["reason"])
        assert second.provider_metadata["delegated"] is True
        assert hub.runtime_backend.call_count == 2