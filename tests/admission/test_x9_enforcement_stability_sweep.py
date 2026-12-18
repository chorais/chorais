from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, field
import json
import re
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
from chorais.execution.admission import RegistryExtensionLoader
from chorais.execution.admission_conformance_report import (
    generate_admission_conformance_report,
)
from chorais.execution.admission_runtime import (
    validate_admission_replay_oracle,
)
from chorais.runtime.errors import PersonaProviderError, ProviderInvocationRuntimeError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.provider_runtime import invoke_provider
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    ScenaExecutionEnvelopeError,
    _run_admission_for_envelope,
    validate_replay_envelope,
    validate_runtime_determinism,
)

from tests.admission.suite._admission_suite_helpers import (
    FakeRuntimeHub,
    StubRuntimeHubForPersona,
    bind_temp_log,
    build_envelope,
    build_execution_context,
    conformance_report_from_snapshot,
    dark_cases,
    execute_coverage_trace,
    execute_traced_decision,
    governed_metadata,
    persona_request_payload,
    replay_result_for,
    trace_payload,
    ungoverned_metadata,
)


_RUN_COUNT = 3


@dataclass
class _PipelineBundle:
    coverage_payload: dict[str, Any]
    coverage_replay: dict[str, Any]
    coverage_report: dict[str, Any]
    dark_payloads: list[dict[str, Any]]
    dark_replays: list[dict[str, Any]]
    dark_reports: list[dict[str, Any]]
    envelope_payload: dict[str, Any]
    envelope_replay: dict[str, Any]
    envelope_report: dict[str, Any]
    determinism_hashes: dict[str, str]


@dataclass
class _FakeEntryPoint:
    name: str
    value: str
    version: str = "1.0.0"
    # A-1 three-source version carrier (ADR-0151): the loader cross-validates
    # the name-encoded version against the supplying distribution metadata.
    dist: Any = field(default_factory=lambda: SimpleNamespace(version="1.0.0"))
    governanceId: str | None = None
    signature_status: str = "verified"
    signature_authority: str = "chorus-runtime"
    provenance_chain: list[str] | None = None

    def load(self) -> object:
        return object()


def _stable(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): _stable(v) for k, v in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [_stable(item) for item in value]
    return value


def _bundle_hash(value: Any) -> str:
    return canonical_hash(_stable(value))


def _envelope_payload(envelope: Any) -> dict[str, Any]:
    return {
        "enforcement_decisions": [dict(item) for item in list(envelope.enforcement_decisions)],
        "enforcement_diagnostics": [dict(item) for item in list(envelope.enforcement_diagnostics)],
        "enforcement_trace_hash": str(envelope.runtime_metadata.get("enforcement_trace_hash") or ""),
    }


def _ir_snapshot(envelope: Any) -> dict[str, Any]:
    config = envelope.scena_config
    return {
        "run_id": str(config.run_id),
        "assembly_id": str(config.assembly_id),
        "parameters_hash": str(config.parameters_hash),
        "owner": str(config.owner),
        "version": str(config.version),
        "posture": str(config.posture),
        "bound_providers": sorted(str(name) for name in envelope.bound_providers.keys()),
        "bound_personas": sorted(str(name) for name in envelope.bound_personas.keys()),
        "bound_pipes": sorted(str(name) for name in envelope.bound_pipes.keys()),
    }


