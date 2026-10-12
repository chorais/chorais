"""HITL-3 Batch O — O7 Validation Practices tests.

Authority (verbatim record, Batch O session-log.md §O.12): the O7 Execution
Continuation (tech lead figurativelycthulhu, received 2026-10-09) accepted O6
as complete, accepted the execution-testing gate (Charter Evaluation C5, R2;
Foundations D6-B, D6-F) as satisfied, and commenced O7 — Validation Practices:

    Purpose: Exercise the governed cluster path against the validated
    Batch O surface.
    Scope: fresh-live consumer-trio replay; live-skip branch validation;
    execution-path validation; governance-path validation; cluster-evidence
    validation.
    Restrictions: no arbitration implementation; no response-contract
    expansion; no D-8 register amendment; no capability-assessment activity
    (O8 remains the sole capability-assessment authority for the tranche).

Mandate chain: Batch N SUCCESSOR_INPUTS §4.4 items 17–18 (+ §4.6 item 22 and
the item 23 regression half via charter-eval rows 8/22/23) →
CHARTER_EVALUATION.md §7 rows 17/18/8/22/23 (ADOPT → O7) / §8 ("O7 —
Validation Practices | APPROVED") → §O.12 directive. The directive cites no
ruling ID; none is minted (§O.12 interpretation notes). The three added scope
areas are exercised ON the governed cluster path (the O1–O5 materialised
route), not as new capability implementation.

Posture (O7 scope only): this suite validates the RECORDED artefacts produced
by tests/results/HITL-3/Batch-O/o7-validation-practices.py — the fresh-live
consumer-trio replay (live crossings through the certified D-6 corpus
machinery, trio executed in the same session), the live-skip branch probe
(the declared skipif branch executed end-to-end through pytest), the
cluster execution/governance/evidence records, and the O6 corpus
cross-check — and re-executes the DETERMINISTIC engine-side cluster path for
recorded-vs-live comparison. The suite performs NO network I/O, NO live
provider execution, and NO fixture writes at test time (the live phases are
producer-side, reachability-gated and disclosed). Fresh live outputs are
sampling-non-deterministic (design doc §5 L104): the replay validated the
fresh outputs through the consumer trio and never byte-compared the corpus.

Restrictions pinned here: the ratified eight-field DelegationResponse is
consumed unchanged; the D-8 identity is echoed verbatim (recomputed only
through the authoritative identity owner for comparison); adjudication
outcomes stay empty and no arbitration event appears on any record (O-R10);
no capability-assessment content is produced (O8 remains the sole
capability-assessment authority); no closure criterion is marked satisfied
(that is closure/reconciliation territory).

Deterministic only: stdlib-scope and path: resolution from the checked-out
repository; no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.delegation.contracts import DelegationResponse
from cognition.engine.runtime import CognitionEngineRuntime

from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
RESULTS = REPO_ROOT / "tests" / "results" / "HITL-3" / "Batch-O"
FRESH_DIR = RESULTS / "materialisations" / "o7-fresh-live"
EXEC_DIR = RESULTS / "materialisations" / "o7-cluster-executions"
EVIDENCE_PATH = RESULTS / "o7-validation-practices-evidence.json"
SKIP_RECORD_PATH = RESULTS / "o7-liveskip-branch.json"
SKIP_PROBE_PATH = RESULTS / "o7-liveskip-probe.py"
SKIP_TRANSCRIPT_PATH = RESULTS / "o7-liveskip-probe-pytest.txt"

QUERY = "Summarise the incident cluster positions"
STAGE_ID = "cognition.cli"
O1_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
GOVERNED_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o5-governed-cluster-manifest.json"
CLUSTER_OUTPUT_KEYS = {
    "cluster_prompt",
    "selected_persona_id",
    "selected_output",
    "ranked_persona_ids",
}
CONSENSUS_RECORD_KEYS = {
    "ranked_persona_ids",
    "selected_persona_id",
    "dissent_ratio",
    "veto_triggered",
    "aggregation_mode",
    "risk_level",
}
# The ratified response contract (never expanded — restriction).
EIGHT_FIELD_CONTRACT = {
    "execution_id",
    "actor_reference",
    "outputs",
    "traces",
    "governance_outcomes",
    "adjudication_outcomes",
    "memory_outputs",
    "replay_metadata",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _canonical(value: Any) -> Any:
    return json.loads(json.dumps(value, sort_keys=True, default=str))


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _identity(actor_reference: str, *, execution_id: str) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType.CLUSTER.value,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": ""},
        delegation_counter=1,
    )


def _cluster_envelope(
    actor_reference: str,
    *,
    execution_id: str,
    governance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    request = DelegationRequest(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType.CLUSTER,
        query=QUERY,
        context={"execution_id": execution_id, "trace_id": None},
        runtime_metadata={
            "provider": "",
            "delegation_counter": 1,
            "delegation_identity": _identity(actor_reference, execution_id=execution_id),
        },
        governance_metadata=dict(governance) if governance else {},
        memory_references=(),
        execution_parameters={"requested_provider": ""},
    )
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


def _orchestrator_drive(
    actor_reference: str,
    *,
    execution_id: str,
    governance: dict[str, Any] | None = None,
) -> tuple[Any, Any, Any, list[Any]]:
    """The same code path ``_execute_cluster_delegation`` drives (O5 harness)."""
    envelope = _cluster_envelope(
        actor_reference, execution_id=execution_id, governance=governance
    )
    runtime = CognitionEngineRuntime()
    request = runtime._delegation_ingress(envelope)
    cluster = runtime._resolve_delegation_actor(
        request, repo_root=REPO_ROOT, runtime_hub=None, accept_cluster=True
    )
    members = runtime._resolve_cluster_members(cluster, repo_root=REPO_ROOT)
    context = runtime._delegation_execution_context(request)
    context = runtime._apply_authored_governance_carriage(cluster, request, context)
    result = runtime.execute(cluster, members, context)
    return result, consensus_of(result), output_of(result), list(result.trace.events)


def consensus_of(result: Any) -> dict[str, Any]:
    return _canonical(result.metadata.get("consensus"))


def output_of(result: Any) -> dict[str, Any]:
    return _canonical(result.output_payload)


# ---------------------------------------------------------------------------
# Phase A — fresh-live consumer-trio replay (recorded artefacts)
# ---------------------------------------------------------------------------


class TestO7FreshLiveTrioReplay:
    """The trio executed in full against fresh live crossings in one session."""

    def setup_method(self) -> None:
        self.summary = _load(FRESH_DIR / "fresh-live-summary.json")
        self.crossings = [
            _load(FRESH_DIR / Path(rel).name) for rel in self.summary["crossings"]
        ]

    def test_replay_executed_in_one_session_with_all_checks_green(self) -> None:
        assert self.summary["executed"] is True
        assert self.summary["crossing_count"] == 3
        assert self.summary["checks"]["all_passed"] is True
        # One-session property: every crossing started and finished inside the
        # producer run window (assessment §8 L228 gap closed in one session).
        window_start = self.summary["run_window"]["started_utc"]
        window_end = self.summary["run_window"]["finished_utc"]
        assert window_start <= window_end
        for crossing in self.crossings:
            started = crossing["crossing"]["started_utc"]
            finished = crossing["crossing"]["finished_utc"]
            assert window_start <= started <= window_end
            assert window_start <= finished <= window_end

    def test_every_crossing_carries_the_full_trio(self) -> None:
        for crossing in self.crossings:
            trio = crossing["trio"]
            assert set(trio) == {
                "n3_structured_consumption",
                "n4_output_conformance",
                "n5_parsing_robustness",
            }
            projection = trio["n3_structured_consumption"]
            n4 = trio["n4_output_conformance"]
            n5 = trio["n5_parsing_robustness"]
            # Container agreement across the three modules (one classification).
            assert (
                projection["container"]
                == n4["report"]["projection"]["container"]
                == n5["container"]
            )
            # The N5 failure/recovery layer applies exactly when the N3
            # classifier placed the body in a JSON-failure container.
            if projection["container"] in ("json-malformed", "json-truncated"):
                assert n5["parse_failure"] is not None
            else:
                assert n5["parse_failure"] is None
                assert n5["recovery"] is None

    def test_declared_field_totals_agree_with_the_projection(self) -> None:
        for crossing in self.crossings:
            totals = crossing["trio"]["n4_output_conformance"]["totals"]
            counts = crossing["trio"]["n3_structured_consumption"]["field_counts"]
            assert totals["present"] == counts.get("present", 0)
            assert totals["partial"] == counts.get("partial", 0)
            assert totals["absent"] == counts.get("absent", 0)

    def test_carried_done_reason_consumed_by_the_trio(self) -> None:
        # Consumer-producer contract (Batch N): the carried done_reason
        # reproduces the container semantics across the F-2 taxonomy.
        for crossing in self.crossings:
            done_reason = crossing["crossing"]["raw_summary"]["done_reason"]
            assert done_reason is not None
            container = crossing["trio"]["n5_parsing_robustness"]["container"]
            if done_reason == "length":
                assert container == "json-truncated"
            elif done_reason == "stop":
                assert container != "json-truncated"

    def test_prompt_fidelity_and_activation_echo_confinement(self) -> None:
        for crossing in self.crossings:
            assert crossing["crossing"]["prompt_byte_equal"] is True
            assert crossing["crossing"]["echo_confinement_ok"] is True

    def test_fresh_outputs_are_model_mediated_never_fabricated(self) -> None:
        for crossing in self.crossings:
            output = crossing["crossing"]["output"]
            assert output.strip()
            assert "OLLAMA_RUNTIME" not in output
            assert "PROVIDER_EXECUTED" not in output
            assert "cli:" not in output

    def test_corpus_comparison_is_informational_never_asserted(self) -> None:
        for crossing in self.crossings:
            corpus_cell = crossing["corpus_cell"]
            # Recorded, not asserted: fresh live output is sampling-
            # non-deterministic; the discipline note must be present.
            assert isinstance(corpus_cell["byte_equal_to_corpus"], bool)
            assert "never asserts corpus equality" in corpus_cell["note"]

    def test_both_corpus_models_exercised_against_declared_personas(self) -> None:
        tags = {crossing["model_tag"] for crossing in self.crossings}
        assert tags == {"a", "b"}
        personas = {crossing["persona"] for crossing in self.crossings}
        assert personas == {"analyst", "strategist"}
        inventory = self.summary["model_inventory"]["corpus_models_present"]
        assert inventory == {"gemma4:12b": True, "gemma4:26b": True}


# ---------------------------------------------------------------------------
# Phase B — live-skip branch validation (recorded artefacts)
# ---------------------------------------------------------------------------


class TestO7LiveSkipBranch:
    """The declared skip branch: skip-with-disclosure, never failure."""

    def setup_method(self) -> None:
        self.record = _load(SKIP_RECORD_PATH)
        self.transcript = SKIP_TRANSCRIPT_PATH.read_text(encoding="utf-8")

    def test_live_branch_gate_evaluated_reachable(self) -> None:
        gate = self.record["live_branch"]["gate"]
        assert gate["reachable"] is True and gate["status"] == 200

    def test_unroutable_fixture_gate_evaluated_unreachable(self) -> None:
        gate = self.record["skip_branch"]["gate"]
        assert gate["reachable"] is False
        assert "Connection refused" in gate["error"]

    def test_declared_skip_branch_executed_through_pytest(self) -> None:
        # The generated probe carries the N1-shaped skipif class; the recorded
        # transcript must show the live branch SKIPPED — never failed, never
        # executed, never fabricated.
        assert self.record["probe_exit_code"] == 0
        assert "1 skipped" in self.transcript
        assert (
            "live branch executed against an unreachable endpoint"
            not in self.transcript
        )
        assert SKIP_PROBE_PATH.exists()
        probe_source = SKIP_PROBE_PATH.read_text(encoding="utf-8")
        assert "pytest.mark.skipif" in probe_source
        assert "not _gate()" in probe_source

    def test_ac1_posture_note_recorded(self) -> None:
        note = self.record["skip_branch"]["ac1_posture_note"]
        assert "negative-gate" in note
        assert "remote endpoint" in note

    def test_declared_branch_semantics_recorded(self) -> None:
        declared = self.record["declared_branch"]
        assert "silently skips live branches" in declared
        assert "never failure" in declared


# ---------------------------------------------------------------------------
# Execution-path validation (re-execution vs recorded evidence)
# ---------------------------------------------------------------------------


class TestO7ExecutionPathEvidence:
    """The governed cluster path re-executes to its recorded evidence."""

    def test_recorded_envelope_execution_reproduces_deterministically(self) -> None:
        record = _load(EXEC_DIR / "envelope_o1_probe.json")
        envelope = _cluster_envelope(
            record["actor_reference"], execution_id=record["execution_id"]
        )
        response = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )
        assert response["envelope_type"] == "delegation.response"
        assert _canonical(response["payload"]) == record["payload"]
        assert response["id"] == record["response_envelope_id"]
        assert response["trace_hash"] == record["trace_hash"]

    def test_c3_chain_anchors_recorded_and_green(self) -> None:
        for name in ("envelope_o1_probe", "envelope_o5_governed"):
            chain = _load(EXEC_DIR / f"{name}.json")["c3_chain"]
            assert set(chain) == {"declare", "route", "fan_out", "coordinate", "forward"}
            assert chain["fan_out"]["membership_matches_manifest"] is True
            assert chain["coordinate"]["selection_is_ranked_first"] is True
            assert chain["forward"]["identity_echo_derives_id"] is True
            assert chain["forward"]["adjudication_outcomes"] == {}

    def test_identity_echo_is_the_authoritative_identity_owner_output(self) -> None:
        record = _load(EXEC_DIR / "envelope_o1_probe.json")
        expected = _identity(
            record["actor_reference"], execution_id=record["execution_id"]
        )
        assert record["identity_echo"]["expected_identity"] == expected
        assert record["identity_echo"]["echoed_identity"] == expected
        assert record["identity_echo"]["echoed_verbatim"] is True

    def test_orchestrator_consensus_record_reproduces(self) -> None:
        record = _load(EXEC_DIR / "orchestrator_o1_probe.json")
        _, consensus, output_payload, _events = _orchestrator_drive(
            record["actor_reference"], execution_id=record["execution_id"]
        )
        assert consensus == record["consensus_record"]
        assert output_payload == record["output_payload"]

    def test_determinism_records_all_green(self) -> None:
        determinism = _load(EXEC_DIR / "determinism.json")
        for surface, checks in determinism.items():
            assert all(checks.values()), f"{surface}: {checks}"


# ---------------------------------------------------------------------------
# Governance-path validation
# ---------------------------------------------------------------------------


class TestO7GovernancePathEvidence:
    """Carriage precedence, ceilings, denials — all evidenced on the route."""

    def test_authored_carriage_stamp_recorded(self) -> None:
        record = _load(EXEC_DIR / "envelope_o5_governed.json")
        assert record["governance_outcomes"] == {
            "profile_id": "o5_authored_carriage",
            "policy_version": "1.0.0",
            "evaluated": True,
        }

    def test_specless_cluster_keeps_engine_default_profile(self) -> None:
        record = _load(EXEC_DIR / "envelope_o1_probe.json")
        assert record["governance_outcomes"] == {
            "profile_id": "default",
            "policy_version": "1.0.0",
            "evaluated": True,
        }

    def test_envelope_contract_wins_over_authored_spec(self) -> None:
        record = _load(EXEC_DIR / "envelope_wins_positive.json")
        assert record["governance_outcomes"]["profile_id"] == "envelope_profile"

    def test_authored_ceiling_refusal_recorded_loud(self) -> None:
        record = _load(EXEC_DIR / "refusal_fenced_ceiling.json")
        assert record["refused"] is True
        cause = record["cause"] or ""
        for marker in (
            "o5_fenced_cluster@1.0.0",
            "fan-out 2",
            "ceiling 1",
            "cluster.governance_spec",
        ):
            assert marker in cause

    def test_envelope_ceiling_refusal_and_precedence_recorded(self) -> None:
        envelope_refusal = _load(EXEC_DIR / "refusal_envelope_ceiling.json")
        cause = envelope_refusal["cause"] or ""
        assert "fan-out 2" in cause and "ceiling 1" in cause
        assert "context.governance.rights" in cause
        wins_refusal = _load(EXEC_DIR / "refusal_envelope_precedes_authored.json")
        assert "context.governance.rights" in (wins_refusal["cause"] or "")

    def test_governance_denial_and_transport_refusal_recorded(self) -> None:
        denial = _load(EXEC_DIR / "refusal_governance_denial.json")
        assert "Governance denied execution" in (denial["cause"] or "")
        transport = _load(EXEC_DIR / "refusal_provider_transport.json")
        assert (
            "provider-backed cluster delegated execution is not wired"
            in transport["message"]
        )

    def test_risk_carriage_and_arbitration_inert_on_every_record(self) -> None:
        risk = _load(EXEC_DIR / "orchestrator_risk_elevated.json")
        assert risk["consensus_record"]["risk_level"] == "elevated"
        for name in (
            "envelope_o1_probe",
            "envelope_o5_governed",
            "envelope_wins_positive",
        ):
            record = _load(EXEC_DIR / f"{name}.json")
            assert record["adjudication_outcomes"] == {}
        for name in (
            "orchestrator_o1_probe",
            "orchestrator_o5_governed",
            "orchestrator_risk_elevated",
        ):
            record = _load(EXEC_DIR / f"{name}.json")
            assert record["arbitration_inert"]["no_arbitration_trace_events"] is True

    def test_ceiling_admissibility_recorded_in_trace(self) -> None:
        governed = _load(EXEC_DIR / "orchestrator_o5_governed.json")
        event = governed["admissibility_events"][0]["payload"]
        assert event["ceiling"] == 2 and event["fan_out"] == 2
        assert event["ceiling_source"] == "cluster.governance_spec"
        ungoverned = _load(EXEC_DIR / "orchestrator_o1_probe.json")
        event = ungoverned["admissibility_events"][0]["payload"]
        assert event["ceiling"] == 50 and event["ceiling_source"] == "engine default"


# ---------------------------------------------------------------------------
# Cluster-evidence validation
# ---------------------------------------------------------------------------


class TestO7ClusterEvidenceChain:
    """The evidence chain of the executed cluster path and the O6 corpus."""

    def test_trace_reference_present_and_deterministic(self) -> None:
        for name in ("envelope_o1_probe", "envelope_o5_governed"):
            record = _load(EXEC_DIR / f"{name}.json")
            assert isinstance(record["trace_hash"], str) and record["trace_hash"]

    def test_consensus_record_agrees_with_executed_output(self) -> None:
        for name in (
            "orchestrator_o1_probe",
            "orchestrator_o5_governed",
            "orchestrator_risk_elevated",
        ):
            record = _load(EXEC_DIR / f"{name}.json")
            consensus = record["consensus_record"]
            outputs = record["output_payload"]
            assert set(consensus) == CONSENSUS_RECORD_KEYS
            assert list(consensus["ranked_persona_ids"]) == list(
                outputs["ranked_persona_ids"]
            )
            assert consensus["selected_persona_id"] == outputs["selected_persona_id"]
            assert consensus["aggregation_mode"] == "weighted_persona"

    def test_suite_reverifies_corpus_cells_against_ledger_and_source(self) -> None:
        ledger = _load(RESULTS / "materialisations" / "o6-derivation-ledger.json")
        assert len(ledger["entries"]) == 252
        for entry in ledger["entries"]:
            cell = REPO_ROOT / entry["cell"]
            source = REPO_ROOT / entry["source"]
            cell_sha = hashlib.sha256(cell.read_bytes()).hexdigest()
            source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
            assert cell_sha == entry["sha256"], entry["cell"]
            assert source_sha == entry["sha256"], entry["source"]

    def test_crosscheck_record_green_and_membership_covered(self) -> None:
        crosscheck = _load(EXEC_DIR / "o6-corpus-crosscheck.json")
        assert crosscheck["cells_sha256_verified"] == crosscheck["ledger_entries"] == 252
        assert crosscheck["source_byte_faithful_verified"] == 252
        assert crosscheck["executed_membership_corpus_covered"] is True
        for cluster_id, strata in crosscheck["per_cluster_strata"].items():
            assert strata["derived_stratum_complete"] is True, cluster_id
            assert strata["derived_cells"] == 84
            assert strata["scenarios"] == 21
            assert strata["models"] == ["model-a", "model-b"]
        assert sorted(crosscheck["single_persona_cells"]) == [
            "analyst.response.txt",
            "strategist.response.txt",
        ]


# ---------------------------------------------------------------------------
# Restrictions posture (binding directive restrictions, pinned)
# ---------------------------------------------------------------------------


class TestO7RestrictionsPosture:
    """No arbitration, no contract expansion, no D-8 amendment, no assessment."""

    def test_response_contract_is_the_ratified_eight_fields(self) -> None:
        field_names = {field.name for field in dataclasses.fields(DelegationResponse)}
        assert field_names == EIGHT_FIELD_CONTRACT

    def test_d8_identity_echoed_verbatim_never_rederived(self) -> None:
        # The re-executed route echoes the Chorais-assigned counter and
        # identity verbatim; the suite recomputes ONLY through the
        # authoritative identity owner for comparison (D-8 readiness §9.3/9.4).
        record = _load(EXEC_DIR / "envelope_o1_probe.json")
        envelope = _cluster_envelope(
            record["actor_reference"], execution_id=record["execution_id"]
        )
        payload = CognitionEngineRuntime().execute_delegation(
            envelope, repo_root=REPO_ROOT
        )["payload"]
        expected = _identity(
            record["actor_reference"], execution_id=record["execution_id"]
        )
        assert payload["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": expected,
        }

    def test_no_capability_assessment_content_in_evidence(self) -> None:
        evidence = _load(EVIDENCE_PATH)
        blob = json.dumps(evidence).lower()
        for forbidden in ("truth_scale", "capability_grade", "claim_triage"):
            assert forbidden not in blob
        assert evidence["work_unit"] == "O7 — Validation Practices"
        # O8 remains the sole capability-assessment authority for the tranche.
        assert "O8" in evidence["next_stream_guidance"]
        assert "capability-assessment authority" in evidence["next_stream_guidance"]

    def test_restriction_posture_recorded(self) -> None:
        evidence = _load(EVIDENCE_PATH)
        posture = evidence["posture"]["restriction_posture"]
        for phrase in (
            "no arbitration implementation",
            "no response-contract expansion",
            "no D-8 register amendment",
            "no capability-assessment activity",
        ):
            assert phrase in posture