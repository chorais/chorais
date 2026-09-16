"""Large-Payload Routing — Deterministic routing of large payloads to Abyss.

This module provides:
- Content reference objects (content_ref)
- Payload size checking
- Deterministic Abyss routing
- Inline/Abyss hybrid envelope support
"""

from dataclasses import dataclass
from typing import Dict, Any, Optional, Tuple
import json


@dataclass(frozen=True)
class ContentRef:
    """Reference to content stored in Abyss.
    
    Used in envelopes when payload is too large for inline storage.
    """
    abyss_ref: str  # Format: abyss://<execution_id>/<object_id>
    content_hash: str  # SHA256 of original payload
    content_size: int  # Size in bytes
    content_kind: str  # "json", "binary", "text", etc.
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for envelope payload."""
        return {
            "abyss_ref": self.abyss_ref,
            "content_hash": self.content_hash,
            "content_size": self.content_size,
            "content_kind": self.content_kind,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ContentRef":
        """Create from dict."""
        return cls(
            abyss_ref=data["abyss_ref"],
            content_hash=data["content_hash"],
            content_size=data["content_size"],
            content_kind=data["content_kind"],
        )


class PayloadRouter:
    """Route payloads inline or to Abyss based on size.
    
    Implements deterministic routing rules:
    - Check payload size against envelope-type-specific threshold
    - If below: include payload inline
    - If above: route to Abyss, include content_ref
    """
    
    # Routing thresholds by envelope type
    THRESHOLDS = {
        "output.profiling": 1024 * 1024,  # 1MB
        "output.governance": 100 * 1024,  # 100KB
        "output.presence": 1024 * 1024,  # 1MB
        "output.workspace": 100 * 1024,  # 100KB
        "output.cluster": 1024 * 1024,  # 1MB
        "output.determinism_check": 1024 * 1024,  # 1MB
        "output.lineage": 10 * 1024 * 1024,  # 10MB
        "output.test_results": 100 * 1024,  # 100KB
        "output.diagram": 1024 * 1024,  # 1MB
        "output.runtime_status": 1024 * 1024,  # 1MB
        "language.ir_dump": 10 * 1024 * 1024,  # 10MB
        "language.effective_ir_dump": 10 * 1024 * 1024,  # 10MB
        "language.trace": 10 * 1024 * 1024,  # 10MB
    }
    
    @staticmethod
    def estimate_payload_size(payload: Dict[str, Any]) -> int:
        """Estimate payload size in bytes.
        
        Args:
            payload: Payload dict
            
        Returns:
            Approximate size in bytes
        """
        json_str = json.dumps(payload, separators=(",", ":"))
        return len(json_str.encode())
    
    @staticmethod
    def should_route_to_abyss(
        envelope_type: str,
        payload: Dict[str, Any],
    ) -> bool:
        """Determine if payload should be routed to Abyss.
        
        Args:
            envelope_type: Envelope type
            payload: Payload dict
            
        Returns:
            True if payload exceeds threshold
        """
        threshold = PayloadRouter.THRESHOLDS.get(envelope_type, None)
        if threshold is None:
            return False  # No Abyss routing for this type
        
        payload_size = PayloadRouter.estimate_payload_size(payload)
        return payload_size > threshold
    
    @staticmethod
    def get_threshold(envelope_type: str) -> int:
        """Get routing threshold for envelope type.
        
        Args:
            envelope_type: Envelope type
            
        Returns:
            Threshold in bytes (0 if no routing)
        """
        return PayloadRouter.THRESHOLDS.get(envelope_type, 0)
    
    @staticmethod
    def split_payload(
        envelope_type: str,
        payload: Dict[str, Any],
    ) -> Tuple[Dict[str, Any], Optional[ContentRef]]:
        """Split payload into inline and Abyss parts.
        
        Args:
            envelope_type: Envelope type
            payload: Full payload dict
            
        Returns:
            (inline_payload, content_ref_or_none)
        """
        if not PayloadRouter.should_route_to_abyss(envelope_type, payload):
            # Keep inline
            return payload, None
        
        # Route to Abyss
        # In real implementation, this would call Abyss.put()
        # For now, return signal that routing should occur
        return {}, ContentRef(
            abyss_ref="abyss://placeholder/object",
            content_hash="placeholder_hash",
            content_size=PayloadRouter.estimate_payload_size(payload),
            content_kind="json",
        )
