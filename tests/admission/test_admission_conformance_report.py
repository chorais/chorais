from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.admission_conformance_report import (
    generate_admission_conformance_report,
)
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
    replay_admission_decision,
    run_admission_gate_with_decision_log,
    validate_admission_replay_oracle,
)
from chorais.runtime.replay_contract import canonical_hash
from chorais.registry_entry_boundary_adapter import BoundaryContext, RegistryEntry, attach_boundary_metadata, construct_registry_entry
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    build_scena_execution_envelope,
    validate_replay_envelope,
    validate_runtime_determinism,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaRegistry


class _StubProvider:
    pass


class _StubPipe:
    pass


class _FakeCategoryRegistry:
    def __init__(self, *, category: str, namespace: str = "workspace") -> None:
        self._category = category
        self._namespace = namespace
        self._adapters: dict[str, Any] = {}
        self._metadata: dict[str, dict[str, Any]] = {}
        self._versions: dict[str, str | None] = {}

    def register(
        self,
        name: str,
        adapter: Any,
        *,
        metadata_extensions: dict[str, Any],
        identity_version: str | None = None,
    ) -> None:
        self._adapters[name] = adapter
        self._metadata[name] = dict(metadata_extensions)
        self._versions[name] = identity_version

    def get_entry(self, name: str) -> RegistryEntry:
        adapter = self._adapters[name]
        metadata = dict(self._metadata.get(name, {}))
        category_token = {
            "providers": "provider",
            "personas": "persona",
            "pipes": "ingress",
        }.get(self._category, "workspace")
        entry = construct_registry_entry(
            {"name": name, "version": self._versions.get(name) or "1.0.0", "adapter": adapter},
            BoundaryContext(
                boundary="admission_conformance_registry",
                category=category_token,
                namespace=self._namespace,
                entry_id=name,
                source="tests",
                metadata=metadata,
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary="admission_conformance_registry",
                category=category_token,
                namespace=self._namespace,
                entry_id=name,
                source="tests",
                metadata=metadata,
            ),
        )
        entry.metadata_extensions.update(metadata)
        return entry


class _FakeRuntimeHub:
    def __init__(self, registries: dict[str, Any]) -> None:
        self._registries = registries

    def get_entry(self, category: str, name: str) -> RegistryEntry:
        return self._registries[category].get_entry(name)

    def get_registry(self, category: str) -> Any:
        return self._registries[category]

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> None:
        _ = kwargs
        return None


def _asset_meta() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-x95",
            "governance_schema_version": "chorais-governance:1.0.0",
            "workspace_id": "ws-1",
            "execution_allowed": True,
        },
        "security_contract": {
            "trust_level": "authorized",
            "trust_authority": "registry-hub",
            "trust_version": "1.0.0",
            "signature_status": "verified",
            "workspace_id": "ws-1",
        },
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "runtime",
            "source_uri": "runtime://tests",
            "provenance_chain": ["runtime"],
        },
        "precedence_contract": {"layer": "workspace_overlay", "conflict": False},
        "federation_contract": {"federation_boundary": "local"},
        "version_contract": {"schema_version": "1.0.0"},
    }


def _scena_meta() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-x95-scena",
            "governance_schema_version": "chorais-governance:1.0.0",
            "workspace_id": "ws-1",
            "posture": "default",
        },
        "security_contract": {"trust_level": "trusted", "workspace_id": "ws-1"},
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "runtime",
            "source_uri": "runtime://tests",
        },
        "federation_contract": {"federation_boundary": "local"},
        "precedence_contract": {"layer": "runtime_hub"},
        "scena_lifecycle_contract": {"state": "ACTIVE", "storage_tier": "HOT"},
    }


def _build_hub() -> tuple[_FakeRuntimeHub, str]:
    providers = _FakeCategoryRegistry(category="providers")
    personas = _FakeCategoryRegistry(category="personas")
    pipes = _FakeCategoryRegistry(category="pipes")

    providers.register("openai", _StubProvider(), metadata_extensions=_asset_meta(), identity_version="1.0")
    personas.register("analyst@1.0", {"name": "analyst"}, metadata_extensions=_asset_meta())
    pipes.register("sanitize", _StubPipe(), metadata_extensions=_asset_meta(), identity_version="1.0")

    scenas = ScenaRegistry()
    run_id = "run-x95-001"
    scena_config = ScenaConfig(
        run_id=run_id,
        assembly_id="asm.execution",
        parameters_hash="sha256:x95",
        created_at=datetime(2026, 5, 29, 12, 0, tzinfo=timezone.utc),
        owner="tester",
        version="1.0.0",
        posture="default",
    )
    scenas.register(
        run_id,
        scena_config,
        capabilities=ScenaCapabilityContract(
            required_providers=frozenset({"openai"}),
            required_personas=frozenset({"analyst@1.0"}),
            required_pipes=frozenset({"sanitize"}),
        ),
        metadata_extensions=_scena_meta(),
    )

    return _FakeRuntimeHub(
        {
            "providers": providers,
            "personas": personas,
            "pipes": pipes,
            "scenas": scenas,
        }
    ), run_id


