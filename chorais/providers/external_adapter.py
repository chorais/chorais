"""
External Runtime Adapter — CEIT-2.8.6
Integration layer for external providers (cloud, partner, third-party).
Handles external routing, schema validation, certification, provenance, fastlane.
"""

from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
import uuid
import json

from chorais.providers.certification import get_certification_engine
from chorais.providers.governance import get_governance_engine
from chorais.providers.provenance import get_provenance_engine


class ExternalRuntimeProvider:
    """Represents an external runtime provider."""
    
    def __init__(
        self,
        provider_id: str,
        provider_name: str,
        provider_type: str,
        endpoint_url: str,
        api_key: str,
    ):
        """Initialize external runtime provider."""
        self.provider_id = provider_id
        self.provider_name = provider_name
        self.provider_type = provider_type
        self.endpoint_url = endpoint_url
        self.api_key = api_key
        self.registered_at = datetime.now(timezone.utc).isoformat() + "Z"
        self.last_health_check = None
        self.health_status = "unknown"  # unknown, healthy, degraded, unhealthy
        self.capabilities = []
        self.routing_metadata = {}
        self.schema_version = "1.0"


class ExternalRuntimeAdapter:
    """Adapter for managing external runtime providers."""
    
    def __init__(self):
        """Initialize external runtime adapter."""
        self.providers: Dict[str, ExternalRuntimeProvider] = {}
        self.provider_routing_cache: Dict[str, Dict] = {}
        self.provider_schema_cache: Dict[str, Dict] = {}
        self.provider_telemetry_cache: Dict[str, List] = {}
    
    async def register_external_provider(
        self,
        provider_name: str,
        provider_type: str,
        endpoint_url: str,
        api_key: str,
    ) -> Dict:
        """Register external runtime provider."""
        provider_id = f"ext_{uuid.uuid4().hex[:12]}"
        
        provider = ExternalRuntimeProvider(
            provider_id=provider_id,
            provider_name=provider_name,
            provider_type=provider_type,
            endpoint_url=endpoint_url,
            api_key=api_key,
        )
        
        self.providers[provider_id] = provider
        
        # Initialize governance
        governance_engine = get_governance_engine()
        governance_engine.register_provider(
            provider_id=provider_id,
            provider_name=provider_name,
            capabilities=[],
        )
        
        # Initialize provenance
        provenance_engine = get_provenance_engine()
        chain = provenance_engine.create_chain(provider_id)
        
        return {
            "provider_id": provider_id,
            "provider_name": provider_name,
            "provider_type": provider_type,
            "registered_at": provider.registered_at,
            "status": "registered",
        }
    
    async def validate_external_schema(
        self,
        provider_id: str,
        schema_data: Dict,
        schema_type: str,  # routing, certification, provenance, etc.
    ) -> Dict:
        """Validate schema from external provider."""
        if provider_id not in self.providers:
            return {"valid": False, "reason": "Provider not found"}
        
        provider = self.providers[provider_id]
        
        # Validate schema structure
        required_fields = {
            "routing": ["node_id", "endpoints", "routing_rules"],
            "certification": ["certificate_id", "trust_level", "scopes"],
            "provenance": ["event_id", "timestamp", "actor"],
            "fastlane": ["cache_key", "ttl", "metadata"],
        }
        
        required = required_fields.get(schema_type, [])
        missing = [f for f in required if f not in schema_data]
        
        if missing:
            return {
                "valid": False,
                "reason": f"Missing required fields: {missing}",
                "provider_id": provider_id,
            }
        
        # Cache schema
        self.provider_schema_cache[provider_id] = {
            "type": schema_type,
            "schema": schema_data,
            "validated_at": datetime.now(timezone.utc).isoformat() + "Z",
        }
        
        return {
            "valid": True,
            "reason": "Schema valid",
            "provider_id": provider_id,
            "schema_type": schema_type,
        }
    
    async def sync_external_routing(
        self,
        provider_id: str,
        routing_metadata: Dict,
    ) -> Dict:
        """Sync routing metadata from external provider."""
        if provider_id not in self.providers:
            return {"synced": False, "reason": "Provider not found"}
        
        provider = self.providers[provider_id]
        
        # Cache routing metadata
        provider.routing_metadata = routing_metadata
        self.provider_routing_cache[provider_id] = {
            "metadata": routing_metadata,
            "synced_at": datetime.now(timezone.utc).isoformat() + "Z",
        }
        
        return {
            "synced": True,
            "provider_id": provider_id,
            "routing_nodes": len(routing_metadata.get("nodes", [])),
        }
    
    async def sync_external_certification(
        self,
        provider_id: str,
        certificate_data: Dict,
    ) -> Dict:
        """Sync certification data from external provider."""
        if provider_id not in self.providers:
            return {"synced": False, "reason": "Provider not found"}
        
        cert_engine = get_certification_engine()
        
        # Create certificate from external data
        cert = cert_engine.create_certificate(
            provider_id=provider_id,
            provider_name=self.providers[provider_id].provider_name,
            provider_type=certificate_data.get("provider_type", "external"),
            certificate_scope=certificate_data.get("scope", "routing"),
            issuer=f"external_{provider_id}",
            metadata=certificate_data.get("metadata", {}),
        )
        
        return {
            "synced": True,
            "provider_id": provider_id,
            "certificate_id": cert.certificate_id,
        }
    
    async def sync_external_provenance(
        self,
        provider_id: str,
        event_data: Dict,
    ) -> Dict:
        """Sync provenance event from external provider."""
        if provider_id not in self.providers:
            return {"synced": False, "reason": "Provider not found"}
        
        prov_engine = get_provenance_engine()
        
        # Record event
        entry = prov_engine.record_event(
            provider_id=provider_id,
            event_type=event_data.get("event_type", "external_action"),
            action_type=event_data.get("action_type", "unknown"),
            actor=event_data.get("actor", "external"),
            details=event_data.get("details", {}),
        )
        
        return {
            "synced": True,
            "provider_id": provider_id,
            "event_id": entry.event.event_id,
            "entry_id": entry.entry_id,
        }
    
    async def sync_external_fastlane(
        self,
        provider_id: str,
        cache_metadata: Dict,
    ) -> Dict:
        """Sync fastlane cache metadata from external provider."""
        if provider_id not in self.providers:
            return {"synced": False, "reason": "Provider not found"}
        
        # Store fastlane metadata
        if provider_id not in self.provider_telemetry_cache:
            self.provider_telemetry_cache[provider_id] = []
        
        self.provider_telemetry_cache[provider_id].append({
            "type": "fastlane",
            "metadata": cache_metadata,
            "synced_at": datetime.now(timezone.utc).isoformat() + "Z",
        })
        
        return {
            "synced": True,
            "provider_id": provider_id,
            "cache_entries_synced": len(cache_metadata.get("entries", [])),
        }
    
    async def health_check_external_provider(
        self,
        provider_id: str,
    ) -> Dict:
        """Perform health check on external provider."""
        if provider_id not in self.providers:
            return {"status": "unknown", "reason": "Provider not found"}
        
        provider = self.providers[provider_id]
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        try:
            # In real implementation, would call external provider's health endpoint
            # For now, simulate successful health check
            provider.health_status = "healthy"
            provider.last_health_check = now
            
            return {
                "provider_id": provider_id,
                "status": "healthy",
                "last_check": now,
                "uptime_percent": 99.9,
            }
        except Exception as e:
            provider.health_status = "unhealthy"
            provider.last_health_check = now
            
            return {
                "provider_id": provider_id,
                "status": "unhealthy",
                "reason": str(e),
                "last_check": now,
            }
    
    async def get_provider_status(
        self,
        provider_id: str,
    ) -> Optional[Dict]:
        """Get complete status of external provider."""
        if provider_id not in self.providers:
            return None
        
        provider = self.providers[provider_id]
        
        # Get governance status
        governance_engine = get_governance_engine()
        gov_status = governance_engine.get_provider_governance_status(provider_id)
        
        # Get provenance summary
        prov_engine = get_provenance_engine()
        prov_summary = prov_engine.get_provider_summary(provider_id)
        
        return {
            "provider_id": provider_id,
            "provider_name": provider.provider_name,
            "provider_type": provider.provider_type,
            "endpoint_url": provider.endpoint_url,
            "health_status": provider.health_status,
            "last_health_check": provider.last_health_check,
            "registered_at": provider.registered_at,
            "trust_rank": gov_status.trust_rank.value if gov_status else "unknown",
            "compliance_status": gov_status.compliance_status.value if gov_status else "unknown",
            "provenance_integrity": prov_summary.chain_integrity if prov_summary else "unknown",
            "schema_version": provider.schema_version,
        }
    
    async def list_external_providers(self) -> List[Dict]:
        """List all registered external providers."""
        return [
            {
                "provider_id": p.provider_id,
                "provider_name": p.provider_name,
                "provider_type": p.provider_type,
                "health_status": p.health_status,
                "registered_at": p.registered_at,
            }
            for p in self.providers.values()
        ]


# Global singleton
_external_adapter: Optional[ExternalRuntimeAdapter] = None

def get_external_adapter() -> ExternalRuntimeAdapter:
    """Get global external runtime adapter."""
    global _external_adapter
    if _external_adapter is None:
        _external_adapter = ExternalRuntimeAdapter()
    return _external_adapter
