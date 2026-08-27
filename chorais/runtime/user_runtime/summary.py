"""
Human-readable execution summaries for user_runtime.

Provides summaries of chord execution with all substrate layers.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Optional


@dataclass(frozen=True, slots=True)
class ExecutionSummary:
    """Summary of chord execution."""
    
    chord_path: str
    """Path to chord file."""
    
    execution_target: str
    """Target executed: scena|persona."""
    
    status: str
    """Overall status: success|failure|partial."""
    
    duration_ms: float
    """Total execution time in milliseconds."""
    
    determinism_confidence: float = 1.0
    """Determinism confidence (0.0-1.0)."""
    
    replay_confidence: float = 1.0
    """Replay equivalence confidence."""
    
    governance_approval: bool = True
    """Whether governance approved."""
    
    registry_consistent: bool = True
    """Whether registry is consistent."""
    
    provenance_sealed: bool = True
    """Whether provenance is sealed."""
    
    route_score: float = 0.0
    """Routing score (0.0-1.0)."""
    
    error_message: Optional[str] = None
    """Error message if failed."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict (JSON serializable)."""
        return {
            "chord_path": self.chord_path,
            "execution_target": self.execution_target,
            "status": self.status,
            "duration_ms": self.duration_ms,
            "determinism_confidence": self.determinism_confidence,
            "replay_confidence": self.replay_confidence,
            "governance_approval": self.governance_approval,
            "registry_consistent": self.registry_consistent,
            "provenance_sealed": self.provenance_sealed,
            "route_score": self.route_score,
            "error_message": self.error_message,
        }
    
    def human_readable(self) -> str:
        """Generate human-readable summary."""
        lines = []
        
        lines.append(f"Chord Execution Summary")
        lines.append(f"─" * 40)
        lines.append(f"Path: {self.chord_path}")
        lines.append(f"Target: {self.execution_target}")
        lines.append(f"Status: {self.status.upper()}")
        lines.append(f"Duration: {self.duration_ms:.2f}ms")
        lines.append("")
        
        lines.append("Substrate Layers:")
        lines.append(f"  • Determinism: {self.determinism_confidence:.0%} confidence")
        lines.append(f"  • Replay: {self.replay_confidence:.0%} confidence")
        lines.append(f"  • Governance: {'✓ Approved' if self.governance_approval else '✗ Rejected'}")
        lines.append(f"  • Registry: {'✓ Consistent' if self.registry_consistent else '✗ Diverged'}")
        lines.append(f"  • Provenance: {'✓ Sealed' if self.provenance_sealed else '✗ Drifted'}")
        lines.append(f"  • Routing: {self.route_score:.0%} score")
        
        if self.error_message:
            lines.append("")
            lines.append(f"Error: {self.error_message}")
        
        return "\n".join(lines)


@dataclass(frozen=True, slots=True)
class ValidationSummary:
    """Summary of chord validation."""
    
    chord_path: str
    """Path to chord file."""
    
    is_valid: bool
    """Whether chord is valid."""
    
    error_count: int = 0
    """Number of errors."""
    
    warning_count: int = 0
    """Number of warnings."""
    
    issues: list[str] = field(default_factory=list)
    """List of issue descriptions."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "chord_path": self.chord_path,
            "is_valid": self.is_valid,
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "issues": self.issues,
        }
    
    def human_readable(self) -> str:
        """Generate human-readable summary."""
        lines = []
        
        lines.append(f"Chord Validation Summary")
        lines.append(f"─" * 40)
        lines.append(f"Path: {self.chord_path}")
        lines.append(f"Status: {'✓ VALID' if self.is_valid else '✗ INVALID'}")
        lines.append(f"Errors: {self.error_count}")
        lines.append(f"Warnings: {self.warning_count}")
        
        if self.issues:
            lines.append("")
            lines.append("Issues:")
            for issue in self.issues:
                lines.append(f"  • {issue}")
        
        return "\n".join(lines)


class SummaryGenerator:
    """Generate execution and validation summaries."""
    
    def generate_execution_summary(
        self,
        chord_path: str,
        execution_target: str,
        status: str,
        duration_ms: float,
        determinism_confidence: float = 1.0,
        replay_confidence: float = 1.0,
        governance_approval: bool = True,
        registry_consistent: bool = True,
        provenance_sealed: bool = True,
        route_score: float = 0.0,
        error_message: Optional[str] = None,
    ) -> ExecutionSummary:
        """Generate execution summary."""
        return ExecutionSummary(
            chord_path=chord_path,
            execution_target=execution_target,
            status=status,
            duration_ms=duration_ms,
            determinism_confidence=determinism_confidence,
            replay_confidence=replay_confidence,
            governance_approval=governance_approval,
            registry_consistent=registry_consistent,
            provenance_sealed=provenance_sealed,
            route_score=route_score,
            error_message=error_message,
        )
    
    def generate_validation_summary(
        self,
        chord_path: str,
        is_valid: bool,
        error_count: int = 0,
        warning_count: int = 0,
        issues: Optional[list[str]] = None,
    ) -> ValidationSummary:
        """Generate validation summary."""
        return ValidationSummary(
            chord_path=chord_path,
            is_valid=is_valid,
            error_count=error_count,
            warning_count=warning_count,
            issues=issues or [],
        )
