"""
CEG 1.0: Contract Evolution Guards - Contract Diff Engine

Implements field-level contract diffing.
"""

from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field


@dataclass
class FieldDiff:
    """Represents a field-level difference."""
    field_name: str
    change_type: str  # 'added', 'removed', 'changed_type', 'changed_constraint'
    old_value: Any = None
    new_value: Any = None


@dataclass
class ContractDiff:
    """Result of contract diffing."""
    breaking_changes: List[FieldDiff] = field(default_factory=list)
    additive_changes: List[FieldDiff] = field(default_factory=list)
    patch_changes: List[FieldDiff] = field(default_factory=list)
    compatible: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "breaking_changes": [
                {
                    "field_name": c.field_name,
                    "change_type": c.change_type,
                    "old_value": c.old_value,
                    "new_value": c.new_value
                }
                for c in self.breaking_changes
            ],
            "additive_changes": [
                {
                    "field_name": c.field_name,
                    "change_type": c.change_type
                }
                for c in self.additive_changes
            ],
            "patch_changes": [
                {
                    "field_name": c.field_name,
                    "change_type": c.change_type
                }
                for c in self.patch_changes
            ],
            "compatible": self.compatible
        }


class ContractDiffEngine:
    """Detects differences between contract versions."""
    
    @staticmethod
    def diff_schemas(old_schema: Dict[str, Any], new_schema: Dict[str, Any]) -> ContractDiff:
        """
        Compare two contract schemas.
        Returns ContractDiff with categorized changes.
        """
        diff = ContractDiff()
        
        # Check for removed fields (breaking change)
        for field_name in old_schema:
            if field_name not in new_schema:
                diff.breaking_changes.append(
                    FieldDiff(field_name=field_name, change_type="removed", old_value=old_schema[field_name])
                )
        
        # Check for added fields (additive change)
        for field_name in new_schema:
            if field_name not in old_schema:
                diff.additive_changes.append(
                    FieldDiff(field_name=field_name, change_type="added", new_value=new_schema[field_name])
                )
        
        # Check for changed fields
        for field_name in old_schema:
            if field_name in new_schema:
                old_field = old_schema[field_name]
                new_field = new_schema[field_name]
                
                # Check type changes
                if isinstance(old_field, dict) and isinstance(new_field, dict):
                    old_type = old_field.get("type")
                    new_type = new_field.get("type")
                    
                    if old_type != new_type:
                        diff.breaking_changes.append(
                            FieldDiff(
                                field_name=field_name,
                                change_type="changed_type",
                                old_value=old_type,
                                new_value=new_type
                            )
                        )
                    
                    # Check constraint changes
                    if old_field.get("required") != new_field.get("required"):
                        if new_field.get("required") and not old_field.get("required"):
                            # Adding required constraint is breaking
                            diff.breaking_changes.append(
                                FieldDiff(field_name=field_name, change_type="changed_constraint")
                            )
        
        # Determine compatibility
        diff.compatible = len(diff.breaking_changes) == 0
        
        return diff
    
    @staticmethod
    def diff_enums(old_enum: Dict[str, Any], new_enum: Dict[str, Any]) -> ContractDiff:
        """
        Compare two enum definitions.
        """
        diff = ContractDiff()
        
        old_values = set(old_enum.get("values", []))
        new_values = set(new_enum.get("values", []))
        
        # Removed enum values (breaking change)
        for value in old_values - new_values:
            diff.breaking_changes.append(
                FieldDiff(field_name=value, change_type="removed")
            )
        
        # Added enum values (additive change)
        for value in new_values - old_values:
            diff.additive_changes.append(
                FieldDiff(field_name=value, change_type="added")
            )
        
        diff.compatible = len(diff.breaking_changes) == 0
        
        return diff


class ContractDiffAnalyzer:
    """Analyzes contract diffs for evolution rules."""
    
    @staticmethod
    def analyze_for_major_bump(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Check if diff is valid for major version bump."""
        # Major versions can have any changes
        return True, None
    
    @staticmethod
    def analyze_for_minor_bump(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Check if diff is valid for minor version bump (additive-only)."""
        if len(diff.breaking_changes) > 0:
            return False, "CEG_COMPAT_001"  # Breaking changes in minor version
        
        return True, None
    
    @staticmethod
    def analyze_for_patch_bump(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Check if diff is valid for patch version bump (bugfixes only)."""
        if len(diff.breaking_changes) > 0:
            return False, "CEG_COMPAT_002"  # Breaking changes in patch version
        
        if len(diff.additive_changes) > 0:
            return False, "CEG_COMPAT_003"  # Additive changes in patch version
        
        return True, None
