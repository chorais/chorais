"""NatosEnvelope — Unified, Deterministic Input/Output Notation.

Core envelope structure for all Chorais I/O. Ensures:
- Deterministic JSON serialization
- Stable identity under replay
- Composable fragments
- Lazy-loadable references via Abyss
- Sorted keys for reproducibility
"""

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any, Dict, Optional, Tuple, List
from datetime import datetime, timezone
import json
import hashlib
from uuid import UUID


# ============================================================================
# ENUMS FOR ENVELOPE CLASSIFICATION
# ============================================================================

class NatosEnvelopeKind(str, Enum):
    """Top-level envelope families."""
    RUNTIME = "runtime"
    LANGUAGE = "language"
    REGISTRY = "registry"
    MEMORY = "memory"
    CALL = "call"
    DELEGATION = "delegation"
    MESSAGE = "message"
    OUTPUT = "output"
    ABYSS = "abyss"


class NatosEnvelopeType(str, Enum):
    """Subtype taxonomy under each kind."""
    # Runtime
    RUNTIME_SUCCESS = "runtime.success"
    RUNTIME_ERROR = "runtime.error"
    RUNTIME_REPLAY = "runtime.replay"
    RUNTIME_EVENT = "runtime.event"

    # Language
    LANGUAGE_EXPLAIN = "language.explain"
    LANGUAGE_INSPECT = "language.inspect"
    LANGUAGE_IR_DUMP = "language.ir_dump"
    LANGUAGE_EFFECTIVE_IR_DUMP = "language.effective_ir_dump"
    LANGUAGE_TRACE = "language.trace"

    # Registry
    REGISTRY_PERSONA = "registry.persona"
    REGISTRY_PROFILE = "registry.profile"
    REGISTRY_PROVIDER = "registry.provider"
    REGISTRY_INSPECTION = "registry.inspection"

    # Memory
    MEMORY_EPHEMERAL = "memory.ephemeral"
    MEMORY_PERSISTENT = "memory.persistent"

    # Call
    CALL_PROVIDER = "call.provider"
    CALL_TOOL = "call.tool"
    CALL_PERSONA = "call.persona"

    # Delegation (M.4 S2 — Q-M4-1 Option C: NATOS is the inter-authority
    # lingua franca at boundary granularity; R1: V1-only extension, V2
    # untouched, no V3, no second delegation representation. Payload is the
    # D-3 boundary contract's canonical representation: NATOS begins at
    # delegation materialisation and ends at cognition boundary handling
    # (ADR-0092); cognition internals remain NATOS-free.)
    DELEGATION_REQUEST = "delegation.request"
    DELEGATION_RESPONSE = "delegation.response"

    # Message
    MESSAGE_MESH = "message.mesh"
    MESSAGE_WEBSOCKET = "message.websocket"
    MESSAGE_CLUSTER_EVENT = "message.cluster_event"
    MESSAGE_EVENT = "message.event"  # NEW: For streaming events (JSON-Lines)

    # Output
    OUTPUT_JSON = "output.json"
    OUTPUT_YAML = "output.yaml"
    OUTPUT_TEXT = "output.text"
    # NEW: Performance profiling with timing, memory, callstacks
    OUTPUT_PROFILING = "output.profiling"
    # NEW: Governance/policy inspection and compliance checks
    OUTPUT_GOVERNANCE = "output.governance"
    # NEW: Distributed mesh presence discovery
    OUTPUT_PRESENCE = "output.presence"
    # NEW: Workspace manifest and asset information
    OUTPUT_WORKSPACE = "output.workspace"
    # NEW: Cluster topology and node status
    OUTPUT_CLUSTER = "output.cluster"
    # NEW: Determinism verification results
    OUTPUT_DETERMINISM_CHECK = "output.determinism_check"
    # NEW: Execution lineage and dependency graph
    OUTPUT_LINEAGE = "output.lineage"
    # NEW: Test suite execution results
    OUTPUT_TEST_RESULTS = "output.test_results"
    # NEW: Visual diagrams (Mermaid, SVG, etc.)
    OUTPUT_DIAGRAM = "output.diagram"
    # NEW: Runtime status and metrics
    OUTPUT_RUNTIME_STATUS = "output.runtime_status"

    # Abyss
    ABYSS_REF = "abyss.ref"
    ABYSS_METADATA = "abyss.metadata"


class HydrationMode(str, Enum):
    """Reference resolution strategies."""
    METADATA_ONLY = "metadata_only"  # Only resolve metadata, not payloads
    FULL_PAYLOAD = "full_payload"     # Resolve metadata and payloads
    LAZY = "lazy"                      # Defer all resolution


