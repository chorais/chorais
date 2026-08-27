"""
Plugin base class and interface for user_runtime.

Defines the plugin contract for presentation layer extensions.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Optional


class UserRuntimePlugin(ABC):
    """Base class for user_runtime plugins."""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Plugin name."""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """Plugin version."""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Plugin description."""
        pass
    
    @abstractmethod
    def initialize(self) -> None:
        """Initialize plugin (called once at startup)."""
        pass
    
    @abstractmethod
    def shutdown(self) -> None:
        """Shutdown plugin (called once at teardown)."""
        pass
    
    def add_summary_section(
        self,
        summary: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Add custom summary section (optional).
        
        Args:
            summary: Current summary dict
            
        Returns:
            Enhanced summary dict (MUST NOT MUTATE input)
            
        Plugins MUST NOT mutate the input summary.
        """
        return summary
    
    def add_artifact_view(
        self,
        artifacts: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Add custom artifact view (optional).
        
        Args:
            artifacts: Current artifacts dict
            
        Returns:
            Enhanced artifacts dict (MUST NOT MUTATE input)
        """
        return artifacts
    
    def add_story_step(
        self,
        story: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """
        Add custom story step (optional).
        
        Args:
            story: Current story steps
            
        Returns:
            Enhanced story steps (MUST NOT MUTATE input)
        """
        return story
    
    def add_structured_output_format(
        self,
        format_name: str,
        data: dict[str, Any],
    ) -> Optional[str]:
        """
        Add custom output format (optional).
        
        Args:
            format_name: Format name (e.g., "my-format")
            data: Data to format
            
        Returns:
            Formatted string or None if not handled
        """
        return None
    
    def add_operator_view_section(
        self,
        view: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Add custom operator view section (optional).
        
        Args:
            view: Current operator view
            
        Returns:
            Enhanced view (MUST NOT MUTATE input)
        """
        return view
    
    def add_background_status_section(
        self,
        status: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Add custom background status section (optional).
        
        Args:
            status: Current status
            
        Returns:
            Enhanced status (MUST NOT MUTATE input)
        """
        return status
    
    def validate_safety(self) -> bool:
        """
        Validate that plugin is safe (no mutations).
        
        Called before plugin is loaded.
        Default: True
        """
        return True


class DashboardPlugin(UserRuntimePlugin):
    """Base class for dashboard plugins."""
    
    @property
    @abstractmethod
    def dashboard_type(self) -> str:
        """Dashboard type (e.g., 'dependency-graph', 'timeline')."""
        pass
    
    @abstractmethod
    def render_dashboard(
        self,
        execution_data: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Render dashboard from execution data.
        
        Args:
            execution_data: Complete execution data
            
        Returns:
            Dashboard structure (JSON serializable)
        """
        pass
