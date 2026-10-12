"""HITL-3 Batch O — O4 Cluster Entry Wiring tests.

Authority (verbatim records, Batch O session-log.md §O.2): O-R11 commences
Batch O execution with O4 — Cluster Entry Wiring first; the A1
cluster-authorisation lift authorises cluster actors for Batch O (entry
acceptance, validation, execution, governance validation, multi-persona
execution testing, capability assessment). Together these supersede the
S7 §16.25.2 deferral for CLUSTER actors only; ARBITER actors remain
deferred at the entry (S7). O-R10 (CR-11) orders consensus activation
before arbitration and is the recorded context for why no arbiter
activation appears in this work unit.

Recorded blockers driving this work unit (path + locator):
- Batch N SUCCESSOR_INPUTS §4.3 item 14 — cluster actor entry blocked by
  the persona isinstance gate at the delegation bridge.
- Batch N capability assessment §7 blockers 3–4 — the hardcoded CLI persona
  actor type and the persona-only delegated execution route.

Posture (O4 scope only — session-log.md §O.2 boundaries): cluster actors
are ACCEPTED at the delegation entry through the single resolver path (R5)
and LOUDLY refused at the execution route, which is materialised by work
stream O1. The M.5.2 provider-request assembly path remains persona-only
(pinned by Batch M, test_hitl_3_batch_m_m5s2_request_assembly.py
L405–413). The ChorusExecutor surface fence remains intact (O-R9
authorises its removal only when required by Batch O implementation —
O1's act).

O1 supersession (2026-10-09, session-log.md §O.4): the execution-route
refusal recorded above is now materialised — cluster actors execute
through the materialised cluster route. The two tests below that asserted
the route refusal were updated honestly to assert the materialised
behaviour (the route is reached; the stdlib membership gap fails loudly).
The entry-acceptance, M.5.2-isolation, CLI-grammar, identity-carriage and
arbiter-deferral pins are unchanged.

Deterministic only: stdlib-scope resolution from the checked-out standard
library; no network, no live provider, no fixture writes.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.runtime import CognitionEngineRuntime

from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    handle_cognition_run,
    register_cognition_subcommand,
    run_cognition_delegation,
)
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-o4-entry-1"
STAGE_ID = "cognition.cli"
CLUSTER_REF = "synthesiser@1.0.0"
UNKNOWN_CLUSTER_REF = "ghost@9.9.9"


# ---------------------------------------------------------------------------
# Envelope harness — mirrors the CLI delegation core (run_cognition_delegation)
# ---------------------------------------------------------------------------


def _identity(
    actor_reference: str,
    actor_type: ActorType,
    *,
    execution_id: str = EXECUTION_ID,
) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type.value,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": ""},
        delegation_counter=1,
    )


def _request(
    actor_reference: str = CLUSTER_REF,
    actor_type: ActorType = ActorType.CLUSTER,
    *,
    execution_id: str = EXECUTION_ID,
) -> DelegationRequest:
    return DelegationRequest(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type,
        query=QUERY,
        context={"execution_id": execution_id, "trace_id": None},
        runtime_metadata={
            "provider": "",
            "delegation_counter": 1,
            "delegation_identity": _identity(
                actor_reference, actor_type, execution_id=execution_id
            ),
        },
        governance_metadata={},
        memory_references=(),
        execution_parameters={"requested_provider": ""},
    )


def _envelope(request: DelegationRequest | None = None, **kwargs: Any) -> dict[str, Any]:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2)."""
    request = request if request is not None else _request(**kwargs)
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


def _cognition_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="chorais")
    subparsers = parser.add_subparsers(dest="command")
    return register_cognition_subcommand(subparsers)


# ---------------------------------------------------------------------------
# Bridge entry (CognitionEngineRuntime.execute_delegation)
# ---------------------------------------------------------------------------


class TestO4BridgeEntry:
    """Cluster actors cross the ingress gate and stop loudly at the O1 route."""

    def test_cluster_actor_accepted_at_entry_route_reached_membership_loud(self) -> None:
        # O1 supersession: the route is materialised; synthesiser@1.0.0
        # reaches it and fails loudly on its empty stdlib membership.
        envelope = _envelope(actor_reference=CLUSTER_REF, actor_type=ActorType.CLUSTER)
        with pytest.raises(ValueError, match="declares no member personas"):
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_unknown_cluster_reference_fails_loud(self) -> None:
        envelope = _envelope(
            actor_reference=UNKNOWN_CLUSTER_REF, actor_type=ActorType.CLUSTER
        )
        with pytest.raises(ValueError, match="cluster reference not found in stdlib scope"):
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_arbiter_actor_refused_at_entry_gate(self) -> None:
        # kind='arbiter' resolves through the resolver's cluster-candidate
        # branch, but the entry gate still refuses: arbiter actors remain
        # deferred (S7) — only cluster actors were lifted for Batch O.
        envelope = _envelope(actor_reference=CLUSTER_REF, actor_type=ActorType.ARBITER)
        with pytest.raises(ValueError, match="did not resolve to a PersonaModel"):
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)


