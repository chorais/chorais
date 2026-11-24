"""HITL-3 Batch M — M.4.4 S8 integration validation: provider-authority coexistence.

Integration area of the S8 validation mandate. Proves that after the R2/R3
provider-invoker authority retirement the system still works as a whole:

- the standard CLI drives the real ADR-0092 bridge end-to-end
  (``main([...cognition run...])`` → shared core → ONE bridge → real
  delegation response envelope) — re-proven post-retirement;
- the authoritative X.9-gated provider path
  (``chorais.runtime.provider_runtime.invoke_provider``) remains functional
  and stable post-retirement, and the admission gate still blocks unauthorised
  providers loudly;
- the live provider-consumer chain (``ProviderInvocationEngine``) imports
  cleanly;
- the cognition production tree and the governed cognition test tree carry
  zero references to the retired module.
"""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.cli.main import main
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.provider_runtime import invoke_provider

from tests.admission.suite._admission_suite_helpers import build_execution_context

REPO_ROOT = Path(__file__).resolve().parents[2]

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S5/S7 integration harness)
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


class _DelegationHub:
    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()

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


def _hub() -> _DelegationHub:
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model())
    return hub


# ---------------------------------------------------------------------------
# Standard CLI bridge e2e — post-retirement
# ---------------------------------------------------------------------------


class TestBridgeEndToEndPostRetirement:
    def test_main_cognition_run_still_drives_the_bridge(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = main(
                ["--no-color", "cognition", "run", QUERY, "--persona", ACTOR]
            )

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_kind"] == "delegation"
        assert envelope["envelope_type"] == "delegation.response"
        payload = envelope["payload"]
        assert payload["actor_reference"] == ACTOR
        assert payload["outputs"]["selected_persona_id"] == ACTOR
        assert payload["replay_metadata"]["delegation_counter"] == 1

    def test_response_originates_from_the_one_bridge(
        self, capsys: Any, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _hub()

        calls: list[str] = []
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            calls.append("bridge")
            return original(self_facade, envelope, **kwargs)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _capture,
        )
        monkeypatch.setattr(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        )

        exit_code = main(
            ["--no-color", "cognition", "run", QUERY, "--persona", ACTOR]
        )
        assert exit_code == 0
        capsys.readouterr()
        assert calls == ["bridge"]


# ---------------------------------------------------------------------------
# The authoritative X.9-gated provider path remains functional
# ---------------------------------------------------------------------------


class TestAuthoritativeProviderPathFunctional:
    def test_admission_gated_invoke_provider_happy_path_is_stable(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
            lambda self, context, provider_request: {
                "output": "ok",
                "provider_metadata": {},
            },
        )

        outputs: list[str] = []
        for _ in range(2):
            context = build_execution_context(
                provider_name="allowed-provider", allowlist=["allowed-provider"]
            )
            response = invoke_provider(
                context, "allowed-provider", {"model": "m", "prompt": "hello"}
            )
            outputs.append(response.output_text)

        assert outputs[0] == outputs[1] == "ok"

    def test_admission_gate_blocks_unauthorised_providers_loudly(self) -> None:
        context = build_execution_context(
            provider_name="blocked-provider", allowlist=["allowed-provider"]
        )
        provider_info_before = deepcopy(context.provider_info)

        with pytest.raises(
            ProviderInvocationRuntimeError,
            match=r"admission gate blocked provider",
        ):
            invoke_provider(
                context, "blocked-provider", {"model": "m", "prompt": "hello"}
            )

        assert context.provider_info != provider_info_before

    def test_provider_invocation_engine_imports_cleanly(self) -> None:
        from chorais.runtime.scena_invocation import ProviderInvocationEngine

        assert ProviderInvocationEngine is not None


# ---------------------------------------------------------------------------
# The retired surface is fully removed from both trees
# ---------------------------------------------------------------------------


class TestRetiredSurfaceFullyRemoved:
    def test_cognition_production_tree_has_zero_references(self) -> None:
        offending: list[str] = []
        for path in sorted((REPO_ROOT / "cognition").rglob("*.py")):
            if "provider_invoker" in path.read_text(encoding="utf-8", errors="replace"):
                offending.append(path.relative_to(REPO_ROOT).as_posix())
        assert offending == []

    def test_governed_cognition_test_tree_has_zero_references(self) -> None:
        offending: list[str] = []
        for path in sorted((REPO_ROOT / "tests" / "cognition").rglob("*.py")):
            if "provider_invoker" in path.read_text(encoding="utf-8", errors="replace"):
                offending.append(path.relative_to(REPO_ROOT).as_posix())
        assert offending == []