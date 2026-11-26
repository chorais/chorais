"""Deterministic runtime registry fixture for X.4.9 full-pipeline tests."""

from __future__ import annotations

from dataclasses import replace
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.admission import _build_scena_metadata_extensions
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorBackendCapabilities,
    GovernorDecision,
    RateLimit,
    TokenBudget,
    TokenUsage,
)
from chorais.governor.registry import GovernorRegistry
from chorais.ingress.models import IngressBackendCapabilities, IngressRoute
from chorais.ingress.registry import IngressRegistry
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry
from chorais.memory.registry import MemoryRegistry
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.registry import ProviderRegistry
from chorais.safety.models import SafetyBackendCapabilities, SafetyResult, SafetySignal
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaRegistry

from tests.full_pipeline.fixtures.mocks import build_custom_stage_handlers


class DeterministicProviderBackend:
    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=f"provider:{request.signal.text}",
            raw_output={"provider": request.provider_name},
            latency_ms=1.0,
            metadata={"deterministic": True},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=False,
            supported_models=("mock-model",),
            supports_tools=False,
            supports_vision=False,
            metadata={"deterministic": True},
        )


class DeterministicMemoryBackend:
    def __init__(self) -> None:
        self._entries: list[MemoryEntry] = []

    def retrieve(self, query: str, _context: Any) -> list[ScoredEntry]:
        if not self._entries:
            return []
        out: list[ScoredEntry] = []
        for idx, entry in enumerate(self._entries):
            out.append(ScoredEntry(entry=entry, score=max(0.0, 1.0 - (idx * 0.01)), rank=idx))
        return sorted(out)

    def embed(self, text: str, _context: Any) -> EmbeddingVector:
        return EmbeddingVector((float(len(text)), 1.0, 0.0))

    def write(self, entry: MemoryEntry | MemoryWriteEntry, _context: Any) -> None:
        if isinstance(entry, MemoryWriteEntry):
            concrete = MemoryEntry(
                id=f"mem-{len(self._entries)}",
                text=entry.text,
                source=entry.source,
                timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
                metadata=dict(entry.metadata),
            )
            self._entries.append(concrete)
            return
        self._entries.append(entry)


class DeterministicSafetyBackend:
    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        return SafetyResult(
            signal=signal,
            violations=tuple(),
            is_safe=True,
            escalation_required=False,
            backend_name="mock-safety",
            pipeline_name="mock-safety-pipeline",
            metadata={"deterministic": True},
        )

    def capabilities(self) -> SafetyBackendCapabilities:
        return SafetyBackendCapabilities(
            supports_streaming=False,
            supports_batch=True,
            supported_severities=("low", "medium", "high", "critical"),
            metadata={"deterministic": True},
        )


class DeterministicGovernorBackend:
    def evaluate_token_budget(self, usage: TokenUsage, _budget: TokenBudget) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="ok",
            token_usage=usage,
            metadata={"deterministic": True, "check": "token"},
        )

    def evaluate_concurrency(
        self,
        current_concurrency: int,
        _limit: ConcurrencyLimit,
    ) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="ok",
            concurrency_count=current_concurrency,
            metadata={"deterministic": True, "check": "concurrency"},
        )

    def evaluate_rate_limit(self, current_count: int, _limit: RateLimit) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="ok",
            rate_limit_count=current_count,
            metadata={"deterministic": True, "check": "rate"},
        )

    def capabilities(self) -> GovernorBackendCapabilities:
        return GovernorBackendCapabilities(metadata={"deterministic": True})


class DeterministicIngressBackend:
    def route(self, _signal: Any) -> list[IngressRoute]:
        return [
            IngressRoute(
                target_persona="Persona@Test",
                target_cluster="Cluster@Test",
                target_provider="mock-provider",
                confidence=1.0,
                metadata={"deterministic": True},
            )
        ]

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence=True,
            metadata={"deterministic": True},
        )


def _normalize_registry_entry_timestamps(registry: Any) -> None:
    """Force canonical entry timestamps for deterministic fixture registries."""

    entries = getattr(registry, "_entries", None)
    if not isinstance(entries, dict):
        return

    fixed = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for key, entry in list(entries.items()):
        if not hasattr(entry, "created_at") or not hasattr(entry, "updated_at"):
            continue
        entries[key] = replace(entry, created_at=fixed, updated_at=fixed)


@dataclass(frozen=True)
class DeterministicRegistryFixture:
    hub: RuntimeRegistryHub
    providers: ProviderRegistry
    memory: MemoryRegistry
    safety: SafetyRegistry
    governors: GovernorRegistry
    ingress: IngressRegistry
    custom_stage_handlers: dict[str, Any]


def build_deterministic_registry_fixture() -> DeterministicRegistryFixture:
    """Build a deterministic runtime registry hub used across X.4.9 tests."""

    providers = ProviderRegistry()
    providers.register_backend("mock-provider", DeterministicProviderBackend(), identity_version="1.0")
    _normalize_registry_entry_timestamps(providers)

    memory = MemoryRegistry()
    memory.register("mock-memory", DeterministicMemoryBackend(), identity_version="1.0")
    _normalize_registry_entry_timestamps(memory)

    safety = SafetyRegistry()
    safety.register_backend("mock-safety", DeterministicSafetyBackend(), identity_version="1.0")
    _normalize_registry_entry_timestamps(safety)

    governors = GovernorRegistry()
    governors.register_backend("mock-governor", DeterministicGovernorBackend(), identity_version="1.0")

    ingress = IngressRegistry()
    ingress.register_backend("mock-ingress", DeterministicIngressBackend(), identity_version="1.0")

    scenas = ScenaRegistry()
    run_id = "MainScena"
    scena_config = ScenaConfig(
        run_id=run_id,
        version="1.0.0",
        assembly_id="Assembly@Test",
        parameters_hash="deterministic-fixture",
        created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        owner="full-pipeline-tests",
        posture="default",
    )
    scena_caps = ScenaCapabilityContract(
        required_providers=frozenset(),
        required_personas=frozenset(),
        required_pipes=frozenset(),
        required_posture="default",
    )
    scena_metadata = _build_scena_metadata_extensions(
        run_id=run_id,
        payload={
            "assembly_id": scena_config.assembly_id,
            "owner": scena_config.owner,
            "workspace_id": "workspace",
        },
        source_type="workspace",
        source_id="workspace:full-pipeline-tests",
        source_uri="workspace://tests/full_pipeline",
        trust_level="trusted",
        posture=scena_config.posture,
    )
    scenas.register(
        run_id,
        scena_config,
        capabilities=scena_caps,
        metadata_extensions=scena_metadata,
        boundary="full_pipeline_fixture_scena_registration",
        source="full_pipeline_fixture",
        namespace="workspace",
    )

    hub = RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        ingress=ingress,
        governors=governors,
        scenas=scenas,
    )

    custom_stage_handlers = build_custom_stage_handlers(calls=[])
    return DeterministicRegistryFixture(
        hub=hub,
        providers=providers,
        memory=memory,
        safety=safety,
        governors=governors,
        ingress=ingress,
        custom_stage_handlers=custom_stage_handlers,
    )
