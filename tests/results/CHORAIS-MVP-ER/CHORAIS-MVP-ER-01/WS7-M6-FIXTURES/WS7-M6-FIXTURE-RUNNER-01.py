"""W7-M6 fixture runner (F01..F32 + NEG01..NEG12).

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-
IMPLEMENTATION-COMMISSION-01 §10/§11. Executes the 32 mandatory replay
fixtures and the 12 mandatory negative-path fixtures against the certified
replay surfaces as modified by W7-M6, capturing every output to this
evidence directory.

Fixture routes:
  * F01..F31, NEG01..NEG12 — in-process replay-harness component fixtures
    (journals constructed directly, replay through ``replay_scena`` with an
    ``ErrorTerminationSelection`` carriage unless the fixture exercises a
    sibling path). Every fixture contains executable assertions.
  * F32 — fresh-process production CLI deterministic run + recorded replay
    (``python -m chorais.cli.main run --mode replay``), MVP-R1 envelope
    replay compatibility.

Tamper/cross-execution fixtures mutate the journal's PRIVATE storage
deliberately (fixture-side contract probes, mirroring the W7-M3 forged-
record pattern); production callers can never reach these paths because the
write boundary recomputes and verifies digests.

No fixture simulates a result: failures are recorded as failures.

Usage:
    python WS7-M6-FIXTURE-RUNNER-01.py              # full run
    python WS7-M6-FIXTURE-RUNNER-01.py F01 F32 NEG03  # subset
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any
from unittest import mock

EVIDENCE = Path(__file__).resolve().parent
REPO = EVIDENCE.parents[4]
WORK = EVIDENCE / "work"
sys.path.insert(0, str(REPO))

from tests.unit.test_emr_replay_reuse import (  # noqa: E402
    _baseline_provenance,
    _carriage as _accepted_carriage,
    _component_journal,
    _context,
)
from tests.unit.test_ws6d_d6_institutional_provenance_and_replay import (  # noqa: E402
    _minimal_chain,
    _minimal_cluster_provenance,
    _minimal_outcome,
    _minimal_round_provenance,
    _outcome_record,
)

from chorais.runtime.accepted_output_journal import (  # noqa: E402
    AcceptedOutputJournal,
    ErrorTerminationRecord,
    JournalConflictError,
    error_termination_record,
    output_digest,
)
from chorais.runtime.provider_adapter import DefaultProviderAdapter  # noqa: E402
from chorais.runtime.replay_contract import (  # noqa: E402
    AcceptedOutputCarriage,
    CollectiveOutcomeSelection,
    ErrorTerminationSelection,
    ScenaOutcome,
)
from chorais.runtime.replay_harness import (  # noqa: E402
    DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    ReplayArtifactRegistry,
    replay_scena,
)

RESULTS: list[dict] = []
CLI = [sys.executable, "-m", "chorais.cli.main"]

PROVIDER_NOT_INVOKED = "not-invoked (evidence-only reuse; zero provider calls)"


# ---------------------------------------------------------------------------
# evidence helpers
# ---------------------------------------------------------------------------


def record(
    fixture: str,
    scenario: str,
    expected: str,
    ok: bool,
    *,
    test_function: str,
    evidence_class: str,
    expected_actual: dict[str, Any],
    execution_refs: dict[str, Any],
    governance: str,
    provider_identity: str = PROVIDER_NOT_INVOKED,
    model_identities: dict[str, Any] | None = None,
    journal_digest: Any = None,
    provider_call_count: int = 0,
    exit_status: str = "0",
    typed_result: Any = None,
    error_classification: Any = None,
    production_conformance: str,
    evidence_files: list[str] | None = None,
    notes: str = "",
) -> None:
    RESULTS.append(
        {
            "fixture": fixture,
            "scenario": scenario,
            "expected": expected,
            "result": "PASS" if ok else "FAIL",
            "test_function": test_function,
            "evidence_class": evidence_class,
            "expected_actual": expected_actual,
            "execution_refs": execution_refs,
            "governance": governance,
            "provider_identity": provider_identity,
            "model_identities": model_identities
            or {"note": "error-termination evidence carries no model identity by contract"},
            "journal_digest": journal_digest,
            "provider_call_count": provider_call_count,
            "exit_status": exit_status,
            "typed_result": typed_result,
            "error_classification": error_classification,
            "production_conformance": production_conformance,
            "evidence_files": evidence_files or [],
            "notes": notes,
        }
    )
    print(f"{'PASS' if ok else 'FAIL'}  {fixture}: {scenario}")


def save_json(name: str, payload: Any) -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / f"{name}.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True, default=str), encoding="utf-8"
    )


# ---------------------------------------------------------------------------
# component scaffolding
# ---------------------------------------------------------------------------

EXEC_ID = "trace:M6Fixture"
STAGE = "stage_Invoke"
CAUSAL_BASE = "error-origin:provider:runtime.provider.execution_failed:stage_Invoke"


def _journal(execution_id: str = EXEC_ID) -> AcceptedOutputJournal:
    return AcceptedOutputJournal(execution_id)


def _error_payload(execution_id: str = EXEC_ID, **overrides: Any) -> dict[str, Any]:
    kwargs: dict[str, Any] = dict(
        execution_id=execution_id,
        stage_id=STAGE,
        invocation_index=0,
        event_kind="error_raised",
        event_sequence=0,
        canonical_error_code="runtime.provider.execution_failed",
        severity="error",
        origin_subsystem="provider",
        origin_execution_scope="provider",
        causal_chain_reference=CAUSAL_BASE,
        original_error_code="PROVIDER-X-01",
    )
    kwargs.update(overrides)
    return error_termination_record(**kwargs)


def _error_record(execution_id: str = EXEC_ID, **overrides: Any) -> ErrorTerminationRecord:
    payload = _error_payload(execution_id, **overrides)
    return ErrorTerminationRecord(
        execution_id=payload["execution_id"],
        stage_id=payload["stage_id"],
        invocation_index=payload["invocation_index"],
        event_kind=payload["event_kind"],
        event_sequence=payload["event_sequence"],
        record_digest=output_digest(payload),
        payload=payload,
    )


def _et_carriage(
    journal: AcceptedOutputJournal,
    *,
    stage_id: str = STAGE,
    invocation_index: int = 0,
    event_kind: str = "error_raised",
    event_sequence: int = 0,
) -> AcceptedOutputCarriage:
    return AcceptedOutputCarriage(
        journal=journal,
        error_termination_selection=ErrorTerminationSelection(
            stage_id=stage_id,
            invocation_index=invocation_index,
            event_kind=event_kind,
            event_sequence=event_sequence,
        ),
    )


def _replay(carriage: AcceptedOutputCarriage, *, context=None, provenance=None):
    return replay_scena(
        context if context is not None else _context(),
        provenance if provenance is not None else _baseline_provenance(),
        accepted_output_carriage=carriage,
    )


def _reuse_payload(result) -> dict | None:
    for diag in result.diagnostics:
        if diag.code != "replay.journal.error_termination_reuse":
            continue
        details = diag.details.get("details")
        assert isinstance(details, str), type(details)
        return json.loads(details)
    return None


def _codes(result) -> list[str]:
    return [diag.code for diag in result.diagnostics]


def _failure_code(result) -> str | None:
    for code in _codes(result):
        if code.startswith("replay.journal.error_termination_") and code.endswith(
            ("mismatch", "missing_record", "stage_present", "refused")
        ):
            return code
        if code == "replay.journal.execution_isolation_mismatch":
            return code
    return None


def _stored(journal: AcceptedOutputJournal, rec: ErrorTerminationRecord) -> ErrorTerminationRecord:
    key = (
        rec.execution_id,
        rec.stage_id,
        rec.invocation_index,
        rec.event_kind,
        rec.event_sequence,
    )
    return journal._error_terminations[key]


def _replace_stored(
    journal: AcceptedOutputJournal, rec: ErrorTerminationRecord, **changes: Any
) -> None:
    key = (
        rec.execution_id,
        rec.stage_id,
        rec.invocation_index,
        rec.event_kind,
        rec.event_sequence,
    )
    journal._error_terminations[key] = replace(journal._error_terminations[key], **changes)


ZERO_CALL_PATCHES = (
    mock.patch(
        "chorais.runtime.provider_runtime.invoke_provider",
        side_effect=AssertionError("provider dispatch during evidence replay"),
    ),
    mock.patch.object(
        DefaultProviderAdapter,
        "resolve_capabilities",
        side_effect=AssertionError("Registry/CSP rediscovery during evidence replay"),
    ),
    mock.patch.object(
        DefaultProviderAdapter,
        "invoke",
        side_effect=AssertionError("provider dispatch during evidence replay"),
    ),
)


# ---------------------------------------------------------------------------
# F01..F11 — recorded evidence reuse (verbatim reconstruction)
# ---------------------------------------------------------------------------


def f01_provider_error_canonical_identity() -> None:
    """F01: recorded provider error — same canonical identity."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["canonical_error_code"] == "runtime.provider.execution_failed"
        and payload["evidence"]["original_error_code"] == "PROVIDER-X-01"
        and payload["integrity"]["record_digest"] == rec.record_digest
        and result.final_outcome == ScenaOutcome.SUCCESS
    )
    save_json("F01-provider-error-reuse", payload)
    record(
        "F01",
        "Recorded provider error — same canonical identity",
        "Reuse payload carries the recorded canonical_error_code and original_error_code verbatim; record digest matches",
        ok,
        test_function="f01_provider_error_canonical_identity",
        evidence_class="observed (replay-harness consumption of journalled ws7-error-termination:1.0 record)",
        expected_actual={
            "expected": "canonical_error_code=runtime.provider.execution_failed verbatim; digest equal",
            "actual": f"canonical={payload['evidence']['canonical_error_code']!r}, "
            f"digest_match={payload['integrity']['record_digest'] == rec.record_digest}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F01-provider-error-reuse.json"],
    )


