"""HITL-3 Batch M — M.4.4 S7 golden validation: Mode B happy paths.

Golden area of the S7 validation mandate (golden = happy paths). Proves the
registered Mode B command family executes cognition through the ADR-0092
bridge end-to-end with honest, deterministic output:

- run: runtime-backed request → ONE bridge (R8) → real delegation response
  envelope emitted verbatim (no V2 re-wrapping, no fabricated fragments).
- Determinism: identical logical inputs (fixed CLI version context, fresh
  hubs) yield identical response payloads, trace hashes and envelope ids —
  wall-clock ``created_at`` is the only volatile field (D-8 §9).
- inspect: real hub snapshot surfaces, canonical JSON output.
- File ergonomics: file content travels verbatim as the canonical query.
"""

from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.cli.cognition_commands import handle_cognition_file_run
from chorais.cli.cognition_integration import (
    handle_cognition_inspect,
    handle_cognition_run,
)
from chorais.cli.versioning import CLIVersionContext

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-s7-golden-1"
TRACE_ID = "trace-s7-golden-1"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3/S4 golden harness)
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


class _SnapHub(_DelegationHub):
    def get_persona_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_kind": "persona",
            "payload": {
                "category": "personas",
                "entry_count": 1,
                "entries": [{"entry_id": ACTOR}],
            },
        }

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_kind": "cluster",
            "payload": {"category": "clusters", "entry_count": 0, "entries": []},
        }

    def get_provider_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_kind": "provider",
            "payload": {"category": "providers", "entry_count": 0, "entries": []},
        }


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
        namespace="exec/exec-s7-golden-1",
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
    )


def _hub() -> _DelegationHub:
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model())
    return hub


def _run_args(output_format: str = "json") -> Any:
    import argparse as argparse_module

    return argparse_module.Namespace(
        query=QUERY,
        persona=ACTOR,
        provider="mock",
        output_format=output_format,
        envelope_version=1,
        namespace=None,
    )


def _file_args(file: str, output_format: str = "json") -> Any:
    import argparse as argparse_module

    return argparse_module.Namespace(
        file=file,
        persona=ACTOR,
        provider="mock",
        output_format=output_format,
        envelope_version=1,
        namespace=None,
    )


def _run_json(capsys: Any) -> dict[str, Any]:
    return json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------------------
# run — happy path through the real bridge
# ---------------------------------------------------------------------------


class TestRunHappyPath:
    def test_response_envelope_is_real_and_honest(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(), version_context=_version_context()
            )
        assert exit_code == 0
        envelope = _run_json(capsys)

        # The emitted object IS the delegation response envelope (V1 shape).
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
        assert isinstance(payload["outputs"], dict)
        assert isinstance(payload["traces"], list)
        assert isinstance(payload["governance_outcomes"], dict)
        assert isinstance(payload["adjudication_outcomes"], dict)
        assert payload["memory_outputs"] == []

        # The delegated engine output is the real orchestrator output.
        assert payload["outputs"].get("selected_persona_id") == ACTOR

    def test_envelope_id_derives_from_identity(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            handle_cognition_run(_run_args(), version_context=_version_context())
        envelope = _run_json(capsys)
        identity = envelope["payload"]["replay_metadata"]["delegation_identity"]
        assert envelope["id"] == f"delegation-response-{identity}"

    def test_identical_inputs_are_fully_deterministic(self, capsys: Any) -> None:
        # §9.5 fresh-hub guard, CLI variant: two fresh hubs + identical
        # logical inputs ⇒ identical envelopes except the wall-clock stamp.
        envelopes: list[dict[str, Any]] = []
        for _ in range(2):
            hub = _hub()
            with patch(
                "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
            ):
                exit_code = handle_cognition_run(
                    _run_args(), version_context=_version_context()
                )
            assert exit_code == 0
            envelopes.append(_run_json(capsys))

        first, second = envelopes
        assert first.pop("created_at") != second.pop("created_at")
        assert first == second
        assert first["trace_hash"] == second["trace_hash"]
        assert first["id"] == second["id"]

    def test_text_output_is_key_value_lines(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(output_format="text"), version_context=_version_context()
            )
        assert exit_code == 0
        out = capsys.readouterr().out
        assert out.startswith(f"execution_id={EXECUTION_ID}\n")
        assert f"actor_reference={ACTOR}\n" in out
        assert "output=" in out
        assert "trace_hash=" in out

    def test_yaml_output_parses(self, capsys: Any) -> None:
        pytest.importorskip("yaml")
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(output_format="yaml"), version_context=_version_context()
            )
        assert exit_code == 0
        import yaml

        envelope = yaml.safe_load(capsys.readouterr().out)
        assert envelope["envelope_type"] == "delegation.response"
        assert envelope["payload"]["execution_id"] == EXECUTION_ID


# ---------------------------------------------------------------------------
# inspect — real hub snapshot surfaces
# ---------------------------------------------------------------------------


class TestInspectHappyPath:
    @pytest.mark.parametrize(
        ("artifact", "kind"),
        [("personas", "persona"), ("clusters", "cluster"), ("providers", "provider")],
    )
    def test_snapshot_categories_emit_canonically(
        self, artifact: str, kind: str, capsys: Any
    ) -> None:
        import argparse as argparse_module

        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: _SnapHub()
        ):
            exit_code = handle_cognition_inspect(
                argparse_module.Namespace(artifact=artifact)
            )
        assert exit_code == 0
        snapshot = _run_json(capsys)
        assert snapshot["snapshot_kind"] == kind
        assert snapshot["payload"]["category"] == f"{kind}s"


# ---------------------------------------------------------------------------
# File ergonomics — happy path
# ---------------------------------------------------------------------------


class TestFileRunHappyPath:
    def test_file_content_becomes_the_query(self, tmp_path: Any, capsys: Any) -> None:
        content = "Assess the deterministic cognition pipeline state"
        file_path = tmp_path / "task.txt"
        file_path.write_text(content, encoding="utf-8")

        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_file_run(
                _file_args(str(file_path)), version_context=_version_context()
            )

        assert exit_code == 0
        envelope = _run_json(capsys)
        assert envelope["envelope_type"] == "delegation.response"
        # Response contract carries outputs (the query lineage is proven by
        # the facade-capture in the integration suite); identity echoes hold.
        assert envelope["payload"]["outputs"]["selected_persona_id"] == ACTOR
        assert envelope["payload"]["execution_id"] == EXECUTION_ID