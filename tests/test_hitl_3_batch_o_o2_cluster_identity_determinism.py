"""HITL-3 Batch O — O2 Cluster Actor Identity & Determinism tests.

Authority (verbatim record, Batch O session-log.md §O.5): O2 Execution
Continuation (figurativelycthulhu, Tech Lead, 2026-10-08) — O1 accepted as
complete; "Proceed to: O2 / Cluster Actor Identity & Determinism / under the
approved work-stream ordering. / O-R9 remains available but unexercised. /
O-R10 remains binding: / Consensus precedes arbitration." O-R11 ordering:
O4 → O1 → O2 → O5 → O3 (O6 the execution-testing gate). ADR-RX-01 remains
paused.

Mandate: Batch N SUCCESSOR_INPUTS §4 capability-gap item 11 (cluster-actor
identity/determinism semantics) → CHARTER_EVALUATION.md §7 row 11 (ADOPT →
O2) / §8 ("O2 — Cluster Actor Identity & Determinism | APPROVED");
cluster-materialisation-foundations.md §6 step 5 L160 (extend the Batch M
§16.25.3 delegation-identity lifecycle — identity computation, stable-context
hashing, replay non-re-delegation guarantees — to cluster actors; the
cluster-specific identity work was explicitly deferred by Batch M §16.25.2)
and §7 D6-E L175; closure criterion C2 ("Cluster-actor identity/determinism
semantics implemented; replay guarantees stated or explicitly excluded").

Posture (O2 scope only — declared): ZERO production mutation. The D-8
lifecycle mechanics were already materialised for cluster actors by O4/O1:
the ratified §9.1 identity register is actor-type-parameterised
(compute_delegation_identity), the cluster route echoes the Chorais-assigned
counter and identity verbatim (never re-derived — S1 crossing freeze), the
envelope ids derive from the identity on both sides of the bridge, and the
authoritative dematerialisation validation rejects replay drift loudly. What
Batch M §16.25.2 deferred and O2 delivers is the cluster-specific SEMANTICS
work: define the semantics, state the replay guarantees, record their
exclusion, and pin all of it deterministically. The ChorusExecutor surface
fence remains INTACT (O-R9 not exercised). Consensus stays the only active
aggregation mechanism on the cluster route (O-R10); arbitration stays inert.

Recorded semantics (pinned below; authoritative prose in
tests/results/HITL-3/Batch-O/o2-cluster-identity-determinism-evidence.json
and session-log.md §O.5):

- Identity register: the ratified D-8 §9.1 stable-field list applies
  unchanged to cluster actors (actor_type="cluster"); the register is NOT
  amended by Batch O.
- Discrimination: actor_type separates cluster identities from persona
  identities; actor_reference and the delegation counter discriminate
  repeats; identical logical inputs yield identical identities.
- Counter: one cluster delegation carries ONE Chorais-assigned delegation
  identity (per DR-1 the counter scope is per scena execution); the
  orchestrator fan-out is internal to the single delegated execution and
  mints no per-member delegation identities.
- Determinism seed: carriage-only on the engine context (defaults to the
  execution_id; no engine consumer today — the cluster pipeline is
  prompt-level deterministic by construction); the seed is not an identity
  input (runtime_metadata is deliberately outside the §9.1 register).
- Fresh-hub stability: §9.5 guard extended to cluster delegations —
  identical logical inputs across fresh hubs yield identical identities,
  envelope ids, payloads and trace hashes.
- Replay guarantees STATED (D-7 extension): a recorded cluster delegation
  artefact is locatable by recomputed identity and consumable through the
  authoritative dematerialisation validation with the bridge booby-trapped
  shut (no re-delegation); replay drift fails loudly.
- Replay exclusion RECORDED: identity is REFERENCE-scoped, not
  definition-content-scoped — content drift under a constant reference
  (e.g. an edited path: manifest) is not discriminated by identity. The
  mechanical evidence is the register pin (no content input exists in the
  ratified §9.1 list). Surfaced per O-S6; amending the ratified register is
  a ratified-surface mutation outside Batch O authority.

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository; no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Mapping

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.registry.resolve import resolve_reference

from chorais.cli.cognition_integration import run_cognition_delegation
from chorais.natos.execution_identity import (
    DELEGATION_IDENTITY_INPUTS,
    compute_delegation_identity,
)
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Summarise the incident cluster positions"
EXECUTION_ID = "exec-o2-identity-1"
STAGE_ID = "cognition.cli"
MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
RELOCATED_REF = "path:tests/fixtures/hitl_3/batch_o/o2-relocated-manifest.json"
GHOST_MANIFEST_REF = (
    "path:tests/fixtures/hitl_3/batch_o/o1-unresolvable-member-manifest.json"
)

# The ratified D-8 §9.1 stable-field register (Batch M S4, DR-1 2026-09-29).
RATIFIED_REGISTER = (
    "actor_reference",
    "actor_type",
    "context_values",
    "delegation_counter",
    "execution_id",
    "execution_parameters",
    "stage_id",
)


# ---------------------------------------------------------------------------
# Envelope harness — mirrors the CLI delegation core (run_cognition_delegation)
# ---------------------------------------------------------------------------


def _identity(
    actor_reference: str,
    actor_type: ActorType,
    *,
    execution_id: str = EXECUTION_ID,
    counter: int = 1,
) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type.value,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": ""},
        delegation_counter=counter,
    )


def _request(
    actor_reference: str = MANIFEST_REF,
    actor_type: ActorType = ActorType.CLUSTER,
    *,
    execution_id: str = EXECUTION_ID,
    counter: int = 1,
    runtime_metadata_extras: Mapping[str, Any] | None = None,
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
            "delegation_counter": counter,
            "delegation_identity": _identity(
                actor_reference, actor_type, execution_id=execution_id, counter=counter
            ),
            **(dict(runtime_metadata_extras) if runtime_metadata_extras else {}),
        },
        governance_metadata={},
        memory_references=(),
        execution_parameters={"requested_provider": ""},
    )


def _envelope(request: DelegationRequest | None = None, **kwargs: Any) -> dict[str, Any]:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2)."""
    request = request if request is not None else _request(**kwargs)
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


