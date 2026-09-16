"""Envelope Hydration Helpers — Phase 6 SDK Layer.

Provides functions for hydrating envelopes from JSON:
- hydrate_from_json(): Convert JSON to typed envelope
- hydrate_from_dict(): Convert dict to typed envelope
- hydrate_with_abyss(): Resolve references via Abyss

Phase 6: Developer Experience & SDK Layer
"""

from typing import Dict, Any, Optional, Type, Union
import json

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType
from chorais.sdk.envelopes import (
    ProfilingOutput,
    GovernanceOutput,
    PresenceOutput,
    WorkspaceOutput,
    ClusterOutput,
    DeterminismCheckOutput,
    LineageOutput,
    TestResultsOutput,
    DiagramOutput,
    RuntimeStatusOutput,
    MessageEventOutput,
    TypedEnvelope,
)


# Mapping of envelope types to typed classes
ENVELOPE_TYPE_MAP: Dict[str, Type[TypedEnvelope]] = {
    NatosEnvelopeType.OUTPUT_PROFILING.value: ProfilingOutput,
    NatosEnvelopeType.OUTPUT_GOVERNANCE.value: GovernanceOutput,
    NatosEnvelopeType.OUTPUT_PRESENCE.value: PresenceOutput,
    NatosEnvelopeType.OUTPUT_WORKSPACE.value: WorkspaceOutput,
    NatosEnvelopeType.OUTPUT_CLUSTER.value: ClusterOutput,
    NatosEnvelopeType.OUTPUT_DETERMINISM_CHECK.value: DeterminismCheckOutput,
    NatosEnvelopeType.OUTPUT_LINEAGE.value: LineageOutput,
    NatosEnvelopeType.OUTPUT_TEST_RESULTS.value: TestResultsOutput,
    NatosEnvelopeType.OUTPUT_DIAGRAM.value: DiagramOutput,
    NatosEnvelopeType.OUTPUT_RUNTIME_STATUS.value: RuntimeStatusOutput,
    NatosEnvelopeType.MESSAGE_EVENT.value: MessageEventOutput,
}


class EnvelopeHydrator:
    """Hydrator for envelopes from various formats."""

    @staticmethod
    def hydrate_from_json(json_str: str) -> Optional[TypedEnvelope]:
        """Hydrate typed envelope from JSON string.
        
        Args:
            json_str: JSON string representation
            
        Returns:
            Typed envelope or None if parsing fails
        """
        try:
            data = json.loads(json_str)
            return EnvelopeHydrator.hydrate_from_dict(data)
        except (json.JSONDecodeError, ValueError):
            return None

    @staticmethod
    def hydrate_from_dict(data: Dict[str, Any]) -> Optional[TypedEnvelope]:
        """Hydrate typed envelope from dict.
        
        Args:
            data: Dict with envelope data
            
        Returns:
            Typed envelope or None if structure invalid
        """
        try:
            # Reconstruct NatosEnvelope
            from chorais.natos.natos_envelope import NatosEnvelopeKind, HydrationMode

            envelope_kind = NatosEnvelopeKind(data["envelope_kind"])
            envelope_type = NatosEnvelopeType(data["envelope_type"])

            envelope = NatosEnvelope(
                envelope_kind=envelope_kind,
                envelope_type=envelope_type,
                id=data["id"],
                trace_hash=data["trace_hash"],
                created_at=data["created_at"],
                natos_version=data.get("natos_version", "1.0.0"),
                metadata=data.get("metadata", {}),
                payload=data.get("payload", {}),
                abyss_ref=data.get("abyss_ref"),
            )

            # Get typed class
            envelope_type_str = envelope_type.value
            typed_class = ENVELOPE_TYPE_MAP.get(envelope_type_str)

            if not typed_class:
                # Return generic typed envelope for unknown types
                return ProfilingOutput.from_envelope(envelope)

            # Create typed envelope
            return typed_class.from_envelope(envelope)

        except (KeyError, ValueError, AttributeError):
            return None

    @staticmethod
    def hydrate_with_abyss(
        envelope: TypedEnvelope,
        virtual_abyss: Any,
    ) -> TypedEnvelope:
        """Resolve Abyss references in envelope.
        
        Args:
            envelope: Typed envelope with potential refs
            virtual_abyss: VirtualAbyss instance for resolution
            
        Returns:
            Envelope with resolved references
        """
        if not virtual_abyss:
            return envelope

        # Resolve Abyss references
        envelope.resolve_abyss(virtual_abyss)
        return envelope

    @staticmethod
    def validate_envelope(envelope: TypedEnvelope) -> bool:
        """Validate envelope structure and determinism.
        
        Args:
            envelope: Typed envelope to validate
            
        Returns:
            True if valid, False otherwise
        """
        try:
            return envelope.validate()
        except Exception:
            return False

    @staticmethod
    def get_typed_class(
        envelope_type: Union[str, NatosEnvelopeType]
    ) -> Optional[Type[TypedEnvelope]]:
        """Get typed envelope class for type.
        
        Args:
            envelope_type: Envelope type string or enum
            
        Returns:
            Typed envelope class or None
        """
        if isinstance(envelope_type, NatosEnvelopeType):
            envelope_type = envelope_type.value

        return ENVELOPE_TYPE_MAP.get(envelope_type)

    @staticmethod
    def register_envelope_type(
        envelope_type: str,
        typed_class: Type[TypedEnvelope],
    ) -> None:
        """Register custom envelope type.
        
        Args:
            envelope_type: Envelope type string
            typed_class: Typed envelope class
        """
        ENVELOPE_TYPE_MAP[envelope_type] = typed_class

    @staticmethod
    def list_envelope_types() -> list:
        """List all registered envelope types.
        
        Returns:
            List of envelope type strings
        """
        return sorted(ENVELOPE_TYPE_MAP.keys())
