"""X.7.6 Governance Metadata Contract Bridge (X.8.8.3 — Authoritative Mode).

Projects IR-native governance envelopes/maps into canonical
RegistryGovernanceMetadata contract objects, attaches metadata to registry
entries, and validates invariants in authoritative mode (blocks on missing
or invalid metadata) with optional diagnostic-only mode.

X.8.8.3 Update:
- validate_governance_metadata_authoritative() enforces governance requirement
- diagnostic_mode flag enables non-blocking checks (must be explicit)
- shadow mode deprecated; replaced with authoritative validation
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Mapping, MutableMapping

from chorais.governance_metadata_family import CANONICAL_GOVERNANCE_SCHEMA_VERSION
from chorais.execution.registry_governance_metadata_contract import (
    RegistryBehavioralMetadata,
    RegistryCapabilityMetadata,
    RegistryCompatibilityMetadata,
    RegistryEthicsMetadata,
    RegistryForensicsMetadata,
    RegistryGovernanceEnvelopeMetadata,
    RegistryGovernanceImpactClass,
    RegistryGovernanceMetadata,
    RegistryGovernanceRiskClass,
    RegistryIdentityMetadata,
    RegistryLifecycleMetadata,
    RegistryTrustBoundary,
    validate_registry_governance_metadata_contract,
)
_RUNTIME_GOVERNANCE_SCHEMA_VERSION = CANONICAL_GOVERNANCE_SCHEMA_VERSION


def _parse_runtime_governance_schema_version(value: str) -> tuple[str, int, int, int]:
    from chorais.runtime.governance_provider_pipe_contract import parse_governance_schema_version

    return parse_governance_schema_version(value)


_SEVERITY_RANK: dict[str, int] = {"error": 0, "warning": 1, "info": 2}


class GovernanceMetadataError(Exception):
    """Raised when authoritative governance validation fails.
    
    Only raised in authoritative mode (diagnostic_mode=False).
    Used to block execution when governance metadata is missing or invalid.
    """
    
    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.details = details or {}


@dataclass(frozen=True)
class GovernanceBridgeContext:
    category: str
    entry_name: str
    source_type: str = "unknown"
    layer: str = "unknown"
    overlay_depth: int = 0
    risk_class: str = "medium"
    impact_class: str = "medium"
    trust_boundary: str = "internal"
    precedence_layer: str | None = None
    governance_schema_version: str | None = _RUNTIME_GOVERNANCE_SCHEMA_VERSION


def project_governance_metadata(
    ir_governance_map: Mapping[str, Any] | None,
    context: GovernanceBridgeContext,
) -> RegistryGovernanceMetadata:
    """Project IR governance envelope/maps to canonical governance metadata."""
    payload = _normalize_map(ir_governance_map or {})

    identity_map = _as_map(payload.get("identity"))
    governance_map = _as_map(payload.get("governance"))
    behavioral_map = _as_map(payload.get("behavioral"))
    lifecycle_map = _as_map(payload.get("lifecycle"))
    ethics_map = _as_map(payload.get("ethics"))
    forensics_map = _as_map(payload.get("forensics"))
    compatibility_map = _as_map(payload.get("compatibility"))

    identity = RegistryIdentityMetadata(
        persona_identity=_as_opt_str(identity_map.get("persona_identity") or payload.get("persona_identity")),
        provider_identity=_as_opt_str(identity_map.get("provider_identity") or payload.get("provider_identity")),
        memory_identity=_as_opt_str(identity_map.get("memory_identity") or payload.get("memory_identity")),
        capability_identity=_as_opt_str(identity_map.get("capability_identity") or payload.get("capability_identity")),
        governance_identity=_as_opt_str(identity_map.get("governance_identity") or context.entry_name),
    )

    capability = RegistryCapabilityMetadata(
        capability_envelope=tuple(_as_str_list(governance_map.get("capability_envelope"))),
        capability_constraints=tuple(_as_str_list(governance_map.get("capability_constraints"))),
        capability_ceilings=tuple(_as_str_list(governance_map.get("capability_ceilings"))),
        capability_compatibility=tuple(_as_str_list(governance_map.get("capability_compatibility"))),
    )

    behavioral = RegistryBehavioralMetadata(
        behavioral_constraints=tuple(_as_str_list(behavioral_map.get("constraints") or behavioral_map.get("behavioral_constraints"))),
        behavioral_invariants=tuple(_as_str_list(behavioral_map.get("invariants") or behavioral_map.get("behavioral_invariants"))),
        behavioral_override_semantics=tuple(_as_str_list(behavioral_map.get("override_semantics") or behavioral_map.get("behavioral_override_semantics"))),
    )

    now = datetime.now(timezone.utc)
    lifecycle = RegistryLifecycleMetadata(
        creation_timestamp=_parse_timestamp(lifecycle_map.get("creation_timestamp"), default=now),
        update_timestamp=_parse_timestamp(lifecycle_map.get("update_timestamp"), default=now),
        deprecation_metadata=_as_map(lifecycle_map.get("deprecation") or lifecycle_map.get("deprecation_metadata")),
        removal_metadata=_as_map(lifecycle_map.get("removal") or lifecycle_map.get("removal_metadata")),
    )

    ethics = RegistryEthicsMetadata(
        ethical_constraints=tuple(_as_str_list(ethics_map.get("constraints") or ethics_map.get("ethical_constraints"))),
        ethical_override_semantics=tuple(_as_str_list(ethics_map.get("override_semantics") or ethics_map.get("ethical_override_semantics"))),
        ethical_provenance=_as_map(ethics_map.get("provenance") or ethics_map.get("ethical_provenance")),
    )

    compatibility = RegistryCompatibilityMetadata(
        compatibility_level=_as_opt_str(compatibility_map.get("level")) or "default",
        compatibility_override=_as_opt_str(compatibility_map.get("override")),
        compatibility_evaluator_inputs=_as_map(compatibility_map.get("evaluator_inputs") or compatibility_map),
    )

    forensics = RegistryForensicsMetadata(
        audit_chain=tuple(_as_str_list(forensics_map.get("audit_chain"))),
        forensic_markers=tuple(_as_str_list(forensics_map.get("markers") or forensics_map.get("forensic_markers"))),
        forensic_provenance=_as_map(forensics_map.get("provenance") or forensics_map.get("forensic_provenance")),
    )

    envelope = RegistryGovernanceEnvelopeMetadata(
        governance_ceilings=tuple(_as_str_list(governance_map.get("ceilings") or governance_map.get("governance_ceilings"))),
        governance_constraints=tuple(_as_str_list(governance_map.get("constraints") or governance_map.get("governance_constraints"))),
        governance_override_semantics=tuple(_as_str_list(governance_map.get("override_semantics") or governance_map.get("governance_override_semantics"))),
    )

    extensions = {
        "source_type": context.source_type,
        "layer": context.layer,
        "overlay_depth": context.overlay_depth,
        "precedence_layer": context.precedence_layer,
    }
    if context.governance_schema_version:
        # G3-T2 governance schema version convergence: governance bridge schema
        # version is attached only for governed/default-posture flows.
        extensions["governance_schema_version"] = context.governance_schema_version

    return RegistryGovernanceMetadata(
        identity=identity,
        capability=capability,
        behavioral=behavioral,
        lifecycle=lifecycle,
        ethics=ethics,
        compatibility=compatibility,
        forensics=forensics,
        envelope=envelope,
        risk_class=_coerce_risk_class(context.risk_class),
        impact_class=_coerce_impact_class(context.impact_class),
        trust_boundary=_coerce_trust_boundary(context.trust_boundary),
        extensions=extensions,
    )


def validate_governance_metadata_authoritative(
    entry: Any,
    *,
    diagnostic_mode: bool = False,
) -> list[dict[str, Any]]:
    """Validate governance metadata in authoritative mode.
    
    Args:
        entry: Registry entry or mapping with governance metadata
        diagnostic_mode: If True, non-blocking diagnostics only.
                        If False (default), missing/invalid metadata blocks execution.
    
    Returns:
        List of diagnostic dictionaries
        
    Raises:
        GovernanceMetadataError: In authoritative mode (diagnostic_mode=False) when
                               governance metadata is missing or invalid.
    """
    metadata = _extract_governance_metadata(entry)
    category, entry_name = _entry_descriptor(entry)
    diagnostics: list[dict[str, Any]] = []

    # **AUTHORITATIVE**: Missing governance metadata blocks execution
    if metadata is None:
        diag = _diag(
            code="X8830",
            severity="error" if not diagnostic_mode else "warning",
            category=category,
            entry_name=entry_name,
            message="Missing governance metadata; governance approval required",
        )
        diagnostics.append(diag)
        if not diagnostic_mode:
            raise GovernanceMetadataError(
                code="X8830",
                message=f"Governance metadata required for {category}:{entry_name}",
                details={"category": category, "entry_name": entry_name},
            )
        return _sort_diagnostics(diagnostics)

    # Validate metadata shape
    if isinstance(metadata, Mapping):
        pillar_names = {
            "identity",
            "capability",
            "behavioral",
            "lifecycle",
            "ethics",
            "compatibility",
            "forensics",
            "envelope",
        }
        missing = sorted(name for name in pillar_names if name not in metadata)
        if missing:
            diag = _diag(
                code="X8831",
                severity="error" if not diagnostic_mode else "warning",
                category=category,
                entry_name=entry_name,
                message=f"Malformed governance metadata; missing pillars: {', '.join(missing)}",
                details={"missing_pillars": missing},
            )
            diagnostics.append(diag)
            if not diagnostic_mode:
                raise GovernanceMetadataError(
                    code="X8831",
                    message=f"Invalid governance metadata for {category}:{entry_name}",
                    details={"missing_pillars": missing},
                )

        governance_schema_version = str(metadata.get("governance_schema_version", "")).strip()
        if governance_schema_version:
            try:
                _parse_runtime_governance_schema_version(governance_schema_version)
            except ValueError as exc:
                diag = _diag(
                    code="X8831",
                    severity="error" if not diagnostic_mode else "warning",
                    category=category,
                    entry_name=entry_name,
                    message=f"Invalid governance_schema_version: {exc}",
                )
                diagnostics.append(diag)
                if not diagnostic_mode:
                    raise GovernanceMetadataError(
                        code="X8831",
                        message=f"Invalid governance_schema_version for {category}:{entry_name}",
                    )

        for flag in ("provenance_aware", "version_aware", "security_aware", "precedence_aware"):
            if flag in metadata and metadata.get(flag) is False:
                diag = _diag(
                    code="X8831",
                    severity="error" if not diagnostic_mode else "warning",
                    category=category,
                    entry_name=entry_name,
                    message=f"{flag} must be true",
                )
                diagnostics.append(diag)
                if not diagnostic_mode:
                    raise GovernanceMetadataError(
                        code="X8831",
                        message=f"Governance awareness flag {flag} required for {category}:{entry_name}",
                        details={"flag": flag},
                    )
        
        return _sort_diagnostics(diagnostics)

    # Contract-based validation
    valid, violations = validate_registry_governance_metadata_contract(metadata)
    if not valid:
        for violation in violations:
            diag = _diag(
                code="X8831",
                severity="error" if not diagnostic_mode else "warning",
                category=category,
                entry_name=entry_name,
                message=violation,
            )
            diagnostics.append(diag)
        if not diagnostic_mode:
            raise GovernanceMetadataError(
                code="X8831",
                message=f"Governance metadata contract violation for {category}:{entry_name}",
                details={"violations": violations},
            )

    # Consistency checks (informational only, don't block)
    if metadata.compatibility.compatibility_override and not metadata.envelope.governance_override_semantics:
        diag = _diag(
            code="X8832",
            severity="warning",
            category=category,
            entry_name=entry_name,
            message="Compatibility override present without governance override semantics",
        )
        diagnostics.append(diag)

    if metadata.lifecycle.removal_metadata and not metadata.lifecycle.deprecation_metadata:
        diag = _diag(
            code="X8833",
            severity="warning",
            category=category,
            entry_name=entry_name,
            message="Lifecycle removal metadata present without deprecation metadata",
        )
        diagnostics.append(diag)

    if metadata.ethics.ethical_constraints and metadata.forensics.audit_chain == ():
        diag = _diag(
            code="X8834",
            severity="info",
            category=category,
            entry_name=entry_name,
            message="Ethics constraints present without forensics audit chain",
        )
        diagnostics.append(diag)

    if metadata.extensions.get("source_type") in {"shim", "legacy_shim", "compat_shim"}:
        diag = _diag(
            code="X8837",
            severity="warning",
            category=category,
            entry_name=entry_name,
            message="Shim governance anomaly: legacy compatibility posture in effect",
            details={"source_type": metadata.extensions.get("source_type")},
        )
        diagnostics.append(diag)

    return _sort_diagnostics(diagnostics)


def attach_governance_metadata(entry: Any, metadata: RegistryGovernanceMetadata | Mapping[str, Any]) -> Any:
    payload: RegistryGovernanceMetadata | Mapping[str, Any]
    payload = metadata if isinstance(metadata, RegistryGovernanceMetadata) else dict(metadata)

    if isinstance(entry, MutableMapping):
        extensions = entry.setdefault("metadata_extensions", {})
        if isinstance(extensions, MutableMapping):
            extensions["governance_contract"] = payload
        return entry

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, dict):
        extensions["governance_contract"] = payload
        return entry

    return entry


def record_governance_diagnostics(
    target: Any,
    diagnostics: list[dict[str, Any]],
    *,
    attr_name: str = "governance_diagnostics",
) -> None:
    if not diagnostics:
        return
    ordered = _sort_diagnostics(diagnostics)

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


def _extract_governance_metadata(entry: Any) -> RegistryGovernanceMetadata | Mapping[str, Any] | None:
    if isinstance(entry, RegistryGovernanceMetadata):
        return entry

    if isinstance(entry, Mapping):
        extensions = entry.get("metadata_extensions")
        if isinstance(extensions, Mapping):
            value = extensions.get("governance_contract")
            if isinstance(value, (RegistryGovernanceMetadata, Mapping)):
                return value
        if "governance_contract" in entry:
            value = entry.get("governance_contract")
            if isinstance(value, (RegistryGovernanceMetadata, Mapping)):
                return value

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, Mapping):
        value = extensions.get("governance_contract")
        if isinstance(value, (RegistryGovernanceMetadata, Mapping)):
            return value

    return None


def _entry_descriptor(entry: Any) -> tuple[str, str]:
    if isinstance(entry, Mapping):
        category = str(entry.get("category", "unknown"))
        name = str(entry.get("entry_name") or entry.get("entry_id") or entry.get("name") or "unknown")
        return category, name

    category = str(getattr(entry, "category", "unknown"))
    if category.startswith("RegistryCategory."):
        category = category.split(".", 1)[-1].lower()
    name = str(getattr(entry, "id", "unknown"))
    return category, name


def _normalize_map(raw: Mapping[str, Any]) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    for key, value in raw.items():
        normalized[str(key)] = _coerce_value(value)
    return normalized


def _coerce_value(value: Any) -> Any:
    if hasattr(value, "value") and not isinstance(value, Mapping):
        try:
            return _coerce_value(getattr(value, "value"))
        except Exception:
            pass

    if isinstance(value, Mapping):
        return {str(k): _coerce_value(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_coerce_value(v) for v in value]
    if isinstance(value, tuple):
        return [_coerce_value(v) for v in value]
    return value


def _as_map(value: Any) -> dict[str, Any]:
    return dict(value) if isinstance(value, Mapping) else {}


def _as_opt_str(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _as_str_list(value: Any) -> list[str]:
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def _parse_timestamp(value: Any, *, default: datetime) -> datetime:
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        try:
            text = value.replace("Z", "+00:00")
            return datetime.fromisoformat(text)
        except Exception:
            return default
    return default


def _coerce_risk_class(value: str) -> RegistryGovernanceRiskClass:
    try:
        return RegistryGovernanceRiskClass(value.lower())
    except Exception:
        return RegistryGovernanceRiskClass.MEDIUM


def _coerce_impact_class(value: str) -> RegistryGovernanceImpactClass:
    try:
        return RegistryGovernanceImpactClass(value.lower())
    except Exception:
        return RegistryGovernanceImpactClass.MEDIUM


def _coerce_trust_boundary(value: str) -> RegistryTrustBoundary:
    try:
        return RegistryTrustBoundary(value.lower())
    except Exception:
        return RegistryTrustBoundary.INTERNAL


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
        "details": dict(details or {}),
    }


def _sort_key(item: Mapping[str, Any]) -> tuple[str, str, int, str]:
    severity = str(item.get("severity", "info")).lower()
    return (
        str(item.get("category", "")),
        str(item.get("entry_name", "")),
        _SEVERITY_RANK.get(severity, 9),
        str(item.get("code", "")),
    )


def _sort_diagnostics(diagnostics: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(diagnostics, key=_sort_key)


__all__ = [
    "GovernanceBridgeContext",
    "GovernanceMetadataError",
    "project_governance_metadata",
    "validate_governance_metadata_authoritative",
    "attach_governance_metadata",
    "record_governance_diagnostics",
]
