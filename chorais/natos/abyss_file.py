"""FileAbyss — Filesystem-backed Abyss implementation.

Used for:
- Local development
- Testing
- GC reconciliation
- Debugging

Storage structure:
- <root>/<execution_id>/<object_id>.bin  (object data)
- <root>/<execution_id>/<object_id>.json (metadata)

Phase 8B versioning:
- <root>/<namespace>/<folder>/<type>/<object>@v<N>.bin
- <root>/<namespace>/<folder>/<type>/<object>@v<N>.json
"""

import os
import json
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime, timezone
from .abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
    EncryptionMetadata,
    build_abyss_ref,
    get_version_registry,
)


class FileAbyss(Abyss):
    """Filesystem-backed Abyss implementation."""

    def __init__(self, root: str):
        """Initialize FileAbyss.
        
        Args:
            root: Root directory for Abyss storage
        """
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def put(
        self,
        execution_id: str,
        object_id: str,
        data: bytes,
        kind: AbyssObjectKind,
        metadata: Optional[Dict[str, Any]] = None,
        encryption: Optional[EncryptionMetadata] = None,
    ) -> AbyssRef:
        """Store object in filesystem."""
        # Create execution directory
        exec_dir = self.root / execution_id
        exec_dir.mkdir(parents=True, exist_ok=True)

        # Write data
        data_path = exec_dir / f"{object_id}.bin"
        with open(data_path, "wb") as f:
            f.write(data)

        # Compute hash
        hash_value = self.compute_hash(data)

        # Create metadata
        abyss_metadata = AbyssMetadata(
            abyss_id=f"{execution_id}:{object_id}",
            execution_id=execution_id,
            object_id=object_id,
            kind=kind,
            hash=hash_value,
            size=len(data),
            created_at=self._now(),
            encryption=encryption,
            provenance=metadata.get("provenance", {}) if metadata else {},
            governance=metadata.get("governance", {}) if metadata else {},
        )

        # Write metadata
        meta_path = exec_dir / f"{object_id}.json"
        with open(meta_path, "w") as f:
            f.write(abyss_metadata.to_json())

        return AbyssRef(execution_id=execution_id, object_id=object_id)

    def get(
        self,
        ref: AbyssRef,
        mode: str = "full",
    ) -> AbyssObject:
        """Retrieve object from filesystem."""
        exec_dir = self.root / ref.execution_id
        meta_path = exec_dir / f"{ref.object_id}.json"

        if not meta_path.exists():
            raise FileNotFoundError(f"Abyss object not found: {ref}")

        # Load metadata
        with open(meta_path, "r") as f:
            meta_dict = json.load(f)

        # Reconstruct metadata
        encryption = None
        if "encryption" in meta_dict:
            enc = meta_dict["encryption"]
            encryption = EncryptionMetadata(
                algorithm=enc.get("algorithm"),
                key_id=enc.get("key_id"),
                iv=enc.get("iv"),
            )

        metadata = AbyssMetadata(
            abyss_id=meta_dict["abyss_id"],
            execution_id=meta_dict["execution_id"],
            object_id=meta_dict["object_id"],
            kind=AbyssObjectKind(meta_dict["kind"]),
            hash=meta_dict["hash"],
            size=meta_dict["size"],
            created_at=meta_dict["created_at"],
            encryption=encryption,
            provenance=meta_dict.get("provenance", {}),
            governance=meta_dict.get("governance", {}),
        )

        # Load data if requested
        data = None
        if mode == "full":
            data_path = exec_dir / f"{ref.object_id}.bin"
            if data_path.exists():
                with open(data_path, "rb") as f:
                    data = f.read()
                # Verify integrity
                if not self.verify_integrity(ref, data, metadata.hash):
                    raise RuntimeError(
                        f"Integrity check failed for {ref}: "
                        f"hash mismatch"
                    )

        return AbyssObject(metadata=metadata, data=data)

    def exists(self, ref: AbyssRef) -> bool:
        """Check if object exists."""
        exec_dir = self.root / ref.execution_id
        meta_path = exec_dir / f"{ref.object_id}.json"
        return meta_path.exists()

    def list(
        self,
        execution_id: Optional[str] = None,
        kind: Optional[AbyssObjectKind] = None,
    ) -> list[AbyssRef]:
        """List objects in Abyss."""
        refs = []

        if execution_id:
            # List specific execution
            exec_dir = self.root / execution_id
            if exec_dir.exists():
                for meta_file in exec_dir.glob("*.json"):
                    object_id = meta_file.stem
                    if kind:
                        # Load metadata to check kind
                        with open(meta_file, "r") as f:
                            meta_dict = json.load(f)
                        if meta_dict["kind"] == kind.value:
                            refs.append(AbyssRef(execution_id, object_id))
                    else:
                        refs.append(AbyssRef(execution_id, object_id))
        else:
            # List all executions
            for exec_dir in self.root.iterdir():
                if exec_dir.is_dir():
                    exec_id = exec_dir.name
                    for meta_file in exec_dir.glob("*.json"):
                        object_id = meta_file.stem
                        if kind:
                            # Load metadata to check kind
                            with open(meta_file, "r") as f:
                                meta_dict = json.load(f)
                            if meta_dict["kind"] == kind.value:
                                refs.append(AbyssRef(exec_id, object_id))
                        else:
                            refs.append(AbyssRef(exec_id, object_id))

        return sorted(refs, key=lambda r: (r.execution_id, r.object_id))

    def delete(self, ref: AbyssRef) -> None:
        """Delete object from filesystem."""
        exec_dir = self.root / ref.execution_id
        data_path = exec_dir / f"{ref.object_id}.bin"
        meta_path = exec_dir / f"{ref.object_id}.json"

        if data_path.exists():
            data_path.unlink()
        if meta_path.exists():
            meta_path.unlink()

        # Clean up empty directories
        try:
            exec_dir.rmdir()
        except OSError:
            pass  # Directory not empty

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
        """Store versioned object in filesystem.
        
        Storage path: <root>/<namespace>/<folder>/<type>/<object>@v<N>
        """
        if version < 1:
            raise ValueError(f"Invalid version: {version}")
        
        # Register version
        registry = get_version_registry()
        registry.register_version(namespace, folder_path, object_type, object_name, version)
        
        # Build canonical URI
        uri = build_abyss_ref(namespace, folder_path, object_type, object_name, version)
        
        # Build filesystem path
        path_parts = [namespace] + folder_path + [object_type]
        obj_dir = self.root.joinpath(*path_parts)
        obj_dir.mkdir(parents=True, exist_ok=True)
        
        # Object name with version suffix
        obj_filename = f"{object_name}@v{version}"
        data_path = obj_dir / f"{obj_filename}.bin"
        meta_path = obj_dir / f"{obj_filename}.json"
        
        # Write data
        with open(data_path, "wb") as f:
            f.write(data)
        
        # Compute hash
        content_hash = self.compute_hash(data)
        
        # Create metadata with versioning fields
        abyss_metadata = AbyssMetadata(
            abyss_id=f"{namespace}:{object_name}:v{version}",
            execution_id=namespace,
            object_id=object_name,
            kind=kind,
            hash=content_hash,
            size=len(data),
            created_at=self._now(),
            encryption=encryption,
            namespace=namespace,
            folder_path=folder_path,
            object_type=object_type,
            version=version,
            provenance=metadata.get("provenance", {}) if metadata else {},
            governance=metadata.get("governance", {}) if metadata else {},
        )
        
        # Write metadata
        with open(meta_path, "w") as f:
            f.write(abyss_metadata.to_json())
        
        return uri

    def retrieve_versioned(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
        version: Optional[int] = None,
    ) -> Tuple[bytes, AbyssMetadata]:
        """Retrieve versioned object from filesystem.
        
        Args:
            namespace: Namespace
            folder_path: Folder path
            object_type: Object type
            object_name: Object name
            version: Specific version (or None for latest)
            
        Returns:
            Tuple of (data, metadata)
        """
        registry = get_version_registry()
        
        # Determine version
        if version is None:
            version = registry.get_latest_version(
                namespace, folder_path, object_type, object_name
            )
        
        # Build filesystem path
        path_parts = [namespace] + folder_path + [object_type]
        obj_dir = self.root.joinpath(*path_parts)
        
        # Object name with version suffix
        obj_filename = f"{object_name}@v{version}"
        data_path = obj_dir / f"{obj_filename}.bin"
        meta_path = obj_dir / f"{obj_filename}.json"
        
        if not meta_path.exists():
            raise KeyError(f"Object not found: {namespace}/{'/'.join(folder_path)}/{object_type}/{object_name}@v{version}")
        
        # Load metadata
        with open(meta_path, "r") as f:
            meta_dict = json.load(f)
        
        # Reconstruct metadata
        encryption = None
        if "encryption" in meta_dict:
            enc = meta_dict["encryption"]
            encryption = EncryptionMetadata(
                algorithm=enc.get("algorithm"),
                key_id=enc.get("key_id"),
                iv=enc.get("iv"),
            )
        
        metadata = AbyssMetadata(
            abyss_id=meta_dict["abyss_id"],
            execution_id=meta_dict["execution_id"],
            object_id=meta_dict["object_id"],
            kind=AbyssObjectKind(meta_dict["kind"]),
            hash=meta_dict["hash"],
            size=meta_dict["size"],
            created_at=meta_dict["created_at"],
            encryption=encryption,
            namespace=meta_dict.get("namespace", namespace),
            folder_path=meta_dict.get("folder_path", folder_path),
            object_type=meta_dict.get("object_type", object_type),
            version=meta_dict.get("version", version),
            provenance=meta_dict.get("provenance", {}),
            governance=meta_dict.get("governance", {}),
        )
        
        # Load data
        if not data_path.exists():
            raise RuntimeError(f"Data file not found for object: {meta_path}")
        
        with open(data_path, "rb") as f:
            data = f.read()
        
        # Verify integrity
        if not self.verify_integrity(AbyssRef("dummy", "dummy"), data, metadata.hash):
            raise RuntimeError(
                f"Integrity check failed for {obj_filename}: hash mismatch"
            )
        
        return data, metadata

    def list_versions(
        self,
        namespace: str,
        folder_path: List[str],
        object_type: str,
        object_name: str,
    ) -> List[int]:
        """List all versions of an object in filesystem.
        
        Returns:
            List of available versions (sorted)
        """
        versions = []
        
        # Build filesystem path
        path_parts = [namespace] + folder_path + [object_type]
        obj_dir = self.root.joinpath(*path_parts)
        
        if not obj_dir.exists():
            return []
        
        # Find all versions of this object
        pattern = f"{object_name}@v*.json"
        for meta_file in obj_dir.glob(pattern):
            # Extract version from filename: object@vN.json
            stem = meta_file.stem
            if "@v" in stem:
                try:
                    version_str = stem.split("@v")[1]
                    version = int(version_str)
                    versions.append(version)
                except (ValueError, IndexError):
                    pass  # Skip malformed filenames
        
        return sorted(versions)

    @staticmethod
    def _now() -> str:
        """Get current ISO timestamp."""
        return datetime.now(timezone.utc).isoformat()
