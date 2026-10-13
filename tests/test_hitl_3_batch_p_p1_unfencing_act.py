"""HITL-3 Batch P — P1 C1 Unfencing Act & Surface Evidence tests.

Authority (verbatim, session-log.md §7.1) — P-R1 Batch P Commencement
Authority: "Commencement of P1 is authorised. P1 is designated the first
active work unit of Batch P. P1 Scope: C1 unfencing act and surface-change
evidence. Execution of P1 shall operate under: P-S1; Batch P charter;
DECOR-X.9.1; standing constraints and exclusions. No authority is granted
beyond P1 by this ruling." Unfencing authority (the act's own recorded
confirmation at execution): P-S1/A3.1 — "Successor-bounded unfencing
authority for the Batch P C1 act is confirmed, expiring with Batch P."
(A1 + A3.1, session-log.md §5; DECOR.md P-S1; charter §6.1;
CHARTER_EVALUATION.md §8 P1 row.)

Scope (P1 only): the ChorusExecutor surface fence
(chorais/runtime/chorus_executor.py; UnsupportedRuntimeSurfaceError code
"runtime.surface.unsupported") is removed and the resulting surface change is
evidenced — the surface now performs real (deterministic, governed) cluster
fan-out by routing through the ONE shared delegation bridge (R8,
run_cognition_delegation): D-8 identity computation → NATOS request
materialisation (D-2) → CognitionEngineRuntime.execute_delegation (the
materialised Batch O O1 cluster route: member resolution through the single
resolver path, the authoritative orchestrator pipeline — fan-out, epistemic
scoring, cluster weights, consensus aggregation, cluster execution,
governance evaluation) → loud response dematerialisation. No provider wiring
(P-S2/P2 territory: no transport is constructed on this surface, and
provider-backed cluster delegated execution remains loudly refused at the
route); no carriage/CLI changes; no cognition/ changes; no retained-fence
changes.

Surface-change evidence (before/after):
- BEFORE (Batch-O entry posture T4; every Batch O record not_touched):
  ChorusExecutor().execute() raised UnsupportedRuntimeSurfaceError
  ("runtime.surface.unsupported") on every call — pinned by
  tests/unit/test_runtime_surface_fencing_xm4.py
  (test_chorus_executor_execute_is_structurally_fenced) and
  tests/mvp/test_xm7_full_system_validation.py
  (test_fenced_runtime_surfaces_raise_structured_errors, chorus branch).
- AFTER (this act): execute() returns a real governed cluster response; the
  chorus branches were removed from those two pinning files (their OTHER
  fences remain pinned there); this file pins the new surface.

Retained fences (still pinned here and in xm4/xm7): the factory async and
distributed mode fences and the distributed-scena discovery fence are NOT
touched by the C1 act.

Posture: O-R10 (CR-11) consensus precedes arbitration — the route's
adjudication_outcomes remain empty; governance evaluation is the default
profile; D-8 identity echo is verbatim (the surface rides the shared core's
identity scheme — stage "cognition.cli", counter 1 — and re-derives
nothing). The xm8 lockdown-manifest residual stays OPEN/TRACKED/OWNED/VISIBLE
(P-S3): this act's surface change is evidenced here and in session-log.md
§7.2, never silently reconciled.

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository (tests run from the repository root); no network, no live
provider, no fixture writes at test time.
"""

from __future__ import annotations

import inspect
from pathlib import Path
from typing import Any, Mapping

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.runtime import CognitionEngineRuntime

from chorais.cli.cognition_integration import CLI_STAGE_ID
from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.execution.factory import ExecutionEngineFactory
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.chorus_executor import ChorusExecutor
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-p1-unfence-1"
CLUSTER_REF = "path:tests/fixtures/hitl_3/batch_p/p1-cluster-manifest.json"
MEMBER_IDS = ("analyst", "strategist")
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


