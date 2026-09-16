"""Abyss Resolution Helpers — Phase 6 SDK Layer.

Provides functions for resolving AbyssRefs within envelopes:
- resolve_ref(): Resolve single reference
- resolve_all_refs(): Resolve all references in envelope
- verify_integrity(): Verify SHA256 hashes
- enforce_governance(): Check access control

Uses VirtualAbyss from Phase 5B for mesh-wide resolution.

Phase 6: Developer Experience & SDK Layer
"""

from typing import Optional, Dict, Any
from chorais.natos.abyss import AbyssRef, AbyssObject


class AbyssResolver:
    """Resolver for Abyss references within envelopes."""

    def __init__(self, virtual_abyss: Any):
        """Initialize with VirtualAbyss instance.
        
        Args:
            virtual_abyss: VirtualAbyss instance from Phase 5B
        """
        self.virtual_abyss = virtual_abyss

    def resolve_ref(self, ref: AbyssRef) -> Optional[AbyssObject]:
        """Resolve single Abyss reference.
        
        Args:
            ref: AbyssRef to resolve
            
        Returns:
            Resolved AbyssObject or None if not found
            
        Raises:
            RuntimeError: If governance check fails
            RuntimeError: If integrity verification fails
        """
        if not self.virtual_abyss:
            return None

        # Use VirtualAbyss to resolve (handles governance and integrity)
        return self.virtual_abyss.resolve(ref)

    def resolve_all_refs(self, envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Resolve all AbyssRefs in envelope.
        
        Args:
            envelope: Envelope dict with potential abyss_ref fields
            
        Returns:
            Envelope with resolved references
        """
        if not self.virtual_abyss:
            return envelope

        resolved = envelope.copy()

        # Resolve payload abyss_ref if present
        if isinstance(resolved.get("payload"), dict):
            payload = resolved["payload"].copy()
            if "abyss_ref" in payload:
                try:
                    ref_uri = payload["abyss_ref"]
                    ref = self._parse_abyss_uri(ref_uri)
                    obj = self.resolve_ref(ref)
                    if obj:
                        # Replace ref with resolved data
                        payload["_resolved"] = {
                            "data": obj.data.hex() if isinstance(obj.data, bytes) else obj.data,
                            "hash": obj.metadata.hash,
                        }
                except Exception:
                    # If resolution fails, leave reference as-is
                    pass
            resolved["payload"] = payload

        return resolved

    def verify_integrity(self, obj: AbyssObject) -> bool:
        """Verify object integrity via SHA256.
        
        Args:
            obj: AbyssObject to verify
            
        Returns:
            True if integrity valid, False otherwise
        """
        from hashlib import sha256

        actual_hash = sha256(obj.data).hexdigest()[:32]
        expected_hash = obj.metadata.hash[:32]
        return actual_hash == expected_hash

    def enforce_governance(self, obj: AbyssObject) -> bool:
        """Check governance rules.
        
        Args:
            obj: AbyssObject to check
            
        Returns:
            True if governance allows access, False otherwise
        """
        governance = obj.metadata.governance
        if not governance:
            return True

        access_control = governance.get("access_control", {})
        return access_control.get("allowed", True)

    def _parse_abyss_uri(self, uri: str) -> AbyssRef:
        """Parse abyss:// URI.
        
        Args:
            uri: URI like "abyss://exec_id/obj_id"
            
        Returns:
            AbyssRef
        """
        if not uri.startswith("abyss://"):
            raise ValueError(f"Invalid Abyss URI: {uri}")

        parts = uri[8:].split("/")
        if len(parts) != 2:
            raise ValueError(f"Invalid Abyss URI format: {uri}")

        return AbyssRef(execution_id=parts[0], object_id=parts[1])

    def get_cache_stats(self) -> Dict[str, Any]:
        """Get VirtualAbyss cache statistics.
        
        Returns:
            Cache stats dict
        """
        if not self.virtual_abyss:
            return {}
        return self.virtual_abyss.cache.stats()

    def clear_cache(self) -> None:
        """Clear VirtualAbyss cache."""
        if self.virtual_abyss:
            self.virtual_abyss.cache.clear()
