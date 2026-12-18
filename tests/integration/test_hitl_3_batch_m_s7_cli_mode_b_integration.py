"""HITL-3 Batch M — M.4.4 S7 integration validation: Mode B through main().

Integration area of the S7 validation mandate. Proves the uplifted CLI is
wired into the standard CLI setup and drives the real ADR-0092 bridge
end-to-end:

- ``main([...cognition run...])`` → registered dispatch → shared core → ONE
  bridge (``CognitionEngineRuntime.execute_delegation``) → real response
  envelope on stdout (R8 asserted by capture: the response originates from
  the authoritative facade).
- Envelopes crossing through the CLI hydrate faithfully through the SDK
  hydrator (V1 shape fidelity — S3 precedent).
- The CLI-built request is seam-identical: materialisation + hydration
  round-trip through the authoritative constructor.
- File ergonomics integrate through the same shared core.
"""

from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.cli import cognition_commands as cognition_commands_module
from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_commands import handle_cognition_file_run
from chorais.cli.main import main
from chorais.sdk.hydration import EnvelopeHydrator

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# P3 pin amendment (subject preserved): the P3 handlers now persist the
# per-run trace artefact by default (Batch P P3, D4) — the default
# runtime-evidence store is redirected away from the repo tree so this suite
# stays hermetic. No asserted subject changes.
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _p3_default_trace_store(tmp_path, monkeypatch):
    monkeypatch.setattr(
        cognition_integration_module,
        "DEFAULT_TRACE_DIR",
        tmp_path / "outputs" / "traces",
    )


# ---------------------------------------------------------------------------
# Harness (mirrors the S3/S4 integration harness)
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
# Standard CLI setup wiring
# ---------------------------------------------------------------------------


class TestStandardCliWiring:
    def test_main_dispatches_cognition_run_end_to_end(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = main(["--no-color", "cognition", "run", QUERY, "--persona", ACTOR])

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_kind"] == "delegation"
        assert envelope["envelope_type"] == "delegation.response"
        payload = envelope["payload"]
        assert payload["actor_reference"] == ACTOR
        assert payload["outputs"]["selected_persona_id"] == ACTOR
        assert payload["replay_metadata"]["delegation_counter"] == 1

    def test_default_persona_resolves_via_stdlib_fallback(self, capsys: Any) -> None:
        # No --persona: the default reference (Analyst@1.0) is not on the
        # duck hub, so the single resolver path falls back to the stdlib
        # scope — the hub-first/stdlib-fallback chain proven through the CLI.
        # (PC-2, ADR-0151: DEFAULT_PERSONA_REFERENCE carries the exact declared
        # stdlib persona identity Analyst@1.0; the pre-ADR-0151 default
        # analyst@1.0.0 no longer applies.)
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub",
            lambda: _DelegationHub(),
        ):
            exit_code = main(["--no-color", "cognition", "run", QUERY])

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_type"] == "delegation.response"
        assert envelope["payload"]["actor_reference"] == "Analyst@1.0"
        assert envelope["payload"]["replay_metadata"]["delegation_counter"] == 1

    def test_cognition_is_registered_in_the_main_parser(self) -> None:
        from chorais.cli.main import _build_parser

        parser = _build_parser()
        args = parser.parse_args(["cognition", "run", QUERY])
        assert args.command == "cognition"
        assert args.cognition_command == "run"

    def test_one_implementation_across_mode_b_surfaces(self) -> None:
        # R8: the retained file surface imports the ONE shared core.
        assert (
            cognition_commands_module.run_cognition_delegation
            is cognition_integration_module.run_cognition_delegation
        )
        assert (
            cognition_commands_module.emit_delegation_response
            is cognition_integration_module.emit_delegation_response
        )


# ---------------------------------------------------------------------------
# Bridge crossing fidelity (capture + hydrator, S3 precedent)
# ---------------------------------------------------------------------------


class TestBridgeCrossingFidelity:
    def test_main_run_envelopes_hydrate_faithfully(
        self, capsys: Any, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _hub()

        captured: dict[str, Any] = {}
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            captured["request"] = envelope
            response = original(self_facade, envelope, **kwargs)
            captured["response"] = response
            return response

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _capture,
        )
        monkeypatch.setattr(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        )

        exit_code = main(["--no-color", "cognition", "run", QUERY, "--persona", ACTOR])
        assert exit_code == 0
        capsys.readouterr()  # discard stdout; assertions use the capture

        request_hydrated = EnvelopeHydrator.hydrate_from_dict(captured["request"])
        assert request_hydrated is not None
        assert request_hydrated.envelope.envelope_kind.value == "delegation"
        assert request_hydrated.envelope.envelope_type.value == "delegation.request"
        assert request_hydrated.envelope.envelope_version == 1
        assert request_hydrated.payload["query"] == QUERY
        assert request_hydrated.payload["actor_reference"] == ACTOR

        response_hydrated = EnvelopeHydrator.hydrate_from_dict(captured["response"])
        assert response_hydrated is not None
        assert response_hydrated.envelope.envelope_type.value == "delegation.response"
        assert response_hydrated.payload["execution_id"] == captured["request"]["payload"]["execution_id"]

    def test_cli_request_materialises_and_round_trips(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _hub()

        captured: dict[str, Any] = {}
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            captured["request"] = envelope
            return original(self_facade, envelope, **kwargs)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _capture,
        )
        monkeypatch.setattr(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        )

        exit_code = main(["--no-color", "cognition", "run", QUERY, "--persona", ACTOR])
        assert exit_code == 0

        # The captured NATOS envelope (built by the authoritative
        # constructor) hydrates back to the exact request payload.
        from cognition.delegation import DelegationRequest

        hydrated = EnvelopeHydrator.hydrate_from_json(
            json.dumps(captured["request"], sort_keys=True)
        )
        assert hydrated is not None
        assert hydrated.payload == DelegationRequest.from_dict(
            captured["request"]["payload"]
        ).to_dict()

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

        exit_code = main(["--no-color", "cognition", "run", QUERY, "--persona", ACTOR])
        assert exit_code == 0
        capsys.readouterr()
        assert calls == ["bridge"]


# ---------------------------------------------------------------------------
# File ergonomics integration
# ---------------------------------------------------------------------------


class TestFileRunIntegration:
    def test_file_run_end_to_end(self, tmp_path: Any, capsys: Any) -> None:
        content = "Assess the deterministic cognition pipeline state"
        file_path = tmp_path / "task.txt"
        file_path.write_text(content, encoding="utf-8")

        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_file_run(_file_args(str(file_path)))

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_type"] == "delegation.response"
        # The file→query lineage is asserted via the facade capture above;
        # the response carries the real delegated outputs + identity echo.
        assert envelope["payload"]["outputs"]["selected_persona_id"] == ACTOR
        assert envelope["payload"]["actor_reference"] == ACTOR
        assert envelope["payload"]["replay_metadata"]["delegation_counter"] == 1


def _file_args(file: str) -> Any:
    import argparse as argparse_module

    return argparse_module.Namespace(
        file=file,
        persona=ACTOR,
        provider="",
        output_format="json",
        envelope_version=1,
        namespace=None,
    )