# ---------------------------------------------------------------------------
# Identity semantics — the ratified register applied to cluster actors
# ---------------------------------------------------------------------------


class TestO2IdentitySemantics:
    """The ratified D-8 register governs cluster-actor identities unchanged."""

    def test_identity_register_is_the_ratified_input_list(self) -> None:
        # Mechanical anchor for every statement below: the register admits NO
        # definition-content input, so identity is reference-scoped by
        # construction (the recorded replay exclusion's evidence).
        assert DELEGATION_IDENTITY_INPUTS == RATIFIED_REGISTER

    def test_cluster_identity_differs_from_persona_identity(self) -> None:
        # actor_type participates in the register: the same reference under
        # the two actor types mints different identities (a cluster actor is
        # never identity-collapsible with a persona actor).
        cluster = _identity(MANIFEST_REF, ActorType.CLUSTER)
        persona = _identity(MANIFEST_REF, ActorType.PERSONA)
        assert cluster != persona
        assert cluster == _identity(MANIFEST_REF, ActorType.CLUSTER)

    def test_cluster_identity_discriminates_reference_and_counter(self) -> None:
        base = _identity(MANIFEST_REF, ActorType.CLUSTER)
        # A different actor reference mints a different identity ...
        assert base != _identity(RELOCATED_REF, ActorType.CLUSTER)
        # ... and a repeat delegation within one execution is discriminated
        # by the Chorais-assigned counter (DR-1: per-execution ordinal).
        assert base != _identity(MANIFEST_REF, ActorType.CLUSTER, counter=2)

    def test_cluster_identity_stable_under_identical_logical_inputs(self) -> None:
        # Pure-function stability: recomputation never drifts (the identity
        # owner owns no hidden state).
        first = _identity(MANIFEST_REF, ActorType.CLUSTER)
        assert first == _identity(MANIFEST_REF, ActorType.CLUSTER)
        assert first == _identity(MANIFEST_REF, ActorType.CLUSTER)

    def test_relocated_reference_with_same_cluster_id_mints_new_identity(
        self,
    ) -> None:
        # The relocated fixture carries the SAME cluster_id at a DIFFERENT
        # path with DIFFERENT membership: the identity follows the actor
        # REFERENCE — not the cluster_id, not the definition content.
        assert _identity(RELOCATED_REF, ActorType.CLUSTER) != _identity(
            MANIFEST_REF, ActorType.CLUSTER
        )
        resolved = resolve_reference(
            kind="cluster", reference=RELOCATED_REF, repo_root=REPO_ROOT
        )
        assert resolved.cluster_id == "o1_probe_cluster"
        assert list(resolved.persona_ids) == ["analyst@1.0.0"]


