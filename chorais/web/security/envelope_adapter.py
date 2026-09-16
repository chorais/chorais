"""Adapter layer for unified security envelope integration.

Bridges SecurityEnvelopeRequest/Response with DistributedRequestEnvelope/Response
to unify security across backend, Presence, and distributed subsystems.

Defines:
- EnvelopeAdapter: Bidirectional conversion between envelope types
- extract_security_envelope_from_request: Extract from FastAPI Request headers/context
- inject_security_envelope_to_response: Inject into FastAPI Response headers
- get_security_context_from_distributed: Convert distributed envelope to security envelope
"""

import json
from typing import Any, Dict, Optional
from dataclasses import dataclass, asdict

from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    SecurityEnvelopeResponse,
    RateLimitTier,
    TrustRank,
    PostureState,
    GovernanceDecision,
    create_request_envelope,
    create_response_envelope,
)


@dataclass
class EnvelopeAdapter:
    """Adapter for converting between envelope types.

    Enables unified security enforcement across distributed, web, and Presence layers.
    """

    @staticmethod
    def from_distributed_request(
        distributed_envelope: Any,  # DistributedRequestEnvelope
    ) -> SecurityEnvelopeRequest:
        """Convert DistributedRequestEnvelope to SecurityEnvelopeRequest.

        Maps distributed envelope fields to security envelope fields:
        - request_id → request_id
        - caller_id → user_id
        - caller_roles → caller_roles
        - governance_context → governance_decisions, governance_context
        - provenance_chain_id → provenance_chain_id
        - timestamp_utc → timestamp_utc

        Args:
            distributed_envelope: DistributedRequestEnvelope from distributed endpoint

        Returns:
            SecurityEnvelopeRequest with unified security context
        """
        return SecurityEnvelopeRequest(
            request_id=distributed_envelope.request_id,
            user_id=distributed_envelope.caller_id,
            caller_roles=distributed_envelope.caller_roles or [],
            timestamp_utc=distributed_envelope.timestamp_utc,
            governance_context=distributed_envelope.governance_context or {},
            provenance_chain_id=distributed_envelope.provenance_chain_id,
            rate_limit_tier=RateLimitTier.USER,  # Default; override in middleware
            trust_rank=TrustRank.TRUSTED,  # Default; validate in middleware
            posture=PostureState.SECURE,  # Default; verify in middleware
        ).with_hash()

    @staticmethod
    def from_distributed_response(
        distributed_response: Any,  # DistributedResponseEnvelope
        request_id: str,
    ) -> SecurityEnvelopeResponse:
        """Convert DistributedResponseEnvelope to SecurityEnvelopeResponse.

        Maps distributed response to security response:
        - request_id → request_id (from param)
        - caller_roles → caller_roles
        - governance_context → governance_decisions
        - result → result_data
        - status → response_status
        - timestamp_utc → timestamp_utc

        Args:
            distributed_response: DistributedResponseEnvelope from endpoint
            request_id: Original request_id for correlation

        Returns:
            SecurityEnvelopeResponse with unified security context
        """
        status_map = {
            "success": 200,
            "partial": 206,
            "failed": 500,
            "degraded": 503,
        }
        http_status = status_map.get(distributed_response.status.value, 500)

        return create_response_envelope(
            request_id=request_id,
            caller_roles=distributed_response.caller_roles or [],
            result_data=distributed_response.result or {},
            response_status=http_status,
            governance_decisions=distributed_response.governance_decisions or [],
        ).with_hash()

    @staticmethod
    def to_distributed_request(
        security_envelope: SecurityEnvelopeRequest,
        operation_type: str = "execution",
    ) -> Dict[str, Any]:
        """Convert SecurityEnvelopeRequest to DistributedRequestEnvelope dict.

        Used when forwarding requests from web/Presence to distributed endpoints.

        Args:
            security_envelope: SecurityEnvelopeRequest from unified layer
            operation_type: Operation type for distributed endpoint

        Returns:
            Dict matching DistributedRequestEnvelope structure
        """
        return {
            "request_id": security_envelope.request_id,
            "caller_id": security_envelope.user_id,
            "caller_roles": security_envelope.caller_roles,
            "operation_type": operation_type,
            "schema_version": security_envelope.schema_version,
            "timestamp_utc": security_envelope.timestamp_utc,
            "governance_context": security_envelope.governance_context,
            "provenance_chain_id": security_envelope.provenance_chain_id,
        }

    @staticmethod
    def to_distributed_response(
        security_envelope: SecurityEnvelopeResponse,
    ) -> Dict[str, Any]:
        """Convert SecurityEnvelopeResponse to DistributedResponseEnvelope dict.

        Used when forwarding responses from distributed to web/Presence layers.

        Args:
            security_envelope: SecurityEnvelopeResponse from unified layer

        Returns:
            Dict matching DistributedResponseEnvelope structure
        """
        return {
            "request_id": security_envelope.request_id,
            "response_id": security_envelope.response_id,
            "caller_id": security_envelope.user_id,
            "caller_roles": security_envelope.caller_roles,
            "status": security_envelope.status,
            "result": security_envelope.error_code or {},
            "governance_decisions": security_envelope.governance_decisions,
            "timestamp_utc": security_envelope.timestamp_utc,
            "provenance_id": security_envelope.provenance_id,
        }