def _run_full_pipeline_iteration() -> _PipelineBundle:
    coverage_snapshot = execute_coverage_trace()
    coverage_payload = trace_payload(coverage_snapshot)
    coverage_decisions = [dict(item) for item in coverage_payload["enforcement_decisions"]]
    coverage_replay = replay_result_for(coverage_decisions)
    validate_admission_replay_oracle(
        enforcement_decisions=coverage_payload["enforcement_decisions"],
        enforcement_diagnostics=coverage_payload["enforcement_diagnostics"],
    )
    coverage_report = generate_admission_conformance_report(
        coverage_payload,
        coverage_replay,
        coverage_payload["enforcement_decisions"],
    )

    dark_payloads: list[dict[str, Any]] = []
    dark_replays: list[dict[str, Any]] = []
    dark_reports: list[dict[str, Any]] = []
    for case in dark_cases():
        dark_snapshot = execute_traced_decision(
            call_site=case.call_site,
            category=case.category,
            entry_name=case.entry_name,
            metadata=case.metadata,
            extra_context=case.extra_context,
            trace_ref=f"trace:test:x97:{case.code}:{case.entry_name}",
        )
        dark_payload = trace_payload(dark_snapshot)
        dark_decisions = [dict(item) for item in dark_payload["enforcement_decisions"]]
        dark_replay = replay_result_for(dark_decisions)
        validate_admission_replay_oracle(
            enforcement_decisions=dark_payload["enforcement_decisions"],
            enforcement_diagnostics=dark_payload["enforcement_diagnostics"],
        )
        dark_report = generate_admission_conformance_report(
            dark_payload,
            dark_replay,
            dark_payload["enforcement_decisions"],
        )
        dark_payloads.append(dark_payload)
        dark_replays.append(dark_replay)
        dark_reports.append(dark_report)

    envelope = build_envelope(run_id="run-x97-stability")
    validate_replay_envelope(envelope)
    validate_runtime_determinism(envelope)
    envelope_payload = _envelope_payload(envelope)
    envelope_replay = replay_result_for([dict(item) for item in envelope_payload["enforcement_decisions"]])
    validate_admission_replay_oracle(
        enforcement_decisions=envelope_payload["enforcement_decisions"],
        enforcement_diagnostics=envelope_payload["enforcement_diagnostics"],
    )
    envelope_report = generate_admission_conformance_report(
        envelope,
        envelope_replay,
        envelope_payload["enforcement_decisions"],
    )

    determinism_hashes = {
        "coverage_payload_hash": _bundle_hash(coverage_payload),
        "coverage_replay_hash": _bundle_hash(coverage_replay),
        "coverage_report_hash": _bundle_hash(coverage_report),
        "dark_payloads_hash": _bundle_hash(dark_payloads),
        "dark_replays_hash": _bundle_hash(dark_replays),
        "dark_reports_hash": _bundle_hash(dark_reports),
        "envelope_payload_hash": _bundle_hash(envelope_payload),
        "envelope_replay_hash": _bundle_hash(envelope_replay),
        "envelope_report_hash": _bundle_hash(envelope_report),
    }

    return _PipelineBundle(
        coverage_payload=coverage_payload,
        coverage_replay=coverage_replay,
        coverage_report=coverage_report,
        dark_payloads=dark_payloads,
        dark_replays=dark_replays,
        dark_reports=dark_reports,
        envelope_payload=envelope_payload,
        envelope_replay=envelope_replay,
        envelope_report=envelope_report,
        determinism_hashes=determinism_hashes,
    )


@pytest.fixture(autouse=True)
def _isolated_session_log(monkeypatch: Any, tmp_path: Any) -> Any:
    return bind_temp_log(monkeypatch, tmp_path, filename="admission-x97-stability.log")


def test_x97_full_pipeline_stability_sweep() -> None:
    bundles = [_run_full_pipeline_iteration() for _ in range(_RUN_COUNT)]
    baseline = asdict(bundles[0])
    for bundle in bundles[1:]:
        assert asdict(bundle) == baseline


def test_x97_ir_stability_across_runs() -> None:
    run_snapshots: list[dict[str, Any]] = []
    for _ in range(_RUN_COUNT):
        envelope = build_envelope(run_id="run-x97-ir")
        before = _ir_snapshot(envelope)
        validate_replay_envelope(envelope)
        validate_runtime_determinism(envelope)
        after = _ir_snapshot(envelope)
        assert after == before
        run_snapshots.append(after)

    assert run_snapshots[1:] == [run_snapshots[0]] * (_RUN_COUNT - 1)


def test_x97_metadata_stability_across_runs() -> None:
    run_hashes: list[str] = []
    for _ in range(_RUN_COUNT):
        governed = governed_metadata()
        ungoverned = ungoverned_metadata()
        governed_before = deepcopy(governed)
        ungoverned_before = deepcopy(ungoverned)

        execute_traced_decision(
            call_site="hub",
            category="providers",
            entry_name="x97-governed",
            metadata=governed,
            trace_ref="trace:test:x97:metadata:governed",
        )
        execute_traced_decision(
            call_site="hub",
            category="providers",
            entry_name="x97-ungoverned",
            metadata=ungoverned,
            trace_ref="trace:test:x97:metadata:ungoverned",
        )

        assert governed == governed_before
        assert ungoverned == ungoverned_before
        run_hashes.append(_bundle_hash({"governed": governed, "ungoverned": ungoverned}))

    assert run_hashes[1:] == [run_hashes[0]] * (_RUN_COUNT - 1)


