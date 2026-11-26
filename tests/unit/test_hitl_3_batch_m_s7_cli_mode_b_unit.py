"""HITL-3 Batch M — M.4.4 S7 unit validation: Mode B CLI uplift.

Unit area of the S7 validation mandate. Proves the uplifted Mode B command
surfaces (R6/R7/R8; M.4.3 authorisation package §2; S7 clarification):

- Registration semantics: the ``cognition`` group carries the bridge-native
  grammar (run/inspect) and the fabricated surfaces (explain/replay,
  ``--cluster``) are gone, not preserved. Supersession (applied ECOS-D:6,
  2026-10-21, per ECOS-A WU-3E §4.8): ``handle_cognition_trace`` is no longer
  pinned absent — see the dated supersession note at
  ``test_cognition_integration_has_no_fabricated_handlers``.
- Supersession (applied ECOS-D:5, 2026-10-21, per AD-ECOS-D-5-CS-01): the
  handler-emission pins previously passed ``provider="mock"`` — under pre-:5
  semantics ``--provider`` was carried as an execution parameter only and the
  deterministic handler path was unaffected. ECOS-D:5 gives ``--provider``
  real handler-layer transport semantics with loud resolution gates
  (``--model`` required; provider must be registered in the runtime hub
  provider registry), so those pins now exercise the deterministic surface
  (``--provider`` unset) — see the dated note at ``_run_args``. The
  ``--provider`` loud-gate behaviour is pinned by
  ``tests/unit/test_ecosd5_provider_transport_real_wired.py``.
- Shared-core request construction (R8): ``run_cognition_delegation`` builds
  the D-3 contract with Chorais-side identity (D-8, counter = 1 for a fresh
  CLI execution), materialises via the authoritative NATOS constructor, and
  crosses the ONE bridge with the hub passed through (R5).
- Loud failure semantics (M-S9): missing identity, blank query and blank
  actor reference fail loudly through the contract family.
- File ergonomics: file content travels verbatim as the canonical query and
  the file command routes through the SAME shared core.
- Fabricated surfaces removed: no stale 8B.9 pipeline handlers, no stub
  ``cognition.engine`` import trap, no V2 delegation wrapping.
"""

from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import pytest
from cognition.delegation import ActorType, DelegationResponse
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.cli import cognition_commands as cognition_commands_module
from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_commands import handle_cognition_file_run
from chorais.cli.cognition_integration import (
    CLI_STAGE_ID,
    handle_cognition_command,
    handle_cognition_inspect,
    handle_cognition_run,
    run_cognition_delegation,
)
from chorais.cli.main import _build_parser
from chorais.cli.versioning import CLIVersionContext
from chorais.natos.execution_identity import compute_delegation_identity

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-s7-unit-1"
TRACE_ID = "trace-s7-unit-1"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3/S4 harness)
# ---------------------------------------------------------------------------


class _PersonaEntry:
    def __init__(self, adapter: Any) -> None:
        self.adapter = adapter


class _PersonasRegistryStub:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}

    def register(self, key: str, adapter: Any, identity_version: str | None = None) -> None:
        self._entries[key] = _PersonaEntry(adapter)

    def get(self, key: str) -> Any:
        return self._entries.get(key)


class _DelegationHub:
    """Duck-typed hub standing in for the RuntimeRegistryHub."""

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
        namespace="exec/exec-s7-unit-1",
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
    )


def _hub_with_actor() -> _DelegationHub:
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model(), identity_version="1.0")
    return hub


# ---------------------------------------------------------------------------
# Registration semantics (standard CLI setup)
# ---------------------------------------------------------------------------


