"""ECE 1.0 Schema - Canonical End-to-End Cognition Envelope."""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, Tuple
from enum import Enum
import hashlib
import json
from datetime import datetime


class ECEStatus(Enum):
    """ECE execution status."""
    CREATED = "created"
    VALIDATED = "validated"
    EXECUTED = "executed"
    FAILED = "failed"


@dataclass
class ECESchema:
    """Canonical ECE 1.0 envelope schema."""
    ece_id: str
    ece_hash: str = ""
    contracts: Dict[str, Any] = field(default_factory=dict)
    invariants: Dict[str, Any] = field(default_factory=dict)
    stress: Dict[str, Any] = field(default_factory=dict)
    faults: Dict[str, Any] = field(default_factory=dict)
    providers: Dict[str, Any] = field(default_factory=dict)
    replay: Dict[str, Any] = field(default_factory=dict)
    persona: Dict[str, Any] = field(default_factory=dict)
    memory: Dict[str, Any] = field(default_factory=dict)
    tools: Dict[str, Any] = field(default_factory=dict)
    query: Dict[str, Any] = field(default_factory=dict)
    safety: Dict[str, Any] = field(default_factory=dict)
    contract_evolution: Dict[str, Any] = field(default_factory=dict)
    pipeline: Dict[str, Any] = field(default_factory=dict)
    status: ECEStatus = field(default=ECEStatus.CREATED)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    validation_errors: list = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to canonical dictionary with ordered fields."""
        return {
            "ece_id": self.ece_id,
            "ece_hash": self.ece_hash,
            "contracts": self.contracts,
            "invariants": self.invariants,
            "stress": self.stress,
            "faults": self.faults,
            "providers": self.providers,
            "replay": self.replay,
            "persona": self.persona,
            "memory": self.memory,
            "tools": self.tools,
            "query": self.query,
            "safety": self.safety,
            "contract_evolution": self.contract_evolution,
            "pipeline": self.pipeline,
            "status": self.status.value,
            "timestamp": self.timestamp
        }
    
    def compute_hash(self) -> str:
        """Compute deterministic ECE hash."""
        # Create canonical representation for hashing (exclude hash field)
        hash_dict = {k: v for k, v in self.to_dict().items() if k != "ece_hash"}
        canonical_json = json.dumps(hash_dict, sort_keys=True, separators=(',', ':'))
        self.ece_hash = hashlib.sha256(canonical_json.encode()).hexdigest()[:16]
        return self.ece_hash


@dataclass
class ECEContractComponent:
    """Represents a single contract component within ECE."""
    contract_name: str
    contract_version: str
    contract_status: str
    requirements_met: int
    requirements_total: int
    error_code: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "name": self.contract_name,
            "version": self.contract_version,
            "status": self.contract_status,
            "requirements": f"{self.requirements_met}/{self.requirements_total}",
            "error_code": self.error_code
        }


@dataclass
class ECEInvariant:
    """Represents a semantic invariant within ECE."""
    invariant_id: str
    invariant_type: str
    description: str
    verified: bool
    error_code: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "id": self.invariant_id,
            "type": self.invariant_type,
            "description": self.description,
            "verified": self.verified,
            "error_code": self.error_code
        }


@dataclass
class ECEFailureGate:
    """ECE failure gate definition."""
    gate_id: str
    gate_type: str
    threshold: float
    current_value: float
    passes: bool
    error_code: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "id": self.gate_id,
            "type": self.gate_type,
            "threshold": self.threshold,
            "current_value": self.current_value,
            "passes": self.passes,
            "error_code": self.error_code
        }


class SchemaValidator:
    """Validates ECE schema structure."""
    
    @staticmethod
    def validate_schema(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate ECE schema."""
        if not schema.ece_id:
            return False, "ECE ID is required"
        
        # Verify required sections exist
        required_sections = ["contracts", "invariants", "stress", "faults", "providers"]
        for section in required_sections:
            if section not in schema.to_dict():
                return False, f"Missing required section: {section}"
        
        return True, None
    
    @staticmethod
    def validate_component(component: ECEContractComponent) -> Tuple[bool, Optional[str]]:
        """Validate contract component."""
        if not component.contract_name:
            return False, "Contract name required"
        
        if component.requirements_met < 0 or component.requirements_total < 0:
            return False, "Invalid requirement counts"
        
        return True, None
    
    @staticmethod
    def validate_invariant(invariant: ECEInvariant) -> Tuple[bool, Optional[str]]:
        """Validate invariant."""
        if not invariant.invariant_id:
            return False, "Invariant ID required"
        
        if not invariant.invariant_type:
            return False, "Invariant type required"
        
        return True, None
    
    @staticmethod
    def validate_failure_gate(gate: ECEFailureGate) -> Tuple[bool, Optional[str]]:
        """Validate failure gate."""
        if not gate.gate_id:
            return False, "Gate ID required"
        
        if gate.threshold < 0 or gate.threshold > 1.0:
            return False, "Invalid gate threshold"
        
        if gate.current_value < 0 or gate.current_value > 1.0:
            return False, "Invalid gate value"
        
        return True, None
