"""Unified Runtime Security Envelope (CEIT-2.8.4.8).

Defines canonical security envelope that spans:
- Backend web layer (chorais/web/security/)
- Presence frontend (presence/src/lib/security/)
- Distributed endpoints (chorais/distributed/endpoints/)
- Routing/schema/governance/provenance (CEIT-2.7.X)

The envelope encapsulates all security context needed for deterministic,
auditable, reproducible operations across all subsystems.
"""

import hashlib
import json
import time
import uuid
from dataclasses import dataclass, asdict, field
from typing import Any, Dict, List, Optional
from enum import Enum
from datetime import datetime, timezone

# ============================================================================
# Envelope Tier & Status Enums
# ============================================================================


class RateLimitTier(str, Enum):
    """Rate limiting tier for the request."""
    IP = "ip"
    SESSION = "session"
    USER = "user"
    PLUGIN = "plugin"
    WEBSOCKET = "websocket"
    DISTRIBUTED = "distributed"


class TrustRank(str, Enum):
    """Trust rank of the caller."""
    UNTRUSTED = "untrusted"
    PROVISIONAL = "provisional"
    TRUSTED = "trusted"
    VERIFIED = "verified"


class PostureState(str, Enum):
    """Security posture state."""
    SECURE = "secure"
    DEGRADED = "degraded"
    COMPROMISED = "compromised"


class GovernanceDecision(str, Enum):
    """Governance decision outcome."""
    APPROVED = "approved"
    CONDITIONAL = "conditional"
    DENIED = "denied"
    PENDING = "pending"


# ============================================================================
# Request Envelope
# ============================================================================


