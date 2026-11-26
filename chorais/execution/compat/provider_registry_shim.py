from __future__ import annotations

from typing import Any, TYPE_CHECKING

from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    attach_boundary_metadata,
    construct_registry_entry,
    validate_registry_entry,
)
from chorais.admission_security_gate import (
    build_shim_security_metadata,
    run_loader_admission_security_gate_authoritative,
    record_security_diagnostics,
)
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    project_governance_metadata,
    record_governance_diagnostics,
    validate_governance_metadata_authoritative,
)
from chorais.execution.shim_lifecycle_bridge import (
    ShimLifecycleContext,
    ShimLifecycleViolation,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    record_shim_diagnostics,
    validate_shim_metadata,
)
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    project_federation_metadata,
    record_federation_diagnostics,
    validate_federation_metadata,
)
from chorais.providers.adapter import ProviderAdapter, ProviderRequest, ProviderResponse

if TYPE_CHECKING:
    from chorais.cluster.registry import ClusterCapabilities
    from chorais.execution.hub import RuntimeRegistryHub
    from chorais.persona.registry import PersonaCapabilities
    from chorais.providers.registry import ProviderCapabilities


def _authoritative_precedence_metadata(
    *,
    layer: str,
    source_type: str,
    overlay_depth: int,
    override_flags: dict[str, bool] | None = None,
) -> dict[str, Any]:
    return {
        "layer": layer,
        "source_type": source_type,
        "overlay_depth": overlay_depth,
        "override_flags": dict(override_flags or {}),
        "precedence_policy": "authoritative",
    }


def _provider_capabilities_cls() -> type[Any]:
    from chorais.providers.registry import ProviderCapabilities

    return ProviderCapabilities


class LegacyProviderAdapterShim(ProviderAdapter):
    """Adapter-style wrapper around a legacy ProviderBackend instance."""

    def __init__(self, provider: str, backend: Any, capabilities: ProviderCapabilities | None = None) -> None:
        self.provider = provider
        self.backend = backend
        capabilities_cls = _provider_capabilities_cls()
        self._capabilities = capabilities or capabilities_cls()
        self.metadata = {
            "supports_streaming": self._capabilities.supports_streaming,
            "supports_tools": self._capabilities.supports_tools,
            "supports_vision": self._capabilities.supports_vision,
            "metadata": dict(self._capabilities.metadata),
        }

    def capabilities(self) -> ProviderCapabilities:
        return self._capabilities

    def invoke(self, request: ProviderRequest, context: Any) -> ProviderResponse:
        request_metadata = dict(request.metadata)
        request_memory = request_metadata.get("memory", [])
        request_input = request_metadata.get("input", request.prompt)
        response = self.backend.execute(
            request.model,
            {
                "input": request_input,
                "prompt": request.prompt,
                "memory": request_memory,
                "temperature": request.temperature,
                "max_tokens": request.max_tokens,
                "metadata": request_metadata,
            },
            context,
        )
        return _normalize_legacy_response(self.provider, request.model, response)


