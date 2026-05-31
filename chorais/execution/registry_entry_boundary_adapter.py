"""X.7.1 Canonical RegistryEntry boundary adapter.

This module introduces non-breaking shadow-mode conversion and validation
at loader/discovery/runtime boundaries.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from typing import Any, Mapping, MutableMapping

from chorais.execution.canonical_registry_contract import (
    BehavioralMetadata,
    CompatibilityMetadata,
    CompatibilityPolicy,
    EthicsMetadata,
    ForensicsMetadata,
    IdentityMetadata,
    LifecycleMetadata,
    RegistryCategory,
    RegistryEntry,
    RegistryGovernanceMetadata,
    RegistryMetadata,
    RegistryProvenance,
    RegistrySecurity,
    SemanticVersion,
)
from chorais.execution.registry_federation_readiness_contract import RegistryFederationMetadata
from chorais.execution.registry_governance_metadata_contract import (
    RegistryGovernanceMetadata,
    validate_registry_governance_metadata_contract,
)
from chorais.execution.registry_provenance_contract import (
    RegistryProvenance as ContractProvenance,
    validate_registry_provenance,
)
from chorais.execution.registry_security_gate_contract import (
    RegistrySecurityGateInput,
    RegistrySecurityGateResult,
    RegistrySecurityMetadata,
    RegistrySignatureStatus,
    RegistryTamperStatus,
    RegistryTrustLevel,
    RegistryVerificationContext,
    run_loader_discovery_security_gate,
    validate_registry_security_metadata,
)
from chorais.execution.registry_version_compatibility_contract import (
    RegistryVersion,
    validate_registry_version_contract,
)


@dataclass(frozen=True)
class BoundaryContext:
    """Boundary adapter context used to build canonical entries."""

    boundary: str
    category: str
    namespace: str = "workspace"
    entry_id: str | None = None
    version: str | None = None
    source: str = "unknown"
    source_uri: str | None = None
    metadata: Mapping[str, Any] | None = None


@dataclass(frozen=True)
class BoundaryDiagnostic:
    """Deterministic shadow-mode diagnostic payload."""

    code: str
    severity: str
    boundary: str
    category: str
    entry_id: str
    message: str
    details: Mapping[str, Any]


def construct_registry_entry(payload: Any, context: BoundaryContext) -> RegistryEntry:
    """Construct canonical ``RegistryEntry`` from boundary payload."""

    entry_id = context.entry_id or _extract_entry_id(payload)
    category = _coerce_category(context.category)
    namespace = _coerce_namespace(context.namespace)
    version = _parse_semver(context.version or _extract_version(payload))
    now = datetime.now(timezone.utc)

    metadata = RegistryMetadata(
        identity=IdentityMetadata(
            principal_id="boundary-adapter",
            identity_kind="system",
            scope=f"registry.{category.value}",
        ),
        governance=RegistryGovernanceMetadata(
            risk_class="medium",
            impact_class="medium",
            explainability_level="basic",
            auditability_level="full",
        ),
        behavioral=BehavioralMetadata(
            is_deterministic=True,
            is_idempotent=True,
            has_side_effects=False,
        ),
        lifecycle=LifecycleMetadata(created_at=now, updated_at=now),
        forensics=ForensicsMetadata(),
        ethics=EthicsMetadata(),
        compatibility=CompatibilityMetadata(
            compatibility_policy=CompatibilityPolicy(
                current_version=version,
                minimum_supported_version=version,
                maximum_version=version,
            )
        ),
        extensions={},
    )

    provenance = RegistryProvenance(source_id=context.source, source_url=context.source_uri)

    security = RegistrySecurity(
        signature=None,
        tamper_detected=False,
        trust_boundary="internal",
        manifest_verified=False,
        last_verified_at=now,
    )

    return RegistryEntry(
        id=entry_id,
        category=category,
        namespace=namespace,
        version=version,
        metadata=metadata,
        provenance=provenance,
        security=security,
        adapter_config=_extract_adapter_config(payload),
        created_at=now.replace(tzinfo=None),
        updated_at=now.replace(tzinfo=None),
    )


def attach_boundary_metadata(entry: RegistryEntry, context: BoundaryContext) -> RegistryEntry:
    """Attach optional X.6 metadata contracts to entry extensions."""

    context_meta = dict(context.metadata or {})
    extensions = dict(entry.metadata.extensions)

    for key in (
        "provenance_contract",
        "version_contract",
        "security_contract",
        "precedence_contract",
        "governance_contract",
        "shim_contract",
        "federation_contract",
    ):
        value = context_meta.get(key)
        if value is not None:
            extensions[key] = value

    metadata = replace(entry.metadata, extensions=extensions)

    provenance = entry.provenance
    if context.source_uri and not provenance.source_url:
        provenance = replace(provenance, source_url=context.source_uri)

    return replace(entry, metadata=metadata, provenance=provenance)


def validate_registry_entry_canonical(
    entry: RegistryEntry,
    governance_profile_id: str | None,
) -> list[BoundaryDiagnostic]:
    """G-S1 shadow-API remediation canonical boundary validation."""

    diagnostics: list[BoundaryDiagnostic] = []

    try:
        valid, violations = entry.validate_invariants()
        if not valid:
            for violation in violations:
                diagnostics.append(
                    _diag(
                        code="registry_entry.invariant_violation",
                        severity="warning",
                        boundary="shadow_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message=violation,
                    )
                )
    except Exception as exc:  # defensive: shadow mode never throws
        diagnostics.append(
            _diag(
                code="registry_entry.validation_error",
                severity="warning",
                boundary="shadow_validation",
                category=entry.category.value,
                entry_id=entry.id,
                message=str(exc),
            )
        )

    extensions = dict(entry.metadata.extensions)

    provenance_contract = extensions.get("provenance_contract")
    if isinstance(provenance_contract, ContractProvenance):
        ok, issues = validate_registry_provenance(provenance_contract)
        if not ok:
            for issue in issues:
                diagnostics.append(
                    _diag(
                        code="provenance.contract_violation",
                        severity="warning",
                        boundary="shadow_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message=issue,
                    )
                )

    version_contract = extensions.get("version_contract")
    if isinstance(version_contract, RegistryVersion):
        ok, issues = validate_registry_version_contract(version_contract)
        if not ok:
            for issue in issues:
                diagnostics.append(
                    _diag(
                        code="version.contract_violation",
                        severity="warning",
                        boundary="shadow_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message=issue,
                    )
                )

    governance_contract = extensions.get("governance_contract")
    if isinstance(governance_contract, RegistryGovernanceMetadata):
        ok, issues = validate_registry_governance_metadata_contract(governance_contract)
        if not ok:
            for issue in issues:
                diagnostics.append(
                    _diag(
                        code="governance.contract_violation",
                        severity="warning",
                        boundary="shadow_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message=issue,
                    )
                )

    security_contract = extensions.get("security_contract")
    if isinstance(security_contract, RegistrySecurityMetadata):
        ok, issues = validate_registry_security_metadata(security_contract)
        if not ok:
            for issue in issues:
                diagnostics.append(
                    _diag(
                        code="security.contract_violation",
                        severity="warning",
                        boundary="shadow_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message=issue,
                    )
                )

    if "federation_contract" in extensions and not isinstance(
        extensions.get("federation_contract"), RegistryFederationMetadata
    ):
        diagnostics.append(
            _diag(
                code="federation.contract_shape",
                severity="warning",
                boundary="shadow_validation",
                category=entry.category.value,
                entry_id=entry.id,
                message="federation_contract must be RegistryFederationMetadata when present",
            )
        )

    if governance_profile_id is not None:
        normalized_profile_id = governance_profile_id.strip()
        if not normalized_profile_id:
            diagnostics.append(
                _diag(
                    code="governance.contract_invalid_profile_id",
                    severity="error",
                    boundary="canonical_validation",
                    category=entry.category.value,
                    entry_id=entry.id,
                    message="governance_profile_id must be non-empty",
                )
            )

        governance_contract = extensions.get("governance_contract")
        if isinstance(governance_contract, Mapping):
            declared_profile_id = (
                governance_contract.get("governance_profile_id")
                or governance_contract.get("profile_id")
                or governance_contract.get("governanceId")
            )
            if not isinstance(declared_profile_id, str) or not declared_profile_id.strip():
                diagnostics.append(
                    _diag(
                        code="governance.contract_missing_profile",
                        severity="error",
                        boundary="canonical_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message="governance_contract must declare an explicit governance profile id",
                    )
                )
            elif normalized_profile_id and declared_profile_id.strip() != normalized_profile_id:
                diagnostics.append(
                    _diag(
                        code="governance.contract_profile_mismatch",
                        severity="error",
                        boundary="canonical_validation",
                        category=entry.category.value,
                        entry_id=entry.id,
                        message="governance_contract profile id does not match provided governance_profile_id",
                        details={
                            "declared": declared_profile_id.strip(),
                            "expected": normalized_profile_id,
                        },
                    )
                )

    return _sorted_diagnostics(diagnostics)


def run_discovery_security_gate_shadow(
    *,
    entry_id: str,
    payload: Mapping[str, Any],
    provenance: Mapping[str, Any] | None = None,
    version_metadata: Mapping[str, Any] | None = None,
    governance_metadata: Mapping[str, Any] | None = None,
    precedence_metadata: Mapping[str, Any] | None = None,
    shim_metadata: Mapping[str, Any] | None = None,
) -> RegistrySecurityGateResult:
    """Compatibility wrapper for G-S1 shadow-API remediation."""

    return run_discovery_security_gate_canonical(
        entry_id=entry_id,
        payload=payload,
        provenance=provenance,
        version_metadata=version_metadata,
        governance_metadata=governance_metadata,
        precedence_metadata=precedence_metadata,
        shim_metadata=shim_metadata,
    )


def run_discovery_security_gate_canonical(
    *,
    entry_id: str,
    payload: Mapping[str, Any],
    provenance: Mapping[str, Any] | None = None,
    version_metadata: Mapping[str, Any] | None = None,
    governance_metadata: Mapping[str, Any] | None = None,
    precedence_metadata: Mapping[str, Any] | None = None,
    shim_metadata: Mapping[str, Any] | None = None,
) -> RegistrySecurityGateResult:
    """G-S1 shadow-API remediation canonical discovery gate invocation."""

    gate_input = RegistrySecurityGateInput(
        entry_id=entry_id,
        manifest_hash=None,
        payload=dict(payload),
        provenance=dict(provenance or {}),
        version_metadata=dict(version_metadata or {}),
        governance_metadata=dict(governance_metadata or {}),
        precedence_metadata=dict(precedence_metadata or {}),
        shim_metadata=dict(shim_metadata or {}),
        security_metadata=RegistrySecurityMetadata(
            signature_status=RegistrySignatureStatus.MISSING,
            tamper_status=RegistryTamperStatus.CLEAR,
            trust_level=RegistryTrustLevel.AUTHORIZED,
            verification_context=RegistryVerificationContext(environment="discovery_shadow"),
            verification_timestamp=datetime.now(timezone.utc),
        ),
    )

    class _PermissiveSignatureVerifier:
        def verify_signature(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None, RegistrySignatureStatus]:
            return True, None, RegistrySignatureStatus.MISSING

    class _PermissiveTamperDetector:
        def detect_tamper(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None, RegistryTamperStatus, str | None]:
            return True, None, RegistryTamperStatus.CLEAR, None

    class _PermissiveProvenanceValidator:
        def validate_provenance(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None]:
            return True, None

    class _PermissiveTrustEvaluator:
        def evaluate_trust(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None, RegistryTrustLevel, str | None]:
            return True, None, RegistryTrustLevel.AUTHORIZED, "shadow_mode"

    class _PermissiveVersionValidator:
        def validate_version_compatibility(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None]:
            return True, None

    class _PermissiveGovernanceValidator:
        def validate_governance_metadata(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None]:
            return True, None

    class _PermissivePrecedenceValidator:
        def validate_precedence_override(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None]:
            return True, None

    class _PermissiveShimValidator:
        def validate_shim_boundary(self, _gate_input: RegistrySecurityGateInput) -> tuple[bool, str | None]:
            return True, None

    return run_loader_discovery_security_gate(
        gate_input=gate_input,
        signature_verifier=_PermissiveSignatureVerifier(),
        tamper_detector=_PermissiveTamperDetector(),
        provenance_validator=_PermissiveProvenanceValidator(),
        trust_evaluator=_PermissiveTrustEvaluator(),
        version_validator=_PermissiveVersionValidator(),
        governance_validator=_PermissiveGovernanceValidator(),
        precedence_validator=_PermissivePrecedenceValidator(),
        shim_validator=_PermissiveShimValidator(),
    )


def record_boundary_diagnostics(target: Any, diagnostics: list[BoundaryDiagnostic]) -> None:
    """Attach diagnostics to known targets in a non-breaking way."""

    if not diagnostics:
        return

    normalized = [
        {
            "code": d.code,
            "severity": d.severity,
            "boundary": d.boundary,
            "category": d.category,
            "entry_id": d.entry_id,
            "message": d.message,
            "details": dict(d.details),
        }
        for d in _sorted_diagnostics(diagnostics)
    ]

    if isinstance(target, MutableMapping):
        bucket = target.setdefault("registry_boundary_diagnostics", [])
        if isinstance(bucket, list):
            bucket.extend(normalized)
            bucket.sort(key=lambda item: (item["code"], item["entry_id"], item["message"]))
        return

    bucket = getattr(target, "boundary_diagnostics", None)
    if isinstance(bucket, list):
        bucket.extend(normalized)
        bucket.sort(key=lambda item: (item["code"], item["entry_id"], item["message"]))


def _coerce_category(value: str) -> RegistryCategory:
    lowered = (value or "").strip().lower()
    alias_map = {
        "provider": RegistryCategory.PROVIDER,
        "providers": RegistryCategory.PROVIDER,
        "memory": RegistryCategory.MEMORY,
        "safety": RegistryCategory.SAFETY,
        "persona": RegistryCategory.PERSONA,
        "personas": RegistryCategory.PERSONA,
        "cluster": RegistryCategory.CLUSTER,
        "clusters": RegistryCategory.CLUSTER,
        "ingress": RegistryCategory.INGRESS,
        "governor": RegistryCategory.GOVERNOR,
        "governors": RegistryCategory.GOVERNOR,
        "expansion": RegistryCategory.GOVERNOR,
        "tool": RegistryCategory.GOVERNOR,
    }
    return alias_map.get(lowered, RegistryCategory.GOVERNOR)


def _coerce_namespace(value: str) -> str:
    lowered = (value or "").strip().lower()
    if lowered in {"stdlib", "standard_library", "standard-library"}:
        return "stdlib"
    if lowered in {"plugins", "plugin"}:
        return "plugins"
    if lowered in {"workspace", "ws"}:
        return "workspace"
    if lowered in {"scena", "scene"}:
        return "scena"
    return "workspace"


def _parse_semver(raw: str | None) -> SemanticVersion:
    value = (raw or "1.0.0").strip()
    if not value:
        return SemanticVersion(1, 0, 0)
    parts = value.split(".")
    if len(parts) == 2 and all(part.isdigit() for part in parts):
        return SemanticVersion(int(parts[0]), int(parts[1]), 0)
    try:
        return SemanticVersion.parse(value)
    except Exception:
        return SemanticVersion(1, 0, 0)


def _extract_entry_id(payload: Any) -> str:
    if isinstance(payload, Mapping):
        for key in ("id", "name", "key", "entry_id", "provider", "target"):
            candidate = payload.get(key)
            if isinstance(candidate, str) and candidate.strip():
                return candidate.strip()
    name = getattr(payload, "name", None)
    if isinstance(name, str) and name.strip():
        return name.strip()
    return "unknown-entry"


def _extract_version(payload: Any) -> str | None:
    if isinstance(payload, Mapping):
        candidate = payload.get("version")
        if isinstance(candidate, str):
            return candidate
    version = getattr(payload, "version", None)
    if isinstance(version, str):
        return version
    return None


def _extract_adapter_config(payload: Any) -> dict[str, Any]:
    if isinstance(payload, Mapping):
        return {str(k): payload[k] for k in sorted(payload, key=lambda x: str(x))}

    if hasattr(payload, "__dict__"):
        raw = dict(vars(payload))
        return {str(k): raw[k] for k in sorted(raw, key=lambda x: str(x))}

    return {"repr": repr(payload)}


def _diag(
    *,
    code: str,
    severity: str,
    boundary: str,
    category: str,
    entry_id: str,
    message: str,
    details: Mapping[str, Any] | None = None,
) -> BoundaryDiagnostic:
    return BoundaryDiagnostic(
        code=code,
        severity=severity,
        boundary=boundary,
        category=category,
        entry_id=entry_id,
        message=message,
        details=dict(details or {}),
    )


def _sorted_diagnostics(diagnostics: list[BoundaryDiagnostic]) -> list[BoundaryDiagnostic]:
    return sorted(
        diagnostics,
        key=lambda d: (d.code, d.category, d.entry_id, d.message),
    )