@dataclass(frozen=True)
class SecurityEnvelopeRequest:
    """Unified security envelope for incoming requests.

    Attributes:
        # Identity & Session
        request_id: Unique request identifier
        session_id: Session identifier
        user_id: User identifier
        caller_roles: List of user roles (viewer, operator, admin)

        # CSRF & Token Protection
        csrf_token: CSRF token from request
        csrf_validated: Whether CSRF token was validated

        # Rate Limiting
        rate_limit_tier: Which rate limit tier applies
        rate_limit_remaining: Tokens remaining in bucket
        rate_limit_reset_at: Timestamp when bucket resets

        # Trust & Posture
        trust_rank: Trust rank of caller
        posture: Security posture of caller's endpoint
        ip_address: Caller's IP address
        user_agent: Caller's user agent
        fingerprint: Session fingerprint (IP+UA hash)

        # Governance & Compliance
        governance_decisions: Pre-computed governance decisions
        governance_context: Full governance context (dict)
        compliance_tags: Tags for compliance tracking

        # Provenance & Audit
        provenance_chain_id: Linked provenance chain
        audit_log_id: Linked audit log
        operation_id: Unique operation identifier
        parent_operation_id: Parent operation (if nested)

        # Metadata
        timestamp_utc: Request timestamp
        schema_version: Schema version for validation
        deterministic_hash: SHA-256 integrity hash of envelope
    """

    # Identity & Session
    request_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    session_id: Optional[str] = None
    user_id: Optional[str] = None
    caller_roles: List[str] = field(default_factory=list)

    # CSRF & Token
    csrf_token: Optional[str] = None
    csrf_validated: bool = False

    # Rate Limiting
    rate_limit_tier: RateLimitTier = RateLimitTier.IP
    rate_limit_remaining: float = 0.0
    rate_limit_reset_at: float = 0.0

    # Trust & Posture
    trust_rank: TrustRank = TrustRank.UNTRUSTED
    posture: PostureState = PostureState.DEGRADED
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    fingerprint: Optional[str] = None

    # Governance & Compliance
    governance_decisions: Dict[str, GovernanceDecision] = field(default_factory=dict)
    governance_context: Dict[str, Any] = field(default_factory=dict)
    compliance_tags: List[str] = field(default_factory=list)

    # Certification (CEIT-2.8.4.9)
    certificate_id: Optional[str] = None
    certificate_issuer: Optional[str] = None
    certificate_signature_verified: bool = False
    certificate_expiry_valid: bool = False
    governance_certificate_id: Optional[str] = None

    # Provenance & Audit
    provenance_chain_id: Optional[str] = None
    audit_log_id: Optional[str] = None
    operation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    parent_operation_id: Optional[str] = None

    # Metadata
    timestamp_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    schema_version: str = "1.0.0"
    deterministic_hash: str = ""

    def to_dict(self, include_hash: bool = True) -> Dict[str, Any]:
        """Convert envelope to deterministic dict.

        Args:
            include_hash: Whether to include hash field

        Returns:
            Dictionary with sorted keys
        """
        data = asdict(self)

        # Convert enums to strings (handle both enum instances and string values)
        if isinstance(self.rate_limit_tier, RateLimitTier):
            data["rate_limit_tier"] = self.rate_limit_tier.value
        if isinstance(self.trust_rank, TrustRank):
            data["trust_rank"] = self.trust_rank.value
        if isinstance(self.posture, PostureState):
            data["posture"] = self.posture.value
        
        # Convert governance decisions
        gov_decisions = {}
        for k, v in self.governance_decisions.items():
            if isinstance(v, GovernanceDecision):
                gov_decisions[k] = v.value
            else:
                gov_decisions[k] = v
        data["governance_decisions"] = gov_decisions

        # Sort all keys recursively
        return self._sort_dict(data, include_hash=include_hash)

    @staticmethod
    def _sort_dict(d: Dict, include_hash: bool = True) -> Dict:
        """Recursively sort dict keys for determinism.

        Args:
            d: Dictionary to sort
            include_hash: Whether to include hash field

        Returns:
            Sorted dictionary
        """
        result = {}
        for key in sorted(d.keys()):
            if key == "deterministic_hash" and not include_hash:
                continue
            value = d[key]
            if isinstance(value, dict):
                result[key] = SecurityEnvelopeRequest._sort_dict(
                    value, include_hash=include_hash
                )
            elif isinstance(value, list):
                result[key] = sorted(value) if all(
                    isinstance(x, str) for x in value
                ) else value
            else:
                result[key] = value
        return result

    def compute_hash(self) -> str:
        """Compute SHA-256 integrity hash of envelope.

        Returns:
            Hex-encoded SHA-256 hash
        """
        # Convert to JSON without hash field
        envelope_dict = self.to_dict(include_hash=False)
        envelope_json = json.dumps(
            envelope_dict, sort_keys=True, separators=(",", ":")
        )
        return hashlib.sha256(envelope_json.encode()).hexdigest()

    def with_hash(self) -> "SecurityEnvelopeRequest":
        """Create new envelope with computed hash.

        Returns:
            New envelope with deterministic_hash set
        """
        hash_value = self.compute_hash()
        # Create new envelope with hash (using replace since frozen)
        return SecurityEnvelopeRequest(
            request_id=self.request_id,
            session_id=self.session_id,
            user_id=self.user_id,
            caller_roles=self.caller_roles,
            csrf_token=self.csrf_token,
            csrf_validated=self.csrf_validated,
            rate_limit_tier=self.rate_limit_tier,
            rate_limit_remaining=self.rate_limit_remaining,
            rate_limit_reset_at=self.rate_limit_reset_at,
            trust_rank=self.trust_rank,
            posture=self.posture,
            ip_address=self.ip_address,
            user_agent=self.user_agent,
            fingerprint=self.fingerprint,
            governance_decisions=self.governance_decisions,
            governance_context=self.governance_context,
            compliance_tags=self.compliance_tags,
            certificate_id=self.certificate_id,
            certificate_issuer=self.certificate_issuer,
            certificate_signature_verified=self.certificate_signature_verified,
            certificate_expiry_valid=self.certificate_expiry_valid,
            governance_certificate_id=self.governance_certificate_id,
            provenance_chain_id=self.provenance_chain_id,
            audit_log_id=self.audit_log_id,
            operation_id=self.operation_id,
            parent_operation_id=self.parent_operation_id,
            timestamp_utc=self.timestamp_utc,
            schema_version=self.schema_version,
            deterministic_hash=hash_value,
        )

    def validate_hash(self) -> bool:
        """Validate integrity hash.

        Returns:
            True if hash is valid, False otherwise
        """
        computed = self.compute_hash()
        return computed == self.deterministic_hash

    def has_role(self, role: str) -> bool:
        """Check if envelope has specific role.

        Args:
            role: Role to check (viewer, operator, admin)

        Returns:
            True if role present
        """
        return role in self.caller_roles

    def has_permission(self, permission: str, role: str = "operator") -> bool:
        """Check if caller has permission based on role hierarchy.

        Args:
            permission: Permission to check
            role: Minimum required role (defaults to operator)

        Returns:
            True if has permission
        """
        role_hierarchy = {"viewer": 0, "operator": 1, "admin": 2}
        min_level = role_hierarchy.get(role, 0)

        for r in self.caller_roles:
            level = role_hierarchy.get(r, 0)
            if level >= min_level:
                return True
        return False


