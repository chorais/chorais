from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.registry_entry_boundary_adapter import BoundaryContext, RegistryEntry, attach_boundary_metadata, construct_registry_entry
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    build_scena_execution_envelope,
    validate_replay_envelope,
    validate_runtime_determinism,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaRegistry
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
    run_admission_gate_with_decision_log,
    validate_admission_replay_oracle,
)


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
                boundary="admission_test_registry",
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
                boundary="admission_test_registry",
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
            "governanceId": "gov-x9",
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
            "governanceId": "gov-admission-scena",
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
    run_id = "run-x94-001"
    scena_config = ScenaConfig(
        run_id=run_id,
        assembly_id="asm.execution",
        parameters_hash="sha256:x94",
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


def _execute_traced_decision(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: dict[str, Any],
    extra_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    begin_admission_trace_collection(trace_envelope_ref=f"trace:test:{call_site}:{entry_name}")
    try:
        run_admission_gate_with_decision_log(
            call_site=call_site,
            category=category,
            entry_name=entry_name,
            metadata=metadata,
            extra_context=extra_context,
        )
        return get_admission_trace_snapshot()
    finally:
        end_admission_trace_collection()


def test_x94_golden_trace_replay_and_determinism() -> None:
    hub, run_id = _build_hub()
    ts = datetime(2026, 5, 29, 12, 30, tzinfo=timezone.utc)
    envelope = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts),
    )

    assert envelope.enforcement_decisions
    assert envelope.enforcement_diagnostics == ()
    assert envelope.runtime_metadata.get("enforcement_decisions")
    assert envelope.runtime_metadata.get("enforcement_diagnostics") == []

    validate_replay_envelope(envelope)
    validate_runtime_determinism(envelope)
    validate_admission_replay_oracle(
        enforcement_decisions=list(envelope.enforcement_decisions),
        enforcement_diagnostics=list(envelope.enforcement_diagnostics),
    )


@pytest.mark.parametrize(
    "expected_code,call_site,category,entry_name,metadata,extra_context",
    [
        (
            "X9.E001",
            "hub",
            "providers",
            "entry-e001",
            {"governance_contract": {"governanceId": "gov-missing-schema"}},
            None,
        ),
        (
            "X9.E002",
            "provider",
            "providers",
            "blocked-provider",
            {
                "governance_contract": {
                    "governanceId": "gov-auth",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["allowed-provider"],
                }
            },
            {"persona_id": "persona-1", "requested_provider": "blocked-provider"},
        ),
        (
            "X9.E003",
            "admission",
            "providers",
            "entry-e003",
            {
                "governance_contract": {
                    "governanceId": "gov-bad-discovery",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
            None,
        ),
        (
            "X9.E004",
            "loader",
            "providers",
            "entry-e004",
            {
                "governance_contract": {
                    "governanceId": "gov-bad-loader",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
            None,
        ),
        (
            "X9.E005",
            "envelope",
            "scenas",
            "entry-e005",
            {
                "governance_contract": {
                    "governanceId": "gov-bad-envelope",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
            None,
        ),
    ],
)
def test_x94_dark_trace_codes_replay_and_determinism(
    expected_code: str,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: dict[str, Any],
    extra_context: dict[str, Any] | None,
) -> None:
    trace = _execute_traced_decision(
        call_site=call_site,
        category=category,
        entry_name=entry_name,
        metadata=metadata,
        extra_context=extra_context,
    )

    decisions = list(trace["enforcement_decisions"])
    diagnostics = list(trace["enforcement_diagnostics"])
    assert len(decisions) == 1
    assert len(diagnostics) == 1

    decision = decisions[0]
    diagnostic = diagnostics[0]
    assert decision["enforcement_code"] == expected_code
    assert decision["allowed"] is False
    assert decision["diagnostic_code"] == expected_code
    assert decision["call_site"] == call_site
    assert isinstance(decision["safe_metadata_snapshot"], dict)
    assert diagnostic["code"] == expected_code
    assert diagnostic["call_site"] == call_site

    validate_admission_replay_oracle(
        enforcement_decisions=decisions,
        enforcement_diagnostics=diagnostics,
    )


def test_x94_ordering_preserved_across_multiple_hooks() -> None:
    begin_admission_trace_collection(trace_envelope_ref="trace:test:ordering")
    try:
        run_admission_gate_with_decision_log(
            call_site="hub",
            category="providers",
            entry_name="step-1",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-step-1",
                    "governance_schema_version": "chorais-governance:1.0.0",
                }
            },
        )
        run_admission_gate_with_decision_log(
            call_site="loader",
            category="providers",
            entry_name="step-2",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-step-2",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
        )
        run_admission_gate_with_decision_log(
            call_site="provider",
            category="providers",
            entry_name="step-3",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-step-3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["allowed-provider"],
                }
            },
            extra_context={"persona_id": "persona-1", "requested_provider": "blocked-provider"},
        )
        trace = get_admission_trace_snapshot()
    finally:
        end_admission_trace_collection()

    decisions = list(trace["enforcement_decisions"])
    assert [item["call_site"] for item in decisions] == ["hub", "loader", "provider"]
    validate_admission_replay_oracle(
        enforcement_decisions=decisions,
        enforcement_diagnostics=list(trace["enforcement_diagnostics"]),
    )


def test_x94_replay_mismatch_detected_deterministically() -> None:
    trace = _execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="mismatch-case",
        metadata={
            "governance_contract": {
                "governanceId": "gov-mismatch",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    decisions = deepcopy(list(trace["enforcement_decisions"]))
    decisions[0]["enforcement_code"] = "X9.E999"

    with pytest.raises(ValueError, match="decision mismatch"):
        validate_admission_replay_oracle(
            enforcement_decisions=decisions,
            enforcement_diagnostics=list(trace["enforcement_diagnostics"]),
        )


def test_x94_no_drift_for_ir_and_metadata() -> None:
    hub, run_id = _build_hub()
    ts = datetime(2026, 5, 29, 13, 0, tzinfo=timezone.utc)
    envelope = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts),
    )
    before_scena = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }

    metadata = {
        "governance_contract": {
            "governanceId": "gov-no-drift",
            "governance_schema_version": "chorais-governance:1.0.0",
        }
    }
    baseline_metadata = deepcopy(metadata)
    _ = _execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="no-drift",
        metadata=metadata,
    )

    validate_replay_envelope(envelope)
    validate_runtime_determinism(envelope)

    assert metadata == baseline_metadata
    after_scena = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }
    assert after_scena == before_scena
