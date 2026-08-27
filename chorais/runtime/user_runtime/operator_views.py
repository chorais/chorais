"""
Operator configuration views for user_runtime.

Shows operator-visible configuration and state.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True, slots=True)
class OperatorView:
    """View of operator configuration."""
    
    operator_name: str
    """Operator name."""
    
    operator_version: str
    """Operator version."""
    
    config: dict[str, Any]
    """Operator configuration."""
    
    status: str
    """Status: active|inactive|error."""
    
    error_message: Optional[str] = None
    """Error message if failed."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "name": self.operator_name,
            "version": self.operator_version,
            "config": self.config,
            "status": self.status,
            "error": self.error_message,
        }


class OperatorViewGenerator:
    """Generate operator views."""
    
    def create_operator_view(
        self,
        operator_name: str,
        operator_version: str,
        config: dict[str, Any],
        status: str = "active",
        error_message: Optional[str] = None,
    ) -> OperatorView:
        """Create operator view."""
        return OperatorView(
            operator_name=operator_name,
            operator_version=operator_version,
            config=config,
            status=status,
            error_message=error_message,
        )
    
    def human_readable_operator_view(self, view: OperatorView) -> str:
        """Format operator view as human-readable text."""
        lines = []
        
        lines.append(f"Operator: {view.operator_name}@{view.operator_version}")
        lines.append(f"Status: {view.status}")
        
        if view.config:
            lines.append("Configuration:")
            for key, value in view.config.items():
                lines.append(f"  • {key}: {value}")
        
        if view.error_message:
            lines.append(f"Error: {view.error_message}")
        
        return "\n".join(lines)
