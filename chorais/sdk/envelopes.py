"""Typed Envelope Models — Phase 6 SDK Layer.

Provides strongly-typed envelope classes for every output type.
Each envelope type:
- Mirrors envelope payload structure exactly
- Includes type-checked fields
- Includes determinism validation
- Includes Abyss resolution hooks
- Includes canonical JSON serialization
- Includes formatter integration

Phase 6: Developer Experience & SDK Layer
"""

from typing import Any, Dict, Optional, List
from abc import ABC, abstractmethod
from datetime import datetime
import json
from hashlib import sha256

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType


# ============================================================================
# BASE ENVELOPE CLASS
# ============================================================================

class TypedEnvelope(ABC):
    """Base class for all typed envelope models."""

    def __init__(self, envelope: NatosEnvelope):
        """Initialize from NatosEnvelope."""
        self.envelope = envelope
        self.payload = envelope.payload
        self.metadata = envelope.metadata
        self.fragments = envelope.fragments

    @classmethod
    @abstractmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "TypedEnvelope":
        """Hydrate from NatosEnvelope."""
        pass

    @abstractmethod
    def validate(self) -> bool:
        """Validate determinism constraints."""
        pass

    @abstractmethod
    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve Abyss references (if any)."""
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Convert to canonical JSON (sorted keys)."""
        return self._sort_dict({
            "envelope_kind": self.envelope.envelope_kind.value,
            "envelope_type": self.envelope.envelope_type.value,
            "id": self.envelope.id,
            "trace_hash": self.envelope.trace_hash,
            "created_at": self.envelope.created_at,
            "metadata": self._sort_dict(self.metadata),
            "payload": self._sort_dict(self.payload),
        })

    def to_text(self) -> str:
        """Format as text using SDK formatter."""
        # This will be implemented by formatter registry
        # For now, return JSON representation
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dictionary keys for determinism."""
        if not isinstance(d, dict):
            return d
        return {
            k: TypedEnvelope._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }

    def _get_trace_hash(self) -> str:
        """Compute trace hash for determinism verification."""
        canonical = json.dumps(self.to_dict(), sort_keys=True).encode()
        return sha256(canonical).hexdigest()[:32]

    def _validate_sorted_keys(self, obj: Any) -> bool:
        """Verify all dict keys are sorted."""
        if isinstance(obj, dict):
            keys = list(obj.keys())
            if keys != sorted(keys):
                return False
            return all(self._validate_sorted_keys(v) for v in obj.values())
        elif isinstance(obj, list):
            return all(self._validate_sorted_keys(item) for item in obj)
        return True


# ============================================================================
# TYPED ENVELOPE IMPLEMENTATIONS
# ============================================================================

class ProfilingOutput(TypedEnvelope):
    """Performance profiling results envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "ProfilingOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate profiling data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "timing" not in self.payload:
            return False
        if "memory" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve any profiling data references."""
        if self.payload.get("abyss_ref"):
            # Would resolve large profiling data here
            pass


class GovernanceOutput(TypedEnvelope):
    """Governance and policy envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "GovernanceOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate governance data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "access_control" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve governance references."""
        if self.payload.get("abyss_ref"):
            pass


class PresenceOutput(TypedEnvelope):
    """Distributed mesh presence envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "PresenceOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate presence data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "nodes" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve presence references."""
        if self.payload.get("abyss_ref"):
            pass


class WorkspaceOutput(TypedEnvelope):
    """Workspace manifest and asset envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "WorkspaceOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate workspace data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "name" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve workspace references."""
        if self.payload.get("abyss_ref"):
            pass


class ClusterOutput(TypedEnvelope):
    """Cluster topology and status envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "ClusterOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate cluster data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "nodes" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve cluster references."""
        if self.payload.get("abyss_ref"):
            pass


class DeterminismCheckOutput(TypedEnvelope):
    """Determinism verification results envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "DeterminismCheckOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate determinism check data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "execution_id" not in self.payload:
            return False
        if "deterministic" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve determinism check references."""
        if self.payload.get("abyss_ref"):
            pass


class LineageOutput(TypedEnvelope):
    """Execution lineage and dependency graph envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "LineageOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate lineage data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "nodes" not in self.payload:
            return False
        if "edges" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve lineage references."""
        if self.payload.get("abyss_ref"):
            pass


class TestResultsOutput(TypedEnvelope):
    """Test suite execution results envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "TestResultsOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate test results data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "total" not in self.payload:
            return False
        if "passed" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve test results references."""
        if self.payload.get("abyss_ref"):
            pass


class DiagramOutput(TypedEnvelope):
    """Visual diagram envelope (Mermaid, SVG, etc.)."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "DiagramOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate diagram data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "diagram_type" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve diagram references."""
        if self.payload.get("abyss_ref"):
            pass


class RuntimeStatusOutput(TypedEnvelope):
    """Runtime status and metrics envelope."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "RuntimeStatusOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate runtime status data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "status" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve runtime status references."""
        if self.payload.get("abyss_ref"):
            pass


class MessageEventOutput(TypedEnvelope):
    """Streaming message event envelope (JSON-Lines)."""

    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "MessageEventOutput":
        """Create from NatosEnvelope."""
        return cls(envelope)

    def validate(self) -> bool:
        """Validate message event data."""
        if not self._validate_sorted_keys(self.payload):
            return False
        if "sequence" not in self.payload:
            return False
        return True

    def resolve_abyss(self, virtual_abyss: Any) -> None:
        """Resolve message event references."""
        if self.payload.get("abyss_ref"):
            pass
