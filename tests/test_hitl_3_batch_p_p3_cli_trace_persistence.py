"""HITL-3 Batch P — P3 CLI Persistence, Trace Retrieval & Observability tests.

Authority — P-R5 Batch P Work Session 2 Authority (verbatim, session-log.md
§9.1): "P3 is authorised to commence. Scope: CLI persistence, trace
retrieval, verbose/debug characterisation. Execution remains bounded by:
Batch P charter; DECOR-X.9.1; existing authority grants; standing
constraints; residual discipline. No authority is granted beyond P3 by this
ruling." Design rulings — P-R6 (verbatim, session-log.md §9.2): D3 — both the
retrieval flag and the per-run trace artefact are authorised (the flag is the
retrieval mechanism; the artefact is the evidence object; together they close
the trace-hash ↔ trace-content gap). D4 — default deterministic artefact
location plus optional user-specified path; operational traces are NOT placed
under tests/results/ (governance artefacts); runtime evidence ≠ test
evidence. D5 — P3 evidences retrieval through the in-repo CLI surface;
installed reachability remains P4's responsibility. D6 — verbose/debug
characterisation is resolved evidentially first (1. determine if verbose
exists; 2. determine if debug exists; 3. characterise behaviour; 4. record
findings); the recorded A3.3 bound is exercised only if genuine evidence
cannot be obtained. Additional Constraint — trace retrieval shall be driven
by trace-hash identity, preserving the trace-hash ↔ trace-content chain;
retrieval must be trace-hash-driven.

Anchor: DECOR-X.9.1. Scope: charter §6.3; CHARTER_EVALUATION.md §8 row P3
(exit evidence: bare published-CLI run yields retrievable per-run evidence;
verbose/debug characterisation record or explicit bound) and §9 PC3.

What changed (surface-change evidence):
- chorais/cli/cognition_integration.py: the shared core gains the optional
  ``trace_collector`` (the engine's finalised deterministic trace exported
  through the engine's own public finalize API — trace flow remains
  authoritative and centralised, P-R4 D1); CLI-side per-run artefact
  persistence (default deterministic location ``outputs/traces/`` +
  ``--trace-out`` operator override); the trace-hash-driven
  ``cognition trace`` retrieval command with re-verification of both chains
  from the stored content before anything is emitted.
- chorais/cli/cognition_commands.py: the shared file-ergonomics handler
  persists the same per-run artefact.

Deterministic only (no live backend in P3): the provider-backed persistence
loop is proven at the runtime level with a fixture transport (the evaluation
ordering rationale — evidence persistence is proven against provider-backed
runs, not deterministic-only). CLI command handlers construct no transports
(P-R4 D2). No xm8 manifest activity (P-R5: no re-freeze during P3/P4).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import pytest

from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    TRACE_ARTEFACT_KIND,
    _engine_stream_hash,
    handle_cognition_run,
    handle_cognition_trace,
    persist_run_trace_artefact,
    run_cognition_delegation,
)
from chorais.cli.main import _build_parser
from chorais.runtime.chorus_executor import ChorusExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
CLUSTER_REF = "path:tests/fixtures/hitl_3/batch_p/p2-provider-cluster-manifest.json"
CLUSTER_OUTPUT_KEYS = {
    "cluster_prompt",
    "selected_persona_id",
    "selected_output",
    "ranked_persona_ids",
}
GOVERNANCE_OUTCOMES = {
    "profile_id": "default",
    "policy_version": "1.0.0",
    "evaluated": True,
}


# ---------------------------------------------------------------------------
# Harness — mirrors the P2/O1 patterns; the published CLI grammar is used
# through the real parser (D5: the in-repo CLI surface)
# ---------------------------------------------------------------------------


def _parse(argv: list[str]) -> argparse.Namespace:
    return _build_parser().parse_args(argv)


def _version_context(execution_id: str) -> SimpleNamespace:
    return SimpleNamespace(execution_id=execution_id, trace_id=None)


def _trace_args(trace_hash: str, store: Path) -> argparse.Namespace:
    return _parse(
        ["cognition", "trace", "--trace-hash", trace_hash, "--trace-root", str(store)]
    )


def _stub_transport(calls: list[Mapping[str, Any]]) -> Any:
    """Host-owned fixture transport: member-distinct provider outputs (P2 pattern)."""

    def transport(artefact: Mapping[str, Any]) -> dict[str, Any]:
        calls.append(dict(artefact))
        persona_id = artefact["signal"]["metadata"]["persona_id"]
        return {
            "provider_name": "fixture",
            "model_name": "fixture-model",
            "output_text": f"PROVIDER_EXECUTED:{persona_id}",
            "metadata": {"fixture": True},
        }

    return transport


class _EmptyRegistry:
    def get(self, key: str) -> Any:
        return None


class _EmptyHub:
    """Minimal hub (M-S7 _DelegationHub shape): empty registries; actor
    resolution falls back to the stdlib resolver path."""

    def __init__(self) -> None:
        self.personas = _EmptyRegistry()

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


@pytest.fixture(autouse=True)
def _p3_default_trace_store(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Redirect the D4 default artefact store to tmp (hermetic runtime evidence)."""
    import chorais.cli.cognition_integration as cognition_integration

    store = tmp_path / "outputs" / "traces"
    monkeypatch.setattr(cognition_integration, "DEFAULT_TRACE_DIR", store)
    return store


