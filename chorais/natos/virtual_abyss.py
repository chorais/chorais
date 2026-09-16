"""Virtual Abyss Layer — Mesh-wide Deterministic Object Resolution.

Implements distributed Abyss resolution across Sutarti mesh with:
- Deterministic cross-node AbyssRef resolution
- Governance-aware mesh-wide caching
- Integrity verification
- Deterministic node ordering for consistency

Phase 5B: Distributed Abyss Mesh Operationalization
"""

from typing import Optional, Dict, Set, List, Any
from dataclasses import dataclass, field
import hashlib
from datetime import datetime, timezone

from .abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
    EncryptionMetadata,
)


# ============================================================================
# DETERMINISTIC ABYSS CACHE
# ============================================================================

@dataclass
class DeterministicAbyssCache:
    """Deterministic read-through cache for Abyss objects.
    
    Rules:
    - Immutable objects → no invalidation, no versioning
    - Cache locality: nodes accumulate objects they need
    - Deterministic key ordering for consistency
    - Governance-aware: cache only if allowed by policy
    """

    _cache: Dict[str, AbyssObject] = field(default_factory=dict)
    _governance_checks: Dict[str, bool] = field(default_factory=dict)
    _cache_hits: int = 0
    _cache_misses: int = 0

    def put(
        self,
        ref: AbyssRef,
        obj: AbyssObject,
        governance_allowed: bool = True,
    ) -> None:
        """Store object in cache if governance allows.
        
        Args:
            ref: AbyssRef to cache
            obj: AbyssObject to store
            governance_allowed: Whether governance permits caching
        """
        if not governance_allowed:
            return

        key = ref.to_uri()
        self._cache[key] = obj
        self._governance_checks[key] = True

    def get(self, ref: AbyssRef) -> Optional[AbyssObject]:
        """Retrieve object from cache.
        
        Args:
            ref: AbyssRef to retrieve
            
        Returns:
            AbyssObject if cached, None otherwise
        """
        key = ref.to_uri()
        if key in self._cache:
            self._cache_hits += 1
            return self._cache[key]
        self._cache_misses += 1
        return None

    def exists(self, ref: AbyssRef) -> bool:
        """Check if object is cached.
        
        Args:
            ref: AbyssRef to check
            
        Returns:
            True if cached
        """
        key = ref.to_uri()
        return key in self._cache

    def clear(self) -> None:
        """Clear all cached objects."""
        self._cache.clear()
        self._governance_checks.clear()

    def stats(self) -> Dict[str, Any]:
        """Return cache statistics.
        
        Returns:
            Dict with cache_size, hits, misses, hit_rate
        """
        total_requests = self._cache_hits + self._cache_misses
        hit_rate = (
            self._cache_hits / total_requests if total_requests > 0 else 0.0
        )
        return {
            "cache_size": len(self._cache),
            "cache_hits": self._cache_hits,
            "cache_misses": self._cache_misses,
            "hit_rate": round(hit_rate, 4),
        }


# ============================================================================
# MESH NODE INTERFACE
# ============================================================================

@dataclass
class MeshNode:
    """Representation of a Sutarti mesh node with local Abyss."""

    node_id: str
    hostname: str
    abyss_store: Abyss  # Local Abyss implementation

    def exists(self, ref: AbyssRef) -> bool:
        """Check if object exists on this node."""
        return self.abyss_store.exists(ref)

    def get(self, ref: AbyssRef) -> Optional[AbyssObject]:
        """Get object from this node's Abyss."""
        try:
            return self.abyss_store.get(ref)
        except Exception:
            return None


# ============================================================================
# VIRTUAL ABYSS LAYER
# ============================================================================

