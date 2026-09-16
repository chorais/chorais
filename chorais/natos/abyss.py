"""Abyss — Object Store for Large/Unstructured/Binary Outputs.

Abyss provides:
- Deterministic object storage with integrity verification
- Lazy-loadable references (AbyssRef)
- Governance and encryption hooks
- Least-privilege access control
- Provenance and cluster metadata

Every Abyss object includes:
- abyss_id: Unique object identifier
- execution_id: Deterministic execution ID (stable under replay)
- object_id: Object identifier
- kind: Object type (binary, text, json, embedding, audio, etc.)
- hash: SHA256 for integrity
- size: Object size in bytes
- encryption: Optional encryption metadata
- provenance: Fragment tracking object origin
- governance: Fragment tracking access control
"""

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any, Dict, Optional, BinaryIO, List, Tuple
from abc import ABC, abstractmethod
import hashlib
import json
from datetime import datetime, timezone
import re


# ============================================================================
# ABYSS OBJECT TYPES & REFERENCES
# ============================================================================

class AbyssObjectKind(str, Enum):
    """Types of objects stored in Abyss."""
    BINARY = "binary"
    TEXT = "text"
    JSON = "json"
    EMBEDDING = "embedding"
    AUDIO = "audio"
    IMAGE = "image"
    VIDEO = "video"
    TRACE = "trace"
    EXECUTION_LOG = "execution_log"
    MEMORY_SNAPSHOT = "memory_snapshot"
    LARGE_PAYLOAD = "large_payload"
    DIAGRAM = "diagram"  # NEW: Visual diagrams (Mermaid, SVG, etc.)


@dataclass(frozen=True)
class ParsedAbyssRef:
    """Parsed Abyss reference with explicit components.
    
    Grammar: abyss://<namespace>/<folder path>/<type>/<object name>@v<version>
    """
    namespace: str  # exec, user, system, or custom
    folder_path: List[str]  # Arbitrary depth, human-friendly
    type: str  # dataset, diagram, trace, payload, etc.
    object_name: str  # Object identifier
    version: Optional[int] = None  # None or >= 1
    
    def to_uri(self) -> str:
        """Convert to canonical URI format."""
        parts = [self.namespace]
        if self.folder_path:
            parts.extend(self.folder_path)
        parts.extend([self.type, self.object_name])
        
        uri = "abyss://" + "/".join(parts)
        if self.version is not None:
            uri += f"@v{self.version}"
        return uri
    
    def __str__(self) -> str:
        return self.to_uri()


@dataclass(frozen=True)
class AbyssRef:
    """Reference to an object in Abyss (v1 backward compatible).
    
    v1 Format: abyss://<execution_id>/<object_id>
    v2 Format: abyss://<namespace>/<folder path>/<type>/<object name>@v<version>
    """
    execution_id: str
    object_id: str

    def to_uri(self) -> str:
        """Convert to URI format (v1)."""
        return f"abyss://{self.execution_id}/{self.object_id}"

    @classmethod
    def from_uri(cls, uri: str) -> "AbyssRef":
        """Parse URI format (v1 backward compatible)."""
        if not uri.startswith("abyss://"):
            raise ValueError(f"Invalid Abyss URI: {uri}")
        parts = uri[8:].split("/")
        if len(parts) < 2:
            raise ValueError(f"Invalid Abyss URI: {uri}")
        return cls(execution_id=parts[0], object_id=parts[1])

    def __str__(self) -> str:
        return self.to_uri()


# ============================================================================
# ABYSS METADATA
# ============================================================================

@dataclass(frozen=True)
class EncryptionMetadata:
    """Optional encryption metadata for Abyss objects."""
    algorithm: str  # "aes-256-gcm", "none", etc.
    key_id: Optional[str] = None
    iv: Optional[str] = None


