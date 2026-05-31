from __future__ import annotations

from dataclasses import dataclass, replace
from functools import total_ordering
from typing import Any, Callable, Mapping, Protocol

from .governance_provider_pipe_contract import (
    ALLOWED_GOVERNANCE_NAMESPACES,
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
    PIPE_PERSONA_COMPATIBILITY_MATRIX,
    PIPE_PROVIDER_COMPATIBILITY_MATRIX,
    PROVIDER_PERSONA_COMPATIBILITY_MATRIX,
    PROVIDER_PIPE_COMPATIBILITY_MATRIX,
    assert_governance_schema_compatible,
    parse_governance_schema_version,
)
from .runtime_classes import CanonicalError, PersonaRuntimeContext, to_canonical_dict


_REQUIRED_POLICY_FAMILIES: tuple[str, ...] = (
    "tool_policies",
    "memory_policies",
    "trace_policies",
    "routing_policies",
    "termination_policies",
    "sensitive_data_rules",
    "max_stages_executed",
    "max_tool_calls",
    "memory_scope_permissions",
)


def validate_runtime_governance_admissibility(
    *,
    governance_profile_id: str,
    governance_metadata: Mapping[str, Any],
    namespace_hint: str | None = None,
    provider_name: str | None = None,
    pipe_name: str | None = None,
    persona_id: str | None = None,
    cluster_id: str | None = None,
) -> None:
    profile_id = str(governance_profile_id).strip()
    if not profile_id:
        raise ValueError("governance_profile_id must be non-empty")
    if not isinstance(governance_metadata, Mapping):
        raise ValueError("governance_metadata must be a mapping")

    governance_id = str(governance_metadata.get("governanceId") or "").strip()
    governance_schema_version = str(
        governance_metadata.get("governance_schema_version") or ""
    ).strip()
    namespace = str(governance_metadata.get("namespace") or "").strip()
    policy_set = str(governance_metadata.get("policySet") or "").strip()

    if governance_id != profile_id:
        raise ValueError(
            f"governanceId/profile mismatch: expected '{profile_id}', got '{governance_id or '<missing>'}'"
        )
    parse_governance_schema_version(governance_schema_version)
    assert_governance_schema_compatible(
        runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
        artifact_version=governance_schema_version,
    )
    if namespace not in ALLOWED_GOVERNANCE_NAMESPACES:
        raise ValueError(
            f"invalid governance namespace '{namespace or '<missing>'}': "
            f"expected one of {sorted(ALLOWED_GOVERNANCE_NAMESPACES)}"
        )
    if namespace_hint is not None and namespace != str(namespace_hint).strip():
        raise ValueError(
            f"governance namespace '{namespace}' does not match registry namespace '{namespace_hint}'"
        )
    if not policy_set:
        raise ValueError("governance policySet must be non-empty")

    normalized_persona = str(persona_id).strip().lower() if persona_id else None

    if provider_name:
        provider = str(provider_name).strip().lower()
        if pipe_name:
            pipe = str(pipe_name).strip().lower()
            allowed_pipes = PROVIDER_PIPE_COMPATIBILITY_MATRIX.get(provider, ())
            if pipe not in allowed_pipes:
                raise ValueError(
                    f"provider '{provider}' is not compatible with pipe '{pipe}'"
                )
            allowed_providers = PIPE_PROVIDER_COMPATIBILITY_MATRIX.get(pipe, ())
            if provider not in allowed_providers:
                raise ValueError(
                    f"pipe '{pipe}' is not compatible with provider '{provider}'"
                )
        if normalized_persona:
            allowed_personas = PROVIDER_PERSONA_COMPATIBILITY_MATRIX.get(provider, ())
            if normalized_persona not in allowed_personas:
                raise ValueError(
                    f"provider '{provider}' is not compatible with persona '{normalized_persona}'"
                )

    if pipe_name:
        pipe = str(pipe_name).strip().lower()
        if normalized_persona:
            allowed_personas = PIPE_PERSONA_COMPATIBILITY_MATRIX.get(pipe, ())
            if normalized_persona not in allowed_personas:
                raise ValueError(
                    f"pipe '{pipe}' is not compatible with persona '{normalized_persona}'"
                )



@dataclass(frozen=True, slots=True)
class GovernanceResolutionResult:
    success: bool
    merged_policies: dict[str, Any] | None
    canonical_errors: list[CanonicalError]
    diagnostics: dict[str, Any]


class GovernanceProfileResolverProtocol(Protocol):
    def resolve(
        self,
        governance_profile_id: str,
        *,
        context: PersonaRuntimeContext,
    ) -> GovernanceResolutionResult:
        ...


