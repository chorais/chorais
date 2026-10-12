"""HITL-3 Batch O — O6 Coverage-before-activation Corpus tests.

Authority (verbatim records, Batch O session-log.md §O.10): the O6 Execution
Continuation (tech lead figurativelycthulhu, received 2026-10-09) accepted O3
as complete, recorded O-R10 as evidenced and satisfied, and commenced O6 —
Coverage-before-activation Corpus, the recorded execution-testing GATE
(Charter Evaluation C5/R2; foundations D6-F; approved Batch O ordering).
Restrictions (binding): no multi-persona execution testing before corpus
completion; no activation bypass; no arbitration work.

Posture (session-log.md §O.11): the corpus was materialised by
tests/results/HITL-3/Batch-O/o6-coverage-corpus.py (FM-16: generated
artefacts, never hand-typed) BEFORE this suite runs — the corpus exists under
tests/results/HITL-3/Batch-O/materialisations/ as two strata:

- Stratum D — derived certified materialisation: cluster-scoped partitions
  (clusters/<cluster_id>/model-<id>/outputs.<scenario>/<persona>/response.txt)
  derived byte-faithfully from the Batch M certified per-cell corpus
  (tests/results/HITL-3/Batch-M/materialisations-f/ — 672 ok rows, 16
  personas × 21 scenarios × 2 models, census verified at source this
  session), sha256-ledgered (foundations §6 step 3 layout extension; per-cell
  response.txt convention preserved).
- Stratum V — certified single-persona-path validation: every declared
  persona (analyst@1.0.0, strategist@1.0.0 — the declared membership of the
  Batch O target clusters per foundations D6-B "in the target cluster")
  executed through the certified single-persona surface — the persona actor
  route through the delegation ingress and execute_persona_only ("the
  certified MVP surface is single-persona", cognition/engine/runtime.py
  L236-239) — deterministic, prompt-level, no provider.

These tests VALIDATE the corpus read-only (no fixture writes, no corpus
writes at test time) and re-execute the declared personas through the real
engine route to prove determinism against the recorded cells. No multi-
persona execution occurs anywhere in this suite (single-persona path only).

Deterministic only: stdlib-scope resolution from the checked-out repository;
no network, no live provider, no fixture writes at test time.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
BATCH_O_RESULTS = REPO_ROOT / "tests" / "results" / "HITL-3" / "Batch-O"
CORPUS_DIR = BATCH_O_RESULTS / "materialisations"
SOURCE_DIR = (
    REPO_ROOT / "tests" / "results" / "HITL-3" / "Batch-M" / "materialisations-f"
)
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures" / "hitl_3" / "batch_o"

DECLARED_PERSONAS = ("analyst@1.0.0", "strategist@1.0.0")
PERSONA_LOCAL_NAMES = ("analyst", "strategist")
TARGET_CLUSTERS = ("o1_probe_cluster", "o5_fenced_cluster", "o5_governed_cluster")
CLUSTER_MANIFESTS = {
    "o1_probe_cluster": "o1-cluster-manifest.json",
    "o5_fenced_cluster": "o5-fenced-cluster-manifest.json",
    "o5_governed_cluster": "o5-governed-cluster-manifest.json",
}
MODELS = ("a", "b")
EXPECTED_SCENARIO_COUNT = 21
EXPECTED_CELLS_PER_PERSONA = len(MODELS) * EXPECTED_SCENARIO_COUNT  # 2 × 21 = 42
EXPECTED_CELLS_PER_CLUSTER = EXPECTED_CELLS_PER_PERSONA * len(PERSONA_LOCAL_NAMES)
# 2 × 21 × 2 = 84
EXPECTED_TOTAL_DERIVED_CELLS = EXPECTED_CELLS_PER_CLUSTER * len(TARGET_CLUSTERS)

STAGE_ID = "cognition.cli"
# Identical to the corpus producer's validation query (mirrors the certified
# corpus Q1 query for comparability) — the fresh re-execution test below must
# reproduce the recorded cells byte-for-byte.
CORPUS_QUERY = "Explain delegated cognition."


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _definition() -> dict:
    return _load_json(CORPUS_DIR / "o6-corpus-definition.json")


def _ledger() -> dict:
    return _load_json(CORPUS_DIR / "o6-derivation-ledger.json")


def _evidence() -> dict:
    return _load_json(BATCH_O_RESULTS / "o6-coverage-corpus-evidence.json")


def _manifest_personas(manifest_name: str) -> list[str]:
    data = _load_json(FIXTURES_DIR / manifest_name)
    return list(data["persona_ids"])


def _identity(persona_ref: str, execution_id: str) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=persona_ref,
        actor_type=ActorType.PERSONA.value,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": ""},
        delegation_counter=1,
    )


def _persona_envelope(persona_ref: str, execution_id: str) -> dict:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2),
    mirroring the O1 envelope harness and the corpus producer."""
    request = DelegationRequest(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=persona_ref,
        actor_type=ActorType.PERSONA,
        query=CORPUS_QUERY,
        context={"execution_id": execution_id, "trace_id": None},
        runtime_metadata={
            "provider": "",
            "delegation_counter": 1,
            "delegation_identity": _identity(persona_ref, execution_id),
        },
        governance_metadata={},
        memory_references=(),
        execution_parameters={"requested_provider": ""},
    )
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


