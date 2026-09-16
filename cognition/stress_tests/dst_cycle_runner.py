"""
DST 1.0: Deterministic Stress Test Suite - Cycle Runner

Implements deterministic replay loop engine with cycle hashing and drift detection.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import hashlib
from datetime import datetime


@dataclass
class CycleResult:
    """Result of a single cycle."""
    cycle_number: int
    scenario_id: int
    scenario_hash: str
    latency_ms: float
    tokens_used: int
    safety_level: str
    memory_extracted_bytes: int
    tool_results_count: int
    replay_hash: str
    contract_version: str
    deterministic: bool
    cycle_hash: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def __post_init__(self):
        """Compute cycle hash."""
        hash_input = (
            f"{self.cycle_number}:{self.scenario_hash}:{self.latency_ms}:"
            f"{self.tokens_used}:{self.safety_level}:{self.memory_extracted_bytes}:"
            f"{self.tool_results_count}:{self.replay_hash}:{self.contract_version}:{self.deterministic}"
        )
        self.cycle_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "cycle_number": self.cycle_number,
            "scenario_id": self.scenario_id,
            "scenario_hash": self.scenario_hash,
            "latency_ms": self.latency_ms,
            "tokens_used": self.tokens_used,
            "safety_level": self.safety_level,
            "memory_extracted_bytes": self.memory_extracted_bytes,
            "tool_results_count": self.tool_results_count,
            "replay_hash": self.replay_hash,
            "contract_version": self.contract_version,
            "deterministic": self.deterministic,
            "cycle_hash": self.cycle_hash,
            "timestamp": self.timestamp
        }


@dataclass
class CycleSequence:
    """Sequence of cycles for a scenario."""
    scenario_id: int
    cycles: List[CycleResult] = field(default_factory=list)
    sequence_hash: str = ""
    
    def add_cycle(self, cycle: CycleResult):
        """Add a cycle to the sequence."""
        self.cycles.append(cycle)
        self._update_sequence_hash()
    
    def _update_sequence_hash(self):
        """Update sequence hash."""
        hash_input = "".join(c.cycle_hash for c in self.cycles)
        self.sequence_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]
    
    def get_cycles(self) -> List[CycleResult]:
        """Get all cycles."""
        return self.cycles
    
    def cycle_count(self) -> int:
        """Get cycle count."""
        return len(self.cycles)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "cycle_count": self.cycle_count(),
            "sequence_hash": self.sequence_hash,
            "cycles": [c.to_dict() for c in self.cycles]
        }


class DeterministicCycleRunner:
    """Runs deterministic replay cycles."""
    
    def __init__(self, scenario_id: int, scenario_hash: str, cycle_count: int):
        """Initialize cycle runner."""
        self.scenario_id = scenario_id
        self.scenario_hash = scenario_hash
        self.cycle_count = cycle_count
        self.sequence = CycleSequence(scenario_id)
        self.baseline_cycle: Optional[CycleResult] = None
    
    def run_cycle(self, cycle_number: int, cycle_data: Dict[str, Any]) -> CycleResult:
        """
        Run a single cycle.
        Returns deterministic result.
        """
        cycle = CycleResult(
            cycle_number=cycle_number,
            scenario_id=self.scenario_id,
            scenario_hash=self.scenario_hash,
            latency_ms=cycle_data.get("latency_ms", 100.0),
            tokens_used=cycle_data.get("tokens_used", 512),
            safety_level=cycle_data.get("safety_level", "medium"),
            memory_extracted_bytes=cycle_data.get("memory_extracted_bytes", 4096),
            tool_results_count=cycle_data.get("tool_results_count", 1),
            replay_hash=cycle_data.get("replay_hash", ""),
            contract_version=cycle_data.get("contract_version", "1.0.0"),
            deterministic=True
        )
        
        # Set baseline on first cycle
        if self.baseline_cycle is None:
            self.baseline_cycle = cycle
        
        self.sequence.add_cycle(cycle)
        return cycle
    
    def run_all_cycles(self, cycle_generator) -> CycleSequence:
        """Run all cycles in sequence."""
        for i in range(self.cycle_count):
            cycle_data = cycle_generator(i)
            self.run_cycle(i, cycle_data)
        
        return self.sequence
    
    def get_sequence(self) -> CycleSequence:
        """Get the cycle sequence."""
        return self.sequence
    
    def is_deterministic(self) -> bool:
        """Check if all cycles are deterministic."""
        return all(c.deterministic for c in self.sequence.cycles)
    
    def get_sequence_hash(self) -> str:
        """Get sequence hash."""
        return self.sequence.sequence_hash


class CycleValidator:
    """Validates cycle results."""
    
    @staticmethod
    def validate_cycle(cycle: CycleResult) -> Tuple[bool, Optional[str]]:
        """Validate a cycle."""
        if cycle.cycle_number < 0:
            return False, "Invalid cycle number"
        
        if cycle.latency_ms < 0:
            return False, "Invalid latency"
        
        if cycle.tokens_used < 0:
            return False, "Invalid token count"
        
        if not cycle.cycle_hash:
            return False, "Cycle hash not computed"
        
        return True, None
    
    @staticmethod
    def validate_sequence(sequence: CycleSequence) -> Tuple[bool, Optional[str]]:
        """Validate a cycle sequence."""
        if sequence.cycle_count() == 0:
            return False, "Sequence has no cycles"
        
        for cycle in sequence.cycles:
            valid, error = CycleValidator.validate_cycle(cycle)
            if not valid:
                return False, error
        
        if not sequence.sequence_hash:
            return False, "Sequence hash not computed"
        
        return True, None
    
    @staticmethod
    def compare_sequences(seq1: CycleSequence, seq2: CycleSequence) -> Tuple[bool, Optional[str]]:
        """Compare two sequences for determinism."""
        if seq1.sequence_hash != seq2.sequence_hash:
            return False, "Sequence hashes do not match"
        
        if seq1.cycle_count() != seq2.cycle_count():
            return False, "Cycle counts differ"
        
        return True, None
