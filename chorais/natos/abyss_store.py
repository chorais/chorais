"""Abyss Store — In-Memory Implementation for Phase 5 Testing and Development.

This is a mock Abyss implementation that stores objects in memory.
Production implementations would use distributed storage (S3, etc.).
"""

from typing import Dict, Optional, List, Any, Tuple
from datetime import datetime, timezone
from chorais.natos.abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
    EncryptionMetadata,
    ParsedAbyssRef,
    build_abyss_ref,
    get_version_registry,
)


class AbyssStoreMock(Abyss):
    """In-memory Abyss implementation for testing and development.
    
    Stores objects in a dict indexed by AbyssRef.
    Suitable for single-process use.
    """
    
    def __init__(self):
        """Initialize in-memory store."""
        self.objects: Dict[str, AbyssObject] = {}
    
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
        
        Args:
            execution_id: Execution context ID
            object_id: Object identifier
            data: Object data
            kind: Object kind
            metadata: Optional metadata
            encryption: Optional encryption info
            
        Returns:
            AbyssRef for retrieval
        """
        # Generate deterministic IDs
        object_id_det = Abyss.generate_deterministic_object_id(data)
        abyss_id = Abyss.generate_deterministic_abyss_id(execution_id, object_id_det)
        
        # Compute hash
        content_hash = self.compute_hash(data)
        
        # Create metadata
        abyss_metadata = AbyssMetadata(
            abyss_id=abyss_id,
            execution_id=execution_id,
            object_id=object_id_det,
            kind=kind,
            hash=content_hash,
            size=len(data),
            created_at=datetime.now(timezone.utc).isoformat(),
            encryption=encryption,
            provenance=metadata.get("provenance", {}) if metadata else {},
            governance=metadata.get("governance", {}) if metadata else {},
        )
        
        # Create object
        abyss_object = AbyssObject(
            metadata=abyss_metadata,
            data=data,
        )
        
        # Store
        ref = abyss_object.ref
        self.objects[str(ref)] = abyss_object
        
        return ref
    
    def get(
        self,
        ref: AbyssRef,
        mode: str = "full",
    ) -> AbyssObject:
        """Retrieve object from Abyss.
        
        Args:
            ref: Abyss reference
            mode: "metadata_only" or "full"
            
        Returns:
            AbyssObject
            
        Raises:
            KeyError: If object not found
        """
        key = str(ref)
        if key not in self.objects:
            raise KeyError(f"Object not found: {key}")
        
        obj = self.objects[key]
        
        if mode == "metadata_only":
            # Return copy without data
            return AbyssObject(metadata=obj.metadata, data=None)
        else:
            return obj
    
    def exists(self, ref: AbyssRef) -> bool:
        """Check if object exists.
        
        Args:
            ref: Abyss reference
            
        Returns:
            True if exists
        """
        return str(ref) in self.objects
    
    def list(
        self,
        execution_id: Optional[str] = None,
        kind: Optional[AbyssObjectKind] = None,
    ) -> List[AbyssRef]:
        """List objects in Abyss.
        
        Args:
            execution_id: Optional filter by execution
            kind: Optional filter by kind
            
        Returns:
            List of AbyssRefs
        """
        results = []
        for obj in self.objects.values():
            if execution_id and obj.metadata.execution_id != execution_id:
                continue
            if kind and obj.metadata.kind != kind:
                continue
            results.append(obj.ref)
        return results
    
    def delete(self, ref: AbyssRef) -> None:
        """Delete object from Abyss.
        
        Args:
            ref: Abyss reference
        """
        key = str(ref)
        if key in self.objects:
            del self.objects[key]

    # ========================================================================
    # PHASE 8B: VERSIONED STORAGE
    # ========================================================================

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
            namespace: Namespace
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
        if version < 1:
            raise ValueError(f"Invalid version: {version}")
        
        # Register version
        registry = get_version_registry()
        registry.register_version(namespace, folder_path, object_type, object_name, version)
        
        # Build canonical URI
        uri = build_abyss_ref(namespace, folder_path, object_type, object_name, version)
        
        # Generate deterministic IDs
        combined = f"{uri}{len(data)}"
        abyss_id = Abyss.generate_deterministic_abyss_id(uri, object_name)
        content_hash = self.compute_hash(data)
        
        # Create metadata with versioning fields
        abyss_metadata = AbyssMetadata(
            abyss_id=abyss_id,
            execution_id=namespace,  # Use namespace for execution context
            object_id=object_name,
            kind=kind,
            hash=content_hash,
            size=len(data),
            created_at=datetime.now(timezone.utc).isoformat(),
            encryption=encryption,
            namespace=namespace,
            folder_path=folder_path,
            object_type=object_type,
            version=version,
            provenance=metadata.get("provenance", {}) if metadata else {},
            governance=metadata.get("governance", {}) if metadata else {},
        )
        
        # Create object
        abyss_object = AbyssObject(
            metadata=abyss_metadata,
            data=data,
        )
        
        # Store by URI
        self.objects[uri] = abyss_object
        
        return uri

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
            
        Raises:
            KeyError: If object not found
        """
        registry = get_version_registry()
        
        # Determine version
        if version is None:
            version = registry.get_latest_version(
                namespace, folder_path, object_type, object_name
            )
        
        # Build URI
        uri = build_abyss_ref(namespace, folder_path, object_type, object_name, version)
        
        # Retrieve
        if uri not in self.objects:
            raise KeyError(f"Object not found: {uri}")
        
        obj = self.objects[uri]
        
        if obj.data is None:
            raise RuntimeError(f"Object {uri} not loaded")
        
        return obj.data, obj.metadata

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
        versions = []
        for uri, obj in self.objects.items():
            meta = obj.metadata
            if (meta.namespace == namespace and
                meta.folder_path == folder_path and
                meta.object_type == object_type and
                meta.object_id == object_name):  # object_id is the object_name
                versions.append(meta.version)
        
        return sorted(versions)
    
    def stats(self) -> Dict[str, Any]:
        """Get store statistics.
        
        Returns:
            Dict with store info
        """
        total_size = sum(len(obj.data) if obj.data else 0 for obj in self.objects.values())
        return {
            "total_objects": len(self.objects),
            "total_size_bytes": total_size,
            "objects_by_kind": self._count_by_kind(),
        }
    
    def _count_by_kind(self) -> Dict[str, int]:
        """Count objects by kind."""
        counts = {}
        for obj in self.objects.values():
            kind = obj.metadata.kind.value
            counts[kind] = counts.get(kind, 0) + 1
        return counts


# Import after class definition to avoid circular imports
from typing import Any
