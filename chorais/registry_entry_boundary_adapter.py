"""X.7.1 Canonical RegistryEntry boundary adapter.

Self-contained shadow-mode adapter to avoid runtime import cycles while
introducing deterministic canonical entry construction and diagnostics.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, MutableMapping

from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_errors import (
    RegistryIdentityNamespaceError,
    RegistryIdentityVersionError,
)


class RegistryCategory(str, Enum):
    PROVIDER = "provider"
    MEMORY = "memory"
    SAFETY = "safety"
    PERSONA = "persona"
    CLUSTER = "cluster"
    INGRESS = "ingress"
    GOVERNOR = "governor"
    SCENA = "scena"


class DiagnosticSeverity(str, Enum):
    """Canonical severity levels for boundary diagnostics.

    Severity semantics remain category-specific; this enum provides the
    closed set of mechanical severity identifiers used in X.8.1.F.
    """

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


@dataclass(frozen=True)
class SemanticVersion:
    major: int
    minor: int
    patch: int

    @staticmethod
    def parse(value: str) -> SemanticVersion:
        parts = value.split(".")
        if len(parts) != 3 or not all(part.isdigit() for part in parts):
            raise ValueError(value)
        return SemanticVersion(int(parts[0]), int(parts[1]), int(parts[2]))


@dataclass(frozen=True)
class RegistryEntry:
    id: str
    category: RegistryCategory
    namespace: str
    # Declared identity version, stored exactly as declared (ADR-0151: no
    # normalisation, no aliasing). Non-empty by construction.
    version: str
    adapter_config: dict[str, Any] = field(default_factory=dict)
    metadata_extensions: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def validate_invariants(self) -> tuple[bool, list[str]]:
        violations: list[str] = []
        if not self.id:
            violations.append("id must be non-empty")
        if self.namespace not in {"stdlib", "plugins", "workspace", "scena"}:
            violations.append("namespace must be one of (stdlib, plugins, workspace, scena)")
        if self.created_at > self.updated_at:
            violations.append("created_at must be <= updated_at")
        return (len(violations) == 0, violations)


@dataclass(frozen=True)
class BoundaryContext:
    boundary: str
    category: str
    # AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4 (A2 CODIFIED): absent namespace
    # declares workspace scope as governed Execution Context, not canonical
    # identity creation — see chorais/registry_constants.py.
    namespace: str = DEFAULT_WORKSPACE_NAMESPACE
    entry_id: str | None = None
    version: str | None = None
    source: str = "unknown"
    source_uri: str | None = None
    metadata: Mapping[str, Any] | None = None


@dataclass(frozen=True)
class BoundaryDiagnostic:
    code: str
    severity: str
    boundary: str
    category: str
    entry_id: str
    message: str
    details: Mapping[str, Any]


@dataclass(frozen=True)
class SecurityGateShadowResult:
    accepted: bool
    rejection_reason: str | None = None
    warnings: tuple[str, ...] = field(default_factory=tuple)
    security_metadata: Mapping[str, Any] = field(default_factory=dict)


def construct_registry_entry(payload: Any, context: BoundaryContext) -> RegistryEntry:
    entry_id = context.entry_id or _extract_entry_id(payload)
    category = _coerce_category(context.category)
    namespace = _coerce_namespace(context.namespace)
    # Fail-closed identity versioning (ADR-0151): the version must be declared
    # by the boundary context or the payload — exactly, non-empty. There is no
    # silent default and no 2-part/3-part aliasing.
    version = str(context.version or _extract_version(payload) or "").strip()
    if not version:
        raise RegistryIdentityVersionError(
            f"boundary entry '{entry_id}' for {context.category} declares no identity version; "
            "expected an explicit version in the boundary context or payload "
            "(fail-closed versioning, ADR-0151)"
        )
    now = datetime.now(timezone.utc)
    return RegistryEntry(
        id=entry_id,
        category=category,
        namespace=namespace,
        version=version,
        adapter_config=_extract_adapter_config(payload),
        created_at=now,
        updated_at=now,
    )


def attach_boundary_metadata(entry: RegistryEntry, context: BoundaryContext) -> RegistryEntry:
    extensions = dict(entry.metadata_extensions)
    for key in (
        "provenance_contract",
        "version_contract",
        "security_contract",
        "precedence_contract",
        "governance_contract",
        "shim_contract",
        "federation_contract",
        # FC-003B G-1/I-1: declared configuration requirements and the redacted
        # admission outcome (key names and status only, never values) are part
        # of the committed registry entry.
        "configuration_requirements",
        "configuration_admission",
    ):
        value = dict(context.metadata or {}).get(key)
        if value is not None:
            extensions[key] = value
    return replace(entry, metadata_extensions=extensions)


def validate_registry_entry(entry: RegistryEntry) -> list[BoundaryDiagnostic]:
    """Authoritative registry entry validation (X.8.8.12).

    Replaces ``validate_registry_entry_shadow``; logic is identical but
    boundary label reflects authoritative evaluation context.
    """
    return validate_registry_entry_canonical(entry, governance_profile_id=None)


def validate_registry_entry_canonical(
    entry: RegistryEntry,
    governance_profile_id: str | None,
) -> list[BoundaryDiagnostic]:
    """G-S1 shadow-API remediation canonical registry entry validation.

    Canonical semantics:
    - structural diagnostics only
    - explicit governance contract check when `governance_profile_id` is provided
    - no default synthesis
    """

    diagnostics: list[BoundaryDiagnostic] = []

    valid, violations = entry.validate_invariants()
    if not valid:
        for violation in violations:
            diagnostics.append(
                _diag(
                    code="registry_entry.invariant_violation",
                    severity="warning",
                    boundary="authoritative_validation",
                    category=entry.category.value,
                    entry_id=entry.id,
                    message=violation,
                )
            )

    version_contract = entry.metadata_extensions.get("version_contract")
    schema_version = _extract_schema_version(version_contract)
    if schema_version is not None and not _looks_like_semver(schema_version):
        diagnostics.append(
            _diag(
                code="version.contract_violation",
                severity="warning",
                boundary="authoritative_validation",
                category=entry.category.value,
                entry_id=entry.id,
                message="schema_version must follow major.minor.patch",
            )
        )

    federation_contract = entry.metadata_extensions.get("federation_contract")
    if federation_contract is not None and not hasattr(federation_contract, "source"):
        diagnostics.append(
            _diag(
                code="federation.contract_shape",
                severity="warning",
                boundary="authoritative_validation",
                category=entry.category.value,
                entry_id=entry.id,
                message="federation_contract must expose source metadata",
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
        governance_contract = entry.metadata_extensions.get("governance_contract")
        if not isinstance(governance_contract, Mapping):
            diagnostics.append(
                _diag(
                    code="governance.contract_missing",
                    severity="error",
                    boundary="canonical_validation",
                    category=entry.category.value,
                    entry_id=entry.id,
                    message="Explicit governance_contract mapping required for canonical validation",
                )
            )
        else:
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
            elif declared_profile_id.strip() != normalized_profile_id:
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


def run_admission_security_gate_shadow(
    *,
    entry_id: str,
    payload: Mapping[str, Any],
    provenance: Mapping[str, Any] | None = None,
    version_metadata: Mapping[str, Any] | None = None,
    governance_metadata: Mapping[str, Any] | None = None,
    precedence_metadata: Mapping[str, Any] | None = None,
    shim_metadata: Mapping[str, Any] | None = None,
) -> SecurityGateShadowResult:
    """Compatibility wrapper for G-S1 shadow-API remediation.

    Shadow callers are redirected to canonical security evaluation.
    """

    payload_for_canonical = dict(payload)
    if (
        "source_type" not in payload_for_canonical
        and isinstance(shim_metadata, Mapping)
        and bool(shim_metadata.get("active"))
    ):
        payload_for_canonical["source_type"] = "shim"

    return run_admission_security_gate_canonical(
        entry_id=entry_id,
        payload=payload_for_canonical,
        governance_profile_id=None,
        governanceMetadata=governance_metadata,
        provenance=provenance,
    )


def run_admission_security_gate_canonical(
    *,
    entry_id: str,
    payload: Mapping[str, Any],
    governance_profile_id: str | None,
    governanceMetadata: Mapping[str, Any] | None,
    provenance: Mapping[str, Any] | None = None,
) -> SecurityGateShadowResult:
    """G-S1 shadow-API remediation canonical discovery security evaluation."""

    if governance_profile_id is not None:
        normalized_profile_id = governance_profile_id.strip()
        if not normalized_profile_id:
            return SecurityGateShadowResult(
                accepted=False,
                rejection_reason="governance_profile_id must be non-empty",
                warnings=(),
                security_metadata={},
            )
        if not isinstance(governanceMetadata, Mapping):
            return SecurityGateShadowResult(
                accepted=False,
                rejection_reason="Explicit governanceMetadata mapping required for canonical security evaluation",
                warnings=(),
                security_metadata={},
            )

    from chorais.admission_security_gate import evaluate_security_canonical

    category = str((payload or {}).get("category", "unknown")) if isinstance(payload, Mapping) else "unknown"
    source_type = str((payload or {}).get("source_type") or "unknown")
    admission_mechanism = str((payload or {}).get("admission_mechanism") or "unknown")
    loader_layer = str((payload or {}).get("loader_layer") or "unknown")

    result = evaluate_security_canonical(
        entry_id,
        category,
        source_type=source_type,
        admission_mechanism=admission_mechanism,
        loader_layer=loader_layer,
        provenance=provenance,
        governanceMetadata=governanceMetadata,
    )

    rejection_reason: str | None = None
    if not result.accepted:
        errors = [d.message for d in result.diagnostics if d.severity == "error"]
        rejection_reason = "; ".join(errors) if errors else "canonical_security_gate_rejected"

    warnings = tuple(d.message for d in result.diagnostics if d.severity == "warning")
    return SecurityGateShadowResult(
        accepted=result.accepted,
        rejection_reason=rejection_reason,
        warnings=warnings,
        security_metadata=result.security_metadata.canonical_payload(),
    )


def run_admission_security_gate_authoritative(
    *,
    entry_id: str,
    payload: Mapping[str, Any],
    provenance: Mapping[str, Any] | None = None,
) -> SecurityGateShadowResult:
    """Run authoritative admission gate and return compatibility result shape."""
    from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative

    category = str((payload or {}).get("category", "unknown")) if isinstance(payload, Mapping) else "unknown"
    result = run_loader_admission_security_gate_authoritative(
        entry_id,
        category,
        payload=payload,
        provenance=provenance,
    )

    rejection_reason: str | None = None
    if not result.accepted:
        errors = [d.message for d in result.diagnostics if d.severity == "error"]
        rejection_reason = "; ".join(errors) if errors else "authoritative_security_gate_rejected"

    warnings = tuple(d.message for d in result.diagnostics if d.severity == "warning")
    return SecurityGateShadowResult(
        accepted=result.accepted,
        rejection_reason=rejection_reason,
        warnings=warnings,
        security_metadata=result.security_metadata.canonical_payload(),
    )


def record_boundary_diagnostics(target: Any, diagnostics: list[BoundaryDiagnostic]) -> None:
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
        "scena": RegistryCategory.SCENA,
        "scenas": RegistryCategory.SCENA,
    }
    return alias_map.get(lowered, RegistryCategory.GOVERNOR)


def _coerce_namespace(value: str) -> str:
    """Resolve a namespace to the closed namespace vocabulary.

    AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4 (A2 CODIFIED, fail-closed rider):
    a namespace that is absent or outside the closed vocabulary fails closed
    instead of silently coercing to the workspace execution context — silent
    coercion would fabricate a namespace component of the canonical identity
    triple (ADR-0151).
    """
    lowered = (value or "").strip().lower()
    if lowered in {"stdlib", "standard_library", "standard-library"}:
        return "stdlib"
    if lowered in {"plugins", "plugin"}:
        return "plugins"
    if lowered in {"workspace", "ws"}:
        return "workspace"
    if lowered in {"scena", "scene"}:
        return "scena"
    raise RegistryIdentityNamespaceError(
        f"namespace {value!r} is absent or unrecognized; expected one of "
        "(stdlib, plugins, workspace, scena) — unrecognized namespaces fail "
        "closed rather than coercing to the workspace execution context "
        "(fail-closed namespace resolution, ADR-0151; AD-REAL-CHO-02 §4)"
    )


def _parse_semver(raw: str | None) -> SemanticVersion:
    """Legacy strict semver parse (kept for backward-compat imports).

    No longer used by identity construction: :func:`construct_registry_entry`
    stores the declared version string exactly and fails closed when absent.
    """
    value = (raw or "").strip()
    if not value:
        raise RegistryIdentityVersionError(
            "no version declared; expected a non-empty version string "
            "(fail-closed versioning, ADR-0151)"
        )
    return SemanticVersion.parse(value)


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


def _extract_schema_version(version_contract: Any) -> str | None:
    if version_contract is None:
        return None
    if isinstance(version_contract, Mapping):
        schema_version = version_contract.get("schema_version")
        return schema_version if isinstance(schema_version, str) else None
    schema_version = getattr(version_contract, "schema_version", None)
    return schema_version if isinstance(schema_version, str) else None


def _looks_like_semver(value: str) -> bool:
    parts = value.split(".")
    return len(parts) == 3 and all(part.isdigit() for part in parts)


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
    return sorted(diagnostics, key=lambda d: (d.code, d.category, d.entry_id, d.message))
