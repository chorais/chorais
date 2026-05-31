"""Loader/Discovery Security Gate Contract (X.6.3).

Defines canonical security metadata schema, verification interfaces,
and deterministic multi-stage security gate semantics for registry loading.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional, Protocol

from chorais.runtime.replay_contract import canonical_hash as replay_canonical_hash
from chorais.runtime.replay_contract import canonical_json


class RegistrySignatureStatus(str, Enum):
    """Signature verification status for loader/discovery gate."""

    MISSING = "missing"
    VERIFIED = "verified"
    INVALID = "invalid"
    UNVERIFIED = "unverified"


class RegistryTamperStatus(str, Enum):
    """Tamper state for loader/discovery gate."""

    CLEAR = "clear"
    SUSPECTED = "suspected"
    DETECTED = "detected"


class RegistryTrustLevel(str, Enum):
    """Canonical trust levels used by security gate policy."""

    TRUSTED = "trusted"
    AUTHORIZED = "authorized"
    GUEST = "guest"
    UNTRUSTED = "untrusted"


class RegistryVerificationStage(str, Enum):
    """Canonical verification stage taxonomy."""

    SIGNATURE = "signature_verification"
    TAMPER = "tamper_detection"
    PROVENANCE = "provenance_validation"
    TRUST = "trust_evaluation"
    VERSION = "version_compatibility_validation"
    GOVERNANCE = "governance_metadata_validation"
    PRECEDENCE = "precedence_override_validation"
    SHIM = "shim_boundary_validation"


@dataclass(frozen=True)
class RegistryVerificationContext:
    """Context describing where and why verification happened."""

    environment: str = "loader_discovery"
    request_id: Optional[str] = None
    actor: Optional[str] = None
    source: Optional[str] = None
    discovery_group: Optional[str] = None
    extras: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class VerificationChainLink:
    """Append-only stage result for deterministic verification audit trails."""

    stage: RegistryVerificationStage
    accepted: bool
    reason: Optional[str] = None
    at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True)
class RegistrySecurityMetadata:
    """Canonical security metadata attached to verified registry entries."""

    signature_status: RegistrySignatureStatus = RegistrySignatureStatus.MISSING
    signature_algorithm: Optional[str] = None
    signature_timestamp: Optional[datetime] = None
    certificate_chain: tuple[str, ...] = field(default_factory=tuple)
    tamper_status: RegistryTamperStatus = RegistryTamperStatus.CLEAR
    tamper_hash: Optional[str] = None
    trust_level: RegistryTrustLevel = RegistryTrustLevel.AUTHORIZED
    trust_reason: Optional[str] = None
    verification_timestamp: Optional[datetime] = None
    verification_context: RegistryVerificationContext = field(
        default_factory=RegistryVerificationContext
    )
    verification_chain: tuple[VerificationChainLink, ...] = field(default_factory=tuple)

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["signature_timestamp"] = _canonical_timestamp(self.signature_timestamp)
        payload["verification_timestamp"] = _canonical_timestamp(self.verification_timestamp)
        payload["verification_chain"] = [
            {
                "stage": link.stage.value,
                "accepted": link.accepted,
                "reason": link.reason,
                "at": _canonical_timestamp(link.at),
            }
            for link in self.verification_chain
        ]
        return _normalize(payload)

    def canonical_serialization(self) -> str:
        return canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return replay_canonical_hash(self.canonical_payload())


@dataclass(frozen=True)
class UnsignedEntryMigrationPolicy:
    """Explicit migration boundary for unsigned legacy entries."""

    allow_unsigned_legacy: bool = True
    required_marker: str = "x6.3_unsigned_legacy_migration"


@dataclass(frozen=True)
class RegistrySecurityGateInput:
    """Security gate input payload at loader/discovery boundary."""

    entry_id: str
    manifest_hash: Optional[str]
    payload: Mapping[str, Any] = field(default_factory=dict)
    provenance: Mapping[str, Any] = field(default_factory=dict)
    version_metadata: Mapping[str, Any] = field(default_factory=dict)
    governance_metadata: Mapping[str, Any] = field(default_factory=dict)
    precedence_metadata: Mapping[str, Any] = field(default_factory=dict)
    shim_metadata: Mapping[str, Any] = field(default_factory=dict)
    security_metadata: RegistrySecurityMetadata = field(default_factory=RegistrySecurityMetadata)


@dataclass(frozen=True)
class RegistrySecurityGateResult:
    """Deterministic security gate result."""

    accepted: bool
    rejection_reason: Optional[str] = None
    security_metadata: RegistrySecurityMetadata = field(default_factory=RegistrySecurityMetadata)
    warnings: tuple[str, ...] = field(default_factory=tuple)


class RegistrySecurityError(Exception):
    """Base error for security gate contract violations."""

    error_code: str = "REGISTRY_SECURITY_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class SignatureFailureError(RegistrySecurityError):
    error_code = "SIGNATURE_FAILURE"


class TamperDetectionFailureError(RegistrySecurityError):
    error_code = "TAMPER_DETECTION_FAILURE"


class TrustViolationError(RegistrySecurityError):
    error_code = "TRUST_VIOLATION"


class ProvenanceViolationError(RegistrySecurityError):
    error_code = "PROVENANCE_VIOLATION"


class VersionCompatibilityViolationError(RegistrySecurityError):
    error_code = "VERSION_COMPATIBILITY_VIOLATION"


class GovernanceMetadataViolationError(RegistrySecurityError):
    error_code = "GOVERNANCE_METADATA_VIOLATION"


class PrecedenceOverrideViolationError(RegistrySecurityError):
    error_code = "PRECEDENCE_OVERRIDE_VIOLATION"


class ShimBypassAttemptError(RegistrySecurityError):
    error_code = "SHIM_BYPASS_ATTEMPT"


class SignatureVerifier(Protocol):
    def verify_signature(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str], RegistrySignatureStatus]:
        ...


class TamperDetector(Protocol):
    def detect_tamper(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str], RegistryTamperStatus, Optional[str]]:
        ...


class ProvenanceValidator(Protocol):
    def validate_provenance(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str]]:
        ...


class TrustEvaluator(Protocol):
    def evaluate_trust(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str], RegistryTrustLevel, Optional[str]]:
        ...


class VersionCompatibilityValidator(Protocol):
    def validate_version_compatibility(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceMetadataValidator(Protocol):
    def validate_governance_metadata(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str]]:
        ...


class PrecedenceOverrideValidator(Protocol):
    def validate_precedence_override(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str]]:
        ...


class ShimBoundaryValidator(Protocol):
    def validate_shim_boundary(
        self,
        gate_input: RegistrySecurityGateInput,
    ) -> tuple[bool, Optional[str]]:
        ...


def run_loader_discovery_security_gate(
    *,
    gate_input: RegistrySecurityGateInput,
    signature_verifier: SignatureVerifier,
    tamper_detector: TamperDetector,
    provenance_validator: ProvenanceValidator,
    trust_evaluator: TrustEvaluator,
    version_validator: VersionCompatibilityValidator,
    governance_validator: GovernanceMetadataValidator,
    precedence_validator: PrecedenceOverrideValidator,
    shim_validator: ShimBoundaryValidator,
    unsigned_migration_policy: UnsignedEntryMigrationPolicy = UnsignedEntryMigrationPolicy(),
) -> RegistrySecurityGateResult:
    """Run canonical 8-stage security verification pipeline deterministically."""

    chain: list[VerificationChainLink] = []
    warnings: list[str] = []

    accepted, reason, signature_status = signature_verifier.verify_signature(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.SIGNATURE,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        if (
            signature_status == RegistrySignatureStatus.MISSING
            and unsigned_migration_policy.allow_unsigned_legacy
            and _has_unsigned_migration_marker(gate_input, unsigned_migration_policy)
        ):
            warnings.append("unsigned_legacy_entry_accepted_via_migration_boundary")
        else:
            return _reject(
                reason or "signature_failure",
                gate_input.security_metadata,
                chain,
                warnings,
            )

    accepted, reason, tamper_status, tamper_hash = tamper_detector.detect_tamper(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.TAMPER,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted or tamper_status == RegistryTamperStatus.DETECTED:
        return _reject(
            reason or "tamper_detection_failure",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
        )

    accepted, reason = provenance_validator.validate_provenance(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.PROVENANCE,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "provenance_violation",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
        )

    accepted, reason, trust_level, trust_reason = trust_evaluator.evaluate_trust(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.TRUST,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "trust_violation",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
            trust_level=trust_level,
            trust_reason=trust_reason,
        )

    accepted, reason = version_validator.validate_version_compatibility(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.VERSION,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "version_compatibility_violation",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
            trust_level=trust_level,
            trust_reason=trust_reason,
        )

    accepted, reason = governance_validator.validate_governance_metadata(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.GOVERNANCE,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "governance_metadata_violation",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
            trust_level=trust_level,
            trust_reason=trust_reason,
        )

    accepted, reason = precedence_validator.validate_precedence_override(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.PRECEDENCE,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "precedence_override_violation",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
            trust_level=trust_level,
            trust_reason=trust_reason,
        )

    accepted, reason = shim_validator.validate_shim_boundary(gate_input)
    chain.append(
        VerificationChainLink(
            stage=RegistryVerificationStage.SHIM,
            accepted=accepted,
            reason=reason,
        )
    )
    if not accepted:
        return _reject(
            reason or "shim_bypass_attempt",
            gate_input.security_metadata,
            chain,
            warnings,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            signature_status=signature_status,
            trust_level=trust_level,
            trust_reason=trust_reason,
        )

    return RegistrySecurityGateResult(
        accepted=True,
        rejection_reason=None,
        security_metadata=_build_metadata(
            gate_input.security_metadata,
            chain,
            signature_status=signature_status,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            trust_level=trust_level,
            trust_reason=trust_reason,
        ),
        warnings=tuple(warnings),
    )


def validate_registry_security_metadata(
    metadata: RegistrySecurityMetadata,
) -> tuple[bool, list[str]]:
    """Validate contract-level invariants for security metadata."""

    violations: list[str] = []

    if metadata.signature_status == RegistrySignatureStatus.INVALID:
        violations.append("signature_status invalid indicates rejecting state")

    if metadata.tamper_status == RegistryTamperStatus.DETECTED:
        violations.append("tamper_status detected indicates rejecting state")

    if metadata.verification_timestamp is None and metadata.verification_chain:
        violations.append("verification_timestamp required when verification_chain is non-empty")

    return (len(violations) == 0, violations)


def _reject(
    reason: str,
    base_metadata: RegistrySecurityMetadata,
    chain: list[VerificationChainLink],
    warnings: list[str],
    *,
    signature_status: Optional[RegistrySignatureStatus] = None,
    tamper_status: Optional[RegistryTamperStatus] = None,
    tamper_hash: Optional[str] = None,
    trust_level: Optional[RegistryTrustLevel] = None,
    trust_reason: Optional[str] = None,
) -> RegistrySecurityGateResult:
    return RegistrySecurityGateResult(
        accepted=False,
        rejection_reason=reason,
        security_metadata=_build_metadata(
            base_metadata,
            chain,
            signature_status=signature_status,
            tamper_status=tamper_status,
            tamper_hash=tamper_hash,
            trust_level=trust_level,
            trust_reason=trust_reason,
        ),
        warnings=tuple(warnings),
    )


def _build_metadata(
    base_metadata: RegistrySecurityMetadata,
    chain: list[VerificationChainLink],
    *,
    signature_status: Optional[RegistrySignatureStatus],
    tamper_status: Optional[RegistryTamperStatus],
    tamper_hash: Optional[str],
    trust_level: Optional[RegistryTrustLevel],
    trust_reason: Optional[str],
) -> RegistrySecurityMetadata:
    return replace(
        base_metadata,
        signature_status=signature_status or base_metadata.signature_status,
        tamper_status=tamper_status or base_metadata.tamper_status,
        tamper_hash=tamper_hash or base_metadata.tamper_hash,
        trust_level=trust_level or base_metadata.trust_level,
        trust_reason=trust_reason or base_metadata.trust_reason,
        verification_timestamp=datetime.now(timezone.utc),
        verification_chain=tuple(chain),
    )


def _has_unsigned_migration_marker(
    gate_input: RegistrySecurityGateInput,
    policy: UnsignedEntryMigrationPolicy,
) -> bool:
    marker = str(gate_input.provenance.get("migration_marker", ""))
    return marker == policy.required_marker


def _canonical_timestamp(value: Optional[datetime]) -> Optional[str]:
    if value is None:
        return None
    utc_value = value.astimezone(timezone.utc)
    return utc_value.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _normalize(value: Any) -> Any:
    if isinstance(value, datetime):
        return _canonical_timestamp(value)
    if isinstance(value, dict):
        return {key: _normalize(value[key]) for key in sorted(value)}
    if isinstance(value, list):
        return [_normalize(item) for item in value]
    if isinstance(value, tuple):
        return [_normalize(item) for item in value]
    if isinstance(value, Enum):
        return value.value
    return value
