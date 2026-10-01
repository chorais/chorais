"""HITL-3 Batch M — M.4.4 S7 dark validation: Mode B failure modes.

Dark area of the S7 validation mandate (dark = failure modes, bad inputs,
errors). Every failure crosses the loud-failure chain end-to-end and emits
the canonical CLI error surface (``format_cli_error_output``) with exit 1:

- unresolvable actor references (empty hub + stdlib miss)
- actor resolution that does not yield a PersonaModel (facade rejection)
- contract violations: blank query, missing execution identity
- response tampering: replay-echo drift, wrong envelope kind
- inspect surfaces that fail loudly when the hub cannot serve them
- fabricated command surfaces are rejected at parse level
"""

from __future__ import annotations

import json
from types import SimpleNamespace
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.cli.cognition_integration import handle_cognition_run
from chorais.cli.main import main
from chorais.cli.versioning import CLIVersionContext

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-s7-dark-1"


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


def _version_context() -> CLIVersionContext:
    return CLIVersionContext(
        envelope_version=1,
        namespace="exec/exec-s7-dark-1",
        execution_id=EXECUTION_ID,
        trace_id="trace-s7-dark-1",
    )


def _run_args(**overrides: Any) -> Any:
    import argparse as argparse_module

    fields: dict[str, Any] = {
        "query": QUERY,
        "persona": ACTOR,
        "provider": "",
        "output_format": "json",
        "envelope_version": 1,
        "namespace": None,
    }
    fields.update(overrides)
    return argparse_module.Namespace(**fields)


def _canonical_error(capsys: Any) -> dict[str, Any]:
    return json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------------------
# Resolution failures (through the real bridge)
# ---------------------------------------------------------------------------


class TestResolutionFailures:
    def test_unresolvable_actor_via_main_is_canonical_error(
        self, capsys: Any
    ) -> None:
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub",
            lambda: _DelegationHub(),
        ):
            exit_code = main(
                ["--no-color", "cognition", "run", QUERY, "--persona", "Missing@1.0.0"]
            )
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert error["error_code"]
        assert "not found" in error["message"] or "resolve" in error["message"].lower()

    def test_non_persona_actor_fails_at_the_facade(
        self, capsys: Any
    ) -> None:
        hub = _DelegationHub()
        # Passes the resolver's persona_id duck check but is not a
        # PersonaModel — the facade's PersonaModel gate rejects it loudly.
        hub.personas.register(ACTOR, SimpleNamespace(persona_id=ACTOR))
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(_run_args(), version_context=_version_context())
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert "PersonaModel" in error["message"]


# ---------------------------------------------------------------------------
# Contract violations
# ---------------------------------------------------------------------------


class TestContractViolations:
    def test_blank_query_via_main_is_canonical_error(self, capsys: Any) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = main(["--no-color", "cognition", "run", "   "])
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert "query" in error["message"].lower()

    def test_missing_execution_identity_is_canonical_error(
        self, capsys: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        broken_context = CLIVersionContext(
            envelope_version=1,
            namespace="exec/x",
            execution_id=EXECUTION_ID,
            trace_id="trace-x",
        )
        broken_context.execution_id = ""
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(), version_context=broken_context
            )
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert "execution identity" in error["message"]


# ---------------------------------------------------------------------------
# Response tampering (loud dematerialisation chain)
# ---------------------------------------------------------------------------


class TestResponseTampering:
    def test_replay_echo_drift_is_canonical_error(self, capsys: Any) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())

        original = __import__(
            "cognition.engine.runtime", fromlist=["CognitionEngineRuntime"]
        ).CognitionEngineRuntime.execute_delegation

        def _tampered(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            response_envelope = original(self_facade, envelope, **kwargs)
            drift = dict(response_envelope["payload"]["replay_metadata"])
            drift["delegation_identity"] = "drifted-identity"
            payload = dict(response_envelope["payload"])
            payload["replay_metadata"] = drift
            envelope_out = dict(response_envelope)
            envelope_out["payload"] = payload
            return envelope_out

        with patch(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _tampered,
        ), patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(_run_args(), version_context=_version_context())
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert "replay drift" in error["message"] or "echo" in error["message"].lower()

    def test_wrong_response_envelope_kind_is_canonical_error(
        self, capsys: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())

        def _wrong_kind(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            return {"envelope_kind": "runtime", "envelope_type": "runtime.success"}

        with patch(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _wrong_kind,
        ), patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(_run_args(), version_context=_version_context())
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert "envelope_kind" in error["message"]


# ---------------------------------------------------------------------------
# Inspect failures
# ---------------------------------------------------------------------------


class TestInspectFailures:
    def test_hub_without_snapshot_surface_fails_loudly(self, capsys: Any) -> None:
        import argparse as argparse_module

        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub",
            lambda: _DelegationHub(),
        ):
            from chorais.cli.cognition_integration import handle_cognition_inspect

            exit_code = handle_cognition_inspect(
                argparse_module.Namespace(artifact="personas")
            )
        assert exit_code == 1
        error = _canonical_error(capsys)
        assert error["error_code"]

    def test_unknown_inspect_artifact_is_rejected_at_parse(self) -> None:
        from chorais.cli.main import _build_parser

        parser = _build_parser()
        with pytest.raises(SystemExit) as excinfo:
            parser.parse_args(["cognition", "inspect", "providers2"])
        assert excinfo.value.code == 2


# ---------------------------------------------------------------------------
# Fabricated surfaces stay rejected through the standard entry point
# ---------------------------------------------------------------------------


class TestFabricatedSurfacesRejectedThroughMain:
    @pytest.mark.parametrize("argv", [
        ["cognition", "explain", "q"],
        ["cognition", "trace", "q"],
        ["cognition", "replay", "exec-1"],
    ])
    def test_main_rejects_fabricated_subcommands(self, argv: list[str]) -> None:
        with pytest.raises(SystemExit) as excinfo:
            main(argv)
        assert excinfo.value.code == 2