@total_ordering
class _SemVer:
    def __init__(self, raw: str) -> None:
        parts = [p for p in str(raw).strip().split(".") if p != ""]
        ints: list[int] = []
        for part in parts:
            if part.isdigit():
                ints.append(int(part))
            else:
                prefix = ""
                for ch in part:
                    if ch.isdigit():
                        prefix += ch
                    else:
                        break
                ints.append(int(prefix) if prefix else 0)
        while len(ints) < 3:
            ints.append(0)
        self.parts = tuple(ints[:3])

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, _SemVer):
            return False
        return self.parts == other.parts

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, _SemVer):
            return False
        return self.parts < other.parts


@dataclass(slots=True)
class DefaultGovernanceProfileResolver:
    registry_loader: Callable[[str], Mapping[str, Any] | None]
    runtime_version: str = "1.0.0"
    global_defaults: Mapping[str, Any] = None
    environment_policies: Mapping[str, Any] = None
    persona_policy_loader: Callable[[str], Mapping[str, Any] | None] | None = None

    def __post_init__(self) -> None:
        if self.global_defaults is None:
            self.global_defaults = {}
        if self.environment_policies is None:
            self.environment_policies = {}

    def resolve(
        self,
        governance_profile_id: str,
        *,
        context: PersonaRuntimeContext,
    ) -> GovernanceResolutionResult:
        if not isinstance(governance_profile_id, str) or not governance_profile_id.strip():
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=[
                    self._error(
                        code="runtime.governance.invalid_profile_id",
                        message="governance_profile_id must be a non-empty string",
                        metadata={"governance_profile_id": governance_profile_id},
                    )
                ],
                diagnostics={"governance_profile_id": governance_profile_id},
            )
        profile = self.registry_loader(governance_profile_id)
        if profile is None:
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=[
                    self._error(
                        code="runtime.governance.unknown_profile",
                        message=f"unknown governance profile {governance_profile_id!r}",
                        metadata={"governance_profile_id": governance_profile_id},
                    )
                ],
                diagnostics={"governance_profile_id": governance_profile_id},
            )
        if not isinstance(profile, Mapping):
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=[
                    self._error(
                        code="runtime.governance.invalid_profile_payload",
                        message="governance profile payload must be a mapping",
                        metadata={
                            "governance_profile_id": governance_profile_id,
                            "actual_type": type(profile).__name__,
                        },
                    )
                ],
                diagnostics={"governance_profile_id": governance_profile_id},
            )

        profile_payload = dict(profile)
        declared_profile_id = profile_payload.get("governance_profile_id")
        if declared_profile_id is not None and str(declared_profile_id).strip() != governance_profile_id:
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=[
                    self._error(
                        code="runtime.governance.profile_id_mismatch",
                        message="governance profile payload id does not match requested id",
                        metadata={
                            "requested": governance_profile_id,
                            "declared": str(declared_profile_id),
                        },
                    )
                ],
                diagnostics={"governance_profile_id": governance_profile_id},
            )

        layers = self._layers(context=context, profile=profile_payload)

        compatibility_errors = self._validate_policy_versions(layers)
        if compatibility_errors:
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=compatibility_errors,
                diagnostics={
                    "governance_profile_id": governance_profile_id,
                    "runtime_version": self.runtime_version,
                    "compatibility_failed": True,
                },
            )

        merged: dict[str, Any] = {}
        errors: list[CanonicalError] = []
        for layer_name, layer in layers:
            merged, layer_errors = self._merge_policy_dicts(
                base=merged,
                override=layer,
                path=layer_name,
            )
            errors.extend(layer_errors)

        if errors:
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=errors,
                diagnostics={
                    "governance_profile_id": governance_profile_id,
                    "merge_failed": True,
                },
            )

        merged = self._apply_post_merge_rules(merged)

        missing = [name for name in _REQUIRED_POLICY_FAMILIES if name not in merged]
        if missing:
            return GovernanceResolutionResult(
                success=False,
                merged_policies=None,
                canonical_errors=[
                    self._error(
                        code="runtime.governance.missing_policy_family",
                        message="required policy families missing after merge",
                        metadata={"missing": missing},
                    )
                ],
                diagnostics={
                    "governance_profile_id": governance_profile_id,
                    "missing_policy_families": missing,
                },
            )

        canonical_merged = to_canonical_dict({"value": merged})["value"]
        return GovernanceResolutionResult(
            success=True,
            merged_policies=canonical_merged,
            canonical_errors=[],
            diagnostics={
                "governance_profile_id": governance_profile_id,
                "runtime_version": self.runtime_version,
                "layers_applied": [name for name, _ in layers],
                "deterministic": True,
            },
        )

    def apply_to_context(
        self,
        context: PersonaRuntimeContext,
        result: GovernanceResolutionResult,
    ) -> PersonaRuntimeContext:
        if not result.success or result.merged_policies is None:
            raise ValueError("cannot apply unsuccessful governance resolution result")

        merged_policies = dict(result.merged_policies)
        return replace(context, governanceMetadata=merged_policies)

    def _layers(
        self,
        *,
        context: PersonaRuntimeContext,
        profile: Mapping[str, Any],
    ) -> list[tuple[str, Mapping[str, Any]]]:
        persona_layer: Mapping[str, Any] = {}
        if self.persona_policy_loader is not None:
            loaded = self.persona_policy_loader(context.persona_id)
            if isinstance(loaded, Mapping):
                persona_layer = loaded

        # Merge order is lowest to highest precedence.
        # profile-level is intentionally lower than environment/persona.
        return [
            ("global", dict(self.global_defaults)),
            ("profile", dict(profile)),
            ("environment", dict(self.environment_policies)),
            ("persona", dict(persona_layer)),
            ("stage", self._as_mapping(profile.get("stage_overrides"))),
            ("tool", self._as_mapping(profile.get("tool_overrides"))),
            ("memory", self._as_mapping(profile.get("memory_overrides"))),
        ]

    def _validate_policy_versions(
        self,
        layers: list[tuple[str, Mapping[str, Any]]],
    ) -> list[CanonicalError]:
        errors: list[CanonicalError] = []
        runtime = _SemVer(self.runtime_version)
        seen: list[tuple[str, dict[str, Any]]] = []
        for layer_name, layer in layers:
            for family, value in layer.items():
                if isinstance(value, Mapping):
                    min_v = value.get("min_runtime_version")
                    max_v = value.get("max_runtime_version")
                    version = value.get("version")
                    if min_v is None and max_v is None and version is None:
                        continue
                    seen.append(
                        (
                            f"{layer_name}.{family}",
                            {
                                "version": str(version) if version is not None else None,
                                "min_runtime_version": str(min_v) if min_v is not None else None,
                                "max_runtime_version": str(max_v) if max_v is not None else None,
                            },
                        )
                    )
                    if min_v is not None and runtime < _SemVer(str(min_v)):
                        errors.append(
                            self._error(
                                code="runtime.governance.incompatible_policy_version",
                                message=(
                                    f"runtime_version {self.runtime_version!r} is below "
                                    f"minimum {min_v!r} for {layer_name}.{family}"
                                ),
                                metadata={
                                    "layer": layer_name,
                                    "family": family,
                                    "runtime_version": self.runtime_version,
                                    "min_runtime_version": str(min_v),
                                },
                            )
                        )
                    if max_v is not None and runtime > _SemVer(str(max_v)):
                        errors.append(
                            self._error(
                                code="runtime.governance.incompatible_policy_version",
                                message=(
                                    f"runtime_version {self.runtime_version!r} is above "
                                    f"maximum {max_v!r} for {layer_name}.{family}"
                                ),
                                metadata={
                                    "layer": layer_name,
                                    "family": family,
                                    "runtime_version": self.runtime_version,
                                    "max_runtime_version": str(max_v),
                                },
                            )
                        )
        return errors

    def _merge_policy_dicts(
        self,
        *,
        base: Mapping[str, Any],
        override: Mapping[str, Any],
        path: str,
    ) -> tuple[dict[str, Any], list[CanonicalError]]:
        merged = dict(base)
        errors: list[CanonicalError] = []

        for key in sorted(override.keys(), key=str):
            next_path = f"{path}.{key}"
            inc = override[key]
            if key not in merged:
                merged[key] = self._normalize_value(inc)
                continue

            cur = merged[key]

            if isinstance(cur, Mapping) and isinstance(inc, Mapping):
                nested, nested_errors = self._merge_policy_dicts(
                    base=dict(cur),
                    override=dict(inc),
                    path=next_path,
                )
                merged[key] = nested
                errors.extend(nested_errors)
                continue

            if isinstance(cur, bool) and isinstance(inc, bool):
                merged[key] = inc
                continue

            if self._is_number(cur) and self._is_number(inc):
                # Restrictive-by-default for limits.
                merged[key] = min(float(cur), float(inc))
                if isinstance(cur, int) and isinstance(inc, int):
                    merged[key] = int(merged[key])
                continue

            if isinstance(cur, list) and isinstance(inc, list):
                merged[key] = self._merge_lists(cur, inc)
                continue

            if type(cur) is type(inc):
                merged[key] = self._normalize_value(inc)
                continue

            errors.append(
                self._error(
                    code="runtime.governance.policy_conflict",
                    message=(
                        f"policy type conflict at {next_path}: "
                        f"{type(cur).__name__} vs {type(inc).__name__}"
                    ),
                    metadata={
                        "path": next_path,
                        "existing_type": type(cur).__name__,
                        "incoming_type": type(inc).__name__,
                    },
                )
            )

        return merged, errors

    def _apply_post_merge_rules(self, merged: Mapping[str, Any]) -> dict[str, Any]:
        out = dict(merged)

        # Redaction/sensitive rules are unioned.
        for key in sorted(out.keys(), key=str):
            if "redaction" in key or key == "sensitive_data_rules":
                value = out.get(key)
                if isinstance(value, list):
                    out[key] = self._merge_lists([], value)
                elif isinstance(value, Mapping):
                    normalized_map: dict[str, Any] = {}
                    for sub_key in sorted(value.keys(), key=str):
                        sub_value = value[sub_key]
                        if isinstance(sub_value, list):
                            normalized_map[str(sub_key)] = self._merge_lists([], sub_value)
                        else:
                            normalized_map[str(sub_key)] = self._normalize_value(sub_value)
                    out[key] = normalized_map

        # denylist takes precedence over allowlist.
        allow_deny_pairs = (
            ("tool_allowlist", "tool_denylist"),
            ("provider_allowlist", "provider_denylist"),
            ("memory_scope_permissions", "memory_scope_denylist"),
        )
        for allow_key, deny_key in allow_deny_pairs:
            allow = out.get(allow_key)
            deny = out.get(deny_key)
            if isinstance(allow, list) and isinstance(deny, list):
                deny_set = {str(v) for v in deny}
                out[allow_key] = [v for v in allow if str(v) not in deny_set]
                out[deny_key] = self._merge_lists([], deny)

        return to_canonical_dict({"value": out})["value"]

    def _normalize_value(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            normalized: dict[str, Any] = {}
            for key in sorted(value.keys(), key=str):
                normalized[str(key)] = self._normalize_value(value[key])
            return normalized
        if isinstance(value, list):
            return self._merge_lists([], value)
        return value

    def _merge_lists(self, left: list[Any], right: list[Any]) -> list[Any]:
        pool = list(left) + list(right)
        # canonical JSON-serializable deterministic list ordering.
        unique: dict[str, Any] = {}
        for item in pool:
            key = repr(to_canonical_dict({"value": item})["value"])
            unique[key] = item
        return [unique[k] for k in sorted(unique.keys())]

    def _error(self, *, code: str, message: str, metadata: Mapping[str, Any]) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "message": message,
            "origin": "governance_resolver",
            "metadata": to_canonical_dict({"value": dict(metadata)})["value"],
        }

    def _is_number(self, value: Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def _as_mapping(self, value: Any) -> dict[str, Any]:
        if isinstance(value, Mapping):
            return dict(value)
        return {}


def resolve_governance_profile(
    context: PersonaRuntimeContext,
    registry_entry: Mapping[str, Any],
) -> tuple[str, dict[str, Any], dict[str, Any]]:
    """Resolve the canonical governance-profile contract from a registry entry.

    G-S1 shadow-API remediation canonical replacement for legacy shadow
    governance profile resolution helpers.

    Contract fields:
    - governance_profile_id: str
    - governanceMetadata: Mapping[str, Any]
    - governance_profile_capabilities: Mapping[str, Any] (optional, defaults to empty map)
    """

    profile_id = registry_entry.get("governance_profile_id")
    if not isinstance(profile_id, str) or not profile_id.strip():
        raise ValueError("registry_entry.governance_profile_id must be a non-empty string")
    normalized_profile_id = profile_id.strip()

    if normalized_profile_id != context.governance_profile_id:
        raise ValueError(
            "governance_profile_id mismatch between runtime context and registry entry"
        )

    metadata = registry_entry.get("governanceMetadata")
    if not isinstance(metadata, Mapping):
        raise ValueError("registry_entry.governanceMetadata must be a mapping")

    capabilities = registry_entry.get("governance_profile_capabilities", {})
    if not isinstance(capabilities, Mapping):
        raise ValueError(
            "registry_entry.governance_profile_capabilities must be a mapping"
        )

    canonical_metadata = to_canonical_dict({"value": dict(metadata)})["value"]
    canonical_capabilities = to_canonical_dict({"value": dict(capabilities)})["value"]
    return normalized_profile_id, canonical_metadata, canonical_capabilities


__all__ = [
    "DefaultGovernanceProfileResolver",
    "GovernanceProfileResolverProtocol",
    "GovernanceResolutionResult",
    "resolve_governance_profile",
]
