from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Protocol

from .runtime_classes import PersonaRuntimeContext, to_canonical_dict


@dataclass(frozen=True, slots=True)
class PolicySourceInfo:
    source: str
    value: Any
    version: str | None


@dataclass(frozen=True, slots=True)
class PolicyOverrideInfo:
    key: str
    overridden_value: Any
    overriding_value: Any
    source_chain: list[str] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class PolicyConflictInfo:
    key: str
    conflicting_values: dict[str, Any]
    resolution: str


@dataclass(frozen=True, slots=True)
class GovernanceIntrospectionReport:
    profile_id: str
    effective_policies: dict[str, Any]
    precedence_chains: dict[str, list[PolicySourceInfo]]
    overrides: list[PolicyOverrideInfo]
    conflicts: list[PolicyConflictInfo]
    diagnostics: dict[str, Any]


class GovernanceProfileIntrospectorProtocol(Protocol):
    def introspect(
        self,
        *,
        governance_profile_id: str,
        resolved_policies: dict[str, Any],
        context: PersonaRuntimeContext,
    ) -> GovernanceIntrospectionReport:
        ...


@dataclass(slots=True)
class DefaultGovernanceProfileIntrospector:
    registry_loader: Callable[[str], Mapping[str, Any] | None]
    global_defaults: Mapping[str, Any] = field(default_factory=dict)
    environment_policies: Mapping[str, Any] = field(default_factory=dict)
    persona_policy_loader: Callable[[str], Mapping[str, Any] | None] | None = None

    def introspect(
        self,
        *,
        governance_profile_id: str,
        resolved_policies: dict[str, Any],
        context: PersonaRuntimeContext,
    ) -> GovernanceIntrospectionReport:
        profile = self.registry_loader(governance_profile_id)
        profile_map = dict(profile) if isinstance(profile, Mapping) else {}

        layers = self._layers(context=context, profile=profile_map)
        effective = self._canonical(dict(resolved_policies))
        effective_flat = self._flatten(effective)

        precedence_chains: dict[str, list[PolicySourceInfo]] = {}
        overrides: list[PolicyOverrideInfo] = []
        conflicts: list[PolicyConflictInfo] = []

        for key in sorted(effective_flat.keys()):
            chain: list[PolicySourceInfo] = []
            per_source_value: dict[str, Any] = {}
            for source_name, layer in layers:
                layer_flat = self._flatten(layer)
                if key not in layer_flat:
                    continue
                source_value = self._canonical(layer_flat[key])
                version = self._layer_version(layer=layer, policy_path=key)
                chain.append(
                    PolicySourceInfo(
                        source=source_name,
                        value=source_value,
                        version=version,
                    )
                )
                per_source_value[source_name] = source_value

            if chain:
                precedence_chains[key] = chain

            for i in range(1, len(chain)):
                prev = chain[i - 1]
                current = chain[i]
                if self._canonical(prev.value) != self._canonical(current.value):
                    overrides.append(
                        PolicyOverrideInfo(
                            key=key,
                            overridden_value=self._canonical(prev.value),
                            overriding_value=self._canonical(current.value),
                            source_chain=[item.source for item in chain[: i + 1]],
                        )
                    )

            unique_values = {
                repr(self._canonical(item.value)): item for item in chain
            }
            if len(unique_values) > 1:
                conflicts.append(
                    PolicyConflictInfo(
                        key=key,
                        conflicting_values=self._canonical(per_source_value),
                        resolution=f"highest_precedence_wins:{chain[-1].source}",
                    )
                )

        diagnostics = self._canonical(
            {
                "layers_applied": [name for name, _ in layers],
                "effective_key_count": len(effective_flat),
                "precedence_chain_count": len(precedence_chains),
                "override_count": len(overrides),
                "conflict_count": len(conflicts),
                "deterministic": True,
            }
        )

        return GovernanceIntrospectionReport(
            profile_id=str(governance_profile_id),
            effective_policies=effective,
            precedence_chains=precedence_chains,
            overrides=sorted(overrides, key=lambda item: (item.key, item.source_chain)),
            conflicts=sorted(conflicts, key=lambda item: item.key),
            diagnostics=diagnostics,
        )

    def _layers(
        self,
        *,
        context: PersonaRuntimeContext,
        profile: Mapping[str, Any],
    ) -> list[tuple[str, dict[str, Any]]]:
        persona_layer: dict[str, Any] = {}
        if self.persona_policy_loader is not None:
            loaded = self.persona_policy_loader(context.persona_id)
            if isinstance(loaded, Mapping):
                persona_layer = self._canonical(dict(loaded))

        return [
            ("global", self._canonical(dict(self.global_defaults))),
            ("profile", self._canonical(dict(profile))),
            ("environment", self._canonical(dict(self.environment_policies))),
            ("persona", persona_layer),
            ("stage", self._canonical(dict(profile.get("stage_overrides") or {}))),
            ("tool", self._canonical(dict(profile.get("tool_overrides") or {}))),
            ("memory", self._canonical(dict(profile.get("memory_overrides") or {}))),
        ]

    def _layer_version(self, *, layer: Mapping[str, Any], policy_path: str) -> str | None:
        top_key = policy_path.split(".")[0]
        if top_key in layer and isinstance(layer.get(top_key), Mapping):
            nested = dict(layer.get(top_key) or {})
            if "version" in nested:
                return str(nested.get("version"))
        if "version" in layer:
            return str(layer.get("version"))
        return None

    def _flatten(self, value: Mapping[str, Any], prefix: str = "") -> dict[str, Any]:
        flattened: dict[str, Any] = {}
        for key in sorted(value.keys(), key=str):
            key_text = str(key)
            next_prefix = key_text if not prefix else f"{prefix}.{key_text}"
            item = value[key]
            if isinstance(item, Mapping):
                nested = self._flatten(dict(item), next_prefix)
                if not nested:
                    flattened[next_prefix] = {}
                else:
                    flattened.update(nested)
                continue
            flattened[next_prefix] = self._canonical(item)
        return flattened

    def _canonical(self, value: Any) -> Any:
        return to_canonical_dict({"value": value})["value"]


__all__ = [
    "DefaultGovernanceProfileIntrospector",
    "GovernanceIntrospectionReport",
    "GovernanceProfileIntrospectorProtocol",
    "PolicyConflictInfo",
    "PolicyOverrideInfo",
    "PolicySourceInfo",
]
