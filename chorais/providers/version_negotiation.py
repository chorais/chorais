"""Provider Integration with Version Negotiation — Phase 8B.9 Implementation.

Manages provider communication with version negotiation, compatibility
checking, and graceful degradation.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Callable
from enum import Enum
from datetime import datetime, timezone
import json


# ============================================================================
# PROVIDER CAPABILITIES & VERSIONS
# ============================================================================

class ProviderType(str, Enum):
    """Types of providers."""
    INFERENCE = "inference"
    STORAGE = "storage"
    COMPUTE = "compute"
    ANALYTICS = "analytics"
    MESH = "mesh"


class CompatibilityStatus(str, Enum):
    """Version compatibility status."""
    COMPATIBLE = "compatible"
    DEGRADED = "degraded"
    INCOMPATIBLE = "incompatible"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class ProviderVersion:
    """Version information for a provider."""
    major: int
    minor: int
    patch: int
    features: List[str] = field(default_factory=list)
    
    def to_string(self) -> str:
        """Convert to version string."""
        return f"{self.major}.{self.minor}.{self.patch}"
    
    def is_compatible_with(self, other: "ProviderVersion", strict: bool = False) -> bool:
        """Check compatibility with another version.
        
        Args:
            other: Other version
            strict: If True, require exact match
            
        Returns:
            True if compatible
        """
        if strict:
            return (self.major == other.major and
                    self.minor == other.minor and
                    self.patch == other.patch)
        else:
            # Compatible if major versions match
            return self.major == other.major
    
    def supports_feature(self, feature: str) -> bool:
        """Check if version supports feature.
        
        Args:
            feature: Feature name
            
        Returns:
            True if supported
        """
        return feature in self.features


@dataclass
class ProviderCapabilities:
    """Capabilities of a provider."""
    provider_id: str
    provider_type: ProviderType
    version: ProviderVersion
    envelope_versions_supported: List[int] = field(default_factory=lambda: [1, 2])
    features: List[str] = field(default_factory=list)
    max_payload_bytes: int = 1024 * 1024 * 100  # 100 MB
    supports_streaming: bool = False
    supports_async: bool = False
    supports_versioning: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def supports_envelope_version(self, version: int) -> bool:
        """Check if provider supports envelope version.
        
        Args:
            version: Envelope version
            
        Returns:
            True if supported
        """
        return version in self.envelope_versions_supported
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "provider_id": self.provider_id,
            "provider_type": self.provider_type.value,
            "version": self.version.to_string(),
            "envelope_versions_supported": self.envelope_versions_supported,
            "features": self.features,
            "max_payload_bytes": self.max_payload_bytes,
            "supports_streaming": self.supports_streaming,
            "supports_async": self.supports_async,
            "supports_versioning": self.supports_versioning,
        }


# ============================================================================
# VERSION NEGOTIATION
# ============================================================================

class VersionNegotiator:
    """Negotiates versions between providers.
    
    Determines compatible versions and handles version mismatch.
    """
    
    def __init__(self):
        """Initialize version negotiator."""
        self.negotiations: Dict[str, Dict[str, Any]] = {}
    
    def negotiate(
        self,
        producer_caps: ProviderCapabilities,
        consumer_caps: ProviderCapabilities,
    ) -> Dict[str, Any]:
        """Negotiate version between producer and consumer.
        
        Args:
            producer_caps: Producer capabilities
            consumer_caps: Consumer capabilities
            
        Returns:
            Negotiation result dict
        """
        result = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "producer": producer_caps.provider_id,
            "consumer": consumer_caps.provider_id,
            "producer_version": producer_caps.version.to_string(),
            "consumer_version": consumer_caps.version.to_string(),
        }
        
        # Find common envelope versions
        common_versions = set(producer_caps.envelope_versions_supported) & \
                         set(consumer_caps.envelope_versions_supported)
        
        if not common_versions:
            result["status"] = CompatibilityStatus.INCOMPATIBLE.value
            result["message"] = "No common envelope versions"
            result["agreed_envelope_version"] = None
            result["fallback_required"] = True
            return result
        
        # Choose highest common version (prefer v2 for new features)
        agreed_version = max(common_versions)
        
        result["agreed_envelope_version"] = agreed_version
        
        # Check provider version compatibility
        if producer_caps.version.is_compatible_with(consumer_caps.version, strict=False):
            result["status"] = CompatibilityStatus.COMPATIBLE.value
            result["message"] = "Provider versions compatible"
        else:
            result["status"] = CompatibilityStatus.DEGRADED.value
            result["message"] = "Provider versions compatible with degradation"
            result["compatibility_mode"] = "degraded"
        
        # Check feature compatibility
        producer_features = set(producer_caps.features)
        consumer_features = set(consumer_caps.features)
        common_features = producer_features & consumer_features
        missing_features = consumer_features - producer_features
        
        result["common_features"] = list(common_features)
        result["missing_features"] = list(missing_features)
        
        if missing_features:
            result["feature_gaps"] = list(missing_features)
            if result["status"] == CompatibilityStatus.COMPATIBLE.value:
                result["status"] = CompatibilityStatus.DEGRADED.value
        
        result["fallback_required"] = result["status"] != CompatibilityStatus.COMPATIBLE.value
        
        # Store negotiation
        neg_id = f"{producer_caps.provider_id}-{consumer_caps.provider_id}"
        self.negotiations[neg_id] = result
        
        return result


# ============================================================================
# PROVIDER REGISTRY & ROUTING
# ============================================================================

class ProviderRegistry:
    """Registry for provider capabilities and versions.
    
    Maintains:
    - Provider capabilities
    - Version information
    - Compatibility matrix
    - Routing hints
    """
    
    def __init__(self):
        """Initialize provider registry."""
        self.providers: Dict[str, ProviderCapabilities] = {}
        self.negotiator = VersionNegotiator()
        self.fallback_chains: Dict[str, List[str]] = {}
    
    def register_provider(self, capabilities: ProviderCapabilities) -> None:
        """Register a provider.
        
        Args:
            capabilities: ProviderCapabilities instance
        """
        self.providers[capabilities.provider_id] = capabilities
    
    def get_provider(self, provider_id: str) -> Optional[ProviderCapabilities]:
        """Get provider capabilities.
        
        Args:
            provider_id: Provider ID
            
        Returns:
            ProviderCapabilities or None
        """
        return self.providers.get(provider_id)
    
    def find_compatible_providers(
        self,
        provider_type: ProviderType,
        required_features: Optional[List[str]] = None,
        min_envelope_version: int = 1,
    ) -> List[ProviderCapabilities]:
        """Find compatible providers.
        
        Args:
            provider_type: Type of provider
            required_features: Required features (or None)
            min_envelope_version: Minimum envelope version
            
        Returns:
            List of compatible providers
        """
        candidates = []
        
        for caps in self.providers.values():
            if caps.provider_type != provider_type:
                continue
            
            if not caps.supports_envelope_version(min_envelope_version):
                continue
            
            if required_features:
                if not all(f in caps.features for f in required_features):
                    continue
            
            candidates.append(caps)
        
        return candidates
    
    def register_fallback_chain(
        self,
        service: str,
        fallback_providers: List[str],
    ) -> None:
        """Register fallback chain for service.
        
        Args:
            service: Service name
            fallback_providers: List of provider IDs in fallback order
        """
        self.fallback_chains[service] = fallback_providers
    
    def get_fallback_chain(self, service: str) -> List[str]:
        """Get fallback chain for service.
        
        Args:
            service: Service name
            
        Returns:
            List of provider IDs
        """
        return self.fallback_chains.get(service, [])
    
    def get_compatibility_matrix(self) -> Dict[str, Dict[str, Any]]:
        """Get compatibility matrix for all providers.
        
        Returns:
            Compatibility matrix dict
        """
        matrix = {}
        
        provider_ids = list(self.providers.keys())
        
        for i, producer_id in enumerate(provider_ids):
            for consumer_id in provider_ids[i+1:]:
                producer_caps = self.providers[producer_id]
                consumer_caps = self.providers[consumer_id]
                
                negotiation = self.negotiator.negotiate(producer_caps, consumer_caps)
                
                pair_key = f"{producer_id}->{consumer_id}"
                matrix[pair_key] = negotiation
        
        return matrix


# ============================================================================
# PROVIDER INVOKER WITH VERSION NEGOTIATION
# ============================================================================

class ProviderInvoker:
    """Invokes provider operations with version negotiation.
    
    Manages:
    - Version negotiation before invocation
    - Graceful degradation on version mismatch
    - Fallback to alternative providers
    """
    
    def __init__(self, registry: ProviderRegistry):
        """Initialize provider invoker.
        
        Args:
            registry: ProviderRegistry instance
        """
        self.registry = registry
        self.invocation_log: List[Dict[str, Any]] = []
    
    def invoke(
        self,
        producer_id: str,
        consumer_id: str,
        operation: str,
        data: Dict[str, Any],
        envelope_version: int = 1,
    ) -> Dict[str, Any]:
        """Invoke provider operation with version negotiation.
        
        Args:
            producer_id: Producer provider ID
            consumer_id: Consumer provider ID
            operation: Operation name
            data: Input data
            envelope_version: Requested envelope version
            
        Returns:
            Operation result dict
        """
        producer = self.registry.get_provider(producer_id)
        consumer = self.registry.get_provider(consumer_id)
        
        if not producer or not consumer:
            return {
                "status": "error",
                "message": "Provider not found",
                "producer_found": producer is not None,
                "consumer_found": consumer is not None,
            }
        
        # Negotiate version
        negotiation = self.registry.negotiator.negotiate(producer, consumer)
        
        negotiated_version = negotiation.get("agreed_envelope_version")
        if negotiated_version is None:
            negotiated_version = envelope_version
        
        # Prepare invocation context
        invocation = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "producer": producer_id,
            "consumer": consumer_id,
            "operation": operation,
            "requested_envelope_version": envelope_version,
            "negotiated_envelope_version": negotiated_version,
            "negotiation_status": negotiation.get("status"),
        }
        
        # Wrap data in envelope
        envelope = {
            "envelope_version": negotiated_version,
            "operation": operation,
            "producer": producer_id,
            "consumer": consumer_id,
            "data": data,
        }
        
        # Simulate invocation
        result = {
            "status": "success",
            "invocation": invocation,
            "envelope": envelope,
            "result": {
                "message": f"Operation {operation} completed",
                "version": negotiated_version,
            },
        }
        
        self.invocation_log.append(invocation)
        
        return result
    
    def invoke_with_fallback(
        self,
        service: str,
        operation: str,
        data: Dict[str, Any],
        envelope_version: int = 1,
    ) -> Dict[str, Any]:
        """Invoke with fallback chain.
        
        Args:
            service: Service name
            operation: Operation name
            data: Input data
            envelope_version: Envelope version
            
        Returns:
            Operation result
        """
        fallback_chain = self.registry.get_fallback_chain(service)
        
        if not fallback_chain:
            return {
                "status": "error",
                "message": f"No fallback chain for service: {service}",
            }
        
        # Try each provider in chain
        last_error = None
        
        for provider_id in fallback_chain:
            try:
                result = self.invoke(
                    producer_id=provider_id,
                    consumer_id="default_consumer",
                    operation=operation,
                    data=data,
                    envelope_version=envelope_version,
                )
                
                if result.get("status") == "success":
                    return result
                
                last_error = result
            except Exception as e:
                last_error = {
                    "status": "error",
                    "message": str(e),
                }
                continue
        
        return last_error or {
            "status": "error",
            "message": "All fallback providers failed",
        }


# Global registry and invoker
_registry = None
_invoker = None


def get_provider_registry() -> ProviderRegistry:
    """Get global provider registry.
    
    Returns:
        ProviderRegistry instance
    """
    global _registry
    
    if _registry is None:
        _registry = ProviderRegistry()
    
    return _registry


def get_provider_invoker() -> ProviderInvoker:
    """Get global provider invoker.
    
    Returns:
        ProviderInvoker instance
    """
    global _invoker
    
    if _invoker is None:
        registry = get_provider_registry()
        _invoker = ProviderInvoker(registry)
    
    return _invoker
