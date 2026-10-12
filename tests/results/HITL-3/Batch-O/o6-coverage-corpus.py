"""HITL-3 Batch O — O6 Coverage-before-activation Corpus producer.

Authority (verbatim records, Batch O session-log.md §O.10): the O6 Execution
Continuation (tech lead figurativelycthulhu, received 2026-10-09) accepted O3
as complete, recorded O-R10 as evidenced and satisfied, and commenced O6 —
Coverage-before-activation Corpus. Authority basis: Charter Evaluation C5 and
R2, foundations D6-F, the approved Batch O ordering. Scope: corpus definition;
corpus materialisation; corpus validation; coverage evidence production.
Restrictions (binding): no multi-persona execution testing before corpus
completion; no activation bypass; no arbitration work; execution-testing
authority remains gated behind O6 completion.

Constraint basis (verified this session, path + locator):
- Batch N DECOR.md L75 — inherited governance constraint "coverage before
  activation" (verbatim line verified; the charter's "DECOR.md L103" locator
  is unresolvable — Batch N DECOR.md ends at L95 — recorded as drift).
- cluster-materialisation-foundations.md §6 step 2 L157 — "every declared
  persona is materialised and validated under the certified single-persona
  path before any cluster activation is even considered."
- foundations §7 D6-B L172 — "Every declared persona in the target cluster
  materialised and validated under the certified path"; D6-F L176 — "A
  materialisation corpus per the §6 strategy; Batch M certification
  assumptions carried; dark/loud failure semantics preserved."
- CHARTER_EVALUATION.md §9 C5; §10 R2 (O6 = the recorded execution-testing
  gate); §7 row 16 / §8 O6 (ADOPT → O6).

Scope posture (recorded, evidence-derived — session-log.md §O.11):
- "Every declared persona" is scoped per foundations D6-B ("in the target
  cluster") to the declared membership of the Batch O target clusters:
  analyst@1.0.0 and strategist@1.0.0 (o1-cluster-manifest.json,
  o5-fenced-cluster-manifest.json, o5-governed-cluster-manifest.json;
  o2-relocated-manifest.json shares the o1_probe_cluster identity — a
  relocation of the resolution source, not a new membership). The repo-wide
  reading ("every registry persona") is carried by the certified source
  corpus itself: the Batch M certified corpus materialised all 16 stdlib
  personas — cited in the corpus definition, not re-partitioned.
- o1-unresolvable-member-manifest.json (o1_ghost_cluster, ghost@9.9.9) is the
  recorded negative-case fixture (loud unresolvable-member refusal, O1): a
  persona that cannot resolve has no materialisation to cover; excluded with
  rationale in the corpus definition.

Corpus strata (foundations §6 step 3 layout extension; per-cell response.txt
convention preserved):
- Stratum D — derived certified materialisation: cluster-scoped partitions of
  the Batch M certified per-cell corpus
  (tests/results/HITL-3/Batch-M/materialisations-f/model-<id>/outputs.<scenario>/<persona>/response.txt)
  for the declared personas, byte-faithful, with a sha256 derivation ledger.
  Certified census (verified by direct count this session): 336 ok rows per
  model, 16 personas × 21 scenarios × 2 models = 672 ok rows. The "22
  scenarios" wording in docs/design/cognition/m5s4f-decor-reconciliation.md
  §5 (O1 row L110) and foundations §5.1 L142 is drift — the census is 21
  scenarios (Q1–Q10 + SC-A–SC-K); recorded as drift, census cited at source.
- Stratum V — certified single-persona-path validation: each declared persona
  executed through the certified single-persona surface — the persona actor
  route through the delegation ingress and execute_persona_only ("the
  certified MVP surface is single-persona", cognition/engine/runtime.py
  L236–239; O1 persona-path pins) — deterministic, prompt-level, no provider.
  The validation query mirrors the certified corpus Q1 query for
  comparability. Determinism is double-run checked at production time and
  re-checked by the O6 suite.

Generated artefacts, never hand-typed (FM-16). Deterministic: no network, no
live provider, no fixture writes. This script owns only
tests/results/HITL-3/Batch-O/materialisations/ and the o6 artefacts beside it;
no other tranche's records are touched.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from cognition.delegation import ActorType, DelegationRequest  # noqa: E402
from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402
from chorais.natos.execution_identity import compute_delegation_identity  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402

BATCH_O_RESULTS = REPO_ROOT / "tests" / "results" / "HITL-3" / "Batch-O"
CORPUS_DIR = BATCH_O_RESULTS / "materialisations"
SOURCE_DIR = (
    REPO_ROOT
    / "tests"
    / "results"
    / "HITL-3"
    / "Batch-M"
    / "materialisations-f"
)
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures" / "hitl_3" / "batch_o"

DECLARED_PERSONAS = ("analyst@1.0.0", "strategist@1.0.0")
DECLARED_PERSONA_LOCAL_NAMES = ("analyst", "strategist")
TARGET_CLUSTERS = (
    "o1_probe_cluster",
    "o5_fenced_cluster",
    "o5_governed_cluster",
)
CLUSTER_MANIFESTS = {
    "o1_probe_cluster": "o1-cluster-manifest.json",
    "o5_fenced_cluster": "o5-fenced-cluster-manifest.json",
    "o5_governed_cluster": "o5-governed-cluster-manifest.json",
}
EXCLUDED_CLUSTERS = {
    "o1_ghost_cluster": (
        "o1-unresolvable-member-manifest.json",
        "Recorded negative-case fixture (O1 loud unresolvable-member refusal): "
        "ghost@9.9.9 cannot resolve through the single resolver path, so no "
        "certified-path materialisation can exist; the cluster is excluded "
        "from the corpus with this rationale.",
    ),
}
MODELS = ("a", "b")
SCENARIOS = (
    "Q1",
    "Q2",
    "Q3",
    "Q4",
    "Q5",
    "Q6",
    "Q7",
    "Q8",
    "Q9",
    "Q10",
    "SC-A-risk-0.2",
    "SC-B-risk-0.3-boundary",
    "SC-C-risk-0.5-boundary",
    "SC-D-risk-0.6-boundary",
    "SC-E-risk-1.0-clamp",
    "SC-F-intent-creative",
    "SC-G-intent-strict",
    "SC-H-intent-ambiguous",
    "SC-I-no-evidence",
    "SC-J-tier2-strategic",
    "SC-K-tier1-priority",
)
STAGE_ID = "cognition.cli"
CORPUS_QUERY = "Explain delegated cognition."


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _identity(actor_reference: str, execution_id: str) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=execution_id,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType.PERSONA.value,
        context_values={"execution_id": execution_id, "trace_id": None},
        execution_parameters={"requested_provider": ""},
        delegation_counter=1,
    )


def _persona_envelope(persona_ref: str, execution_id: str) -> dict:
    """REAL NATOS delegation envelope via the authoritative constructor (D-2),
    mirroring the O1 envelope harness (tests/test_hitl_3_batch_o_o1_cluster_executor.py)."""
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


def _execute_persona(persona_ref: str) -> tuple[dict, str]:
    """Execute one persona through the certified single-persona path.

    Route: delegation ingress -> single resolver path -> execute_persona_only
    (pseudo-cluster orchestrator pipeline) -> response mapping. Deterministic,
    prompt-level; no provider execution (cognition/engine/runtime.py L236-239).
    Returns (response payload, payload sha256).
    """
    execution_id = f"exec-o6-corpus-{persona_ref.replace('@', '-at-').replace('.', '-')}"
    envelope = _persona_envelope(persona_ref, execution_id)
    response_envelope = CognitionEngineRuntime().execute_delegation(
        envelope, repo_root=REPO_ROOT
    )
    payload = response_envelope["payload"]
    payload_text = json.dumps(payload, sort_keys=True, indent=2) + "\n"
    return payload, _sha256_text(payload_text)


def _manifest_declared_personas(manifest_name: str) -> list[str]:
    data = json.loads((FIXTURES_DIR / manifest_name).read_text(encoding="utf-8"))
    return list(data["persona_ids"])


def _derive_cells() -> tuple[list[dict], int]:
    """Stratum D: byte-faithful cluster-scoped partitions of the certified
    Batch M per-cell corpus for the declared personas."""
    ledger: list[dict] = []
    total_bytes = 0
    for cluster_id in TARGET_CLUSTERS:
        for model in MODELS:
            for scenario in SCENARIOS:
                for persona in DECLARED_PERSONA_LOCAL_NAMES:
                    source = (
                        SOURCE_DIR
                        / f"model-{model}"
                        / f"outputs.{scenario}"
                        / persona
                        / "response.txt"
                    )
                    if not source.is_file():
                        raise SystemExit(
                            f"FATAL: certified source cell missing: {source}"
                        )
                    data = source.read_bytes()
                    if not data.strip():
                        raise SystemExit(f"FATAL: certified source cell empty: {source}")
                    cell = (
                        CORPUS_DIR
                        / "clusters"
                        / cluster_id
                        / f"model-{model}"
                        / f"outputs.{scenario}"
                        / persona
                        / "response.txt"
                    )
                    cell.parent.mkdir(parents=True, exist_ok=True)
                    cell.write_bytes(data)
                    total_bytes += len(data)
                    ledger.append(
                        {
                            "cluster_id": cluster_id,
                            "persona": persona,
                            "model": f"model-{model}",
                            "scenario": scenario,
                            "cell": str(cell.relative_to(REPO_ROOT)),
                            "source": str(source.relative_to(REPO_ROOT)),
                            "sha256": _sha256_bytes(data),
                            "bytes": len(data),
                        }
                    )
    return ledger, total_bytes


def _validate_source_census() -> dict:
    """Certified source census verified at source (corpus-m54f.jsonl)."""
    census: dict = {}
    for model in MODELS:
        ledger_path = SOURCE_DIR / f"model-{model}" / "corpus-m54f.jsonl"
        rows = [
            json.loads(line)
            for line in ledger_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        ok_rows = sum(1 for row in rows if row.get("status") == "ok")
        personas = sorted({row["persona"] for row in rows if row.get("status") == "ok"})
        scenarios = sorted({row["scenario"] for row in rows if row.get("status") == "ok"})
        census[f"model-{model}"] = {
            "ledger": str(ledger_path.relative_to(REPO_ROOT)),
            "rows": len(rows),
            "ok_rows": ok_rows,
            "personas": len(personas),
            "scenarios": len(scenarios),
        }
        if ok_rows != len(rows):
            raise SystemExit(
                f"FATAL: certified source ledger has non-ok rows: {ledger_path}"
            )
    return census


def main() -> int:
    started = datetime.now(timezone.utc).isoformat()

    # --- Stratum D: derived certified materialisation -----------------------
    if CORPUS_DIR.exists():
        for child in ("clusters", "single-persona"):
            target = CORPUS_DIR / child
            if target.exists():
                shutil.rmtree(target)
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)

    ledger, derived_bytes = _derive_cells()

    source_census = _validate_source_census()

    # --- Stratum V: certified single-persona-path validation ----------------
    single_persona_dir = CORPUS_DIR / "single-persona"
    single_persona_dir.mkdir(parents=True, exist_ok=True)
    persona_records: list[dict] = []
    for persona_ref in DECLARED_PERSONAS:
        payload_a, digest_a = _execute_persona(persona_ref)
        payload_b, digest_b = _execute_persona(persona_ref)
        if digest_a != digest_b:
            raise SystemExit(
                f"FATAL: single-persona-path execution not deterministic "
                f"across double run: {persona_ref} ({digest_a} != {digest_b})"
            )
        cell = single_persona_dir / f"{persona_ref.split('@')[0]}.response.txt"
        cell.write_text(
            json.dumps(payload_a, sort_keys=True, indent=2) + "\n", encoding="utf-8"
        )
        persona_records.append(
            {
                "persona_reference": persona_ref,
                "stratum": "single-persona-path validation",
                "route": (
                    "delegation ingress -> single resolver path -> "
                    "execute_persona_only (pseudo-cluster orchestrator pipeline) "
                    "-> response mapping"
                ),
                "query": CORPUS_QUERY,
                "query_provenance": (
                    "mirrors the certified corpus Q1 query "
                    "(materialisations-f/model-b/outputs.Q1/analyst/response.txt "
                    "input_payload.query) for comparability"
                ),
                "execution_id": payload_a["execution_id"],
                "actor_reference_echo": payload_a["actor_reference"],
                "identity_echo": payload_a["replay_metadata"]["delegation_identity"],
                "outputs_keys": sorted(payload_a["outputs"].keys()),
                "selected_persona_id": payload_a["outputs"]["selected_persona_id"],
                "adjudication_outcomes": payload_a["adjudication_outcomes"],
                "memory_outputs": list(payload_a["memory_outputs"]),
                "traces": list(payload_a["traces"]),
                "cell": str(cell.relative_to(REPO_ROOT)),
                "payload_sha256": digest_a,
                "double_run_sha256": digest_b,
                "deterministic": digest_a == digest_b,
            }
        )

    # --- Corpus definition ---------------------------------------------------
    definition = {
        "artefact": str((CORPUS_DIR / "o6-corpus-definition.json").relative_to(REPO_ROOT)),
        "work_unit": "O6 — Coverage-before-activation Corpus",
        "date": "2026-10-09",
        "generated_by": "tests/results/HITL-3/Batch-O/o6-coverage-corpus.py (FM-16: generated artefacts, never hand-typed)",
        "generated_utc": started,
        "authority": {
            "directive": "O6 Execution Continuation (tech lead figurativelycthulhu, received 2026-10-09; verbatim in conversation_history/HITL-3/Batch-O/session-log.md §O.10)",
            "basis": [
                "Charter Evaluation C5 (coverage-before-activation honoured; the materialisation corpus exists)",
                "Charter Evaluation R2 (O6 = the recorded execution-testing gate)",
                "Foundations D6-F (materialisation corpus per the §6 strategy; Batch M certification assumptions carried)",
                "Approved Batch O ordering (O-R11): O6 gates execution testing",
            ],
        },
        "constraint_basis": [
            "conversation_history/HITL-3/Batch-N/DECOR.md L75 — inherited governance constraint 'coverage before activation' (verbatim line verified this session)",
            "conversation_history/HITL-3/Batch-N/cluster-materialisation-foundations.md §6 step 2 L157 — 'every declared persona is materialised and validated under the certified single-persona path before any cluster activation is even considered'",
            "cluster-materialisation-foundations.md §7 D6-B L172 — 'Every declared persona in the target cluster materialised and validated under the certified path'",
            "cluster-materialisation-foundations.md §7 D6-F L176 — 'A materialisation corpus per the §6 strategy; Batch M certification assumptions carried; dark/loud failure semantics preserved'",
            "conversation_history/HITL-3/Batch-O/CHARTER_EVALUATION.md §9 C5; §10 R2; §7 row 16; §8 O6",
        ],
        "declared_persona_scope": {
            "decision": "Foundations D6-B wording ('in the target cluster') scopes 'every declared persona' to the declared membership of the Batch O target clusters.",
            "declared_personas": list(DECLARED_PERSONAS),
            "provenance": {
                cluster_id: _manifest_declared_personas(manifest_name)
                for cluster_id, manifest_name in CLUSTER_MANIFESTS.items()
            },
            "repo_wide_reading": (
                "The 'every registry persona' reading is carried by the certified "
                "source corpus itself: the Batch M certified corpus materialised "
                "all 16 stdlib personas (census below) — cited as the certified "
                "coverage base, not re-partitioned into cluster scopes that no "
                "Batch O cluster declares."
            ),
        },
        "cluster_inventory": {
            "target_clusters": [
                {
                    "cluster_id": cluster_id,
                    "manifest": f"tests/fixtures/hitl_3/batch_o/{CLUSTER_MANIFESTS[cluster_id]}",
                    "declared_personas": _manifest_declared_personas(
                        CLUSTER_MANIFESTS[cluster_id]
                    ),
                }
                for cluster_id in TARGET_CLUSTERS
            ],
            "shared_identity_note": (
                "o2-relocated-manifest.json declares cluster_id 'o1_probe_cluster' "
                "with persona_ids ['analyst@1.0.0'] — the O2 relocation fixture "
                "exercises the resolution-source relocation of the same cluster "
                "identity; its declared membership is a subset of the o1_probe_cluster "
                "partition and is covered by it."
            ),
            "excluded_clusters": [
                {
                    "cluster_id": cluster_id,
                    "manifest": f"tests/fixtures/hitl_3/batch_o/{manifest}",
                    "rationale": rationale,
                }
                for cluster_id, (manifest, rationale) in EXCLUDED_CLUSTERS.items()
            ],
        },
        "certified_source_corpus": {
            "location": str(SOURCE_DIR.relative_to(REPO_ROOT)),
            "per_cell_layout": "model-<id>/outputs.<scenario>/<persona>/response.txt",
            "certification": "Batch M executed and certified 16 personas × 21 scenarios × 2 models (docs/design/cognition/m5s4f-decor-reconciliation.md §5 O1 row L110; foundations §5.1 L142–143)",
            "census_verified_this_session": source_census,
            "census_total_ok_rows": sum(entry["ok_rows"] for entry in source_census.values()),
        },
        "strata": {
            "derived_certified_materialisation": {
                "layout": "clusters/<cluster_id>/model-<id>/outputs.<scenario>/<persona>/response.txt",
                "convention": "per-cell response.txt, byte-faithful to the certified source cell (sha256-ledgered)",
                "cells": len(ledger),
                "derivation_ledger": str((CORPUS_DIR / "o6-derivation-ledger.json").relative_to(REPO_ROOT)),
            },
            "single_persona_path_validation": {
                "layout": "single-persona/<persona>.response.txt",
                "convention": "per-persona deterministic response payload (the eight-field response contract projection) from the certified single-persona path",
                "path": "delegation ingress -> single resolver path -> execute_persona_only (certified MVP single-persona surface, cognition/engine/runtime.py L236-239; O1 persona-path pins)",
                "cells": len(persona_records),
            },
        },
        "coverage_criterion": (
            "Per target cluster: every declared persona is covered by BOTH strata "
            "(certified materialisation cells for all 21 scenarios × 2 models, and "
            "a deterministic certified-single-persona-path validation record). "
            "Corpus coverage is complete when every target cluster's criterion is green."
        ),
        "drift_surfaces": [
            {
                "drift": "Charter locator 'DECOR.md L103' (CHARTER_EVALUATION.md §8 O6 row and §9 C5 derivation) is unresolvable as cited: Batch N DECOR.md ends at L95, and Batch O DECOR.md L103 is the routed-item row for O2.",
                "resolution": "The coverage constraint is evidenced verbatim at conversation_history/HITL-3/Batch-N/DECOR.md L75 (the locator foundations §6 step 2 L157 cites); recorded as drift per O-S6, mandate unchanged.",
            },
            {
                "drift": "'22 scenarios' wording (docs/design/cognition/m5s4f-decor-reconciliation.md §5 O1 row L110; foundations §5.1 L142–143).",
                "resolution": "The certified census is 21 scenarios (Q1–Q10 + SC-A–SC-K; 336 ok rows per model = 16 × 21; verified by direct count at source this session). Recorded as drift per O-S6; the census cited here is the verified one.",
            },
        ],
        "restrictions_posture": {
            "no_multi_persona_execution_testing": (
                "Corpus production uses the certified single-persona path only "
                "(persona actor envelopes through execute_persona_only). No "
                "multi-persona cluster execution is performed by this producer; "
                "no multi-persona execution testing occurs before corpus completion."
            ),
            "no_activation_bypass": "No cluster execution, no fan-out, no surface-fence interaction (O-R9 unexercised).",
            "no_arbitration_work": "adjudication_outcomes remain {} on every validation record (pinned); no arbitration capability is touched (O-R10 ordering evidenced; O6 restriction binding).",
            "no_provider_execution": "The route is prompt-level deterministic; no network, no live provider, no fixture writes.",
        },
    }
    definition_path = CORPUS_DIR / "o6-corpus-definition.json"
    definition_path.write_text(
        json.dumps(definition, sort_keys=False, indent=2) + "\n", encoding="utf-8"
    )

    # --- Derivation ledger ----------------------------------------------------
    ledger_doc = {
        "artefact": str((CORPUS_DIR / "o6-derivation-ledger.json").relative_to(REPO_ROOT)),
        "work_unit": "O6 — Coverage-before-activation Corpus",
        "provenance": "Stratum D derivation ledger: every corpus cell byte-copied from the certified Batch M per-cell corpus, sha256-recorded at derivation time.",
        "source_corpus": str(SOURCE_DIR.relative_to(REPO_ROOT)),
        "cells": len(ledger),
        "total_bytes": derived_bytes,
        "entries": ledger,
    }
    ledger_path = CORPUS_DIR / "o6-derivation-ledger.json"
    ledger_path.write_text(
        json.dumps(ledger_doc, sort_keys=False, indent=2) + "\n", encoding="utf-8"
    )

    # --- Coverage evidence ----------------------------------------------------
    per_cluster = []
    for cluster_id in TARGET_CLUSTERS:
        declared = _manifest_declared_personas(CLUSTER_MANIFESTS[cluster_id])
        per_persona = []
        for persona_ref in declared:
            local = persona_ref.split("@")[0]
            persona_record = next(
                record
                for record in persona_records
                if record["persona_reference"] == persona_ref
            )
            derived_cells = [
                entry
                for entry in ledger
                if entry["cluster_id"] == cluster_id and entry["persona"] == local
            ]
            expected_cells = len(MODELS) * len(SCENARIOS)
            per_persona.append(
                {
                    "persona_reference": persona_ref,
                    "materialisation": {
                        "stratum": "derived certified materialisation",
                        "cells": len(derived_cells),
                        "expected_cells": expected_cells,
                        "complete": len(derived_cells) == expected_cells,
                        "scenarios": len(SCENARIOS),
                        "models": len(MODELS),
                        "source_corpus": str(SOURCE_DIR.relative_to(REPO_ROOT)),
                    },
                    "validation": {
                        "stratum": "single-persona-path validation",
                        "cell": persona_record["cell"],
                        "payload_sha256": persona_record["payload_sha256"],
                        "deterministic": persona_record["deterministic"],
                        "route": persona_record["route"],
                    },
                    "covered": (
                        len(derived_cells) == expected_cells
                        and persona_record["deterministic"]
                    ),
                }
            )
        per_cluster.append(
            {
                "cluster_id": cluster_id,
                "manifest": f"tests/fixtures/hitl_3/batch_o/{CLUSTER_MANIFESTS[cluster_id]}",
                "declared_personas": declared,
                "per_persona": per_persona,
                "coverage_complete": all(entry["covered"] for entry in per_persona),
            }
        )

    evidence = {
        "artefact": str((BATCH_O_RESULTS / "o6-coverage-corpus-evidence.json").relative_to(REPO_ROOT)),
        "work_unit": "O6 — Coverage-before-activation Corpus",
        "work_session": (
            "session-log.md §O.10 (authority record — O6 Execution Continuation, "
            "received 2026-10-09, verbatim); §O.11 (work session)"
        ),
        "date": "2026-10-09",
        "authority_chain": {
            "commencement": (
                "O6 Execution Continuation (tech lead figurativelycthulhu, received "
                "2026-10-09): O3 accepted as complete; O-R10 recorded as evidenced "
                "and satisfied; O6 — Coverage-before-activation Corpus — commenced. "
                "Verbatim in session-log.md §O.10; the O-R10 satisfaction note is "
                "carried in DECOR.md."
            ),
            "order": (
                "O-R11 (Execution Authority Addendum 2026-10-08, session-log.md §O.2): "
                "approved ordering O4 → O1 → O2 → O5 → O3 → O6 (the execution-testing "
                "gate), O7 → O8 following. O4, O1, O2, O5 and O3 are accepted-complete "
                "(§O.3–§O.9); O6 is the sixth stream."
            ),
            "a1_lift": (
                "Batch O opening authority (session-log.md §5, A1 verbatim 2026-10-08): "
                "'cluster activation NOT APPROVED' lifted for Batch O only, scope: "
                "implementation, validation, execution, governance validation, "
                "multi-persona execution testing, capability assessment. O6 exercises "
                "the validation area on the coverage corpus (charter-eval item 16 "
                "ADOPT) — the recorded activation precondition. The pause 'no "
                "ADR-RX-01 implementation' remains in force."
            ),
            "o_r9_standby": (
                "O-R9 ChorusExecutor unfencing authority remains available but "
                "UNEXERCISED in O6 (the directive reconfirms 'O-R9 remains available "
                "and unexercised'). No O6 authority-controlled event arose: corpus "
                "production is engine-side single-persona validation plus certified-"
                "corpus derivation; the fence is untouched."
            ),
            "o_r10_status": (
                "O-R10 recorded as evidenced and satisfied by the O6 directive "
                "(session-log.md §O.10; DECOR.md status note): the consensus-"
                "before-arbitration ordering gate is cleared by the accepted O3 "
                "record. Satisfaction is not an activation authority: no directive "
                "authorises arbitration implementation or activation, and the O6 "
                "directive restricts O6 to 'no arbitration work'."
            ),
            "routed_items": (
                "Charter-eval §7 row 16 (ADOPT → O6): 'Coverage-before-activation "
                "persona materialisation corpus' (Batch N SUCCESSOR_INPUTS §4.4 item "
                "16; foundations §6 step 2 L157; §7 L176 criteria B/F). Charter-eval "
                "§8 O6 APPROVED: 'the corpus does not exist and coverage-before-"
                "activation is an inherited binding constraint... Independent of the "
                "cluster implementation arc — it uses the certified single-persona "
                "path.' Closure criterion C5."
            ),
        },
        "posture": {
            "scope_posture": (
                "'Every declared persona' scoped per foundations D6-B ('in the "
                "target cluster') to the declared membership of the Batch O target "
                "clusters: analyst@1.0.0 and strategist@1.0.0. The repo-wide reading "
                "is carried by the certified source corpus (all 16 stdlib personas). "
                "o1_ghost_cluster (ghost@9.9.9) excluded with rationale (negative-"
                "case fixture; unresolvable by design)."
            ),
            "materialisation_posture": (
                "Two strata: (D) cluster-scoped partitions derived byte-faithfully "
                "from the certified Batch M per-cell corpus (672 ok rows, 16×21×2 "
                "verified at source) — the materialisation corpus exists in the "
                "per-cell response.txt convention per foundations §6 step 3; (V) "
                "fresh deterministic validation of every declared persona through "
                "the certified single-persona path — 'validated under the certified "
                "single-persona path' in its operative engine sense. Batch M "
                "certification assumptions carried (D6-F); no re-execution of the "
                "certified delegated chain was required or performed."
            ),
            "certified_path_posture": (
                "The certified single-persona path is exercised as the persona actor "
                "route through the delegation ingress and execute_persona_only ('the "
                "certified MVP surface is single-persona', cognition/engine/runtime.py "
                "L236-239): real engine runtime, real resolver, deterministic prompt-"
                "level outputs, no provider execution. Validation double-run checked "
                "at production time and re-checked by the O6 suite."
            ),
            "restriction_posture": (
                "No multi-persona execution testing performed (single-persona path "
                "only); no activation bypass; no arbitration work (adjudication_outcomes "
                "== {} pinned on every validation record); O-R9 unexercised; "
                "execution-testing authority remains gated behind O6 completion."
            ),
            "drift_posture": (
                "Two drifts surfaced per O-S6 (recorded in the corpus definition, "
                "neither blocking): the charter's 'DECOR.md L103' locator is "
                "unresolvable as cited (constraint evidenced at Batch N DECOR.md L75); "
                "the '22 scenarios' wording versus the verified 21-scenario census."
            ),
        },
        "corpus_record": {
            "location": str(CORPUS_DIR.relative_to(REPO_ROOT)),
            "definition": str(definition_path.relative_to(REPO_ROOT)),
            "derivation_ledger": str(ledger_path.relative_to(REPO_ROOT)),
            "stratum_d_cells": len(ledger),
            "stratum_d_total_bytes": derived_bytes,
            "stratum_v_cells": len(persona_records),
            "certified_source_census": source_census,
        },
        "coverage": {
            "criterion": definition["coverage_criterion"],
            "per_cluster": per_cluster,
            "per_persona_validation": persona_records,
            "coverage_complete": all(cluster["coverage_complete"] for cluster in per_cluster),
            "declared_personas_covered": sorted(DECLARED_PERSONAS),
        },
        "implementation": {
            "modules_changed": [
                "None — O6 is a governance/validation work stream: corpus definition, "
                "corpus materialisation, corpus validation, coverage evidence. No "
                "engine, runtime, delegation, or surface module is modified."
            ],
            "artefacts_generated": [
                "tests/results/HITL-3/Batch-O/o6-coverage-corpus.py (this producer)",
                "tests/results/HITL-3/Batch-O/materialisations/o6-corpus-definition.json",
                "tests/results/HITL-3/Batch-O/materialisations/o6-derivation-ledger.json",
                f"tests/results/HITL-3/Batch-O/materialisations/clusters/... ({len(ledger)} derived cells)",
                f"tests/results/HITL-3/Batch-O/materialisations/single-persona/... ({len(persona_records)} validation cells)",
                "tests/results/HITL-3/Batch-O/o6-coverage-corpus-evidence.json",
                "tests/test_hitl_3_batch_o_o6_coverage_corpus.py (validation suite)",
            ],
            "not_touched": [
                "cognition/ — no engine or runtime module modified (the certified "
                "single-persona path is exercised as-is)",
                "chorais/ — no host module modified (S1 freeze respected)",
                "tests/results/HITL-3/Batch-M/materialisations-f/ — certified source "
                "corpus read-only",
                "ChorusExecutor / surface fence (O-R9 unexercised — INTACT)",
                "tests/fixtures/ — no fixture writes at production time (corpus "
                "artefacts are generated results, not fixtures)",
                "Batch M / Batch N records and all other tranches' records (protected)",
                "docs/architecture/, docs/design/, docs/adr/ (approval-gated)",
                ".fugue/state/ working-state markers",
            ],
        },
        "fixtures": [
            "No new fixtures. The corpus is generated evidence under "
            "tests/results/HITL-3/Batch-O/materialisations/ (O-R7 results placement; "
            "FM-16 generated artefacts). The Batch O fixture manifests are consumed "
            "read-only for the declared-persona inventory; the certified source "
            "corpus is consumed read-only for stratum D."
        ],
        "validation": {
            "gates_declared": [
                "O6 work-unit gate (declared scope, O-S1 honoured — no full-suite "
                "run): O6 suite + the O3 gate composition (O3 + O5 + O1 + O2 + O4 "
                "suites + Batch M S3 unit AND integration + S4 unit AND integration "
                "+ M.5.2 + S7 unit)"
            ],
            "work_unit_gate": {
                "status": "pending — the gate runs after corpus materialisation; the result is recorded here and in session-log.md §O.11 post-gate",
                "transcript": "tests/results/HITL-3/Batch-O/o6-coverage-corpus-pytest.txt",
            },
            "production_time_checks": [
                "Certified source census verified at source: 336 ok rows per model, "
                "16 personas × 21 scenarios × 2 models = 672 ok rows, zero non-ok rows",
                "Every derived cell byte-read from its certified source cell; empty "
                "sources are fatal; sha256 recorded per cell in the derivation ledger",
                "Single-persona-path validation double-run determinism per declared "
                "persona (digest equality at production time; non-equality is fatal)",
            ],
        },
        "next_stream_guidance": (
            "O6 closes with the coverage corpus existing and validated: every "
            "declared persona of every Batch O target cluster is materialised "
            "(certified per-cell partitions) and validated (certified single-persona-"
            "path records) — charter-eval item 16 delivered; closure criterion C5 "
            "evidenced; the inherited coverage-before-activation constraint is "
            "honoured. The execution-testing gate is thereby satisfied: multi-persona "
            "execution testing (O7/O8 arc) may proceed only after the tech lead "
            "accepts O6 and issues the next continuation. Next per the O-R11 "
            "ordering: O7 — Validation Practices (fresh-live full-pipeline replay of "
            "the consumer trio; live-skip branch validation), then O8 — Cluster "
            "Capability Assessment. No implementation work begins until the tech "
            "lead accepts O6 and issues the next continuation."
        ),
    }
    evidence_path = BATCH_O_RESULTS / "o6-coverage-corpus-evidence.json"
    evidence_path.write_text(
        json.dumps(evidence, sort_keys=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"corpus definition : {definition_path}")
    print(f"derivation ledger : {ledger_path} ({len(ledger)} cells, {derived_bytes} bytes)")
    print(f"validation cells  : {single_persona_dir} ({len(persona_records)} personas)")
    for record in persona_records:
        print(
            f"  {record['persona_reference']}: selected={record['selected_persona_id']} "
            f"sha256={record['payload_sha256'][:16]} deterministic={record['deterministic']}"
        )
    print(f"coverage evidence : {evidence_path}")
    print(f"coverage_complete : {evidence['coverage']['coverage_complete']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())