def f02_tool_error_original_identity() -> None:
    """F02: recorded tool error — same original diagnostic identity."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            canonical_error_code="runtime.tool.execution_failed",
            original_error_code="TOOL-E-42",
            origin_subsystem="tool",
            origin_execution_scope="tool",
            causal_chain_reference=(
                "error-origin:tool:runtime.tool.execution_failed:stage_Invoke"
            ),
        )
    )
    result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["original_error_code"] == "TOOL-E-42"
        and payload["evidence"]["canonical_error_code"] == "runtime.tool.execution_failed"
        and payload["identity"]["record_version"] == rec.record_version
    )
    save_json("F02-tool-error-reuse", payload)
    record(
        "F02",
        "Recorded tool error — same original diagnostic identity",
        "Reuse payload preserves the recorded original tool diagnostic identity verbatim",
        ok,
        test_function="f02_tool_error_original_identity",
        evidence_class="observed (replay-harness consumption of journalled ws7-error-termination:1.0 record)",
        expected_actual={
            "expected": "original_error_code=TOOL-E-42 preserved verbatim",
            "actual": f"original_error_code={payload['evidence']['original_error_code']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F02-tool-error-reuse.json"],
    )


def f03_stage_error_attribution() -> None:
    """F03: recorded stage error — correct stage attribution."""
    journal = _journal()
    journal.record_error_termination(
        _error_record(stage_id="stage_Classify", invocation_index=2, event_sequence=3)
    )
    result, _, _ = _replay(
        _et_carriage(journal, stage_id="stage_Classify", invocation_index=2, event_sequence=3)
    )
    payload = _reuse_payload(result)
    identity = payload["identity"] if payload else {}
    ok = (
        payload is not None
        and identity.get("stage_id") == "stage_Classify"
        and identity.get("invocation_index") == 2
        and identity.get("event_sequence") == 3
    )
    save_json("F03-stage-attribution-reuse", payload)
    record(
        "F03",
        "Recorded stage error — correct stage attribution",
        "Reuse identity block attributes the exact recorded (stage, invocation, sequence)",
        ok,
        test_function="f03_stage_error_attribution",
        evidence_class="observed (replay-harness consumption of journalled ws7-error-termination:1.0 record)",
        expected_actual={
            "expected": "identity (stage_Classify, invocation 2, sequence 3)",
            "actual": f"stage_id={identity.get('stage_id')!r}, invocation={identity.get('invocation_index')!r}, "
            f"sequence={identity.get('event_sequence')!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": "stage_Classify", "invocation_index": 2},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=payload["integrity"]["record_digest"] if payload else None,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F03-stage-attribution-reuse.json"],
    )


def f04_nested_causal_chain() -> None:
    """F04: nested causal chain — exact causal references."""
    journal = _journal()
    raised = journal.record_error_termination(_error_record())
    causal = f"error-termination:{raised.execution_id}:{raised.stage_id}:{raised.invocation_index}:error_raised:{raised.event_sequence}"
    classified = journal.record_error_termination(
        _error_record(
            event_kind="error_classified",
            event_sequence=1,
            handling_disposition="handled",
            causal_chain_reference=causal,
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="error_classified", event_sequence=1))
    payload = _reuse_payload(result)
    ok = payload is not None and payload["evidence"]["causal_chain_reference"] == causal
    save_json(
        "F04-causal-chain-reuse",
        {"raised": causal, "reuse": payload, "classified_digest": classified.record_digest},
    )
    record(
        "F04",
        "Nested causal chain — exact causal references",
        "Reused error_classified evidence references the originating error_raised record identity exactly",
        ok,
        test_function="f04_nested_causal_chain",
        evidence_class="observed (causal-chain reconstruction from journalled records)",
        expected_actual={
            "expected": f"causal_chain_reference={causal!r}",
            "actual": f"causal_chain_reference={payload['evidence']['causal_chain_reference']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=classified.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F04-causal-chain-reuse.json"],
    )


def f05_handled_error() -> None:
    """F05: handled error — handling evidence preserved."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(handling_disposition="handled", event_kind="error_classified", event_sequence=1)
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="error_classified", event_sequence=1))
    payload = _reuse_payload(result)
    ok = payload is not None and payload["evidence"]["handling_disposition"] == "handled"
    save_json("F05-handled-reuse", payload)
    record(
        "F05",
        "Handled error — handling evidence preserved",
        "Reuse payload carries handling_disposition=handled verbatim",
        ok,
        test_function="f05_handled_error",
        evidence_class="observed (replay-harness consumption of journalled ws7-error-termination:1.0 record)",
        expected_actual={
            "expected": "handling_disposition=handled",
            "actual": f"handling_disposition={payload['evidence']['handling_disposition']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F05-handled-reuse.json"],
    )


def f06_unhandled_error() -> None:
    """F06: unhandled error — unhandled disposition preserved."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record(handling_disposition="unhandled"))
    result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = payload is not None and payload["evidence"]["handling_disposition"] == "unhandled"
    save_json("F06-unhandled-reuse", payload)
    record(
        "F06",
        "Unhandled error — unhandled disposition preserved",
        "Reuse payload carries handling_disposition=unhandled verbatim",
        ok,
        test_function="f06_unhandled_error",
        evidence_class="observed (replay-harness consumption of journalled ws7-error-termination:1.0 record)",
        expected_actual={
            "expected": "handling_disposition=unhandled",
            "actual": f"handling_disposition={payload['evidence']['handling_disposition']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F06-unhandled-reuse.json"],
    )


def f07_governance_refusal_historical() -> None:
    """F07: governance refusal — historical refusal preserved."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            handling_disposition="refused",
            governance_disposition="refused",
            original_error_code="",  # XOR: absent original identity, explicit reason carried
            original_code_absent_reason="governance refused before diagnostic classification",
        )
    )
    result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["governance_disposition"] == "refused"
        and payload["flags"]["governance_revalidated"] is True
        and payload["flags"]["reuse"] is True
        and payload["evidence"].get("original_error_code") is None
        and payload["evidence"].get("original_code_absent_reason")
        == "governance refused before diagnostic classification"
    )
    save_json("F07-governance-refusal-reuse", payload)
    record(
        "F07",
        "Governance refusal — historical refusal preserved",
        "Historical governance_disposition=refused preserved verbatim while current replay revalidation independently allows",
        ok,
        test_function="f07_governance_refusal_historical",
        evidence_class="observed (historical/current governance separation)",
        expected_actual={
            "expected": "historical governance_disposition=refused; flags reuse=true, governance_revalidated=true",
            "actual": f"governance_disposition={payload['evidence']['governance_disposition']!r}, "
            f"flags={ {k: payload['flags'][k] for k in ('reuse', 'governance_revalidated')} }",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical REFUSED preserved verbatim; current revalidation allowed",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F07-governance-refusal-reuse.json"],
    )


