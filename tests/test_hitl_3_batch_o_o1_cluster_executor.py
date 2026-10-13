"""HITL-3 Batch O — O1 Cluster Executor Materialisation tests.

Authority (verbatim records, Batch O session-log.md §O.2/§O.4): O-R11
commencement ordered the work streams O4 → O1 → O2 → O5 → O3 (O6 the
execution-testing gate); the O1 Execution Continuation (tech lead,
2026-10-08, session-log.md §O.4) commenced O1 after O4 was accepted as
complete. Scope: executor body implementation, cluster fan-out
implementation, arbiter evaluation-path wiring, implementation behind the
current fence. Objective: materialise capability gap items 9, 10 and 13
(Batch N SUCCESSOR_INPUTS §4; CHARTER_EVALUATION.md §8 — "O1 — Cluster
Executor Materialisation | APPROVED").

Posture (O1 scope only — session-log.md §O.4 boundaries): cluster actors
execute through the materialised cluster route (_execute_cluster_delegation):
member resolution through the single resolver path (R5), the authoritative
orchestrator pipeline (fan-out, epistemic scoring, cluster weights, consensus
aggregation, cluster execution, governance evaluation), and response mapping
with D-8 identity echo. O-R10 (CR-11) orders consensus activation before
arbitration: consensus executes on the route; the arbiter evaluation path
stays inert on it (adjudication_outcomes remain empty) — the arbiter's
prepared evaluation surface is pinned directly, not activated. The
ChorusExecutor surface fence remains INTACT (O-R9 unfencing authority was
NOT exercised in O1 — the executor materialised behind the fence in
cognition/; no O1 authority-controlled event arose). The M.5.2
provider-request assembly path remains persona-only (pinned by Batch M,
test_hitl_3_batch_m_m5s2_request_assembly.py L405–413), and a cluster actor
arriving with a host provider transport is refused loudly (M.5.3
provider-backed delegated execution remains persona-only).

Latent defect declared and fixed in O1 (cognition/engine/runtime.py
_delegation_execution_context): the NATOS envelope freezes mappings
recursively (sequences become tuples), but the engine-native governance
consumers require list sequences (orchestrator _evaluate_governance:
forbidden_output_fields; arbiter _apply_policy: redacted/required/granted
output rights). The F2 translation converts top-level frozen sequences to
lists so envelope-borne governance rights are engine-consumable. The
governance tests below pin the fixed behaviour. Persona-path behaviour is
unchanged (no pinned test carries list-bearing rights).

Record reconstruction (2026-10-09): the original O1 test artefacts were lost
to an inadvertent change rejection after the implementation had landed green
(559 passed / 0 failed — transcript preserved at
tests/results/HITL-3/Batch-O/o1-cluster-executor-pytest.txt). This file was
recreated from the surviving implementation and the pytest cache's recorded
node IDs (the exact 22 test names); see session-log.md §O.4.

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository; no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import pytest

from cognition.consensus.engine import ConsensusEngine
from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.contracts import (
    ExecutionContext,
    GovernanceContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import (
    AuthorityViolation,
    ConsensusComputationError,
    GovernanceViolation,
    OrchestrationError,
)
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.governance.arbiter import GovernanceAuthorityArbiter

from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    handle_cognition_run,
    run_cognition_delegation,
)
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-o1-cluster-1"
STAGE_ID = "cognition.cli"
CLUSTER_REF = "synthesiser@1.0.0"
MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
GHOST_MANIFEST_REF = (
    "path:tests/fixtures/hitl_3/batch_o/o1-unresolvable-member-manifest.json"
)
MEMBER_IDS = ("analyst", "strategist")
CLUSTER_OUTPUT_KEYS = {
    "cluster_prompt",
    "selected_persona_id",
    "selected_output",
    "ranked_persona_ids",
}


# ---------------------------------------------------------------------------
# P3 pin amendment (subject preserved): the P3 handlers now persist the
# per-run trace artefact by default (Batch P P3, D4) — the default
# runtime-evidence store is redirected away from the repo tree so this suite
# stays hermetic. No asserted subject changes.
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _p3_default_trace_store(tmp_path, monkeypatch):
    from chorais.cli import cognition_integration as _cognition_integration

    monkeypatch.setattr(
        _cognition_integration,
        "DEFAULT_TRACE_DIR",
        tmp_path / "outputs" / "traces",
    )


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
    actor_reference: str = MANIFEST_REF,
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
# Bridge route (CognitionEngineRuntime.execute_delegation → cluster route)
# ---------------------------------------------------------------------------


class TestO1BridgeRouteMaterialised:
    """Cluster actors execute through the materialised cluster route."""

    def test_cluster_route_executes_and_maps_response(self) -> None:
        envelope = _envelope()
        response_envelope = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )
        assert response_envelope["envelope_kind"] == "delegation"
        assert response_envelope["envelope_type"] == "delegation.response"
        # D-8: the response envelope id derives from the echoed identity.
        assert response_envelope["id"] == (
            f"delegation-response-{_identity(MANIFEST_REF, ActorType.CLUSTER)}"
        )
        payload = response_envelope["payload"]
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["actor_reference"] == MANIFEST_REF
        outputs = payload["outputs"]
        assert set(outputs) == CLUSTER_OUTPUT_KEYS
        # Fan-out over the manifest's declared membership (declared order is
        # the contract; the orchestrator sorts deterministically per stage).
        assert set(outputs["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert outputs["selected_persona_id"] == outputs["ranked_persona_ids"][0]
        assert outputs["selected_output"] is not None
        # The cluster prompt is the structured ClusterPromptBuilder product
        # (carried verbatim, not rendered — rendering belongs to the M.5.2
        # projection seam).
        assert isinstance(outputs["cluster_prompt"], Mapping)
        assert outputs["cluster_prompt"]["prompt_type"] == "cluster"
        assert outputs["cluster_prompt"]["cluster"]["cluster_id"] == "o1_probe_cluster"
        # The route finalises a real deterministic trace carried as a string
        # trace reference (permissive trace ruling, tech lead 2026-09-29).
        assert len(payload["traces"]) == 1
        assert isinstance(payload["traces"][0], str)
        assert payload["traces"][0]
        assert payload["governance_outcomes"] == {
            "profile_id": "default",
            "policy_version": "1.0.0",
            "evaluated": True,
        }

    def test_cluster_route_echoes_delegation_identity(self) -> None:
        envelope = _envelope()
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        # D-8 (readiness §9.3/§9.4): the Chorais-assigned delegation counter
        # and identity are echoed verbatim, never re-derived (S1 crossing
        # freeze: no chorais imports in cognition).
        assert payload["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": _identity(MANIFEST_REF, ActorType.CLUSTER),
        }

    def test_cluster_route_payload_is_deterministic(self) -> None:
        # Prompt-level determinism: identical inputs yield identical response
        # payloads, trace references and envelope ids (created_at is the only
        # wall-clock field and lives at the envelope level, outside the payload).
        first = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )
        second = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )
        assert first["payload"] == second["payload"]
        assert first["trace_hash"] == second["trace_hash"]
        assert first["id"] == second["id"]

    def test_cluster_route_with_provider_transport_refused(self) -> None:
        # M.5.3 boundary as amended by Batch P P2 (P-R3 commencement + P-R4
        # D1/D2; P-S2/A3.2): the blanket cluster refusal is superseded — a
        # cluster actor with a host transport now takes the provider-backed
        # governed route when provider routing is present (pinned by
        # tests/test_hitl_3_batch_p_p2_provider_cluster_path.py). This pin's
        # request carries provider: "" so the route still refuses loudly
        # BEFORE any execution, now with the M-S9 provider-routing message
        # (shared with the M.5.2 request-assembly path).
        with pytest.raises(
            ValueError, match="delegated request carries no provider routing"
        ):
            CognitionEngineRuntime().execute_delegation(
                _envelope(),
                repo_root=REPO_ROOT,
                provider_transport=lambda artefact: {
                    "provider_name": "fixture",
                    "output_text": "refused-before-use",
                },
            )

    def test_cluster_route_does_not_activate_arbitration(self) -> None:
        # O-R10 (CR-11): consensus precedes arbitration — the arbiter
        # evaluation path stays inert on the cluster route in O1; the response
        # carries no adjudication outcomes.
        payload = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )["payload"]
        assert payload["adjudication_outcomes"] == {}

    def test_persona_path_unchanged_after_dispatch(self) -> None:
        # The materialised cluster dispatch adds no persona-path behaviour:
        # persona actors still execute through execute_persona_only (the
        # pseudo-cluster pipeline), whose delegated output shape is the
        # orchestrator's cluster payload for the single persona — unchanged
        # by O1, which only added the ClusterModel dispatch branch.
        envelope = _envelope(
            actor_reference="analyst@1.0.0", actor_type=ActorType.PERSONA
        )
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        assert payload["actor_reference"] == "analyst@1.0.0"
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert payload["outputs"]["ranked_persona_ids"] == ["analyst"]
        assert payload["outputs"]["selected_persona_id"] == "analyst"
        assert payload["adjudication_outcomes"] == {}


# ---------------------------------------------------------------------------
# Membership loudness (fan-out over undeclared/unresolvable membership)
# ---------------------------------------------------------------------------


class TestO1MembershipLoudness:
    """Member resolution fails loudly; fabricated fan-out is refused."""

    def test_stdlib_cluster_without_membership_fails_loud(self) -> None:
        # Stdlib chord clusters materialise with empty membership (the chord
        # sources declare none); fan-out over an undeclared membership would
        # be fabricated execution and fails loudly at member resolution.
        envelope = _envelope(actor_reference=CLUSTER_REF)
        with pytest.raises(ValueError, match="declares no member personas"):
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_unresolvable_member_fails_loud_naming_cluster_and_member(self) -> None:
        # Each member resolves through the single resolver path (R5); a member
        # that resolves nowhere fails loudly naming the cluster and the member.
        envelope = _envelope(actor_reference=GHOST_MANIFEST_REF)
        with pytest.raises(
            ValueError,
            match=r"cluster 'o1_ghost_cluster@1\.0\.0' member 'ghost@9\.9\.9' could not be resolved",
        ):
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)


# ---------------------------------------------------------------------------
# Governance on the cluster route (envelope-borne rights; latent-defect fix)
# ---------------------------------------------------------------------------


class TestO1GovernanceOnClusterRoute:
    """Envelope-borne governance rights are engine-consumable and loud.

    These tests pin the O1 latent-defect fix: without the F2 translation
    (top-level frozen sequences → lists), the orchestrator's
    forbidden_output_fields check and the arbiter's redaction policy would
    fail on the frozen-tuple shape instead of enforcing the authored rights.
    """

    def test_governance_denial_is_loud(self) -> None:
        envelope = _envelope(
            governance={"governance_contract": {"execution_allowed": False}}
        )
        with pytest.raises(OrchestrationError, match="Cognition runtime execute failed") as excinfo:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)
        # The orchestrator's governance stage denies before finalisation; the
        # runtime facade wraps the pipeline failure with the denial as cause.
        cause = excinfo.value.__cause__
        assert cause is not None
        assert "Governance denied execution" in str(cause)

    def test_governance_forbidden_output_field_is_loud(self) -> None:
        envelope = _envelope(
            governance={
                "governance_contract": {"forbidden_output_fields": ["selected_output"]}
            }
        )
        with pytest.raises(OrchestrationError, match="Cognition runtime execute failed") as excinfo:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO_ROOT)
        cause = excinfo.value.__cause__
        assert cause is not None
        assert "Governance violation on output field 'selected_output'" in str(cause)

    def test_governance_redaction_applied_on_cluster_output(self) -> None:
        envelope = _envelope(
            governance={
                "governance_contract": {"redacted_fields": ["selected_output"]}
            }
        )
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        # evaluate_final_output (the arbiter's activated entry point) applies
        # the redaction policy to the final cluster payload before mapping.
        assert payload["outputs"]["selected_output"] == "[REDACTED]"
        assert payload["outputs"]["ranked_persona_ids"]  # untouched fields intact
        assert payload["governance_outcomes"]["evaluated"] is True


# ---------------------------------------------------------------------------
# Consensus semantics (the activated aggregation mechanism — O-R10 first)
# ---------------------------------------------------------------------------


def _context() -> ExecutionContext:
    return ExecutionContext(
        execution_id=EXECUTION_ID,
        request_id=STAGE_ID,
        input_payload={"query": QUERY},
        user_intent=QUERY,
        risk_level="low",
        cluster_type=None,
        governance=GovernanceContext(profile_id="default", policy_version="1.0.0", rights={}),
        determinism_seed=EXECUTION_ID,
        routing_metadata={},
    )


def _result(persona_id: str, score: float, *, dissent: bool = False) -> PersonaExecutionResult:
    return PersonaExecutionResult(
        persona_id=persona_id,
        output_payload={"persona_id": persona_id},
        metadata={},
        confidence=0.5,
        dissent=dissent,
        trace_event_ids=(),
        score=score,
    )


def _models(*persona_ids: str) -> dict[str, PersonaModel]:
    return {
        persona_id: PersonaModel(persona_id=persona_id, version="1.0.0", cognition={}, config={})
        for persona_id in persona_ids
    }


class TestO1ConsensusEngineSemantics:
    """ConsensusEngine rank/veto semantics exercised by the materialised route."""

    def test_ranking_orders_by_score_descending(self) -> None:
        consensus = ConsensusEngine().aggregate(
            [_result("alpha", 0.9), _result("beta", 0.7), _result("gamma", 0.5)],
            _models("alpha", "beta", "gamma"),
            _context(),
        )
        assert consensus.ranked_persona_ids == ["alpha", "beta", "gamma"]
        assert consensus.selected_persona_id == "alpha"
        assert consensus.veto_triggered is False
        assert consensus.scores == {"alpha": 0.9, "beta": 0.7, "gamma": 0.5}
        assert consensus.aggregation_mode == "weighted_persona"

    def test_dissent_tiebreak_sorts_after(self) -> None:
        # Equal scores: a dissenting candidate sorts after a non-dissenting
        # one (sort key: -score, dissent, persona_id).
        consensus = ConsensusEngine().aggregate(
            [_result("alpha", 0.5), _result("beta", 0.5, dissent=True)],
            _models("alpha", "beta"),
            _context(),
        )
        assert consensus.ranked_persona_ids == ["alpha", "beta"]
        assert consensus.selected_persona_id == "alpha"
        assert consensus.dissent_ratio == pytest.approx(0.5)

    def test_veto_suppresses_selection(self) -> None:
        # Dissent ratio above the veto threshold suppresses selection; the
        # ranking is still produced (the cluster prompt carries it).
        consensus = ConsensusEngine().aggregate(
            [
                _result("alpha", 0.9, dissent=True),
                _result("beta", 0.8, dissent=True),
                _result("gamma", 0.7),
            ],
            _models("alpha", "beta", "gamma"),
            _context(),
        )
        assert consensus.dissent_ratio == pytest.approx(2 / 3)
        assert consensus.veto_triggered is True
        assert consensus.selected_persona_id is None
        assert consensus.ranked_persona_ids  # ranking survives the veto

    def test_unknown_persona_in_results_fails_loud(self) -> None:
        with pytest.raises(
            ConsensusComputationError, match="Unknown persona_id in results: ghost"
        ):
            ConsensusEngine().aggregate(
                [_result("ghost", 0.9)], _models("alpha"), _context()
            )


# ---------------------------------------------------------------------------
# Arbiter prepared surface (wired for finalisation; inert for adjudication)
# ---------------------------------------------------------------------------


def _arbiter_context(rights: Mapping[str, Any] | None = None) -> ExecutionContext:
    return ExecutionContext(
        execution_id=EXECUTION_ID,
        request_id=STAGE_ID,
        input_payload={"query": QUERY},
        user_intent=QUERY,
        risk_level="low",
        cluster_type=None,
        governance=GovernanceContext(
            profile_id="default", policy_version="1.0.0", rights=dict(rights or {})
        ),
        determinism_seed=EXECUTION_ID,
        routing_metadata={},
    )


def _persona(governance_spec: Mapping[str, Any] | None = None) -> PersonaModel:
    return PersonaModel(
        persona_id="probe",
        version="1.0.0",
        cognition={},
        config={},
        governance_spec=dict(governance_spec) if governance_spec else None,
    )


class TestO1ArbiterPreparedSurface:
    """The arbiter's evaluation surface, pinned at its prepared state.

    O1 wires evaluate_final_output (the activated finalisation entry point on
    the cluster route) and keeps evaluate_persona_output prepared but inert
    (O-R10: consensus precedes arbitration; persona-level adjudication
    activation is a later, separately ruled step). These tests pin the
    semantics of the prepared surface directly — no route activation.
    """

    def test_evaluate_final_output_requires_output_rights(self) -> None:
        context = _arbiter_context(
            {"required_output_rights": ["publish"], "granted_output_rights": []}
        )
        with pytest.raises(AuthorityViolation, match="missing required output rights: publish"):
            GovernanceAuthorityArbiter().evaluate_final_output(
                {"cluster_prompt": "x"}, context
            )

    def test_evaluate_persona_output_denies_execution(self) -> None:
        context = _arbiter_context({"execution_allowed": False})
        with pytest.raises(GovernanceViolation, match="execution denied by governance rights"):
            GovernanceAuthorityArbiter().evaluate_persona_output(
                _persona(), {"persona_id": "probe"}, context
            )

    def test_evaluate_persona_output_enforces_forbidden_fields(self) -> None:
        model = _persona({"forbidden_fields": ["secret"]})
        with pytest.raises(
            AuthorityViolation, match="output field 'secret' is forbidden by authority model"
        ):
            GovernanceAuthorityArbiter().evaluate_persona_output(
                model, {"persona_id": "probe", "secret": "value"}, _arbiter_context()
            )

    def test_evaluate_persona_output_redacts_per_rights(self) -> None:
        context = _arbiter_context({"redacted_fields": ["secret"]})
        output = GovernanceAuthorityArbiter().evaluate_persona_output(
            _persona(), {"persona_id": "probe", "secret": "value"}, context
        )
        assert output["secret"] == "[REDACTED]"
        assert output["persona_id"] == "probe"


# ---------------------------------------------------------------------------
# CLI end-to-end (unpatched core, real resolver, real hub)
# ---------------------------------------------------------------------------


class TestO1CLIEndToEnd:
    def test_cluster_delegation_e2e_materialised_route(self) -> None:
        response, response_envelope = run_cognition_delegation(
            query=QUERY,
            actor_reference=MANIFEST_REF,
            actor_type="cluster",
            execution_id=EXECUTION_ID,
            repo_root=REPO_ROOT,
        )
        payload = response_envelope["payload"]
        assert response_envelope["envelope_type"] == "delegation.response"
        assert response.execution_id == EXECUTION_ID
        assert response.actor_reference == MANIFEST_REF
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert set(payload["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert payload["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": _identity(MANIFEST_REF, ActorType.CLUSTER),
        }

    def test_cluster_delegation_e2e_stdlib_membership_gap_is_loud(self) -> None:
        with pytest.raises(ValueError, match="declares no member personas"):
            run_cognition_delegation(
                query=QUERY,
                actor_reference=CLUSTER_REF,
                actor_type="cluster",
                execution_id=EXECUTION_ID,
                repo_root=REPO_ROOT,
            )

    def test_handler_cluster_manifest_succeeds(
        self, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = SimpleNamespace(
            query=QUERY,
            persona=DEFAULT_PERSONA_REFERENCE,
            cluster=MANIFEST_REF,
            provider="",
            output_format="json",
        )
        version_context = SimpleNamespace(execution_id="exec-o1-handler-1", trace_id=None)
        exit_code = handle_cognition_run(args, version_context=version_context)
        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_type"] == "delegation.response"
        assert envelope["payload"]["actor_reference"] == MANIFEST_REF
        assert set(envelope["payload"]["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert set(envelope["payload"]["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)