@dataclass
class AbyssMetadata:
    """Metadata for an Abyss object."""
    abyss_id: str  # Unique identifier
    execution_id: str  # Deterministic execution ID
    object_id: str  # Object identifier
    kind: AbyssObjectKind
    hash: str  # SHA256
    size: int  # Bytes
    created_at: str  # ISO timestamp
    encryption: Optional[EncryptionMetadata] = None
    provenance: Dict[str, Any] = field(default_factory=dict)
    governance: Dict[str, Any] = field(default_factory=dict)
    
    # Phase 8B: Versioning support
    namespace: str = "exec"  # exec, user, system, or custom
    folder_path: List[str] = field(default_factory=list)  # e.g., ["datasets", "2026"]
    object_type: str = "payload"  # dataset, diagram, trace, etc.
    version: int = 1  # Object version (immutable per object)

    def to_dict(self) -> Dict[str, Any]:
        """Convert metadata to dict."""
        result = {
            "abyss_id": self.abyss_id,
            "execution_id": self.execution_id,
            "object_id": self.object_id,
            "kind": self.kind.value,
            "hash": self.hash,
            "size": self.size,
            "created_at": self.created_at,
            # Phase 8B versioning
            "namespace": self.namespace,
            "folder_path": self.folder_path,
            "object_type": self.object_type,
            "version": self.version,
        }

        if self.encryption:
            result["encryption"] = asdict(self.encryption)

        if self.provenance:
            result["provenance"] = self.provenance

        if self.governance:
            result["governance"] = self.governance

        return result

    def to_json(self) -> str:
        """Serialize metadata to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)


# ============================================================================
# ABYSS OBJECT
# ============================================================================

@dataclass
class AbyssObject:
    """Object stored in Abyss."""
    metadata: AbyssMetadata
    data: Optional[bytes] = None  # None if not loaded (lazy)

    @property
    def ref(self) -> AbyssRef:
        """Get reference to this object."""
        return AbyssRef(
            execution_id=self.metadata.execution_id,
            object_id=self.metadata.object_id,
        )

    def is_loaded(self) -> bool:
        """Check if data is loaded."""
        return self.data is not None

    def get_data(self) -> bytes:
        """Get object data (must be loaded)."""
        if self.data is None:
            raise RuntimeError(f"Object {self.ref} not loaded")
        return self.data

    def set_data(self, data: bytes) -> None:
        """Set object data."""
        self.data = data


# ============================================================================
# ABYSS MIXIN FOR ENVELOPES
# ============================================================================

class AbyssMixin:
    """Mixin for objects that support Abyss references."""

    def to_abyss_ref(self) -> AbyssRef:
        """Convert object to Abyss reference.
        
        Subclasses must implement this.
        """
        raise NotImplementedError

    def to_abyss_object(self, execution_id: str) -> AbyssObject:
        """Convert object to Abyss object.
        
        Subclasses must implement this.
        """
        raise NotImplementedError


# ============================================================================
# ABYSS BASE CLASS
# ============================================================================

class Abyss(ABC):
    """Abstract base class for Abyss object store.
    
    Implementations must:
    - Enforce governance
    - Ensure least-privilege access
    - Verify integrity (hash)
    - Support encryption hooks
    - Maintain deterministic identity
    """

    @staticmethod
    def generate_deterministic_object_id(data: bytes) -> str:
        """Generate deterministic object_id from data.
        
        Rules:
        - object_id = sha256(data)[0:32]
        - Stable across runs
        - No timestamps or randomness
        
        Args:
            data: Raw bytes of object
            
        Returns:
            Deterministic object_id (first 32 chars of SHA256)
        """
        data_hash = hashlib.sha256(data).hexdigest()
        return data_hash[:32]

    @staticmethod
    def generate_deterministic_abyss_id(
        execution_id: str,
        object_id: str,
    ) -> str:
        """Generate deterministic abyss_id.
        
        Rules:
        - abyss_id = sha256(execution_id + object_id)[0:32]
        - Stable across runs
        - No randomness
        
        Args:
            execution_id: Execution context ID
            object_id: Object identifier
            
        Returns:
            Deterministic abyss_id (first 32 chars of SHA256)
        """
        combined = f"{execution_id}{object_id}"
        id_hash = hashlib.sha256(combined.encode()).hexdigest()
        return id_hash[:32]

    @abstractmethod
    def put(
        self,
        execution_id: str,
        object_id: str,
        data: bytes,
        kind: AbyssObjectKind,
        metadata: Optional[Dict[str, Any]] = None,
        encryption: Optional[EncryptionMetadata] = None,
    ) -> AbyssRef:
        """Store object in Abyss.
        
        Returns AbyssRef for later retrieval.
        """
        pass

    @abstractmethod
    def get(
        self,
        ref: AbyssRef,
        mode: str = "full",  # "metadata_only" or "full"
    ) -> AbyssObject:
        """Retrieve object from Abyss."""
        pass

    @abstractmethod
    def exists(self, ref: AbyssRef) -> bool:
        """Check if object exists in Abyss."""
        pass

    @abstractmethod
    def list(
        self,
        execution_id: Optional[str] = None,
        kind: Optional[AbyssObjectKind] = None,
    ) -> list[AbyssRef]:
        """List objects in Abyss.
        
        Optionally filter by execution_id and/or kind.
        """
        pass

    @abstractmethod
    def delete(self, ref: AbyssRef) -> None:
        """Delete object from Abyss."""
        pass

    # ========================================================================
    # PHASE 8B: VERSIONED STORAGE INTERFACE
    # ========================================================================

    @abstractmethod
    def store_versioned(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
        version: int,
        data: bytes,
        kind: AbyssObjectKind,
        metadata: Optional[Dict[str, Any]] = None,
        encryption: Optional[EncryptionMetadata] = None,
    ) -> str:
        """Store versioned object.
        
        Args:
            namespace: Namespace (exec, user, system, custom)
            folder_path: Folder path segments
            object_type: Object type
            object_name: Object name
            version: Object version (immutable)
            data: Object data
            kind: Object kind
            metadata: Optional metadata
            encryption: Optional encryption
            
        Returns:
            Canonical Abyss URI
        """
        pass

    @abstractmethod
    def retrieve_versioned(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
        version: Optional[int] = None,
    ) -> Tuple[bytes, AbyssMetadata]:
        """Retrieve versioned object.
        
        Args:
            namespace: Namespace
            folder_path: Folder path
            object_type: Object type
            object_name: Object name
            version: Specific version (or None for latest)
            
        Returns:
            Tuple of (data, metadata)
        """
        pass

    @abstractmethod
    def list_versions(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
    ) -> List[int]:
        """List all versions of an object.
        
        Returns:
            List of available versions
        """
        pass

    def compute_hash(self, data: bytes) -> str:
        """Compute SHA256 hash of data."""
        return hashlib.sha256(data).hexdigest()

    def verify_integrity(self, ref: AbyssRef, data: bytes, expected_hash: str) -> bool:
        """Verify object integrity."""
        actual_hash = self.compute_hash(data)
        return actual_hash == expected_hash


# ============================================================================
# PHASE 8B: ABYSS VERSIONING & NAMESPACE SUPPORT
# ============================================================================

def parse_abyss_ref(uri: str) -> ParsedAbyssRef:
    """Parse an Abyss URI into components.
    
    Supports:
    - v2: abyss://namespace/folder/path/type/object@vN
    - v1 fallback: abyss://exec/execution_id/object_id
    
    Args:
        uri: Abyss URI string
        
    Returns:
        ParsedAbyssRef with all components
        
    Raises:
        ValueError: If URI is malformed
    """
    if not uri.startswith("abyss://"):
        raise ValueError(f"Invalid Abyss URI: {uri}")
    
    uri_path = uri[8:]  # Remove "abyss://"
    
    # Parse version from object name (e.g., "object@v2")
    version = None
    if "@v" in uri_path:
        uri_path, version_str = uri_path.rsplit("@v", 1)
        try:
            version = int(version_str)
        except ValueError:
            raise ValueError(f"Invalid version in URI: {uri}")
    
    # Split path into components
    parts = uri_path.split("/")
    
    if len(parts) < 2:
        raise ValueError(f"Invalid Abyss URI (too few parts): {uri}")
    
    namespace = parts[0]
    
    # Last part is object_name, second-to-last is type
    if len(parts) < 3:
        raise ValueError(f"Invalid Abyss URI (missing type/object): {uri}")
    
    object_name = parts[-1]
    object_type = parts[-2]
    folder_path = parts[1:-2]  # Everything in between
    
    return ParsedAbyssRef(
        namespace=namespace,
        folder_path=folder_path,
        type=object_type,
        object_name=object_name,
        version=version,
    )


def build_abyss_ref(
    namespace: str,
    folder_path: List[str],
    object_type: str,
    object_name: str,
    version: int,
) -> str:
    """Build canonical Abyss URI from components.
    
    Args:
        namespace: Namespace (exec, user, system, or custom)
        folder_path: List of path segments
        object_type: Object type (dataset, diagram, etc.)
        object_name: Object name
        version: Object version (>= 1)
        
    Returns:
        Canonical Abyss URI string
    """
    if version < 1:
        raise ValueError(f"Invalid version: {version} (must be >= 1)")
    
    # Build path: namespace/folder/.../type/object@vN
    parts = [namespace] + folder_path + [object_type, object_name]
    path = "/".join(parts)
    
    return f"abyss://{path}@v{version}"


class VersionRegistry:
    """Registry for object version information.
    
    Maps (namespace, folder_path, type, object_name) → latest_version
    """
    
    def __init__(self):
        """Initialize registry."""
        self.versions: Dict[str, int] = {}
    
    def get_key(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
    ) -> str:
        """Get registry key for object."""
        folder_str = "/".join(folder_path) if folder_path else ""
        return f"{namespace}/{folder_str}/{object_type}/{object_name}"
    
    def register_version(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
        version: int,
    ) -> None:
        """Register a version."""
        key = self.get_key(namespace, folder_path, object_type, object_name)
        current = self.versions.get(key, 0)
        self.versions[key] = max(current, version)
    
    def get_latest_version(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
    ) -> int:
        """Get latest version (defaults to 1)."""
        key = self.get_key(namespace, folder_path, object_type, object_name)
        return self.versions.get(key, 1)
    
    def negotiate_version(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
        producer_version: Optional[int] = None,
        consumer_version: Optional[int] = None,
    ) -> int:
        """Negotiate version between producer and consumer.
        
        Uses minimum version for maximum compatibility (deterministic).
        
        Args:
            namespace: Namespace
            folder_path: Folder path
            object_type: Object type
            object_name: Object name
            producer_version: Producer's supported version (or None)
            consumer_version: Consumer's supported version (or None)
            
        Returns:
            Agreed version (deterministic minimum)
        """
        latest = self.get_latest_version(
            namespace, folder_path, object_type, object_name
        )
        
        # Determine version
        if producer_version is not None and consumer_version is not None:
            # Both specified: choose minimum for compatibility
            return min(producer_version, consumer_version)
        elif producer_version is not None:
            # Only producer specified
            return producer_version
        elif consumer_version is not None:
            # Only consumer specified
            return consumer_version
        else:
            # Neither specified: use latest
            return latest


# Global version registry
_version_registry = VersionRegistry()


def get_version_registry() -> VersionRegistry:
    """Get global version registry singleton."""
    return _version_registry


# ============================================================================
# LARGE-PAYLOAD ROUTING
# ============================================================================

class AbyssPayloadRouting:
    """Routing rules for large payloads to Abyss.
    
    Thresholds determine when payloads are stored in Abyss
    instead of inline in the envelope.
    """

    # Deterministic thresholds (no dynamic values)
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
    def should_route_to_abyss(
        envelope_type: str,
        payload_bytes: int,
    ) -> bool:
        """Determine if payload should be routed to Abyss.
        
        Args:
            envelope_type: Envelope type (e.g., "output.profiling")
            payload_bytes: Size of payload in bytes
            
        Returns:
            True if payload exceeds threshold for envelope type
        """
        threshold = AbyssPayloadRouting.THRESHOLDS.get(envelope_type, None)
        if threshold is None:
            return False  # No Abyss routing for this type
        return payload_bytes > threshold

    @staticmethod
    def get_threshold(envelope_type: str) -> int:
        """Get routing threshold for envelope type.
        
        Args:
            envelope_type: Envelope type
            
        Returns:
            Threshold in bytes (or 0 if no routing)
        """
        return AbyssPayloadRouting.THRESHOLDS.get(envelope_type, 0)