def _valid_metadata() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-valid",
            "governance_schema_version": "chorais-governance:1.0.0",
        }
    }


def _dark_case(code: str) -> tuple[str, str, dict[str, Any], dict[str, Any] | None]:
    if code == "X9.E001":
        return "hub", "entry-e001", {"governance_contract": {"governanceId": "gov-missing-schema"}}, None
    if code == "X9.E002":
        return (
            "provider",
            "blocked-provider",
            {
                "governance_contract": {
                    "governanceId": "gov-auth",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["allowed-provider"],
                }
            },
            {"persona_id": "persona-1", "requested_provider": "blocked-provider"},
        )
    if code == "X9.E003":
        return (
            "admission",
            "entry-e003",
            {
                "governance_contract": {
                    "governanceId": "gov-bad-discovery",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
            None,
        )
    if code == "X9.E004":
        return (
            "loader",
            "entry-e004",
            {
                "governance_contract": {
                    "governanceId": "gov-bad-loader",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
            None,
        )
    return (
        "envelope",
        "entry-e005",
        {
            "governance_contract": {
                "governanceId": "gov-bad-envelope",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
        None,
    )


def _trace_payload_from_snapshot(snapshot: dict[str, Any]) -> dict[str, Any]:
    decisions = [dict(item) for item in list(snapshot.get("enforcement_decisions") or [])]
    diagnostics = [dict(item) for item in list(snapshot.get("enforcement_diagnostics") or [])]
    return {
        "enforcement_decisions": decisions,
        "enforcement_diagnostics": diagnostics,
        "enforcement_trace_hash": canonical_hash(
            {
                "enforcement_decisions": decisions,
                "enforcement_diagnostics": diagnostics,
            }
        ),
    }


def _execute_traced(
    *,
    call_site: str,
    entry_name: str,
    metadata: dict[str, Any],
    extra_context: dict[str, Any] | None = None,
    trace_envelope_ref: str | None = None,
) -> dict[str, Any]:
    begin_admission_trace_collection(trace_envelope_ref=trace_envelope_ref or f"trace:test:{call_site}:{entry_name}")
    try:
        run_admission_gate_with_decision_log(
            call_site=call_site,
            category="providers" if call_site != "envelope" else "scenas",
            entry_name=entry_name,
            metadata=metadata,
            extra_context=extra_context,
        )
        return get_admission_trace_snapshot()
    finally:
        end_admission_trace_collection()


def _replay_result_for(decisions: list[dict[str, Any]], trace: list[dict[str, Any]]) -> dict[str, Any]:
    replayed = [replay_admission_decision(item) for item in decisions]
    return {
        "replayed_decisions": replayed,
        "replay_matches_trace": len(replayed) == len(trace),
        "replay_matches_enforcement": len(replayed) == len(decisions),
    }


def test_x95_golden_report() -> None:
    hub, run_id = _build_hub()
    ts = datetime(2026, 5, 29, 14, 0, tzinfo=timezone.utc)
    envelope = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts),
    )

    validate_replay_envelope(envelope)
    validate_runtime_determinism(envelope)

    decisions = [dict(item) for item in envelope.enforcement_decisions]
    diagnostics = [dict(item) for item in envelope.enforcement_diagnostics]
    validate_admission_replay_oracle(enforcement_decisions=decisions, enforcement_diagnostics=diagnostics)

    replay_result = _replay_result_for(decisions, decisions)
    report = generate_admission_conformance_report(
        envelope,
        replay_result,
        decisions,
    )

    assert report["schema_version"] == "x9.enforcement.conformance.1"
    assert report["governance_schema_version"] == "chorais-governance:1.0.0"
    assert report["enforcement_summary"]["total_decisions"] >= 1
    assert report["enforcement_summary"]["allowed"] >= 1
    assert report["enforcement_summary"]["rejected"] == 0
    assert report["enforcement_summary"]["by_code"]["X9.E001"] >= 1
    assert report["diagnostics_summary"]["total_diagnostics"] == 0
    assert report["trace_alignment"]["decision_count_matches"] is True
    assert report["trace_alignment"]["diagnostic_count_matches"] is True
    assert report["trace_alignment"]["ordering_matches"] is True
    assert report["replay_alignment"]["replay_matches_trace"] is True
    assert report["replay_alignment"]["replay_matches_enforcement"] is True
    assert report["determinism"]["hash_matches"] is True
    assert report["determinism"]["deterministic"] is True


@pytest.mark.parametrize("expected_code", ["X9.E001", "X9.E002", "X9.E003", "X9.E004", "X9.E005"])
def test_x95_dark_report_counts(expected_code: str) -> None:
    call_site, entry_name, metadata, extra_context = _dark_case(expected_code)
    snapshot = _execute_traced(
        call_site=call_site,
        entry_name=entry_name,
        metadata=metadata,
        extra_context=extra_context,
    )
    payload = _trace_payload_from_snapshot(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    diagnostics = [dict(item) for item in payload["enforcement_diagnostics"]]
    validate_admission_replay_oracle(enforcement_decisions=decisions, enforcement_diagnostics=diagnostics)

    report = generate_admission_conformance_report(
        payload,
        _replay_result_for(decisions, decisions),
        decisions,
    )

    assert report["enforcement_summary"]["total_decisions"] == 1
    assert report["enforcement_summary"]["allowed"] == 0
    assert report["enforcement_summary"]["rejected"] == 1
    assert report["enforcement_summary"]["by_code"][expected_code] == 1
    assert report["diagnostics_summary"]["total_diagnostics"] == 1
    assert report["diagnostics_summary"]["by_code"][expected_code] == 1
    assert report["trace_alignment"]["ordering_matches"] is True
    assert report["replay_alignment"]["replay_matches_trace"] is True
    assert report["replay_alignment"]["replay_matches_enforcement"] is True
    assert report["determinism"]["hash_matches"] is True


def test_x95_pipeline_coverage_full() -> None:
    begin_admission_trace_collection(trace_envelope_ref="trace:test:x95:coverage")
    try:
        run_admission_gate_with_decision_log(
            call_site="hub",
            category="providers",
            entry_name="hub-ok",
            metadata=_valid_metadata(),
        )
        run_admission_gate_with_decision_log(
            call_site="envelope",
            category="scenas",
            entry_name="envelope-ok",
            metadata=_valid_metadata(),
        )
        run_admission_gate_with_decision_log(
            call_site="admission",
            category="providers",
            entry_name="discovery-ok",
            metadata=_valid_metadata(),
        )
        run_admission_gate_with_decision_log(
            call_site="loader",
            category="providers",
            entry_name="loader-ok",
            metadata=_valid_metadata(),
        )
        run_admission_gate_with_decision_log(
            call_site="provider",
            category="providers",
            entry_name="provider-ok",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-provider",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["provider-ok"],
                }
            },
            extra_context={"persona_id": "persona-1", "requested_provider": "provider-ok"},
        )
        snapshot = get_admission_trace_snapshot()
    finally:
        end_admission_trace_collection()

    payload = _trace_payload_from_snapshot(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]

    report = generate_admission_conformance_report(
        payload,
        _replay_result_for(decisions, decisions),
        decisions,
    )

    coverage = report["pipeline_coverage"]
    assert coverage["hub"] is True
    assert coverage["envelope"] is True
    assert coverage["admission"] is True
    assert coverage["loader"] is True
    assert coverage["persona_provider"] is True


def test_x95_report_deterministic_for_same_input() -> None:
    snapshot = _execute_traced(
        call_site="loader",
        entry_name="deterministic-dark",
        metadata={
            "governance_contract": {
                "governanceId": "gov-det",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    payload = _trace_payload_from_snapshot(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    replay_result = _replay_result_for(decisions, decisions)

    report_a = generate_admission_conformance_report(payload, replay_result, decisions)
    report_b = generate_admission_conformance_report(payload, replay_result, decisions)

    assert report_a == report_b


def test_x95_no_drift_for_ir_and_metadata() -> None:
    hub, run_id = _build_hub()
    ts = datetime(2026, 5, 29, 15, 0, tzinfo=timezone.utc)
    envelope = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts),
    )

    metadata = _valid_metadata()
    metadata_before = deepcopy(metadata)
    scena_before = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }

    decisions_before = [dict(item) for item in envelope.enforcement_decisions]
    diagnostics_before = [dict(item) for item in envelope.enforcement_diagnostics]

    snapshot = _execute_traced(
        call_site="hub",
        entry_name="no-drift",
        metadata=metadata,
        trace_envelope_ref="trace:test:x95:no-drift",
    )
    payload = _trace_payload_from_snapshot(snapshot)

    _ = generate_admission_conformance_report(
        payload,
        _replay_result_for(payload["enforcement_decisions"], payload["enforcement_decisions"]),
        payload["enforcement_decisions"],
    )

    scena_after = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }

    assert metadata == metadata_before
    assert scena_after == scena_before
    assert [dict(item) for item in envelope.enforcement_decisions] == decisions_before
    assert [dict(item) for item in envelope.enforcement_diagnostics] == diagnostics_before