# ============================================================================
# Response Envelope
# ============================================================================


@dataclass(frozen=True)
class SecurityEnvelopeResponse:
    """Unified security envelope for outgoing responses.

    Attributes:
        # Correlation
        request_id: Original request ID
        response_id: Unique response identifier

        # Security Context (echoed from request)
        session_id: Session from request
        user_id: User from request
        operation_id: Operation from request

        # Results & Status
        status: Response status (success, partial, failed, degraded)
        success: Whether operation succeeded
        error_code: Error code if failed
        error_message: Error message if failed
        execution_time_ms: Execution time

        # RBAC & Governance
        caller_roles: Roles from request (for audit)
        governance_decisions: Final governance decisions
        enforcement_points: Policies enforced

        # Provenance & Audit
        provenance_id: Provenance chain ID
        audit_log_id: Audit log ID
        audit_entries: Number of audit entries created

        # Data Integrity
        result_hash: SHA-256 of result data
        deterministic_hash: SHA-256 of entire envelope

        # Metadata
        timestamp_utc: Response timestamp
        schema_version: Schema version used
    """

    # Correlation
    request_id: str
    response_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Security Context
    session_id: Optional[str] = None
    user_id: Optional[str] = None
    operation_id: Optional[str] = None

    # Results & Status
    status: str = "success"  # success, partial, failed, degraded
    success: bool = True
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    execution_time_ms: int = 0

    # RBAC & Governance
    caller_roles: List[str] = field(default_factory=list)
    governance_decisions: Dict[str, str] = field(default_factory=dict)
    enforcement_points: List[str] = field(default_factory=list)

    # Provenance & Audit
    provenance_id: Optional[str] = None
    audit_log_id: Optional[str] = None
    audit_entries: int = 0

    # Data Integrity
    result_hash: Optional[str] = None
    deterministic_hash: str = ""

    # Metadata
    timestamp_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    schema_version: str = "1.0.0"

    def to_dict(self, include_hash: bool = True) -> Dict[str, Any]:
        """Convert envelope to deterministic dict.

        Args:
            include_hash: Whether to include hash field

        Returns:
            Dictionary with sorted keys
        """
        data = asdict(self)

        if not include_hash:
            del data["deterministic_hash"]

        # Sort all keys
        return self._sort_dict(data)

    @staticmethod
    def _sort_dict(d: Dict) -> Dict:
        """Recursively sort dict keys.

        Args:
            d: Dictionary to sort

        Returns:
            Sorted dictionary
        """
        result = {}
        for key in sorted(d.keys()):
            value = d[key]
            if isinstance(value, dict):
                result[key] = SecurityEnvelopeResponse._sort_dict(value)
            elif isinstance(value, list):
                result[key] = sorted(value) if all(
                    isinstance(x, str) for x in value
                ) else value
            else:
                result[key] = value
        return result

    def compute_hash(self) -> str:
        """Compute SHA-256 integrity hash of envelope.

        Returns:
            Hex-encoded SHA-256 hash
        """
        envelope_dict = self.to_dict(include_hash=False)
        envelope_json = json.dumps(
            envelope_dict, sort_keys=True, separators=(",", ":")
        )
        return hashlib.sha256(envelope_json.encode()).hexdigest()

    def with_hash(self) -> "SecurityEnvelopeResponse":
        """Create new envelope with computed hash.

        Returns:
            New envelope with deterministic_hash set
        """
        hash_value = self.compute_hash()
        return SecurityEnvelopeResponse(
            request_id=self.request_id,
            response_id=self.response_id,
            session_id=self.session_id,
            user_id=self.user_id,
            operation_id=self.operation_id,
            status=self.status,
            success=self.success,
            error_code=self.error_code,
            error_message=self.error_message,
            execution_time_ms=self.execution_time_ms,
            caller_roles=self.caller_roles,
            governance_decisions=self.governance_decisions,
            enforcement_points=self.enforcement_points,
            provenance_id=self.provenance_id,
            audit_log_id=self.audit_log_id,
            audit_entries=self.audit_entries,
            result_hash=self.result_hash,
            timestamp_utc=self.timestamp_utc,
            schema_version=self.schema_version,
            deterministic_hash=hash_value,
        )

    def validate_hash(self) -> bool:
        """Validate integrity hash.

        Returns:
            True if hash is valid
        """
        computed = self.compute_hash()
        return computed == self.deterministic_hash