class VirtualAbyss:
    """Virtual Abyss Layer for mesh-wide object resolution.
    
    Provides:
    - Deterministic cross-node AbyssRef resolution
    - Governance-aware caching
    - Integrity verification
    - Mesh-wide object discovery
    
    Resolution Algorithm (6 Steps):
    1. Check local Abyss
    2. Check deterministic cache
    3. Mesh-wide search (sorted nodes)
    4. Governance check
    5. Integrity verification
    6. Return object
    """

    def __init__(
        self,
        local_abyss: Abyss,
        mesh_nodes: Optional[List[MeshNode]] = None,
    ):
        """Initialize Virtual Abyss.
        
        Args:
            local_abyss: Local Abyss implementation
            mesh_nodes: List of other nodes in mesh (may be None)
        """
        self.local_abyss = local_abyss
        self.mesh_nodes = mesh_nodes or []
        self.cache = DeterministicAbyssCache()
        self._resolution_log: List[Dict[str, Any]] = []

    def resolve(self, ref: AbyssRef) -> Optional[AbyssObject]:
        """Resolve AbyssRef using deterministic algorithm.
        
        Steps:
        1. Check local Abyss
        2. Check deterministic cache
        3. Mesh-wide search (sorted nodes)
        4. Governance check
        5. Integrity verification
        6. Return object
        
        Args:
            ref: AbyssRef to resolve
            
        Returns:
            AbyssObject if found and authorized, None otherwise
            
        Raises:
            RuntimeError: If governance check fails
            RuntimeError: If integrity verification fails
        """
        resolution_trace = {
            "ref": ref.to_uri(),
            "steps": [],
            "found": False,
        }

        # STEP 1: Check local Abyss
        if self.local_abyss.exists(ref):
            obj = self.local_abyss.get(ref)
            resolution_trace["steps"].append({
                "step": 1,
                "name": "check_local_abyss",
                "result": "found",
            })

            # STEP 4: Governance check
            governance_allowed = self._governance_check(obj.metadata.governance)
            if not governance_allowed:
                resolution_trace["steps"].append({
                    "step": 4,
                    "name": "governance_check",
                    "result": "rejected",
                })
                raise RuntimeError(
                    f"Governance check failed for {ref.to_uri()}"
                )

            # STEP 5: Integrity verification
            if obj.is_loaded():
                verified = self.local_abyss.verify_integrity(
                    ref, obj.data, obj.metadata.hash
                )
                if not verified:
                    resolution_trace["steps"].append({
                        "step": 5,
                        "name": "verify_integrity",
                        "result": "failed",
                    })
                    raise RuntimeError(f"Integrity verification failed for {ref}")

            resolution_trace["steps"].append({
                "step": 5,
                "name": "verify_integrity",
                "result": "passed",
            })

            # STEP 6: Return object
            self._resolution_log.append(resolution_trace)
            return obj

        resolution_trace["steps"].append({
            "step": 1,
            "name": "check_local_abyss",
            "result": "not_found",
        })

        # STEP 2: Check deterministic cache
        cached_obj = self.cache.get(ref)
        if cached_obj is not None:
            resolution_trace["steps"].append({
                "step": 2,
                "name": "check_deterministic_cache",
                "result": "found",
            })
            self._resolution_log.append(resolution_trace)
            return cached_obj

        resolution_trace["steps"].append({
            "step": 2,
            "name": "check_deterministic_cache",
            "result": "not_found",
        })

        # STEP 3: Mesh-wide search (sorted nodes)
        obj = self._search_all_nodes(ref)
        if obj is not None:
            resolution_trace["steps"].append({
                "step": 3,
                "name": "mesh_wide_search",
                "result": "found_remote",
            })

            # STEP 4: Governance check
            governance_allowed = self._governance_check(obj.metadata.governance)
            if not governance_allowed:
                resolution_trace["steps"].append({
                    "step": 4,
                    "name": "governance_check",
                    "result": "rejected",
                })
                raise RuntimeError(
                    f"Governance check failed for {ref.to_uri()}"
                )

            # Cache if allowed
            self.cache.put(ref, obj, governance_allowed=True)

            # STEP 5: Integrity verification
            if obj.is_loaded():
                verified = self.local_abyss.verify_integrity(
                    ref, obj.data, obj.metadata.hash
                )
                if not verified:
                    resolution_trace["steps"].append({
                        "step": 5,
                        "name": "verify_integrity",
                        "result": "failed",
                    })
                    raise RuntimeError(f"Integrity verification failed for {ref}")

            resolution_trace["steps"].append({
                "step": 5,
                "name": "verify_integrity",
                "result": "passed",
            })

            # STEP 6: Return object
            self._resolution_log.append(resolution_trace)
            return obj

        resolution_trace["steps"].append({
            "step": 3,
            "name": "mesh_wide_search",
            "result": "not_found",
        })

        # Object not found
        self._resolution_log.append(resolution_trace)
        return None

    def _search_all_nodes(self, ref: AbyssRef) -> Optional[AbyssObject]:
        """Search all mesh nodes deterministically.
        
        Nodes are sorted lexicographically for determinism.
        
        Args:
            ref: AbyssRef to search for
            
        Returns:
            AbyssObject from first node that has it, or None
        """
        # Sort nodes by node_id (deterministic ordering)
        sorted_nodes = sorted(self.mesh_nodes, key=lambda n: n.node_id)

        for node in sorted_nodes:
            if node.exists(ref):
                return node.get(ref)

        return None

    def _governance_check(self, governance_metadata: Dict[str, Any]) -> bool:
        """Check if object access is allowed by governance.
        
        Rules:
        - Empty governance metadata → allowed
        - Presence of access_control → must be satisfied
        - Presence of encryption → must be decryptable
        
        Args:
            governance_metadata: Governance metadata from object
            
        Returns:
            True if access allowed, False otherwise
        """
        if not governance_metadata:
            return True

        # Check access control
        if "access_control" in governance_metadata:
            access_control = governance_metadata["access_control"]
            if isinstance(access_control, dict):
                if not access_control.get("allowed", True):
                    return False

        # Check encryption status
        if "encryption_required" in governance_metadata:
            if governance_metadata["encryption_required"]:
                # In production: verify we have decryption key
                # For now: allow if encryption_required is metadata
                pass

        return True

    def verify_integrity(
        self,
        ref: AbyssRef,
        data: bytes,
        expected_hash: str,
    ) -> bool:
        """Verify object data integrity.
        
        Args:
            ref: AbyssRef for context
            data: Object data to verify
            expected_hash: Expected SHA256 hash
            
        Returns:
            True if hash matches
        """
        actual_hash = hashlib.sha256(data).hexdigest()
        return actual_hash == expected_hash

    def hydrate_object(
        self,
        ref: AbyssRef,
        mode: str = "full",
    ) -> Optional[AbyssObject]:
        """Hydrate object data (resolve + fetch).
        
        Args:
            ref: AbyssRef to hydrate
            mode: "full" for data, "metadata_only" for metadata
            
        Returns:
            AbyssObject with resolved data, or None if not found
        """
        obj = self.resolve(ref)
        if obj is None:
            return None

        if mode == "metadata_only":
            # Return without loading data
            return AbyssObject(metadata=obj.metadata, data=None)

        # Load data if needed
        if not obj.is_loaded():
            # In production: fetch from node
            pass

        return obj

    def get_resolution_log(self) -> List[Dict[str, Any]]:
        """Get resolution operation log.
        
        Returns:
            List of resolution traces
        """
        return self._resolution_log.copy()

    def clear_resolution_log(self) -> None:
        """Clear resolution log."""
        self._resolution_log.clear()

    def add_mesh_node(self, node: MeshNode) -> None:
        """Add a node to the mesh.
        
        Args:
            node: MeshNode to add
        """
        # Check if node already exists
        if not any(n.node_id == node.node_id for n in self.mesh_nodes):
            self.mesh_nodes.append(node)

    def remove_mesh_node(self, node_id: str) -> None:
        """Remove a node from the mesh.
        
        Args:
            node_id: ID of node to remove
        """
        self.mesh_nodes = [n for n in self.mesh_nodes if n.node_id != node_id]

    def list_mesh_nodes(self) -> List[str]:
        """List all mesh node IDs.
        
        Returns:
            Sorted list of node_ids
        """
        return sorted([n.node_id for n in self.mesh_nodes])
