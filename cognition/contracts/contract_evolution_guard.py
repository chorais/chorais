"""
CEG 1.0: Contract Evolution Guards - Evolution Guard

Enforces contract evolution rules.
"""

from typing import Tuple, Optional, Dict, Any
from cognition.contracts.contract_version import ContractVersion, ContractVersionValidator, ContractVersionEnforcer
from cognition.contracts.contract_diff import ContractDiff, ContractDiffAnalyzer
from cognition.contracts.contract_compatibility import ContractCompatibilityValidator


class ContractEvolutionGuard:
    """Guards contract evolution against invalid changes."""
    
    @staticmethod
    def validate_evolution(
        contract_name: str,
        old_version: ContractVersion,
        new_version: ContractVersion,
        diff: ContractDiff
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate that contract evolution follows CEG 1.0 rules.
        Returns (valid, error_code).
        """
        
        # Check version freeze
        frozen_ok, frozen_err = ContractVersionEnforcer.enforce_version_constraint(
            contract_name, old_version, new_version
        )
        if not frozen_err:
            # frozen_ok is True means no freeze violation
            pass
        else:
            return False, frozen_err
        
        # Determine version bump type
        version_type = ContractVersionValidator.get_version_type(old_version, new_version)
        
        if version_type is None:
            # Version not increasing
            if old_version == new_version:
                return True, None  # Same version OK
            else:
                return False, "CEG_EVOLUTION_001"  # Version decreasing
        
        # Analyze diff for version type
        if version_type == "major":
            valid, error = ContractDiffAnalyzer.analyze_for_major_bump(diff)
        elif version_type == "minor":
            valid, error = ContractDiffAnalyzer.analyze_for_minor_bump(diff)
        elif version_type == "patch":
            valid, error = ContractDiffAnalyzer.analyze_for_patch_bump(diff)
        else:
            return False, "CEG_EVOLUTION_002"
        
        if not valid:
            return False, error
        
        # Validate diff compatibility with versions
        compat_ok, compat_err = ContractCompatibilityValidator.validate_diff_compatibility(
            diff, old_version, new_version
        )
        
        return compat_ok, compat_err
    
    @staticmethod
    def validate_batch_evolution(
        contract_name: str,
        version_sequence: list,
        diff_sequence: list
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate evolution across multiple versions.
        """
        if len(version_sequence) != len(diff_sequence) + 1:
            return False, "CEG_EVOLUTION_003"
        
        for i in range(len(diff_sequence)):
            valid, error = ContractEvolutionGuard.validate_evolution(
                contract_name,
                version_sequence[i],
                version_sequence[i + 1],
                diff_sequence[i]
            )
            
            if not valid:
                return False, error
        
        return True, None


class ContractFreezeEnforcer:
    """Enforces contract freeze constraints."""
    
    @staticmethod
    def check_freeze_violation(contract_name: str, version: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Check if attempting to modify a frozen contract version.
        Returns (no_violation, error_code).
        """
        if ContractVersionEnforcer.is_frozen(contract_name, version):
            return False, "CEG_FREEZE_002"
        
        return True, None
    
    @staticmethod
    def apply_freeze(contract_name: str, version: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Apply freeze to contract version.
        """
        # Add to frozen versions
        ContractVersionEnforcer.FROZEN_VERSIONS[contract_name] = version
        return True, None


class ContractEvolutionValidator:
    """Validates contract evolution rules."""
    
    @staticmethod
    def validate_breaking_change_in_minor(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Validate no breaking changes in minor version."""
        if len(diff.breaking_changes) > 0:
            return False, "CEG_EVOLUTION_004"
        return True, None
    
    @staticmethod
    def validate_non_additive_in_minor(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Validate only additive changes in minor version."""
        # Patch changes are OK too (bugfixes)
        if len(diff.breaking_changes) > 0:
            return False, "CEG_EVOLUTION_005"
        return True, None
    
    @staticmethod
    def validate_no_changes_in_patch(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Validate no changes except bugfixes in patch version."""
        if len(diff.breaking_changes) > 0 or len(diff.additive_changes) > 0:
            return False, "CEG_EVOLUTION_006"
        return True, None
    
    @staticmethod
    def validate_additive_only_in_minor(diff: ContractDiff) -> Tuple[bool, Optional[str]]:
        """Validate additive-only constraint in minor version."""
        if len(diff.breaking_changes) > 0:
            return False, "CEG_EVOLUTION_007"
        return True, None