# ---------------------------------------------------------------------------
# §9.5 fresh-hub guard, extended to cluster delegations (integrated)
# ---------------------------------------------------------------------------


class TestO2FreshHubStability:
    """Identical logical inputs across fresh hubs are identity-stable."""

    def test_identity_and_envelope_ids_stable_across_fresh_hubs(self) -> None:
        # Each call builds its own fresh runtime hub (the CLI core's
        # runtime_hub=None default) — the §9.5 two-fresh-hubs shape, over the
        # REAL CLI core, REAL resolver and REAL orchestrator pipeline.
        first = run_cognition_delegation(
            query=QUERY,
            actor_reference=MANIFEST_REF,
            actor_type="cluster",
            execution_id=EXECUTION_ID,
            repo_root=REPO_ROOT,
        )
        second = run_cognition_delegation(
            query=QUERY,
            actor_reference=MANIFEST_REF,
            actor_type="cluster",
            execution_id=EXECUTION_ID,
            repo_root=REPO_ROOT,
        )
        assert first[0].outputs == second[0].outputs
        first_envelope, second_envelope = first[1], second[1]
        assert first_envelope["payload"] == second_envelope["payload"]
        assert first_envelope["trace_hash"] == second_envelope["trace_hash"]
        assert first_envelope["id"] == second_envelope["id"]
        identity = _identity(MANIFEST_REF, ActorType.CLUSTER)
        assert first_envelope["payload"]["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": identity,
        }
        assert first_envelope["id"] == f"delegation-response-{identity}"
        # created_at is the only wall-clock field and lives at the envelope
        # level, outside the payload — excluded from every assertion above.
        assert "created_at" not in first_envelope["payload"]


# ---------------------------------------------------------------------------
# D-7 replay guarantee, stated and pinned for cluster actors
# ---------------------------------------------------------------------------


class TestO2ReplayGuarantee:
    """A recorded cluster artefact replays without re-delegation."""

    def test_recorded_cluster_artefact_consumed_without_redelegation(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        request_envelope = _envelope()
        response_envelope = CognitionEngineRuntime().execute_delegation(
            request_envelope, repo_root=REPO_ROOT
        )
        recorded_request = DelegationRequest.from_dict(request_envelope["payload"])

        def _boom(*args: Any, **kwargs: Any) -> Any:
            raise AssertionError("replay must not re-delegate")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _boom
        )
        consumed = PersonaExecutor._dematerialise_delegation_response(
            response_envelope, recorded_request
        )
        assert consumed.execution_id == recorded_request.execution_id
        assert consumed.actor_reference == recorded_request.actor_reference
        assert consumed.replay_metadata["delegation_counter"] == 1
        assert (
            consumed.replay_metadata["delegation_identity"]
            == recorded_request.runtime_metadata["delegation_identity"]
        )

    def test_recorded_cluster_artefact_locatable_by_recomputed_identity(
        self,
    ) -> None:
        # Identity-stable lookup (design §10): identical logical inputs ⇒
        # identical identity ⇒ the artefact recorded from one run is the
        # artefact a replay of that run resolves.
        request_envelope = _envelope()
        payload = request_envelope["payload"]
        recomputed = compute_delegation_identity(
            execution_id=payload["execution_id"],
            stage_id=payload["stage_id"],
            actor_reference=payload["actor_reference"],
            actor_type=payload["actor_type"],
            context_values=payload["context"],
            execution_parameters=payload["execution_parameters"],
            delegation_counter=payload["runtime_metadata"]["delegation_counter"],
        )
        assert recomputed == payload["runtime_metadata"]["delegation_identity"]
        assert request_envelope["id"] == f"delegation-request-{recomputed}"

    def test_dematerialisation_rejects_replay_drift(self) -> None:
        # The authoritative validation is actor-agnostic: a tampered cluster
        # replay_metadata fails loudly (the echo is never re-derived).
        request = _request()
        response_envelope = CognitionEngineRuntime().execute_delegation(
            _envelope(request), repo_root=REPO_ROOT
        )
        tampered = copy.deepcopy(response_envelope)
        tampered["payload"]["replay_metadata"]["delegation_identity"] = "0" * 64
        with pytest.raises(ValueError, match="replay drift"):
            PersonaExecutor._dematerialise_delegation_response(tampered, request)


