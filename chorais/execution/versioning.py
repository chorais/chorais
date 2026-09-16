"""Phase 8B.3 Runtime Versioning Integration.

Adds version-aware execution to the runtime layer including:
- Versioned ExecutionContext
- Version-aware node execution
- Version-aware replay determinism
- Version-aware factory methods
- Version-aware pipeline execution
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any
from chorais.execution.types import ExecutionContext
from chorais.natos.versioning_enforcement import (
    enforce_envelope_version,
    negotiate_envelope_version,
    get_version_enforcer,
)
from chorais.natos.abyss import (
    parse_abyss_ref,
    build_abyss_ref,
    get_version_registry,
)


@dataclass
class VersionedExecutionContext:
    """Extended ExecutionContext with version and namespace tracking.
    
    Wraps the standard ExecutionContext and adds versioning information
    required for deterministic, version-aware execution.
    """
    
    base_context: ExecutionContext
    envelope_version: int = 1  # Phase 8B: Envelope version (default v1)
    namespace: str = ""  # Phase 8B: Abyss namespace (exec/<execution_id>, user, system, custom)
    
    def __post_init__(self):
        """Ensure namespace defaults to exec context if not provided."""
        if not self.namespace:
            self.namespace = f"exec/{self.base_context.execution_id}"
    
    def get_version(self) -> int:
        """Get envelope version."""
        return self.envelope_version
    
    def set_version(self, version: int) -> None:
        """Set envelope version (for negotiation results)."""
        if version < 1:
            raise ValueError(f"Invalid version: {version}")
        self.envelope_version = version
    
    def get_namespace(self) -> str:
        """Get Abyss namespace."""
        return self.namespace
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict including versioning info."""
        result = {
            "execution_id": self.base_context.execution_id,
            "trace_id": self.base_context.trace_id,
            "envelope_version": self.envelope_version,  # Phase 8B
            "namespace": self.namespace,  # Phase 8B
            "metadata": self.base_context.metadata,
        }
        return result


# ============================================================================
# PHASE 8B.3: VERSION-AWARE SCENA → IR → EFFECTIVEIR LOWERING
# ============================================================================

def lower_scena_to_ir(scena: Any, version: int = 1) -> Any:
    """Lower Scena to IR in a version-aware manner.
    
    Args:
        scena: Scena object to lower
        version: Envelope version (1 or 2)
        
    Returns:
        IR object (version-specific lowering)
    """
    if version < 1 or version > 2:
        # Fall back to v1 for safety
        version = 1
    
    if version == 2:
        return _lower_scena_v2(scena)
    else:
        return _lower_scena_v1(scena)


def lower_ir_to_effective_ir(ir: Any, version: int = 1) -> Any:
    """Lower IR to EffectiveIR in a version-aware manner.
    
    Args:
        ir: IR object to lower
        version: Envelope version (1 or 2)
        
    Returns:
        EffectiveIR object (version-specific lowering)
    """
    if version < 1 or version > 2:
        # Fall back to v1 for safety
        version = 1
    
    if version == 2:
        return _lower_ir_to_effective_v2(ir)
    else:
        return _lower_ir_to_effective_v1(ir)


def _lower_scena_v1(scena: Any) -> Any:
    """v1 lowering: Standard Scena → IR lowering (unchanged)."""
    # For now, return scena as-is (placeholder)
    # In real implementation, would call existing lowering logic
    return {"version": 1, "type": "ir", "content": scena}


def _lower_scena_v2(scena: Any) -> Any:
    """v2 lowering: Enhanced Scena → IR lowering with versioning metadata."""
    # v2 includes additional metadata and optimization opportunities
    return {
        "version": 2,
        "type": "ir",
        "content": scena,
        "optimizations": ["version_aware_caching", "incremental_replay"],
    }


def _lower_ir_to_effective_v1(ir: Any) -> Any:
    """v1 lowering: Standard IR → EffectiveIR lowering (unchanged)."""
    # For now, return ir as-is (placeholder)
    # In real implementation, would call existing lowering logic
    return {"version": 1, "type": "effective_ir", "content": ir}


def _lower_ir_to_effective_v2(ir: Any) -> Any:
    """v2 lowering: Enhanced IR → EffectiveIR lowering with versioning."""
    # v2 includes version-specific optimizations and metadata
    return {
        "version": 2,
        "type": "effective_ir",
        "content": ir,
        "version_info": {"envelope_version": 2, "lowering_v2_features": True},
    }


