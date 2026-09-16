"""
CEG 1.0: Contract Evolution Guards - Contract Version Schema

Implements contract versioning with major.minor.patch format.
"""

from typing import Tuple, Optional
from dataclasses import dataclass


@dataclass
class ContractVersion:
    """Represents a semantic version for contracts."""
    major: int
    minor: int
    patch: int
    
    def __str__(self) -> str:
        """String representation."""
        return f"{self.major}.{self.minor}.{self.patch}"
    
    def __eq__(self, other) -> bool:
        """Equality comparison."""
        if not isinstance(other, ContractVersion):
            return False
        return self.major == other.major and self.minor == other.minor and self.patch == other.patch
    
    def __lt__(self, other) -> bool:
        """Less than comparison."""
        if not isinstance(other, ContractVersion):
            return NotImplemented
        if self.major != other.major:
            return self.major < other.major
        if self.minor != other.minor:
            return self.minor < other.minor
        return self.patch < other.patch
    
    def __le__(self, other) -> bool:
        """Less than or equal comparison."""
        return self < other or self == other
    
    def __gt__(self, other) -> bool:
        """Greater than comparison."""
        return not self <= other
    
    def __ge__(self, other) -> bool:
        """Greater than or equal comparison."""
        return not self < other


class ContractVersionParser:
    """Parses version strings."""
    
    @staticmethod
    def parse(version_str: str) -> Optional[ContractVersion]:
        """
        Parse version string to ContractVersion.
        Format: major.minor.patch
        """
        try:
            parts = version_str.split(".")
            if len(parts) != 3:
                return None
            
            major, minor, patch = int(parts[0]), int(parts[1]), int(parts[2])
            
            if major < 0 or minor < 0 or patch < 0:
                return None
            
            return ContractVersion(major=major, minor=minor, patch=patch)
        except (ValueError, AttributeError):
            return None


class ContractVersionValidator:
    """Validates version schemas."""
    
    @staticmethod
    def is_major_version_bump(old: ContractVersion, new: ContractVersion) -> bool:
        """Check if version bump is major version change."""
        return old.major < new.major
    
    @staticmethod
    def is_minor_version_bump(old: ContractVersion, new: ContractVersion) -> bool:
        """Check if version bump is minor version change."""
        return old.major == new.major and old.minor < new.minor
    
    @staticmethod
    def is_patch_version_bump(old: ContractVersion, new: ContractVersion) -> bool:
        """Check if version bump is patch version change."""
        return old.major == new.major and old.minor == new.minor and old.patch < new.patch
    
    @staticmethod
    def is_version_increase(old: ContractVersion, new: ContractVersion) -> bool:
        """Check if version increased."""
        return old < new
    
    @staticmethod
    def is_version_same(old: ContractVersion, new: ContractVersion) -> bool:
        """Check if version is same."""
        return old == new
    
    @staticmethod
    def get_version_type(old: ContractVersion, new: ContractVersion) -> Optional[str]:
        """
        Get version bump type.
        Returns: 'major', 'minor', 'patch', or None if versions are same or decreasing.
        """
        if not ContractVersionValidator.is_version_increase(old, new):
            return None
        
        if ContractVersionValidator.is_major_version_bump(old, new):
            return "major"
        elif ContractVersionValidator.is_minor_version_bump(old, new):
            return "minor"
        elif ContractVersionValidator.is_patch_version_bump(old, new):
            return "patch"
        
        return None


class ContractVersionEnforcer:
    """Enforces version constraints."""
    
    # Frozen versions
    FROZEN_VERSIONS = {
        "CIC": ContractVersion(1, 0, 0),
        "CRC": ContractVersion(1, 0, 0),
        "CPC": ContractVersion(1, 0, 0),
        "CSC": ContractVersion(1, 0, 0),
        "CTC": ContractVersion(1, 0, 0),
        "CEC": ContractVersion(1, 0, 0),
        "CMC": ContractVersion(1, 0, 0),
        "CTC-R": ContractVersion(1, 0, 0),
        "PEC": ContractVersion(1, 0, 0),
        "QNC": ContractVersion(1, 0, 0),
        "RDBC": ContractVersion(1, 0, 0),
        "MESC": ContractVersion(1, 0, 0),
        "EE": ContractVersion(1, 0, 0),
    }
    
    @staticmethod
    def is_frozen(contract_name: str, version: ContractVersion) -> bool:
        """Check if contract version is frozen."""
        frozen = ContractVersionEnforcer.FROZEN_VERSIONS.get(contract_name)
        if frozen is None:
            return False
        return version == frozen
    
    @staticmethod
    def enforce_version_constraint(contract_name: str, old: ContractVersion, new: ContractVersion) -> Tuple[bool, Optional[str]]:
        """
        Enforce version constraints.
        Returns (valid, error_code).
        """
        frozen = ContractVersionEnforcer.FROZEN_VERSIONS.get(contract_name)
        if frozen and old == frozen:
            # Frozen version cannot change
            return False, "CEG_FREEZE_001"
        
        return True, None
