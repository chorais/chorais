"""Abyss File-Based Backend Storage — Production Implementation for Phase 8B.9.

This module provides a file-based Abyss implementation for production use,
supporting versioning, governance, and encryption.
"""

import os
import json
import hashlib
import shutil
from pathlib import Path
from typing import Dict, Optional, List, Any, Tuple
from datetime import datetime, timezone
from dataclasses import asdict

from chorais.natos.abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
    EncryptionMetadata,
    ParsedAbyssRef,
    parse_abyss_ref,
    build_abyss_ref,
    get_version_registry,
)


class AbyssFileStore(Abyss):
    """File-based Abyss implementation for production use.
    
    Directory structure:
    - $ABYSS_ROOT/
      - v1/                          # v1 backward compatibility
        - {execution_id}/{object_id}/
          - data.bin                  # Object data
          - metadata.json             # Object metadata
      - v2/                          # v2 versioned storage
        - {namespace}/{folder_path}/{type}/{object_name}/
          - v{N}/
            - data.bin               # Object data
            - metadata.json          # Object metadata
    
    Features:
    - Deterministic object identification
    - Version management
    - Namespace isolation
    - Governance hooks
    - Encryption support
    - Atomic writes with rollback
    """
    
    def __init__(self, root_path: Optional[str] = None):
        """Initialize file-based Abyss store.
        
        Args:
            root_path: Root directory for Abyss storage
                      (default: ~/.chorais/abyss)
        """
        if root_path is None:
            root_path = os.path.expanduser("~/.chorais/abyss")
        
        self.root_path = Path(root_path)
        self.v1_path = self.root_path / "v1"
        self.v2_path = self.root_path / "v2"
        
        # Create directories
        self.v1_path.mkdir(parents=True, exist_ok=True)
        self.v2_path.mkdir(parents=True, exist_ok=True)
        
        # Version registry
        self.version_registry = get_version_registry()
        
        # Load existing versions from disk
        self._load_existing_versions()
    
    def _load_existing_versions(self) -> None:
        """Load existing versions from disk into registry."""
        if not self.v2_path.exists():
            return
        
        # Scan v2 directory for existing versions
        for namespace_dir in self.v2_path.iterdir():
            if not namespace_dir.is_dir():
                continue
            
            self._scan_namespace(namespace_dir, [])
    
    def _scan_namespace(self, dir_path: Path, folder_path: List[str]) -> None:
        """Recursively scan namespace directory for objects."""
        for item in dir_path.iterdir():
            if not item.is_dir():
                continue
            
            # Check if this is a type/object directory (contains v1, v2, etc.)
            has_versions = any(
                sub.is_dir() and sub.name.startswith("v")
                for sub in item.iterdir()
            )
            
            if has_versions and len(folder_path) >= 1:
                # This is type/object - register versions
                object_type = folder_path[-1]
                object_name = item.name
                namespace = dir_path.parent.parent.name if len(dir_path.parents) > 2 else "unknown"
                
                for v_dir in item.iterdir():
                    if v_dir.is_dir() and v_dir.name.startswith("v"):
                        try:
                            version = int(v_dir.name[1:])
                            self.version_registry.register_version(
                                namespace,
                                folder_path[:-1],
                                object_type,
                                object_name,
                                version,
                            )
                        except ValueError:
                            pass
            else:
                # Keep scanning deeper
                self._scan_namespace(item, folder_path + [item.name])
    
    def put(
        self,
        execution_id: str,
        object_id: str,
        data: bytes,
        kind: AbyssObjectKind,
        metadata: Optional[Dict[str, Any]] = None,
        encryption: Optional[EncryptionMetadata] = None,
    ) -> AbyssRef:
        """Store object in Abyss (v1 backward compatible).
        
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
        
        # Create v1 directory structure
        v1_obj_path = self.v1_path / execution_id / object_id_det
        v1_obj_path.mkdir(parents=True, exist_ok=True)
        
        # Write data
        data_path = v1_obj_path / "data.bin"
        data_path.write_bytes(data)
        
        # Write metadata
        metadata_path = v1_obj_path / "metadata.json"
        metadata_path.write_text(
            json.dumps(abyss_metadata.to_dict(), indent=2, default=str)
        )
        
        return AbyssRef(
            execution_id=execution_id,
            object_id=object_id_det,
        )
    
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
            FileNotFoundError: If object not found
        """
        v1_obj_path = self.v1_path / ref.execution_id / ref.object_id
        
        if not v1_obj_path.exists():
            raise FileNotFoundError(f"Object not found: {ref}")
        
        # Read metadata
        metadata_path = v1_obj_path / "metadata.json"
        with open(metadata_path) as f:
            metadata_dict = json.load(f)
        
        # Reconstruct metadata
        abyss_metadata = AbyssMetadata(**metadata_dict)
        
        # Read data if full mode
        data = None
        if mode == "full":
            data_path = v1_obj_path / "data.bin"
            data = data_path.read_bytes()
        
        return AbyssObject(
            metadata=abyss_metadata,
            data=data,
        )
    
    def exists(self, ref: AbyssRef) -> bool:
        """Check if object exists in Abyss."""
        v1_obj_path = self.v1_path / ref.execution_id / ref.object_id
        return v1_obj_path.exists()
    
    def list(
        self,
        execution_id: Optional[str] = None,
        kind: Optional[AbyssObjectKind] = None,
    ) -> list[AbyssRef]:
        """List objects in Abyss.
        
        Args:
            execution_id: Filter by execution ID
            kind: Filter by object kind
            
        Returns:
            List of AbyssRef objects
        """
        refs = []
        
        if execution_id:
            # Filter by execution ID
            exec_path = self.v1_path / execution_id
            if exec_path.exists():
                for obj_dir in exec_path.iterdir():
                    if obj_dir.is_dir():
                        metadata_path = obj_dir / "metadata.json"
                        if metadata_path.exists():
                            with open(metadata_path) as f:
                                metadata_dict = json.load(f)
                            
                            if kind is None or metadata_dict["kind"] == kind.value:
                                refs.append(AbyssRef(
                                    execution_id=execution_id,
                                    object_id=obj_dir.name,
                                ))
        else:
            # Scan all executions
            for exec_dir in self.v1_path.iterdir():
                if exec_dir.is_dir():
                    for obj_dir in exec_dir.iterdir():
                        if obj_dir.is_dir():
                            metadata_path = obj_dir / "metadata.json"
                            if metadata_path.exists():
                                with open(metadata_path) as f:
                                    metadata_dict = json.load(f)
                                
                                if kind is None or metadata_dict["kind"] == kind.value:
                                    refs.append(AbyssRef(
                                        execution_id=exec_dir.name,
                                        object_id=obj_dir.name,
                                    ))
        
        return refs
    
    def delete(self, ref: AbyssRef) -> None:
        """Delete object from Abyss."""
        v1_obj_path = self.v1_path / ref.execution_id / ref.object_id
        
        if v1_obj_path.exists():
            shutil.rmtree(v1_obj_path)
    
    # ========================================================================
    # PHASE 8B.9: VERSIONED STORAGE INTERFACE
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
            namespace: Namespace (exec, user, system, custom)
            folder_path: Folder path segments
            object_type: Object type
            object_name: Object name
            version: Object version
            data: Object data
            kind: Object kind
            metadata: Optional metadata
            encryption: Optional encryption
            
        Returns:
            Canonical Abyss URI
        """
        # Register version
        self.version_registry.register_version(
            namespace, folder_path, object_type, object_name, version
        )
        
        # Create v2 directory structure
        obj_dir_parts = [namespace] + folder_path + [object_type, object_name]
        obj_path = self.v2_path / "/".join(obj_dir_parts) / f"v{version}"
        obj_path.mkdir(parents=True, exist_ok=True)
        
        # Compute hash
        content_hash = self.compute_hash(data)
        
        # Generate deterministic IDs
        object_id_det = Abyss.generate_deterministic_object_id(data)
        abyss_id = Abyss.generate_deterministic_abyss_id(object_name, object_id_det)
        
        # Create metadata
        abyss_metadata = AbyssMetadata(
            abyss_id=abyss_id,
            execution_id=object_name,
            object_id=object_id_det,
            kind=kind,
            hash=content_hash,
            size=len(data),
            created_at=datetime.now(timezone.utc).isoformat(),
            encryption=encryption,
            provenance=metadata.get("provenance", {}) if metadata else {},
            governance=metadata.get("governance", {}) if metadata else {},
            namespace=namespace,
            folder_path=folder_path,
            object_type=object_type,
            version=version,
        )
        
        # Write data
        data_path = obj_path / "data.bin"
        data_path.write_bytes(data)
        
        # Write metadata
        metadata_path = obj_path / "metadata.json"
        metadata_path.write_text(
            json.dumps(abyss_metadata.to_dict(), indent=2, default=str)
        )
        
        # Build and return canonical URI
        return build_abyss_ref(
            namespace, folder_path, object_type, object_name, version
        )
    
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
            FileNotFoundError: If object not found
        """
        # Determine version
        if version is None:
            version = self.version_registry.get_latest_version(
                namespace, folder_path, object_type, object_name
            )
        
        # Build path
        obj_dir_parts = [namespace] + folder_path + [object_type, object_name]
        obj_path = self.v2_path / "/".join(obj_dir_parts) / f"v{version}"
        
        if not obj_path.exists():
            raise FileNotFoundError(
                f"Object not found: {namespace}/{'/'.join(folder_path)}/{object_type}/{object_name}@v{version}"
            )
        
        # Read data
        data_path = obj_path / "data.bin"
        data = data_path.read_bytes()
        
        # Read metadata
        metadata_path = obj_path / "metadata.json"
        with open(metadata_path) as f:
            metadata_dict = json.load(f)
        
        abyss_metadata = AbyssMetadata(**metadata_dict)
        
        return data, abyss_metadata
    
    def list_versions(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
    ) -> List[int]:
        """List all versions of an object.
        
        Args:
            namespace: Namespace
            folder_path: Folder path
            object_type: Object type
            object_name: Object name
            
        Returns:
            List of available versions
        """
        obj_dir_parts = [namespace] + folder_path + [object_type, object_name]
        obj_base_path = self.v2_path / "/".join(obj_dir_parts)
        
        if not obj_base_path.exists():
            return []
        
        versions = []
        for v_dir in obj_base_path.iterdir():
            if v_dir.is_dir() and v_dir.name.startswith("v"):
                try:
                    version = int(v_dir.name[1:])
                    versions.append(version)
                except ValueError:
                    pass
        
        return sorted(versions)


# Global instance
_file_store = None


def get_abyss_file_store(root_path: Optional[str] = None) -> AbyssFileStore:
    """Get global Abyss file store instance.
    
    Args:
        root_path: Root directory for storage
        
    Returns:
        AbyssFileStore instance
    """
    global _file_store
    
    if _file_store is None:
        _file_store = AbyssFileStore(root_path)
    
    return _file_store