class LegacyProviderRegistryShim:
    """Read-only ProviderRegistry-compatible facade over the legacy execution registry."""

    def __init__(self, legacy_registry: Any) -> None:
        self._legacy_registry = legacy_registry
        self._adapter_cache: dict[str, LegacyProviderAdapterShim] = {}

    def get(self, name: str) -> ProviderAdapter:
        cached = self._adapter_cache.get(name)
        if cached is not None:
            return cached

        _shim_entry: dict[str, Any] = {
            "category": "provider",
            "entry_name": name,
            "source_type": "shim",
            "metadata_extensions": {
                "provenance_contract": {"source_type": "shim"},
                "governance_contract": {"extensions": {"source_type": "shim"}},
            },
        }
        _federation_context = FederationContext(
            category="provider",
            entry_name=name,
            source_id=f"legacy_provider_shim:{name}",
            source_type="shim",
            source_uri="execution.compat.provider_registry_shim.LegacyProviderRegistryShim.get",
            boundary="legacy_provider_registry",
        )
        attach_federation_metadata(_shim_entry, project_federation_metadata(_federation_context))
        _federation_diags = validate_federation_metadata(_shim_entry, _federation_context)
        _federation_target = {"federation_diagnostics": []}
        record_federation_diagnostics(_federation_target, _federation_diags)

        backend = self._legacy_registry.get_backend(name)
        adapter = LegacyProviderAdapterShim(
            provider=name,
            backend=backend,
            capabilities=self.get_capabilities(name),
        )
        self._adapter_cache[name] = adapter
        return adapter

    def get_capabilities(self, name: str) -> ProviderCapabilities:
        capabilities_cls = _provider_capabilities_cls()
        cached = self._adapter_cache.get(name)
        if cached is not None:
            return cached.capabilities()

        try:
            backend = self._legacy_registry.get_backend(name)
        except Exception:
            return capabilities_cls()

        metadata = getattr(backend, "provider_metadata", None)
        if not isinstance(metadata, dict):
            metadata = getattr(backend, "metadata", None)
        if not isinstance(metadata, dict):
            return capabilities_cls()

        return capabilities_cls(
            supports_streaming=bool(metadata.get("supports_streaming", False)),
            supports_tools=bool(metadata.get("supports_tools", False)),
            supports_vision=bool(metadata.get("supports_vision", False)),
            metadata=dict(metadata.get("metadata", {})) if isinstance(metadata.get("metadata"), dict) else {},
        )

    def list_providers(self) -> list[str]:
        backends = getattr(self._legacy_registry, "backends", None)
        if isinstance(backends, dict):
            return sorted(backends)
        return []

    def list(self) -> list[str]:
        return self.list_providers()

    def capabilities(self, name: str) -> ProviderCapabilities:
        return self.get_capabilities(name)


class LegacyPersonaRegistryShim:
    """Read-only PersonaRegistry-compatible facade over legacy persona payload lookups."""

    def __init__(self, legacy_registry: Any) -> None:
        self._legacy_registry = legacy_registry

    def get(self, name: str) -> dict[str, Any]:
        _shim_entry: dict[str, Any] = {
            "category": "persona",
            "entry_name": name,
            "source_type": "shim",
            "metadata_extensions": {
                "provenance_contract": {"source_type": "shim"},
                "governance_contract": {"extensions": {"source_type": "shim"}},
            },
        }
        _federation_context = FederationContext(
            category="persona",
            entry_name=name,
            source_id=f"legacy_persona_shim:{name}",
            source_type="shim",
            source_uri="execution.compat.provider_registry_shim.LegacyPersonaRegistryShim.get",
            boundary="legacy_persona_registry",
        )
        attach_federation_metadata(_shim_entry, project_federation_metadata(_federation_context))
        _federation_diags = validate_federation_metadata(_shim_entry, _federation_context)
        _federation_target = {"federation_diagnostics": []}
        record_federation_diagnostics(_federation_target, _federation_diags)
        persona, version = _split_ref(name)
        return dict(self._legacy_registry.get_persona_payload(persona, version))

    def list(self) -> list[str]:
        personas = getattr(self._legacy_registry, "personas", None)
        if isinstance(personas, dict):
            return sorted(personas)
        return []

    def capabilities(self, name: str) -> PersonaCapabilities:
        from chorais.persona.registry import PersonaCapabilities

        return PersonaCapabilities()


class LegacyClusterRegistryShim:
    """Read-only ClusterRegistry-compatible facade over legacy cluster payload lookups."""

    def __init__(self, legacy_registry: Any) -> None:
        self._legacy_registry = legacy_registry

    def get(self, name: str) -> dict[str, Any]:
        _shim_entry: dict[str, Any] = {
            "category": "cluster",
            "entry_name": name,
            "source_type": "shim",
            "metadata_extensions": {
                "provenance_contract": {"source_type": "shim"},
                "governance_contract": {"extensions": {"source_type": "shim"}},
            },
        }
        _federation_context = FederationContext(
            category="cluster",
            entry_name=name,
            source_id=f"legacy_cluster_shim:{name}",
            source_type="shim",
            source_uri="execution.compat.provider_registry_shim.LegacyClusterRegistryShim.get",
            boundary="legacy_cluster_registry",
        )
        attach_federation_metadata(_shim_entry, project_federation_metadata(_federation_context))
        _federation_diags = validate_federation_metadata(_shim_entry, _federation_context)
        _federation_target = {"federation_diagnostics": []}
        record_federation_diagnostics(_federation_target, _federation_diags)
        cluster, version = _split_ref(name)
        return dict(self._legacy_registry.get_cluster_payload(cluster, version))

    def list(self) -> list[str]:
        clusters = getattr(self._legacy_registry, "clusters", None)
        if isinstance(clusters, dict):
            return sorted(clusters)
        return []

    def capabilities(self, name: str) -> ClusterCapabilities:
        from chorais.cluster.registry import ClusterCapabilities

        return ClusterCapabilities()


