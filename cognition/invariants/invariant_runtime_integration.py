"""
SIT 1.0: Semantic Invariant Tests - Runtime Integration

Orchestrates invariant checking and logging into EE-1.0 extensions.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Any, List, Tuple, Optional
from datetime import datetime

from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantViolationEntry,
    InvariantCheckLogEntry, InvariantSeverity
)
from cognition.invariants.persona_invariants import PersonaInvariantChecker
from cognition.invariants.safety_invariants import SafetyInvariantChecker
from cognition.invariants.memory_invariants import MemoryInvariantChecker
from cognition.invariants.tool_invariants import ToolInvariantChecker
from cognition.invariants.query_invariants import QueryInvariantChecker
from cognition.invariants.provider_invariants import ProviderInvariantChecker
from cognition.invariants.replay_invariants import ReplayInvariantChecker


@dataclass
class InvariantViolationLog:
    """EE-1.0 extension: Invariant violation log."""
    violations: List[InvariantViolationEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violations": [v.to_dict() for v in self.violations]
        }


@dataclass
class InvariantCheckLog:
    """EE-1.0 extension: Invariant check log."""
    checks: List[InvariantCheckLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "checks": [c.to_dict() for c in self.checks]
        }


class SemanticInvariantExecutor:
    """Orchestrates invariant checking and logging."""
    
    def __init__(self):
        self.violation_log = InvariantViolationLog()
        self.check_log = InvariantCheckLog()
    
    def check_all_invariants(
        self,
        execution_context: Dict[str, Any],
        execution_stage: str  # "pre_execution" or "post_execution"
    ) -> Tuple[bool, List[InvariantCheckResult]]:
        """
        Execute all invariant checks for current execution stage.
        Returns (all_passed, results_list).
        """
        results = []
        
        # Pre-execution invariants
        if execution_stage == "pre_execution":
            # Query invariants
            if "query" in execution_context and "query_hash" in execution_context:
                valid, error = QueryInvariantChecker.check_query_hash_correctness(
                    execution_context["query"],
                    execution_context["query_hash"]
                )
                result = InvariantCheckResult(
                    passed=valid,
                    invariant_type=InvariantType.QUERY,
                    invariant_name="query_hash_correctness",
                    error_code=error
                )
                results.append(result)
        
        # Post-execution invariants
        if execution_stage == "post_execution":
            # Persona invariants
            if "original_persona_id" in execution_context and "current_persona_id" in execution_context:
                valid, error = PersonaInvariantChecker.check_persona_id_stability(
                    execution_context["original_persona_id"],
                    execution_context["current_persona_id"]
                )
                result = InvariantCheckResult(
                    passed=valid,
                    invariant_type=InvariantType.PERSONA,
                    invariant_name="persona_id_stability",
                    error_code=error
                )
                results.append(result)
            
            # Safety invariants
            if "original_safety_level" in execution_context and "current_safety_level" in execution_context:
                valid, error = SafetyInvariantChecker.check_safety_level_monotonicity(
                    execution_context["original_safety_level"],
                    execution_context["current_safety_level"]
                )
                result = InvariantCheckResult(
                    passed=valid,
                    invariant_type=InvariantType.SAFETY,
                    invariant_name="safety_level_monotonicity",
                    error_code=error
                )
                results.append(result)
        
        # Determine if all passed
        all_passed = all(result.passed for result in results)
        
        # Log violations
        for result in results:
            if not result.passed:
                violation = InvariantViolationEntry(
                    memory_id=f"invariant_violation_{execution_context.get('execution_id', 'unknown')}",
                    invariant_type=result.invariant_type,
                    invariant_name=result.invariant_name,
                    violation_code=result.error_code or "UNKNOWN",
                    violation_message=result.error_message or "Unknown violation",
                    severity=result.severity
                )
                self.violation_log.violations.append(violation)
        
        return all_passed, results
    
    def check_cross_contract_invariants(
        self,
        cic_trace_hash: str,
        crc_trace_hash: str,
        cec_cic_ref: str,
        cec_crc_ref: str
    ) -> Tuple[bool, List[InvariantCheckResult]]:
        """
        Check cross-contract invariants.
        Returns (all_passed, results_list).
        """
        results = []
        
        # CIC trace_hash == CRC metadata trace_hash
        if cic_trace_hash == crc_trace_hash:
            result = InvariantCheckResult(
                passed=True,
                invariant_type=InvariantType.CROSS_CONTRACT,
                invariant_name="cic_crc_trace_hash_alignment"
            )
        else:
            result = InvariantCheckResult(
                passed=False,
                invariant_type=InvariantType.CROSS_CONTRACT,
                invariant_name="cic_crc_trace_hash_alignment",
                error_code="SIT_CROSS_001",
                error_message="CIC trace hash does not match CRC",
                severity=InvariantSeverity.CRITICAL
            )
        results.append(result)
        
        # CEC must reference CIC and CRC consistently
        if cec_cic_ref and cec_crc_ref:
            result = InvariantCheckResult(
                passed=True,
                invariant_type=InvariantType.CROSS_CONTRACT,
                invariant_name="cec_cic_crc_consistency"
            )
        else:
            result = InvariantCheckResult(
                passed=False,
                invariant_type=InvariantType.CROSS_CONTRACT,
                invariant_name="cec_cic_crc_consistency",
                error_code="SIT_CROSS_002",
                error_message="CEC does not reference CIC and CRC",
                severity=InvariantSeverity.HIGH
            )
        results.append(result)
        
        all_passed = all(result.passed for result in results)
        return all_passed, results
    
    def get_violation_log(self) -> List[Dict[str, Any]]:
        """Get violation log entries."""
        return [v.to_dict() for v in self.violation_log.violations]
    
    def get_check_log(self) -> List[Dict[str, Any]]:
        """Get check log entries."""
        return [c.to_dict() for c in self.check_log.checks]
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "violations": self.get_violation_log(),
            "checks": self.get_check_log()
        }