def extract_security_envelope_from_request(
    request_headers: Dict[str, str],
    user_id: str = "",
    session_id: str = "",
    caller_roles: list = None,
) -> SecurityEnvelopeRequest:
    """Extract or create security envelope from FastAPI Request headers.

    Attempts to extract X-Security-Envelope header; if not present, creates
    a new envelope from request context (user_id, roles, etc.).

    Header Format: Base64-encoded JSON of SecurityEnvelopeRequest dict

    Args:
        request_headers: FastAPI request.headers dict
        user_id: User ID from authentication context
        session_id: Session ID from auth cookie/header
        caller_roles: Caller roles from RBAC/auth context

    Returns:
        SecurityEnvelopeRequest extracted from headers or newly created
    """
    caller_roles = caller_roles or []

    # Attempt to extract from X-Security-Envelope header
    envelope_header = request_headers.get("x-security-envelope", "")
    if envelope_header:
        try:
            import base64
            envelope_dict = json.loads(base64.b64decode(envelope_header))
            # Reconstruct envelope from dict (validate hash)
            envelope = SecurityEnvelopeRequest(**envelope_dict)
            if envelope.validate_hash():
                return envelope
        except Exception:
            pass  # Fall through to create new envelope

    # Create new envelope from request context
    csrf_token = request_headers.get("x-csrf-token", "")
    ip_address = request_headers.get("x-forwarded-for", request_headers.get("x-real-ip", ""))
    user_agent = request_headers.get("user-agent", "")

    return create_request_envelope(
        user_id=user_id,
        session_id=session_id,
        roles=caller_roles,
        csrf_token=csrf_token,
        ip_address=ip_address,
        user_agent=user_agent,
        rate_limit_tier=RateLimitTier.USER,
        trust_rank=TrustRank.TRUSTED,
        posture=PostureState.SECURE,
    )


def inject_security_envelope_to_response(
    response_headers: Dict[str, str],
    envelope: SecurityEnvelopeResponse,
) -> None:
    """Inject security envelope into FastAPI Response headers.

    Serializes SecurityEnvelopeResponse as Base64-encoded JSON in
    X-Security-Envelope-Response header for downstream validation.

    Args:
        response_headers: FastAPI response.headers dict (mutable)
        envelope: SecurityEnvelopeResponse to inject
    """
    import base64

    try:
        envelope_dict = envelope.to_dict()
        envelope_json = json.dumps(envelope_dict, sort_keys=True, default=str)
        envelope_b64 = base64.b64encode(envelope_json.encode()).decode()
        response_headers["x-security-envelope-response"] = envelope_b64
    except Exception:
        pass  # Silently skip injection on error


def get_security_context_from_distributed(
    distributed_envelope: Any,
    rate_limit_tier: RateLimitTier = None,
    trust_rank: TrustRank = None,
    posture: PostureState = None,
) -> SecurityEnvelopeRequest:
    """Convert distributed envelope to security envelope with context.

    Enriches distributed envelope with additional security context
    (rate limit tier, trust rank, posture state).

    Args:
        distributed_envelope: DistributedRequestEnvelope
        rate_limit_tier: Override rate limit tier
        trust_rank: Override trust rank
        posture: Override posture state

    Returns:
        SecurityEnvelopeRequest with enriched security context
    """
    envelope = EnvelopeAdapter.from_distributed_request(distributed_envelope)

    # Override with provided context if specified
    if rate_limit_tier:
        envelope = SecurityEnvelopeRequest(
            **{**asdict(envelope), "rate_limit_tier": rate_limit_tier}
        )
    if trust_rank:
        envelope = SecurityEnvelopeRequest(
            **{**asdict(envelope), "trust_rank": trust_rank}
        )
    if posture:
        envelope = SecurityEnvelopeRequest(
            **{**asdict(envelope), "posture": posture}
        )

    return envelope.with_hash()