# ---------------------------------------------------------------------------
# Fan-out identity semantics — one delegation, one identity
# ---------------------------------------------------------------------------


class TestO2FanoutIdentitySemantics:
    """The orchestrator fan-out mints no per-member delegation identities."""

    def test_cluster_fanout_carries_exactly_one_delegation_identity(self) -> None:
        # One cluster delegation over two members: the response echoes the
        # single Chorais-assigned pair, and the identity occurs exactly once
        # in the serialised payload (fan-out is internal to the one delegated
        # execution — no per-member identity minting).
        payload = CognitionEngineRuntime().execute_delegation(
            _envelope(), repo_root=REPO_ROOT
        )["payload"]
        identity = _identity(MANIFEST_REF, ActorType.CLUSTER)
        assert payload["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": identity,
        }
        assert len(payload["outputs"]["ranked_persona_ids"]) == 2
        assert json.dumps(payload, sort_keys=True).count(identity) == 1

    def test_bridge_echoes_a_second_counter_without_rederivation(self) -> None:
        # The engine echoes whatever Chorais-assigned pair the request
        # carries — a repeat delegation (counter 2) under the same execution
        # is echoed verbatim, never recomputed (S1 crossing freeze).
        payload = CognitionEngineRuntime().execute_delegation(
            _envelope(counter=2), repo_root=REPO_ROOT
        )["payload"]
        assert payload["replay_metadata"] == {
            "delegation_counter": 2,
            "delegation_identity": _identity(MANIFEST_REF, ActorType.CLUSTER, counter=2),
        }
        assert payload["replay_metadata"]["delegation_identity"] != _identity(
            MANIFEST_REF, ActorType.CLUSTER
        )


# ---------------------------------------------------------------------------
# Determinism-seed semantics — carriage, not identity, not pipeline input
# ---------------------------------------------------------------------------


class TestO2DeterminismSeedSemantics:
    """The determinism seed is context carriage; the pipeline is deterministic by construction."""

    def test_determinism_seed_defaults_to_execution_id(self) -> None:
        context = CognitionEngineRuntime._delegation_execution_context(_request())
        assert context.determinism_seed == EXECUTION_ID

    def test_supplied_determinism_seed_is_carried_into_engine_context(self) -> None:
        request = _request(runtime_metadata_extras={"determinism_seed": "seed-o2-alpha"})
        context = CognitionEngineRuntime._delegation_execution_context(request)
        assert context.determinism_seed == "seed-o2-alpha"

    def test_seed_is_carriage_not_identity_or_pipeline_input(self) -> None:
        # runtime_metadata is deliberately outside the ratified §9.1 register:
        # supplying different seeds mints the SAME identity (the seed is not
        # an identity input) and produces IDENTICAL response payloads (no
        # engine consumer today — the cluster pipeline is prompt-level
        # deterministic by construction). Recorded as O2 semantics; a future
        # seed consumer would supersede this pin under recorded authority.
        seeded_a = _envelope(runtime_metadata_extras={"determinism_seed": "seed-o2-alpha"})
        seeded_b = _envelope(runtime_metadata_extras={"determinism_seed": "seed-o2-beta"})
        identity = _identity(MANIFEST_REF, ActorType.CLUSTER)
        # Two requests differing ONLY in the supplied seed carry the SAME
        # identity: seed variation mints no new identities.
        assert seeded_a["payload"]["runtime_metadata"]["delegation_identity"] == identity
        assert seeded_b["payload"]["runtime_metadata"]["delegation_identity"] == identity
        first = CognitionEngineRuntime().execute_delegation(seeded_a, repo_root=REPO_ROOT)
        second = CognitionEngineRuntime().execute_delegation(seeded_b, repo_root=REPO_ROOT)
        assert first["payload"] == second["payload"]
        assert first["id"] == second["id"]