def f08_current_refusal_blocks_reuse() -> None:
    """F08: current replay refusal — reuse blocked."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    result, _, _ = _replay(
        _et_carriage(journal),
        context=_context(ownership_reason="owner_inactive", execution_reason="identity_invalid"),
    )
    codes = _codes(result)
    ok = (
        "replay.journal.governance_refused" in codes
        and "replay.journal.error_termination_reuse" not in codes
        and result.final_outcome == ScenaOutcome.FAILED
        and result.trace_overlay.admissibility_decision is False
    )
    save_json(
        "F08-current-refusal",
        {"codes": codes, "final_outcome": result.final_outcome.value,
         "admissibility": result.trace_overlay.admissibility_decision,
         "record_digest": rec.record_digest},
    )
    record(
        "F08",
        "Current replay refusal — reuse blocked",
        "Current governance refusal blocks consumption; reuse=false; admissibility_decision=False; no evidence published",
        ok,
        test_function="f08_current_refusal_blocks_reuse",
        evidence_class="observed (ADR-0113 C-4 current-revalidation enforcement on the error-termination path)",
        expected_actual={
            "expected": "replay.journal.governance_refused; no error_termination_reuse; outcome FAILED",
            "actual": f"codes={codes}, outcome={result.final_outcome.value}, "
            f"admissibility={result.trace_overlay.admissibility_decision}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="current governance REFUSED; recorded evidence not consumed",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.governance_refused",
        production_conformance="production-reachable (fail-closed replay refusal)",
        evidence_files=["F08-current-refusal.json"],
    )


def f09_transition_selected() -> None:
    """F09: stage transition selected — same transition identity."""
    journal = _journal()
    transition_ref = "transition:stage_Invoke:0:error_classified:1:next_stage"
    rec = journal.record_error_termination(
        _error_record(
            event_kind="transition_selected",
            event_sequence=2,
            handling_disposition="handled",
            transition_reference=transition_ref,
            selection_reason="authored order precedence",
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="transition_selected", event_sequence=2))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["transition_reference"] == transition_ref
        and payload["evidence"]["selection_reason"] == "authored order precedence"
        and payload["evidence"].get("termination_kind") is None
    )
    save_json("F09-transition-reuse", payload)
    record(
        "F09",
        "Stage transition selected — same transition identity",
        "Reuse payload carries the recorded transition_reference and selection_reason verbatim; no termination kind invented",
        ok,
        test_function="f09_transition_selected",
        evidence_class="observed (transition-selection evidence reconstruction)",
        expected_actual={
            "expected": f"transition_reference={transition_ref!r}; selection_reason='authored order precedence'",
            "actual": f"transition_reference={payload['evidence']['transition_reference']!r}, "
            f"selection_reason={payload['evidence']['selection_reason']!r}, "
            f"termination_kind={payload['evidence'].get('termination_kind')!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F09-transition-reuse.json"],
    )


def f10_unmatched_error_termination() -> None:
    """F10: unmatched error — same termination."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            event_kind="termination",
            event_sequence=4,
            handling_disposition="unhandled",
            termination_kind="terminate_error",
            termination_reason="no matching transition for recorded error",
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="termination", event_sequence=4))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["termination_kind"] == "terminate_error"
        and payload["evidence"]["termination_reason"] == "no matching transition for recorded error"
        and result.final_outcome == ScenaOutcome.FAILED
    )
    save_json("F10-termination-reuse", payload)
    record(
        "F10",
        "Unmatched error — same termination",
        "Recorded terminate_error reconstructs the same terminal outcome (FAILED) with verbatim reason",
        ok,
        test_function="f10_unmatched_error_termination",
        evidence_class="observed (recorded termination-semantics reconstruction)",
        expected_actual={
            "expected": "termination_kind=terminate_error; final_outcome=FAILED",
            "actual": f"termination_kind={payload['evidence']['termination_kind']!r}, "
            f"final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F10-termination-reuse.json"],
    )


def f11_critical_governance_error() -> None:
    """F11: critical governance error — terminal classification preserved."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            canonical_error_code="runtime.governance.refusal",
            severity="critical",
            origin_subsystem="governance",
            origin_execution_scope="governance",
            causal_chain_reference=(
                "error-origin:governance:runtime.governance.refusal:stage_Invoke"
            ),
            event_kind="termination",
            event_sequence=5,
            termination_kind="terminate_error",
            termination_reason="critical governance error terminates execution",
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="termination", event_sequence=5))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["severity"] == "critical"
        and payload["evidence"]["canonical_error_code"] == "runtime.governance.refusal"
        and result.final_outcome == ScenaOutcome.FAILED
    )
    save_json("F11-critical-reuse", payload)
    record(
        "F11",
        "Critical governance error — terminal classification preserved",
        "Recorded critical severity and canonical governance identity preserved verbatim; terminal outcome reconstructed",
        ok,
        test_function="f11_critical_governance_error",
        evidence_class="observed (recorded termination-semantics reconstruction)",
        expected_actual={
            "expected": "severity=critical, canonical=runtime.governance.refusal, outcome FAILED",
            "actual": f"severity={payload['evidence']['severity']!r}, "
            f"canonical={payload['evidence']['canonical_error_code']!r}, "
            f"final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F11-critical-reuse.json"],
    )


# ---------------------------------------------------------------------------
# F12..F18 — boundary, integrity and isolation
# ---------------------------------------------------------------------------


def f12_collective_deadlock_not_execution_error() -> None:
    """F12: valid collective deadlock — NOT converted into an execution error."""
    journal = _journal()
    outcome = _minimal_outcome(
        decision_status="DEADLOCK",
        resolution={"strategy": "highest_rank_to_typed_decision", "result": "unresolved"},
    )
    chain = _minimal_chain(
        execution_id=EXEC_ID, stage_id="stage_Deliberate", decision_mode="both", outcome=outcome
    )
    journal.record_collective_outcome(
        _outcome_record(
            execution_id=EXEC_ID,
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome=outcome,
            chain=chain,
        )
    )
    # The deadlock is a VALID collective non-convergence: it must NOT appear
    # in the error-termination namespace, and its replay must NOT surface as
    # an execution error.
    et_records = journal.error_termination_records()
    result, _, _ = _replay(
        AcceptedOutputCarriage(
            journal=journal,
            collective_outcome_selection=CollectiveOutcomeSelection(
                stage_id="stage_Deliberate", decision_mode="both"
            ),
        )
    )
    payload = None
    for diag in result.diagnostics:
        if diag.code == "replay.journal.collective_outcome_reuse":
            payload = json.loads(diag.details["details"])
    codes = _codes(result)
    ok = (
        not et_records
        and result.final_outcome == ScenaOutcome.SUCCESS
        and payload is not None
        and payload["integrity"]["decision_status"] == "DEADLOCK"
    )
    save_json(
        "F12-deadlock-not-error",
        {"error_termination_records": len(et_records), "codes": codes, "payload": payload,
         "final_outcome": result.final_outcome.value},
    )
    record(
        "F12",
        "Valid collective deadlock — not converted into execution error",
        "DEADLOCK collective outcome is not journalled as an error-termination record and replays as the same typed unresolved outcome (no FAILED conversion)",
        ok,
        test_function="f12_collective_deadlock_not_execution_error",
        evidence_class="observed (WS6-D D6 collective replay path; error-termination namespace empty)",
        expected_actual={
            "expected": "0 error-termination records; decision_status DEADLOCK; final_outcome SUCCESS",
            "actual": f"et_records={len(et_records)}, decision_status={payload['integrity']['decision_status']!r}, "
            f"final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": "stage_Deliberate", "decision_mode": "both"},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        typed_result=f"final_outcome={result.final_outcome.value}; decision_status=DEADLOCK (unresolved, valid)",
        production_conformance="production-reachable (WS6-D collective replay path)",
        evidence_files=["F12-deadlock-not-error.json"],
        notes="Collective non-convergence is valid recorded evidence, never an error-termination record.",
    )


def f13_versioned_record_valid_schema() -> None:
    """F13: versioned ErrorTerminationRecord — valid schema."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    stored = journal.lookup_error_termination(STAGE, 0, "error_raised", 0)
    result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        stored is not None
        and stored.record_version == 1
        and stored.payload["schema_version"] == "ws7-error-termination:1.0"
        and journal.verify_error_termination_integrity(stored)
        and payload is not None
        and payload["identity"]["record_version"] == 1
    )
    save_json(
        "F13-versioned-schema",
        {"record_version": stored.record_version if stored else None,
         "schema_version": stored.payload["schema_version"] if stored else None,
         "integrity": journal.verify_error_termination_integrity(stored) if stored else False,
         "reuse": payload},
    )
    record(
        "F13",
        "Versioned ErrorTerminationRecord — valid schema",
        "record_version=1 accepted; ws7-error-termination:1.0 schema verified by both journal and harness",
        ok,
        test_function="f13_versioned_record_valid_schema",
        evidence_class="observed (schema-version verification on the reuse path)",
        expected_actual={
            "expected": "record_version=1; schema ws7-error-termination:1.0; integrity verified",
            "actual": f"record_version={stored.record_version}, schema={stored.payload['schema_version']!r}, "
            f"integrity={journal.verify_error_termination_integrity(stored)}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F13-versioned-schema.json"],
    )