# ---------------------------------------------------------------------------
# M.5.2 provider-request assembly isolation (Batch M pin preserved)
# ---------------------------------------------------------------------------


class TestO4M52AssemblyIsolation:
    """The M.5.2 assembly path stays persona-only (accept_cluster defaults False)."""

    def test_provider_request_assembly_stays_persona_only(self) -> None:
        # Mirror of the Batch M pinning test (L405–413): a cluster actor
        # resolves, but provider-ready persona request assembly requires a
        # PersonaModel — the pinned persona-gate message is unchanged.
        envelope = _envelope(actor_reference="mediator@1.0.0", actor_type=ActorType.CLUSTER)
        with pytest.raises(ValueError, match="did not resolve to a PersonaModel"):
            CognitionEngineRuntime().assemble_provider_request(envelope, repo_root=REPO_ROOT)


# ---------------------------------------------------------------------------
# CLI grammar (register_cognition_subcommand)
# ---------------------------------------------------------------------------


class TestO4CLIParser:
    def test_cluster_flag_offered_and_default_none(self) -> None:
        cognition_parser = _cognition_parser()
        args = cognition_parser.parse_args(["run", QUERY])
        assert args.cluster is None
        assert args.persona == DEFAULT_PERSONA_REFERENCE

    def test_cluster_flag_parses_reference(self) -> None:
        cognition_parser = _cognition_parser()
        args = cognition_parser.parse_args(["run", QUERY, "--cluster", CLUSTER_REF])
        assert args.cluster == CLUSTER_REF

    def test_persona_and_cluster_mutually_exclusive(self) -> None:
        cognition_parser = _cognition_parser()
        with pytest.raises(SystemExit):
            cognition_parser.parse_args(
                ["run", QUERY, "--persona", "analyst@1.0.0", "--cluster", CLUSTER_REF]
            )


# ---------------------------------------------------------------------------
# CLI core identity carriage (run_cognition_delegation → bridge)
# ---------------------------------------------------------------------------


class TestO4CLICoreIdentityCarriage:
    def test_cluster_identity_carried_to_bridge(self, monkeypatch: pytest.MonkeyPatch) -> None:
        captured: dict[str, Any] = {}

        def _capture(self: Any, envelope: Any, **kwargs: Any) -> dict[str, Any]:
            captured["envelope"] = envelope
            captured["kwargs"] = kwargs
            raise ValueError("captured — stop before the route")

        monkeypatch.setattr(CognitionEngineRuntime, "execute_delegation", _capture)

        with pytest.raises(ValueError, match="captured"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference=CLUSTER_REF,
                actor_type="cluster",
                execution_id=EXECUTION_ID,
                runtime_hub=object(),
                repo_root=REPO_ROOT,
            )

        payload = captured["envelope"]["payload"]
        assert payload["actor_type"] == "cluster"
        assert payload["actor_reference"] == CLUSTER_REF
        assert payload["runtime_metadata"]["delegation_counter"] == 1
        assert payload["runtime_metadata"]["delegation_identity"] == _identity(
            CLUSTER_REF, ActorType.CLUSTER
        )


# ---------------------------------------------------------------------------
# CLI end-to-end (unpatched core, real resolver, real hub)
# ---------------------------------------------------------------------------


class TestO4CLIEndToEnd:
    def test_cluster_delegation_e2e_route_reached_membership_loud(self) -> None:
        # O1 supersession: the route is materialised; the e2e now stops
        # loudly at the stdlib membership gap (synthesiser declares none).
        with pytest.raises(ValueError, match="declares no member personas"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference=CLUSTER_REF,
                actor_type="cluster",
                execution_id=EXECUTION_ID,
                repo_root=REPO_ROOT,
            )


# ---------------------------------------------------------------------------
# CLI entry validation (arbiter actors remain deferred)
# ---------------------------------------------------------------------------


class TestO4CLIValidation:
    def test_arbiter_actor_type_refused_at_cli_entry(self) -> None:
        with pytest.raises(ValueError, match="actor_type must be 'persona' or 'cluster'"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference="analyst@1.0.0",
                actor_type="arbiter",
                execution_id=EXECUTION_ID,
                repo_root=REPO_ROOT,
            )


# ---------------------------------------------------------------------------
# Command handler (handle_cognition_run)
# ---------------------------------------------------------------------------


class TestO4Handler:
    def test_handle_cognition_run_cluster_returns_loud_failure(self) -> None:
        args = SimpleNamespace(
            query=QUERY,
            persona=DEFAULT_PERSONA_REFERENCE,
            cluster=CLUSTER_REF,
            provider="",
            output_format="json",
        )
        version_context = SimpleNamespace(execution_id=EXECUTION_ID, trace_id=None)
        exit_code = handle_cognition_run(args, version_context=version_context)
        assert exit_code == 1