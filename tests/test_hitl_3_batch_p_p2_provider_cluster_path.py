"""HITL-3 Batch P — P2 Provider-Backed Governed Cluster Path tests.

Authority — P-R3 Batch P Work Session 2 Authority (verbatim, session-log.md
§8.1): "P2 commencement is authorised. P2 Scope: Provider-backed governed
cluster path. Execution remains bounded by: P-S2; Batch P charter;
DECOR-X.9.1; Batch P standing constraints. No authority is granted beyond P2
by this ruling." Design-boundary rulings — P-R4 (verbatim, session-log.md
§8.2): D1 — "P-S2 covers orchestrator.py where required to implement
provider-backed governed cluster execution. Implementation shall extend the
existing authoritative pipeline and shall not create an alternative execution
pipeline. Governance, admissibility, consensus, cluster coordination, and
trace flow remain authoritative and centralised." D2 — "ChorusExecutor.execute
may carry an optional provider transport following the existing
transport-carrying precedent. Provider transport remains optional. Absence of
transport preserves the deterministic path. Presence of transport enables the
provider-backed governed route within the existing authoritative pipeline. No
CLI Mode B work is authorised. No ECOS-routed work is absorbed."

Certified-surface authority: P-S2 (A3.2 provider-path certified-surface
behaviour-change authority, DECOR.md P-S2 row), expiring with Batch P.
Anchor: DECOR-X.9.1. Scope: charter §6.2; CHARTER_EVALUATION.md §8 P2 row
(exit evidence: execution-run evidence artefacts; carriage/ceiling-preservation
evidence; refusal-semantics test evidence) and §14 (P2 commencement
authorised; PC2 is the closure target).

What changed (surface-change evidence):
- cognition/engine/orchestrator.py: the persona fan-out stage is injectable
  (`execute(..., persona_execution=None)`; default None keeps the
  deterministic fan-out byte-identical) and the provider fan-out
  (`execute_personas_via_provider`) mirrors `_execute_personas` stage-for-stage
  — shared deterministic prompt stage, provider-mediated member invocation,
  identical after-hooks/trace/result/behaviour/IO-validation stages. The
  admissibility ceiling stays inside `execute` BEFORE fan-out
  (ceilings-before-fan-out, O5).
- cognition/engine/runtime.py: the O1 cluster route gains the provider-backed
  variant (`_execute_cluster_delegation_provider`) — the SAME authoritative
  pipeline (single resolver path, O5 authored governance carriage, epistemic
  scoring, weights, consensus, cluster execution, governance evaluation,
  O-R10; D-8 echo) with a provider-mediated fan-out; the M.5.3 blanket cluster
  refusal is superseded to the M-S9 provider-routing refusal (a cluster actor
  with a transport but no runtime_metadata['provider'] still fails loudly
  BEFORE any execution).
- chorais/cli/cognition_integration.py: the shared core carries the optional
  host-owned transport across the bridge (transport-carrying precedent,
  PersonaExecutor._invoke_cognition_delegation). No CLI Mode B work (D2): the
  command handlers construct no transports.
- chorais/runtime/chorus_executor.py: execute() carries the optional provider
  transport (P-R4 D2); absence preserves the P1 deterministic path.

Pinned here: golden end-to-end provider-backed governed cluster execution
through the ChorusExecutor surface (declare → route → fan-out → coordinate →
forward); artefact auditability (member identity via signal.metadata.persona_id,
structured prompt carriage, verbatim parameters, D-8 replay echo, wall-clock
exclusion); ceilings-before-fan-out on the provider route (envelope-borne
max_cluster_fanout; zero transport calls on refusal); governance carriage
(forbidden_output_fields honoured); refusal semantics both ways (no routing +
transport on the cluster route and on the persona route); the persona
provider path (Batch M M.5.3) unchanged; the deterministic route unchanged
without a transport; payload determinism; and one live provider crossing per
the N1 precedent (skipped stays skipped — PR4 discipline).

Deterministic only (except the live gate): stdlib-scope and path: resolution
from the checked-out repository; no fixture writes at test time.
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path
from typing import Any, Mapping

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.exceptions import OrchestrationError
from cognition.engine.runtime import CognitionEngineRuntime

from chorais.cli.cognition_integration import CLI_STAGE_ID, DEFAULT_PERSONA_REFERENCE
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.chorus_executor import ChorusExecutor
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-p2-provider-cluster-1"
STAGE_ID = CLI_STAGE_ID
CLUSTER_REF = "path:tests/fixtures/hitl_3/batch_p/p2-provider-cluster-manifest.json"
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

# Live provider (N1 precedent: AC-1 posture — remote, never localhost; Batch
# M §21.7). Unreachability skips the live gate; skipped stays skipped (PR4).
LIVE_ENDPOINT = "http://192.168.68.86:11434"
LIVE_MODEL = "gemma4:12b"
LIVE_EXECUTION_ID = "exec-p2-live-cluster-1"


# ---------------------------------------------------------------------------
# Harness — mirrors the CLI delegation core and the P1/O1 test patterns
# ---------------------------------------------------------------------------


def _identity(
    actor_reference: str,
    actor_type: str,
    provider: str = "",
    execution_id: str = EXECUTION_ID,
) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": provider},
        delegation_counter=1,
    )


def _request(
    actor_reference: str = CLUSTER_REF,
    actor_type: ActorType = ActorType.CLUSTER,
    *,
    execution_id: str = EXECUTION_ID,
    provider: str = "fixture",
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
            "provider": provider,
            "delegation_counter": 1,
            "delegation_identity": _identity(
                actor_reference, actor_type.value, provider, execution_id
            ),
        },
        governance_metadata=dict(governance) if governance else {},
        memory_references=(),
        execution_parameters={"requested_provider": provider},
    )


def _envelope(request: DelegationRequest | None = None, **kwargs: Any) -> dict[str, Any]:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2)."""
    request = request if request is not None else _request(**kwargs)
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