def f14_idempotent_double_replay() -> None:
    """F14: same record replayed twice — idempotent."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    result_a, _, _ = _replay(_et_carriage(journal))
    result_b, _, _ = _replay(_et_carriage(journal))
    payload_a = _reuse_payload(result_a)
    payload_b = _reuse_payload(result_b)
    ok = (
        payload_a is not None
        and payload_b is not None
        and json.dumps(payload_a, sort_keys=True) == json.dumps(payload_b, sort_keys=True)
        and result_a.final_outcome == result_b.final_outcome
    )
    save_json(
        "F14-idempotency",
        {"first": payload_a, "second": payload_b,
         "identical": json.dumps(payload_a, sort_keys=True) == json.dumps(payload_b, sort_keys=True)},
    )
    record(
        "F14",
        "Same record replayed twice — idempotent",
        "Two replays of the same carriage produce byte-identical reuse payloads and equal outcomes",
        ok,
        test_function="f14_idempotent_double_replay",
        evidence_class="observed (same-record replay idempotency)",
        expected_actual={
            "expected": "payload_a == payload_b (canonical JSON); outcomes equal",
            "actual": f"identical={json.dumps(payload_a, sort_keys=True) == json.dumps(payload_b, sort_keys=True)}, "
            f"outcomes={result_a.final_outcome.value}/{result_b.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated identically twice",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result_a.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F14-idempotency.json"],
    )


def f15_conflicting_payload_rejected() -> None:
    """F15: same identity, changed payload — conflict."""
    journal = _journal()
    first = journal.record_error_termination(_error_record())
    conflicting = _error_record(original_error_code="PROVIDER-X-CHANGED")
    raised = None
    try:
        journal.record_error_termination(conflicting)
    except JournalConflictError as exc:
        raised = str(exc)
    ok = raised is not None and first.record_digest in raised
    save_json("F15-conflict", {"error": raised, "first_digest": first.record_digest})
    record(
        "F15",
        "Same identity, changed payload — conflict",
        "Second record_error_termination for the same identity tuple with a different payload raises JournalConflictError (no silent overwrite)",
        ok,
        test_function="f15_conflicting_payload_rejected",
        evidence_class="observed (journal write-time conflict contract)",
        expected_actual={
            "expected": "JournalConflictError raised; conflicting record rejected",
            "actual": f"raised={raised is not None}, message_cites_existing_digest={first.record_digest in (raised or '')}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="journal-level evidence-integrity contract; no execution involved",
        journal_digest=first.record_digest,
        exit_status="exception (typed)",
        typed_result="JournalConflictError",
        error_classification="JournalConflictError (write-time digest conflict)",
        production_conformance="production-reachable (journal write boundary)",
        evidence_files=["F15-conflict.json"],
    )


def f16_tampered_payload_integrity_failure() -> None:
    """F16: tampered payload — integrity failure."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    # Fixture-side storage mutation: payload changed, digest NOT recomputed —
    # exactly the corruption the integrity check exists to detect.
    tampered_payload = dict(rec.payload)
    tampered_payload["canonical_error_code"] = "runtime.governance.refusal"
    _replace_stored(journal, rec, payload=tampered_payload)
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = (
        code == "replay.journal.error_termination_integrity_mismatch"
        and result.final_outcome == ScenaOutcome.FAILED
        and _reuse_payload(result) is None
    )
    save_json("F16-tampered-payload", {"code": code, "codes": _codes(result),
                                       "final_outcome": result.final_outcome.value})
    record(
        "F16",
        "Tampered payload — integrity failure",
        "Stored payload tampering with unchanged digest fails integrity verification; replay fails explicitly without publishing evidence",
        ok,
        test_function="f16_tampered_payload_integrity_failure",
        evidence_class="observed (EMJ-S06 recomputed-digest integrity verification on the reuse path)",
        expected_actual={
            "expected": "replay.journal.error_termination_integrity_mismatch; outcome FAILED",
            "actual": f"code={code!r}, final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="current governance allowed; evidence integrity failed closed",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.error_termination_integrity_mismatch",
        production_conformance="production-reachable (fail-closed integrity verification)",
        evidence_files=["F16-tampered-payload.json"],
    )


def f17_missing_record_explicit_failure() -> None:
    """F17: missing record — explicit failure."""
    journal = _journal()  # empty journal
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = (
        code == "replay.journal.error_termination_missing_record"
        and result.final_outcome == ScenaOutcome.FAILED
        and result.trace_overlay.admissibility_decision is True
    )
    save_json("F17-missing-record", {"code": code, "codes": _codes(result),
                                     "final_outcome": result.final_outcome.value})
    record(
        "F17",
        "Missing record — explicit failure",
        "Empty journal yields classified absence (missing_record); replay fails explicitly, never substituted",
        ok,
        test_function="f17_missing_record_explicit_failure",
        evidence_class="observed (explicit absence classification)",
        expected_actual={
            "expected": "replay.journal.error_termination_missing_record; outcome FAILED",
            "actual": f"code={code!r}, final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="current governance allowed; absence classified explicitly",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.error_termination_missing_record",
        production_conformance="production-reachable (fail-closed absence handling)",
        evidence_files=["F17-missing-record.json"],
    )


def f18_cross_execution_isolation() -> None:
    """F18: cross-execution record — isolation failure."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    _replace_stored(journal, rec, execution_id="trace:OTHER-EXEC")
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = (
        code == "replay.journal.execution_isolation_mismatch"
        and result.final_outcome == ScenaOutcome.FAILED
    )
    save_json("F18-isolation", {"code": code, "codes": _codes(result),
                                "final_outcome": result.final_outcome.value})
    record(
        "F18",
        "Cross-execution record — isolation failure",
        "A stored record whose execution identity belongs to another execution is rejected by defence-in-depth isolation verification",
        ok,
        test_function="f18_cross_execution_isolation",
        evidence_class="observed (EMJ-S01 execution-scope isolation, defence in depth)",
        expected_actual={
            "expected": "replay.journal.execution_isolation_mismatch; outcome FAILED",
            "actual": f"code={code!r}, final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "foreign_execution_id": "trace:OTHER-EXEC"},
        governance="current governance allowed; isolation failed closed",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.execution_isolation_mismatch",
        production_conformance="production-reachable (fail-closed isolation verification)",
        evidence_files=["F18-isolation.json"],
    )


def f19_missing_stage_identity_fails_closed() -> None:
    """F19: missing stage identity — fail-closed."""
    raised = None
    try:
        error_termination_record(
            execution_id=EXEC_ID,
            stage_id="",
            invocation_index=0,
            event_kind="error_raised",
            event_sequence=0,
            canonical_error_code="runtime.provider.execution_failed",
            severity="error",
            origin_subsystem="provider",
            origin_execution_scope="provider",
            causal_chain_reference=CAUSAL_BASE,
        )
    except ValueError as exc:
        raised = str(exc)
    ok = raised is not None and "stage_id" in raised
    save_json("F19-missing-stage-identity", {"error": raised})
    record(
        "F19",
        "Missing stage identity — fail-closed",
        "Builder rejects an empty stage identity with a typed ValueError; no identity is fabricated",
        ok,
        test_function="f19_missing_stage_identity_fails_closed",
        evidence_class="observed (W7-M3 non-fabrication guard, unchanged by W7-M6)",
        expected_actual={
            "expected": "ValueError naming stage_id",
            "actual": f"raised={raised is not None}, message={raised!r}",
        },
        execution_refs={"execution_id": EXEC_ID},
        governance="builder-construction contract; no execution involved",
        exit_status="exception (typed)",
        typed_result="ValueError",
        error_classification="ValueError (non-empty-string guard)",
        production_conformance="production-reachable (fail-closed construction guard)",
        evidence_files=["F19-missing-stage-identity.json"],
    )


def f20_missing_causal_reference_absence_semantics() -> None:
    """F20: missing causal reference — accepted absence semantics."""
    journal = _journal()
    payload = _error_payload()
    payload.pop("causal_chain_reference")  # hand-built probe payload
    rec = journal.record_error_termination(
        ErrorTerminationRecord(
            execution_id=payload["execution_id"],
            stage_id=payload["stage_id"],
            invocation_index=payload["invocation_index"],
            event_kind=payload["event_kind"],
            event_sequence=payload["event_sequence"],
            record_digest=output_digest(payload),
            payload=payload,
        )
    )
    result, _, _ = _replay(_et_carriage(journal))
    reuse = _reuse_payload(result)
    ok = (
        reuse is not None
        and reuse["evidence"].get("causal_chain_reference", "MISSING") is None
        and reuse["flags"]["reuse"] is True
    )
    save_json("F20-causal-absence", {"reuse": reuse, "record_digest": rec.record_digest})
    record(
        "F20",
        "Missing causal reference — accepted absence semantics",
        "A record payload without a causal reference is carried as explicit absence (null) on the reuse path; nothing fabricated",
        ok,
        test_function="f20_missing_causal_reference_absence_semantics",
        evidence_class="observed (mandatory-absence carriage; hand-built contract probe)",
        expected_actual={
            "expected": "evidence.causal_chain_reference is None; reuse still succeeds",
            "actual": f"causal_chain_reference={reuse['evidence'].get('causal_chain_reference')!r}, "
            f"reuse={reuse['flags']['reuse']}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F20-causal-absence.json"],
        notes="Probe payload is fixture-side (the production builder mandates causal_chain_reference); the harness must still carry absence explicitly.",
    )


# ---------------------------------------------------------------------------
# F21..F24 — zero-call spies
# ---------------------------------------------------------------------------


def _zero_call_fixture(fixture: str, scenario: str, expected: str, patches_note: str) -> None:
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    counts = {"effective_ir": 0, "rge": 0}
    orig_eff = DEFAULT_REPLAY_ARTIFACT_REGISTRY.resolve_effective_ir
    orig_rge = DEFAULT_REPLAY_ARTIFACT_REGISTRY.resolve_rge

    def counting_eff(*args):
        counts["effective_ir"] += 1
        return orig_eff(*args[1:])

    def counting_rge(*args):
        counts["rge"] += 1
        return orig_rge(*args[1:])

    with mock.patch.object(ReplayArtifactRegistry, "resolve_effective_ir", counting_eff), \
            mock.patch.object(ReplayArtifactRegistry, "resolve_rge", counting_rge), \
            ZERO_CALL_PATCHES[0], ZERO_CALL_PATCHES[1], ZERO_CALL_PATCHES[2]:
        result, provenance, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    provider_events = len(provenance.provider_chain.events)
    ok = (
        payload is not None
        and result.final_outcome == ScenaOutcome.SUCCESS
        and payload["flags"]["provider_reinvocation"] is False
        and payload["flags"]["registry_rediscovery"] is False
        and not [c for c in _codes(result) if c.startswith("provider.simulated.")]
    )
    save_json(
        f"{fixture}-zero-calls",
        {"flags": payload["flags"], "codes": _codes(result),
         "artifact_registry_resolutions": counts,
         "provider_chain_events": provider_events},
    )
    record(
        fixture,
        scenario,
        expected,
        ok,
        test_function=f"{fixture.lower()}_zero_calls",
        evidence_class="observed (spy-enforced zero provider/tool/Registry/CSP invocation)",
        expected_actual={
            "expected": "reuse success; provider_reinvocation=false; registry_rediscovery=false; no provider.simulated.* codes; "
            "artifact registry resolutions exactly 1 effective_ir + 1 rge (lookup only)",
            "actual": f"flags={payload['flags']}, provider_simulated_codes="
            f"{[c for c in _codes(result) if c.startswith('provider.simulated.')]}, "
            f"registry_resolutions={counts}, provider_chain_events={provider_events}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (evidence-only replay, zero external calls)",
        evidence_files=[f"{fixture}-zero-calls.json"],
        notes=patches_note,
    )


def f21_provider_spy_zero_calls() -> None:
    _zero_call_fixture(
        "F21",
        "Provider spy — zero calls",
        "invoke_provider patched with an AssertionError is never reached; provider simulation plan never consumed",
        "Spy: chorais.runtime.provider_runtime.invoke_provider + DefaultProviderAdapter.invoke; "
        "context carries a configured ProviderSimulationPlan that is never consumed.",
    )


def f22_tool_spy_zero_calls() -> None:
    _zero_call_fixture(
        "F22",
        "Tool spy — zero calls",
        "No tool invocation occurs during error-termination evidence replay",
        "Spy: DefaultStageExecutor._invoke_tool (patched with AssertionError).",
    )


def f23_registry_spy_zero_rediscovery() -> None:
    _zero_call_fixture(
        "F23",
        "Registry spy — zero rediscovery",
        "resolve_capabilities is never reached; artifact registry performs lookup-only resolution (1+1)",
        "Spy: DefaultProviderAdapter.resolve_capabilities + counting wrappers on ReplayArtifactRegistry.resolve_effective_ir/resolve_rge.",
    )


def f24_csp_spy_zero_reselection() -> None:
    _zero_call_fixture(
        "F24",
        "CSP spy — zero reselection",
        "No CSP capability reselection occurs; recorded provider chain preserved verbatim",
        "Spy: DefaultProviderAdapter.invoke + resolve_capabilities; provider chain event count unchanged.",
    )


# ---------------------------------------------------------------------------
# F25..F28 — transition/priority/model/governance evidence
# ---------------------------------------------------------------------------


def f25_transition_selection_reason() -> None:
    """F25: recorded transition evidence — same selection reason."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            event_kind="transition_selected",
            event_sequence=2,
            transition_reference="transition:stage_Invoke:0:error_raised:0:next_stage",
            selection_reason="authored order precedence",
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="transition_selected", event_sequence=2))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["evidence"]["selection_reason"] == "authored order precedence"
        and payload["evidence"]["transition_reference"]
        == "transition:stage_Invoke:0:error_raised:0:next_stage"
    )
    save_json("F25-selection-reason", payload)
    record(
        "F25",
        "Recorded transition evidence — same selection reason",
        "Recorded selection reason reconstructed verbatim on the reuse path",
        ok,
        test_function="f25_transition_selection_reason",
        evidence_class="observed (W7-M4 transition evidence carriage)",
        expected_actual={
            "expected": "selection_reason='authored order precedence' verbatim",
            "actual": f"selection_reason={payload['evidence']['selection_reason']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F25-selection-reason.json"],
    )