class TestRegisteredCommandSurface:
    def test_run_grammar_parses(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["cognition", "run", QUERY])
        assert args.command == "cognition"
        assert args.cognition_command == "run"
        assert args.query == QUERY
        assert args.persona == "Analyst@1.0"
        assert args.provider == ""
        assert args.output_format == "json"

    def test_run_explicit_options_parse(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(
            ["cognition", "run", QUERY, "--persona", ACTOR, "--provider", "mock"]
        )
        assert args.persona == ACTOR
        assert args.provider == "mock"

    def test_inspect_grammar_parses(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["cognition", "inspect", "personas"])
        assert args.cognition_command == "inspect"
        assert args.artifact == "personas"

    # Batch O supersession (2026-10-09, O4 entry wiring + O1 route
    # materialisation; recorded in Batch O session-log.md §O.4): the
    # "--cluster is rejected" case below was recorded under the §16.25.2
    # cluster deferral (Batch M S7). The Batch O A1 cluster-authorisation
    # lift (.fugue/state/active-tranche.md L25–52) and O-R11 commencement
    # (Batch O DECOR.md governance-ruling registry; session-log.md §O.2)
    # supersede that deferral for CLUSTER actors: --cluster is offered and
    # parses (pinned by tests/test_hitl_3_batch_o_o4_cluster_entry_wiring.py
    # TestO4CLIParser). The fabricated explain/trace/replay surfaces remain
    # rejected. Arbiter actors remain deferred at the CLI entry (S7) — pinned
    # by the Batch O validation tests through run_cognition_delegation.
    @pytest.mark.parametrize("argv", [
        ["cognition", "explain", "q"],
        ["cognition", "trace", "q"],
        ["cognition", "replay", "exec-1"],
    ])
    def test_fabricated_surfaces_are_rejected(self, argv: list[str]) -> None:
        parser = _build_parser()
        with pytest.raises(SystemExit) as excinfo:
            parser.parse_args(argv)
        assert excinfo.value.code == 2

    def test_cluster_grammar_offered_per_batch_o_authority(self) -> None:
        # Superseded pin (Batch M S7 §16.25.2 → Batch O A1 lift + O-R11):
        # --cluster parses as first-class grammar; mutually exclusive with
        # --persona (SystemExit pin preserved in the Batch O CLI tests).
        parser = _build_parser()
        args = parser.parse_args(
            ["cognition", "run", "q", "--cluster", "synthesiser@1.0.0"]
        )
        assert args.cluster == "synthesiser@1.0.0"

    def test_cognition_subcommand_is_required(self) -> None:
        parser = _build_parser()
        with pytest.raises(SystemExit) as excinfo:
            parser.parse_args(["cognition"])
        assert excinfo.value.code == 2


# ---------------------------------------------------------------------------
# Shared core: request construction through the real bridge (R8)
# ---------------------------------------------------------------------------


class TestSharedCoreRequestConstruction:
    def test_request_contract_fields_and_identity(self) -> None:
        hub = _hub_with_actor()

        captured: dict[str, Any] = {}
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            captured["request"] = envelope
            captured["kwargs"] = kwargs
            return original(self_facade, envelope, **kwargs)

        with patch(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _capture,
        ):
            response, response_envelope = run_cognition_delegation(
                query=QUERY,
                actor_reference=ACTOR,
                provider="mock",
                execution_id=EXECUTION_ID,
                trace_id=TRACE_ID,
                runtime_hub=hub,
            )

        payload = captured["request"]["payload"]
        assert set(payload) == {
            "actor_reference",
            "actor_type",
            "context",
            "execution_id",
            "execution_parameters",
            "governance_metadata",
            "memory_references",
            "query",
            "runtime_metadata",
            "stage_id",
        }
        assert payload["actor_reference"] == ACTOR
        assert payload["actor_type"] == "persona"
        assert payload["stage_id"] == CLI_STAGE_ID
        assert payload["query"] == QUERY
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["governance_metadata"] == {}
        assert payload["memory_references"] == []
        assert payload["execution_parameters"] == {"requested_provider": "mock"}
        assert payload["context"] == {
            "execution_id": EXECUTION_ID,
            "trace_id": TRACE_ID,
        }
        runtime_metadata = payload["runtime_metadata"]
        assert runtime_metadata["provider"] == "mock"
        assert runtime_metadata["delegation_counter"] == 1
        assert runtime_metadata["delegation_identity"] == compute_delegation_identity(
            execution_id=EXECUTION_ID,
            stage_id=CLI_STAGE_ID,
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA.value,
            context_values={"execution_id": EXECUTION_ID, "trace_id": TRACE_ID},
            execution_parameters={"requested_provider": "mock"},
            delegation_counter=1,
        )

        # R5: the hub is passed through to the single resolution path.
        assert captured["kwargs"]["runtime_hub"] is hub

        # The response echoes the Chorais-assigned identity (D-8 §9.4).
        assert isinstance(response, DelegationResponse)
        assert response.execution_id == EXECUTION_ID
        assert response.actor_reference == ACTOR
        assert response.replay_metadata["delegation_counter"] == 1
        assert (
            response.replay_metadata["delegation_identity"]
            == runtime_metadata["delegation_identity"]
        )
        assert response_envelope["envelope_kind"] == "delegation"
        assert response_envelope["envelope_type"] == "delegation.response"

    def test_default_hub_is_built_when_none_given(self) -> None:
        hub = _hub_with_actor()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            response, _ = run_cognition_delegation(
                query=QUERY,
                actor_reference=ACTOR,
                execution_id=EXECUTION_ID,
            )
        assert isinstance(response, DelegationResponse)


class TestSharedCoreLoudFailures:
    def test_missing_execution_identity_fails_loudly(self) -> None:
        hub = _hub_with_actor()
        with pytest.raises(ValueError, match="non-empty execution identity"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference=ACTOR,
                execution_id="   ",
                runtime_hub=hub,
            )

    def test_blank_query_fails_loudly(self) -> None:
        hub = _hub_with_actor()
        with pytest.raises(ValueError, match="query"):
            run_cognition_delegation(
                query="   ",
                actor_reference=ACTOR,
                execution_id=EXECUTION_ID,
                runtime_hub=hub,
            )

    def test_blank_actor_reference_fails_loudly(self) -> None:
        hub = _hub_with_actor()
        with pytest.raises(ValueError, match="actor_reference"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference="  ",
                execution_id=EXECUTION_ID,
                runtime_hub=hub,
            )


# ---------------------------------------------------------------------------
# Handler behaviour + output emission
# ---------------------------------------------------------------------------


class TestHandlersAndEmission:
    def test_run_handler_emits_real_response_envelope(self, capsys: Any) -> None:
        hub = _hub_with_actor()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(), version_context=_version_context()
            )
        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_kind"] == "delegation"
        assert envelope["envelope_type"] == "delegation.response"
        assert envelope["payload"]["execution_id"] == EXECUTION_ID
        assert envelope["payload"]["actor_reference"] == ACTOR

    def test_run_handler_failure_is_canonical_error(self, capsys: Any) -> None:
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub",
            lambda: _DelegationHub(),
        ):
            exit_code = handle_cognition_run(_run_args())
        assert exit_code == 1
        error = json.loads(capsys.readouterr().out)
        assert "error_code" in error

    def test_text_emission_prints_key_value_lines(self, capsys: Any) -> None:
        hub = _hub_with_actor()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = handle_cognition_run(
                _run_args(output_format="text"),
                version_context=_version_context(),
            )
        assert exit_code == 0
        out = capsys.readouterr().out
        assert f"execution_id={EXECUTION_ID}\n" in out
        assert f"actor_reference={ACTOR}\n" in out
        assert out.startswith("execution_id=")
        assert "trace_hash=" in out

    def test_inspect_emits_real_hub_snapshot(self, capsys: Any) -> None:
        class _SnapHub:
            def get_persona_snapshot(self) -> dict[str, Any]:
                return {"snapshot_kind": "persona", "payload": {"entry_count": 1}}

        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: _SnapHub()
        ):
            exit_code = handle_cognition_inspect(_inspect_args("personas"))
        assert exit_code == 0
        snapshot = json.loads(capsys.readouterr().out)
        assert snapshot["snapshot_kind"] == "persona"
        assert snapshot["payload"]["entry_count"] == 1

    def test_inspect_failure_is_canonical_error(self, capsys: Any) -> None:
        class _BrokenHub:
            def get_persona_snapshot(self) -> dict[str, Any]:
                raise RuntimeError("registry unavailable")

        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: _BrokenHub()
        ):
            exit_code = handle_cognition_inspect(_inspect_args("personas"))
        assert exit_code == 1
        error = json.loads(capsys.readouterr().out)
        assert "error_code" in error

    def test_unknown_subcommand_is_loud(self, capsys: Any) -> None:
        import argparse as argparse_module

        args = argparse_module.Namespace(cognition_command="bogus")
        exit_code = handle_cognition_command(args)
        assert exit_code == 1
        error = json.loads(capsys.readouterr().out)
        assert "error_code" in error


