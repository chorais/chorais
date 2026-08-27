"""
Error reporting with substrate context.

Provides structured errors with details from all substrate layers.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True, slots=True)
class SubstrateContext:
    """Context about substrate layers at error time."""
    
    determinism_status: Optional[str] = None
    """Determinism status."""
    
    replay_status: Optional[str] = None
    """Replay status."""
    
    governance_status: Optional[str] = None
    """Governance status."""
    
    provenance_status: Optional[str] = None
    """Provenance status."""
    
    registry_status: Optional[str] = None
    """Registry status."""
    
    routing_status: Optional[str] = None
    """Routing status."""


@dataclass(frozen=True, slots=True)
class StructuredError:
    """Structured error with context."""
    
    code: str
    """Error code (e.g., "chord.validation.scena_empty")."""
    
    message: str
    """Human-readable message."""
    
    path: Optional[str] = None
    """Path in IR where error occurred."""
    
    severity: str = "error"
    """Severity: error|warning."""
    
    substrate_context: Optional[SubstrateContext] = None
    """Context from substrate layers."""
    
    suggestion: Optional[str] = None
    """Suggested fix."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "code": self.code,
            "message": self.message,
            "path": self.path,
            "severity": self.severity,
            "substrate_context": {
                "determinism": self.substrate_context.determinism_status,
                "replay": self.substrate_context.replay_status,
                "governance": self.substrate_context.governance_status,
                "provenance": self.substrate_context.provenance_status,
                "registry": self.substrate_context.registry_status,
                "routing": self.substrate_context.routing_status,
            } if self.substrate_context else None,
            "suggestion": self.suggestion,
        }


class ErrorReporter:
    """Report errors with substrate context."""
    
    def report_validation_error(
        self,
        code: str,
        message: str,
        path: Optional[str] = None,
        suggestion: Optional[str] = None,
    ) -> StructuredError:
        """Report validation error."""
        return StructuredError(
            code=code,
            message=message,
            path=path,
            severity="error",
            suggestion=suggestion,
        )
    
    def report_routing_error(
        self,
        code: str,
        message: str,
        governance_status: Optional[str] = None,
        registry_status: Optional[str] = None,
    ) -> StructuredError:
        """Report routing error."""
        return StructuredError(
            code=code,
            message=message,
            severity="error",
            substrate_context=SubstrateContext(
                governance_status=governance_status,
                registry_status=registry_status,
            ),
        )
    
    def report_execution_error(
        self,
        code: str,
        message: str,
        determinism_status: Optional[str] = None,
        replay_status: Optional[str] = None,
        governance_status: Optional[str] = None,
        provenance_status: Optional[str] = None,
    ) -> StructuredError:
        """Report execution error."""
        return StructuredError(
            code=code,
            message=message,
            severity="error",
            substrate_context=SubstrateContext(
                determinism_status=determinism_status,
                replay_status=replay_status,
                governance_status=governance_status,
                provenance_status=provenance_status,
            ),
        )
    
    def human_readable_error(self, error: StructuredError) -> str:
        """Format error as human-readable text."""
        lines = []
        
        lines.append(f"Error [{error.code}]")
        lines.append(f"─" * 40)
        lines.append(error.message)
        
        if error.path:
            lines.append(f"Location: {error.path}")
        
        if error.substrate_context:
            lines.append("")
            lines.append("Substrate Context:")
            if error.substrate_context.determinism_status:
                lines.append(f"  • Determinism: {error.substrate_context.determinism_status}")
            if error.substrate_context.governance_status:
                lines.append(f"  • Governance: {error.substrate_context.governance_status}")
            if error.substrate_context.provenance_status:
                lines.append(f"  • Provenance: {error.substrate_context.provenance_status}")
        
        if error.suggestion:
            lines.append("")
            lines.append(f"Suggestion: {error.suggestion}")
        
        return "\n".join(lines)
