"""HITL-3 Batch M — M.4.4 S4 dark validation: D-8 identity failure modes.

Dark area of the S4 validation mandate (dark = failure modes, bad inputs,
errors). Actively proves the negative space of the ratified D-8 identity
lifecycle (readiness §9, RATIFIED as DR-1):

- §9.4 replay echo enforcement: a response that drifts, drops, or tampers
  with the Chorais-assigned counter/identity pair fails loudly at the seam.
- §9.6 loud failure everywhere: no silent fallback, no default identity —
  identity computation failures, materialisation without identity, and
  corrupt counter state all surface as typed loud errors (S1 secondary
  defaults: TypeError for type violations, ValueError for semantic ones).
- Counter integrity: corruption fails loudly; the counter is never consumed
  on unauthorised or X.9-blocked attempts (default-green), and — per the
  ratified ``tool_invocation_counter`` analog — consumed per issued
  delegation attempt, so retries advance rather than reuse identities.
- §9.5 guard non-vacuity: the fresh-hub identity guard would actually catch
  an identity regression (different logical inputs ⇒ different identity).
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
from cognition.delegation import DelegationRequest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError, PersonaProviderError
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3 dark harness)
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
        "request_id": "req-s4",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-s4-1",
        "trace_id": "trace-s4-1",
        # M.5.3 amendment (D-M5.3-1): the delegated path exercises the host
        # provider runtime, which requires the production provider-context
        # infrastructure (retired S3/S4 harness assumption; see the M.5.3
        # Evidence Re-Baselining Appendix).
        "provider_context": ProviderContext(),
        "metadata": {
            "governanceMetadata": {
                "governanceId": "gov-s4",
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
        tmp_path / "admission-s4-dark.md",
    )


def _identity_kwargs(**overrides: Any) -> dict[str, Any]:
    kwargs: dict[str, Any] = {
        "execution_id": "exec-s4-1",
        "stage_id": "stage-1",
        "actor_reference": ACTOR,
        "actor_type": "persona",
        "context_values": {"execution_id": "exec-s4-1", "trace_id": "trace-s4-1"},
        "execution_parameters": {"temperature": 0.2, "max_tokens": 128},
        "delegation_counter": 1,
    }
    kwargs.update(overrides)
    return kwargs


# ---------------------------------------------------------------------------
# §9.4 replay-echo enforcement through the full bridge
# ---------------------------------------------------------------------------


class TestReplayEchoEnforcement:
    @staticmethod
    def _facade_response(
        request_payload: dict[str, Any],
        *,
        replay_metadata: dict[str, Any],
    ) -> dict[str, Any]:
        from cognition.delegation import DelegationResponse

        payload = dict(request_payload)
        response = DelegationResponse(
            execution_id=payload["execution_id"],
            actor_reference=payload["actor_reference"],
            outputs={"output": "cognitive result"},
            replay_metadata=replay_metadata,
        )
        return {
            "natos_version": "1.0.0",
            "envelope_kind": "delegation",
            "envelope_type": "delegation.response",
            "envelope_version": 1,
            "id": "delegation-response-fixed",
            "trace_hash": "trace-fixed",
            "created_at": "2026-01-01T00:00:00+00:00",
            "metadata": {"execution_id": response.execution_id},
            "payload": response.to_dict(),
        }

    def _counter_drift(self, monkeypatch: pytest.MonkeyPatch, drift: dict[str, Any]) -> None:
        def _drifted(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            payload = dict(envelope["payload"])
            replay = {
                key: payload["runtime_metadata"][key]
                for key in ("delegation_counter", "delegation_identity")
                if key in payload["runtime_metadata"]
            }
            replay.update(drift)
            return self._facade_response(payload, replay_metadata=replay)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _drifted
        )

    def test_response_counter_drift_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        self._counter_drift(monkeypatch, {"delegation_counter": 99})
        executor = _executor(_DelegationHub())
        with pytest.raises(PersonaExecutionError, match="replay drift"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

    def test_response_identity_drift_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        self._counter_drift(monkeypatch, {"delegation_identity": "0" * 64})
        executor = _executor(_DelegationHub())
        with pytest.raises(PersonaExecutionError, match="replay drift"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

    def test_missing_replay_echo_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The pre-S4 facade shape (empty replay_metadata) must be rejected
        # now that the seam carries the D-8 pair — regression guard.
        def _empty_echo(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            payload = dict(envelope["payload"])
            return self._facade_response(payload, replay_metadata={})

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _empty_echo
        )
        executor = _executor(_DelegationHub())
        with pytest.raises(PersonaExecutionError, match="replay drift"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

    def test_dropped_counter_in_echo_wraps_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        def _partial_echo(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            payload = dict(envelope["payload"])
            identity = payload["runtime_metadata"]["delegation_identity"]
            return self._facade_response(
                payload, replay_metadata={"delegation_identity": identity}
            )

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _partial_echo
        )
        executor = _executor(_DelegationHub())
        with pytest.raises(PersonaExecutionError, match="replay drift"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())


# ---------------------------------------------------------------------------
# §9.6 loud failure at the seam through full execution
# ---------------------------------------------------------------------------


class TestLoudFailureSemantics:
    def test_corrupt_counter_type_fails_loudly_through_execute(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            lambda facade, envelope, **kwargs: (_ for _ in ()).throw(AssertionError("unreachable")),
        )
        executor = _executor(_DelegationHub())
        context = _runtime_context(
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s4",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["openai"],
                },
                "delegation_counter": "corrupt",
            }
        )
        with pytest.raises(PersonaExecutionError, match="delegation_counter must be an int"):
            executor.execute(_persona_ir(), {"query": QUERY}, context)

    def test_bool_counter_fails_loudly_through_execute(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            lambda facade, envelope, **kwargs: (_ for _ in ()).throw(AssertionError("unreachable")),
        )
        executor = _executor(_DelegationHub())
        context = _runtime_context(
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s4",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["openai"],
                },
                "delegation_counter": True,
            }
        )
        with pytest.raises(PersonaExecutionError, match="delegation_counter must be an int"):
            executor.execute(_persona_ir(), {"query": QUERY}, context)

    def test_missing_delegation_identity_at_materialisation_fails_loudly(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A tampered request (identity stripped after computation) must fail
        # at materialisation — no silent fallback envelope id (§9.6).
        def _strip_identity(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            raise AssertionError("bridge must not be reached")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _strip_identity
        )
        executor = _executor(_DelegationHub())
        original_build = executor._build_delegation_request

        def _build_without_identity(self_facade: Any, **kwargs: Any) -> Any:
            request = original_build(**kwargs)
            return DelegationRequest(
                execution_id=request.execution_id,
                stage_id=request.stage_id,
                actor_reference=request.actor_reference,
                actor_type=request.actor_type,
                query=request.query,
                context=request.context,
                runtime_metadata={"provider": "openai", "model": "gpt-4"},
                governance_metadata=request.governance_metadata,
                memory_references=request.memory_references,
                execution_parameters=request.execution_parameters,
            )

        monkeypatch.setattr(
            "chorais.runtime.persona_executor.PersonaExecutor._build_delegation_request",
            _build_without_identity,
        )
        with pytest.raises(PersonaExecutionError, match="delegation identity"):
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())


# ---------------------------------------------------------------------------
# Counter integrity under adversity (default-green, no consumption on failure)
# ---------------------------------------------------------------------------


class TestCounterIntegrityUnderAdversity:
    def test_admission_blocked_execution_never_consumes_counter(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls = [0]

        def _boom(*args: Any, **kwargs: Any) -> Any:
            calls[0] += 1
            raise AssertionError("facade must not be reached")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _boom
        )
        executor = _executor(_DelegationHub())
        context = _runtime_context(allow_provider="other-provider")
        with pytest.raises(PersonaProviderError, match="admission gate blocked"):
            executor.execute(_persona_ir(), {"query": QUERY}, context)
        metadata = executor._ensure_metadata(context)
        assert "delegation_counter" not in metadata
        assert calls[0] == 0

    def test_failed_delegation_build_does_not_consume_counter(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        executor = _executor(_DelegationHub())
        # Missing execution identity fails BEFORE counter assignment (§9.6).
        context = _runtime_context(execution_id=None, request_id=None)
        with pytest.raises(PersonaExecutionError, match="non-empty execution identity"):
            executor.execute(_persona_ir(), {"query": QUERY}, context)
        metadata = executor._ensure_metadata(context)
        assert "delegation_counter" not in metadata

    def test_failed_crossing_consumes_its_ordinal_and_retry_advances(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The ratified analog (tool_invocation_counter) is per-ATTEMPT: the
        # counter increments when the delegation is issued (assigned at
        # delegation time, §9.3), before the outcome is known — exactly like
        # ``stage_executor._invoke_tool`` increments before the try. A failed
        # crossing consumes its ordinal; the retry advances to the next one,
        # so every issued delegation request carries a distinct identity.
        original = CognitionEngineRuntime.execute_delegation

        def _explode(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            raise RuntimeError("cognition unavailable")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _explode
        )
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()
        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed"):
            executor.execute(_persona_ir(), {"query": QUERY}, context)

        captured: dict[str, Any] = {}

        def _real(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            captured["request"] = dict(envelope)
            return original(facade, envelope, **kwargs)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _real
        )
        executor.execute(_persona_ir(), {"query": QUERY}, context)
        retry_metadata = captured["request"]["payload"]["runtime_metadata"]
        assert retry_metadata["delegation_counter"] == 2
        # The retry's identity differs from the failed attempt's — issued
        # requests never share a delegation identity.
        assert retry_metadata["delegation_counter"] != 1


# ---------------------------------------------------------------------------
# §9.6 typed failures of the identity function itself
# ---------------------------------------------------------------------------


class TestIdentityFunctionLoudFailures:
    def test_type_violations_raise_typeerror(self) -> None:
        with pytest.raises(TypeError):
            compute_delegation_identity(**_identity_kwargs(execution_id=None))
        with pytest.raises(TypeError):
            compute_delegation_identity(**_identity_kwargs(stage_id=1.5))
        with pytest.raises(TypeError):
            compute_delegation_identity(**_identity_kwargs(actor_reference=b"ref"))
        with pytest.raises(TypeError):
            compute_delegation_identity(**_identity_kwargs(delegation_counter=1.0))

    def test_semantic_violations_raise_valueerror(self) -> None:
        with pytest.raises(ValueError):
            compute_delegation_identity(**_identity_kwargs(execution_id="  "))
        with pytest.raises(ValueError):
            compute_delegation_identity(**_identity_kwargs(stage_id=""))
        with pytest.raises(ValueError):
            compute_delegation_identity(**_identity_kwargs(actor_type=" "))
        with pytest.raises(ValueError):
            compute_delegation_identity(**_identity_kwargs(delegation_counter=0))
        with pytest.raises(ValueError):
            compute_delegation_identity(**_identity_kwargs(delegation_counter=-1))

    def test_no_default_identity_on_any_failure(self) -> None:
        # §9.6: every failure path raises; no path returns a fallback hash.
        failures = [
            lambda: compute_delegation_identity(**_identity_kwargs(execution_id="")),
            lambda: compute_delegation_identity(**_identity_kwargs(delegation_counter=0)),
            lambda: compute_delegation_identity(**_identity_kwargs(context_values=None)),
        ]
        for failure in failures:
            with pytest.raises((TypeError, ValueError)):
                failure()


# ---------------------------------------------------------------------------
# §9.5 guard non-vacuity
# ---------------------------------------------------------------------------


class TestGuardNonVacuity:
    def test_guard_catches_input_drift(self) -> None:
        # The fresh-hub guard must fail if identity inputs drift — pin the
        # discriminating power the guard relies on.
        baseline = compute_delegation_identity(**_identity_kwargs())
        drifted = [
            compute_delegation_identity(**_identity_kwargs(stage_id="stage-2")),
            compute_delegation_identity(**_identity_kwargs(actor_reference="Other@1.0")),
            compute_delegation_identity(**_identity_kwargs(actor_type="arbiter")),
            compute_delegation_identity(
                **_identity_kwargs(context_values={"execution_id": "e", "trace_id": "other"})
            ),
            compute_delegation_identity(
                **_identity_kwargs(execution_parameters={"max_tokens": 999})
            ),
            compute_delegation_identity(**_identity_kwargs(delegation_counter=2)),
        ]
        assert all(value != baseline for value in drifted)