def _artefact_from_stdout(capsys: pytest.CaptureFixture[str]) -> dict[str, Any]:
    return json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------------------
# The bare published-CLI run persists retrievable per-run evidence (PC3)
# ---------------------------------------------------------------------------


class TestP3CliTracePersistence:
    def test_bare_cli_cluster_run_persists_default_trace_artefact(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        # Bare run: no additional arguments beyond the delegation itself
        # (D4 default behaviour). The artefact (D3 evidence object) lands at
        # the deterministic default location and both chains verify.
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        exit_code = handle_cognition_run(args, version_context=_version_context("exec-p3-cli-1"))
        assert exit_code == 0
        envelope = _artefact_from_stdout(capsys)
        assert envelope["envelope_type"] == "delegation.response"

        artefact_path = tmp_path / "outputs" / "traces" / "exec-p3-cli-1.json"
        assert artefact_path.is_file()
        artefact = json.loads(artefact_path.read_text(encoding="utf-8"))
        assert artefact["artefact_kind"] == TRACE_ARTEFACT_KIND
        assert artefact["execution_id"] == "exec-p3-cli-1"
        assert artefact["actor_type"] == "cluster"

        payload = artefact["response_envelope"]["payload"]
        engine_hash = artefact["trace_hashes"]["engine_trace_hash"]
        assert engine_hash and engine_hash == payload["traces"][0]
        assert (
            artefact["trace_hashes"]["envelope_trace_hash"]
            == artefact["response_envelope"]["trace_hash"]
        )
        assert artefact["chain"]["envelope_chain"]["present"] is True
        assert artefact["chain"]["envelope_chain"]["verified"] is True
        assert artefact["chain"]["engine_chain"]["present"] is True
        assert artefact["chain"]["engine_chain"]["verified"] is True

        events = artefact["engine_trace"]["events"]
        assert events, "deterministic cluster run must record engine trace events"
        assert _engine_stream_hash(events) == engine_hash
        stages = {event["stage"] for event in events}
        assert {
            "evaluate_cluster_admissibility",
            "aggregate_consensus",
            "evaluate_governance",
        } <= stages
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert payload["governance_outcomes"] == GOVERNANCE_OUTCOMES

    def test_trace_out_override_writes_user_specified_path(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        # D4 override behaviour: operator control of the artefact path; the
        # default store stays untouched.
        override = tmp_path / "operator" / "evidence" / "run.json"
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--cluster",
                CLUSTER_REF,
                "--trace-out",
                str(override),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-p3-cli-override-1")
        )
        assert exit_code == 0
        capsys.readouterr()
        assert override.is_file()
        artefact = json.loads(override.read_text(encoding="utf-8"))
        assert artefact["execution_id"] == "exec-p3-cli-override-1"
        default_store = tmp_path / "outputs" / "traces"
        assert not default_store.exists() or not any(default_store.iterdir())

    def test_artefact_response_envelope_is_verbatim_bridge_output(self, tmp_path: Path) -> None:
        # R1: one delegation representation — the artefact records the REAL
        # response envelope as received across the boundary, no re-wrapping.
        collector: dict[str, Any] = {}
        response, response_envelope = run_cognition_delegation(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            execution_id="exec-p3-verbatim-1",
            repo_root=REPO_ROOT,
            trace_collector=collector,
        )
        destination = persist_run_trace_artefact(
            response_envelope,
            execution_id="exec-p3-verbatim-1",
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            engine_trace=collector,
            out_path=tmp_path / "verbatim.json",
        )
        artefact = json.loads(destination.read_text(encoding="utf-8"))
        assert artefact["response_envelope"] == dict(response_envelope)
        assert response.execution_id == "exec-p3-verbatim-1"

    def test_retrieval_by_engine_trace_hash_emits_verified_content(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-retrieve-1")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        artefact = json.loads(
            (store / "exec-p3-retrieve-1.json").read_text(encoding="utf-8")
        )
        engine_hash = artefact["trace_hashes"]["engine_trace_hash"]

        exit_code = handle_cognition_trace(_trace_args(engine_hash, store))
        assert exit_code == 0
        retrieved = _artefact_from_stdout(capsys)
        assert retrieved["artefact_kind"] == TRACE_ARTEFACT_KIND
        assert retrieved["retrieval"]["verified_at_retrieval"] is True
        assert retrieved["retrieval"]["source_path"].endswith(
            "exec-p3-retrieve-1.json"
        )
        assert retrieved["chain"]["engine_chain"]["verified"] is True
        assert (
            retrieved["engine_trace"]["canonical_hash"]
            == retrieved["trace_hashes"]["engine_trace_hash"]
        )
        assert retrieved["engine_trace"]["events"]

    def test_retrieval_by_envelope_trace_hash_emits_verified_content(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-retrieve-2")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        artefact = json.loads(
            (store / "exec-p3-retrieve-2.json").read_text(encoding="utf-8")
        )
        envelope_hash = artefact["trace_hashes"]["envelope_trace_hash"]

        exit_code = handle_cognition_trace(_trace_args(envelope_hash, store))
        assert exit_code == 0
        retrieved = _artefact_from_stdout(capsys)
        assert retrieved["trace_hashes"]["envelope_trace_hash"] == envelope_hash
        assert retrieved["retrieval"]["verified_at_retrieval"] is True

    def test_retrieval_text_emission_reports_chain_and_events(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-text-1")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        artefact = json.loads(
            (store / "exec-p3-text-1.json").read_text(encoding="utf-8")
        )
        engine_hash = artefact["trace_hashes"]["engine_trace_hash"]
        event_count = len(artefact["engine_trace"]["events"])

        text_args = _parse(
            [
                "--output-format",
                "text",
                "cognition",
                "trace",
                "--trace-hash",
                engine_hash,
                "--trace-root",
                str(store),
            ]
        )
        assert handle_cognition_trace(text_args) == 0
        out = capsys.readouterr().out
        assert "chain_envelope=VERIFIED" in out
        assert "chain_engine=VERIFIED" in out
        assert f"engine_events={event_count}" in out
        assert "event[0000] stage=" in out
        assert "stage=evaluate_governance" in out

    def test_retrieval_unknown_hash_fails_loudly(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        store = tmp_path / "outputs" / "traces"
        store.mkdir(parents=True)
        exit_code = handle_cognition_trace(
            _trace_args("f" * 64, store)
        )
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "no persisted trace artefact matches" in out

    def test_retrieval_ambiguous_hash_fails_loudly(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-ambig-1")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        original = store / "exec-p3-ambig-1.json"
        duplicate = store / "exec-p3-ambig-1-copy.json"
        duplicate.write_text(original.read_text(encoding="utf-8"), encoding="utf-8")
        artefact = json.loads(original.read_text(encoding="utf-8"))
        engine_hash = artefact["trace_hashes"]["engine_trace_hash"]

        exit_code = handle_cognition_trace(_trace_args(engine_hash, store))
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "matches multiple persisted artefacts" in out

    def test_retrieval_refuses_tampered_engine_trace_content(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-tamper-1")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        path = store / "exec-p3-tamper-1.json"
        artefact = json.loads(path.read_text(encoding="utf-8"))
        engine_hash = artefact["trace_hashes"]["engine_trace_hash"]
        # Tamper with the stored trace CONTENT: the chain must not hold.
        artefact["engine_trace"]["events"][0]["determinism_hash"] = "0" * 64
        path.write_text(json.dumps(artefact), encoding="utf-8")

        exit_code = handle_cognition_trace(_trace_args(engine_hash, store))
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "does not verify" in out

    def test_retrieval_refuses_tampered_envelope_content(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(["cognition", "run", QUERY, "--cluster", CLUSTER_REF])
        assert handle_cognition_run(
            args, version_context=_version_context("exec-p3-tamper-2")
        ) == 0
        capsys.readouterr()
        store = tmp_path / "outputs" / "traces"
        path = store / "exec-p3-tamper-2.json"
        artefact = json.loads(path.read_text(encoding="utf-8"))
        envelope_hash = artefact["trace_hashes"]["envelope_trace_hash"]
        # Tamper with the stored response content: the envelope chain must
        # not hold.
        artefact["response_envelope"]["payload"]["outputs"]["selected_persona_id"] = (
            "tampered@9.9.9"
        )
        path.write_text(json.dumps(artefact), encoding="utf-8")

        exit_code = handle_cognition_trace(_trace_args(envelope_hash, store))
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "does not verify" in out

    def test_persona_run_artefact_records_honest_absent_engine_chain(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Persona route: the response carries no engine trace reference — the
        # artefact records the chain as honestly ABSENT (never fabricated).
        import chorais.cli.cognition_integration as cognition_integration

        monkeypatch.setattr(
            cognition_integration, "build_runtime_hub", lambda: _EmptyHub()
        )
        args = _parse(["cognition", "run", QUERY, "--persona", DEFAULT_PERSONA_REFERENCE])
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-p3-persona-1")
        )
        assert exit_code == 0
        envelope = _artefact_from_stdout(capsys)
        assert envelope["envelope_type"] == "delegation.response"

        store = tmp_path / "outputs" / "traces"
        artefact = json.loads(
            (store / "exec-p3-persona-1.json").read_text(encoding="utf-8")
        )
        assert artefact["actor_type"] == "persona"
        assert artefact["trace_hashes"]["engine_trace_hash"] == ""
        assert artefact["chain"]["engine_chain"]["present"] is False
        assert artefact["chain"]["engine_chain"]["verified"] is None
        assert artefact["chain"]["envelope_chain"]["verified"] is True

        # Retrieval still works — driven by the envelope trace hash.
        exit_code = handle_cognition_trace(
            _trace_args(artefact["trace_hashes"]["envelope_trace_hash"], store)
        )
        assert exit_code == 0
        retrieved = _artefact_from_stdout(capsys)
        assert retrieved["actor_type"] == "persona"

    def test_file_run_handler_persists_artefact(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        from chorais.cli.cognition_commands import (
            handle_cognition_file_run,
            setup_cognition_commands,
        )

        query_file = tmp_path / "query.txt"
        query_file.write_text(QUERY, encoding="utf-8")
        # The retained UNWIRED alternate registration (R6): its parser has no
        # --trace-out, so the D4 default store applies — the shared handler
        # persists the same per-run artefact through the default location.
        alternate = argparse.ArgumentParser(prog="chorais-alt")
        alternate_subparsers = alternate.add_subparsers(dest="command")
        setup_cognition_commands(alternate_subparsers)
        file_args = alternate.parse_args(["cognition", "run", str(query_file)])
        exit_code = handle_cognition_file_run(
            file_args, version_context=_version_context("exec-p3-file-1")
        )
        assert exit_code == 0
        envelope = _artefact_from_stdout(capsys)
        assert envelope["envelope_type"] == "delegation.response"
        store = tmp_path / "outputs" / "traces"
        artefact = json.loads(
            (store / "exec-p3-file-1.json").read_text(encoding="utf-8")
        )
        assert artefact["actor_type"] == "persona"
        assert artefact["chain"]["envelope_chain"]["verified"] is True

    def test_persistence_rejects_unsafe_execution_id(self, tmp_path: Path) -> None:
        with pytest.raises(ValueError, match="path-safe"):
            persist_run_trace_artefact(
                {"trace_hash": "x", "payload": {}},
                execution_id="../evil",
                actor_reference=CLUSTER_REF,
                actor_type="cluster",
                engine_trace=None,
                out_path=tmp_path / "never.json",
            )


# ---------------------------------------------------------------------------
# Provider-backed persistence proven at the runtime level (no live backend;
# evaluation ordering rationale — not deterministic-only)
# ---------------------------------------------------------------------------


class TestP3ProviderBackedPersistenceRuntimeLevel:
    def test_provider_backed_run_collects_engine_trace_core_level(
        self,
    ) -> None:
        calls: list[Mapping[str, Any]] = []
        collector: dict[str, Any] = {}
        response, response_envelope = run_cognition_delegation(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            provider="fixture",
            provider_transport=_stub_transport(calls),
            execution_id="exec-p3-provider-1",
            repo_root=REPO_ROOT,
            trace_collector=collector,
        )
        assert response_envelope["envelope_type"] == "delegation.response"
        assert len(calls) == 2, "provider fan-out reached the host transport"
        payload = response_envelope["payload"]
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert collector["canonical_hash"] == payload["traces"][0]
        assert _engine_stream_hash(collector["events"]) == payload["traces"][0]
        stages = {event["stage"] for event in collector["events"]}
        assert "execute_personas" in stages
        assert "aggregate_consensus" in stages
        assert "evaluate_governance" in stages

    def test_provider_backed_artefact_persists_and_retrieves_by_engine_hash(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        calls: list[Mapping[str, Any]] = []
        collector: dict[str, Any] = {}
        _, response_envelope = run_cognition_delegation(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            provider="fixture",
            provider_transport=_stub_transport(calls),
            execution_id="exec-p3-provider-2",
            repo_root=REPO_ROOT,
            trace_collector=collector,
        )
        store = tmp_path / "provider-store"
        destination = persist_run_trace_artefact(
            response_envelope,
            execution_id="exec-p3-provider-2",
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            engine_trace=collector,
            out_path=store / "provider-run.json",
        )
        assert destination.is_file()
        engine_hash = collector["canonical_hash"]

        exit_code = handle_cognition_trace(_trace_args(engine_hash, store))
        assert exit_code == 0
        retrieved = _artefact_from_stdout(capsys)
        assert retrieved["trace_hashes"]["engine_trace_hash"] == engine_hash
        assert retrieved["chain"]["engine_chain"]["verified"] is True
        assert retrieved["retrieval"]["verified_at_retrieval"] is True


# ---------------------------------------------------------------------------
# Non-interference: the runtime surface and the shared core are unchanged
# ---------------------------------------------------------------------------


class TestP3NonInterference:
    def test_chorus_executor_surface_writes_no_artefact(
        self, tmp_path: Path
    ) -> None:
        # The ChorusExecutor path calls the shared core WITHOUT a collector —
        # absence preserves the path exactly (P-R4 D2 posture; P3 persistence
        # is a CLI-handler act only).
        response, response_envelope = ChorusExecutor().execute(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            execution_id="exec-p3-chorus-1",
            repo_root=REPO_ROOT,
        )
        assert response_envelope["envelope_type"] == "delegation.response"
        assert response.execution_id == "exec-p3-chorus-1"
        store = tmp_path / "outputs" / "traces"
        assert not store.exists() or not any(store.iterdir())

    def test_core_response_identical_with_and_without_collector(self) -> None:
        base = run_cognition_delegation(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            execution_id="exec-p3-parity-1",
            repo_root=REPO_ROOT,
        )
        collector: dict[str, Any] = {}
        with_collector = run_cognition_delegation(
            query=QUERY,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            execution_id="exec-p3-parity-1",
            repo_root=REPO_ROOT,
            trace_collector=collector,
        )
        # The collector is a read-only out-parameter: the response payload,
        # envelope trace hash and envelope id are identical either way
        # (created_at is wall-clock and outside the payload chain).
        assert dict(with_collector[1]["payload"]) == dict(base[1]["payload"])
        assert with_collector[1]["trace_hash"] == base[1]["trace_hash"]
        assert with_collector[1]["id"] == base[1]["id"]
        assert collector["canonical_hash"] == with_collector[1]["payload"]["traces"][0]


# ---------------------------------------------------------------------------
# D6 verbose/debug characterisation (evidential resolution — steps 1–2 pinned)
# ---------------------------------------------------------------------------


def _cognition_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="chorais")
    subparsers = parser.add_subparsers(dest="command")
    from chorais.cli.cognition_integration import register_cognition_subcommand

    return register_cognition_subcommand(subparsers)


def _subparsers_action(parser: argparse.ArgumentParser) -> argparse._SubParsersAction:
    return next(
        action
        for action in parser._actions
        if isinstance(action, argparse._SubParsersAction)
    )


def _option_strings(parser: argparse.ArgumentParser) -> set[str]:
    options: set[str] = set()
    for action in parser._actions:
        options.update(action.option_strings)
    return options


class TestP3VerboseDebugCharacterisation:
    def test_no_verbose_or_debug_surface_on_the_cognition_bridge(self) -> None:
        # D6 steps 1–2, pinned empirically on the WIRED registration: neither
        # verbose nor debug exists on any cognition subcommand; the P3
        # retrieval surfaces are --trace-out / --trace-hash / --trace-root.
        cognition = _cognition_parser()
        subcommands = _subparsers_action(cognition).choices
        assert set(subcommands) == {"run", "inspect", "trace"}
        for sub_parser in subcommands.values():
            options = _option_strings(sub_parser)
            assert not any(
                option.startswith("--verbose") or option.startswith("--debug")
                for option in options
            ), f"unexpected verbose/debug surface on {set(subcommands)}"
        assert "--trace-out" in _option_strings(subcommands["run"])
        assert {"--trace-hash", "--trace-root"} <= _option_strings(subcommands["trace"])

    def test_existing_verbose_debug_surfaces_are_distinct_from_cognition(self) -> None:
        # D6 step 3 (characterise behaviour): the surfaces that DO exist are
        # distinct from the cognition bridge — the global --output-format is
        # a representation selector; `chorais debug` is Runtime Debugger v1
        # over Chord assemblies; `chorais validate --verbose` is chord
        # validation verbosity. None affects a cognition cluster run.
        parser = _build_parser()
        assert "--output-format" in _option_strings(parser)
        top_subcommands = _subparsers_action(parser).choices
        assert "debug" in top_subcommands
        assert "validate" in top_subcommands
        validate_options = _option_strings(top_subcommands["validate"])
        assert "--verbose" in validate_options
        debug_options = _option_strings(top_subcommands["debug"])
        assert "--trace-hash" not in debug_options
        assert not any(option.startswith("--persona") for option in debug_options)