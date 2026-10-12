"""HITL-3 Batch O — O5 Cluster Governance Carriage tests.

Authority (verbatim records, Batch O session-log.md §O.6): the O5 Execution
Continuation (tech lead, received 2026-10-09) accepted O2 as complete
(reference-scoping exclusion accepted without amendment; no D-8 register
modification authorised) and commenced O5 — Cluster Governance Carriage —
under the approved ordering (O4 → O1 → O2 → O5 → O3; O6 the
execution-testing gate). Governing set: CHARTER_EVALUATION.md, O-R9
(available, unexercised), O-R10 (binding — consensus precedes arbitration),
O-R12 (registered in DECOR.md from the continuation itself; verbatim record
in session-log.md §O.6). Charter basis: item 15 ADOPT (cluster paths are
ungoverned today; the N2 ingress pattern exists at the persona seam only),
closure criterion C4, foundations D6-C.

Scope (O5): governance carriage operational on the cluster execution path
per the N2 ingress posture, with admissibility ceilings configured for the
intended fan-out. Engine-side only (S1 crossing freeze: no chorais imports):

- authored carriage (runtime): the cluster contract's governance_spec is
  translated into the execution's GovernanceContext ONLY when the delegated
  path carries no envelope-borne governance_contract and the cluster
  declares an authored spec. An envelope-borne contract always wins
  (pre-existing governance preserved untouched — the persona N2 writer
  posture, chorais/runtime/persona_executor.py); a spec-less cluster keeps
  today's default profile (Activation Default OFF; no universal authoring).
  Both materialised shapes translate (chord-nested: profile + governance
  family; flat: profile keys + remaining rights), and unknown/ambiguous
  shapes fail loudly — never silently ignored.
- fan-out ceiling (orchestrator): the authoritative cluster pipeline
  enforces an admissibility ceiling on the intended fan-out BEFORE any
  fan-out, for every route into the pipeline (delegation and CLI alike).
  Source precedence: governance rights (max_cluster_fanout — envelope-borne
  or O5-carried) > authored governance_spec (flat or chord-nested) > engine
  default 50 (the RuntimeCeilings.max_cluster_fanout precedent,
  chorais/runtime/admissibility.py L54–58 — cited, never imported).
- R-C5 (traceability) is dispositioned, not implemented: the route's
  traceability conventions (trace_ref/trace_hash, D-7/D-8 replay echo) are
  preserved (O1/O2 pins); materialisation-tier metadata remains recorded
  Batch M scope (m5s4d gates ruled 2026-10-02 — D-5 not authorised) and is
  NOT implemented speculatively (O-S8).

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository; no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.contracts import (
    ClusterModel,
    CognitionExecutionResult,
    ExecutionContext,
    GovernanceContext,
    PersonaModel,
)
from cognition.engine.exceptions import OrchestrationError
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.registry.resolve import resolve_reference

from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-o5-carriage-1"
STAGE_ID = "cognition.cli"
GOVERNED_MANIFEST_REF = (
    "path:tests/fixtures/hitl_3/batch_o/o5-governed-cluster-manifest.json"
)
FENCED_MANIFEST_REF = (
    "path:tests/fixtures/hitl_3/batch_o/o5-fenced-cluster-manifest.json"
)
UNGOVERNED_MANIFEST_REF = (
    "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
)
MEMBER_IDS = ("analyst", "strategist")
CLUSTER_OUTPUT_KEYS = {
    "cluster_prompt",
    "selected_persona_id",
    "selected_output",
    "ranked_persona_ids",
}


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
    actor_reference: str = GOVERNED_MANIFEST_REF,
    actor_type: ActorType = ActorType.CLUSTER,
    *,
    execution_id: str = EXECUTION_ID,
    governance: Mapping[str, Any] | None = None,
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
        governance_metadata=dict(governance) if governance else {},
        memory_references=(),
        execution_parameters={"requested_provider": ""},
    )


def _envelope(request: DelegationRequest | None = None, **kwargs: Any) -> dict[str, Any]:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2)."""
    request = request if request is not None else _request(**kwargs)
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


# ---------------------------------------------------------------------------
# In-code cluster harness — real translation, real resolver, real pipeline
# ---------------------------------------------------------------------------


def _unit_cluster(governance_spec: Mapping[str, Any] | None) -> ClusterModel:
    """A cluster contract with the governance_spec variant under test.

    Membership mirrors the governed fixture (analyst + strategist) so the
    real member resolution and the real fan-out are exercised.
    """
    return ClusterModel(
        cluster_id="o5_unit_cluster",
        version="1.0.0",
        cognition={},
        config={"output_type": "cluster_result"},
        persona_ids=["analyst@1.0.0", "strategist@1.0.0"],
        weights={"base": 1.0},
        governance_spec=governance_spec,
    )


