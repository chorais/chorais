"""X.7.4 Admission Security Gate — Shadow-mode security evaluation for loader/admission pipelines.

Integrates the X.6.3 Loader/Admission Security Gate Contract into real admission
and registry-construction paths, running in shadow mode with deterministic diagnostics.

Shadow mode guarantees:
- Never throws on security violations — evaluation always completes.
- Emits deterministic diagnostics sorted by (category, entry_name, code).
- Attaches AdmissionSecurityMetadata to admitted/loaded registry entries.
- Prepares authoritative enforcement hooks for X.8.

Security classification logic:
- source_type="stdlib"        → TRUSTED  (unsigned OK, tamper CLEAR expected)
- source_type="entry_point"   → AUTHORIZED  (missing sig → X7402 warning)
- source_type="plugin"        → AUTHORIZED  (missing sig → X7402 warning)
- source_type="workspace"     → AUTHORIZED  (missing sig acceptable)
- source_type="scena"         → AUTHORIZED  (missing sig acceptable)
- source_type="discovery"     → AUTHORIZED  (missing sig acceptable; dormant
                                legacy input value — T1 keep, PC-3)
- source_type="shim"          → GUEST       (X7404 lifecycle warning always)
- source_type=unknown/empty   → UNTRUSTED   (X7401 warning)

Trusted-authority reconciliation (PC-4, V-C3/U-4): the authoritative gate's
trusted-authority token set is the declared legacy-bootstrap designation
registry (``chorais.designation.LEGACY_BOOTSTRAP_DESIGNATION_TOKENS``).
Designation grants nothing — trust classification is this gate's own legacy
bootstrap behaviour, unchanged; the designation layer only declares the tokens.

Diagnostic code space: X7400–X7499
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
import re
from typing import Any, Mapping, MutableMapping, Optional

from chorais.designation import LEGACY_BOOTSTRAP_DESIGNATION_TOKENS
from chorais.execution.admission_runtime import run_admission_gate_with_decision_log


# ---------------------------------------------------------------------------
# Enumerations
# ---------------------------------------------------------------------------


class SecurityTrustLevel(str, Enum):
    """Canonical trust levels for shadow-mode security evaluation."""

    TRUSTED = "trusted"
    AUTHORIZED = "authorized"
    GUEST = "guest"
    UNTRUSTED = "untrusted"


class SecuritySignatureStatus(str, Enum):
    """Signature verification status in shadow mode."""

    VERIFIED = "verified"
    MISSING = "missing"
    INVALID = "invalid"
    UNVERIFIED = "unverified"


class SecurityTamperStatus(str, Enum):
    """Tamper detection status in shadow mode."""

    CLEAR = "clear"
    SUSPECTED = "suspected"
    DETECTED = "detected"


class LoaderTrustClass(str, Enum):
    """Authoritative trust classes for loader admission gating."""

    TRUSTED = "trusted"
    AUTHORIZED = "authorized"
    GUEST = "guest"
    UNTRUSTED = "untrusted"
    UNKNOWN = "unknown"


class LoaderEnforcementAction(str, Enum):
    """Authoritative gate enforcement outcome."""

    ACCEPT = "accept"
    WARN = "warn"
    BLOCK = "block"
    FAIL_CLOSED = "fail_closed"


# ---------------------------------------------------------------------------
# Data types
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AdmissionSecurityMetadata:
    """Security metadata attached to admitted/loaded registry entries.

    Carries the canonical trust, signature, tamper, and source-type
    classifications computed during shadow-mode security gate evaluation.
    Propagates through overlays, merges, and effective IR construction.
    """

    trust_level: SecurityTrustLevel = SecurityTrustLevel.AUTHORIZED
    trust_reason: Optional[str] = None
    signature_status: SecuritySignatureStatus = SecuritySignatureStatus.MISSING
    signature_algorithm: Optional[str] = None
    tamper_status: SecurityTamperStatus = SecurityTamperStatus.CLEAR
    source_type: str = "unknown"
    admission_mechanism: str = "unknown"
    loader_layer: str = "unknown"
    federation_trust_anchor: Optional[str] = None
    evaluated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def canonical_payload(self) -> dict[str, Any]:
        """Deterministic canonical payload for hashing/serialization."""
        return {
            "trust_level": self.trust_level.value,
            "trust_reason": self.trust_reason,
            "signature_status": self.signature_status.value,
            "signature_algorithm": self.signature_algorithm,
            "tamper_status": self.tamper_status.value,
            "source_type": self.source_type,
            "admission_mechanism": self.admission_mechanism,
            "loader_layer": self.loader_layer,
            "federation_trust_anchor": self.federation_trust_anchor,
        }


@dataclass(frozen=True)
class SecurityGateDiagnostic:
    """Deterministic security diagnostic emitted during shadow gate evaluation."""

    code: str
    severity: str
    category: str
    entry_name: str
    message: str
    source_type: str = "unknown"
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class SecurityGateResult:
    """Result produced by shadow-mode security gate evaluation.

    ``accepted`` reflects whether the entry passed all security checks.
    In shadow mode this is informational only — the entry is never rejected.
    ``security_metadata`` carries the computed metadata to attach.
    ``diagnostics`` contains all emitted diagnostics in deterministic order.
    """

    accepted: bool
    security_metadata: AdmissionSecurityMetadata
    diagnostics: tuple[SecurityGateDiagnostic, ...]

    def as_dict(self) -> dict[str, Any]:
        return {
            "accepted": self.accepted,
            "security_metadata": self.security_metadata.canonical_payload(),
            "diagnostics": [_diag_to_dict(d) for d in self.diagnostics],
        }


@dataclass(frozen=True)
class LoaderSecurityGateResult:
    """Result produced by authoritative loader admission security gating."""

    accepted: bool
    trust_class: LoaderTrustClass
    enforcement_action: LoaderEnforcementAction
    security_metadata: AdmissionSecurityMetadata
    diagnostics: tuple[SecurityGateDiagnostic, ...]

    def as_dict(self) -> dict[str, Any]:
        return {
            "accepted": self.accepted,
            "trust_class": self.trust_class.value,
            "enforcement_action": self.enforcement_action.value,
            "security_metadata": self.security_metadata.canonical_payload(),
            "diagnostics": [_diag_to_dict(d) for d in self.diagnostics],
        }


# ---------------------------------------------------------------------------
# Core shadow gate evaluation
# ---------------------------------------------------------------------------

_TRUSTED_SOURCE_TYPES: frozenset[str] = frozenset({"stdlib"})
_AUTHORIZED_SOURCE_TYPES: frozenset[str] = frozenset(
    {"entry_point", "plugin", "workspace", "scena", "admission", "loader"}
)
_GUEST_SOURCE_TYPES: frozenset[str] = frozenset({"shim", "legacy_shim", "compat_shim"})

_VALID_TRUST_LEVELS: frozenset[str] = frozenset(
    {level.value for level in SecurityTrustLevel}
)
_VALID_SIGNATURE_STATUSES: frozenset[str] = frozenset(
    {s.value for s in SecuritySignatureStatus}
)
_VALID_TAMPER_STATUSES: frozenset[str] = frozenset(
    {s.value for s in SecurityTamperStatus}
)

_AUTHORITATIVE_ALLOWED_SOURCES: frozenset[str] = frozenset(
    {
        "stdlib",
        "workspace",
        "entry_point",
        "plugin",
        "scena",
        "discovery",
        "loader",
        "registry_provider",
    }
)

# PC-4 reconciliation (determination V-C3/U-4): the trusted-authority allowlist
# tokens are declared legacy-bootstrap designations (chorais.designation) — the
# allowlist is a legacy runtime bootstrap construct, NOT an Authority Domain and
# NOT a trust authority. Designation grants nothing: this gate's X.8.4.1 trust
# classification predicate is unchanged; only the token set's declared source is
# aligned. Trust classification outcomes are byte-identical (REAL-CHO-04).
# Non-widening is asserted at the designation layer: this frozenset cannot grow
# except by an explicit Authority act recorded there.
_AUTHORITATIVE_TRUSTED_AUTHORITIES: frozenset[str] = LEGACY_BOOTSTRAP_DESIGNATION_TOKENS

_AUTHORITATIVE_GUEST_AUTHORITIES: frozenset[str] = frozenset(
    {"guest-ca", "external-ca", "third-party-ca"}
)

_SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")


def evaluate_security_shadow(
    entry_id: str,
    category: str,
    *,
    source_type: str = "unknown",
    source_uri: Optional[str] = None,
    admission_mechanism: str = "unknown",
    loader_layer: str = "unknown",
    provenance: Optional[Mapping[str, Any]] = None,
    signature_override: Optional[str] = None,
    tamper_override: Optional[str] = None,
    federation_trust_anchor: Optional[str] = None,
) -> SecurityGateResult:
    """Compatibility wrapper for G-S1 shadow-API remediation.

    Shadow callers are redirected to the canonical security evaluator.
    """

    return evaluate_security_canonical(
        entry_id,
        category,
        source_type=source_type,
        source_uri=source_uri,
        admission_mechanism=admission_mechanism,
        loader_layer=loader_layer,
        provenance=provenance,
        signature_override=signature_override,
        tamper_override=tamper_override,
        federation_trust_anchor=federation_trust_anchor,
    )


def evaluate_security_canonical(
    entry_id: str,
    category: str,
    *,
    source_type: str = "unknown",
    source_uri: Optional[str] = None,
    admission_mechanism: str = "unknown",
    loader_layer: str = "unknown",
    provenance: Optional[Mapping[str, Any]] = None,
    signature_override: Optional[str] = None,
    tamper_override: Optional[str] = None,
    federation_trust_anchor: Optional[str] = None,
    governanceMetadata: Optional[Mapping[str, Any]] = None,
) -> SecurityGateResult:
    """G-S1 shadow-API remediation canonical security evaluation.

    Structural validation only:
    - explicit source/signature/tamper classification
    - deterministic diagnostics
    - no default governance synthesis and no enforcement coupling
    """

    diagnostics: list[SecurityGateDiagnostic] = []

    if governanceMetadata is not None and not isinstance(governanceMetadata, Mapping):
        diagnostics.append(
            _diag(
                code="X7400",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="governanceMetadata must be a mapping when provided",
                source_type=source_type,
            )
        )

    normalized_source = (source_type or "").strip().lower() or "unknown"
    trust_level, trust_reason = _classify_trust_level(
        normalized_source,
        entry_id,
        category,
        diagnostics,
    )
    signature_status = _classify_signature_status(
        normalized_source,
        entry_id,
        category,
        provenance,
        signature_override,
        diagnostics,
    )
    tamper_status = _classify_tamper_status(
        entry_id,
        category,
        provenance,
        tamper_override,
        diagnostics,
    )

    if normalized_source in _GUEST_SOURCE_TYPES:
        diagnostics.append(
            _diag(
                code="X7404",
                severity="warning",
                category=category,
                entry_name=entry_id,
                message=(
                    f"Entry '{entry_id}' originates from shim path '{source_type}'; "
                    "shim-originated entries carry GUEST trust and are subject to "
                    "lifecycle enforcement in X.7.7."
                ),
                source_type=source_type,
                details={
                    "shim_source_type": source_type,
                    "lifecycle_stage": "canonical_warning",
                    "enforcement_ticket": "X.7.7",
                },
            )
        )

    if not admission_mechanism or admission_mechanism == "unknown":
        diagnostics.append(
            _diag(
                code="X7410",
                severity="info",
                category=category,
                entry_name=entry_id,
                message=(
                    f"Entry '{entry_id}' has no admission mechanism recorded; "
                    "governance logs may be incomplete."
                ),
                source_type=source_type,
            )
        )

    metadata = AdmissionSecurityMetadata(
        trust_level=trust_level,
        trust_reason=trust_reason,
        signature_status=signature_status,
        signature_algorithm=None,
        tamper_status=tamper_status,
        source_type=source_type,
        admission_mechanism=admission_mechanism,
        loader_layer=loader_layer,
        federation_trust_anchor=federation_trust_anchor,
    )

    accepted = (
        tamper_status != SecurityTamperStatus.DETECTED
        and signature_status != SecuritySignatureStatus.INVALID
    )
    return SecurityGateResult(
        accepted=accepted,
        security_metadata=metadata,
        diagnostics=tuple(_sorted_diagnostics(diagnostics)),
    )


def run_loader_admission_security_gate_authoritative(
    entry_id: str,
    category: str,
    *,
    payload: Mapping[str, Any],
    provenance: Optional[Mapping[str, Any]] = None,
) -> LoaderSecurityGateResult:
    """Authoritative loader admission security gate (X.8.4.1).

    Phase 2 compatibility behavior:
    - Full authoritative loader envelopes use strict fail-closed X841x checks.
    - Minimal shadow-style payloads (X.7.4 callers) are evaluated using
      canonical X740x shadow semantics while preserving this return shape.
    """

    if not _is_authoritative_loader_envelope(payload):
        return _run_loader_gate_shadow_compat(
            entry_id=entry_id,
            category=category,
            payload=payload,
            provenance=provenance,
        )

    source_type = _normalize_source_type(payload, provenance)
    admission_mechanism = str(payload.get("admission_mechanism") or "unknown")
    loader_layer = str(payload.get("loader_layer") or "authoritative_loader_gate")

    diagnostics: list[SecurityGateDiagnostic] = []

    signature_status = str(payload.get("signature_status") or "").strip().lower()
    if signature_status in {"signed", "verified"}:
        signature_status = SecuritySignatureStatus.VERIFIED.value
    elif signature_status in {"failed"}:
        signature_status = SecuritySignatureStatus.INVALID.value

    signature_revoked = bool(payload.get("signature_revoked", False))
    signature_expired = bool(payload.get("signature_expired", False))
    authority = str(payload.get("signature_authority") or "").strip().lower()

    metadata_payload = payload.get("metadata")
    metadata_valid = (
        isinstance(metadata_payload, Mapping)
        and bool(metadata_payload)
        and bool(str(metadata_payload.get("entry_point") or "").strip())
    )
    provenance_chain = payload.get("provenance_chain")
    provenance_present = isinstance(provenance_chain, list) and len(provenance_chain) > 0
    source_valid = source_type in _AUTHORITATIVE_ALLOWED_SOURCES

    if signature_status in {"", SecuritySignatureStatus.MISSING.value, SecuritySignatureStatus.UNVERIFIED.value}:
        diagnostics.append(
            _diag(
                code="X8412",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="Missing or unverified loader signature",
                source_type=source_type,
            )
        )
    if (
        signature_status == SecuritySignatureStatus.INVALID.value
        or signature_revoked
        or signature_expired
    ):
        diagnostics.append(
            _diag(
                code="X8413",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="Loader signature is invalid, revoked, or expired",
                source_type=source_type,
            )
        )
    if not metadata_valid:
        diagnostics.append(
            _diag(
                code="X8414",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="Malformed loader metadata payload",
                source_type=source_type,
            )
        )
    if not provenance_present:
        diagnostics.append(
            _diag(
                code="X8415",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="Missing provenance chain for authoritative loader gating",
                source_type=source_type,
            )
        )

    trust_class = _classify_authoritative_trust(
        source_valid=source_valid,
        signature_status=signature_status,
        signature_revoked=signature_revoked,
        signature_expired=signature_expired,
        provenance_present=provenance_present,
        metadata_valid=metadata_valid,
        authority=authority,
    )

    if trust_class == LoaderTrustClass.GUEST:
        diagnostics.append(
            _diag(
                code="X8416",
                severity="warning",
                category=category,
                entry_name=entry_id,
                message="Loader accepted as guest authority with warning",
                source_type=source_type,
                # loader-gate E-cluster remediation: guest authorities are explicit and warning-only.
                details={"signature_authority": authority or "<empty>"},
            )
        )

    admission_result = run_admission_gate_with_decision_log(
        call_site="loader",
        category=category,
        entry_name=entry_id,
        metadata=metadata_payload if isinstance(metadata_payload, Mapping) else {},
        extra_context={
            "source_type": source_type,
        },
    )
    if not admission_result.allowed:
        primary = (
            dict(admission_result.diagnostics[0])
            if admission_result.diagnostics and isinstance(admission_result.diagnostics[0], Mapping)
            else {}
        )
        diagnostics.append(
            _diag(
                code=admission_result.enforcement_code,
                severity="error",
                category=category,
                entry_name=entry_id,
                message=str(primary.get("message") or admission_result.reason),
                source_type=source_type,
                details={
                    "admission_diagnostic": primary,
                    "admission_diagnostics": list(admission_result.diagnostics),
                },
            )
        )

    action = _enforcement_for_classification(trust_class)
    accepted = action in {LoaderEnforcementAction.ACCEPT, LoaderEnforcementAction.WARN}
    if not admission_result.allowed:
        action = LoaderEnforcementAction.BLOCK
        accepted = False

    trust_level = (
        SecurityTrustLevel.TRUSTED
        if trust_class == LoaderTrustClass.TRUSTED
        else SecurityTrustLevel.GUEST
        if trust_class == LoaderTrustClass.GUEST
        else SecurityTrustLevel.UNTRUSTED
    )
    metadata = AdmissionSecurityMetadata(
        trust_level=trust_level,
        trust_reason=f"authoritative:{trust_class.value}",
        signature_status=_signature_status_to_enum(signature_status),
        signature_algorithm=None,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type=source_type,
        admission_mechanism=admission_mechanism,
        loader_layer=loader_layer,
        federation_trust_anchor=authority or None,
    )

    return LoaderSecurityGateResult(
        accepted=accepted,
        trust_class=trust_class,
        enforcement_action=action,
        security_metadata=metadata,
        diagnostics=tuple(_sorted_diagnostics(diagnostics)),
    )


def _is_authoritative_loader_envelope(payload: Mapping[str, Any]) -> bool:
    return all(
        key in payload
        for key in (
            "metadata",
            "provenance_chain",
            "signature_status",
            "signature_authority",
        )
    )


def _run_loader_gate_shadow_compat(
    *,
    entry_id: str,
    category: str,
    payload: Mapping[str, Any],
    provenance: Optional[Mapping[str, Any]],
) -> LoaderSecurityGateResult:
    source_type = _normalize_source_type(payload, provenance)
    admission_mechanism = str(payload.get("admission_mechanism") or "unknown")
    loader_layer = str(payload.get("loader_layer") or "authoritative_loader_gate")

    signature_override = str(payload.get("signature_status") or "").strip().lower() or None
    tamper_override = str(payload.get("tamper_override") or "").strip().lower() or None

    shadow = evaluate_security_canonical(
        entry_id,
        category,
        source_type=source_type,
        source_uri=str((provenance or {}).get("source_uri") or "") or None,
        admission_mechanism=admission_mechanism,
        loader_layer=loader_layer,
        provenance=provenance,
        signature_override=signature_override,
        tamper_override=tamper_override,
        federation_trust_anchor=str(payload.get("signature_authority") or "") or None,
    )

    trust_class = {
        SecurityTrustLevel.TRUSTED: LoaderTrustClass.TRUSTED,
        SecurityTrustLevel.AUTHORIZED: LoaderTrustClass.AUTHORIZED,
        SecurityTrustLevel.GUEST: LoaderTrustClass.GUEST,
        SecurityTrustLevel.UNTRUSTED: LoaderTrustClass.UNTRUSTED,
    }.get(shadow.security_metadata.trust_level, LoaderTrustClass.UNKNOWN)

    action = LoaderEnforcementAction.ACCEPT if shadow.accepted else LoaderEnforcementAction.BLOCK
    return LoaderSecurityGateResult(
        accepted=shadow.accepted,
        trust_class=trust_class,
        enforcement_action=action,
        security_metadata=shadow.security_metadata,
        diagnostics=shadow.diagnostics,
    )


def _normalize_source_type(payload: Mapping[str, Any], provenance: Optional[Mapping[str, Any]]) -> str:
    candidate = (
        str(payload.get("source_type") or "").strip().lower()
        or str((provenance or {}).get("source_type") or "").strip().lower()
        or str((provenance or {}).get("source") or "").strip().lower()
        or "unknown"
    )
    return candidate


def _classify_authoritative_trust(
    *,
    source_valid: bool,
    signature_status: str,
    signature_revoked: bool,
    signature_expired: bool,
    provenance_present: bool,
    metadata_valid: bool,
    authority: str,
) -> LoaderTrustClass:
    missing_prereqs = (
        not source_valid
        or signature_status in {"", SecuritySignatureStatus.MISSING.value, SecuritySignatureStatus.UNVERIFIED.value}
        or not provenance_present
        or not metadata_valid
    )
    if missing_prereqs:
        return LoaderTrustClass.UNKNOWN

    if (
        signature_status == SecuritySignatureStatus.INVALID.value
        or signature_revoked
        or signature_expired
    ):
        return LoaderTrustClass.UNTRUSTED

    if authority in _AUTHORITATIVE_TRUSTED_AUTHORITIES:
        return LoaderTrustClass.TRUSTED
    if authority in _AUTHORITATIVE_GUEST_AUTHORITIES:
        return LoaderTrustClass.GUEST

    return LoaderTrustClass.UNTRUSTED


def _enforcement_for_classification(classification: LoaderTrustClass) -> LoaderEnforcementAction:
    if classification == LoaderTrustClass.TRUSTED:
        return LoaderEnforcementAction.ACCEPT
    if classification == LoaderTrustClass.AUTHORIZED:
        return LoaderEnforcementAction.ACCEPT
    if classification == LoaderTrustClass.GUEST:
        return LoaderEnforcementAction.WARN
    if classification == LoaderTrustClass.UNTRUSTED:
        return LoaderEnforcementAction.BLOCK
    return LoaderEnforcementAction.FAIL_CLOSED


def _signature_status_to_enum(status: str) -> SecuritySignatureStatus:
    normalized = status.strip().lower()
    if normalized == SecuritySignatureStatus.VERIFIED.value:
        return SecuritySignatureStatus.VERIFIED
    if normalized == SecuritySignatureStatus.INVALID.value:
        return SecuritySignatureStatus.INVALID
    if normalized == SecuritySignatureStatus.UNVERIFIED.value:
        return SecuritySignatureStatus.UNVERIFIED
    return SecuritySignatureStatus.MISSING


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def validate_security_metadata_shadow(
    metadata: AdmissionSecurityMetadata | dict[str, Any],
    entry_id: str,
    category: str = "unknown",
) -> list[SecurityGateDiagnostic]:
    """Compatibility wrapper for G-S1 shadow-API remediation."""

    return validate_security_metadata_canonical(metadata, entry_id, category)


def validate_security_metadata_canonical(
    metadata: AdmissionSecurityMetadata | dict[str, Any] | None,
    entry_id: str,
    category: str = "unknown",
) -> list[SecurityGateDiagnostic]:
    """G-S1 shadow-API remediation canonical security metadata validation."""

    diagnostics: list[SecurityGateDiagnostic] = []

    if metadata is None:
        return [
            _diag(
                code="X7400",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="security metadata is required",
            )
        ]

    payload: dict[str, Any]
    if isinstance(metadata, AdmissionSecurityMetadata):
        payload = metadata.canonical_payload()
    elif isinstance(metadata, Mapping):
        payload = dict(metadata)
    else:
        return [
            _diag(
                code="X7400",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="security metadata must be a mapping or AdmissionSecurityMetadata",
            )
        ]

    trust_level = str(payload.get("trust_level") or "").strip().lower()
    if trust_level not in _VALID_TRUST_LEVELS:
        diagnostics.append(
            _diag(
                code="X7407",
                severity="error",
                category=category,
                entry_name=entry_id,
                message=f"Invalid trust_level '{trust_level or '<empty>'}'",
            )
        )

    signature_status = str(payload.get("signature_status") or "").strip().lower()
    if signature_status not in _VALID_SIGNATURE_STATUSES:
        diagnostics.append(
            _diag(
                code="X7408",
                severity="error",
                category=category,
                entry_name=entry_id,
                message=f"Invalid signature_status '{signature_status or '<empty>'}'",
            )
        )

    tamper_status = str(payload.get("tamper_status") or "").strip().lower()
    if tamper_status not in _VALID_TAMPER_STATUSES:
        diagnostics.append(
            _diag(
                code="X7408",
                severity="error",
                category=category,
                entry_name=entry_id,
                message=f"Invalid tamper_status '{tamper_status or '<empty>'}'",
            )
        )
    elif tamper_status == SecurityTamperStatus.DETECTED.value:
        diagnostics.append(
            _diag(
                code="X7403",
                severity="error",
                category=category,
                entry_name=entry_id,
                message=(
                    f"Entry '{entry_id}' has tamper_status=DETECTED; "
                    "entry MUST NOT be used in authoritative mode."
                ),
                details={"hard_block": True},
            )
        )

    source_type = str(payload.get("source_type") or "").strip().lower()
    if not source_type:
        diagnostics.append(
            _diag(
                code="X7409",
                severity="error",
                category=category,
                entry_name=entry_id,
                message="source_type must be non-empty",
            )
        )

    return _sorted_diagnostics(diagnostics)


# ---------------------------------------------------------------------------
# Metadata construction helpers
# ---------------------------------------------------------------------------


def build_shim_security_metadata(
    shim_name: str,
    *,
    shim_source_type: str = "shim",
    loader_layer: str = "compat_shim",
) -> AdmissionSecurityMetadata:
    """Build canonical security metadata for shim-originated registry entries.

    Shim entries always receive GUEST trust and MISSING signature, per the
    shim lifecycle contract (X.7.7).
    """
    return AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.GUEST,
        trust_reason=f"shim_originated:{shim_name}",
        signature_status=SecuritySignatureStatus.MISSING,
        signature_algorithm=None,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type=shim_source_type,
        admission_mechanism="shim_coercion",
        loader_layer=loader_layer,
        federation_trust_anchor=None,
    )


def build_stdlib_security_metadata(
    entry_id: str,
    *,
    loader_layer: str = "stdlib_loader",
) -> AdmissionSecurityMetadata:
    """Build canonical security metadata for standard-library entries.

    Stdlib entries always receive TRUSTED trust (first-party, hardened).
    Unsigned stdlib is accepted — signature verification is a build-time concern.
    """
    return AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.TRUSTED,
        trust_reason=f"stdlib_first_party:{entry_id}",
        signature_status=SecuritySignatureStatus.MISSING,
        signature_algorithm=None,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="stdlib",
        admission_mechanism="stdlib_ingestion",
        loader_layer=loader_layer,
        federation_trust_anchor=None,
    )


def build_plugin_security_metadata(
    entry_id: str,
    group: str,
    *,
    loader_layer: str = "entry_point_scan",
) -> AdmissionSecurityMetadata:
    """Build canonical security metadata for plugin/entry-point entries.

    Plugins receive AUTHORIZED trust. Missing signatures produce X7402 diagnostics
    at evaluation time but are accepted in shadow mode.
    """
    return AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        trust_reason=f"plugin_entry_point:{group}:{entry_id}",
        signature_status=SecuritySignatureStatus.MISSING,
        signature_algorithm=None,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="entry_point",
        admission_mechanism="entry_point_scan",
        loader_layer=loader_layer,
        federation_trust_anchor=None,
    )


def merge_security_metadata(
    base: AdmissionSecurityMetadata,
    overlay: AdmissionSecurityMetadata,
) -> AdmissionSecurityMetadata:
    """Merge security metadata for overlay/effective-IR construction.

    Overlay trust level wins unless it would be an elevation (guest cannot
    become trusted via overlay — trust can only go sideways or down).
    Tamper status takes the worst observed value.
    """
    _TRUST_RANK = {
        SecurityTrustLevel.TRUSTED: 3,
        SecurityTrustLevel.AUTHORIZED: 2,
        SecurityTrustLevel.GUEST: 1,
        SecurityTrustLevel.UNTRUSTED: 0,
    }

    base_rank = _TRUST_RANK.get(base.trust_level, 0)
    overlay_rank = _TRUST_RANK.get(overlay.trust_level, 0)

    # Overlay cannot elevate trust above base
    merged_trust = overlay.trust_level if overlay_rank <= base_rank else base.trust_level

    _TAMPER_RANK = {
        SecurityTamperStatus.CLEAR: 0,
        SecurityTamperStatus.SUSPECTED: 1,
        SecurityTamperStatus.DETECTED: 2,
    }
    merged_tamper = (
        overlay.tamper_status
        if _TAMPER_RANK.get(overlay.tamper_status, 0) >= _TAMPER_RANK.get(base.tamper_status, 0)
        else base.tamper_status
    )

    # Signature: prefer verified, then base
    merged_sig = (
        SecuritySignatureStatus.VERIFIED
        if SecuritySignatureStatus.VERIFIED in (base.signature_status, overlay.signature_status)
        else base.signature_status
    )

    return AdmissionSecurityMetadata(
        trust_level=merged_trust,
        trust_reason=overlay.trust_reason or base.trust_reason,
        signature_status=merged_sig,
        signature_algorithm=overlay.signature_algorithm or base.signature_algorithm,
        tamper_status=merged_tamper,
        source_type=overlay.source_type if overlay.source_type != "unknown" else base.source_type,
        admission_mechanism=overlay.admission_mechanism
        if overlay.admission_mechanism != "unknown"
        else base.admission_mechanism,
        loader_layer=overlay.loader_layer if overlay.loader_layer != "unknown" else base.loader_layer,
        federation_trust_anchor=overlay.federation_trust_anchor or base.federation_trust_anchor,
    )


# ---------------------------------------------------------------------------
# Attachment and recording
# ---------------------------------------------------------------------------


def attach_security_metadata(
    target: Any,
    metadata: AdmissionSecurityMetadata,
    *,
    key: str = "security_metadata",
) -> None:
    """Attach ``AdmissionSecurityMetadata`` to a dict or object in-place.

    If *target* is a ``MutableMapping``, stores the canonical payload under
    *key*. If *target* has a ``metadata_extensions`` dict attribute, merges
    the payload there. Otherwise, attempts ``setattr``.
    """
    payload = metadata.canonical_payload()

    if isinstance(target, MutableMapping):
        target[key] = payload
        return

    extensions = getattr(target, "metadata_extensions", None)
    if isinstance(extensions, dict):
        extensions[key] = payload
        return

    try:
        object.__setattr__(target, key, payload)
    except (AttributeError, TypeError):
        pass


def record_security_diagnostics(
    target: Any,
    diagnostics: list[SecurityGateDiagnostic],
    *,
    collection_attr: str = "security_diagnostics",
) -> None:
    """Record security diagnostics onto a dict or object.

    Diagnostics are normalized to dicts, merged with any existing diagnostics,
    and sorted deterministically by (category, entry_name, code).
    """
    if not diagnostics:
        return

    normalized = [_diag_to_dict(d) for d in _sorted_diagnostics(diagnostics)]

    if isinstance(target, MutableMapping):
        bucket = target.setdefault(collection_attr, [])
        if isinstance(bucket, list):
            bucket.extend(normalized)
            bucket.sort(
                key=lambda item: (
                    item.get("category", ""),
                    item.get("entry_name", ""),
                    item.get("code", ""),
                )
            )
        return

    bucket = getattr(target, collection_attr, None)
    if isinstance(bucket, list):
        bucket.extend(normalized)
        bucket.sort(
            key=lambda item: (
                item.get("category", ""),
                item.get("entry_name", ""),
                item.get("code", ""),
            )
        )


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _classify_trust_level(
    normalized_source: str,
    entry_id: str,
    category: str,
    diagnostics: list[SecurityGateDiagnostic],
) -> tuple[SecurityTrustLevel, Optional[str]]:
    if normalized_source in _TRUSTED_SOURCE_TYPES:
        return SecurityTrustLevel.TRUSTED, f"first_party_stdlib:{entry_id}"
    if normalized_source in _AUTHORIZED_SOURCE_TYPES:
        return SecurityTrustLevel.AUTHORIZED, f"authorized_{normalized_source}:{entry_id}"
    if normalized_source in _GUEST_SOURCE_TYPES:
        return SecurityTrustLevel.GUEST, f"shim_originated:{entry_id}"
    # Unknown/empty → UNTRUSTED
    diagnostics.append(
        _diag(
            code="X7401",
            severity="warning",
            category=category,
            entry_name=entry_id,
            message=(
                f"Entry '{entry_id}' has unrecognized source_type '{normalized_source}'; "
                "classified as UNTRUSTED. Register a known source_type for X.8 compliance."
            ),
            source_type=normalized_source,
            details={"unrecognized_source_type": normalized_source},
        )
    )
    return SecurityTrustLevel.UNTRUSTED, f"unknown_source_type:{normalized_source}"


def _classify_signature_status(
    normalized_source: str,
    entry_id: str,
    category: str,
    provenance: Optional[Mapping[str, Any]],
    override: Optional[str],
    diagnostics: list[SecurityGateDiagnostic],
) -> SecuritySignatureStatus:
    if override is not None:
        raw = override.lower()
        try:
            return SecuritySignatureStatus(raw)
        except ValueError:
            pass

    if provenance:
        raw_sig = (provenance.get("signature_status") or "").upper()
        if raw_sig == "SIGNED":
            return SecuritySignatureStatus.VERIFIED
        if raw_sig in ("FAILED", "INVALID"):
            diagnostics.append(
                _diag(
                    code="X7402",
                    severity="error",
                    category=category,
                    entry_name=entry_id,
                    message=(
                        f"Entry '{entry_id}' has signature_status={raw_sig}; "
                        "signature verification failed."
                    ),
                    source_type=normalized_source,
                )
            )
            return SecuritySignatureStatus.INVALID

    # Missing signature: warn only for plugin/entry_point sources
    if normalized_source in {"entry_point", "plugin"}:
        diagnostics.append(
            _diag(
                code="X7402",
                severity="warning",
                category=category,
                entry_name=entry_id,
                message=(
                    f"Entry '{entry_id}' from source '{normalized_source}' has no "
                    "signature. Unsigned plugins will be rejected in X.8 enforcement."
                ),
                source_type=normalized_source,
                details={"enforcement_ticket": "X.8"},
            )
        )
    return SecuritySignatureStatus.MISSING


def _classify_tamper_status(
    entry_id: str,
    category: str,
    provenance: Optional[Mapping[str, Any]],
    override: Optional[str],
    diagnostics: list[SecurityGateDiagnostic],
) -> SecurityTamperStatus:
    if override is not None:
        raw = override.lower()
        try:
            return SecurityTamperStatus(raw)
        except ValueError:
            pass

    if provenance:
        raw_tamper = (provenance.get("tamper_status") or "").upper()
        if raw_tamper == "DETECTED":
            diagnostics.append(
                _diag(
                    code="X7403",
                    severity="error",
                    category=category,
                    entry_name=entry_id,
                    message=(
                        f"Entry '{entry_id}' has tamper_status=DETECTED; "
                        "entry MUST NOT be used in authoritative mode."
                    ),
                    source_type="unknown",
                    details={"hard_block": True},
                )
            )
            return SecurityTamperStatus.DETECTED
        if raw_tamper in ("SUSPECTED", "UNKNOWN"):
            diagnostics.append(
                _diag(
                    code="X7403",
                    severity="warning",
                    category=category,
                    entry_name=entry_id,
                    message=(
                        f"Entry '{entry_id}' has tamper_status={raw_tamper}; "
                        "investigate before X.8 enforcement."
                    ),
                    source_type="unknown",
                )
            )
            return SecurityTamperStatus.SUSPECTED

    return SecurityTamperStatus.CLEAR


def _sorted_diagnostics(
    diagnostics: list[SecurityGateDiagnostic],
) -> list[SecurityGateDiagnostic]:
    return sorted(diagnostics, key=lambda d: (d.category, d.entry_name, d.code))


def sorted_diagnostics(
    diagnostics: list[SecurityGateDiagnostic],
) -> list[SecurityGateDiagnostic]:
    """Public alias for deterministic diagnostic ordering."""
    return _sorted_diagnostics(diagnostics)


def _diag(
    *,
    code: str,
    severity: str,
    category: str,
    entry_name: str,
    message: str,
    source_type: str = "unknown",
    details: Optional[dict[str, Any]] = None,
) -> SecurityGateDiagnostic:
    return SecurityGateDiagnostic(
        code=code,
        severity=severity,
        category=category,
        entry_name=entry_name,
        message=message,
        source_type=source_type,
        details=details or {},
    )


def _diag_to_dict(d: SecurityGateDiagnostic) -> dict[str, Any]:
    return {
        "code": d.code,
        "severity": d.severity,
        "category": d.category,
        "entry_name": d.entry_name,
        "message": d.message,
        "source_type": d.source_type,
        "details": dict(d.details),
    }


__all__ = [
    "SecurityTrustLevel",
    "SecuritySignatureStatus",
    "SecurityTamperStatus",
    "AdmissionSecurityMetadata",
    "SecurityGateDiagnostic",
    "SecurityGateResult",
    "evaluate_security_canonical",
    "evaluate_security_shadow",
    "validate_security_metadata_canonical",
    "validate_security_metadata_shadow",
    "attach_security_metadata",
    "record_security_diagnostics",
    "build_shim_security_metadata",
    "build_stdlib_security_metadata",
    "build_plugin_security_metadata",
    "merge_security_metadata",
    "sorted_diagnostics",
]
