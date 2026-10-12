"""O7 evidence derivation — Validation Practices (HITL-3 Batch O).

Authority (verbatim record, conversation_history/HITL-3/Batch-O/session-log.md
§O.12): the O7 Execution Continuation (tech lead figurativelycthulhu, received
2026-10-09) accepted O6 as complete, accepted the execution-testing gate
(Charter Evaluation C5, R2; Foundations D6-B, D6-F) as satisfied, and
commenced O7 — Validation Practices:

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
Validation Practices | APPROVED") → §O.12 directive. The directive's three
added scope areas are exercised ON the governed cluster path (the O1–O5
materialised route), not as new capability implementation (§O.12
interpretation notes).

Phases (this producer):

  A  fresh-live consumer-trio replay (live, reachability-gated) — closes
     capability assessment §8 L228 ("What has not happened is the trio
     executed in full against a fresh live crossing in one session"): the
     certified D-6 corpus crossing machinery
     (tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py ``_execute_pair``
     — the same code the corpus was produced with, imported read-only) performs
     FRESH live crossings (declared Batch O personas × Q1 × the two corpus
     models), and the consumer trio — structured_consumption (N3) →
     output_conformance (N4) → parsing_robustness (N5) — is executed in full
     on each fresh output in the SAME run. Fresh outputs are
     sampling-non-deterministic (design doc §5 L104): the replay validates the
     fresh output through the modules; it NEVER byte-compares against the
     corpus (the corpus remains the corpus-replay basis, Batch N). The fresh
     output text is persisted because it is the artefact under replay (the
     N1-persisted-response improvement candidate applied where the evidence
     grade requires it).

  B  live-skip branch validation — closes N1-work-unit.md §9 R3 L224 ("the
     reachability-gated skip path was declared but not exercised"), charter
     evaluation R7, and closure criterion C6: the declared gate mechanism
     (urlopen ``/api/tags``, N1 shape) is exercised on BOTH branches — the
     LIVE endpoint (proceed) and an unroutable fixture endpoint (skip) — and
     the declared skip semantics are executed end-to-end through pytest
     itself: a generated probe module carries the N1-shaped
     ``@pytest.mark.skipif`` live class; its recorded transcript must show the
     live branch SKIPPED — never failed, never executed, never fabricated.

  C  cluster execution / governance / evidence records (offline,
     deterministic) — the directive's three added areas, exercised on the
     governed cluster path: envelope-level executions (o1_probe ungoverned;
     o5_governed authored carriage) and loud refusals (o5_fenced authored
     ceiling; envelope ceiling; governance denial; provider-transport
     refusal), orchestrator-level consensus-record / governance-stamp /
     trace-event evidence, risk-level carriage, and determinism (double-run).

  D  cluster-evidence cross-check against the O6 coverage corpus: every
     derived corpus cell re-verified sha256-against-ledger and
     byte-against-certified-source; both strata checked per target cluster;
     executed membership ⊆ corpus-covered declared personas.

Restrictions honoured here: no arbitration implementation (adjudication
outcomes pinned empty on every record; no arbitration capability touched —
O-R10 ordering evidenced, satisfaction ≠ activation authority); no
response-contract expansion (the ratified eight-field DelegationResponse is
consumed, never amended); no D-8 register amendment (identity echoed verbatim
via compute_delegation_identity, never re-derived by the engine — pinned, not
changed); no capability-assessment activity (validation and evidence framing
only — no truth-scale, claim-triage, or capability-grade content).

Live-evidence gating convention (Batch N methodology improvement 2, N1
process report): this producer declares its gate, asserts properties rather
than persisting unverifiable content, discloses any non-executed live branch
as an evidence gap, and never fabricates live content.

AC-1 posture: live crossings use the REMOTE endpoint exclusively (never
localhost, Batch M §21.7). The unroutable ``127.0.0.1:1`` endpoint in Phase B
is a deterministic negative-gate fixture ONLY — no live crossing ever targets
it.

No Batch M / Batch N / other-tranche artefact is modified; this producer owns
only its own O7 artefact paths. O7 implements no product code: the only
generated code artefacts are this producer and the Phase-B probe module, both
under tests/results/HITL-3/Batch-O/.

Run from repository root:

    OLLAMA_ENDPOINT=http://192.168.68.86:11434/api/generate \\
    OLLAMA_MODEL=gemma4:12b \\
    .venv/bin/python tests/results/HITL-3/Batch-O/o7-validation-practices.py

Post-gate (programmatic gate recording, FM-16):

    .venv/bin/python tests/results/HITL-3/Batch-O/o7-validation-practices.py \\
        --record-gate tests/results/HITL-3/Batch-O/o7-validation-practices-pytest.txt <passed> <failed>
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[4]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from cognition.delegation import ActorType, DelegationRequest  # noqa: E402
from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402

from chorais.execution.x9_enforcement_runtime import (  # noqa: E402
    begin_x9_trace_collection,
    end_x9_trace_collection,
    get_x9_trace_snapshot,
)
from chorais.natos.execution_identity import compute_delegation_identity  # noqa: E402
from chorais.runtime.output_conformance import (  # noqa: E402
    check_governance_envelope,
    classify_declared_fields,
    conform_output,
    summarise_field_conformance,
)
from chorais.runtime.parsing_robustness import (  # noqa: E402
    failure_mode_summary,
    robustness_report,
)
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from chorais.runtime.structured_consumption import extract_structured  # noqa: E402

RESULTS = Path(__file__).resolve().parent
MATERIALISATIONS = RESULTS / "materialisations"
FRESH_DIR = MATERIALISATIONS / "o7-fresh-live"
EXEC_DIR = MATERIALISATIONS / "o7-cluster-executions"
EVIDENCE_PATH = RESULTS / "o7-validation-practices-evidence.json"
PROBE_PATH = RESULTS / "o7-liveskip-probe.py"
PROBE_TRANSCRIPT_PATH = RESULTS / "o7-liveskip-probe-pytest.txt"

BATCH_M = RESULTS.parent / "Batch-M"
D6_SCRIPT = BATCH_M / "m5s4d6-provider-corpus.py"
F_DIR = BATCH_M / "materialisations-f"

O6_CORPUS_DEFINITION = MATERIALISATIONS / "o6-corpus-definition.json"
O6_DERIVATION_LEDGER = MATERIALISATIONS / "o6-derivation-ledger.json"

# Recorded corpus model convention (m5s4f-natural-completion.py L130).
AUTHORIZED_MODELS = {"gemma4:12b": "a", "gemma4:26b": "b"}
UNROUTABLE_ENDPOINT = "http://127.0.0.1:1"  # negative-gate fixture ONLY (AC-1 note)

# Fresh-live crossing plan: declared Batch O personas × Q1 (no pinned firing —
# PINNED_FIRING has no Q1 entry, so the executed prompt must byte-match the
# accepted corpus prompt) × both corpus models.
CROSSINGS = [
    ("analyst", "Q1", "gemma4:12b"),
    ("strategist", "Q1", "gemma4:12b"),
    ("analyst", "Q1", "gemma4:26b"),
]

# Governed-cluster-path harness constants (mirror the O1/O3/O5 suites).
QUERY = "Summarise the incident cluster positions"
STAGE_ID = "cognition.cli"
O1_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json"
GOVERNED_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o5-governed-cluster-manifest.json"
FENCED_MANIFEST_REF = "path:tests/fixtures/hitl_3/batch_o/o5-fenced-cluster-manifest.json"
MEMBER_IDS = ("analyst", "strategist")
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

PRODUCER_STARTED_UTC = datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_text(text: str) -> str:
    return _sha256_bytes(text.encode("utf-8"))


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _canonical(value: Any) -> Any:
    """JSON-round-trip canonicalisation (sorted keys) for deterministic records."""
    return json.loads(json.dumps(value, sort_keys=True, default=str))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _load_d6() -> Any:
    """Import the certified D-6 corpus producer module read-only (n4 pattern)."""
    spec = importlib.util.spec_from_file_location("m5s4d6_provider_corpus_o7_evidence", D6_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _env() -> tuple[str, str, str]:
    """Recorded live-env convention (m5s4f _env L328–341): remote endpoint only."""
    endpoint = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    model = os.environ.get("OLLAMA_MODEL", "").strip()
    if not endpoint or not model:
        raise SystemExit("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
    if "localhost" in endpoint or "127.0.0.1" in endpoint:
        raise SystemExit("FATAL: O7 live phases must use the remote endpoint (never localhost)")
    if endpoint.rstrip("/").endswith("/api/generate"):
        base = endpoint[: -len("/api/generate")]
    else:
        base = endpoint.rstrip("/")
    if model not in AUTHORIZED_MODELS:
        raise SystemExit(
            f"FATAL: model {model!r} is not a recorded corpus model "
            f"(recorded: {sorted(AUTHORIZED_MODELS)})"
        )
    return endpoint, base, model


def _reachability_gate(base: str) -> dict[str, Any]:
    """The declared gate mechanism (N1 _remote_reachable shape, L305–310)."""
    try:
        with urllib.request.urlopen(f"{base}/api/tags", timeout=5) as response:
            status = getattr(response, "status", 200)
            return {"reachable": status == 200, "status": status, "error": None}
    except Exception as exc:  # noqa: BLE001 — the gate is total by declaration
        return {
            "reachable": False,
            "status": None,
            "error": f"{type(exc).__name__}: {exc}",
        }


class _Checks:
    """Production-time checks (loud; recorded)."""

    def __init__(self) -> None:
        self.results: list[dict[str, Any]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.results.append({"check": name, "ok": bool(ok), "detail": detail})
        if not ok:
            raise AssertionError(f"O7 production-time check failed: {name} — {detail}")

    def summary(self) -> dict[str, Any]:
        return {
            "total": len(self.results),
            "all_passed": all(r["ok"] for r in self.results),
            "checks": self.results,
        }


# ---------------------------------------------------------------------------
# Governed-cluster-path harness (mirrors the O1/O3/O5 envelope harness)
# ---------------------------------------------------------------------------


def _identity(actor_reference: str, *, execution_id: str) -> str:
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


def _c3_chain(response: dict[str, Any], actor_reference: str, execution_id: str) -> dict[str, Any]:
    """The closure-criterion C3 chain, evidenced from one delegated execution."""
    payload = response["payload"]
    outputs = payload["outputs"]
    return {
        "declare": {
            "actor_type": "cluster",
            "actor_reference": actor_reference,
            "request_executed": True,
        },
        "route": {
            "envelope_type": response["envelope_type"],
            "dispatch": "cluster actor → _execute_cluster_delegation (O1 route)",
        },
        "fan_out": {
            "ranked_persona_ids": list(outputs["ranked_persona_ids"]),
            "declared_membership": list(MEMBER_IDS),
            "membership_matches_manifest": set(outputs["ranked_persona_ids"]) == set(MEMBER_IDS),
        },
        "coordinate": {
            "selected_persona_id": outputs["selected_persona_id"],
            "selection_is_ranked_first": (
                outputs["selected_persona_id"] == outputs["ranked_persona_ids"][0]
            ),
            "consensus_via_outputs": True,
        },
        "forward": {
            "response_envelope_id": response["id"],
            "identity_echo_derives_id": response["id"]
            == f"delegation-response-{_identity(actor_reference, execution_id=execution_id)}",
            "adjudication_outcomes": payload["adjudication_outcomes"],
        },
    }


def _envelope_execution_record(
    actor_reference: str,
    *,
    execution_id: str,
    governance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """One envelope-level cluster execution (deterministic, offline)."""
    envelope = _cluster_envelope(
        actor_reference, execution_id=execution_id, governance=governance
    )
    response = CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO)
    payload = response["payload"]
    expected_identity = _identity(actor_reference, execution_id=execution_id)
    record = {
        "execution_id": execution_id,
        "actor_reference": actor_reference,
        "governance": _canonical(governance or {}),
        "request_envelope_id": envelope.get("id"),
        "response_envelope_id": response["id"],
        "response_envelope_type": response["envelope_type"],
        "trace_hash": response.get("trace_hash"),
        "payload": _canonical(payload),
        "identity_echo": {
            "expected_identity": expected_identity,
            "echoed_identity": payload.get("replay_metadata", {}).get("delegation_identity"),
            "echoed_verbatim": (
                payload.get("replay_metadata", {}).get("delegation_identity")
                == expected_identity
                and payload.get("replay_metadata", {}).get("delegation_counter") == 1
            ),
        },
        "governance_outcomes": payload.get("governance_outcomes"),
        "adjudication_outcomes": payload.get("adjudication_outcomes"),
        "outputs_keys": sorted(payload.get("outputs", {})),
        "c3_chain": _c3_chain(response, actor_reference, execution_id),
        "generated_utc": _utc(),
    }
    checks = _Checks()
    checks.check(
        f"{execution_id}: response envelope type is delegation.response",
        record["response_envelope_type"] == "delegation.response",
        record["response_envelope_type"],
    )
    checks.check(
        f"{execution_id}: D-8 identity echoed verbatim (counter + identity)",
        record["identity_echo"]["echoed_verbatim"],
        json.dumps(record["identity_echo"], sort_keys=True),
    )
    checks.check(
        f"{execution_id}: outputs carry the cluster output keys",
        set(record["outputs_keys"]) == CLUSTER_OUTPUT_KEYS,
        str(record["outputs_keys"]),
    )
    checks.check(
        f"{execution_id}: adjudication outcomes empty (O-R10 — arbitration inert)",
        record["adjudication_outcomes"] == {},
        str(record["adjudication_outcomes"]),
    )
    checks.check(
        f"{execution_id}: C3 chain complete and consistent",
        all(
            [
                record["c3_chain"]["fan_out"]["membership_matches_manifest"],
                record["c3_chain"]["coordinate"]["selection_is_ranked_first"],
                record["c3_chain"]["forward"]["identity_echo_derives_id"],
            ]
        ),
        json.dumps(record["c3_chain"], sort_keys=True),
    )
    record["checks"] = checks.summary()
    return record


def _refusal_record(
    label: str,
    actor_reference: str,
    *,
    execution_id: str,
    governance: dict[str, Any] | None = None,
    provider_transport: bool = False,
) -> dict[str, Any]:
    """One loud-refusal record (the refusal is the evidence)."""
    envelope = _cluster_envelope(
        actor_reference, execution_id=execution_id, governance=governance
    )
    try:
        if provider_transport:
            CognitionEngineRuntime().execute_delegation(
                envelope,
                repo_root=REPO,
                provider_transport=lambda artefact: {
                    "provider_name": "fixture",
                    "output_text": "refused-before-use",
                },
            )
        else:
            CognitionEngineRuntime().execute_delegation(envelope, repo_root=REPO)
    except Exception as exc:  # noqa: BLE001 — the refusal IS the record
        cause = exc.__cause__
        record = {
            "execution_id": execution_id,
            "label": label,
            "actor_reference": actor_reference,
            "governance": _canonical(governance or {}),
            "refused": True,
            "exception": type(exc).__name__,
            "message": str(exc),
            "cause": str(cause) if cause is not None else None,
            "generated_utc": _utc(),
        }
        checks = _Checks()
        checks.check(
            f"{execution_id}: refusal is loud (non-empty message)",
            bool(record["message"]),
            record["message"],
        )
        record["checks"] = checks.summary()
        return record
    raise AssertionError(f"O7 production-time check failed: {label} — expected loud refusal, none raised")


def _orchestrator_execution_record(
    actor_reference: str,
    *,
    execution_id: str,
    governance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """One orchestrator-level execution with the full engine-boundary evidence.

    Drives the same code path ``_execute_cluster_delegation`` drives (ingress →
    single-resolver cluster resolution → member resolution → delegation
    execution context → authored carriage → orchestrator ``execute``) and
    records the engine-boundary evidence: the first-class consensus record,
    the governance metadata, the output payload, and the trace events.
    """
    envelope = _cluster_envelope(
        actor_reference, execution_id=execution_id, governance=governance
    )
    runtime = CognitionEngineRuntime()
    request = runtime._delegation_ingress(envelope)
    cluster = runtime._resolve_delegation_actor(
        request, repo_root=REPO, runtime_hub=None, accept_cluster=True
    )
    members = runtime._resolve_cluster_members(cluster, repo_root=REPO)
    context = runtime._delegation_execution_context(request)
    context = runtime._apply_authored_governance_carriage(cluster, request, context)
    result = runtime.execute(cluster, members, context)

    consensus = _canonical(result.metadata.get("consensus"))
    governance_meta = _canonical(result.metadata.get("governance"))
    output_payload = _canonical(result.output_payload)
    trace_events = [
        {
            "event_index": event.event_index,
            "stage": event.stage,
            "subsystem": getattr(event, "subsystem", None),
            "event_type": event.event_type,
            "payload": _canonical(event.payload),
            "determinism_hash": getattr(event, "determinism_hash", None),
        }
        for event in result.trace.events
    ]
    admissibility_events = [
        event for event in trace_events if event["stage"] == "evaluate_cluster_admissibility"
    ]
    consensus_events = [
        event for event in trace_events if event["event_type"] == "consensus_aggregated"
    ]
    cluster_events = [
        event for event in trace_events if event["event_type"] == "cluster_executed"
    ]
    record = {
        "execution_id": execution_id,
        "actor_reference": actor_reference,
        "governance_input": _canonical(governance or {}),
        "resolved_member_references": sorted(
            {getattr(member, "persona_id", str(member)) for member in members}
        ),
        "cluster_id": output_payload.get("cluster_prompt", {}).get("cluster", {}).get("cluster_id"),
        "consensus_record": consensus,
        "governance_metadata": governance_meta,
        "output_payload": output_payload,
        "trace_hash": result.trace_hash,
        "trace_event_types": sorted({event["event_type"] for event in trace_events}),
        "admissibility_events": admissibility_events,
        "consensus_trace_events": consensus_events,
        "cluster_trace_events": cluster_events,
        "arbitration_inert": {
            "adjudication_in_payload": False,
            "no_arbitration_trace_events": not any(
                "arbitrat" in str(event["event_type"]).lower()
                or "adjudicat" in str(event["event_type"]).lower()
                for event in trace_events
            ),
        },
        "generated_utc": _utc(),
    }
    checks = _Checks()
    checks.check(
        f"{execution_id}: consensus record carries the exact six-key surface",
        set(consensus) == CONSENSUS_RECORD_KEYS,
        str(sorted(consensus)),
    )
    checks.check(
        f"{execution_id}: consensus record agrees with the executed output "
        "(one decision, two views)",
        list(consensus["ranked_persona_ids"]) == list(output_payload["ranked_persona_ids"])
        and consensus["selected_persona_id"] == output_payload["selected_persona_id"],
        json.dumps({"consensus": consensus, "outputs": output_payload}, sort_keys=True)[:400],
    )
    checks.check(
        f"{execution_id}: aggregation mode is weighted_persona (O-R10)",
        consensus["aggregation_mode"] == "weighted_persona",
        str(consensus["aggregation_mode"]),
    )
    checks.check(
        f"{execution_id}: exactly one admissibility evaluation is recorded in the trace",
        len(admissibility_events) == 1,
        str(len(admissibility_events)),
    )
    checks.check(
        f"{execution_id}: exactly one cluster_executed trace event",
        len(cluster_events) == 1,
        str(len(cluster_events)),
    )
    checks.check(
        f"{execution_id}: no arbitration/adjudication trace events (O-R10)",
        record["arbitration_inert"]["no_arbitration_trace_events"],
        str(record["trace_event_types"]),
    )
    record["checks"] = checks.summary()
    return record


# ---------------------------------------------------------------------------
# Phase A — fresh-live consumer-trio replay
# ---------------------------------------------------------------------------


def phase_fresh_live(endpoint: str, base: str, model: str) -> dict[str, Any]:
    d6 = _load_d6()

    FRESH_DIR.mkdir(parents=True, exist_ok=True)
    # X9 session-log redirection (N1 fixture pattern): the crossing's X.9
    # enforcement decisions are captured into the O7 materialisations area.
    import chorais.execution.x9_enforcement_runtime as x9rt

    x9rt._X9_SESSION_LOG_PATH = FRESH_DIR / "x9-o7-fresh-live.md"

    gate = _reachability_gate(base)
    if not gate["reachable"]:
        # The declared live-evidence gating convention: disclose, never fabricate.
        disclosure = {
            "executed": False,
            "gate": gate,
            "disclosure": (
                "remote Ollama endpoint unreachable at production time — the "
                "fresh-live consumer-trio replay was NOT executed; evidence gap "
                "disclosed, never fabricated (evidence-over-momentum, "
                "execution-model §1; N1 live-evidence gating convention)"
            ),
        }
        _write_json(FRESH_DIR / "fresh-live-skipped.json", disclosure)
        return {"executed": False, "disclosure": disclosure}

    # Model inventory from the live host (environment evidence).
    with urllib.request.urlopen(f"{base}/api/tags", timeout=10) as response:
        inventory = json.loads(response.read().decode("utf-8"))
    available_models = sorted(entry.get("name", "") for entry in inventory.get("models", []))
    inventory_record = {
        "endpoint_base": base,
        "available_models": available_models,
        "corpus_models_present": {
            m: (m in available_models) for m in sorted(AUTHORIZED_MODELS)
        },
    }

    crossing_records: list[str] = []
    fresh_reports: list[dict[str, Any]] = []
    phase_checks = _Checks()
    for persona, scenario, crossing_model in CROSSINGS:
        tag = AUTHORIZED_MODELS[crossing_model]
        label = f"{persona}-{scenario}-model-{tag}"
        begin_x9_trace_collection(trace_envelope_ref=f"trace:o7:fresh-live:{label}")
        try:
            rec = d6._execute_pair(persona, scenario, endpoint, crossing_model)
        finally:
            snapshot = get_x9_trace_snapshot()
            end_x9_trace_collection()
        decisions = list(snapshot.get("enforcement_decisions") or [])
        call_sites = sorted({str(d.get("call_site")) for d in decisions})

        output = str(rec["output"])
        raw_summary = dict(rec["raw_summary"] or {})
        done_reason = raw_summary.get("done_reason")
        fields_meta = (d6._d6_io_contract(persona, scenario) or {}).get("fields") or {}

        # The consumer trio, in full, on the FRESH output — same run.
        projection = extract_structured(output, fields_meta, done_reason)
        n4_report = conform_output(
            output, declared_fields=fields_meta, done_reason=done_reason
        )
        envelope_report = check_governance_envelope(rec.get("carriage"))
        n5_report = robustness_report(
            output, declared_fields=fields_meta, done_reason=done_reason
        )
        field_records = classify_declared_fields(output, fields_meta)
        totals = summarise_field_conformance(field_records)
        fresh_reports.append(n5_report)

        corpus_cell = F_DIR / f"model-{tag}" / f"outputs.{scenario}" / persona / "response.txt"
        corpus_sha = _sha256_file(corpus_cell) if corpus_cell.exists() else None
        fresh_sha = _sha256_text(output)

        # Production-time checks (loud — the producer fails on any violation).
        phase_checks.check(
            f"{label}: exactly one delegated provider call (certified machinery)",
            rec["provider_name"] == "ollama" and rec["latency_ms"] >= 0,
            f"provider={rec['provider_name']} latency_ms={rec['latency_ms']}",
        )
        phase_checks.check(
            f"{label}: fresh output is non-empty and model-mediated",
            bool(output.strip()),
            f"chars={rec['output_chars']}",
        )
        phase_checks.check(
            f"{label}: no stub/fabrication markers in the fresh output",
            not any(
                marker in output
                for marker in ("OLLAMA_RUNTIME", "PROVIDER_EXECUTED", "cli:")
            ),
            "",
        )
        phase_checks.check(
            f"{label}: carried done_reason present (trio input fidelity)",
            done_reason is not None,
            str(done_reason),
        )
        phase_checks.check(
            f"{label}: executed prompt byte-matches the accepted corpus prompt",
            rec["prompt_byte_equal"] is True,
            f"executed={rec['executed_prompt_sha256']} accepted={rec['accepted_prompt_sha256']}",
        )
        phase_checks.check(
            f"{label}: activation-echo confinement holds (DP-D6-a posture)",
            rec["echo_confinement_ok"] is True,
            f"present={rec['echo_present']} expected={rec['echo_expected']}",
        )
        phase_checks.check(
            f"{label}: trio modules agree on the container classification",
            projection.container == n4_report.projection.container == n5_report.container,
            str(projection.container),
        )
        phase_checks.check(
            f"{label}: declared-field totals agree with the projection counts",
            totals.to_dict()["present"] == projection.field_counts.get("present")
            and totals.to_dict()["partial"] == projection.field_counts.get("partial")
            and totals.to_dict()["absent"] == projection.field_counts.get("absent"),
            f"totals={totals.to_dict()} projection={projection.field_counts}",
        )
        phase_checks.check(
            f"{label}: corpus cell exists for the crossed pair (provenance)",
            corpus_cell.exists(),
            str(corpus_cell),
        )

        record = {
            "artefact": str(FRESH_DIR / f"crossing-{label}.json"),
            "phase": "fresh-live-trio-replay",
            "persona": persona,
            "scenario": scenario,
            "model": crossing_model,
            "model_tag": tag,
            "crossing": {
                "query": rec["query"],
                "executed_prompt": rec["executed_prompt"],
                "executed_prompt_sha256": rec["executed_prompt_sha256"],
                "accepted_prompt_sha256": rec["accepted_prompt_sha256"],
                "prompt_byte_equal": rec["prompt_byte_equal"],
                "echo_present": rec["echo_present"],
                "echo_expected": rec["echo_expected"],
                "echo_confinement_ok": rec["echo_confinement_ok"],
                "carriage": rec["carriage"],
                "parameters": rec["parameters"],
                "provider_name": rec["provider_name"],
                "latency_ms": rec["latency_ms"],
                "raw_summary": raw_summary,
                "output": output,
                "output_chars": rec["output_chars"],
                "output_sha256": fresh_sha,
                "request_envelope_id": rec["request_envelope_id"],
                "response_envelope_id": rec["response_envelope_id"],
                "response_envelope_type": rec["response_envelope_type"],
                "replay_metadata": rec["replay_metadata"],
                "started_utc": rec["started_utc"],
                "finished_utc": rec["finished_utc"],
            },
            "x9_enforcement": {
                "decisions_total": len(decisions),
                "call_sites": call_sites,
            },
            "corpus_cell": {
                "source": str(corpus_cell),
                "source_sha256": corpus_sha,
                "fresh_output_sha256": fresh_sha,
                "byte_equal_to_corpus": (corpus_sha == fresh_sha),
                "note": (
                    "informational only — fresh live output is "
                    "sampling-non-deterministic (design doc §5 L104); the trio "
                    "replay validates the fresh output through the modules and "
                    "never asserts corpus equality"
                ),
            },
            "trio": {
                "n3_structured_consumption": projection.to_dict(),
                "n4_output_conformance": {
                    "report": n4_report.to_dict(),
                    "governance_envelope": envelope_report.to_dict(),
                    "declared_field_records": [dict(r) for r in field_records],
                    "totals": totals.to_dict(),
                },
                "n5_parsing_robustness": n5_report.to_dict(),
            },
            "generated_utc": _utc(),
        }
        record_path = FRESH_DIR / f"crossing-{label}.json"
        _write_json(record_path, record)
        crossing_records.append(str(record_path))

    summary = failure_mode_summary(fresh_reports)
    record = {
        "executed": True,
        "run_window": {"started_utc": PRODUCER_STARTED_UTC, "finished_utc": _utc()},
        "env": {"endpoint": endpoint, "model": model},
        "gate": gate,
        "model_inventory": inventory_record,
        "crossings": crossing_records,
        "crossing_count": len(crossing_records),
        "one_session_property": (
            "all fresh crossings and the full consumer-trio replay executed "
            "within this single producer run (assessment §8 L228 gap closed "
            "in one session)"
        ),
        "fresh_failure_modes": summary.to_dict(),
        "checks": phase_checks.summary(),
        "generated_utc": _utc(),
    }
    _write_json(FRESH_DIR / "fresh-live-summary.json", record)
    return record


# ---------------------------------------------------------------------------
# Phase B — live-skip branch validation
# ---------------------------------------------------------------------------

PROBE_MODULE = '''"""O7 live-skip branch probe (generated by o7-validation-practices.py — FM-16).

