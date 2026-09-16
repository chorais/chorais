"""
Deterministic Profile Merge Implementation — HITL-3-005

Ensures deterministic profile merge with:
- Stable key ordering
- Stable conflict resolution rules
- Stable provenance chain ordering
- Stable governance posture inheritance
"""

import json
import logging
from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple, List

logger = logging.getLogger(__name__)


@dataclass
class ProfileMergeTrace:
    """Trace of profile merge operations for debugging."""
    operation: str
    source_profiles: List[str]
    merge_order: List[str]
    conflicts_resolved: Dict[str, Tuple[str, str, str]] = field(default_factory=dict)
    # conflict_key -> (source1, source2, resolution)
    provenance_chain: List[str] = field(default_factory=list)
    timestamp: Optional[str] = None
    
    def to_dict(self) -> dict:
        """Convert to deterministic dictionary."""
        return {
            "conflicts_resolved": self.conflicts_resolved,
            "merge_order": sorted(self.merge_order),
            "operation": self.operation,
            "provenance_chain": self.provenance_chain,
            "source_profiles": sorted(self.source_profiles),
            "timestamp": self.timestamp,
        }


class DeterministicProfileMerge:
    """Deterministic profile merge with stable ordering and conflict resolution."""
    
    # Conflict resolution precedence (left to right)
    # Higher precedence sources override lower precedence
    MERGE_PRECEDENCE = [
        "persona_override",
        "inline_override",
        "scena_explicit",
        "workspace_profile",
        "stdlib_profile",
        "posture_default",
    ]
    
    def __init__(self):
        """Initialize deterministic merger."""
        self.trace: Optional[ProfileMergeTrace] = None
    
    @staticmethod
    def _stable_dict_merge(
        base: Dict[str, Any],
        override: Dict[str, Any],
        conflict_tracker: Optional[Dict[str, Tuple[str, str, str]]] = None,
    ) -> Dict[str, Any]:
        """Merge two dictionaries with deterministic key ordering.
        
        Args:
            base: Base dictionary
            override: Override dictionary
            conflict_tracker: Dict to track conflicts
            
        Returns:
            Merged dictionary with sorted keys
        """
        result = dict(base)
        
        for key in sorted(override.keys()):
            if key in result:
                # Conflict: key exists in both
                base_val = result[key]
                override_val = override[key]
                
                if base_val == override_val:
                    # No real conflict if values are equal
                    continue
                
                # Track conflict
                if conflict_tracker is not None:
                    # Use stable string representation for conflict tracking
                    base_str = json.dumps(base_val, sort_keys=True) if isinstance(base_val, dict) else str(base_val)
                    override_str = json.dumps(override_val, sort_keys=True) if isinstance(override_val, dict) else str(override_val)
                    conflict_tracker[key] = (base_str, override_str, "override")
                
                # Override always wins (left-to-right precedence)
                result[key] = override_val
            else:
                # New key: add it
                result[key] = override[key]
        
        # Return with sorted keys
        return {k: result[k] for k in sorted(result.keys())}
    
    def merge_governance_profiles(
        self,
        profiles: List[Tuple[str, Dict[str, Any]]],
        operation: str = "merge",
    ) -> Tuple[Dict[str, Any], ProfileMergeTrace]:
        """Merge governance profiles with deterministic ordering.
        
        Args:
            profiles: List of (source_name, profile_dict) tuples
                Profiles should be in precedence order (low to high)
            operation: Operation name for tracing
            
        Returns:
            Tuple of (merged_profile, trace)
        """
        trace = ProfileMergeTrace(
            operation=operation,
            source_profiles=[name for name, _ in profiles],
            merge_order=[],
        )
        
        # Process profiles in order (lowest precedence first)
        # so that higher precedence items override lower ones
        merged = {}
        conflict_tracker: Dict[str, Tuple[str, str, str]] = {}
        
        for source_name, profile_dict in profiles:
            trace.merge_order.append(source_name)
            
            if profile_dict:
                # Merge profile into result
                # profile_dict has higher precedence and wins in conflicts
                merged = self._stable_dict_merge(
                    merged,
                    profile_dict,
                    conflict_tracker,
                )
        
        trace.conflicts_resolved = conflict_tracker
        trace.provenance_chain = [name for name, _ in profiles]
        self.trace = trace
        
        return merged, trace
    
    def merge_posture_defaults(
        self,
        posture_defaults: Dict[str, Any],
        inline_overrides: Dict[str, Any],
        posture_ref: str,
    ) -> Tuple[Dict[str, Any], ProfileMergeTrace]:
        """Merge posture defaults with inline overrides.
        
        Args:
            posture_defaults: Default values from posture definition
            inline_overrides: Inline overrides from chord file
            posture_ref: Reference to posture for tracing
            
        Returns:
            Tuple of (merged, trace)
        """
        trace = ProfileMergeTrace(
            operation="posture_merge",
            source_profiles=["posture_default", "inline_override"],
            merge_order=["posture_default", "inline_override"],
        )
        
        # Merge with inline overrides taking precedence
        conflict_tracker: Dict[str, Tuple[str, str, str]] = {}
        merged = self._stable_dict_merge(
            posture_defaults,
            inline_overrides,
            conflict_tracker,
        )
        
        trace.conflicts_resolved = conflict_tracker
        trace.provenance_chain = [posture_ref]
        self.trace = trace
        
        return merged, trace
    
    def resolve_governance_inheritance(
        self,
        entity_governance: Optional[Dict[str, Any]],
        parent_governance: Optional[Dict[str, Any]],
        default_governance: Optional[Dict[str, Any]],
        entity_type: str,
    ) -> Tuple[Dict[str, Any], ProfileMergeTrace]:
        """Resolve governance with inheritance chain.
        
        Precedence: entity > parent > default
        
        Args:
            entity_governance: Governance from entity
            parent_governance: Governance from parent/cluster
            default_governance: Default governance
            entity_type: Type of entity for tracing
            
        Returns:
            Tuple of (resolved_governance, trace)
        """
        trace = ProfileMergeTrace(
            operation="governance_inheritance",
            source_profiles=[entity_type, "parent", "default"],
            merge_order=[],
        )
        
        # Build precedence list: default -> parent -> entity
        profiles_to_merge = []
        
        if default_governance:
            profiles_to_merge.append(("default", default_governance))
        
        if parent_governance:
            profiles_to_merge.append(("parent", parent_governance))
        
        if entity_governance:
            profiles_to_merge.append((entity_type, entity_governance))
        
        # Merge in precedence order
        merged, merge_trace = self.merge_governance_profiles(
            profiles_to_merge,
            operation="governance_inheritance",
        )
        
        trace = merge_trace
        return merged, trace
    
    @staticmethod
    def validate_merge_determinism(
        merged1: Dict[str, Any],
        merged2: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        """Validate that two merges are deterministically equal.
        
        Args:
            merged1: First merge result
            merged2: Second merge result
            
        Returns:
            Tuple of (is_deterministic, differences)
        """
        differences = []
        
        # Compare JSON-serialized forms for determinism
        json1 = json.dumps(merged1, sort_keys=True, separators=(",", ":"))
        json2 = json.dumps(merged2, sort_keys=True, separators=(",", ":"))
        
        if json1 != json2:
            differences.append(f"JSON mismatch: {json1[:100]}... vs {json2[:100]}...")
        
        # Compare keys
        keys1 = set(merged1.keys())
        keys2 = set(merged2.keys())
        
        if keys1 != keys2:
            missing = keys1 - keys2
            extra = keys2 - keys1
            if missing:
                differences.append(f"Missing keys: {sorted(missing)}")
            if extra:
                differences.append(f"Extra keys: {sorted(extra)}")
        
        # Compare values for common keys
        for key in sorted(keys1 & keys2):
            val1 = merged1[key]
            val2 = merged2[key]
            
            # Convert to JSON for stable comparison
            json_val1 = json.dumps(val1, sort_keys=True) if isinstance(val1, dict) else str(val1)
            json_val2 = json.dumps(val2, sort_keys=True) if isinstance(val2, dict) else str(val2)
            
            if json_val1 != json_val2:
                differences.append(f"Value mismatch for key '{key}'")
        
        is_deterministic = len(differences) == 0
        return is_deterministic, differences
    
    def get_trace(self) -> Optional[ProfileMergeTrace]:
        """Get last merge trace."""
        return self.trace


# Global instance
_deterministic_merger = DeterministicProfileMerge()


def merge_profiles(
    profiles: List[Tuple[str, Dict[str, Any]]],
    operation: str = "merge",
) -> Dict[str, Any]:
    """Convenience function to merge profiles deterministically.
    
    Args:
        profiles: List of (source_name, profile_dict) tuples
        operation: Operation name for tracing
        
    Returns:
        Merged profile dictionary
    """
    merged, _ = _deterministic_merger.merge_governance_profiles(
        profiles,
        operation=operation,
    )
    return merged


def merge_with_defaults(
    base: Dict[str, Any],
    defaults: Dict[str, Any],
) -> Dict[str, Any]:
    """Merge with defaults taking lowest precedence.
    
    Args:
        base: Base profile to merge
        defaults: Default values
        
    Returns:
        Merged profile with base taking precedence
    """
    merged, _ = _deterministic_merger.merge_governance_profiles(
        [("defaults", defaults), ("base", base)],
        operation="merge_with_defaults",
    )
    return merged


def validate_determinism(
    merge_fn,
    *args,
    **kwargs,
) -> Tuple[bool, List[str]]:
    """Validate that a merge function produces deterministic results.
    
    Runs the merge function twice and compares results.
    
    Args:
        merge_fn: Merge function to validate
        *args: Positional arguments to merge function
        **kwargs: Keyword arguments to merge function
        
    Returns:
        Tuple of (is_deterministic, differences)
    """
    # Run merge twice
    result1 = merge_fn(*args, **kwargs)
    result2 = merge_fn(*args, **kwargs)
    
    # Validate determinism
    return _deterministic_merger.validate_merge_determinism(result1, result2)
