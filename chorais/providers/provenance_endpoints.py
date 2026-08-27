"""
Provider Provenance Endpoints — CEIT-2.8.6
REST API for provider provenance chain management.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.providers.provenance import get_provenance_engine


router = APIRouter(prefix="/api/providers/provenance", tags=["provider_provenance"])


class RecordEventRequest(BaseModel):
    """Request to record provenance event."""
    provider_id: str
    event_type: str
    action_type: str
    actor: str
    details: Dict[str, str]


class ReplayChainRequest(BaseModel):
    """Request to replay provenance chain."""
    provider_id: str
    start_index: int = 0
    end_index: Optional[int] = None


@router.post("/chains/{provider_id}/create", status_code=status.HTTP_201_CREATED)
async def create_chain(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create provenance chain for provider."""
    enforce_permission(envelope, "provider:provenance:write")
    
    engine = get_provenance_engine()
    chain = engine.create_chain(provider_id)
    
    return {
        "chain_id": chain.chain_id,
        "provider_id": chain.provider_id,
        "genesis_entry_id": chain.genesis_entry_id,
        "chain_length": chain.chain_length,
        "created_at": chain.created_at,
    }


@router.post("/events/record", status_code=status.HTTP_201_CREATED)
async def record_event(
    request: RecordEventRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record provenance event for provider."""
    enforce_permission(envelope, "provider:provenance:write")
    
    engine = get_provenance_engine()
    entry = engine.record_event(
        provider_id=request.provider_id,
        event_type=request.event_type,
        action_type=request.action_type,
        actor=request.actor,
        details=request.details,
    )
    
    return {
        "entry_id": entry.entry_id,
        "event_id": entry.event.event_id,
        "provider_id": entry.provider_id,
        "event_type": entry.event.event_type,
        "timestamp_utc": entry.event.timestamp_utc,
        "chain_index": entry.chain_index,
    }


@router.get("/chains/{chain_id}/verify")
async def verify_chain(
    chain_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Verify integrity of provenance chain."""
    enforce_permission(envelope, "provider:provenance:read")
    
    engine = get_provenance_engine()
    valid, reason = engine.verify_chain_integrity(chain_id)
    
    return {
        "chain_id": chain_id,
        "valid": valid,
        "reason": reason,
    }


@router.post("/chains/replay")
async def replay_chain(
    request: ReplayChainRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Replay provenance chain."""
    enforce_permission(envelope, "provider:provenance:read")
    
    engine = get_provenance_engine()
    replay = engine.replay_chain(
        provider_id=request.provider_id,
        start_index=request.start_index,
        end_index=request.end_index,
    )
    
    if not replay:
        return {"error": f"Provider {request.provider_id} not found"}
    
    return {
        "replay_id": replay.replay_id,
        "provider_id": replay.provider_id,
        "events_replayed": replay.events_replayed,
        "replay_status": replay.replay_status,
        "verification_passed": replay.verification_passed,
        "replayed_at": replay.replayed_at,
    }


@router.get("/providers/{provider_id}/summary")
async def get_summary(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Get provenance summary for provider."""
    enforce_permission(envelope, "provider:provenance:read")
    
    engine = get_provenance_engine()
    summary = engine.get_provider_summary(provider_id)
    
    if not summary:
        return {"error": f"No provenance data for provider {provider_id}"}
    
    return {
        "provider_id": summary.provider_id,
        "total_events": summary.total_events,
        "chain_length": summary.chain_length,
        "integrity_score": summary.integrity_score,
        "verified_events_count": summary.verified_events_count,
        "unverified_events_count": summary.unverified_events_count,
        "chain_integrity": summary.chain_integrity,
        "last_event_timestamp": summary.last_event_timestamp,
    }