def _execution_id_for(persona_ref: str) -> str:
    return f"exec-o6-corpus-{persona_ref.replace('@', '-at-').replace('.', '-')}"


def _fresh_single_persona_payload(persona_ref: str) -> dict:
    """Execute one persona through the certified single-persona path — the
    same route the corpus producer used: delegation ingress -> single resolver
    path -> execute_persona_only -> response mapping."""
    envelope = _persona_envelope(persona_ref, _execution_id_for(persona_ref))
    response_envelope = CognitionEngineRuntime().execute_delegation(
        envelope, repo_root=REPO_ROOT
    )
    return response_envelope["payload"]


def _cell_payload(persona_local: str) -> dict:
    cell = CORPUS_DIR / "single-persona" / f"{persona_local}.response.txt"
    return json.loads(cell.read_text(encoding="utf-8"))


def _derived_cell_count(cluster_id: str) -> int:
    cluster_dir = CORPUS_DIR / "clusters" / cluster_id
    return sum(1 for _ in cluster_dir.rglob("response.txt"))


# ---------------------------------------------------------------------------
# Corpus definition
# ---------------------------------------------------------------------------


class TestO6CorpusDefinition:
    def test_definition_exists_and_records_the_constraint_basis(self) -> None:
        definition = _definition()
        assert definition["work_unit"] == "O6 — Coverage-before-activation Corpus"
        basis = "\n".join(definition["constraint_basis"])
        # The verified locators (charter's 'DECOR.md L103' drift recorded separately).
        assert "Batch-N/DECOR.md L75" in basis
        assert "§6 step 2 L157" in basis
        assert "D6-B L172" in basis
        assert "D6-F L176" in basis
        assert "CHARTER_EVALUATION.md §9 C5" in basis
        assert "§10 R2" in basis
        # The governing directive and its authority basis are recorded.
        assert "O6 Execution Continuation" in definition["authority"]["directive"]
        authority_basis = "\n".join(definition["authority"]["basis"])
        assert "Charter Evaluation C5" in authority_basis
        assert "Charter Evaluation R2" in authority_basis
        assert "Foundations D6-F" in authority_basis
        assert "O-R11" in authority_basis

    def test_declared_persona_scope_matches_the_target_cluster_manifests(self) -> None:
        definition = _definition()
        scope = definition["declared_persona_scope"]
        # D6-B scoping: declared membership of the Batch O target clusters.
        assert scope["declared_personas"] == ["analyst@1.0.0", "strategist@1.0.0"]
        for cluster_id, manifest in CLUSTER_MANIFESTS.items():
            assert scope["provenance"][cluster_id] == _manifest_personas(manifest)
            assert scope["provenance"][cluster_id] == [
                "analyst@1.0.0",
                "strategist@1.0.0",
            ]
        # The repo-wide reading is recorded as carried by the certified source corpus.
        assert "all 16 stdlib personas" in scope["repo_wide_reading"]

    def test_excluded_ghost_cluster_recorded_with_rationale(self) -> None:
        definition = _definition()
        excluded = definition["cluster_inventory"]["excluded_clusters"]
        assert len(excluded) == 1
        assert excluded[0]["cluster_id"] == "o1_ghost_cluster"
        assert "o1-unresolvable-member-manifest.json" in excluded[0]["manifest"]
        assert "ghost@9.9.9" in excluded[0]["rationale"]
        assert "unresolvable" in excluded[0]["rationale"]
        # The o2 relocation fixture is recorded as sharing the o1_probe identity.
        shared = definition["cluster_inventory"]["shared_identity_note"]
        assert "o2-relocated-manifest.json" in shared
        assert "o1_probe_cluster" in shared

    def test_certified_source_census_matches_the_verified_corpus(self) -> None:
        definition = _definition()
        source = definition["certified_source_corpus"]
        # Census recorded in the definition reconciles with the actual certified corpus.
        total_ok = 0
        for model in MODELS:
            ledger_path = SOURCE_DIR / f"model-{model}" / "corpus-m54f.jsonl"
            rows = [
                json.loads(line)
                for line in ledger_path.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            ok_rows = [row for row in rows if row.get("status") == "ok"]
            total_ok += len(ok_rows)
            assert len(ok_rows) == len(rows)  # zero non-ok rows
            census = source["census_verified_this_session"][f"model-{model}"]
            assert census["ok_rows"] == len(ok_rows) == 336
            assert census["personas"] == len({row["persona"] for row in ok_rows}) == 16
            assert census["scenarios"] == len({row["scenario"] for row in ok_rows}) == 21
        assert source["census_total_ok_rows"] == total_ok == 672
        # The 22-vs-21 scenario drift is surfaced, not absorbed (O-S6).
        drifts = definition["drift_surfaces"]
        assert len(drifts) == 2
        scenario_drift = next(
            d for d in drifts if "22 scenarios" in d["drift"]
        )
        assert "21 scenarios" in scenario_drift["resolution"]
        charter_drift = next(
            d for d in drifts if "DECOR.md L103" in d["drift"]
        )
        assert "Batch-N/DECOR.md L75" in charter_drift["resolution"]


# ---------------------------------------------------------------------------
# Stratum D — derived certified materialisation
# ---------------------------------------------------------------------------


class TestO6DerivedCertifiedMaterialisation:
    def test_cluster_partitions_cover_every_declared_persona_cell(self) -> None:
        for cluster_id in TARGET_CLUSTERS:
            assert _derived_cell_count(cluster_id) == EXPECTED_CELLS_PER_CLUSTER

    def test_every_derived_cell_is_byte_faithful_to_its_certified_source(self) -> None:
        ledger = _ledger()
        assert ledger["cells"] == len(ledger["entries"]) == EXPECTED_TOTAL_DERIVED_CELLS
        for entry in ledger["entries"]:
            cell = REPO_ROOT / entry["cell"]
            source = REPO_ROOT / entry["source"]
            assert cell.is_file(), f"missing corpus cell: {cell}"
            assert source.is_file(), f"missing certified source: {source}"
            cell_bytes = cell.read_bytes()
            source_bytes = source.read_bytes()
            # Byte-faithful derivation, sha256-ledgered at derivation time.
            assert cell_bytes == source_bytes
            assert _sha256_bytes(cell_bytes) == entry["sha256"]
            assert _sha256_bytes(source_bytes) == entry["sha256"]
            assert len(cell_bytes) == entry["bytes"] > 0

    def test_derivation_ledger_is_complete_and_has_no_extra_cells(self) -> None:
        ledger = _ledger()
        ledger_cells = {entry["cell"] for entry in ledger["entries"]}
        disk_cells = {
            str(path.relative_to(REPO_ROOT))
            for path in (CORPUS_DIR / "clusters").rglob("response.txt")
        }
        assert ledger_cells == disk_cells
        # Exact shape: 3 clusters × 2 personas × 21 scenarios × 2 models.
        combos = {
            (entry["cluster_id"], entry["persona"], entry["model"], entry["scenario"])
            for entry in ledger["entries"]
        }
        assert len(combos) == EXPECTED_TOTAL_DERIVED_CELLS
        for cluster_id in TARGET_CLUSTERS:
            for persona in PERSONA_LOCAL_NAMES:
                for model in ("model-a", "model-b"):
                    per_persona = [
                        entry["scenario"]
                        for entry in ledger["entries"]
                        if entry["cluster_id"] == cluster_id
                        and entry["persona"] == persona
                        and entry["model"] == model
                    ]
                    assert len(per_persona) == EXPECTED_SCENARIO_COUNT

    def test_per_cell_response_convention_preserved(self) -> None:
        # The foundations §6 step 3 convention: per-cell response.txt under
        # model-<id>/outputs.<scenario>/<persona>/, preserved under cluster
        # partitions so replay and comparison tooling carries forward.
        sample = (
            CORPUS_DIR
            / "clusters"
            / "o1_probe_cluster"
            / "model-b"
            / "outputs.Q1"
            / "analyst"
            / "response.txt"
        )
        assert sample.is_file()
        content = sample.read_text(encoding="utf-8")
        assert content.strip()
        # Cells carry the certified per-cell response content shape.
        assert "**persona_id**: analyst" in content
        assert "**argument**:" in content


# ---------------------------------------------------------------------------
# Stratum V — certified single-persona-path validation
# ---------------------------------------------------------------------------


class TestO6SinglePersonaPathValidation:
    def test_validation_cells_carry_the_eight_field_response_contract(self) -> None:
        for persona_local in PERSONA_LOCAL_NAMES:
            payload = _cell_payload(persona_local)
            contract_keys = {
                "execution_id",
                "actor_reference",
                "outputs",
                "traces",
                "governance_outcomes",
                "adjudication_outcomes",
                "memory_outputs",
                "replay_metadata",
            }
            assert set(payload.keys()) == contract_keys
            assert payload["adjudication_outcomes"] == {}
            assert payload["memory_outputs"] == []

    def test_validation_outputs_agree_with_the_executed_persona(self) -> None:
        for persona_ref, persona_local in zip(DECLARED_PERSONAS, PERSONA_LOCAL_NAMES):
            payload = _cell_payload(persona_local)
            assert payload["actor_reference"] == persona_ref
            assert payload["execution_id"] == _execution_id_for(persona_ref)
            outputs = payload["outputs"]
            assert set(outputs.keys()) == {
                "cluster_prompt",
                "selected_persona_id",
                "selected_output",
                "ranked_persona_ids",
            }
            assert outputs["selected_persona_id"] == persona_local
            assert outputs["ranked_persona_ids"] == [persona_local]
            assert outputs["selected_output"]
            # The route is single-persona (no multi-persona fan-out occurred).
            assert payload["traces"] == []

    def test_identity_echo_is_the_deterministic_d8_identity(self) -> None:
        for persona_local in PERSONA_LOCAL_NAMES:
            payload = _cell_payload(persona_local)
            echo = payload["replay_metadata"]["delegation_identity"]
            assert echo == _identity(
                f"{persona_local}@1.0.0", _execution_id_for(f"{persona_local}@1.0.0")
            )
            assert payload["replay_metadata"]["delegation_counter"] == 1

    def test_fresh_single_persona_execution_reproduces_the_recorded_cell(self) -> None:
        # Determinism proof: the certified single-persona path re-executed
        # through the real engine runtime reproduces the recorded corpus cell
        # byte-for-byte (deterministic prompt-level route; no provider).
        for persona_ref, persona_local in zip(DECLARED_PERSONAS, PERSONA_LOCAL_NAMES):
            fresh = _fresh_single_persona_payload(persona_ref)
            recorded = _cell_payload(persona_local)
            fresh_text = json.dumps(fresh, sort_keys=True, indent=2) + "\n"
            recorded_bytes = (
                CORPUS_DIR / "single-persona" / f"{persona_local}.response.txt"
            ).read_bytes()
            assert fresh_text.encode("utf-8") == recorded_bytes
            assert _sha256_text(fresh_text) == _sha256_bytes(recorded_bytes)


# ---------------------------------------------------------------------------
# Coverage evidence
# ---------------------------------------------------------------------------


class TestO6CoverageEvidence:
    def test_coverage_evidence_records_complete_per_cluster_verdicts(self) -> None:
        evidence = _evidence()
        coverage = evidence["coverage"]
        assert coverage["coverage_complete"] is True
        assert coverage["declared_personas_covered"] == [
            "analyst@1.0.0",
            "strategist@1.0.0",
        ]
        clusters = coverage["per_cluster"]
        assert {cluster["cluster_id"] for cluster in clusters} == set(TARGET_CLUSTERS)
        for cluster in clusters:
            assert cluster["coverage_complete"] is True
            assert cluster["declared_personas"] == [
                "analyst@1.0.0",
                "strategist@1.0.0",
            ]
            for persona in cluster["per_persona"]:
                assert persona["materialisation"]["complete"] is True
                assert (
                    persona["materialisation"]["cells"] == EXPECTED_CELLS_PER_PERSONA
                )
                assert persona["validation"]["deterministic"] is True
                assert persona["covered"] is True

    def test_per_persona_records_are_complete_and_covered(self) -> None:
        evidence = _evidence()
        records = evidence["coverage"]["per_persona_validation"]
        assert {record["persona_reference"] for record in records} == set(
            DECLARED_PERSONAS
        )
        for record in records:
            assert record["deterministic"] is True
            assert record["double_run_sha256"] == record["payload_sha256"]
            assert record["selected_persona_id"] == record["persona_reference"].split(
                "@"
            )[0]
            assert record["adjudication_outcomes"] == {}
            # The certified single-persona route is recorded per persona.
            assert "execute_persona_only" in record["route"]
            assert (REPO_ROOT / record["cell"]).is_file()

    def test_restriction_posture_recorded(self) -> None:
        evidence = _evidence()
        posture = evidence["posture"]
        restriction = posture["restriction_posture"]
        assert "No multi-persona execution testing performed" in restriction
        assert "no activation bypass" in restriction
        assert "no arbitration work" in restriction
        assert "O-R9 unexercised" in restriction
        # The engine-side posture records stay truthful.
        assert "single-persona" in posture["certified_path_posture"]
        assert "no provider execution" in posture["certified_path_posture"].lower()
        assert "672 ok rows" in posture["materialisation_posture"]

    def test_authority_chain_records_the_o6_directive_and_gating(self) -> None:
        evidence = _evidence()
        chain = evidence["authority_chain"]
        assert "O6 Execution Continuation" in chain["commencement"]
        assert "session-log.md §O.10" in chain["commencement"]
        assert "O-R10 recorded as evidenced and satisfied" in chain["o_r10_status"]
        assert "not an activation authority" in chain["o_r10_status"]
        assert "O4 → O1 → O2 → O5 → O3 → O6" in chain["order"]
        assert "execution-testing" in chain["order"]
        assert "gated behind O6 completion" in chain["o_r9_standby"] or (
            "UNEXERCISED" in chain["o_r9_standby"]
        )
        routed = chain["routed_items"]
        assert "item 16" in routed or "row 16" in routed
        assert "C5" in routed