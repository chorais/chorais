"""
CEG 1.0: Contract Evolution Guards - Runtime Integration

Integrates CEG 1.0 into runtime with EE-1.0 extensions.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Tuple, Optional
from datetime import datetime
from cognition.contracts.contract_version import ContractVersion, ContractVersionParser
from cognition.contracts.contract_diff import ContractDiff, ContractDiffEngine
from cognition.contracts.contract_compatibility import ContractCompatibilityMatrix
from cognition.contracts.contract_evolution_guard import ContractEvolutionGuard


@dataclass
class ContractVersionLogEntry:
    """EE-1.0 extension: contract version log entry."""
    contract_name: str
    old_version: str
    new_version: str
    version_type: str  # 'major', 'minor', 'patch'
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "contract_name": self.contract_name,
            "old_version": self.old_version,
            "new_version": self.new_version,
            "version_type": self.version_type,
            "timestamp": self.timestamp
        }


@dataclass
class ContractDiffLogEntry:
    """EE-1.0 extension: contract diff log entry."""
    contract_name: str
    old_version: str
    new_version: str
    breaking_changes_count: int
    additive_changes_count: int
    patch_changes_count: int
    compatible: bool
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "contract_name": self.contract_name,
            "old_version": self.old_version,
            "new_version": self.new_version,
            "breaking_changes_count": self.breaking_changes_count,
            "additive_changes_count": self.additive_changes_count,
            "patch_changes_count": self.patch_changes_count,
            "compatible": self.compatible,
            "timestamp": self.timestamp
        }


@dataclass
class ContractEvolutionViolationEntry:
    """EE-1.0 extension: contract evolution violation log entry."""
    contract_name: str
    violation_code: str
    violation_message: str
    old_version: str
    new_version: str
    severity: str  # 'critical', 'high', 'medium'
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "contract_name": self.contract_name,
            "violation_code": self.violation_code,
            "violation_message": self.violation_message,
            "old_version": self.old_version,
            "new_version": self.new_version,
            "severity": self.severity,
            "timestamp": self.timestamp
        }


@dataclass
class ContractVersionLog:
    """EE-1.0 extension: contract version log."""
    entries: List[ContractVersionLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries]
        }


@dataclass
class ContractDiffLog:
    """EE-1.0 extension: contract diff log."""
    entries: List[ContractDiffLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries]
        }


@dataclass
class ContractEvolutionViolationLog:
    """EE-1.0 extension: contract evolution violation log."""
    violations: List[ContractEvolutionViolationEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violations": [v.to_dict() for v in self.violations]
        }


class ContractEvolutionExecutor:
    """Orchestrates contract evolution checking."""
    
    def __init__(self):
        self.version_log = ContractVersionLog()
        self.diff_log = ContractDiffLog()
        self.violation_log = ContractEvolutionViolationLog()
    
    def check_contract_evolution(
        self,
        contract_name: str,
        old_version_str: str,
        new_version_str: str,
        old_schema: Dict[str, Any],
        new_schema: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check contract evolution against CEG 1.0 rules.
        """
        # Parse versions
        old_version = ContractVersionParser.parse(old_version_str)
        new_version = ContractVersionParser.parse(new_version_str)
        
        if old_version is None or new_version is None:
            return False, "CEG_RUNTIME_001"
        
        # Generate diff
        diff = ContractDiffEngine.diff_schemas(old_schema, new_schema)
        
        # Log diff
        self.diff_log.entries.append(
            ContractDiffLogEntry(
                contract_name=contract_name,
                old_version=str(old_version),
                new_version=str(new_version),
                breaking_changes_count=len(diff.breaking_changes),
                additive_changes_count=len(diff.additive_changes),
                patch_changes_count=len(diff.patch_changes),
                compatible=diff.compatible
            )
        )
        
        # Validate evolution
        valid, error_code = ContractEvolutionGuard.validate_evolution(
            contract_name, old_version, new_version, diff
        )
        
        if not valid:
            # Log violation
            self.violation_log.violations.append(
                ContractEvolutionViolationEntry(
                    contract_name=contract_name,
                    violation_code=error_code or "UNKNOWN",
                    violation_message=f"Contract evolution violation: {error_code}",
                    old_version=str(old_version),
                    new_version=str(new_version),
                    severity="critical"
                )
            )
            return False, error_code
        
        # Log version transition
        version_type = "unknown"
        if old_version.major < new_version.major:
            version_type = "major"
        elif old_version.minor < new_version.minor:
            version_type = "minor"
        elif old_version.patch < new_version.patch:
            version_type = "patch"
        
        self.version_log.entries.append(
            ContractVersionLogEntry(
                contract_name=contract_name,
                old_version=str(old_version),
                new_version=str(new_version),
                version_type=version_type
            )
        )
        
        return True, None
    
    def check_batch_evolution(
        self,
        contract_name: str,
        version_sequence: list,
        schema_sequence: list
    ) -> Tuple[bool, Optional[str]]:
        """
        Check evolution across multiple versions.
        """
        for i in range(len(version_sequence) - 1):
            valid, error = self.check_contract_evolution(
                contract_name,
                version_sequence[i],
                version_sequence[i + 1],
                schema_sequence[i],
                schema_sequence[i + 1]
            )
            
            if not valid:
                return False, error
        
        return True, None
    
    def get_version_log(self) -> List[Dict[str, Any]]:
        """Get version log entries."""
        return [e.to_dict() for e in self.version_log.entries]
    
    def get_diff_log(self) -> List[Dict[str, Any]]:
        """Get diff log entries."""
        return [e.to_dict() for e in self.diff_log.entries]
    
    def get_violation_log(self) -> List[Dict[str, Any]]:
        """Get violation log entries."""
        return [v.to_dict() for v in self.violation_log.violations]
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "versions": self.get_version_log(),
            "diffs": self.get_diff_log(),
            "violations": self.get_violation_log()
        }
