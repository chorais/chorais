"""
External Runtime Endpoints — CEIT-2.8.6
REST API for managing external runtime providers.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.providers.external_adapter import get_external_adapter


router = APIRouter(prefix="/api/providers/external", tags=["external_runtime"])


class RegisterExternalProviderRequest(BaseModel):
    """Request to register external provider."""
    provider_name: str
    provider_type: str  # cloud, partner, third-party
    endpoint_url: str
    api_key: str


class SyncSchemaRequest(BaseModel):
    """Request to sync schema from external provider."""
    provider_id: str
    schema_data: Dict
    schema_type: str  # routing, certification, provenance, fastlane


class SyncRoutingRequest(BaseModel):
    """Request to sync routing metadata."""
    provider_id: str
    routing_metadata: Dict


class SyncCertificationRequest(BaseModel):
    """Request to sync certification."""
    provider_id: str
    certificate_data: Dict


class SyncProvenanceRequest(BaseModel):
    """Request to sync provenance event."""
    provider_id: str
    event_data: Dict


class SyncFastlaneRequest(BaseModel):
    """Request to sync fastlane cache metadata."""
    provider_id: str
    cache_metadata: Dict


@router.post("/providers/register", status_code=status.HTTP_201_CREATED)
async def register_provider(
    request: RegisterExternalProviderRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Register external runtime provider."""
    enforce_permission(envelope, "provider:external:register")
    
    adapter = get_external_adapter()
    result = await adapter.register_external_provider(
        provider_name=request.provider_name,
        provider_type=request.provider_type,
        endpoint_url=request.endpoint_url,
        api_key=request.api_key,
    )
    
    return result


@router.post("/schema/sync")
async def sync_schema(
    request: SyncSchemaRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Sync and validate schema from external provider."""
    enforce_permission(envelope, "provider:external:sync")
    
    adapter = get_external_adapter()
    result = await adapter.validate_external_schema(
        provider_id=request.provider_id,
        schema_data=request.schema_data,
        schema_type=request.schema_type,
    )
    
    return result


@router.post("/routing/sync")
async def sync_routing(
    request: SyncRoutingRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Sync routing metadata from external provider."""
    enforce_permission(envelope, "provider:external:sync")
    
    adapter = get_external_adapter()
    result = await adapter.sync_external_routing(
        provider_id=request.provider_id,
        routing_metadata=request.routing_metadata,
    )
    
    return result


@router.post("/certification/sync")
async def sync_certification(
    request: SyncCertificationRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Sync certification from external provider."""
    enforce_permission(envelope, "provider:external:sync")
    
    adapter = get_external_adapter()
    result = await adapter.sync_external_certification(
        provider_id=request.provider_id,
        certificate_data=request.certificate_data,
    )
    
    return result


@router.post("/provenance/sync")
async def sync_provenance(
    request: SyncProvenanceRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Sync provenance event from external provider."""
    enforce_permission(envelope, "provider:external:sync")
    
    adapter = get_external_adapter()
    result = await adapter.sync_external_provenance(
        provider_id=request.provider_id,
        event_data=request.event_data,
    )
    
    return result


@router.post("/fastlane/sync")
async def sync_fastlane(
    request: SyncFastlaneRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Sync fastlane cache metadata from external provider."""
    enforce_permission(envelope, "provider:external:sync")
    
    adapter = get_external_adapter()
    result = await adapter.sync_external_fastlane(
        provider_id=request.provider_id,
        cache_metadata=request.cache_metadata,
    )
    
    return result


@router.post("/providers/{provider_id}/health-check")
async def health_check(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Perform health check on external provider."""
    enforce_permission(envelope, "provider:external:read")
    
    adapter = get_external_adapter()
    result = await adapter.health_check_external_provider(provider_id)
    
    return result


@router.get("/providers/{provider_id}/status")
async def get_status(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Get external provider status."""
    enforce_permission(envelope, "provider:external:read")
    
    adapter = get_external_adapter()
    status = await adapter.get_provider_status(provider_id)
    
    if not status:
        return {"error": f"Provider {provider_id} not found"}
    
    return status


@router.get("/providers")
async def list_providers(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """List all external providers."""
    enforce_permission(envelope, "provider:external:read")
    
    adapter = get_external_adapter()
    providers = await adapter.list_external_providers()
    
    return {
        "providers": providers,
        "total_count": len(providers),
    }