def coerce_runtime_registry_hub(value: Any) -> RuntimeRegistryHub:
    """Normalize legacy or provider-only registries into a RuntimeRegistryHub."""
    from chorais.cluster.registry import ClusterRegistry
    from chorais.execution.hub import RuntimeRegistryHub
    from chorais.memory.registry import MemoryRegistry
    from chorais.persona.registry import PersonaRegistry
    from chorais.safety.registry import SafetyRegistry

    shim_context = BoundaryContext(
        boundary="runtime_hub_coercion",
        category="governor",
        namespace="workspace",
        entry_id="coerce_runtime_registry_hub",
        source="compat_shim",
        metadata={
            "shim_contract": {
                "shim_name": "coerce_runtime_registry_hub",
                "stage": "x8_authoritative_mode",
            },
            "precedence_contract": _authoritative_precedence_metadata(
                layer="runtime_registry_hub",
                source_type="compat_shim",
                overlay_depth=0,
                override_flags={"shim": True},
            ),
        },
    )
    shim_entry = attach_boundary_metadata(
        construct_registry_entry(
            {"name": "coerce_runtime_registry_hub", "version": "1.0.0"},
            shim_context,
        ),
        shim_context,
    )
    attach_shim_metadata(
        shim_entry,
        default_shim_metadata(
            shim_source="coerce_runtime_registry_hub",
            lifecycle_stage="deprecated",
            shim_reason="runtime_hub_coercion",
            shim_path="execution.compat.provider_registry_shim.coerce_runtime_registry_hub",
            deprecation_level="warning",
            override_flags={"coercion": True},
        ),
    )
    attach_shim_coupling_metadata(shim_entry)
    _shim_lifecycle_context = ShimLifecycleContext(
        category="governor",
        entry_name="coerce_runtime_registry_hub",
        boundary="runtime_hub_coercion",
        source_type="compat_shim",
        lifecycle_stage="deprecated",
        fallback_triggered=not isinstance(value, RuntimeRegistryHub),
    )
    _shim_lifecycle_diags = evaluate_shim_lifecycle_authoritative(shim_entry, _shim_lifecycle_context)
    _shim_metadata_diags = validate_shim_metadata(shim_entry, _shim_lifecycle_context)
    _shim_lifecycle_target = {"shim_diagnostics": []}
    record_shim_diagnostics(_shim_lifecycle_target, [*_shim_lifecycle_diags, *_shim_metadata_diags])
    _shim_federation_context = FederationContext(
        category="governor",
        entry_name="coerce_runtime_registry_hub",
        source_id="compat_shim:coerce_runtime_registry_hub",
        source_type="shim",
        source_uri="execution.compat.provider_registry_shim.coerce_runtime_registry_hub",
        boundary="runtime_hub_coercion",
    )
    attach_federation_metadata(shim_entry, project_federation_metadata(_shim_federation_context))
    _shim_federation_diags = validate_federation_metadata(shim_entry, _shim_federation_context)
    _shim_federation_target = {"federation_diagnostics": []}
    record_federation_diagnostics(_shim_federation_target, _shim_federation_diags)
    validate_registry_entry(shim_entry)

    # X.7.4: run security gate for shim-originated coercion
    _shim_security_metadata = build_shim_security_metadata(
        "coerce_runtime_registry_hub",
        shim_source_type="compat_shim",
        loader_layer="coerce_runtime_registry_hub",
    )
    _shim_gate_result = run_loader_admission_security_gate_authoritative(
        "coerce_runtime_registry_hub",
        "governor",
        payload={
            "source_type": "shim",
            "admission_mechanism": "shim_coercion",
            "loader_layer": "coerce_runtime_registry_hub",
        },
    )
    # Authoritative precedence check: block on conflict
    engine = PrecedenceArbitrationEngine()
    candidate_entries = [
        {
            "entry_name": "coerce_runtime_registry_hub",
            "layer": "runtime_registry_hub",
            "source_type": "compat_shim",
            "provenance_source": "compat_shim",
            "security_trust_level": "guest",
            "compatibility_status": "compatible",
        }
    ]
    signals: list[EvaluatorSignal] = []
    for entry in candidate_entries:
        signals.append(
            EvaluatorSignal(
                evaluator_name="precedence",
                diagnostics=(),
                provider_id=entry.get("entry_name"),
                persona_id="governor",
                node_id="runtime_hub_coercion",
                transformed_subject=entry,
            )
        )
    metadata = EvaluatorMetadata(
        provenance_metadata={"source_type": "compat_shim"},
        metadata_extensions={
            "precedence_contract": _authoritative_precedence_metadata(
                layer="runtime_registry_hub",
                source_type="compat_shim",
                overlay_depth=0,
                override_flags={"coercion": True},
            )
        },
    )
    context = EvaluatorContext(
        workspace_id="coerce_runtime_registry_hub",
        posture="authoritative",
        security_level="enforced",
    )
    result = engine.arbitrate(signals=signals, metadata=metadata, context=context)
    if result.terminal_state != PrecedenceResultState.DOMINANT:
        raise RuntimeError(
            "Precedence conflict for governor:coerce_runtime_registry_hub in runtime_hub_coercion: "
            f"{result.terminal_state}. Diagnostics: {result.diagnostic_details}"
        )

    _shim_governance = project_governance_metadata(
        {
            "governance": {
                "governance_override_semantics": ["legacy_compatibility_posture"],
            },
            "lifecycle": {
                "deprecation": {"stage": "active"},
            },
            "metadata": {"shim_name": "coerce_runtime_registry_hub"},
        },
        GovernanceBridgeContext(
            category="governor",
            entry_name="coerce_runtime_registry_hub",
            source_type="compat_shim",
            layer="runtime_registry_hub",
        ),
    )
    _shim_gov_diags = validate_governance_metadata_authoritative(_shim_governance, diagnostic_mode=True)
    _shim_gov_target = {"governance_diagnostics": []}
    record_governance_diagnostics(_shim_gov_target, _shim_gov_diags)

    if isinstance(value, RuntimeRegistryHub):
        return value

    if hasattr(value, "providers") and hasattr(value, "memory") and hasattr(value, "safety"):
        if hasattr(value, "personas") and hasattr(value, "clusters"):
            return value
        return RuntimeRegistryHub(
            providers=value.providers,
            memory=value.memory,
            safety=value.safety,
            personas=getattr(value, "personas", PersonaRegistry()),
            clusters=getattr(value, "clusters", ClusterRegistry()),
        )

    providers = LegacyProviderRegistryShim(value) if hasattr(value, "get_backend") else value
    personas = LegacyPersonaRegistryShim(value) if hasattr(value, "get_persona_payload") else PersonaRegistry()
    clusters = LegacyClusterRegistryShim(value) if hasattr(value, "get_cluster_payload") else ClusterRegistry()
    return RuntimeRegistryHub(
        providers=providers,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        personas=personas,
        clusters=clusters,
    )


def _split_ref(ref: str) -> tuple[str, str]:
    if "@" not in ref:
        raise KeyError(f"Invalid registry key '{ref}'; expected Name@Version")
    name, version = ref.split("@", 1)
    if not name or not version:
        raise KeyError(f"Invalid registry key '{ref}'; expected Name@Version")
    return name, version


def _normalize_legacy_response(provider: str, model: str, response: Any) -> ProviderResponse:
    if isinstance(response, ProviderResponse):
        return response

    if isinstance(response, dict):
        output = response.get("output")
        if not isinstance(output, str):
            text = response.get("text")
            if isinstance(text, str):
                output = text
        if not isinstance(output, str):
            output = str(response)

        provider_metadata = response.get("provider_metadata")
        if not isinstance(provider_metadata, dict):
            provider_metadata = {}

        return ProviderResponse(
            provider_name=provider,
            model_name=model,
            output_text=output,
            raw_output=dict(response),
            metadata={"provider": provider, "model": model, **provider_metadata},
        )

    return ProviderResponse(
        provider_name=provider,
        model_name=model,
        output_text=str(response),
        raw_output={"result": response},
        metadata={"provider": provider, "model": model},
    )