# ============================================================================
# FRAGMENT DEFINITIONS
# ============================================================================

@dataclass(frozen=True)
class NatosFragment:
    """Composable envelope fragment.
    
    Fragments are embeddable metadata that can be included in any envelope.
    Fragments must be deterministic and JSON-serializable.
    """
    fragment_kind: str  # "governance", "provenance", "memory_ref", "safety", "ingress", "cluster"
    data: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert fragment to dict with sorted keys."""
        return {
            "fragment_kind": self.fragment_kind,
            "data": self._sort_dict(self.data),
        }

    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys."""
        if not isinstance(d, dict):
            return d
        return {
            k: NatosFragment._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }


# ============================================================================
# HYDRATION POLICY
# ============================================================================

@dataclass(frozen=True)
class HydrationPolicy:
    """Policy for automatic hydration per envelope type."""
    envelope_type: NatosEnvelopeType
    default_mode: HydrationMode = HydrationMode.METADATA_ONLY
    auto_hydrate_on_access: bool = True
    max_payload_size_bytes: int = 10_000_000  # 10MB default


# ============================================================================
# NATOS ENVELOPE
# ============================================================================

@dataclass
class NatosEnvelope:
    """Unified, deterministic envelope for all Chorais I/O.
    
    Fields:
    - natos_version: Envelope format version (always "1.0.0")
    - envelope_kind: Top-level family (runtime, language, registry, etc.)
    - envelope_type: Subtype (e.g., "runtime.success")
    - id: Deterministic, reproducible envelope ID
    - trace_hash: Hash of execution trace (for determinism verification)
    - created_at: ISO timestamp
    - envelope_version: Envelope type version (1, 2, etc.) — Phase 8B
    - metadata: Envelope metadata (always included)
    - payload: Main envelope data (may reference Abyss for large data)
    - fragments: Composable metadata fragments
    - fragment_versions: Version info for each fragment — Phase 8B
    - abyss_ref: Optional reference to Abyss object store
    """

    envelope_kind: NatosEnvelopeKind
    envelope_type: NatosEnvelopeType
    id: str  # Deterministic envelope ID
    trace_hash: str  # Deterministic execution trace hash
    created_at: str  # ISO timestamp
    natos_version: str = "1.0.0"
    envelope_version: int = 1  # NEW: Phase 8B — Envelope type version
    metadata: Dict[str, Any] = field(default_factory=dict)
    payload: Dict[str, Any] = field(default_factory=dict)
    fragments: Dict[str, NatosFragment] = field(default_factory=dict)
    fragment_versions: Dict[str, int] = field(default_factory=dict)  # NEW: Phase 8B
    abyss_ref: Optional[str] = None  # abyss://<execution_id>/<object_id>

    def to_dict(self) -> Dict[str, Any]:
        """Convert envelope to dict with sorted keys."""
        result = {
            "natos_version": self.natos_version,
            "envelope_kind": self.envelope_kind.value,
            "envelope_type": self.envelope_type.value,
            "envelope_version": self.envelope_version,  # NEW: Phase 8B
            "id": self.id,
            "trace_hash": self.trace_hash,
            "created_at": self.created_at,
            "metadata": self._sort_dict(self.metadata),
            "payload": self._sort_dict(self.payload),
        }

        # Add fragments if present
        if self.fragments:
            result["fragments"] = {
                k: v.to_dict() for k, v in sorted(self.fragments.items())
            }
        
        # Add fragment versions if present (NEW: Phase 8B)
        if self.fragment_versions:
            result["fragment_versions"] = dict(sorted(self.fragment_versions.items()))

        # Add abyss_ref if present
        if self.abyss_ref:
            result["abyss_ref"] = self.abyss_ref

        return result

    def to_json(self, indent: Optional[int] = None) -> str:
        """Serialize envelope to deterministic JSON string."""
        return json.dumps(
            self.to_dict(),
            sort_keys=True,
            indent=indent,
            separators=(",", ": "),
            default=str,
        )

    def to_canonical_hash(self) -> str:
        """Compute deterministic hash of envelope.
        
        Used to verify that envelopes are stable under replay.
        """
        json_str = self.to_json(indent=None)
        return hashlib.sha256(json_str.encode()).hexdigest()

    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys for determinism."""
        if not isinstance(d, dict):
            return d
        return {
            k: NatosEnvelope._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }

    @classmethod
    def create(
        cls,
        *,
        envelope_kind: NatosEnvelopeKind,
        envelope_type: NatosEnvelopeType,
        envelope_id: str,
        trace_hash: str,
        metadata: Dict[str, Any],
        payload: Dict[str, Any],
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_ref: Optional[str] = None,
        created_at: Optional[str] = None,
    ) -> "NatosEnvelope":
        """Factory method for creating envelopes."""
        if created_at is None:
            created_at = datetime.now(timezone.utc).isoformat()
        
        return cls(
            envelope_kind=envelope_kind,
            envelope_type=envelope_type,
            id=envelope_id,
            trace_hash=trace_hash,
            created_at=created_at,
            metadata=metadata,
            payload=payload,
            fragments=fragments or {},
            abyss_ref=abyss_ref,
        )

    def add_fragment(self, name: str, fragment: NatosFragment) -> "NatosEnvelope":
        """Add a fragment to this envelope."""
        self.fragments[name] = fragment
        return self

    def has_abyss_ref(self) -> bool:
        """Check if this envelope references Abyss."""
        return self.abyss_ref is not None

    def extract_execution_id(self) -> Optional[str]:
        """Extract execution_id from abyss_ref if present."""
        if not self.abyss_ref:
            return None
        # Format: abyss://<execution_id>/<object_id>
        parts = self.abyss_ref.split("/")
        if len(parts) >= 3:
            return parts[2]
        return None

    # ========================================================================
    # VERSIONING METHODS (Phase 8B)
    # ========================================================================

    def get_version(self) -> int:
        """Get envelope version.
        
        Returns:
            Envelope version (1, 2, etc.)
        """
        return self.envelope_version

    def set_version(self, version: int) -> "NatosEnvelope":
        """Set envelope version.
        
        Args:
            version: Version number
        
        Returns:
            Self for chaining
        """
        self.envelope_version = version
        return self

    def get_fragment_version(self, fragment_name: str) -> int:
        """Get fragment version.
        
        Args:
            fragment_name: Fragment name
        
        Returns:
            Fragment version (default 1)
        """
        return self.fragment_versions.get(fragment_name, 1)

    def set_fragment_version(
        self,
        fragment_name: str,
        version: int,
    ) -> "NatosEnvelope":
        """Set fragment version.
        
        Args:
            fragment_name: Fragment name
            version: Fragment version
        
        Returns:
            Self for chaining
        """
        self.fragment_versions[fragment_name] = version
        return self

    def get_versioned_abyss_ref(self) -> Optional[str]:
        """Get versioned Abyss reference.
        
        Abyss reference with version info (e.g., /abyss/v2/diagrams/d123).
        
        Returns:
            Versioned Abyss reference or None
        """
        if not self.abyss_ref:
            return None
        
        # Insert version into path
        # Original: abyss://node_001/v1/diagram/d12345
        # Versioned: abyss://node_001/v{envelope_version}/diagram/d12345
        if f"/v{self.envelope_version}/" in self.abyss_ref:
            return self.abyss_ref  # Already versioned
        
        # Replace v1 with current version if present
        versioned = self.abyss_ref.replace("/v1/", f"/v{self.envelope_version}/")
        return versioned

    def validate_version_consistency(self) -> Tuple[bool, str]:
        """Validate version consistency across envelope.
        
        Checks:
        - Envelope version is positive
        - Fragment versions match envelope version
        - Abyss reference version matches envelope version
        
        Returns:
            (is_valid, reason)
        """
        if self.envelope_version < 1:
            return False, f"Invalid envelope version: {self.envelope_version}"
        
        # Check fragment versions (they should be <= envelope version)
        for frag_name, frag_ver in self.fragment_versions.items():
            if frag_ver < 1:
                return False, f"Invalid fragment version for {frag_name}: {frag_ver}"
            if frag_ver > self.envelope_version:
                return False, f"Fragment {frag_name} version {frag_ver} > envelope version {self.envelope_version}"
        
        # Check Abyss reference version
        if self.abyss_ref:
            # Extract version from abyss_ref if present
            if "/v" in self.abyss_ref:
                parts = self.abyss_ref.split("/v")
                if len(parts) > 1:
                    try:
                        ref_version = int(parts[1].split("/")[0])
                        if ref_version != self.envelope_version:
                            return False, f"Abyss version {ref_version} != envelope version {self.envelope_version}"
                    except (ValueError, IndexError):
                        pass  # Can't extract version, skip check
        
        return True, "Valid"