Exercises the declared live-skip branch (N1-work-unit.md §9 R3 L224; charter
evaluation R7; closure criterion C6) end-to-end through pytest: the
reachability gate is evaluated against an UNROUTABLE fixture endpoint and the
skipif-decorated live class must SKIP — never fail, never execute, never
fabricate. Negative-gate fixture only: live crossings use the remote endpoint
exclusively (AC-1 posture — remote, never localhost).
"""

import urllib.request

import pytest

UNROUTABLE = "http://127.0.0.1:1"  # closed port — deterministic connection-refused


def _gate() -> bool:
    """The declared gate mechanism (N1 _remote_reachable shape, L305–310)."""
    try:
        with urllib.request.urlopen(UNROUTABLE + "/api/tags", timeout=3) as response:
            return getattr(response, "status", 200) == 200
    except Exception:
        return False


@pytest.mark.skipif(
    not _gate(),
    reason=(
        "fixture endpoint unreachable at validation time — live branch skipped "
        "with the evidence gap disclosed (N1 skipif declaration shape); never "
        "fabricated (evidence-over-momentum, execution-model §1)"
    ),
)
class TestO7LiveSkipBranch:
    def test_live_branch_must_not_execute(self) -> None:
        raise AssertionError(
            "live branch executed against an unreachable endpoint — the "
            "declared skip branch failed"
        )
'''


def phase_live_skip(endpoint: str, base: str, model: str) -> dict[str, Any]:
    live_gate = _reachability_gate(base)
    unroutable_gate = _reachability_gate(UNROUTABLE_ENDPOINT)

    PROBE_PATH.write_text(PROBE_MODULE, encoding="utf-8")
    python = str(REPO / ".venv" / "bin" / "python")
    completed = subprocess.run(
        [python, "-m", "pytest", "-q", str(PROBE_PATH)],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        timeout=120,
    )
    transcript = (completed.stdout or "") + (completed.stderr or "")
    PROBE_TRANSCRIPT_PATH.write_text(transcript, encoding="utf-8")

    checks = _Checks()
    checks.check(
        "live-skip: the LIVE endpoint's gate evaluates reachable (proceed branch)",
        live_gate["reachable"] is True,
        json.dumps(live_gate, sort_keys=True),
    )
    checks.check(
        "live-skip: the unroutable fixture's gate evaluates unreachable (skip branch)",
        unroutable_gate["reachable"] is False,
        json.dumps(unroutable_gate, sort_keys=True),
    )
    checks.check(
        "live-skip: the probe run exits green (pytest exit 0 — a skipped-only "
        "run never fails)",
        completed.returncode == 0,
        f"exit={completed.returncode}",
    )
    checks.check(
        "live-skip: the declared skip branch executed through pytest — 1 skipped",
        "1 skipped" in transcript,
        transcript.strip().splitlines()[-1] if transcript.strip() else "<empty transcript>",
    )
    checks.check(
        "live-skip: no live body execution error surfaced",
        "live branch executed against an unreachable endpoint" not in transcript,
        "",
    )

    record = {
        "declared_branch": (
            "host unreachability silently skips live branches (charter "
            "evaluation R7; declared N1 §9 R3 L224, N6) — the branch is "
            "skip-with-disclosure, never failure, never fabrication"
        ),
        "gate_mechanism": "urlopen <base>/api/tags (N1 _remote_reachable shape, L305–310)",
        "live_branch": {"endpoint_base": base, "gate": live_gate},
        "skip_branch": {
            "fixture_endpoint": UNROUTABLE_ENDPOINT,
            "gate": unroutable_gate,
            "ac1_posture_note": (
                "the unroutable endpoint is a deterministic negative-gate "
                "fixture ONLY; no live crossing targets it — live crossings "
                "use the remote endpoint exclusively (AC-1: remote, never "
                "localhost, Batch M §21.7)"
            ),
        },
        "probe_module": str(PROBE_PATH),
        "probe_transcript": str(PROBE_TRANSCRIPT_PATH),
        "probe_invocation": ".venv/bin/python -m pytest -q <probe> (cwd repository root)",
        "probe_exit_code": completed.returncode,
        "generated_utc": _utc(),
        "checks": checks.summary(),
    }
    _write_json(RESULTS / "o7-liveskip-branch.json", record)
    return record


# ---------------------------------------------------------------------------
# Phase C — cluster execution / governance / evidence records
# ---------------------------------------------------------------------------


def phase_cluster_execution() -> dict[str, Any]:
    EXEC_DIR.mkdir(parents=True, exist_ok=True)
    checks = _Checks()

    # --- envelope-level executions (the public C3 chain) ---
    env_o1_a = _envelope_execution_record(
        O1_MANIFEST_REF, execution_id="exec-o7-envelope-o1"
    )
    env_o1_b = _envelope_execution_record(
        O1_MANIFEST_REF, execution_id="exec-o7-envelope-o1"
    )
    env_o5g_a = _envelope_execution_record(
        GOVERNED_MANIFEST_REF, execution_id="exec-o7-envelope-o5g"
    )
    env_o5g_b = _envelope_execution_record(
        GOVERNED_MANIFEST_REF, execution_id="exec-o7-envelope-o5g"
    )
    checks.check(
        "cluster execution: o1_probe route is deterministic (payload, trace hash, id)",
        env_o1_a["payload"] == env_o1_b["payload"]
        and env_o1_a["trace_hash"] == env_o1_b["trace_hash"]
        and env_o1_a["response_envelope_id"] == env_o1_b["response_envelope_id"],
        "double-run comparison",
    )
    checks.check(
        "cluster execution: o5_governed route is deterministic (payload, trace hash, id)",
        env_o5g_a["payload"] == env_o5g_b["payload"]
        and env_o5g_a["trace_hash"] == env_o5g_b["trace_hash"]
        and env_o5g_a["response_envelope_id"] == env_o5g_b["response_envelope_id"],
        "double-run comparison",
    )
    checks.check(
        "governance path: authored carriage stamps governance outcomes "
        "(o5_authored_carriage)",
        env_o5g_a["governance_outcomes"]
        == {
            "profile_id": "o5_authored_carriage",
            "policy_version": "1.0.0",
            "evaluated": True,
        },
        json.dumps(env_o5g_a["governance_outcomes"], sort_keys=True),
    )
    checks.check(
        "governance path: spec-less cluster keeps the engine default profile",
        env_o1_a["governance_outcomes"]
        == {"profile_id": "default", "policy_version": "1.0.0", "evaluated": True},
        json.dumps(env_o1_a["governance_outcomes"], sort_keys=True),
    )

    env_o1_determinism = {
        "payload_equal": env_o1_a["payload"] == env_o1_b["payload"],
        "trace_hash_equal": env_o1_a["trace_hash"] == env_o1_b["trace_hash"],
        "envelope_id_equal": env_o1_a["response_envelope_id"]
        == env_o1_b["response_envelope_id"],
    }
    env_o5g_determinism = {
        "payload_equal": env_o5g_a["payload"] == env_o5g_b["payload"],
        "trace_hash_equal": env_o5g_a["trace_hash"] == env_o5g_b["trace_hash"],
        "envelope_id_equal": env_o5g_a["response_envelope_id"]
        == env_o5g_b["response_envelope_id"],
    }

    # --- governance-path loud refusals (refusal before execution) ---
    refusal_fenced = _refusal_record(
        "authored fan-out ceiling refusal (o5_fenced_cluster: ceiling 1 < fan-out 2)",
        FENCED_MANIFEST_REF,
        execution_id="exec-o7-refusal-fenced",
    )
    checks.check(
        "governance path: authored ceiling refusal names cluster, fan-out, "
        "ceiling and source (before execution)",
        all(
            marker in (refusal_fenced["cause"] or "")
            for marker in (
                "o5_fenced_cluster@1.0.0",
                "fan-out 2",
                "ceiling 1",
                "cluster.governance_spec",
            )
        ),
        refusal_fenced["cause"] or "<no cause>",
    )
    refusal_envelope_ceiling = _refusal_record(
        "envelope fan-out ceiling refusal (ceiling 1 < fan-out 2)",
        O1_MANIFEST_REF,
        execution_id="exec-o7-refusal-envelope-ceiling",
        governance={"governance_contract": {"max_cluster_fanout": 1}},
    )
    checks.check(
        "governance path: envelope ceiling refusal names the envelope source "
        "(context.governance.rights)",
        "fan-out 2" in (refusal_envelope_ceiling["cause"] or "")
        and "ceiling 1" in (refusal_envelope_ceiling["cause"] or "")
        and "context.governance.rights" in (refusal_envelope_ceiling["cause"] or ""),
        refusal_envelope_ceiling["cause"] or "<no cause>",
    )
    refusal_envelope_wins = _refusal_record(
        "envelope ceiling precedes authored spec (governed manifest + ceiling 1)",
        GOVERNED_MANIFEST_REF,
        execution_id="exec-o7-refusal-envelope-wins",
        governance={"governance_contract": {"max_cluster_fanout": 1}},
    )
    checks.check(
        "governance path: envelope-borne ceiling wins over the authored spec",
        "context.governance.rights" in (refusal_envelope_wins["cause"] or ""),
        refusal_envelope_wins["cause"] or "<no cause>",
    )
    refusal_denial = _refusal_record(
        "governance denial (envelope contract execution_allowed=False)",
        O1_MANIFEST_REF,
        execution_id="exec-o7-refusal-denial",
        governance={"governance_contract": {"execution_allowed": False}},
    )
    checks.check(
        "governance path: denial is loud with the governance cause",
        "Governance denied execution" in (refusal_denial["cause"] or ""),
        refusal_denial["cause"] or "<no cause>",
    )
    refusal_transport = _refusal_record(
        "provider-transport refusal (cluster actor + host transport — M.5.3)",
        O1_MANIFEST_REF,
        execution_id="exec-o7-refusal-transport",
        provider_transport=True,
    )
    checks.check(
        "governance path: provider-backed cluster execution refused loudly "
        "(route stays prompt-level deterministic)",
        "provider-backed cluster delegated execution is not wired"
        in refusal_transport["message"],
        refusal_transport["message"],
    )

    # --- envelope-wins positive record (envelope profile over authored spec) ---
    env_wins = _envelope_execution_record(
        GOVERNED_MANIFEST_REF,
        execution_id="exec-o7-envelope-o5g-envelope-wins",
        governance={
            "governance_contract": {"governance_profile_id": "envelope_profile"}
        },
    )
    checks.check(
        "governance path: envelope-borne contract wins over the authored spec",
        env_wins["governance_outcomes"]["profile_id"] == "envelope_profile",
        json.dumps(env_wins["governance_outcomes"], sort_keys=True),
    )

    # --- orchestrator-level evidence (engine boundary) ---
    orch_o1_a = _orchestrator_execution_record(
        O1_MANIFEST_REF, execution_id="exec-o7-orch-o1"
    )
    orch_o1_b = _orchestrator_execution_record(
        O1_MANIFEST_REF, execution_id="exec-o7-orch-o1"
    )
    orch_o5g_a = _orchestrator_execution_record(
        GOVERNED_MANIFEST_REF, execution_id="exec-o7-orch-o5g"
    )
    orch_o5g_b = _orchestrator_execution_record(
        GOVERNED_MANIFEST_REF, execution_id="exec-o7-orch-o5g"
    )
    orch_risk = _orchestrator_execution_record(
        O1_MANIFEST_REF,
        execution_id="exec-o7-orch-risk-elevated",
        governance={"risk_level": "elevated"},
    )
    checks.check(
        "cluster evidence: orchestrator consensus record deterministic (o1_probe)",
        orch_o1_a["consensus_record"] == orch_o1_b["consensus_record"]
        and orch_o1_a["output_payload"] == orch_o1_b["output_payload"]
        and orch_o1_a["trace_hash"] == orch_o1_b["trace_hash"],
        "double-run comparison",
    )
    checks.check(
        "cluster evidence: orchestrator consensus record deterministic (o5_governed)",
        orch_o5g_a["consensus_record"] == orch_o5g_b["consensus_record"]
        and orch_o5g_a["output_payload"] == orch_o5g_b["output_payload"]
        and orch_o5g_a["trace_hash"] == orch_o5g_b["trace_hash"],
        "double-run comparison",
    )
    checks.check(
        "governance path: envelope-borne risk level is carried on the consensus "
        "record (governance-context-aware, rights unchanged)",
        orch_risk["consensus_record"]["risk_level"] == "elevated",
        str(orch_risk["consensus_record"]["risk_level"]),
    )
    checks.check(
        "cluster evidence: o5_governed authored ceiling is admissibility "
        "configuration recorded in the trace (boundary pass)",
        orch_o5g_a["admissibility_events"]
        and orch_o5g_a["admissibility_events"][0]["payload"]["ceiling_source"]
        == "cluster.governance_spec"
        and orch_o5g_a["admissibility_events"][0]["payload"]["ceiling"] == 2
        and orch_o5g_a["admissibility_events"][0]["payload"]["fan_out"] == 2,
        json.dumps(orch_o5g_a["admissibility_events"], sort_keys=True),
    )
    checks.check(
        "cluster evidence: spec-less cluster records the engine-default ceiling",
        orch_o1_a["admissibility_events"]
        and orch_o1_a["admissibility_events"][0]["payload"]["ceiling_source"]
        == "engine default",
        json.dumps(orch_o1_a["admissibility_events"], sort_keys=True),
    )

    records = {
        "envelope_o1_probe": env_o1_a,
        "envelope_o5_governed": env_o5g_a,
        "envelope_wins_positive": env_wins,
        "refusal_fenced_ceiling": refusal_fenced,
        "refusal_envelope_ceiling": refusal_envelope_ceiling,
        "refusal_envelope_precedes_authored": refusal_envelope_wins,
        "refusal_governance_denial": refusal_denial,
        "refusal_provider_transport": refusal_transport,
        "orchestrator_o1_probe": orch_o1_a,
        "orchestrator_o5_governed": orch_o5g_a,
        "orchestrator_risk_elevated": orch_risk,
        "determinism": {
            "envelope_o1_probe": env_o1_determinism,
            "envelope_o5_governed": env_o5g_determinism,
            "orchestrator_o1_probe": {
                "consensus_equal": orch_o1_a["consensus_record"]
                == orch_o1_b["consensus_record"],
                "output_equal": orch_o1_a["output_payload"]
                == orch_o1_b["output_payload"],
                "trace_hash_equal": orch_o1_a["trace_hash"] == orch_o1_b["trace_hash"],
            },
            "orchestrator_o5_governed": {
                "consensus_equal": orch_o5g_a["consensus_record"]
                == orch_o5g_b["consensus_record"],
                "output_equal": orch_o5g_a["output_payload"]
                == orch_o5g_b["output_payload"],
                "trace_hash_equal": orch_o5g_a["trace_hash"]
                == orch_o5g_b["trace_hash"],
            },
        },
    }
    for name, record in records.items():
        _write_json(EXEC_DIR / f"{name}.json", record)
    return {
        "record_paths": sorted(str(EXEC_DIR / f"{name}.json") for name in records),
        "records_written": sorted(records),
        "generated_utc": _utc(),
        "checks": checks.summary(),
    }


# ---------------------------------------------------------------------------
# Phase D — cluster-evidence cross-check against the O6 corpus
# ---------------------------------------------------------------------------


def phase_corpus_crosscheck() -> dict[str, Any]:
    definition = json.loads(O6_CORPUS_DEFINITION.read_text(encoding="utf-8"))
    ledger = json.loads(O6_DERIVATION_LEDGER.read_text(encoding="utf-8"))
    checks = _Checks()

    target_clusters = {
        cluster["cluster_id"]: cluster for cluster in definition["cluster_inventory"]["target_clusters"]
    }
    declared_personas = set(definition["declared_persona_scope"]["declared_personas"])

    cells_ok = 0
    sources_ok = 0
    per_cluster: dict[str, dict[str, Any]] = {}
    for entry in ledger["entries"]:
        # Ledger paths are repository-relative (recorded by the O6 producer).
        cell_path = REPO / entry["cell"]
        source_path = REPO / entry["source"]
        cell_sha = _sha256_file(cell_path)
        source_sha = _sha256_file(source_path)
        if cell_sha == entry["sha256"]:
            cells_ok += 1
        if source_sha == entry["sha256"]:
            sources_ok += 1
        bucket = per_cluster.setdefault(
            entry["cluster_id"],
            {"personas": set(), "models": set(), "scenarios": set(), "cells": 0},
        )
        bucket["personas"].add(entry["persona"])
        bucket["models"].add(entry["model"])
        bucket["scenarios"].add(entry["scenario"])
        bucket["cells"] += 1

    checks.check(
        "cluster evidence: every derived corpus cell re-verifies sha256-against-ledger",
        cells_ok == len(ledger["entries"]),
        f"{cells_ok}/{len(ledger['entries'])}",
    )
    checks.check(
        "cluster evidence: every derived corpus cell is byte-faithful to the "
        "certified source cell",
        sources_ok == len(ledger["entries"]),
        f"{sources_ok}/{len(ledger['entries'])}",
    )

    strata_ok = True
    strata_detail: dict[str, Any] = {}
    for cluster_id, cluster in target_clusters.items():
        bucket = per_cluster.get(cluster_id)
        cluster_personas = {p.split("@")[0] for p in cluster["declared_personas"]}
        ok = (
            bucket is not None
            and bucket["cells"] == 84  # 2 personas × 21 scenarios × 2 models
            and bucket["personas"] == cluster_personas
            and bucket["models"] == {"model-a", "model-b"}
            and len(bucket["scenarios"]) == 21
        )
        strata_ok = strata_ok and ok
        strata_detail[cluster_id] = {
            "derived_cells": bucket["cells"] if bucket else 0,
            "personas": sorted(bucket["personas"]) if bucket else [],
            "scenarios": len(bucket["scenarios"]) if bucket else 0,
            "models": sorted(bucket["models"]) if bucket else [],
            "derived_stratum_complete": ok,
        }
    checks.check(
        "cluster evidence: derived stratum complete for every target cluster "
        "(2 personas × 21 scenarios × 2 models)",
        strata_ok,
        json.dumps(strata_detail, sort_keys=True),
    )

    single_persona_dir = MATERIALISATIONS / "single-persona"
    single_persona_cells = sorted(p.name for p in single_persona_dir.glob("*.response.txt"))
    declared_bare = {persona.split("@")[0] for persona in declared_personas}
    checks.check(
        "cluster evidence: certified single-persona-path stratum present "
        "(declared personas)",
        {name.split(".")[0] for name in single_persona_cells} == declared_bare,
        str(single_persona_cells),
    )

    executed = ["o1_probe_cluster", "o5_governed_cluster"]
    membership_ok = all(
        per_cluster.get(cid, {}).get("personas") == declared_bare for cid in executed
    )
    checks.check(
        "cluster evidence: executed clusters' declared membership is corpus-covered "
        "(both strata; o5_fenced_cluster refused before execution, its membership "
        "covered by the same corpus)",
        membership_ok,
        json.dumps({cid: sorted(per_cluster.get(cid, {}).get("personas", [])) for cid in executed}),
    )

    record = {
        "corpus_definition": str(O6_CORPUS_DEFINITION),
        "derivation_ledger": str(O6_DERIVATION_LEDGER),
        "ledger_entries": len(ledger["entries"]),
        "cells_sha256_verified": cells_ok,
        "source_byte_faithful_verified": sources_ok,
        "per_cluster_strata": strata_detail,
        "single_persona_cells": single_persona_cells,
        "executed_clusters": executed,
        "executed_membership_corpus_covered": membership_ok,
        "generated_utc": _utc(),
        "checks": checks.summary(),
    }
    _write_json(EXEC_DIR / "o6-corpus-crosscheck.json", record)
    return record


# ---------------------------------------------------------------------------
# Evidence assembly
# ---------------------------------------------------------------------------


def build_evidence(
    fresh_live: dict[str, Any],
    live_skip: dict[str, Any],
    cluster_execution: dict[str, Any],
    corpus_crosscheck: dict[str, Any],
) -> dict[str, Any]:
    return {
        "artefact": str(EVIDENCE_PATH.relative_to(REPO)),
        "work_unit": "O7 — Validation Practices",
        "work_session": "conversation_history/HITL-3/Batch-O/session-log.md §O.13",
        "date": PRODUCER_STARTED_UTC[:10],
        "generated_by": (
            "tests/results/HITL-3/Batch-O/o7-validation-practices.py "
            "(FM-16: generated artefacts, never hand-typed)"
        ),
        "generated_utc": _utc(),
        "producer_run_window": {
            "started_utc": PRODUCER_STARTED_UTC,
            "finished_utc": _utc(),
        },
        "authority_chain": {
            "commencement": (
                "O7 Execution Continuation (tech lead figurativelycthulhu, "
                "received 2026-10-09; verbatim in session-log.md §O.12)"
            ),
            "order": (
                "O4 → O1 → O2 → O5 → O3 → O6 → O7 (O-R11 approved ordering; "
                "O7 follows the O6 execution-testing gate)"
            ),
            "gate_basis": [
                "Charter Evaluation C5 (accepted satisfied, §O.12)",
                "Charter Evaluation R2 (accepted satisfied, §O.12)",
                "Foundations D6-B (accepted satisfied, §O.12)",
                "Foundations D6-F (accepted satisfied, §O.12)",
            ],
            "charter_items": [
                "SUCCESSOR_INPUTS §4.4 item 17 → charter-eval §7 row 17 "
                "(ADOPT → O7): fresh-live full-pipeline replay of the consumer trio",
                "SUCCESSOR_INPUTS §4.4 item 18 → charter-eval §7 row 18 "
                "(ADOPT → O7): live-skip branch validation",
                "SUCCESSOR_INPUTS §4.6 item 22 / charter-eval rows 8+22 → O7 "
                "(cluster regression practice: exact-shape metadata consumers "
                "outside audited suites — discharged by gate inclusion, see "
                "validation.gates_declared)",
                "SUCCESSOR_INPUTS item 23 regression half → O7 (future green "
                "status of cluster-adjacent regression surfaces — discharged by "
                "the recorded O7 gate)",
            ],
            "added_scope": (
                "execution-path / governance-path / cluster-evidence validation "
                "on the governed cluster path (directive; §O.12 interpretation "
                "notes — exercised ON the O1–O5 materialised route, not new "
                "capability implementation)"
            ),
            "standing_rulings": [
                "O-R9 (ChorusExecutor unfencing) available and UNEXERCISED — "
                "no O7 authority-controlled event arose",
                "O-R10 (CR-11) consensus precedes arbitration — evidenced and "
                "satisfied; satisfaction ≠ activation authority",
                "'no ADR-RX-01 implementation' remains in force",
                "the directive cites no ruling ID; none minted (§O.12)",
            ],
        },
        "posture": {
            "scope_posture": (
                "validation practices only — no product code implemented; the "
                "only generated code artefacts are this producer and the "
                "Phase-B probe module (both under tests/results/HITL-3/Batch-O/)"
            ),
            "live_gating_posture": (
                "declares its gate, discloses any non-executed live branch as "
                "an evidence gap, never fabricates live content (N1 live-"
                "evidence gating convention); AC-1 posture honoured — live "
                "target is the remote endpoint, never localhost; the "
                "127.0.0.1:1 fixture is negative-gate only"
            ),
            "determinism_posture": (
                "fresh live outputs are sampling-non-deterministic (design doc "
                "§5 L104): the trio replay validates the fresh output through "
                "the modules and never byte-compares the corpus; the corpus "
                "remains the corpus-replay basis (Batch N). Cluster-path "
                "records are deterministic (double-run evidence recorded)"
            ),
            "restriction_posture": (
                "no arbitration implementation (adjudication outcomes pinned "
                "empty on every record; no arbitration capability touched); no "
                "response-contract expansion (eight-field DelegationResponse "
                "consumed unchanged); no D-8 register amendment (identity "
                "echoed verbatim); no capability-assessment activity (O8 "
                "remains the sole capability-assessment authority)"
            ),
            "drift_posture": "none recorded this phase",
        },
        "fresh_live_replay": fresh_live,
        "live_skip_branch": live_skip,
        "cluster_execution": cluster_execution,
        "cluster_evidence": corpus_crosscheck,
        "implementation": {
            "modules_changed": [],
            "artefacts_generated": sorted(
                str(path.relative_to(REPO))
                for path in RESULTS.glob("o7-*")
                if path.is_file()
            )
            + sorted(
                str(path.relative_to(REPO))
                for path in FRESH_DIR.rglob("*")
                if path.is_file()
            )
            + sorted(
                str(path.relative_to(REPO))
                for path in EXEC_DIR.rglob("*")
                if path.is_file()
            ),
            "not_touched": (
                "no product code, no drift files, no other tranche's records, "
                "no fixture files, no docs/ areas"
            ),
        },
        "fixtures": [],
        "validation": {
            "gates_declared": [
                "O7 work-unit suite: tests/test_hitl_3_batch_o_o7_validation_practices.py "
                "(offline; validates recorded artefacts + deterministic re-executions)",
                "Batch O cumulative gate: all Batch O suites (O1–O7) + Batch M "
                "certified surfaces (S3/S4 unit+integration, m5s2, s7 CLI unit) — "
                "the cluster-adjacent regression surface whose green status is "
                "the item 23 regression half",
            ],
            "work_unit_gate": {"status": "pending"},
            "production_time_checks": {
                "fresh_live": fresh_live.get("checks") if fresh_live.get("executed") else "not executed (live gate closed)",
                "live_skip": live_skip.get("checks"),
                "cluster_execution": cluster_execution.get("checks"),
                "cluster_evidence": corpus_crosscheck.get("checks"),
            },
        },
        "next_stream_guidance": (
            "O8 — capability assessment (final stream; O8 is the sole "
            "capability-assessment authority for the tranche). O7 evidence "
            "inputs: fresh-live trio replay records, live-skip branch record, "
            "cluster execution/governance/evidence records, O6 corpus "
            "cross-check. O7 records no closure-criterion satisfaction — that "
            "is closure/reconciliation territory."
        ),
    }


def record_gate(transcript: str, passed: int, failed: int) -> None:
    evidence = json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))
    evidence["validation"]["work_unit_gate"] = {
        "status": "green" if failed == 0 else "red",
        "command": (
            ".venv/bin/python -m pytest -q "
            "tests/test_hitl_3_batch_o_o7_validation_practices.py + Batch O "
            "cumulative gate (transcript)"
        ),
        "transcript": str(Path(transcript).resolve().relative_to(REPO))
        if Path(transcript).is_absolute()
        else str(transcript),
        "passed": passed,
        "failed": failed,
        "recorded_utc": _utc(),
    }
    _write_json(EVIDENCE_PATH, evidence)
    print(f"gate recorded: passed={passed} failed={failed} -> {EVIDENCE_PATH}")


def main() -> int:
    parser = argparse.ArgumentParser(description="O7 evidence derivation (Batch O)")
    parser.add_argument(
        "--record-gate",
        nargs=3,
        metavar=("TRANSCRIPT", "PASSED", "FAILED"),
        help="record the work-unit gate result into the evidence JSON",
    )
    args = parser.parse_args()
    if args.record_gate:
        record_gate(args.record_gate[0], int(args.record_gate[1]), int(args.record_gate[2]))
        return 0

    endpoint, base, model = _env()

    print(f"[o7] producer run window start: {PRODUCER_STARTED_UTC}", flush=True)
    print("[o7] phase A: fresh-live consumer-trio replay", flush=True)
    fresh_live = phase_fresh_live(endpoint, base, model)
    print(f"[o7] phase A done: executed={fresh_live.get('executed')}", flush=True)

    print("[o7] phase B: live-skip branch validation", flush=True)
    live_skip = phase_live_skip(endpoint, base, model)
    print("[o7] phase B done", flush=True)

    print("[o7] phase C: cluster execution/governance/evidence records", flush=True)
    cluster_execution = phase_cluster_execution()
    print("[o7] phase C done", flush=True)

    print("[o7] phase D: cluster-evidence cross-check (O6 corpus)", flush=True)
    corpus_crosscheck = phase_corpus_crosscheck()
    print("[o7] phase D done", flush=True)

    evidence = build_evidence(fresh_live, live_skip, cluster_execution, corpus_crosscheck)
    _write_json(EVIDENCE_PATH, evidence)
    print(f"[o7] evidence written: {EVIDENCE_PATH}", flush=True)
    print(
        "[o7] summary: "
        f"fresh_live executed={fresh_live.get('executed')} crossings={fresh_live.get('crossing_count', 0)}; "
        f"live_skip probe exit={live_skip.get('probe_exit_code')}; "
        f"cluster records={len(cluster_execution.get('records_written', []))}; "
        f"corpus cells verified={corpus_crosscheck.get('cells_sha256_verified')}/{corpus_crosscheck.get('ledger_entries')}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())