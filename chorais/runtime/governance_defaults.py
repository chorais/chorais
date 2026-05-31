from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
    parse_governance_schema_version,
)


@dataclass(frozen=True, slots=True)
class RuntimeGovernanceDefaults:
    # G3-H2 default governance posture injection: runtime-level defaults are
    # optional overrides that apply only when the artefact is ungoverned.
    default_governance_schema_version: str | None = None
    default_governanceMetadata: Mapping[str, Any] | None = None


@dataclass(frozen=True, slots=True)
class ResolvedRuntimeGovernancePosture:
    governed_flow: bool
    governance_schema_version: str | None
    governanceMetadata: Mapping[str, Any]
    default_applied: bool


def runtime_governance_defaults_from_mapping(
    source: Mapping[str, Any] | None,
) -> RuntimeGovernanceDefaults:
    if not isinstance(source, Mapping):
        return RuntimeGovernanceDefaults()

    schema_version_raw = source.get("default_governance_schema_version")
    metadata_raw = source.get("default_governanceMetadata")

    schema_version: str | None
    if schema_version_raw is None:
        schema_version = None
    else:
        candidate = str(schema_version_raw).strip()
        schema_version = candidate or None

    if schema_version:
        parse_governance_schema_version(schema_version)

    metadata = metadata_raw if isinstance(metadata_raw, Mapping) else None
    return RuntimeGovernanceDefaults(
        default_governance_schema_version=schema_version,
        default_governanceMetadata=dict(metadata) if metadata is not None else None,
    )


def resolve_runtime_governance_posture(
    *,
    explicit_governance_schema_version: str | None,
    explicit_governance_metadata: Mapping[str, Any] | None,
    defaults: RuntimeGovernanceDefaults | Mapping[str, Any] | None,
    governance_profile_id: str | None,
    namespace: str | None,
    policy_set: str | None,
) -> ResolvedRuntimeGovernancePosture:
    resolved_defaults = (
        defaults
        if isinstance(defaults, RuntimeGovernanceDefaults)
        else runtime_governance_defaults_from_mapping(defaults)
    )

    explicit_schema = str(explicit_governance_schema_version or "").strip() or None
    explicit_metadata = (
        dict(explicit_governance_metadata)
        if isinstance(explicit_governance_metadata, Mapping)
        else {}
    )

    if explicit_schema:
        # G3-H2 default governance posture injection: explicit artefact
        # governance remains highest precedence and must not be overridden.
        return ResolvedRuntimeGovernancePosture(
            governed_flow=True,
            governance_schema_version=explicit_schema,
            governanceMetadata=explicit_metadata,
            default_applied=False,
        )

    schema_version = resolved_defaults.default_governance_schema_version
    default_metadata = dict(resolved_defaults.default_governanceMetadata or {})
    if schema_version is None:
        schema_version = str(default_metadata.get("governance_schema_version") or "").strip() or None

    if schema_version:
        default_metadata.setdefault("governance_schema_version", schema_version)
        if governance_profile_id:
            default_metadata.setdefault("governanceId", governance_profile_id)
        if namespace:
            default_metadata.setdefault("namespace", namespace)
        if policy_set:
            default_metadata.setdefault("policySet", policy_set)

    return ResolvedRuntimeGovernancePosture(
        governed_flow=False,
        governance_schema_version=schema_version,
        governanceMetadata=default_metadata,
        default_applied=bool(schema_version or default_metadata),
    )


def build_default_governance_contract(
    *,
    defaults: RuntimeGovernanceDefaults | Mapping[str, Any] | None,
    category: str,
    entry_id: str,
    workspace_id: str | None,
    operation: str,
) -> dict[str, Any] | None:
    resolved_defaults = (
        defaults
        if isinstance(defaults, RuntimeGovernanceDefaults)
        else runtime_governance_defaults_from_mapping(defaults)
    )
    schema_version = resolved_defaults.default_governance_schema_version
    if not schema_version and not resolved_defaults.default_governanceMetadata:
        return None

    contract = {
        "allowed_operations": [operation],
        "allowed_registry_categories": [category],
        "allowed_assets": [entry_id],
        "allowed_scena_states": [],
        "allowed_ingestion_sources": [],
        "workspace_id": workspace_id or "workspace",
        "allow_cross_workspace": bool(workspace_id is None),
        "retention_policy": {"allow_archive": False, "allow_purge": False},
        "allow_replay": False,
    }
    if schema_version:
        contract["governance_schema_version"] = schema_version
    return contract


__all__ = [
    "ResolvedRuntimeGovernancePosture",
    "RuntimeGovernanceDefaults",
    "build_default_governance_contract",
    "resolve_runtime_governance_posture",
    "runtime_governance_defaults_from_mapping",
]