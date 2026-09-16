"""Hydration — Lazy Loading and Reference Resolution Semantics.

Hydration provides:
- hydrate(): Resolve references (including Abyss metadata)
- realise(): Optionally retrieve full payloads
- auto_hydrate policy per envelope type
- hydrate_mode: metadata_only, full_payload, lazy
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any
from .natos_envelope import NatosEnvelope, HydrationMode
from .abyss import Abyss, AbyssRef


@dataclass
class HydrationResult:
    """Result of hydration operation."""
    envelope: NatosEnvelope
    hydrated: bool
    mode: HydrationMode
    errors: list[str]  # Any errors during hydration


class Hydrator:
    """Handles lazy-loading and reference resolution for envelopes."""

    def __init__(self, abyss: Optional[Abyss] = None):
        """Initialize hydrator.
        
        Args:
            abyss: Optional Abyss instance for resolving references
        """
        self.abyss = abyss

    def hydrate(
        self,
        envelope: NatosEnvelope,
        mode: HydrationMode = HydrationMode.METADATA_ONLY,
    ) -> HydrationResult:
        """Resolve references in envelope.
        
        Args:
            envelope: Envelope to hydrate
            mode: Hydration mode
        
        Returns:
            HydrationResult with resolved envelope
        """
        errors = []
        hydrated = False

        try:
            # Check if envelope has Abyss reference
            if envelope.has_abyss_ref() and self.abyss:
                abyss_ref = AbyssRef.from_uri(envelope.abyss_ref)

                # Load Abyss object
                if mode == HydrationMode.METADATA_ONLY:
                    abyss_obj = self.abyss.get(abyss_ref, mode="metadata_only")
                elif mode == HydrationMode.FULL_PAYLOAD:
                    abyss_obj = self.abyss.get(abyss_ref, mode="full")
                else:  # LAZY
                    # Don't load anything for lazy mode
                    abyss_obj = None

                # Merge Abyss metadata into envelope
                if abyss_obj:
                    envelope.metadata["abyss_metadata"] = abyss_obj.metadata.to_dict()
                    if abyss_obj.is_loaded():
                        # Include payload reference
                        envelope.payload["abyss_payload_size"] = len(abyss_obj.data)
                        # Don't include actual payload for size reasons

                hydrated = True

        except Exception as e:
            errors.append(f"Hydration error: {str(e)}")

        return HydrationResult(
            envelope=envelope,
            hydrated=hydrated,
            mode=mode,
            errors=errors,
        )

    def realise(
        self,
        envelope: NatosEnvelope,
    ) -> bytes:
        """Retrieve full payload from Abyss.
        
        Args:
            envelope: Envelope with Abyss reference
        
        Returns:
            Full payload bytes
        
        Raises:
            RuntimeError if no Abyss reference or Abyss not available
        """
        if not envelope.has_abyss_ref():
            raise RuntimeError("Envelope has no Abyss reference")

        if not self.abyss:
            raise RuntimeError("Abyss instance not available")

        abyss_ref = AbyssRef.from_uri(envelope.abyss_ref)
        abyss_obj = self.abyss.get(abyss_ref, mode="full")

        return abyss_obj.get_data()

    def resolve_references(
        self,
        data: Dict[str, Any],
        mode: HydrationMode = HydrationMode.METADATA_ONLY,
    ) -> Dict[str, Any]:
        """Resolve all Abyss references in nested data structure.
        
        Args:
            data: Nested data structure
            mode: Hydration mode
        
        Returns:
            Data with resolved references
        """
        if not isinstance(data, dict):
            return data

        result = {}
        for key, value in data.items():
            if isinstance(value, str) and value.startswith("abyss://"):
                # This is an Abyss reference
                if self.abyss:
                    try:
                        ref = AbyssRef.from_uri(value)
                        abyss_obj = self.abyss.get(
                            ref,
                            mode="metadata_only" if mode == HydrationMode.METADATA_ONLY else "full",
                        )
                        result[key] = abyss_obj.metadata.to_dict()
                    except Exception:
                        result[key] = value  # Keep original if resolution fails
                else:
                    result[key] = value
            elif isinstance(value, dict):
                result[key] = self.resolve_references(value, mode)
            elif isinstance(value, list):
                result[key] = [
                    self.resolve_references(item, mode) if isinstance(item, dict) else item
                    for item in value
                ]
            else:
                result[key] = value

        return result

    def should_store_in_abyss(self, data: bytes, threshold: int = 10_000_000) -> bool:
        """Determine if data should be stored in Abyss.
        
        Default threshold: 10MB
        
        Args:
            data: Data to check
            threshold: Size threshold in bytes
        
        Returns:
            True if data exceeds threshold
        """
        return len(data) > threshold