def _run_args(output_format: str = "json") -> Any:
    import argparse as argparse_module

    # Supersession (applied ECOS-D:5, 2026-10-21, per AD-ECOS-D-5-CS-01):
    # provider was previously "mock" — under pre-:5 semantics --provider was
    # carried as an execution parameter only and the deterministic handler
    # path was unaffected. ECOS-D:5 gives --provider real handler-layer
    # transport semantics with loud resolution gates (--model required;
    # provider must be registered in the runtime hub provider registry), so
    # these emission pins now exercise the deterministic surface
    # (--provider unset). The --provider loud-gate behaviour is pinned by
    # tests/unit/test_ecosd5_provider_transport_real_wired.py.
    return argparse_module.Namespace(
        query=QUERY,
        persona=ACTOR,
        provider="",
        model="",
        output_format=output_format,
        envelope_version=1,
        namespace=None,
    )


def _inspect_args(artifact: str) -> Any:
    import argparse as argparse_module

    return argparse_module.Namespace(artifact=artifact)


# ---------------------------------------------------------------------------
# File ergonomics (cognition_commands.py, retained surface)
# ---------------------------------------------------------------------------


class TestFileErgonomics:
    def test_file_content_delegates_verbatim(self, tmp_path: Any, capsys: Any) -> None:
        content = "Analyse the incident timeline\nwith a second line"
        file_path = tmp_path / "query.txt"
        file_path.write_text(content, encoding="utf-8")

        captured: dict[str, Any] = {}

        def _core(**kwargs: Any) -> Any:
            captured.update(kwargs)
            hub = _hub_with_actor()
            return run_cognition_delegation(
                query=kwargs["query"],
                actor_reference=kwargs["actor_reference"],
                provider=kwargs.get("provider", ""),
                execution_id=kwargs["execution_id"],
                trace_id=kwargs.get("trace_id"),
                runtime_hub=hub,
            )

        with patch(
            "chorais.cli.cognition_commands.run_cognition_delegation", _core
        ):
            exit_code = handle_cognition_file_run(
                _file_args(str(file_path)), version_context=_version_context()
            )

        assert exit_code == 0
        assert captured["query"] == content  # M-S9: verbatim
        assert captured["actor_reference"] == ACTOR

    def test_missing_file_fails_loudly(self, capsys: Any) -> None:
        exit_code = handle_cognition_file_run(
            _file_args("/nonexistent/s7-missing.txt"),
            version_context=_version_context(),
        )
        assert exit_code == 1
        error = json.loads(capsys.readouterr().out)
        assert "error_code" in error

    def test_file_run_routes_through_shared_core(self) -> None:
        # R8 asserted by construction: the retained surface imports the ONE
        # shared core from the authoritative Mode B module.
        assert (
            cognition_commands_module.run_cognition_delegation
            is cognition_integration_module.run_cognition_delegation
        )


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


