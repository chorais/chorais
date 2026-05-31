"""X.7.9 federation metadata bridge (authoritative canonical mode).

Attaches deterministic local federation metadata and validates federation
readiness invariants on canonical metadata contract fields.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, MutableMapping, Sequence

def _parse_runtime_governance_schema_version(value: str) -> tuple[str, int, int, int]:
    from chorais.runtime.governance_provider_pipe_contract import parse_governance_schema_version

    return parse_governance_schema_version(value)


_SEVERITY_RANK: dict[str, int] = {"error": 0, "warning": 1, "info": 2}
_ALLOWED_SOURCE_TYPES = {"stdlib", "plugin", "workspace", "scena", "shim"}
_ALLOWED_TRUST_LEVELS = {"local", "trusted", "shim-legacy", "unknown"}
_ALLOWED_PRECEDENCE_POLICIES = {"local-default"}
_ALLOWED_CONFLICT_POLICIES = {"local-default"}


@dataclass(frozen=True)
class FederationContext:
    category: str
    entry_name: str
    source_id: str
    source_type: str
    source_uri: str
    boundary: str
    governance_schema_version: str | None = None


def project_federation_metadata(context: FederationContext) -> dict[str, Any]:
    source_type = _normalize_source_type(context.source_type)
    payload = {
        "source_id": context.source_id,
        "source_type": source_type,
        "source_uri": context.source_uri,
        "trust_level": _default_trust_level(source_type),
        "precedence_policy": "local-default",
        "conflict_policy": "local-default",
        "federation_boundary": "local",
        "extension_points": [],
        "source_lineage": [context.source_id],
    }
    if context.governance_schema_version:
        # G3-T2 governance schema version convergence: federation metadata only
        # carries a schema version when the flow is governed/default-postured.
        payload["governance_schema_version"] = context.governance_schema_version
    return payload


def attach_federation_metadata(entry: Any, metadata: Mapping[str, Any]) -> Any:
    payload = _normalize(dict(metadata))

    if isinstance(entry, MutableMapping):
        extensions = entry.setdefault("metadata_extensions", {})
        if isinstance(extensions, MutableMapping):
            extensions["federation_contract"] = payload
        return entry

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, dict):
        extensions["federation_contract"] = payload
        return entry

    return entry


def merge_federation_metadata(
    base: Mapping[str, Any] | None,
    overlay: Mapping[str, Any] | None,
    *,
    merge_point: str,
) -> dict[str, Any]:
    if not base and not overlay:
        return {}
    if base and not overlay:
        payload = dict(base)
        payload.setdefault("merge_points", [])
        payload["merge_points"] = sorted({*payload.get("merge_points", []), merge_point})
        return _normalize(payload)
    if overlay and not base:
        payload = dict(overlay)
        payload.setdefault("merge_points", [])
        payload["merge_points"] = sorted({*payload.get("merge_points", []), merge_point})
        return _normalize(payload)

    base_payload = dict(base or {})
    overlay_payload = dict(overlay or {})
    lineage = sorted(
        {
            *[str(item) for item in base_payload.get("source_lineage", [])],
            *[str(item) for item in overlay_payload.get("source_lineage", [])],
            str(base_payload.get("source_id", "")),
            str(overlay_payload.get("source_id", "")),
        }
        - {""}
    )
    merged = {
        "source_id": str(overlay_payload.get("source_id") or base_payload.get("source_id") or "unknown"),
        "source_type": _normalize_source_type(str(overlay_payload.get("source_type") or base_payload.get("source_type") or "unknown")),
        "source_uri": str(overlay_payload.get("source_uri") or base_payload.get("source_uri") or "unknown"),
        "trust_level": str(overlay_payload.get("trust_level") or base_payload.get("trust_level") or "unknown"),
        "precedence_policy": str(overlay_payload.get("precedence_policy") or base_payload.get("precedence_policy") or "local-default"),
        "conflict_policy": str(overlay_payload.get("conflict_policy") or base_payload.get("conflict_policy") or "local-default"),
        "federation_boundary": str(overlay_payload.get("federation_boundary") or base_payload.get("federation_boundary") or "local"),
        "extension_points": sorted({*base_payload.get("extension_points", []), *overlay_payload.get("extension_points", [])}),
        "source_lineage": lineage,
        "merge_points": sorted(
            {
                *base_payload.get("merge_points", []),
                *overlay_payload.get("merge_points", []),
                merge_point,
            }
        ),
    }
    return _normalize(merged)


def record_federation_diagnostics(
    target: Any,
    diagnostics: Sequence[Mapping[str, Any]],
    *,
    attr_name: str = "federation_diagnostics",
) -> None:
    if not diagnostics:
        return

    ordered = _sort_diagnostics([dict(item) for item in diagnostics])

    if isinstance(target, MutableMapping):
        bucket = target.setdefault(attr_name, [])
        if isinstance(bucket, list):
            bucket.extend(ordered)
            bucket.sort(key=_sort_key)
        return

    bucket = getattr(target, attr_name, None)
    if isinstance(bucket, list):
        bucket.extend(ordered)
        bucket.sort(key=_sort_key)


def _extract_federation_metadata(entry: Any) -> Mapping[str, Any] | None:
    if isinstance(entry, Mapping):
        extensions = entry.get("metadata_extensions")
        if isinstance(extensions, Mapping):
            metadata = extensions.get("federation_contract")
            if isinstance(metadata, Mapping):
                return metadata

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, Mapping):
        metadata = extensions.get("federation_contract")
        if isinstance(metadata, Mapping):
            return metadata
    return None


def _normalize_source_type(source_type: str) -> str:
    source = str(source_type).strip().lower()
    if source in {"plugins", "plugin", "entry_point", "registry_provider"}:
        return "plugin"
    if source in {"stdlib", "standard_library"}:
        return "stdlib"
    if source in {"workspace"}:
        return "workspace"
    if source in {"scena", "effective_ir"}:
        return "scena"
    if source in {"shim", "compat_shim", "legacy_shim"}:
        return "shim"
    return "workspace" if source == "runtime_hub" else "unknown"


def _default_trust_level(source_type: str) -> str:
    if source_type == "shim":
        return "shim-legacy"
    if source_type in {"stdlib", "workspace"}:
        return "local"
    if source_type in {"plugin", "scena"}:
        return "trusted"
    return "unknown"


def _diag(
    *,
    code: str,
    severity: str,
    category: str,
    entry_name: str,
    message: str,
    details: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "code": code,
        "severity": severity,
        "category": category,
        "entry_name": entry_name,
        "message": message,
        "details": _normalize(dict(details or {})),
    }


def _sort_key(item: Mapping[str, Any]) -> tuple[str, str, int, str]:
    return (
        str(item.get("category", "")),
        str(item.get("entry_name", "")),
        _SEVERITY_RANK.get(str(item.get("severity", "info")).lower(), 9),
        str(item.get("code", "")),
    )


def _sort_diagnostics(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(items, key=_sort_key)


def _normalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _normalize(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [_normalize(item) for item in value]
    return value


__all__ = [
    "FederationContext",
    "attach_federation_metadata",
    "merge_federation_metadata",
    "project_federation_metadata",
    "record_federation_diagnostics",
    "validate_federation_metadata",
]


def validate_federation_metadata(
    entry: Any,
    context: "FederationContext",
) -> list[dict[str, Any]]:
    """Authoritative federation metadata validation (X.8.8.14).

    Canonical authoritative federation metadata validator.
    Replaces ``validate_federation_metadata_shadow`` under the
    authoritative-only governance model.
    """
    metadata = _extract_federation_metadata(entry)
    diagnostics: list[dict[str, Any]] = []

    if not isinstance(metadata, Mapping):
        diagnostics.append(
            _diag(
                code="X7900",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Missing federation metadata",
            )
        )
        return _sort_diagnostics(diagnostics)

    required = {
        "source_id",
        "source_type",
        "source_uri",
        "trust_level",
        "precedence_policy",
        "conflict_policy",
        "federation_boundary",
        "extension_points",
    }
    missing = sorted(name for name in required if name not in metadata)
    if missing:
        diagnostics.append(
            _diag(
                code="X7901",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message=f"Malformed federation metadata; missing fields: {', '.join(missing)}",
                details={"missing_fields": missing},
            )
        )

    source_type = str(metadata.get("source_type", "unknown"))
    if source_type not in _ALLOWED_SOURCE_TYPES:
        diagnostics.append(
            _diag(
                code="X7902",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Invalid federation source_type",
                details={"source_type": source_type},
            )
        )

    trust_level = str(metadata.get("trust_level", "unknown"))
    if trust_level not in _ALLOWED_TRUST_LEVELS:
        diagnostics.append(
            _diag(
                code="X7903",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Inconsistent federation trust_level",
                details={"trust_level": trust_level},
            )
        )

    precedence_policy = str(metadata.get("precedence_policy", "local-default"))
    if precedence_policy not in _ALLOWED_PRECEDENCE_POLICIES:
        diagnostics.append(
            _diag(
                code="X7904",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Invalid federation precedence_policy",
                details={"precedence_policy": precedence_policy},
            )
        )

    conflict_policy = str(metadata.get("conflict_policy", "local-default"))
    if conflict_policy not in _ALLOWED_CONFLICT_POLICIES:
        diagnostics.append(
            _diag(
                code="X7905",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Invalid federation conflict_policy",
                details={"conflict_policy": conflict_policy},
            )
        )

    if source_type == "shim" and trust_level != "shim-legacy":
        diagnostics.append(
            _diag(
                code="X7906",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Shim-originated federation anomaly",
                details={"source_type": source_type, "trust_level": trust_level},
            )
        )

    governance_schema_version = str(metadata.get("governance_schema_version", "")).strip()
    if governance_schema_version:
        try:
                _parse_runtime_governance_schema_version(governance_schema_version)
        except ValueError:
            diagnostics.append(
                _diag(
                    code="X7908",
                    severity="warning",
                    category=context.category,
                    entry_name=context.entry_name,
                    message="Invalid governance_schema_version in federation metadata",
                    details={"governance_schema_version": governance_schema_version},
                )
            )

    if isinstance(entry, Mapping):
        entry_extensions = entry.get("metadata_extensions")
        if isinstance(entry_extensions, Mapping):
            provenance = entry_extensions.get("provenance_contract", {})
            governance = entry_extensions.get("governance_contract", {})
        else:
            provenance = entry.get("provenance_metadata", {})
            governance = entry.get("governanceMetadata", {})

        if isinstance(provenance, Mapping):
            prov_source = str(provenance.get("source_type", ""))
            if prov_source and source_type == "shim" and prov_source != "shim":
                diagnostics.append(
                    _diag(
                        code="X7907",
                        severity="warning",
                        category=context.category,
                        entry_name=context.entry_name,
                        message="Provenance/federation inconsistency detected",
                        details={"provenance_source_type": prov_source, "federation_source_type": source_type},
                    )
                )
        if isinstance(governance, Mapping):
            extensions = governance.get("extensions", {})
            if isinstance(extensions, Mapping):
                gov_source = str(extensions.get("source_type", ""))
                if gov_source and source_type == "shim" and gov_source not in {"shim", "compat_shim", "legacy_shim"}:
                    diagnostics.append(
                        _diag(
                            code="X7908",
                            severity="warning",
                            category=context.category,
                            entry_name=context.entry_name,
                            message="Governance/federation inconsistency detected",
                            details={"governance_source_type": gov_source, "federation_source_type": source_type},
                        )
                    )

    return _sort_diagnostics(diagnostics)