def test_x97_governed_vs_ungoverned_stability() -> None:
    governed_artifacts: list[dict[str, Any]] = []
    ungoverned_artifacts: list[dict[str, Any]] = []

    for _ in range(_RUN_COUNT):
        governed_snapshot = execute_traced_decision(
            call_site="hub",
            category="providers",
            entry_name="x97-governed-stable",
            metadata=governed_metadata(),
            trace_ref="trace:test:x97:gov:stable",
        )
        ungoverned_snapshot = execute_traced_decision(
            call_site="hub",
            category="providers",
            entry_name="x97-ungoverned-stable",
            metadata=ungoverned_metadata(),
            trace_ref="trace:test:x97:ungov:stable",
        )

        governed_payload = trace_payload(governed_snapshot)
        ungoverned_payload = trace_payload(ungoverned_snapshot)
        governed_report = conformance_report_from_snapshot(governed_snapshot)
        ungoverned_report = conformance_report_from_snapshot(ungoverned_snapshot)

        assert governed_payload["enforcement_decisions"][0]["allowed"] is True
        assert governed_payload["enforcement_decisions"][0]["reason"] == "governance_schema_version accepted"
        assert governed_report["enforcement_summary"]["total_decisions"] == 1

        assert ungoverned_payload["enforcement_decisions"][0]["allowed"] is True
        assert (
            ungoverned_payload["enforcement_decisions"][0]["reason"]
            == "governance_schema_version enforcement not required for ungoverned metadata"
        )
        assert ungoverned_report["enforcement_summary"]["total_decisions"] == 0
        assert ungoverned_report["enforcement_summary"]["allowed"] == 0
        assert ungoverned_report["enforcement_summary"]["rejected"] == 0

        governed_artifacts.append({"payload": governed_payload, "report": governed_report})
        ungoverned_artifacts.append({"payload": ungoverned_payload, "report": ungoverned_report})

    assert governed_artifacts[1:] == [governed_artifacts[0]] * (_RUN_COUNT - 1)
    assert ungoverned_artifacts[1:] == [ungoverned_artifacts[0]] * (_RUN_COUNT - 1)