# ---------------------------------------------------------------------------
# Fabricated surfaces removed (S7 clarification)
# ---------------------------------------------------------------------------


class TestFabricatedSurfacesRemoved:
    def test_cognition_commands_has_no_stale_pipeline_surface(self) -> None:
        for name in (
            "execute_cognition_command",
            "setup_cognition_standalone_commands",
            "handle_cognition_explain",
            "handle_cognition_inspect",
            "handle_cognition_trace",
            "handle_cognition_replay",
            "get_cognition_registry",
        ):
            assert not hasattr(cognition_commands_module, name), name

    def test_cognition_integration_has_no_fabricated_handlers(self) -> None:
        # Dated supersession note (Batch-O precedent): handle_cognition_trace
        # superseded as a fabricated-surface pin on 2026-10-16 — the surface
        # was authorised and accepted by Batch P (P-R6 D3 + Additional
        # Constraint; accepted P-R7; installed reachability evidenced P4,
        # P-R9); the remaining three symbols remain pinned absent.
        # Amendment applied ECOS-D:6, 2026-10-21, per ECOS-A WU-3E §4.8.
        for name in (
            "handle_cognition_explain",
            "handle_cognition_replay",
            "_get_cognition_engine",
        ):
            assert not hasattr(cognition_integration_module, name), name

    def test_no_v2_delegation_wrapping(self) -> None:
        # R1: one delegation representation — the V2 display surface is gone
        # from both uplifted modules.
        assert not hasattr(cognition_commands_module, "get_natos_envelope_v2")
        assert not hasattr(cognition_integration_module, "get_natos_envelope_v2")
        assert not hasattr(cognition_integration_module, "CLIOutputWrapper")