def _surface_execute(**kwargs: Any) -> tuple[Any, Mapping[str, Any]]:
    return ChorusExecutor().execute(
        query=QUERY,
        actor_reference=CLUSTER_REF,
        execution_id=EXECUTION_ID,
        repo_root=REPO_ROOT,
        **kwargs,
    )


# ---------------------------------------------------------------------------
# The unfenced surface (positive surface-change evidence)
# ---------------------------------------------------------------------------


class TestP1SurfaceUnfenced:
    """The fence is gone; real governed cluster fan-out executes through it."""

    def test_surface_executes_governed_cluster_route(self) -> None:
        response, response_envelope = _surface_execute()

        assert response_envelope["envelope_kind"] == "delegation"
        assert response_envelope["envelope_type"] == "delegation.response"
        payload = response_envelope["payload"]
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["actor_reference"] == CLUSTER_REF
        # Real fan-out over the fixture cluster's declared membership.
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert set(payload["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert (
            payload["outputs"]["selected_persona_id"]
            == payload["outputs"]["ranked_persona_ids"][0]
        )
        assert payload["outputs"]["selected_output"] is not None
        assert isinstance(payload["outputs"]["cluster_prompt"], Mapping)
        assert payload["outputs"]["cluster_prompt"]["prompt_type"] == "cluster"
        assert (
            payload["outputs"]["cluster_prompt"]["cluster"]["cluster_id"]
            == "p1_unfence_cluster"
        )
        # The route finalises a real deterministic trace carried as a string
        # trace reference (permissive trace ruling, tech lead 2026-09-29).
        assert len(payload["traces"]) == 1
        assert isinstance(payload["traces"][0], str)
        assert payload["traces"][0]
        # Governance evaluation with the default profile; adjudication stays
        # inert (O-R10).
        assert payload["governance_outcomes"] == GOVERNANCE_OUTCOMES
        assert payload["adjudication_outcomes"] == {}
        # The response object is dematerialised through the loud validator.
        assert response.execution_id == EXECUTION_ID
        assert response.actor_reference == CLUSTER_REF

    def test_surface_echoes_delegation_identity_verbatim(self) -> None:
        # D-8: the surface rides the shared core's identity scheme — stage
        # "cognition.cli", fresh-execution counter 1 — and the facade echoes
        # the counter/identity pair verbatim.
        _, response_envelope = _surface_execute()
        expected_identity = compute_delegation_identity(
            execution_id=EXECUTION_ID,
            stage_id=CLI_STAGE_ID,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            context_values={"execution_id": EXECUTION_ID, "trace_id": None},
            execution_parameters={"requested_provider": ""},
            delegation_counter=1,
        )
        assert response_envelope["payload"]["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": expected_identity,
        }
        assert response_envelope["id"] == (
            f"delegation-response-{expected_identity}"
        )

    def test_surface_payload_is_deterministic(self) -> None:
        # Prompt-level determinism: identical inputs yield identical response
        # payloads, trace references and envelope ids (created_at is the only
        # wall-clock field and lives at the envelope level, outside the
        # payload).
        first = _surface_execute()
        second = _surface_execute()
        assert first[1]["payload"] == second[1]["payload"]
        assert first[1]["trace_hash"] == second[1]["trace_hash"]
        assert first[1]["id"] == second[1]["id"]

    def test_surface_carries_no_fence_attribute_or_raise_path(self) -> None:
        # BEFORE: the class carried the fence error as `_error` and execute()
        # raised it unconditionally. AFTER: the fence attribute and raise path
        # are gone; the positive proof is the successful governed execution
        # above. (P2 amendment, P-R4 D2: execute() lawfully carries the
        # optional provider transport following the transport-carrying
        # precedent — provider and provider_transport are pinned present with
        # their defaults; the positive provider-backed pin lives in
        # tests/test_hitl_3_batch_p_p2_provider_cluster_path.py.)
        assert not hasattr(ChorusExecutor(), "_error")
        signature = inspect.signature(ChorusExecutor.execute)
        assert "provider" in signature.parameters
        assert "provider_transport" in signature.parameters
        assert signature.parameters["provider"].default == ""
        assert signature.parameters["provider_transport"].default is None


# ---------------------------------------------------------------------------
# Retained fences and route boundaries (unchanged by the act)
# ---------------------------------------------------------------------------


class TestP1RetainedFences:
    """The C1 act touches only the ChorusExecutor surface."""

    def test_factory_mode_fences_remain(self) -> None:
        with pytest.raises(UnsupportedRuntimeSurfaceError) as async_ctx:
            ExecutionEngineFactory.create(mode="async")
        assert async_ctx.value.code == "runtime.execution.unsupported_mode"
        assert async_ctx.value.surface == "ExecutionEngineFactory"
        assert async_ctx.value.details["requested_mode"] == "async"

        with pytest.raises(UnsupportedRuntimeSurfaceError) as dist_ctx:
            ExecutionEngineFactory.create(mode="distributed")
        assert dist_ctx.value.code == "runtime.execution.unsupported_mode"
        assert dist_ctx.value.surface == "ExecutionEngineFactory"
        assert dist_ctx.value.details["requested_mode"] == "distributed"

    def test_distributed_scena_discovery_fence_remains(self) -> None:
        with pytest.raises(UnsupportedRuntimeSurfaceError) as ctx:
            RuntimeRegistryHubBuilder().with_distributed_scena_manifest(
                {}, node_id="node-1"
            )
        assert ctx.value.surface == "RuntimeRegistryHubBuilder"
        assert ctx.value.code == "runtime.discovery.unsupported_mode"
        assert ctx.value.details["node_id"] == "node-1"


class TestP1ProviderBoundaryUnchanged:
    """No provider wiring enters through the unfencing act.

    P2 amendment (P-R3 commencement + P-R4 D1/D2; P-S2/A3.2): Batch P P2
    later wired the provider-backed governed cluster path (transport entry on
    the surface per P-R4 D2); the pins below are amended accordingly and
    their positive counterpart is pinned by
    tests/test_hitl_3_batch_p_p2_provider_cluster_path.py.
    """

    def test_route_still_refuses_provider_backed_cluster_execution(self) -> None:
        # M.5.3 boundary as amended by Batch P P2 (P-R3/P-R4; P-S2/A3.2): the
        # surface never constructs a transport, and the route still refuses a
        # cluster actor arriving with one when the request carries no provider
        # routing (provider: "") — loudly, before any execution, with the
        # M-S9 provider-routing message (route-level regression guard
        # mirroring the Batch O O1 pin as amended).
        identity = compute_delegation_identity(
            execution_id=EXECUTION_ID,
            stage_id=CLI_STAGE_ID,
            actor_reference=CLUSTER_REF,
            actor_type="cluster",
            context_values={"execution_id": EXECUTION_ID, "trace_id": None},
            execution_parameters={"requested_provider": ""},
            delegation_counter=1,
        )
        request = DelegationRequest(
            execution_id=EXECUTION_ID,
            stage_id=CLI_STAGE_ID,
            actor_reference=CLUSTER_REF,
            actor_type=ActorType.CLUSTER,
            query=QUERY,
            context={"execution_id": EXECUTION_ID, "trace_id": None},
            runtime_metadata={
                "provider": "",
                "delegation_counter": 1,
                "delegation_identity": identity,
            },
            governance_metadata={},
            memory_references=(),
            execution_parameters={"requested_provider": ""},
        )
        envelope = PersonaExecutor._materialise_delegation_request(request).to_dict()
        with pytest.raises(
            ValueError, match="delegated request carries no provider routing"
        ):
            CognitionEngineRuntime().execute_delegation(
                envelope,
                repo_root=REPO_ROOT,
                provider_transport=lambda artefact: {
                    "provider_name": "fixture",
                    "output_text": "refused-before-use",
                },
            )