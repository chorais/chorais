"""HITL-3 Batch O — O3 Cluster Consensus Surface tests.

Authority (verbatim record, Batch O session-log.md §O.8): the O3 Execution
Continuation (tech lead figurativelycthulhu, received 2026-10-09) accepted O5
as complete and recorded the Batch O governance position (envelope-borne
governance takes precedence; authored cluster governance is subordinate;
engine defaults remain the final fallback; cluster admissibility ceilings are
enforced before fan-out execution; governance carriage does not expand rights
outside the declared envelope — binding, no ruling ID cited, none minted).
Scope: consensus surface implementation; cognition-output consensus
behaviour; governance-compatible result aggregation; deterministic consensus
execution paths. Authority boundaries: consensus activation remains
authorised; arbitration activation remains prohibited until the O-R10
ordering requirements are satisfied. Execution objective: materialise the
consensus capability identified by Charter Evaluation O3, capability gap
item 12, and the CR-11 ordering decision O-R10.

Mandate chain: Batch N SUCCESSOR_INPUTS §4.2 item 12 (consensus surface over
cognition outputs — foundations §4.3 L123) → CHARTER_EVALUATION.md §7 row 12
(ADOPT → O3) / §8 ("O3 — Consensus Surface | APPROVED; mechanism activation
gated by the recorded CR-11 decision") → O-R10 (session-log.md §O.2):
consensus activation precedes arbitration activation. Closure criterion C7.

Posture (O3 scope only — declared):

- The consensus surface is delivered at the ENGINE BOUNDARY: the first-class
  deterministic consensus record on ClusterExecutionResult.metadata["consensus"]
  (cognition/engine/orchestrator.py _execute_cluster) and the consensus
  trace event (consensus_aggregated, _aggregate_consensus — now carrying the
  selection). Every record field derives from the ConsensusResult (single
  source, no re-derivation).
- The delegation response contract is NOT expanded: DelegationResponse is the
  ratified eight-field model (cognition/delegation/contracts.py;
  delegation-implementation-readiness.md §3.3; delegation-boundary-design.md
  §4.1) — expanding it is an approval-gated design-contract mutation outside
  Batch O authority. The response already surfaces the consensus decision
  through outputs (ranked_persona_ids / selected_persona_id — O1 pins).
- O-R10: consensus is the only active aggregation mechanism on the cluster
  route; arbitration stays inert (adjudication_outcomes == {} — restated on
  the surface below). The arbiter's final-output policy evaluation remains
  governance carriage, not arbitration.
- Dissent-sourcing posture (surfaced, O-S6): the materialised route executes
  personas with dissent=False today (orchestrator _execute_personas), so the
  veto branch is unreachable at route level without a recorded
  dissent-sourcing mandate — not implemented speculatively (O-S8). The
  veto-shaped consensus record IS pinned deterministically by driving the
  real cluster stage (_execute_cluster) with an engine-produced veto
  consensus (real ConsensusEngine, real members, real trace engine).
- The ChorusExecutor surface fence remains INTACT (O-R9 unexercised; no O3
  authority-controlled event arose). Drift files
  (cognition/governance/arbiter.py, cognition/cluster/model.py) are read-only
  (first-contact grant still pending, §O.1). No chorais imports added (S1
  crossing freeze).

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository; no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

import pytest

from cognition.consensus.engine import ConsensusEngine
from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.contracts import (
    ClusterModel,
    ExecutionContext,
    GovernanceContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import (
    ConsensusComputationError,
    OrchestrationError,
)
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.registry.resolve import resolve_reference
from cognition.trace.model import TraceEntry

from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-o3-consensus-1"
STAGE_ID = "cognition.cli"
UNGOVERNED_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
MEMBER_IDS = ("analyst", "strategist")
CLUSTER_OUTPUT_KEYS = {
    "cluster_prompt",
    "selected_persona_id",
    "selected_output",
    "ranked_persona_ids",
}
# The first-class consensus record (O3 surface): exact key set, every field
# derived from the ConsensusResult.
CONSENSUS_RECORD_KEYS = {
    "ranked_persona_ids",
    "selected_persona_id",
    "dissent_ratio",
    "veto_triggered",
    "aggregation_mode",
    "risk_level",
}
# The consensus trace event payload (O3 surface): exact key set.
CONSENSUS_TRACE_KEYS = {
    "execution_id",
    "ranked_persona_ids",
    "selected_persona_id",
    "veto_triggered",
    "dissent_ratio",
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
    actor_reference: str = UNGOVERNED_MANIFEST_REF,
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

    Membership mirrors the route fixtures (analyst + strategist) so the
    real member resolution, fan-out and consensus aggregation are exercised.
    """
    return ClusterModel(
        cluster_id="o3_unit_cluster",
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
):
    """Execute the real pipeline over the translated (or explicit) context."""
    runtime = CognitionEngineRuntime()
    if context is None:
        context = _carriage_context(cluster)
    return runtime.execute(cluster, _resolved_members(), context)