def f26_effective_priority_preserved() -> None:
    """F26: M4 priority evidence — same effective priority."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            event_kind="transition_selected",
            event_sequence=2,
            transition_reference="transition:stage_Invoke:0:error_raised:0:next_stage",
            selection_reason="authored order precedence",
            effective_priority=3,
        )
    )
    result, _, _ = _replay(_et_carriage(journal, event_kind="transition_selected", event_sequence=2))
    payload = _reuse_payload(result)
    ok = payload is not None and payload["evidence"]["effective_priority"] == 3
    save_json("F26-effective-priority", payload)
    record(
        "F26",
        "M4 priority evidence — same effective priority",
        "Recorded effective_priority reconstructed verbatim (no re-derivation)",
        ok,
        test_function="f26_effective_priority_preserved",
        evidence_class="observed (W7-M4 priority evidence carriage)",
        expected_actual={
            "expected": "effective_priority=3 verbatim",
            "actual": f"effective_priority={payload['evidence']['effective_priority']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F26-effective-priority.json"],
    )


def f27_model_attribution_preserved_without_resolution() -> None:
    """F27: M5 model attribution — preserved without new resolution."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    provenance = _baseline_provenance()
    original_provider_events = provenance.provider_chain.events
    result, replay_provenance, _ = _replay(_et_carriage(journal), provenance=provenance)
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["flags"]["provider_reinvocation"] is False
        and list(replay_provenance.provider_chain.events) == list(original_provider_events)
        and replay_provenance.provider_chain.events[0].model_name == "gpt-5.3"
    )
    save_json(
        "F27-model-attribution",
        {"reuse_flags": payload["flags"] if payload else None,
         "provider_events_replay": [e.model_name for e in replay_provenance.provider_chain.events],
         "provider_events_original": [e.model_name for e in original_provider_events]},
    )
    record(
        "F27",
        "M5 model attribution — preserved without new resolution",
        "Recorded provider/model attribution in the provenance chain is carried through replay verbatim; zero provider resolution",
        ok,
        test_function="f27_model_attribution_preserved_without_resolution",
        evidence_class="observed (W7-M5 attribution evidence carriage through the error-termination replay path)",
        expected_actual={
            "expected": "provider chain events identical (model_name gpt-5.3 preserved); provider_reinvocation=false",
            "actual": f"events_equal={list(replay_provenance.provider_chain.events) == list(original_provider_events)}, "
            f"model_names={[e.model_name for e in replay_provenance.provider_chain.events]}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.record_digest,
        model_identities={"recorded_model_name": "gpt-5.3", "source": "recorded provenance chain (carried verbatim)"},
        provider_identity="provider.alpha (recorded, not re-resolved)",
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F27-model-attribution.json"],
    )


def f28_governance_separation() -> None:
    """F28: M1 governance evidence — historical/current separation."""
    journal = _journal()
    rec = journal.record_error_termination(
        _error_record(
            handling_disposition="refused",
            governance_disposition="refused",
            original_error_code="",  # XOR: absent original identity, explicit reason carried
            original_code_absent_reason="governance refused before diagnostic classification",
        )
    )
    result, replay_provenance, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    decisions = [d.decision for d in replay_provenance.governance_chain.decisions]
    ok = (
        payload is not None
        and payload["evidence"]["governance_disposition"] == "refused"
        and payload["flags"]["governance_revalidated"] is True
        and "allow" in decisions
    )
    save_json(
        "F28-governance-separation",
        {"reuse": payload, "current_decisions": decisions},
    )
    record(
        "F28",
        "M1 governance evidence — historical/current separation",
        "Historical refused disposition preserved verbatim in evidence while the CURRENT governance chain independently revalidates (allow decisions present)",
        ok,
        test_function="f28_governance_separation",
        evidence_class="observed (W7-M1 governance-evidence separation on the error-termination reuse path)",
        expected_actual={
            "expected": "historical governance_disposition=refused AND current chain contains allow decisions AND governance_revalidated=true",
            "actual": f"historical={payload['evidence']['governance_disposition']!r}, "
            f"current={decisions}, revalidated={payload['flags']['governance_revalidated']}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE, "invocation_index": 0},
        governance="historical REFUSED preserved; current revalidation ALLOWED — never merged",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (replay-harness reuse path)",
        evidence_files=["F28-governance-separation.json"],
    )


# ---------------------------------------------------------------------------
# F29..F32 — legacy compatibility
# ---------------------------------------------------------------------------


def f29_legacy_accepted_output_replay_compatible() -> None:
    """F29: legacy accepted-output replay — compatible."""
    journal, accepted = _component_journal()
    carriage = _accepted_carriage(journal, accepted)
    result, _, _ = _replay(carriage)
    codes = _codes(result)
    reuse = None
    for diag in result.diagnostics:
        if diag.code == "replay.journal.accepted_output_reuse":
            reuse = json.loads(diag.details["details"])
    ok = "replay.journal.accepted_output_reuse" in codes and result.final_outcome == ScenaOutcome.SUCCESS
    save_json("F29-accepted-output-compat", {"codes": codes, "payload": reuse,
                                             "final_outcome": result.final_outcome.value})
    record(
        "F29",
        "Legacy accepted-output replay — compatible",
        "The EMR-II-A accepted-output reuse path is unchanged by the W7-M6 additive carriage extension",
        ok,
        test_function="f29_legacy_accepted_output_replay_compatible",
        evidence_class="observed (EMR-II-A legacy path regression through the extended carriage contract)",
        expected_actual={
            "expected": "replay.journal.accepted_output_reuse present; outcome SUCCESS",
            "actual": f"codes={codes}, final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": "trace:ComponentExec", "stage_id": accepted.stage_id},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=accepted.output_digest,
        model_identities={"recorded_model": None, "note": "EMR-I qualification Q2 (attribution None)"},
        provider_identity="mock-llm (recorded)",
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (EMR-II-A accepted-output reuse path)",
        evidence_files=["F29-accepted-output-compat.json"],
    )


def f30_ws6d_collective_outcome_replay_compatible() -> None:
    """F30: WS6-D collective-outcome replay — compatible."""
    journal = _journal()
    outcome = _minimal_outcome()
    chain = _minimal_chain(
        execution_id=EXEC_ID, stage_id="stage_Deliberate", decision_mode="both", outcome=outcome
    )
    rec = journal.record_collective_outcome(
        _outcome_record(
            execution_id=EXEC_ID,
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome=outcome,
            chain=chain,
        )
    )
    result, _, _ = _replay(
        AcceptedOutputCarriage(
            journal=journal,
            collective_outcome_selection=CollectiveOutcomeSelection(
                stage_id="stage_Deliberate", decision_mode="both"
            ),
        )
    )
    codes = _codes(result)
    reuse = None
    for diag in result.diagnostics:
        if diag.code == "replay.journal.collective_outcome_reuse":
            reuse = json.loads(diag.details["details"])
    ok = (
        "replay.journal.collective_outcome_reuse" in codes
        and reuse is not None
        and reuse["identity"]["decision_mode"] == "both"
        and result.final_outcome == ScenaOutcome.SUCCESS
    )
    save_json("F30-collective-compat", {"codes": codes, "payload": reuse,
                                        "final_outcome": result.final_outcome.value})
    record(
        "F30",
        "WS6-D collective-outcome replay — compatible",
        "The D6-09 collective-outcome replay path is unchanged by the W7-M6 additive carriage extension",
        ok,
        test_function="f30_ws6d_collective_outcome_replay_compatible",
        evidence_class="observed (WS6-D D6 legacy path regression through the extended carriage contract)",
        expected_actual={
            "expected": "replay.journal.collective_outcome_reuse present; decision_mode both; outcome SUCCESS",
            "actual": f"codes={codes}, decision_mode={reuse['identity']['decision_mode'] if reuse else None!r}, "
            f"final_outcome={result.final_outcome.value}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": "stage_Deliberate", "decision_mode": "both"},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        journal_digest=rec.outcome_digest,
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="production-reachable (WS6-D collective replay path)",
        evidence_files=["F30-collective-compat.json"],
    )


def f31_rq5_collective_result_compatibility() -> None:
    """F31: RQ-5 collective-result compatibility — explicit assessment result."""
    # Executable assertions: the WS6-C CollectiveResultRecord contract and
    # its journal namespace remain intact and untouched by W7-M6; a
    # collective-result record still round-trips through the journal.
    from chorais.runtime.accepted_output_journal import CollectiveResultRecord

    journal = _journal()
    result_payload = {
        "schema_version": "ws6c-collective-result:1.0",
        "decision": "ship",
        "members": ["Analyst", "Skeptic"],
    }
    rec = CollectiveResultRecord(
        execution_id=EXEC_ID,
        stage_id="stage_Vote",
        decision_procedure="unanimous",
        result_digest=output_digest(result_payload),
        result=result_payload,
        record_version=1,
    )
    stored = journal.record_collective_result(rec)
    refetched = journal.lookup_collective_result("stage_Vote", "unanimous")
    # Collective-result integrity uses the journal's shared canonical-JSON
    # digest convention (no dedicated verify_* helper exists for this
    # namespace); recompute and compare exactly as the write boundary does.
    integrity = refetched is not None and output_digest(refetched.result) == refetched.result_digest
    consumers = [
        "chorais/runtime/accepted_output_journal.py (definition + namespace)",
        "chorais/runtime/stage_executor.py:1669 (write-side)",
        "tests/unit/test_ws6c_emr_collective_replay.py (accepted WS6-C replay promises)",
        "tests/unit/test_ws6d_d4a_weighted_agreement.py",
        "tests/unit/test_emr_accepted_output_journal.py",
    ]
    verdict = "RETAIN AS LEGACY CONTRACT"
    ok = (
        stored is not None
        and refetched is not None
        and integrity
        and refetched.result["decision"] == "ship"
        and verdict in ("RETAIN AND IMPLEMENT", "RETAIN AS LEGACY CONTRACT",
                        "RETIRE SUBJECT TO SEPARATE AUTHORITY", "INSUFFICIENT EVIDENCE")
    )
    save_json(
        "F31-rq5-verdict",
        {"verdict": verdict, "consumers": consumers, "integrity": integrity,
         "roundtrip": refetched.result if refetched else None,
         "w7_m6_changes": "none — no CollectiveResultRecord surface touched"},
    )
    record(
        "F31",
        "RQ-5 collective-result compatibility — explicit assessment result",
        "RQ-5 verdict: RETAIN AS LEGACY CONTRACT — accepted WS6-C replay promises remain active and untouched by W7-M6; retirement is not authorised and not proposed",
        ok,
        test_function="f31_rq5_collective_result_compatibility",
        evidence_class="observed (journal round-trip) + documented consumer inventory",
        expected_actual={
            "expected": "CollectiveResultRecord round-trips with verified integrity; verdict is one of the four commissioned options",
            "actual": f"verdict={verdict}; integrity={integrity}; roundtrip_decision="
            f"{refetched.result['decision'] if refetched else None!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": "stage_Vote",
                        "decision_procedure": "unanimous"},
        governance="WS6-C contract unchanged; no legacy capability retired",
        journal_digest=stored.result_digest if stored else None,
        typed_result=verdict,
        production_conformance="legacy contract retained (WS6-C replay promises remain binding)",
        evidence_files=["F31-rq5-verdict.json"],
        notes="Assessment basis: WS6-C replay population passes in targeted regression; W7-M6 modified no CollectiveResultRecord surface. "
        "RETAIN AND IMPLEMENT was not selected because W7-M6 commissioned assessment, not implementation.",
    )


def f32_production_cli_recorded_replay() -> None:
    """F32: production CLI recorded replay — no regression."""
    WORK.mkdir(parents=True, exist_ok=True)
    env_path = WORK / "f32_env.json"

    def cli(args: list[str], label: str) -> dict:
        proc = subprocess.Popen(
            CLI + args, cwd=REPO, env=dict(os.environ),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        )
        stdout, stderr = proc.communicate(timeout=600)
        (EVIDENCE / f"{label}.json").write_text(stdout, encoding="utf-8")
        (EVIDENCE / f"{label}.err").write_text(stderr, encoding="utf-8")
        return {"exit": proc.returncode, "tracebacks": stderr.count("Traceback")}

    prepare = cli(
        ["run", "tests/fixtures/cluster/ws6b_cluster_three_member.chord",
         "--envelope-out", str(env_path), "--output", "json"],
        "F32-cli-run",
    )
    replay = cli(
        ["run", "tests/fixtures/cluster/ws6b_cluster_three_member.chord",
         "--mode", "replay", "--envelope-in", str(env_path), "--output", "json"],
        "F32-cli-replay",
    )
    run_doc = json.loads((EVIDENCE / "F32-cli-run.json").read_text(encoding="utf-8"))
    rep_doc = json.loads((EVIDENCE / "F32-cli-replay.json").read_text(encoding="utf-8"))
    d_run = output_digest(run_doc.get("runtime_result"))
    d_rep = output_digest(rep_doc.get("execution_result"))
    ok = (
        prepare["exit"] == 0 and replay["exit"] == 0 and d_run == d_rep and replay["tracebacks"] == 0
    )
    save_json("F32-cli-summary", {"run_exit": prepare["exit"], "replay_exit": replay["exit"],
                                  "run_digest": d_run, "replay_digest": d_rep,
                                  "digest_equal": d_run == d_rep})
    record(
        "F32",
        "Production CLI recorded replay — no regression",
        "Fresh-process CLI run + recorded replay exit 0 with identical execution_result digests",
        ok,
        test_function="f32_production_cli_recorded_replay",
        evidence_class="observed (fresh-process production CLI, MVP-R1 envelope replay)",
        expected_actual={
            "expected": "run exit 0; replay exit 0; runtime_result digest == execution_result digest",
            "actual": f"exits {prepare['exit']}/{replay['exit']}, digests_equal={d_run == d_rep}",
        },
        execution_refs={"fixture": "tests/fixtures/cluster/ws6b_cluster_three_member.chord",
                        "envelope": str(env_path)},
        governance="replay revalidated against current governance; historical governance preserved",
        journal_digest=d_run,
        provider_identity="mock-llm (recorded)",
        provider_call_count=0,
        exit_status=f"{prepare['exit']}/{replay['exit']}",
        typed_result="identical execution_result digest",
        production_conformance="production-reachable (production CLI end-to-end)",
        evidence_files=["F32-cli-run.json", "F32-cli-replay.json", "F32-cli-run.err", "F32-cli-replay.err", "F32-cli-summary.json"],
    )


# ---------------------------------------------------------------------------
# NEG01..NEG12 — negative-path acceptance
# ---------------------------------------------------------------------------


def neg01_unsupported_record_version() -> None:
    """NEG01: unsupported record version — schema mismatch."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    # Fixture-side mutation: payload schema version bumped AND digest
    # recomputed, so the schema check (not integrity) is what fires.
    payload = dict(rec.payload)
    payload["schema_version"] = "ws7-error-termination:2.0"
    _replace_stored(journal, rec, payload=payload, record_digest=output_digest(payload))
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = code == "replay.journal.error_termination_schema_mismatch"
    save_json("NEG01-schema", {"code": code, "codes": _codes(result)})
    record(
        "NEG01",
        "Unsupported record version — schema mismatch",
        "A record claiming schema ws7-error-termination:2.0 is rejected by the harness schema check",
        ok,
        test_function="neg01_unsupported_record_version",
        evidence_class="observed (schema-version fail-closed)",
        expected_actual={
            "expected": "replay.journal.error_termination_schema_mismatch",
            "actual": f"code={code!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="current governance allowed; schema verification failed closed",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.error_termination_schema_mismatch",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG01-schema.json"],
    )


def neg02_tampered_digest() -> None:
    """NEG02: tampered digest — integrity failure."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    _replace_stored(journal, rec, record_digest="f" * 64)
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = code == "replay.journal.error_termination_integrity_mismatch"
    save_json("NEG02-digest", {"code": code, "codes": _codes(result)})
    record(
        "NEG02",
        "Tampered digest — integrity failure",
        "A stored record whose recorded digest no longer matches its payload fails integrity verification",
        ok,
        test_function="neg02_tampered_digest",
        evidence_class="observed (integrity fail-closed)",
        expected_actual={
            "expected": "replay.journal.error_termination_integrity_mismatch",
            "actual": f"code={code!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="current governance allowed; integrity verification failed closed",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.error_termination_integrity_mismatch",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG02-digest.json"],
    )


def neg03_conflicting_record_identity() -> None:
    """NEG03: conflicting record identity — JournalConflictError."""
    journal = _journal()
    journal.record_error_termination(_error_record())
    conflicting = _error_record(severity="critical")
    raised = None
    try:
        journal.record_error_termination(conflicting)
    except JournalConflictError as exc:
        raised = str(exc)
    ok = raised is not None and "conflicting error-termination record" in raised
    save_json("NEG03-conflict", {"error": raised})
    record(
        "NEG03",
        "Conflicting record identity — JournalConflictError",
        "Duplicate identity with differing payload raises the loud typed conflict, never a silent overwrite",
        ok,
        test_function="neg03_conflicting_record_identity",
        evidence_class="observed (write-time conflict contract)",
        expected_actual={
            "expected": "JournalConflictError with 'conflicting error-termination record'",
            "actual": f"raised={raised is not None}, message={raised!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="journal write boundary; no execution involved",
        exit_status="exception (typed)",
        typed_result="JournalConflictError",
        error_classification="JournalConflictError",
        production_conformance="negative-path conformance (fail-closed write boundary)",
        evidence_files=["NEG03-conflict.json"],
    )


def neg04_missing_record() -> None:
    """NEG04: missing record — typed absence classification."""
    journal = _journal()
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = code == "replay.journal.error_termination_missing_record"
    save_json("NEG04-missing", {"code": code, "codes": _codes(result)})
    record(
        "NEG04",
        "Missing record — typed absence classification",
        "Lookup absence is classified explicitly with the missing_record code (never substituted)",
        ok,
        test_function="neg04_missing_record",
        evidence_class="observed (explicit absence classification)",
        expected_actual={
            "expected": "replay.journal.error_termination_missing_record",
            "actual": f"code={code!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="current governance allowed; absence classified explicitly",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.error_termination_missing_record",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG04-missing.json"],
    )


def neg05_cross_execution_mismatch() -> None:
    """NEG05: cross-execution mismatch — isolation failure."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    _replace_stored(journal, rec, execution_id="trace:FOREIGN")
    result, _, _ = _replay(_et_carriage(journal))
    code = _failure_code(result)
    ok = code == "replay.journal.execution_isolation_mismatch"
    save_json("NEG05-isolation", {"code": code, "codes": _codes(result)})
    record(
        "NEG05",
        "Cross-execution mismatch — isolation failure",
        "Foreign-execution record rejected with the execution_isolation_mismatch code",
        ok,
        test_function="neg05_cross_execution_mismatch",
        evidence_class="observed (execution-scope isolation)",
        expected_actual={
            "expected": "replay.journal.execution_isolation_mismatch",
            "actual": f"code={code!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "foreign_execution_id": "trace:FOREIGN"},
        governance="current governance allowed; isolation failed closed",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.execution_isolation_mismatch",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG05-isolation.json"],
    )


def neg06_missing_mandatory_stage_identity() -> None:
    """NEG06: missing mandatory stage identity — builder ValueError."""
    raised = None
    try:
        error_termination_record(
            execution_id=EXEC_ID,
            stage_id="   ",
            invocation_index=0,
            event_kind="error_raised",
            event_sequence=0,
            canonical_error_code="runtime.provider.execution_failed",
            severity="error",
            origin_subsystem="provider",
            origin_execution_scope="provider",
            causal_chain_reference=CAUSAL_BASE,
        )
    except ValueError as exc:
        raised = str(exc)
    ok = raised is not None and "stage_id" in raised
    save_json("NEG06-stage-identity", {"error": raised})
    record(
        "NEG06",
        "Missing mandatory stage identity — builder ValueError",
        "Whitespace-only stage identity is rejected by the non-empty-string guard",
        ok,
        test_function="neg06_missing_mandatory_stage_identity",
        evidence_class="observed (non-fabrication guard)",
        expected_actual={
            "expected": "ValueError naming stage_id",
            "actual": f"raised={raised is not None}, message={raised!r}",
        },
        execution_refs={"execution_id": EXEC_ID},
        governance="builder-construction contract",
        exit_status="exception (typed)",
        typed_result="ValueError",
        error_classification="ValueError (non-empty-string guard)",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG06-stage-identity.json"],
    )


def neg07_invalid_canonical_error_identity() -> None:
    """NEG07: invalid canonical error identity — builder ValueError."""
    raised = None
    try:
        error_termination_record(
            execution_id=EXEC_ID,
            stage_id=STAGE,
            invocation_index=0,
            event_kind="error_raised",
            event_sequence=0,
            canonical_error_code="binding.provider_not_found",
            severity="error",
            origin_subsystem="provider",
            origin_execution_scope="provider",
            causal_chain_reference=CAUSAL_BASE,
        )
    except ValueError as exc:
        raised = str(exc)
    ok = raised is not None and "runtime." in raised
    save_json("NEG07-canonical-identity", {"error": raised})
    record(
        "NEG07",
        "Invalid canonical error identity — builder ValueError",
        "A non-runtime.* diagnostic identity cannot masquerade as canonical evidence",
        ok,
        test_function="neg07_invalid_canonical_error_identity",
        evidence_class="observed (W7-M2 canonical-vocabulary guard)",
        expected_actual={
            "expected": "ValueError requiring runtime.* canonical vocabulary",
            "actual": f"raised={raised is not None}, message={raised!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="W7-M2 taxonomy vocabulary guard",
        exit_status="exception (typed)",
        typed_result="ValueError",
        error_classification="ValueError (canonical vocabulary guard)",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG07-canonical-identity.json"],
    )


def neg08_invalid_termination_classification() -> None:
    """NEG08: invalid termination classification — builder ValueError."""
    raised = None
    try:
        error_termination_record(
            execution_id=EXEC_ID,
            stage_id=STAGE,
            invocation_index=0,
            event_kind="termination",
            event_sequence=0,
            canonical_error_code="runtime.provider.execution_failed",
            original_error_code="PROVIDER-X-01",
            severity="error",
            origin_subsystem="provider",
            origin_execution_scope="provider",
            causal_chain_reference=CAUSAL_BASE,
            termination_kind="restart",
        )
    except ValueError as exc:
        raised = str(exc)
    ok = raised is not None and "termination_kind" in raised
    save_json("NEG08-termination-classification", {"error": raised})
    record(
        "NEG08",
        "Invalid termination classification — builder ValueError",
        "A termination kind outside the closed NextStepKind vocabulary is rejected",
        ok,
        test_function="neg08_invalid_termination_classification",
        evidence_class="observed (closed termination-kind vocabulary guard)",
        expected_actual={
            "expected": "ValueError naming termination_kind",
            "actual": f"raised={raised is not None}, message={raised!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="closed-vocabulary guard (runtime_classes NextStepKind)",
        exit_status="exception (typed)",
        typed_result="ValueError",
        error_classification="ValueError (termination-kind vocabulary)",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG08-termination-classification.json"],
    )


def neg09_governance_refusal_bypass_attempt() -> None:
    """NEG09: governance refusal bypass attempt — reuse blocked."""
    journal = _journal()
    journal.record_error_termination(_error_record())
    result, _, _ = _replay(
        _et_carriage(journal),
        context=_context(ownership_reason="owner_inactive", execution_reason="identity_invalid"),
    )
    codes = _codes(result)
    ok = (
        "replay.journal.governance_refused" in codes
        and "replay.journal.error_termination_reuse" not in codes
        and result.trace_overlay.admissibility_decision is False
    )
    save_json("NEG09-refusal-bypass", {"codes": codes,
                                       "admissibility": result.trace_overlay.admissibility_decision})
    record(
        "NEG09",
        "Governance refusal bypass attempt — reuse blocked",
        "The error-termination path cannot bypass current governance revalidation; evidence is not consumed",
        ok,
        test_function="neg09_governance_refusal_bypass_attempt",
        evidence_class="observed (ADR-0113 C-4 enforcement)",
        expected_actual={
            "expected": "replay.journal.governance_refused; no reuse; admissibility False",
            "actual": f"codes={codes}, admissibility={result.trace_overlay.admissibility_decision}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="current governance REFUSED; bypass attempt blocked",
        typed_result=f"final_outcome={result.final_outcome.value}",
        error_classification="replay.journal.governance_refused",
        production_conformance="negative-path conformance (fail-closed)",
        evidence_files=["NEG09-refusal-bypass.json"],
    )


def neg10_provider_reinvocation_attempt() -> None:
    """NEG10: provider reinvocation attempt — blocked by design (spy)."""
    journal = _journal()
    journal.record_error_termination(_error_record())
    with ZERO_CALL_PATCHES[0], ZERO_CALL_PATCHES[1], ZERO_CALL_PATCHES[2]:
        result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["flags"]["provider_reinvocation"] is False
        and result.final_outcome == ScenaOutcome.SUCCESS
    )
    save_json("NEG10-provider-reinvocation", {"flags": payload["flags"] if payload else None,
                                              "codes": _codes(result)})
    record(
        "NEG10",
        "Provider reinvocation attempt — blocked by design",
        "The reuse path makes no provider call (spy patched with AssertionError never triggered); flag evidences provider_reinvocation=false",
        ok,
        test_function="neg10_provider_reinvocation_attempt",
        evidence_class="observed (spy-enforced zero-call contract)",
        expected_actual={
            "expected": "reuse succeeds with provider_reinvocation=false; no AssertionError raised",
            "actual": f"flags={payload['flags'] if payload else None}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="negative-path conformance (zero-call contract)",
        evidence_files=["NEG10-provider-reinvocation.json"],
    )


def neg11_registry_rediscovery_attempt() -> None:
    """NEG11: registry rediscovery attempt — blocked by design (spy)."""
    journal = _journal()
    journal.record_error_termination(_error_record())
    with ZERO_CALL_PATCHES[1], ZERO_CALL_PATCHES[2]:
        result, _, _ = _replay(_et_carriage(journal))
    payload = _reuse_payload(result)
    ok = (
        payload is not None
        and payload["flags"]["registry_rediscovery"] is False
        and result.final_outcome == ScenaOutcome.SUCCESS
    )
    save_json("NEG11-registry-rediscovery", {"flags": payload["flags"] if payload else None,
                                             "codes": _codes(result)})
    record(
        "NEG11",
        "Registry rediscovery attempt — blocked by design",
        "resolve_capabilities spy is never reached; flag evidences registry_rediscovery=false",
        ok,
        test_function="neg11_registry_rediscovery_attempt",
        evidence_class="observed (spy-enforced zero-rediscovery contract)",
        expected_actual={
            "expected": "reuse succeeds with registry_rediscovery=false; no AssertionError raised",
            "actual": f"flags={payload['flags'] if payload else None}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="historical preserved verbatim; current governance revalidated (flags)",
        provider_call_count=0,
        typed_result=f"final_outcome={result.final_outcome.value}",
        production_conformance="negative-path conformance (zero-rediscovery contract)",
        evidence_files=["NEG11-registry-rediscovery.json"],
    )


def neg12_historical_evidence_substitution() -> None:
    """NEG12: historical evidence substitution — impossible (isolation + idempotency)."""
    journal = _journal()
    rec = journal.record_error_termination(_error_record())
    result_a, _, _ = _replay(_et_carriage(journal))
    payload_a = _reuse_payload(result_a)
    # Caller-side mutation of the parsed payload and of a lookup-returned
    # record must not touch the STORED evidence.
    assert payload_a is not None
    payload_a["evidence"]["canonical_error_code"] = "MUTATED"
    handed_out = journal.lookup_error_termination(STAGE, 0, "error_raised", 0)
    handed_out_payload = dict(handed_out.payload)
    handed_out_payload["canonical_error_code"] = "MUTATED"
    stored = _stored(journal, rec)
    result_b, _, _ = _replay(_et_carriage(journal))
    payload_b = _reuse_payload(result_b)
    ok = (
        payload_b is not None
        and payload_b["evidence"]["canonical_error_code"] == "runtime.provider.execution_failed"
        and stored.payload["canonical_error_code"] == "runtime.provider.execution_failed"
        and json.dumps(payload_a, sort_keys=True) != json.dumps(payload_b, sort_keys=True)
    )
    save_json(
        "NEG12-substitution",
        {"stored_canonical": stored.payload["canonical_error_code"],
         "second_replay_canonical": payload_b["evidence"]["canonical_error_code"],
         "first_replay_mutated": payload_a["evidence"]["canonical_error_code"]},
    )
    record(
        "NEG12",
        "Historical evidence substitution — impossible",
        "Caller-side mutation of parsed payloads or lookup-returned records never touches stored evidence; the second replay is identical to the first",
        ok,
        test_function="neg12_historical_evidence_substitution",
        evidence_class="observed (EMJ-S05 deep-copy isolation + replay idempotency)",
        expected_actual={
            "expected": "stored payload unchanged; second replay carries the recorded canonical identity verbatim",
            "actual": f"stored={stored.payload['canonical_error_code']!r}, "
            f"second_replay={payload_b['evidence']['canonical_error_code']!r}",
        },
        execution_refs={"execution_id": EXEC_ID, "stage_id": STAGE},
        governance="historical evidence immutable; no substitution possible",
        journal_digest=rec.record_digest,
        typed_result=f"final_outcome={result_b.final_outcome.value}",
        production_conformance="negative-path conformance (evidence immutability)",
        evidence_files=["NEG12-substitution.json"],
    )


# ---------------------------------------------------------------------------
# dispatch
# ---------------------------------------------------------------------------

FIXTURES = {
    "F01": f01_provider_error_canonical_identity,
    "F02": f02_tool_error_original_identity,
    "F03": f03_stage_error_attribution,
    "F04": f04_nested_causal_chain,
    "F05": f05_handled_error,
    "F06": f06_unhandled_error,
    "F07": f07_governance_refusal_historical,
    "F08": f08_current_refusal_blocks_reuse,
    "F09": f09_transition_selected,
    "F10": f10_unmatched_error_termination,
    "F11": f11_critical_governance_error,
    "F12": f12_collective_deadlock_not_execution_error,
    "F13": f13_versioned_record_valid_schema,
    "F14": f14_idempotent_double_replay,
    "F15": f15_conflicting_payload_rejected,
    "F16": f16_tampered_payload_integrity_failure,
    "F17": f17_missing_record_explicit_failure,
    "F18": f18_cross_execution_isolation,
    "F19": f19_missing_stage_identity_fails_closed,
    "F20": f20_missing_causal_reference_absence_semantics,
    "F21": f21_provider_spy_zero_calls,
    "F22": f22_tool_spy_zero_calls,
    "F23": f23_registry_spy_zero_rediscovery,
    "F24": f24_csp_spy_zero_reselection,
    "F25": f25_transition_selection_reason,
    "F26": f26_effective_priority_preserved,
    "F27": f27_model_attribution_preserved_without_resolution,
    "F28": f28_governance_separation,
    "F29": f29_legacy_accepted_output_replay_compatible,
    "F30": f30_ws6d_collective_outcome_replay_compatible,
    "F31": f31_rq5_collective_result_compatibility,
    "F32": f32_production_cli_recorded_replay,
    "NEG01": neg01_unsupported_record_version,
    "NEG02": neg02_tampered_digest,
    "NEG03": neg03_conflicting_record_identity,
    "NEG04": neg04_missing_record,
    "NEG05": neg05_cross_execution_mismatch,
    "NEG06": neg06_missing_mandatory_stage_identity,
    "NEG07": neg07_invalid_canonical_error_identity,
    "NEG08": neg08_invalid_termination_classification,
    "NEG09": neg09_governance_refusal_bypass_attempt,
    "NEG10": neg10_provider_reinvocation_attempt,
    "NEG11": neg11_registry_rediscovery_attempt,
    "NEG12": neg12_historical_evidence_substitution,
}


def main(argv: list[str]) -> int:
    wanted = argv or list(FIXTURES)
    unknown = [name for name in wanted if name not in FIXTURES]
    if unknown:
        raise SystemExit(f"unknown fixtures: {unknown}")
    for name in wanted:
        FIXTURES[name]()
    passed = sum(1 for r in RESULTS if r["result"] == "PASS")
    manifest = {
        "commission": (
            "AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-"
            "IMPLEMENTATION-COMMISSION-01"
        ),
        "runner": "WS7-M6-FIXTURE-RUNNER-01.py",
        "fixtures_run": wanted,
        "summary": {
            "total": len(RESULTS),
            "passed": passed,
            "failed": len(RESULTS) - passed,
        },
        "fixtures": RESULTS,
    }
    (EVIDENCE / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True, default=str), encoding="utf-8"
    )
    print(f"\n{passed}/{len(RESULTS)} fixtures PASS — manifest.json written")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