def _resolved_members() -> list[PersonaModel]:
    return [
        resolve_reference(kind="persona", reference=reference, repo_root=REPO_ROOT)
        for reference in ("analyst@1.0.0", "strategist@1.0.0")
    ]


def _carriage_context(
    cluster: ClusterModel,
    *,
    governance: Mapping[str, Any] | None = None,
) -> ExecutionContext:
    """The real delegation translation plus the O5 authored-carriage step."""
    request = _request(governance=governance)
    context = CognitionEngineRuntime._delegation_execution_context(request)
    return CognitionEngineRuntime._apply_authored_governance_carriage(
        cluster, request, context
    )


def _run_unit_cluster(
    cluster: ClusterModel,
    *,
    context: ExecutionContext | None = None,
) -> CognitionExecutionResult:
    """Execute the real pipeline over the translated (or explicit) context."""
    runtime = CognitionEngineRuntime()
    if context is None:
        context = _carriage_context(cluster)
    return runtime.execute(cluster, _resolved_members(), context)


# ---------------------------------------------------------------------------
# Authored carriage on the delegation route (N2 posture)
# ---------------------------------------------------------------------------


class TestO5AuthoredCarriage:
    """Authored governance_spec carriage on the cluster delegation route."""

    def test_authored_profile_stamps_governance_outcomes(self) -> None:
        envelope = _envelope(actor_reference=GOVERNED_MANIFEST_REF)
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        # The authored flat spec names the profile; the governance stamp
        # reflects it. This is opt-in authoring (the cluster declares it) —
        # not universal all-context authoring.
        assert payload["governance_outcomes"] == {
            "profile_id": "o5_authored_carriage",
            "policy_version": "1.0.0",
            "evaluated": True,
        }
        # The route is otherwise unchanged.
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert set(payload["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)

    def test_envelope_contract_wins_over_authored_spec(self) -> None:
        envelope = _envelope(
            actor_reference=GOVERNED_MANIFEST_REF,
            governance={
                "governance_contract": {"governance_profile_id": "envelope_profile"}
            },
        )
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        # Pre-existing (envelope-borne) carriage is preserved untouched —
        # the authored spec never overrides it (N2 posture).
        assert payload["governance_outcomes"]["profile_id"] == "envelope_profile"

    def test_default_posture_unchanged_without_authored_spec(self) -> None:
        envelope = _envelope(actor_reference=UNGOVERNED_MANIFEST_REF)
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        # A spec-less cluster keeps today's default profile — no universal
        # authoring (Activation Default OFF preserved).
        assert payload["governance_outcomes"] == {
            "profile_id": "default",
            "policy_version": "1.0.0",
            "evaluated": True,
        }

    def test_authored_execution_denial_is_loud(self) -> None:
        cluster = _unit_cluster({"execution_allowed": False})
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            _run_unit_cluster(cluster)
        cause = excinfo.value.__cause__
        assert cause is not None
        assert "Governance denied execution" in str(cause)

    def test_authored_redaction_applied_to_cluster_output(self) -> None:
        cluster = _unit_cluster({"redacted_fields": ["selected_output"]})
        result = _run_unit_cluster(cluster)
        # The arbiter's final-output evaluation consumes the authored rights.
        assert result.output_payload["selected_output"] == "[REDACTED]"
        assert result.output_payload["ranked_persona_ids"]

    def test_authored_forbidden_output_field_is_loud(self) -> None:
        cluster = _unit_cluster({"forbidden_output_fields": ["selected_output"]})
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            _run_unit_cluster(cluster)
        cause = excinfo.value.__cause__
        assert cause is not None
        assert "Governance violation on output field 'selected_output'" in str(cause)


# ---------------------------------------------------------------------------
# governance_spec translation shapes — engine-consumable, loud on violations
# ---------------------------------------------------------------------------


class TestO5CarriageShapes:
    """Both materialised shapes translate; unknown/ambiguous shapes fail loud."""

    def test_chord_nested_shape_translates(self) -> None:
        cluster = _unit_cluster(
            {"profile": "o5_chord_profile", "governance": {"execution_allowed": True}}
        )
        context = _carriage_context(cluster)
        assert context.governance.profile_id == "o5_chord_profile"
        assert context.governance.policy_version == "1.0.0"
        assert dict(context.governance.rights) == {"execution_allowed": True}

    def test_chord_nested_other_families_stay_out_of_governance_rights(self) -> None:
        cluster = _unit_cluster(
            {
                "profile": "o5_chord_profile",
                "governance": {},
                "identity": {"surface": "x"},
                "forensics": {"enabled": True},
            }
        )
        context = _carriage_context(cluster)
        # identity/forensics are other metadata families — they are not
        # governance rights; the translation carries only the governance
        # family (scoped, not silently merged).
        assert dict(context.governance.rights) == {}

    def test_mixed_shape_is_refused_loudly(self) -> None:
        cluster = _unit_cluster({"governance_profile_id": "flat", "governance": {}})
        with pytest.raises(ValueError, match="o5_unit_cluster@1.0.0"):
            _carriage_context(cluster)

    def test_non_mapping_spec_is_refused_loudly(self) -> None:
        cluster = _unit_cluster(["not-a-mapping"])  # type: ignore[list-item]
        with pytest.raises(ValueError, match="governance_spec must be a mapping"):
            _carriage_context(cluster)

    def test_nested_non_mapping_governance_family_is_refused_loudly(self) -> None:
        cluster = _unit_cluster({"profile": "p", "governance": "not-a-mapping"})
        with pytest.raises(ValueError, match="must be a mapping"):
            _carriage_context(cluster)

    def test_non_string_profile_is_refused_loudly(self) -> None:
        cluster = _unit_cluster({"governance_profile_id": 7})
        with pytest.raises(ValueError, match="profile names must be strings"):
            _carriage_context(cluster)

    def test_frozen_tuple_rights_translate_to_lists(self) -> None:
        # Parity with the envelope F2 translation (O1): frozen sequences must
        # arrive engine-consumable (chord-frozen specs can carry tuples).
        cluster = _unit_cluster({"forbidden_output_fields": ("selected_output",)})
        context = _carriage_context(cluster)
        assert context.governance.rights["forbidden_output_fields"] == [
            "selected_output"
        ]

    def test_absent_or_empty_spec_preserves_default(self) -> None:
        for spec in (None, {}):
            cluster = _unit_cluster(spec)
            context = _carriage_context(cluster)
            assert context.governance.profile_id == "default"
            assert dict(context.governance.rights) == {}

    def test_fanout_ceiling_is_admissibility_config_not_a_right(self) -> None:
        # max_cluster_fanout is admissibility configuration: the orchestrator
        # resolves an envelope-borne ceiling from the rights and an authored
        # ceiling from the cluster contract's governance_spec. Authored
        # carriage does not copy it into the governance rights (which would
        # mislabel its resolved source across routes).
        cluster = _unit_cluster({"max_cluster_fanout": 2, "execution_allowed": True})
        context = _carriage_context(cluster)
        assert "max_cluster_fanout" not in context.governance.rights
        assert dict(context.governance.rights) == {"execution_allowed": True}


# ---------------------------------------------------------------------------
# Fan-out admissibility ceiling (closure criterion C4)
# ---------------------------------------------------------------------------


class TestO5FanoutCeiling:
    """The admissibility ceiling refuses an over-ceiling fan-out loudly."""

    def test_authored_ceiling_refuses_fanout_before_execution(self) -> None:
        envelope = _envelope(actor_reference=FENCED_MANIFEST_REF)
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)
        cause = str(excinfo.value.__cause__)
        assert "o5_fenced_cluster@1.0.0" in cause
        assert "fan-out 2" in cause
        assert "ceiling 1" in cause
        assert "cluster.governance_spec" in cause

    def test_envelope_ceiling_refuses_fanout_loudly(self) -> None:
        envelope = _envelope(
            actor_reference=UNGOVERNED_MANIFEST_REF,
            governance={"governance_contract": {"max_cluster_fanout": 1}},
        )
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)
        cause = str(excinfo.value.__cause__)
        assert "fan-out 2" in cause
        assert "ceiling 1" in cause
        assert "context.governance.rights" in cause

    def test_envelope_ceiling_precedes_authored_spec(self) -> None:
        # The governed manifest's authored ceiling (2) would pass at fan-out
        # 2; the envelope contract's ceiling (1) must win — pre-existing
        # carriage wins, and the refusal names the envelope source.
        envelope = _envelope(
            actor_reference=GOVERNED_MANIFEST_REF,
            governance={"governance_contract": {"max_cluster_fanout": 1}},
        )
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)
        cause = str(excinfo.value.__cause__)
        assert "ceiling 1" in cause
        assert "context.governance.rights" in cause

    def test_ceiling_type_violations_are_loud(self) -> None:
        for bad, message in (
            (0, "ceiling must be positive"),
            ("3", "ceiling must be an integer"),
            (True, "ceiling must be an integer"),
        ):
            cluster = _unit_cluster({"max_cluster_fanout": bad})
            with pytest.raises(
                OrchestrationError, match="Cognition runtime execute failed"
            ) as excinfo:
                _run_unit_cluster(cluster)
            assert message in str(excinfo.value.__cause__)

    def test_default_ceiling_and_boundary_pass_recorded_in_trace(self) -> None:
        # Boundary: an authored ceiling equal to the fan-out passes (only
        # EXCEEDING is refused); a spec-less cluster passes on the engine
        # default (RuntimeCeilings.max_cluster_fanout precedent).
        governed = _run_unit_cluster(_unit_cluster({"max_cluster_fanout": 2}))
        events = [
            event
            for event in governed.trace.events
            if event.stage == "evaluate_cluster_admissibility"
        ]
        assert len(events) == 1
        assert events[0].payload["fan_out"] == 2
        assert events[0].payload["ceiling"] == 2
        # The ceiling is admissibility configuration, not an output right:
        # authored carriage does not copy it into the rights, so the
        # orchestrator resolves it from the cluster contract itself.
        assert events[0].payload["ceiling_source"] == "cluster.governance_spec"

        ungoverned = _run_unit_cluster(_unit_cluster(None))
        events = [
            event
            for event in ungoverned.trace.events
            if event.stage == "evaluate_cluster_admissibility"
        ]
        assert events[0].payload["ceiling"] == 50
        assert events[0].payload["ceiling_source"] == "engine default"


