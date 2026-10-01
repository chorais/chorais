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