# ============================================================================
# Envelope Factory Functions
# ============================================================================


def create_request_envelope(
    user_id: Optional[str] = None,
    session_id: Optional[str] = None,
    roles: Optional[List[str]] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    csrf_token: Optional[str] = None,
    rate_limit_tier: RateLimitTier = RateLimitTier.IP,
    trust_rank: TrustRank = TrustRank.UNTRUSTED,
    posture: PostureState = PostureState.DEGRADED,
    **kwargs: Any,
) -> SecurityEnvelopeRequest:
    """Create request envelope with defaults.

    Args:
        user_id: User identifier
        session_id: Session identifier
        roles: User roles
        ip_address: Caller IP
        user_agent: Caller user agent
        csrf_token: CSRF token
        rate_limit_tier: Rate limit tier
        trust_rank: Trust rank
        posture: Security posture
        **kwargs: Additional fields

    Returns:
        Security envelope request
    """
    envelope = SecurityEnvelopeRequest(
        user_id=user_id,
        session_id=session_id,
        caller_roles=roles or [],
        ip_address=ip_address,
        user_agent=user_agent,
        csrf_token=csrf_token,
        rate_limit_tier=rate_limit_tier,
        trust_rank=trust_rank,
        posture=posture,
        **kwargs,
    )
    return envelope.with_hash()


def create_response_envelope(
    request_id: str,
    status: str = "success",
    success: bool = True,
    **kwargs: Any,
) -> SecurityEnvelopeResponse:
    """Create response envelope.

    Args:
        request_id: Original request ID
        status: Response status
        success: Whether successful
        **kwargs: Additional fields

    Returns:
        Security envelope response
    """
    envelope = SecurityEnvelopeResponse(
        request_id=request_id,
        status=status,
        success=success,
        **kwargs,
    )
    return envelope.with_hash()


# ============================================================================
# Global Singleton for Request Context
# ============================================================================

_current_envelope: Optional[SecurityEnvelopeRequest] = None
_envelope_lock = __import__("asyncio").Lock()


def get_current_envelope() -> Optional[SecurityEnvelopeRequest]:
    """Get current request envelope.

    Returns:
        Current envelope or None
    """
    return _current_envelope


def set_current_envelope(envelope: SecurityEnvelopeRequest) -> None:
    """Set current request envelope.

    Args:
        envelope: Envelope to set
    """
    global _current_envelope
    _current_envelope = envelope


def clear_current_envelope() -> None:
    """Clear current request envelope."""
    global _current_envelope
    _current_envelope = None


def reset_envelope_context() -> None:
    """Reset envelope context (for testing)."""
    global _current_envelope
    _current_envelope = None
