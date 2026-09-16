"""CLI Hydration Service — Virtual Abyss Integration for CLI Commands.

Provides hydration services for CLI commands using VirtualAbyss for:
- Trace hydration (chorais trace, cognition trace)
- Lineage hydration (chorais lineage)
- Determinism check hydration (chorais determinism)
- Diagram hydration (chord visualise)
- IR hydration (chord inspect)
- Cluster topology hydration (sutarti cluster)
- Presence hydration (sutarti status)

Phase 5B: Distributed Abyss Mesh Operationalization
"""

from typing import Optional, Dict, Any, List
from dataclasses import dataclass

from chorais.natos.virtual_abyss import VirtualAbyss, MeshNode
from chorais.natos.abyss import AbyssRef, AbyssObject, AbyssObjectKind


# ============================================================================
# HYDRATION RESULT
# ============================================================================

@dataclass
class HydrationResult:
    """Result of a hydration operation."""

    success: bool
    object_ref: Optional[AbyssRef] = None
    object_data: Optional[AbyssObject] = None
    cached: bool = False
    error_message: Optional[str] = None
    resolution_steps: int = 0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for logging."""
        return {
            "success": self.success,
            "object_ref": self.object_ref.to_uri() if self.object_ref else None,
            "cached": self.cached,
            "error": self.error_message,
            "resolution_steps": self.resolution_steps,
        }


# ============================================================================
# CLI HYDRATION SERVICE
# ============================================================================

class CLIHydrationService:
    """Service for hydrating CLI commands using Virtual Abyss."""

    def __init__(self, virtual_abyss: VirtualAbyss):
        """Initialize hydration service.
        
        Args:
            virtual_abyss: VirtualAbyss instance for resolution
        """
        self.virtual_abyss = virtual_abyss

    # ========================================================================
    # CHORAIS COMMANDS
    # ========================================================================

    def hydrate_chorais_trace(
        self,
        execution_id: str,
        object_id: str,
    ) -> HydrationResult:
        """Hydrate trace for chorais trace command.
        
        Args:
            execution_id: Execution ID
            object_id: Trace object ID
            
        Returns:
            HydrationResult with resolved trace object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=object_id)
        return self._hydrate_object(ref, "trace")

    def hydrate_chorais_lineage(
        self,
        execution_id: str,
        object_id: str,
    ) -> HydrationResult:
        """Hydrate lineage for chorais lineage command.
        
        Args:
            execution_id: Execution ID
            object_id: Lineage graph object ID
            
        Returns:
            HydrationResult with resolved lineage object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=object_id)
        return self._hydrate_object(ref, "lineage")

    def hydrate_chorais_determinism(
        self,
        execution_id: str,
        object_id: str,
    ) -> HydrationResult:
        """Hydrate determinism check for chorais determinism command.
        
        Args:
            execution_id: Execution ID
            object_id: Determinism check object ID
            
        Returns:
            HydrationResult with resolved determinism object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=object_id)
        return self._hydrate_object(ref, "determinism_check")

    # ========================================================================
    # CHORD COMMANDS
    # ========================================================================

    def hydrate_chord_visualise(
        self,
        execution_id: str,
        diagram_object_id: str,
    ) -> HydrationResult:
        """Hydrate diagram for chord visualise command.
        
        Args:
            execution_id: Execution ID
            diagram_object_id: Diagram object ID
            
        Returns:
            HydrationResult with resolved diagram object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=diagram_object_id)
        return self._hydrate_object(ref, "diagram")

    def hydrate_chord_inspect_ir(
        self,
        execution_id: str,
        ir_object_id: str,
    ) -> HydrationResult:
        """Hydrate IR for chord inspect command.
        
        Args:
            execution_id: Execution ID
            ir_object_id: IR object ID
            
        Returns:
            HydrationResult with resolved IR object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=ir_object_id)
        return self._hydrate_object(ref, "ir_dump")

    # ========================================================================
    # SUTARTI COMMANDS
    # ========================================================================

    def hydrate_sutarti_cluster(
        self,
        execution_id: str,
        topology_object_id: str,
    ) -> HydrationResult:
        """Hydrate cluster topology for sutarti cluster command.
        
        Args:
            execution_id: Execution ID
            topology_object_id: Cluster topology object ID
            
        Returns:
            HydrationResult with resolved topology object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=topology_object_id)
        return self._hydrate_object(ref, "cluster")

    def hydrate_sutarti_status(
        self,
        execution_id: str,
        presence_object_id: str,
    ) -> HydrationResult:
        """Hydrate presence for sutarti status command.
        
        Args:
            execution_id: Execution ID
            presence_object_id: Presence object ID
            
        Returns:
            HydrationResult with resolved presence object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=presence_object_id)
        return self._hydrate_object(ref, "presence")

    # ========================================================================
    # COGNITION COMMANDS
    # ========================================================================

    def hydrate_cognition_trace(
        self,
        execution_id: str,
        trace_object_id: str,
    ) -> HydrationResult:
        """Hydrate trace for cognition trace command.
        
        Args:
            execution_id: Execution ID
            trace_object_id: Trace object ID
            
        Returns:
            HydrationResult with resolved trace object
        """
        ref = AbyssRef(execution_id=execution_id, object_id=trace_object_id)
        return self._hydrate_object(ref, "trace")

    # ========================================================================
    # COMMON HYDRATION
    # ========================================================================

    def _hydrate_object(
        self,
        ref: AbyssRef,
        object_kind: str,
    ) -> HydrationResult:
        """Hydrate an Abyss object using Virtual Abyss resolution.
        
        Args:
            ref: AbyssRef to resolve
            object_kind: Kind of object for logging
            
        Returns:
            HydrationResult
        """
        try:
            # Check if cached before resolution
            cached_before = self.virtual_abyss.cache.exists(ref)

            # Resolve object
            obj = self.virtual_abyss.resolve(ref)

            if obj is None:
                return HydrationResult(
                    success=False,
                    error_message=f"Object {ref.to_uri()} not found",
                )

            # Check cache after resolution
            cached_after = self.virtual_abyss.cache.exists(ref)
            is_cached = cached_after and cached_before

            # Get resolution log for step count
            log = self.virtual_abyss.get_resolution_log()
            resolution_steps = len(log[-1]["steps"]) if log else 0

            return HydrationResult(
                success=True,
                object_ref=ref,
                object_data=obj,
                cached=is_cached,
                resolution_steps=resolution_steps,
            )

        except RuntimeError as e:
            return HydrationResult(
                success=False,
                object_ref=ref,
                error_message=str(e),
            )

    def get_cache_stats(self) -> Dict[str, Any]:
        """Get current cache statistics.
        
        Returns:
            Dict with cache stats
        """
        return self.virtual_abyss.cache.stats()

    def clear_cache(self) -> None:
        """Clear the resolution cache."""
        self.virtual_abyss.cache.clear()

    def get_mesh_nodes(self) -> List[str]:
        """Get list of mesh nodes.
        
        Returns:
            Sorted list of node IDs
        """
        return self.virtual_abyss.list_mesh_nodes()