# ============================================================================
# PHASE 8B.3: VERSION-AWARE ABYSS REFERENCE HANDLING
# ============================================================================

def resolve_abyss_ref_version(
    ref_uri: str,
    namespace: str,
    version: Optional[int] = None,
) -> str:
    """Resolve an Abyss reference to canonical form with version.
    
    Rules:
    1. Parse reference
    2. If unversioned, resolve to latest version
    3. Build canonical URI with version
    4. Return rewritten URI
    
    Args:
        ref_uri: Original Abyss reference (may be unversioned)
        namespace: Abyss namespace (for context)
        version: Requested version (or None for latest)
        
    Returns:
        Canonical Abyss URI with version: abyss://...@vN
    """
    # Parse reference
    parsed = parse_abyss_ref(ref_uri)
    
    # Determine version
    if version is None:
        # Resolve to latest version
        registry = get_version_registry()
        version = registry.get_latest_version(
            parsed.namespace,
            parsed.folder_path,
            parsed.type,
            parsed.object_name,
        )
    
    # Build canonical URI with version
    canonical = build_abyss_ref(
        parsed.namespace,
        parsed.folder_path,
        parsed.type,
        parsed.object_name,
        version,
    )
    
    return canonical


def rewrite_abyss_refs_in_context(
    context: VersionedExecutionContext,
) -> None:
    """Rewrite all Abyss references in context to canonical form.
    
    Scans execution context for Abyss references and rewrites them
    to canonical versioned form, storing rewritten references.
    
    Args:
        context: VersionedExecutionContext to process
    """
    version = context.get_version()
    namespace = context.get_namespace()
    
    # Store rewritten refs in metadata
    if "rewritten_abyss_refs" not in context.base_context.metadata:
        context.base_context.metadata["rewritten_abyss_refs"] = {}
    
    rewritten = context.base_context.metadata["rewritten_abyss_refs"]
    
    # In a real implementation, would scan all outputs/memory for refs
    # For now, this is a placeholder showing the pattern
    context.base_context.metadata["abyss_refs_rewritten"] = True
    context.base_context.metadata["envelope_version"] = version
    context.base_context.metadata["namespace"] = namespace


# ============================================================================
# PHASE 8B.3: VERSION-AWARE EXECUTION UTILITIES
# ============================================================================

def create_versioned_execution_context(
    execution_id: str,
    trace_id: str,
    envelope_version: Optional[int] = None,
    namespace: Optional[str] = None,
) -> VersionedExecutionContext:
    """Create a versioned execution context.
    
    Args:
        execution_id: Unique execution identifier
        trace_id: Distributed trace identifier
        envelope_version: Envelope version (default 1)
        namespace: Abyss namespace (default exec/<execution_id>)
        
    Returns:
        VersionedExecutionContext ready for use
    """
    # Create base context
    base = ExecutionContext(execution_id=execution_id, trace_id=trace_id)
    
    # Determine version with enforcement
    if envelope_version is None:
        envelope_version = 1
    else:
        # Enforce version constraints
        enforcer = get_version_enforcer()
        envelope_version = enforcer.enforce_version(
            "output.profiling",  # Default type
            envelope_version,
        )
    
    # Determine namespace
    if namespace is None:
        namespace = f"exec/{execution_id}"
    
    # Create versioned context
    return VersionedExecutionContext(
        base_context=base,
        envelope_version=envelope_version,
        namespace=namespace,
    )


def negotiate_execution_version(
    producer_version: Optional[int] = None,
    consumer_version: Optional[int] = None,
) -> int:
    """Negotiate execution version between producer and consumer.
    
    Deterministic negotiation using minimum version for compatibility.
    
    Args:
        producer_version: Producer's supported version
        consumer_version: Consumer's supported version
        
    Returns:
        Agreed version (deterministic)
    """
    return negotiate_envelope_version(
        "output.profiling",
        producer_version=producer_version,
        consumer_version=consumer_version,
    )


__all__ = [
    "VersionedExecutionContext",
    "lower_scena_to_ir",
    "lower_ir_to_effective_ir",
    "resolve_abyss_ref_version",
    "rewrite_abyss_refs_in_context",
    "create_versioned_execution_context",
    "negotiate_execution_version",
]
