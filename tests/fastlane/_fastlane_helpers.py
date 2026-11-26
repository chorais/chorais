from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import _build_executable_plan, run_chord_source
from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
from chorais.execution.registry_contract_matrix_runner import (
    assemble_canonical_conformance_report,
    run_contract_matrix,
)
from chorais.execution.admission_conformance_report import (
    generate_admission_conformance_report,
)
from chorais.execution.admission_runtime import validate_admission_replay_oracle
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.replay_contract import canonical_hash
from chorais.runtime.runtime_classes import to_canonical_dict

from tests.admission.suite._admission_suite_helpers import (
    build_envelope,
    build_execution_context,
    dark_cases,
    execute_coverage_trace,
    execute_traced_decision,
    governed_metadata,
    persona_request_payload,
    replay_result_for,
    trace_payload,
    ungoverned_metadata,
)


_GOLDEN_INPUT = Path(__file__).resolve().parents[1] / "golden" / "simple" / "input.chord"


@dataclass
class GoldenBundle:
    chord: dict[str, Any]
    x8_report: dict[str, Any]
    admission_report: dict[str, Any]
    enforcement_payload: dict[str, Any]
    replay_payload: dict[str, Any]
    envelope_payload: dict[str, Any]


@dataclass
class DarkBundle:
    code: str
    payload: dict[str, Any]
    replay: dict[str, Any]
    report: dict[str, Any]


def stable(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): stable(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple)):
        return [stable(item) for item in value]
    return value


def digest(value: Any) -> str:
    return canonical_hash(stable(value))


def run_chord_pipeline_golden() -> dict[str, Any]:
    source = _GOLDEN_INPUT.read_text(encoding="utf-8")
    canonical = chord_to_scena(source, filename=str(_GOLDEN_INPUT))
    runtime_context = build_runtime_context(canonical, filename=str(_GOLDEN_INPUT)).to_dict()
    runtime_result = to_canonical_dict(run_chord_source(source, filename=str(_GOLDEN_INPUT)))
    executable_plan = to_canonical_dict(_build_executable_plan(build_runtime_context(canonical, filename=str(_GOLDEN_INPUT)), canonical))
    return {
        "canonical": to_canonical_dict(canonical),
        "runtime_context": runtime_context,
        "runtime_result": runtime_result,
        "executable_plan": executable_plan,
    }


def run_x8_conformance_report() -> dict[str, Any]:
    summary = run_contract_matrix()["summary"]
    report = assemble_canonical_conformance_report(summary=summary).render_structured_report()
    return stable(report)


def run_admission_golden_report() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    replay = replay_result_for(decisions)
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )
    report = generate_admission_conformance_report(payload, replay, decisions)
    return stable(payload), stable(replay), stable(report)


def run_admission_dark_bundle(code: str) -> DarkBundle:
    case = next(item for item in dark_cases() if item.code == code)
    snapshot = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name=case.entry_name,
        metadata=case.metadata,
        extra_context=case.extra_context,
        trace_ref=f"trace:fastlane:{code}:{case.entry_name}",
    )
    payload = trace_payload(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    replay = replay_result_for(decisions)
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )
    report = generate_admission_conformance_report(payload, replay, decisions)
    return DarkBundle(code=code, payload=stable(payload), replay=stable(replay), report=stable(report))


def run_golden_bundle() -> GoldenBundle:
    chord = run_chord_pipeline_golden()
    x8_report = run_x8_conformance_report()
    admission_payload, admission_replay, admission_report = run_admission_golden_report()
    envelope = build_envelope(run_id="run-fastlane-golden")
    envelope_payload = {
        "enforcement_decisions": [dict(item) for item in envelope.enforcement_decisions],
        "enforcement_diagnostics": [dict(item) for item in envelope.enforcement_diagnostics],
        "runtime_metadata": stable(dict(envelope.runtime_metadata)),
    }
    return GoldenBundle(
        chord=stable(chord),
        x8_report=x8_report,
        admission_report=admission_report,
        enforcement_payload=admission_payload,
        replay_payload=admission_replay,
        envelope_payload=stable(envelope_payload),
    )


def governed_vs_ungoverned_snapshots() -> dict[str, Any]:
    governed = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="fastlane-governed",
        metadata=governed_metadata(),
        trace_ref="trace:fastlane:gov",
    )
    ungoverned = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="fastlane-ungoverned",
        metadata=ungoverned_metadata(),
        trace_ref="trace:fastlane:ungov",
    )
    return {
        "governed": trace_payload(governed),
        "ungoverned": trace_payload(ungoverned),
    }


def loader_admission_results() -> dict[str, Any]:
    loader = run_loader_admission_security_gate_authoritative(
        "fastlane-loader-dark",
        "providers",
        payload={
            "source_type": "entry_point",
            "metadata": {
                "entry_point": "pkg.providers:Adapter",
                "governance_contract": {
                    "governanceId": "gov-loader-dark",
                    "governance_schema_version": "chorais-governance:0.9.0",
                },
            },
            "provenance_chain": ["root"],
            "signature_status": "verified",
            "signature_authority": "chorus-runtime",
        },
    )
    security_metadata = stable(asdict(loader.security_metadata))
    security_metadata["evaluated_at"] = "<stable>"

    return {
        "accepted": loader.accepted,
        "enforcement_action": loader.enforcement_action.value,
        "diagnostics": [asdict(diag) for diag in loader.diagnostics],
        "security_metadata": security_metadata,
    }


def persona_provider_contexts() -> dict[str, Any]:
    allowed_ctx = build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
    denied_ctx = build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    return {
        "allowed_context": deepcopy(allowed_ctx),
        "denied_context": deepcopy(denied_ctx),
        "request": persona_request_payload(),
    }


def drift_fingerprints_from_bundle(bundle: GoldenBundle) -> dict[str, str]:
    return {
        "chord": digest(bundle.chord),
        "x8": digest(bundle.x8_report),
        "admission": digest(bundle.admission_report),
        "enforcement_payload": digest(bundle.enforcement_payload),
        "replay": digest(bundle.replay_payload),
        "envelope": digest(bundle.envelope_payload),
    }