def test_x97_persona_provider_stability(monkeypatch: Any) -> None:
    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "ok", "provider_metadata": {}},
    )
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.invoke_provider_backend",
        lambda adapter, request, context, strict_response=False: {
            "output": "persona-ok",
            "provider_metadata": {"provider": "allowed-provider", "model": "m"},
        },
    )
    monkeypatch.setattr("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub)

    allowed_results: list[dict[str, Any]] = []
    denied_results: list[dict[str, Any]] = []

    for _ in range(_RUN_COUNT):
        provider_context = build_execution_context(
            provider_name="allowed-provider",
            allowlist=["allowed-provider"],
        )
        provider_response = invoke_provider(
            provider_context,
            "allowed-provider",
            {"model": "m", "prompt": "hello"},
        )

        persona_context = build_execution_context(
            provider_name="allowed-provider",
            allowlist=["allowed-provider"],
        )
        executor = PersonaExecutor(registry_hub=StubRuntimeHubForPersona(object()))
        persona_response = executor._invoke_provider(
            "allowed-provider",
            "m",
            persona_request_payload(),
            persona_context,
        )

        denied_provider_context = build_execution_context(
            provider_name="blocked-provider",
            allowlist=["allowed-provider"],
        )
        with pytest.raises(ProviderInvocationRuntimeError, match=r"admission gate blocked provider"):
            invoke_provider(
                denied_provider_context,
                "blocked-provider",
                {"model": "m", "prompt": "hello"},
            )

        denied_persona_context = build_execution_context(
            provider_name="blocked-provider",
            allowlist=["allowed-provider"],
        )
        denied_executor = PersonaExecutor(registry_hub=StubRuntimeHubForPersona(object()))
        with pytest.raises(PersonaProviderError, match=r"admission gate blocked provider invocation"):
            denied_executor._invoke_provider(
                "blocked-provider",
                "m",
                persona_request_payload(),
                denied_persona_context,
            )

        allowed_results.append(
            {
                "provider_output": provider_response.output_text,
                "persona_output": persona_response.output_text,
                "provider_diag": provider_context.provider_info.get("admission_enforcement_diagnostics", []),
                "persona_diag": list(executor.compatibility_diagnostics),
            }
        )
        denied_results.append(
            {
                "provider_diag": denied_provider_context.provider_info.get("admission_enforcement_diagnostics", []),
                "persona_diag": list(denied_executor.compatibility_diagnostics),
            }
        )

    assert allowed_results[1:] == [allowed_results[0]] * (_RUN_COUNT - 1)
    assert denied_results[1:] == [denied_results[0]] * (_RUN_COUNT - 1)
    assert denied_results[0]["provider_diag"][0]["code"] == "X9.E002"
    assert denied_results[0]["persona_diag"][0]["code"] == "X9.E002"


def test_x97_loader_admission_envelope_stability() -> None:
    loader_runs: list[dict[str, Any]] = []
    admission_runs: list[dict[str, Any]] = []
    envelope_runs: list[dict[str, Any]] = []

    for _ in range(_RUN_COUNT):
        loader_result = run_loader_admission_security_gate_authoritative(
            "x97-dark-loader",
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
        loader_runs.append(loader_result.as_dict())

        admission_loader = RegistryExtensionLoader(group_prefix="chorus")
        entry_point = _FakeEntryPoint(
            name="x97-dark-provider@1.0.0",
            value="pkg.providers:Adapter",
            governanceId="gov-dark",
            provenance_chain=["plugin"],
        )
        admission_loader._load_entry_point(entry_point, "providers", "_providers")
        admission_runs.append(
            {
                "boundary_diagnostics": [dict(item) for item in admission_loader.boundary_diagnostics],
                "load_errors": [str(err) for err in admission_loader.load_errors],
            }
        )

        envelope_diags: list[dict[str, Any]] = []
        with pytest.raises(ScenaExecutionEnvelopeError, match=r"admission gate blocked scena execution"):
            _run_admission_for_envelope(
                run_id="x97-envelope-dark",
                binding_context=RuntimeBindingContext(hub=FakeRuntimeHub({}), attach_diagnostic=envelope_diags.append),
                metadata_extensions={
                    "governance_contract": {
                        "governanceId": "gov-envelope-dark",
                        "governance_schema_version": "chorais-governance:0.9.0",
                    }
                },
            )
        envelope_runs.append({"diagnostics": envelope_diags})

    assert loader_runs[1:] == [loader_runs[0]] * (_RUN_COUNT - 1)
    assert admission_runs[1:] == [admission_runs[0]] * (_RUN_COUNT - 1)
    assert envelope_runs[1:] == [envelope_runs[0]] * (_RUN_COUNT - 1)

    assert loader_runs[0]["accepted"] is False
    assert any(d["code"] == "X9.E004" for d in loader_runs[0]["diagnostics"])
    assert any(item.get("code") == "X9.E003" for item in admission_runs[0]["boundary_diagnostics"])
    assert envelope_runs[0]["diagnostics"][0]["code"] == "X9.E005"


def test_x97_conformance_report_stability() -> None:
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    replay_result = replay_result_for(decisions)

    reports = [
        generate_admission_conformance_report(payload, replay_result, decisions)
        for _ in range(_RUN_COUNT)
    ]
    assert reports[1:] == [reports[0]] * (_RUN_COUNT - 1)
    report_hashes = [_bundle_hash(item) for item in reports]
    assert report_hashes[1:] == [report_hashes[0]] * (_RUN_COUNT - 1)


def test_x97_session_log_stability_append_only_no_nondeterministic_fields(
    _isolated_session_log: Any,
) -> None:
    log_path = _isolated_session_log

    execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="x97-log-a",
        metadata=governed_metadata(),
        trace_ref="trace:test:x97:log:a",
    )
    first_content = log_path.read_text(encoding="utf-8")
    first_lines = [line for line in first_content.splitlines() if line.strip()]
    assert len(first_lines) == 1

    execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="x97-log-b",
        metadata={
            "governance_contract": {
                "governanceId": "gov-log-b",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
        trace_ref="trace:test:x97:log:b",
    )

    second_content = log_path.read_text(encoding="utf-8")
    assert second_content.startswith(first_content)

    lines = [line for line in second_content.splitlines() if line.strip()]
    assert len(lines) == 2
    assert lines[0] == first_lines[0]

    for line in lines:
        assert re.search(r"^\- \d{4}\-\d{2}\-\d{2}T\d{2}:\d{2}:\d{2}", line)
        assert "| enforcement_code=" in line
        assert "| decision=" in line
        assert "| reason=" in line
        assert "| diagnostic_code=" in line
        assert "| message=" in line
        assert "| call_site=" in line
        assert "| trace_envelope_ref=" in line
        assert "| replay_oracle_ref=" in line
        assert "| metadata_snapshot=" in line
        assert "0x" not in line

        metadata_json = line.split("| metadata_snapshot=", maxsplit=1)[1].strip()
        parsed = json.loads(metadata_json)
        assert isinstance(parsed, dict)
        assert "category" in parsed
        assert "entry_name" in parsed
        assert "metadata" in parsed
