"""HITL-3 Batch M — M.4.4 S3 dark validation: delegation failure modes.

Dark area of the S3 validation mandate (dark = failure modes, bad inputs,
errors). Actively proves the negative space of the ADR-0092 seam:

- X.9 gate precedence: a blocked provider refuses BEFORE delegation is
  consulted, even when the DelegationProfile authorises the crossing
  (DR-S3 order is binding).
- Every unauthorised profile shape stays on today's in-process provider path
  (default-green preservation under adversity).
- Malformed authored delegation rules fail loudly (M-S9) — never silently
  degrade into the in-process path.
- Cognition-side failures and contract violations surface as
  PersonaExecutionError with the underlying cause preserved.
- Facade contract violations (unknown keys, missing keys, bad actor types,
  unresolvable actors) fail loudly at the cognition boundary.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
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
from cognition.engine.exceptions import OrchestrationError
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError, PersonaProviderError
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[2]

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


def _rules_ir(
    *,
    max_depth: Any = 1,
    allowed: tuple[str, ...] = (ACTOR,),
    forbidden: tuple[str, ...] = (),
    require_explicit: bool = False,
) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(max_depth),
            "allowed_targets": ListIR(items=[StringIR(t) for t in allowed]),
            "forbidden_targets": ListIR(items=[StringIR(t) for t in forbidden]),
            "require_explicit": BooleanIR(require_explicit),
        }
    )


def _persona_ir(
    *,
    name: str = "DelegatedAnalyst",
    rules: MapIR | None = None,
) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={"delegation": rules if rules is not None else _rules_ir()},
    )


def _engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(*, allow_provider: str = "openai", **overrides: Any) -> ExecutionContext:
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
                "provider_allowlist": [allow_provider],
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
        tmp_path / "admission-s3-dark.md",
    )


def _facade_never_called(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    calls = [0]

    def _boom(*args: Any, **kwargs: Any) -> Any:
        calls[0] += 1
        raise AssertionError("facade must not be reached")

    monkeypatch.setattr(
        "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _boom
    )
    return calls


# ---------------------------------------------------------------------------
# X.9 gate precedence (DR-S3: gate -> profile consult -> branch)
# ---------------------------------------------------------------------------


class TestGatePrecedence:
    def test_admission_refusal_precedes_delegation_when_authorised(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls = _facade_never_called(monkeypatch)
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaProviderError, match="admission gate blocked"):
            executor.execute(
                _persona_ir(),
                {"query": QUERY},
                _runtime_context(allow_provider="other-provider"),
            )

        assert calls[0] == 0

    def test_admission_refusal_records_diagnostics(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        _facade_never_called(monkeypatch)
        hub = _DelegationHub()
        executor = _executor(hub)

        with pytest.raises(PersonaProviderError):
            executor.execute(
                _persona_ir(),
                {"query": QUERY},
                _runtime_context(allow_provider="other-provider"),
            )

        assert executor.compatibility_diagnostics


# ---------------------------------------------------------------------------
# Unauthorised profiles stay on the in-process path (default-green)
# ---------------------------------------------------------------------------


def _in_process_executors(monkeypatch: pytest.MonkeyPatch, rules: MapIR | None):
    """Executor pair: mock in-process backend (shim-conformant) + hub personas.

    Returns the executor, the backend, and an IR carrying the SAME rules —
    the executed persona must be governed by the profile under test.
    """
    from chorais.execution.compat.provider_registry_shim import LegacyProviderAdapterShim
    from chorais.execution.mock_engine import MockProviderBackend

    backend = MockProviderBackend(response={"text": "in-process-ok"})
    hub = _DelegationHub(
        provider_backend=LegacyProviderAdapterShim("openai", backend)
    )
    if rules is not None:
        hub.personas.register(ACTOR, _engine_persona_model())
    executor = _executor(hub)
    return executor, backend, _persona_ir(rules=rules)


class TestUnauthorisedFallThrough:
    def test_max_depth_zero_stays_in_process(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, ir = _in_process_executors(
            monkeypatch, _rules_ir(max_depth=0)
        )
        result = executor.execute(ir, {"query": QUERY}, _runtime_context())
        assert backend.call_count == 1
        assert result.output == "in-process-ok"
        assert "delegated" not in result.provider_metadata

    def test_forbidden_target_stays_in_process(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, ir = _in_process_executors(
            monkeypatch, _rules_ir(forbidden=(ACTOR,))
        )
        result = executor.execute(ir, {"query": QUERY}, _runtime_context())
        assert backend.call_count == 1
        assert "delegated" not in result.provider_metadata

    def test_allowed_non_match_stays_in_process(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, ir = _in_process_executors(
            monkeypatch, _rules_ir(allowed=("SomeoneElse@1.0",))
        )
        result = executor.execute(ir, {"query": QUERY}, _runtime_context())
        assert backend.call_count == 1
        assert "delegated" not in result.provider_metadata

    def test_require_explicit_without_flag_stays_in_process(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, ir = _in_process_executors(
            monkeypatch, _rules_ir(require_explicit=True)
        )
        result = executor.execute(ir, {"query": QUERY}, _runtime_context())
        assert backend.call_count == 1
        assert "delegated" not in result.provider_metadata

    def test_require_explicit_with_flag_delegates(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context(execution_flags={"delegation": True})
        result = executor.execute(
            _persona_ir(rules=_rules_ir(require_explicit=True)), {"query": QUERY}, context
        )
        # M.5.3 (D-M5.3-1, Option 1 RATIFIED): the delegated path now
        # exercises the host-owned provider runtime — one behaviour, no
        # infrastructure-conditional execution. The in-process adapter
        # (legacy shim surface) remains untouched by the delegated crossing.
        assert hub.runtime_backend.call_count == 1
        assert result.provider_metadata["delegated"] is True
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")


# ---------------------------------------------------------------------------
# Malformed authored rules fail loudly (M-S9)
# ---------------------------------------------------------------------------


class TestMalformedAuthoredRules:
    def test_non_mapping_delegation_value_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, _ = _in_process_executors(monkeypatch, None)
        bad_ir = PersonaEffectiveIR(
            name="DelegatedAnalyst",
            version="1.0.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            governance_metadata={"delegation": StringIR("not-a-map")},
        )
        with pytest.raises(ValueError, match="must be a mapping of delegation rules"):
            executor.execute(bad_ir, {"query": QUERY}, _runtime_context())
        assert backend.call_count == 0

    def test_malformed_max_depth_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, _ = _in_process_executors(monkeypatch, None)
        rules = MapIR(
            entries={
                "max_depth": StringIR("many"),
                "allowed_targets": ListIR(items=[]),
                "forbidden_targets": ListIR(items=[]),
                "require_explicit": BooleanIR(False),
            }
        )
        with pytest.raises(ValueError):
            executor.execute(_persona_ir(rules=rules), {"query": QUERY}, _runtime_context())
        assert backend.call_count == 0

    def test_negative_max_depth_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor, backend, _ = _in_process_executors(monkeypatch, None)
        with pytest.raises(ValueError, match="max_depth must be >= 0"):
            executor.execute(
                _persona_ir(rules=_rules_ir(max_depth=-2)),
                {"query": QUERY},
                _runtime_context(),
            )
        assert backend.call_count == 0


# ---------------------------------------------------------------------------
# Bridge failure surfacing
# ---------------------------------------------------------------------------


class TestBridgeFailureSurfacing:
    def test_facade_failure_wraps_in_persona_execution_error(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        def _explode(self_facade: Any, *args: Any, **kwargs: Any) -> Any:
            raise OrchestrationError("Cognition orchestration failed")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _explode
        )
        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert isinstance(excinfo.value.__cause__, OrchestrationError)

    def test_response_wrong_envelope_kind_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch, tmp_path: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        def _bad_envelope(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            response = dict(envelope)
            response["envelope_kind"] = "runtime"
            response["envelope_type"] = "runtime.success"
            return response

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _bad_envelope,
        )
        with pytest.raises(PersonaExecutionError, match="envelope_kind must be 'delegation'"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

    def test_response_identity_drift_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        def _drifted(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            from cognition.delegation import DelegationResponse

            payload = dict(envelope["payload"])
            payload["execution_id"] = "exec-tampered"
            response = DelegationResponse(
                execution_id="exec-tampered",
                actor_reference=payload["actor_reference"],
                outputs={"output": "drifted"},
            )
            envelope = dict(envelope)
            envelope["envelope_type"] = "delegation.response"
            envelope["payload"] = response.to_dict()
            return envelope

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _drifted,
        )
        with pytest.raises(PersonaExecutionError, match="identity drift"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

    def test_unresolvable_actor_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        executor = _executor(hub)
        missing_ir = _persona_ir(name="NoSuchActor")
        rules = _rules_ir(allowed=("NoSuchActor@1.0.0",))
        missing_ir = PersonaEffectiveIR(
            name="NoSuchActor",
            version="1.0.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            governance_metadata={"delegation": rules},
        )
        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(missing_ir, {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None

    def test_empty_query_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        with pytest.raises(PersonaExecutionError, match="query must be non-empty"):
            executor.execute(_persona_ir(), {"query": ""}, _runtime_context())

    def test_whitespace_query_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        with pytest.raises(PersonaExecutionError, match="query must be non-empty"):
            executor.execute(_persona_ir(), {"query": "   "}, _runtime_context())


# ---------------------------------------------------------------------------
# Facade dark paths (cognition boundary)
# ---------------------------------------------------------------------------


def _request_envelope_dict(payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "natos_version": "1.0.0",
        "envelope_kind": "delegation",
        "envelope_type": "delegation.request",
        "envelope_version": 1,
        "id": "delegation-request-fixed",
        "trace_hash": "trace-fixed",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {"execution_id": payload["execution_id"]},
        "payload": payload,
    }


def _payload(**overrides: Any) -> dict[str, Any]:
    payload = {
        "actor_reference": ACTOR,
        "actor_type": "persona",
        "execution_id": "exec-s3-1",
        "stage_id": "stage-1",
        "query": QUERY,
    }
    payload.update(overrides)
    return payload


class TestFacadeDarkPaths:
    def _facade(self) -> Any:
        from cognition.engine.runtime import CognitionEngineRuntime

        return CognitionEngineRuntime()

    def test_empty_query_rejected_at_boundary(self) -> None:
        with pytest.raises(ValueError, match="query must be non-empty"):
            self._facade().execute_delegation(
                _request_envelope_dict(_payload(query="   ")), repo_root=REPO_ROOT
            )

    def test_non_string_query_rejected(self) -> None:
        with pytest.raises(TypeError, match="query must be a string"):
            self._facade().execute_delegation(
                _request_envelope_dict(_payload(query=42)), repo_root=REPO_ROOT
            )

    def test_non_string_memory_reference_rejected(self) -> None:
        payload = _payload(memory_references=[7])
        with pytest.raises(TypeError, match="memory_references elements must be strings"):
            self._facade().execute_delegation(
                _request_envelope_dict(payload), repo_root=REPO_ROOT
            )

    def test_non_mapping_context_rejected(self) -> None:
        payload = _payload(context=["not", "a", "mapping"])
        with pytest.raises(TypeError, match="context must be a mapping"):
            self._facade().execute_delegation(
                _request_envelope_dict(payload), repo_root=REPO_ROOT
            )