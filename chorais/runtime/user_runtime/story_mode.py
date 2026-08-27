"""
Story mode for step-by-step explainability.

Explains execution pipeline and decisions at each stage.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass(frozen=True, slots=True)
class ExecutionStep:
    """A single execution step in the story."""
    
    step_number: int
    """Step number (1-indexed)."""
    
    phase: str
    """Phase: load|parse|validate|build|route|execute|observe|seal."""
    
    description: str
    """Human-readable description."""
    
    status: str
    """Status: in-progress|success|failure|skipped."""
    
    duration_ms: Optional[float] = None
    """Duration in milliseconds."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    error_message: Optional[str] = None
    """Error message if failed."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "step": self.step_number,
            "phase": self.phase,
            "description": self.description,
            "status": self.status,
            "duration_ms": self.duration_ms,
            "details": self.details,
            "error": self.error_message,
        }


class StoryModeGenerator:
    """Generate step-by-step execution story."""
    
    def __init__(self):
        """Initialize story generator."""
        self.steps: list[ExecutionStep] = []
    
    def add_load_step(self, duration_ms: float, details: dict[str, Any]) -> None:
        """Add load phase step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase="load",
            description="Load chord file",
            status="success",
            duration_ms=duration_ms,
            details=details,
        ))
    
    def add_parse_step(self, duration_ms: float, details: dict[str, Any]) -> None:
        """Add parse phase step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase="parse",
            description="Parse chord AST",
            status="success",
            duration_ms=duration_ms,
            details=details,
        ))
    
    def add_validate_step(
        self,
        duration_ms: float,
        is_valid: bool,
        details: dict[str, Any],
    ) -> None:
        """Add validate phase step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase="validate",
            description="Validate chord file",
            status="success" if is_valid else "failure",
            duration_ms=duration_ms,
            details=details,
        ))
    
    def add_route_step(
        self,
        duration_ms: float,
        route_id: str,
        route_score: float,
    ) -> None:
        """Add route phase step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase="route",
            description=f"Route execution to {route_id}",
            status="success",
            duration_ms=duration_ms,
            details={
                "route_id": route_id,
                "route_score": route_score,
            },
        ))
    
    def add_execute_step(
        self,
        duration_ms: float,
        result: dict[str, Any],
    ) -> None:
        """Add execute phase step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase="execute",
            description="Execute through unified runtime",
            status="success",
            duration_ms=duration_ms,
            details=result,
        ))
    
    def add_error_step(
        self,
        phase: str,
        error_message: str,
        duration_ms: Optional[float] = None,
    ) -> None:
        """Add error step."""
        self.steps.append(ExecutionStep(
            step_number=len(self.steps) + 1,
            phase=phase,
            description=f"Error in {phase} phase",
            status="failure",
            duration_ms=duration_ms,
            error_message=error_message,
        ))
    
    def get_story(self) -> list[ExecutionStep]:
        """Get complete story."""
        return list(self.steps)
    
    def to_dict(self) -> dict[str, Any]:
        """Convert story to dict."""
        return {
            "total_steps": len(self.steps),
            "steps": [step.to_dict() for step in self.steps],
        }
    
    def human_readable(self) -> str:
        """Generate human-readable story."""
        lines = []
        
        lines.append("Execution Story")
        lines.append("─" * 50)
        lines.append("")
        
        for step in self.steps:
            icon = "✓" if step.status == "success" else "✗"
            duration = f" ({step.duration_ms:.2f}ms)" if step.duration_ms else ""
            lines.append(f"{icon} Step {step.step_number}: {step.description}{duration}")
            lines.append(f"   Phase: {step.phase}")
            lines.append(f"   Status: {step.status}")
            
            if step.details:
                lines.append(f"   Details: {step.details}")
            
            if step.error_message:
                lines.append(f"   Error: {step.error_message}")
            
            lines.append("")
        
        return "\n".join(lines)