# ---------------------------------------------------------------------------
# Posture preservation (persona path, CLI route, O-R10)
# ---------------------------------------------------------------------------


class TestO5PosturePreservation:
    """N2 posture boundaries hold on every route into the pipeline."""

    def test_persona_path_unchanged(self) -> None:
        # Persona actors still execute through execute_persona_only (the
        # pseudo-cluster pipeline). The pseudo-cluster carries no
        # governance_spec, so O5 changes no persona-path behaviour: default
        # profile, default ceiling (50), fan-out 1 — and the O-R10 posture
        # (no adjudication outcomes) is intact.
        envelope = _envelope(
            actor_reference="analyst@1.0.0", actor_type=ActorType.PERSONA
        )
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        assert payload["governance_outcomes"] == {
            "profile_id": "default",
            "policy_version": "1.0.0",
            "evaluated": True,
        }
        assert payload["adjudication_outcomes"] == {}

    def test_cli_route_explicit_governance_preserved(self) -> None:
        # The cognition-native CLI builds its own context
        # (GovernanceContext(profile_id="baseline", ...)) and calls
        # runtime.execute directly — explicit pre-existing governance.
        # Authored carriage is delegation-route-only: the explicit context
        # governance is preserved untouched (N2 posture), while the
        # admissibility stage still guards the route — resolving the ceiling
        # from the cluster contract when the rights carry none.
        cluster = _unit_cluster(
            {"governance_profile_id": "o5_authored_carriage", "max_cluster_fanout": 2}
        )
        context = ExecutionContext(
            execution_id="exec-o5-cli-1",
            request_id="cli-request-001",
            input_payload={"query": QUERY},
            user_intent="analysis",
            risk_level="medium",
            cluster_type="default",
            governance=GovernanceContext(
                profile_id="baseline",
                policy_version="1.0",
                rights={"execution_allowed": True},
            ),
            determinism_seed="cli-seed-001",
            routing_metadata={"route": "cli"},
        )
        result = CognitionEngineRuntime().execute(
            cluster, _resolved_members(), context
        )
        assert result.metadata["governance"]["profile_id"] == "baseline"
        events = [
            event
            for event in result.trace.events
            if event.stage == "evaluate_cluster_admissibility"
        ]
        assert events[0].payload["ceiling"] == 2
        assert events[0].payload["ceiling_source"] == "cluster.governance_spec"

    def test_cli_route_ceiling_enforced(self) -> None:
        # The ceiling is enforced at the pipeline (orchestrator), not at one
        # ingress: the CLI route's rights-borne ceiling refuses the fan-out.
        cluster = _unit_cluster({"governance_profile_id": "o5_authored_carriage"})
        context = ExecutionContext(
            execution_id="exec-o5-cli-2",
            request_id="cli-request-002",
            input_payload={"query": QUERY},
            user_intent="analysis",
            risk_level="medium",
            cluster_type="default",
            governance=GovernanceContext(
                profile_id="baseline",
                policy_version="1.0",
                rights={"max_cluster_fanout": 1},
            ),
            determinism_seed="cli-seed-001",
            routing_metadata={"route": "cli"},
        )
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute(cluster, _resolved_members(), context)
        cause = str(excinfo.value.__cause__)
        assert "fan-out 2" in cause
        assert "ceiling 1" in cause
        assert "context.governance.rights" in cause

    def test_arbitration_stays_inert_on_governed_route(self) -> None:
        # O-R10 (binding): consensus precedes arbitration; the cluster route
        # maps no adjudication outcomes — carriage changes nothing there.
        envelope = _envelope(actor_reference=GOVERNED_MANIFEST_REF)
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        assert payload["adjudication_outcomes"] == {}


# ---------------------------------------------------------------------------
# (suite end)
# ---------------------------------------------------------------------------