# ---------------------------------------------------------------------------
# Engine-level helpers (O1 consensus-section precedent)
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


def _result(
    persona_id: str,
    score: float | None = None,
    *,
    confidence: float | None = 0.5,
    dissent: bool = False,
) -> PersonaExecutionResult:
    return PersonaExecutionResult(
        persona_id=persona_id,
        output_payload={"persona_id": persona_id},
        metadata={},
        confidence=confidence,
        dissent=dissent,
        trace_event_ids=(),
        score=score,
    )


def _models(*persona_ids: str) -> dict[str, PersonaModel]:
    return {
        persona_id: PersonaModel(persona_id=persona_id, version="1.0.0", cognition={}, config={})
        for persona_id in persona_ids
    }


# ---------------------------------------------------------------------------
# The first-class consensus record (engine-boundary surface)
# ---------------------------------------------------------------------------


class TestO3ConsensusSurfaceRecord:
    """The consensus record is a complete, deterministic, first-class surface."""

    def test_route_carries_the_complete_consensus_record(self) -> None:
        cluster = _unit_cluster(None)
        result = _run_unit_cluster(cluster)
        record = result.metadata["consensus"]
        # Exact key set: the surface is fully specified — no drift, no
        # incidental fields, no output content.
        assert set(record) == CONSENSUS_RECORD_KEYS
        assert set(record["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert record["selected_persona_id"] == record["ranked_persona_ids"][0]
        assert record["dissent_ratio"] == 0.0
        assert record["veto_triggered"] is False
        assert record["aggregation_mode"] == "weighted_persona"
        # Engine-default risk carriage (the final fallback of the governance
        # position): the record carries the risk level it aggregated under.
        assert record["risk_level"] == "low"
        # The record agrees with the executed output (single decision, two
        # views — no independent re-derivation).
        assert list(record["ranked_persona_ids"]) == list(
            result.output_payload["ranked_persona_ids"]
        )
        assert record["selected_persona_id"] == result.output_payload["selected_persona_id"]

    def test_record_risk_level_carries_the_governance_context(self) -> None:
        # Envelope-borne risk carriage (governance_metadata.risk_level) flows
        # into the execution context and is carried on the consensus record —
        # aggregation is governance-context-aware without expanding rights.
        cluster = _unit_cluster(None)
        context = _carriage_context(cluster, governance={"risk_level": "elevated"})
        assert context.risk_level == "elevated"
        result = _run_unit_cluster(cluster, context=context)
        assert result.metadata["consensus"]["risk_level"] == "elevated"

    def test_veto_record_preserves_ranking_and_suppresses_selection(self) -> None:
        # Dissent-sourcing posture (module docstring): route-level dissent is
        # False today, so the veto-shaped surface is pinned by driving the
        # REAL cluster stage with an engine-produced veto consensus (real
        # engine, real members, real orchestrator, real trace engine).
        runtime = CognitionEngineRuntime()
        cluster = _unit_cluster(None)
        context = _carriage_context(cluster)
        results = [
            _result("analyst@1.0.0", 0.9, dissent=True),
            _result("strategist@1.0.0", 0.8, dissent=True),
        ]
        consensus = ConsensusEngine().aggregate(
            results, _models("analyst@1.0.0", "strategist@1.0.0"), context
        )
        assert consensus.veto_triggered is True
        assert consensus.selected_persona_id is None

        cluster_output = runtime.orchestrator._execute_cluster(
            cluster, consensus, results, context
        )
        record = cluster_output.metadata["consensus"]
        assert set(record) == CONSENSUS_RECORD_KEYS
        assert record["veto_triggered"] is True
        assert record["selected_persona_id"] is None
        assert list(record["ranked_persona_ids"]) == list(consensus.ranked_persona_ids)
        assert record["ranked_persona_ids"]  # ranking survives the veto
        # The executed output carries the same suppression — one decision.
        assert cluster_output.output_payload["selected_persona_id"] is None
        assert list(cluster_output.output_payload["ranked_persona_ids"]) == list(
            consensus.ranked_persona_ids
        )
        # The cluster trace event records the suppression deterministically.
        trace = runtime.trace.finalize(context.execution_id)
        cluster_events = [e for e in trace.events if e.event_type == "cluster_executed"]
        assert len(cluster_events) == 1
        assert cluster_events[0].payload["selected_persona_id"] is None

    def test_route_and_record_agree_on_the_consensus_decision(self) -> None:
        # The delegation route (real envelope, real resolver, o1 manifest) and
        # the engine-boundary record (real pipeline, same membership) agree:
        # one consensus decision, consistently surfaced on both views.
        payload = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )["payload"]
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        result = _run_unit_cluster(_unit_cluster(None))
        record = result.metadata["consensus"]
        assert list(record["ranked_persona_ids"]) == list(
            payload["outputs"]["ranked_persona_ids"]
        )
        assert record["selected_persona_id"] == payload["outputs"]["selected_persona_id"]


# ---------------------------------------------------------------------------
# Cognition-output consensus behaviour (completing the O1 engine pins)
# ---------------------------------------------------------------------------


class TestO3CognitionOutputConsensusBehaviour:
    """ConsensusEngine behaviour over cognition outputs — the O1 gaps."""

    def test_empty_results_fail_loud(self) -> None:
        # Fan-out over zero results is a consensus computation failure, not a
        # silent empty ranking.
        with pytest.raises(ConsensusComputationError, match="No persona results to aggregate"):
            ConsensusEngine().aggregate([], _models("alpha"), _context())

    def test_confidence_fallback_when_score_absent(self) -> None:
        # Cognition outputs without a weighted score fall back to the
        # persona's confidence — ranking and the scores map agree.
        consensus = ConsensusEngine().aggregate(
            [_result("alpha", None, confidence=0.8), _result("beta", None, confidence=0.6)],
            _models("alpha", "beta"),
            _context(),
        )
        assert consensus.ranked_persona_ids == ["alpha", "beta"]
        assert consensus.scores == {"alpha": 0.8, "beta": 0.6}
        assert consensus.selected_persona_id == "alpha"

    def test_zero_fallback_when_score_and_confidence_absent(self) -> None:
        # Neither score nor confidence: the candidate scores 0.0 (engine
        # default) and equal candidates order alphabetically — deterministic.
        consensus = ConsensusEngine().aggregate(
            [
                _result("beta", None, confidence=None),
                _result("alpha", None, confidence=None),
            ],
            _models("alpha", "beta"),
            _context(),
        )
        assert consensus.ranked_persona_ids == ["alpha", "beta"]
        assert consensus.scores == {"alpha": 0.0, "beta": 0.0}
        assert consensus.selected_persona_id == "alpha"

    def test_alphabetical_tiebreak_for_identical_candidates(self) -> None:
        # Equal scores and equal dissent: persona_id breaks the tie (sort key
        # -score, dissent, persona_id) regardless of arrival order.
        consensus = ConsensusEngine().aggregate(
            [
                _result("gamma", 0.5),
                _result("alpha", 0.5),
                _result("beta", 0.5),
            ],
            _models("alpha", "beta", "gamma"),
            _context(),
        )
        assert consensus.ranked_persona_ids == ["alpha", "beta", "gamma"]

    def test_scores_map_covers_every_candidate(self) -> None:
        consensus = ConsensusEngine().aggregate(
            [_result("alpha", 0.9), _result("beta", 0.7), _result("gamma", 0.5)],
            _models("alpha", "beta", "gamma"),
            _context(),
        )
        assert set(consensus.scores) == {"alpha", "beta", "gamma"}
        assert consensus.rationale["total_candidates"] == 3
        assert consensus.rationale["dissent_count"] == 0


# ---------------------------------------------------------------------------
# Governance-compatible result aggregation
# ---------------------------------------------------------------------------


class TestO3GovernanceCompatibleAggregation:
    """Consensus aggregation composes with carriage without expanding it."""

    def test_record_coexists_with_governance_outcomes(self) -> None:
        # Authored carriage (O5 substrate): the governed cluster stamps
        # governance_outcomes AND carries the consensus record — the two
        # surfaces coexist on one execution, neither absorbing the other.
        cluster = _unit_cluster(
            {
                "governance_profile_id": "o5_authored_carriage",
                "governance_schema_version": "1.0.0",
                "execution_allowed": True,
                "forbidden_output_fields": [],
                "max_cluster_fanout": 2,
            }
        )
        result = _run_unit_cluster(cluster)
        governance = result.metadata["governance"]
        assert governance["profile_id"] == "o5_authored_carriage"
        assert governance["evaluated"] is True
        record = result.metadata["consensus"]
        assert set(record) == CONSENSUS_RECORD_KEYS
        assert record["aggregation_mode"] == "weighted_persona"

    def test_redacted_selected_output_leaves_the_record_intact(self) -> None:
        # Governance redacts the selected output (finalisation policy); the
        # consensus record still truthfully reports the decision (which
        # persona was selected) — redaction changes content, not the record.
        cluster = _unit_cluster({"redacted_fields": ["selected_output"]})
        result = _run_unit_cluster(cluster)
        assert result.output_payload["selected_output"] == "[REDACTED]"
        record = result.metadata["consensus"]
        assert set(record) == CONSENSUS_RECORD_KEYS
        assert record["selected_persona_id"] == result.output_payload["selected_persona_id"]
        assert record["selected_persona_id"] in record["ranked_persona_ids"]

    def test_record_carries_no_output_content_and_no_rights(self) -> None:
        # The surface aggregates DECISIONS, not content and not rights: no
        # output payload fields, no governance rights (the authored fan-out
        # ceiling stays admissibility configuration — O5), values are ids,
        # numbers and flags only.
        cluster = _unit_cluster(
            {
                "governance_profile_id": "o3_profile",
                "governance_schema_version": "1.0.0",
                "max_cluster_fanout": 2,
            }
        )
        result = _run_unit_cluster(cluster)
        record = result.metadata["consensus"]
        assert set(record) == CONSENSUS_RECORD_KEYS
        assert "selected_output" not in record
        assert "max_cluster_fanout" not in record
        assert all(isinstance(pid, str) for pid in record["ranked_persona_ids"])
        assert isinstance(record["dissent_ratio"], float)
        assert isinstance(record["veto_triggered"], bool)
        assert isinstance(record["aggregation_mode"], str)
        assert isinstance(record["risk_level"], str)


# ---------------------------------------------------------------------------
# Deterministic consensus execution paths
# ---------------------------------------------------------------------------


class TestO3DeterministicConsensusPaths:
    """Same inputs → same consensus outcome, on every surface."""

    def test_consensus_record_is_stable_across_fresh_pipeline_runs(self) -> None:
        cluster = _unit_cluster(None)
        first = _run_unit_cluster(cluster)
        second = _run_unit_cluster(cluster)
        assert first.metadata["consensus"] == second.metadata["consensus"]

    def test_trace_event_carries_the_selection_deterministically(self) -> None:
        # The consensus trace event is part of the surface: exact payload key
        # set, selection carried, agreeing with the record.
        result = _run_unit_cluster(_unit_cluster(None))
        events = [
            event
            for event in result.trace.events
            if isinstance(event, TraceEntry) and event.event_type == "consensus_aggregated"
        ]
        assert len(events) == 1
        payload = dict(events[0].payload)
        assert set(payload) == CONSENSUS_TRACE_KEYS
        record = result.metadata["consensus"]
        assert payload["selected_persona_id"] == record["selected_persona_id"]
        assert list(payload["ranked_persona_ids"]) == list(record["ranked_persona_ids"])
        assert payload["veto_triggered"] is False
        assert payload["dissent_ratio"] == 0.0
        assert payload["execution_id"] == result.trace.execution_id

    def test_fresh_hub_consensus_path_is_stable_end_to_end(self) -> None:
        # The §9.5 fresh-hub shape over the consensus path: identical logical
        # inputs across fresh hubs yield identical consensus decisions and an
        # identical trace hash (the consensus trace event is folded into it).
        first = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )
        second = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )
        first_outputs = first["payload"]["outputs"]
        second_outputs = second["payload"]["outputs"]
        assert first_outputs["ranked_persona_ids"] == second_outputs["ranked_persona_ids"]
        assert first_outputs["selected_persona_id"] == second_outputs["selected_persona_id"]
        assert first["trace_hash"] == second["trace_hash"]
        assert first["id"] == second["id"]

    def test_weighted_persona_is_the_sole_mechanism_and_arbitration_stays_inert(
        self,
    ) -> None:
        # O-R10 (CR-11): consensus is the only active aggregation mechanism;
        # the arbitration capability stays prohibited/inert on the route.
        result = _run_unit_cluster(_unit_cluster(None))
        assert result.metadata["consensus"]["aggregation_mode"] == "weighted_persona"
        payload = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )["payload"]
        assert payload["adjudication_outcomes"] == {}