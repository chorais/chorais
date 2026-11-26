from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from types import SimpleNamespace
from typing import Any

from chorais.execution.admission_conformance_report import (
    generate_admission_conformance_report,
)
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
    replay_admission_decision,
    run_admission_gate_with_decision_log,
)
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaRegistry


@dataclass
class DarkCase:
    code: str
    call_site: str
    category: str
    entry_name: str
    metadata: dict[str, Any]
    extra_context: dict[str, Any] | None = None


class StubProvider:
    pass


class StubPipe:
    pass


class FakeCategoryRegistry:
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
                boundary="admission_suite_registry",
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
                boundary="admission_suite_registry",
                category=category_token,
                namespace=self._namespace,
                entry_id=name,
                source="tests",
                metadata=metadata,
            ),
        )
        entry.metadata_extensions.update(metadata)
        return entry


class FakeRuntimeHub:
    def __init__(self, registries: dict[str, Any]) -> None:
        self._registries = registries

    def get_entry(self, category: str, name: str) -> RegistryEntry:
        return self._registries[category].get_entry(name)

    def get_registry(self, category: str) -> Any:
        return self._registries[category]

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> None:
        _ = kwargs
        return None


class StubProviderRegistry:
    def __init__(self, names: list[str]) -> None:
        self._names = list(names)

    def get_capabilities(self, name: str) -> Any:
        return SimpleNamespace(supports_streaming=False, metadata={})

    def list_providers(self) -> list[str]:
        return sorted(self._names)


class StubRuntimeHubForPersona:
    def __init__(self, adapter: Any) -> None:
        self._adapter = adapter

    def get_provider(self, name: str) -> Any:
        _ = name
        return self._adapter


def bind_temp_log(monkeypatch: Any, tmp_path: Any, filename: str = "admission-suite-log.md") -> Any:
    tmp_log = tmp_path / filename
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)
    return tmp_log


def asset_meta() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-x96",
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


def scena_meta() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-x96-scena",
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


def build_hub(*, run_id: str = "run-x96-001") -> tuple[FakeRuntimeHub, str]:
    providers = FakeCategoryRegistry(category="providers")
    personas = FakeCategoryRegistry(category="personas")
    pipes = FakeCategoryRegistry(category="pipes")

    providers.register("openai", StubProvider(), metadata_extensions=asset_meta(), identity_version="1.0")
    personas.register("analyst@1.0", {"name": "analyst"}, metadata_extensions=asset_meta())
    pipes.register("sanitize", StubPipe(), metadata_extensions=asset_meta(), identity_version="1.0")

    scenas = ScenaRegistry()
    scena_config = ScenaConfig(
        run_id=run_id,
        assembly_id="asm.execution",
        parameters_hash="sha256:x96",
        created_at=datetime(2026, 5, 29, 16, 0, tzinfo=timezone.utc),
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
        metadata_extensions=scena_meta(),
    )

    return (
        FakeRuntimeHub(
            {
                "providers": providers,
                "personas": personas,
                "pipes": pipes,
                "scenas": scenas,
            }
        ),
        run_id,
    )


def build_envelope(*, run_id: str = "run-x96-001") -> Any:
    hub, _ = build_hub(run_id=run_id)
    return build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            timestamp=datetime(2026, 5, 29, 16, 30, tzinfo=timezone.utc),
        ),
    )


def governed_metadata() -> dict[str, Any]:
    return {
        "governance_contract": {
            "governanceId": "gov-ok",
            "governance_schema_version": "chorais-governance:1.0.0",
        }
    }


def ungoverned_metadata() -> dict[str, Any]:
    return {
        "adapter_type": "provider",
        "entry_point": "pkg.provider:Adapter",
    }


def dark_cases() -> list[DarkCase]:
    return [
        DarkCase(
            code="X9.E001",
            call_site="hub",
            category="providers",
            entry_name="entry-e001",
            metadata={"governance_contract": {"governanceId": "gov-missing-schema"}},
        ),
        DarkCase(
            code="X9.E002",
            call_site="provider",
            category="providers",
            entry_name="blocked-provider",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-auth",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["allowed-provider"],
                }
            },
            extra_context={"persona_id": "persona-1", "requested_provider": "blocked-provider"},
        ),
        DarkCase(
            code="X9.E003",
            call_site="admission",
            category="providers",
            entry_name="entry-e003",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-bad-discovery",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
        ),
        DarkCase(
            code="X9.E004",
            call_site="loader",
            category="providers",
            entry_name="entry-e004",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-bad-loader",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
        ),
        DarkCase(
            code="X9.E005",
            call_site="envelope",
            category="scenas",
            entry_name="entry-e005",
            metadata={
                "governance_contract": {
                    "governanceId": "gov-bad-envelope",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
        ),
    ]


def execute_traced_decision(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: dict[str, Any],
    extra_context: dict[str, Any] | None = None,
    trace_ref: str | None = None,
) -> dict[str, Any]:
    begin_admission_trace_collection(trace_envelope_ref=trace_ref or f"trace:test:{call_site}:{entry_name}")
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


def execute_coverage_trace() -> dict[str, Any]:
    begin_admission_trace_collection(trace_envelope_ref="trace:test:x96:coverage")
    try:
        run_admission_gate_with_decision_log(call_site="hub", category="providers", entry_name="hub-ok", metadata=governed_metadata())
        run_admission_gate_with_decision_log(call_site="envelope", category="scenas", entry_name="envelope-ok", metadata=governed_metadata())
        run_admission_gate_with_decision_log(call_site="admission", category="providers", entry_name="discovery-ok", metadata=governed_metadata())
        run_admission_gate_with_decision_log(call_site="loader", category="providers", entry_name="loader-ok", metadata=governed_metadata())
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
        return get_admission_trace_snapshot()
    finally:
        end_admission_trace_collection()


def trace_payload(snapshot: dict[str, Any]) -> dict[str, Any]:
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


def replay_result_for(decisions: list[dict[str, Any]]) -> dict[str, Any]:
    replayed = [replay_admission_decision(item) for item in decisions]
    return {
        "replayed_decisions": replayed,
        "replay_matches_trace": len(replayed) == len(decisions),
        "replay_matches_enforcement": len(replayed) == len(decisions),
    }


def conformance_report_from_snapshot(snapshot: dict[str, Any]) -> dict[str, Any]:
    payload = trace_payload(snapshot)
    decisions = [dict(item) for item in payload["enforcement_decisions"]]
    return generate_admission_conformance_report(payload, replay_result_for(decisions), decisions)


def no_drift_snapshot(value: Any) -> Any:
    return deepcopy(value)


def build_execution_context(*, provider_name: str, allowlist: list[str]) -> ExecutionContext:
    provider_context = ProviderContext(provider_registry={provider_name: object()})
    context = ExecutionContext(
        request_id="req-x96",
        timestamp=datetime.now(timezone.utc),
        persona_id="persona-1",
        cluster_id=None,
        assembly_id=None,
        provider_context=provider_context,
        metadata={
            "governanceMetadata": {
                "governanceId": "gov-x96",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": list(allowlist),
            }
        },
    )
    context.registry_hub = SimpleNamespace(providers=StubProviderRegistry([provider_name]))
    return context


def persona_request_payload() -> dict[str, Any]:
    return {
        "persona": {"name": "Analyst", "version": "1.0.0"},
        "input": "hello",
        "memory": [],
        "provider_config": {"temperature": 0.1, "max_tokens": 16},
        "context": {},
    }
