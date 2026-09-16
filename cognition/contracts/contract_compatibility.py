"""
CEG 1.0: Contract Evolution Guards - Contract Compatibility

Implements contract compatibility validation.
"""

from typing import Tuple, Optional, Dict, Any
from cognition.contracts.contract_version import ContractVersion, ContractVersionValidator
from cognition.contracts.contract_diff import ContractDiff


class ContractCompatibilityMatrix:
    """Defines compatibility rules between contract versions."""
    
    @staticmethod
    def check_forward_compatibility(old_version: ContractVersion, new_version: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Check forward compatibility: new code should work with old data.
        """
        # Major version mismatch is incompatible
        if old_version.major != new_version.major:
            return False, "CEG_COMPAT_004"
        
        # Minor version difference: compatible if new >= old
        if new_version.minor < old_version.minor:
            return False, "CEG_COMPAT_005"
        
        # Patch version: always compatible
        return True, None
    
    @staticmethod
    def check_backward_compatibility(old_version: ContractVersion, new_version: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Check backward compatibility: old code should work with new data.
        """
        # Major version mismatch is incompatible
        if old_version.major != new_version.major:
            return False, "CEG_COMPAT_006"
        
        # Minor version change in new data: old code cannot handle new fields
        if new_version.minor > old_version.minor:
            # Backward compatibility is not guaranteed with minor version increase
            return False, "CEG_COMPAT_007"
        
        # Patch version: always compatible
        return True, None
    
    @staticmethod
    def check_compatibility(old_version: ContractVersion, new_version: ContractVersion, direction: str = "both") -> Tuple[bool, Optional[str]]:
        """
        Check compatibility between versions.
        direction: 'forward', 'backward', or 'both'
        """
        if direction == "forward":
            return ContractCompatibilityMatrix.check_forward_compatibility(old_version, new_version)
        elif direction == "backward":
            return ContractCompatibilityMatrix.check_backward_compatibility(old_version, new_version)
        else:  # both
            forward_ok, forward_err = ContractCompatibilityMatrix.check_forward_compatibility(old_version, new_version)
            if not forward_ok:
                return False, forward_err
            
            backward_ok, backward_err = ContractCompatibilityMatrix.check_backward_compatibility(old_version, new_version)
            if not backward_ok:
                return False, backward_err
            
            return True, None


class ContractCompatibilityValidator:
    """Validates contract compatibility."""
    
    @staticmethod
    def validate_diff_compatibility(diff: ContractDiff, old_version: ContractVersion, new_version: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Validate if diff is compatible with version constraints.
        """
        version_type = ContractVersionValidator.get_version_type(old_version, new_version)
        
        if version_type == "major":
            # Major versions can have breaking changes
            return True, None
        elif version_type == "minor":
            # Minor versions must be additive-only
            if len(diff.breaking_changes) > 0:
                return False, "CEG_COMPAT_008"
            return True, None
        elif version_type == "patch":
            # Patch versions must have no changes except bugfixes
            if len(diff.breaking_changes) > 0 or len(diff.additive_changes) > 0:
                return False, "CEG_COMPAT_009"
            return True, None
        
        return False, "CEG_COMPAT_010"
    
    @staticmethod
    def build_compatibility_matrix(contract_name: str, versions: list) -> Dict[str, Dict[str, bool]]:
        """
        Build compatibility matrix for multiple versions.
        """
        matrix = {}
        
        for old_ver in versions:
            matrix[str(old_ver)] = {}
            for new_ver in versions:
                compatible, _ = ContractCompatibilityMatrix.check_compatibility(old_ver, new_ver)
                matrix[str(old_ver)][str(new_ver)] = compatible
        
        return matrix