def _surface_execute(**kwargs: Any) -> tuple[Any, Mapping[str, Any]]:
    params: dict[str, Any] = {
        "query": QUERY,
        "actor_reference": CLUSTER_REF,
        "execution_id": EXECUTION_ID,
        "repo_root": REPO_ROOT,
    }
    params.update(kwargs)
    return ChorusExecutor().execute(**params)


def _stub_transport(calls: list[Mapping[str, Any]]) -> Any:
    """Host-owned fixture transport: member-distinct provider outputs."""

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


# ---------------------------------------------------------------------------
# The provider-backed governed route (positive surface-change evidence)
# ---------------------------------------------------------------------------


class TestP2ProviderBackedGovernedRoute:
    """Cluster actors with a transport and provider routing execute governed."""

    def test_provider_backed_cluster_route_executes_end_to_end(self) -> None:
        # Golden evidence for CHARTER_EVALUATION.md §9 PC2: one provider-backed,
        # governance-carried cluster execution demonstrated end-to-end through
        # the unfenced surface (declare → route → fan-out → coordinate →
        # forward), inside the existing authoritative pipeline (P-R4 D1).
        calls: list[Mapping[str, Any]] = []
        response, response_envelope = _surface_execute(
            provider="fixture", provider_transport=_stub_transport(calls)
        )

        assert response_envelope["envelope_kind"] == "delegation"
        assert response_envelope["envelope_type"] == "delegation.response"
        payload = response_envelope["payload"]
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["actor_reference"] == CLUSTER_REF
        # Real fan-out over the fixture cluster's declared membership; the
        # cluster output contract is unchanged.
        outputs = payload["outputs"]
        assert set(outputs) == CLUSTER_OUTPUT_KEYS
        assert set(outputs["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert outputs["selected_persona_id"] == outputs["ranked_persona_ids"][0]
        selected = outputs["selected_persona_id"]
        # The selected output is the provider-mediated member payload —
        # provider text and provider block, not the prompt-level stub.
        assert isinstance(outputs["selected_output"], Mapping)
        assert outputs["selected_output"]["persona_id"] == selected
        assert outputs["selected_output"]["output"] == f"PROVIDER_EXECUTED:{selected}"
        assert outputs["selected_output"]["provider"] == {
            "provider_name": "fixture",
            "model_name": "fixture-model",
            "metadata": {"fixture": True},
        }
        # The persona IO contract (required_output_fields) holds on both
        # fan-outs: the provider payload extends the deterministic base
        # (persona_id / prompt / input_payload) with the provider surfaces.
        assert {"persona_id", "prompt", "input_payload"} <= set(outputs["selected_output"])
        assert outputs["selected_output"]["input_payload"] == {
            "query": QUERY,
            "memory_references": [],
        }
        # The cluster prompt carries the provider payloads verbatim into the
        # candidates (auditable coordination; ClusterPromptBuilder carriage).
        cluster_prompt = outputs["cluster_prompt"]
        assert isinstance(cluster_prompt, Mapping)
        assert cluster_prompt["prompt_type"] == "cluster"
        assert cluster_prompt["cluster"]["cluster_id"] == "p2_provider_cluster"
        candidates = {
            candidate["persona_id"]: candidate for candidate in cluster_prompt["candidates"]
        }
        assert set(candidates) == set(MEMBER_IDS)
        for persona_id, candidate in candidates.items():
            assert candidate["output_payload"]["output"] == (
                f"PROVIDER_EXECUTED:{persona_id}"
            )
            assert candidate["metadata"]["provider"]["provider_name"] == "fixture"
        # The route finalises a real deterministic trace carried as a string
        # trace reference (permissive trace ruling, tech lead 2026-09-29).
        assert len(payload["traces"]) == 1
        assert isinstance(payload["traces"][0], str)
        assert payload["traces"][0]
        # Governance evaluation with the default profile; adjudication stays
        # inert (O-R10: consensus precedes arbitration).
        assert payload["governance_outcomes"] == GOVERNANCE_OUTCOMES
        assert payload["adjudication_outcomes"] == {}
        # D-8: identity computed Chorais-side with the provider routing as an
        # execution parameter; the facade echoes it verbatim.
        expected_identity = _identity(CLUSTER_REF, "cluster", "fixture")
        assert payload["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": expected_identity,
        }
        assert response_envelope["id"] == f"delegation-response-{expected_identity}"
        # The response object is dematerialised through the loud validator.
        assert response.execution_id == EXECUTION_ID
        assert response.actor_reference == CLUSTER_REF
        # One provider invocation per member; nothing more.
        assert len(calls) == 2

    def test_provider_artefacts_are_auditable_and_member_distinct(self) -> None:
        # The engine assembles each member's M.5.2 provider request artefact
        # (capability construction, DP-1); the host transport executes under
        # its own authority. Member identity rides signal.metadata.persona_id
        # via artefact reuse — no artefact contract expansion.
        calls: list[Mapping[str, Any]] = []
        _surface_execute(provider="fixture", provider_transport=_stub_transport(calls))

        assert len(calls) == 2
        artefacts = {artefact["signal"]["metadata"]["persona_id"]: artefact for artefact in calls}
        assert set(artefacts) == set(MEMBER_IDS)
        for persona_id, artefact in artefacts.items():
            assert artefact["provider_name"] == "fixture"
            assert artefact["model_name"] is None  # no model routing declared
            # The resolved stdlib member version (stdlib.ir materialises
            # "analyst"/"strategist" at version "1.0").
            assert artefact["signal"]["metadata"]["version"] == "1.0"
            assert artefact["signal"]["metadata"]["projection"] == {
                "builder": "PersonaPromptBuilder",
                "renderer": "render_text_prompt",
            }
            # The rendered signal is the projected structured prompt; the
            # structured prompt itself stays auditable in metadata (the
            # builder -> projection chain).
            assert isinstance(artefact["signal"]["text"], str)
            assert artefact["signal"]["text"]
            assert isinstance(artefact["metadata"]["prompt"], Mapping)
            # D-8 wall-clock exclusion: the artefact carries no timestamp; the
            # host assigns it at materialisation.
            assert artefact["signal"]["timestamp"] is None
            # Canonical task input verbatim; host parameters propagated
            # verbatim; routing from the delegation contract.
            assert artefact["metadata"]["query"] == QUERY
            assert artefact["metadata"]["actor_reference"] == CLUSTER_REF
            assert artefact["metadata"]["actor_type"] == "cluster"
            assert artefact["metadata"]["routing"] == {"provider": "fixture"}
            assert artefact["parameters"] == {"requested_provider": "fixture"}
            assert artefact["metadata"]["replay_metadata"] == {
                "delegation_counter": 1,
                "delegation_identity": _identity(CLUSTER_REF, "cluster", "fixture"),
            }
            # N2 posture: the CLI ingress carries no governance envelope; the
            # artefact records the empty contract explicitly.
            assert artefact["metadata"]["governance"]["governance_contract"] == {}

    def test_provider_route_enforces_ceiling_before_fan_out(self) -> None:
        # Ceilings-before-fan-out (Batch O O5) is preserved on the provider
        # route: the envelope-borne max_cluster_fanout right is enforced
        # inside execute() BEFORE the injected fan-out stage runs — zero
        # provider invocations on refusal (a ceiling is an admissibility
        # gate, not a post-hoc observation).
        calls: list[Mapping[str, Any]] = []
        envelope = _envelope(
            _request(governance={"governance_contract": {"max_cluster_fanout": 1}})
        )
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute_delegation(
                envelope, repo_root=REPO_ROOT, provider_transport=_stub_transport(calls)
            )
        cause = str(excinfo.value.__cause__)
        assert "p2_provider_cluster@1.0.0" in cause
        assert "fan-out 2" in cause
        assert "ceiling 1" in cause
        assert "context.governance.rights" in cause
        assert calls == []

    def test_provider_route_preserves_governance_carriage(self) -> None:
        # Governance carriage (forbidden_output_fields) is honoured on the
        # provider route: the rights check fires on the cluster output after
        # the full authoritative pipeline (fan-out included — the transport
        # WAS called; the violation is still loud and the response is
        # withheld).
        calls: list[Mapping[str, Any]] = []
        envelope = _envelope(
            _request(
                governance={
                    "governance_contract": {"forbidden_output_fields": ["selected_persona_id"]}
                }
            )
        )
        with pytest.raises(
            OrchestrationError, match="Cognition runtime execute failed"
        ) as excinfo:
            CognitionEngineRuntime().execute_delegation(
                envelope, repo_root=REPO_ROOT, provider_transport=_stub_transport(calls)
            )
        cause = excinfo.value.__cause__
        assert cause is not None
        assert "Governance violation on output field 'selected_persona_id'" in str(cause)
        assert len(calls) == 2

    def test_provider_route_payload_is_deterministic(self) -> None:
        # Identical inputs yield identical response payloads, trace references
        # and envelope ids (created_at is the only wall-clock field and lives
        # at the envelope level, outside the payload).
        first_calls: list[Mapping[str, Any]] = []
        second_calls: list[Mapping[str, Any]] = []
        first = _surface_execute(
            provider="fixture", provider_transport=_stub_transport(first_calls)
        )
        second = _surface_execute(
            provider="fixture", provider_transport=_stub_transport(second_calls)
        )
        assert first[1]["payload"] == second[1]["payload"]
        assert first[1]["trace_hash"] == second[1]["trace_hash"]
        assert first[1]["id"] == second[1]["id"]


# ---------------------------------------------------------------------------
# Refusal semantics (loud, before any execution) and unchanged routes
# ---------------------------------------------------------------------------


class TestP2RefusalSemanticsAndUnchangedRoutes:
    """Provider routing is required; absence of transport changes nothing."""

    def test_cluster_route_refused_without_provider_routing(self) -> None:
        # P-S2/A3.2 boundary (amended M.5.3): a cluster actor with a host
        # transport but NO provider routing (provider: "") still fails loudly
        # BEFORE any execution — the M-S9 routing message, shared with the
        # M.5.2 request-assembly path. The transport is never invoked.
        calls: list[Mapping[str, Any]] = []
        with pytest.raises(
            ValueError, match="delegated request carries no provider routing"
        ):
            _surface_execute(provider="", provider_transport=_stub_transport(calls))
        assert calls == []

    def test_persona_route_refused_without_provider_routing(self) -> None:
        # The persona provider path keeps the same routing requirement
        # (M.5.3/M-S9): _assemble_provider_request_artefact is shared, so the
        # P2 changes keep the persona-side refusal byte-identical.
        calls: list[Mapping[str, Any]] = []
        envelope = _envelope(
            _request(
                actor_reference=DEFAULT_PERSONA_REFERENCE,
                actor_type=ActorType.PERSONA,
                provider="",
            )
        )
        with pytest.raises(
            ValueError, match="delegated request carries no provider routing"
        ):
            CognitionEngineRuntime().execute_delegation(
                envelope, repo_root=REPO_ROOT, provider_transport=_stub_transport(calls)
            )
        assert calls == []

    def test_persona_provider_path_unchanged(self) -> None:
        # The M.5.3 provider-backed delegated persona path (Batch M) is
        # untouched by P2: same outputs shape, no engine traces, no governance
        # outcomes on the provider-mediated response.
        calls: list[Mapping[str, Any]] = []
        envelope = _envelope(
            _request(
                actor_reference=DEFAULT_PERSONA_REFERENCE, actor_type=ActorType.PERSONA
            )
        )
        response_envelope = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT, provider_transport=_stub_transport(calls)
        )
        payload = response_envelope["payload"]
        assert payload["outputs"] == {
            "output": "PROVIDER_EXECUTED:analyst",
            "provider": {
                "provider_name": "fixture",
                "model_name": "fixture-model",
                "metadata": {"fixture": True},
            },
        }
        assert payload["traces"] == []
        assert payload["governance_outcomes"] == {}
        assert payload["adjudication_outcomes"] == {}
        assert payload["memory_outputs"] == []
        assert len(calls) == 1

    def test_deterministic_cluster_route_unchanged_without_transport(self) -> None:
        # P-R4 D2: absence of transport preserves the deterministic path —
        # the P1 surface behaviour is unchanged byte-for-byte (the route stays
        # prompt-level deterministic; member payloads keep the prompt-level
        # stub shape and carry no provider block).
        response, response_envelope = _surface_execute()
        payload = response_envelope["payload"]
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        assert set(payload["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)
        assert isinstance(payload["outputs"]["selected_output"], Mapping)
        assert "prompt" in payload["outputs"]["selected_output"]
        assert "output" not in payload["outputs"]["selected_output"]
        assert "provider" not in payload["outputs"]["selected_output"]
        assert len(payload["traces"]) == 1
        assert payload["governance_outcomes"] == GOVERNANCE_OUTCOMES
        assert payload["adjudication_outcomes"] == {}
        assert response.execution_id == EXECUTION_ID


# ---------------------------------------------------------------------------
# Live provider crossing (N1 precedent; PR4 — skipped stays skipped)
# ---------------------------------------------------------------------------


def _remote_reachable() -> bool:
    try:
        with urllib.request.urlopen(f"{LIVE_ENDPOINT}/api/tags", timeout=5) as response:
            return getattr(response, "status", 200) == 200
    except Exception:
        return False


def _live_transport(artefact: Mapping[str, Any]) -> dict[str, Any]:
    """Host-owned live transport: one real Ollama generation per artefact.

    Wire pattern mirrors the ratified N1/M.5.3 body (stream False, think
    False, bounded num_predict). The engine artefact carries signal.text
    (the rendered structured prompt); the host assigns the wall-clock
    timestamp by executing now.
    """
    body = json.dumps(
        {
            "model": artefact.get("model_name") or LIVE_MODEL,
            "prompt": artefact["signal"]["text"],
            "stream": False,
            "think": False,
            "options": {"num_predict": 256},
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{LIVE_ENDPOINT}/api/generate",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return {
        "provider_name": "ollama",
        "model_name": LIVE_MODEL,
        "output_text": str(payload.get("response", "")),
        "metadata": {
            "done_reason": payload.get("done_reason"),
            "prompt_eval_count": payload.get("prompt_eval_count"),
            "eval_count": payload.get("eval_count"),
        },
    }


@pytest.mark.skipif(
    not _remote_reachable(),
    reason=(
        "remote Ollama endpoint unreachable at validation time — live crossing "
        "not executed; evidence gap disclosed in the structured evidence "
        "artefact, never fabricated (evidence-over-momentum, execution-model §1; "
        "risk PR4: skipped stays skipped, never recorded as passed)"
    ),
)
class TestP2LiveProviderCrossing:
    def test_live_provider_backed_cluster_crossing_real_ollama(self) -> None:
        # One real provider-backed, governance-carried cluster crossing
        # against the live endpoint: two real member generations through the
        # same authoritative pipeline (declare → route → fan-out → coordinate
        # → forward).
        response, response_envelope = _surface_execute(
            execution_id=LIVE_EXECUTION_ID,
            provider="ollama",
            provider_transport=_live_transport,
        )
        assert response_envelope["envelope_type"] == "delegation.response"
        payload = response_envelope["payload"]
        assert payload["execution_id"] == LIVE_EXECUTION_ID
        assert set(payload["outputs"]) == CLUSTER_OUTPUT_KEYS
        selected = payload["outputs"]["selected_persona_id"]
        assert selected in payload["outputs"]["ranked_persona_ids"]
        assert set(payload["outputs"]["ranked_persona_ids"]) == set(MEMBER_IDS)
        # Real model-mediated output: non-empty, provider-attributed, not a
        # stub marker (fidelity evidence, N1 posture).
        assert isinstance(payload["outputs"]["selected_output"], Mapping)
        assert payload["outputs"]["selected_output"]["persona_id"] == selected
        assert isinstance(payload["outputs"]["selected_output"]["output"], str)
        assert payload["outputs"]["selected_output"]["output"].strip()
        assert "PROVIDER_EXECUTED" not in payload["outputs"]["selected_output"]["output"]
        provider_block = payload["outputs"]["selected_output"]["provider"]
        assert provider_block["provider_name"] == "ollama"
        assert provider_block["model_name"] == LIVE_MODEL
        # Governed and traced like any cluster execution.
        assert len(payload["traces"]) == 1
        assert isinstance(payload["traces"][0], str) and payload["traces"][0]
        assert payload["governance_outcomes"] == GOVERNANCE_OUTCOMES
        assert payload["adjudication_outcomes"] == {}
        assert response.execution_id == LIVE_EXECUTION_ID