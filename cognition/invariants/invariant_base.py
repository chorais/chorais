"""
SIT 1.0: Semantic Invariant Tests - Base Invariant Classes

Defines base classes and interfaces for all semantic invariants.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime
from abc import ABC, abstractmethod


class InvariantType(Enum):
    """Types of semantic invariants."""
    PERSONA = "persona"
    SAFETY = "safety"
    MEMORY = "memory"
    TOOL = "tool"
    QUERY = "query"
    PROVIDER = "provider"
    REPLAY = "replay"
    CROSS_CONTRACT = "cross_contract"


class InvariantSeverity(Enum):
    """Severity levels for invariant violations."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class InvariantCheckResult:
    """Result of an invariant check."""
    passed: bool
    invariant_type: InvariantType
    invariant_name: str
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    severity: InvariantSeverity = InvariantSeverity.HIGH
    context: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "passed": self.passed,
            "invariant_type": self.invariant_type.value,
            "invariant_name": self.invariant_name,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "severity": self.severity.value,
            "context": self.context
        }


@dataclass
class InvariantViolationEntry:
    """Log entry for invariant violation."""
    memory_id: str
    invariant_type: InvariantType
    invariant_name: str
    violation_code: str
    violation_message: str
    severity: InvariantSeverity
    context: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "invariant_type": self.invariant_type.value,
            "invariant_name": self.invariant_name,
            "violation_code": self.violation_code,
            "violation_message": self.violation_message,
            "severity": self.severity.value,
            "context": self.context,
            "timestamp": self.timestamp
        }


@dataclass
class InvariantCheckLogEntry:
    """Log entry for invariant check execution."""
    memory_id: str
    invariant_type: InvariantType
    check_name: str
    passed: bool
    result_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "invariant_type": self.invariant_type.value,
            "check_name": self.check_name,
            "passed": self.passed,
            "result_code": self.result_code,
            "timestamp": self.timestamp
        }


class SemanticInvariant(ABC):
    """Abstract base class for semantic invariants."""
    
    def __init__(self, invariant_type: InvariantType, name: str):
        self.invariant_type = invariant_type
        self.name = name
    
    @abstractmethod
    def check(self, *args, **kwargs) -> InvariantCheckResult:
        """Execute invariant check."""
        pass


class InvariantValidator:
    """Validates invariant check results."""
    
    @staticmethod
    def validate_check_result(result: InvariantCheckResult) -> bool:
        """Validate invariant check result."""
        if not isinstance(result, InvariantCheckResult):
            return False
        
        if not isinstance(result.passed, bool):
            return False
        
        if not isinstance(result.invariant_type, InvariantType):
            return False
        
        if not result.invariant_name:
            return False
        
        return True
    
    @staticmethod
    def validate_violation_entry(entry: InvariantViolationEntry) -> bool:
        """Validate violation log entry."""
        if not isinstance(entry, InvariantViolationEntry):
            return False
        
        if not entry.memory_id or not entry.violation_code:
            return False
        
        return True
