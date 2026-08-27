"""
CLI Output Layer for CEIT‑2.8.0.

Provides ANSI color formatting, structured output, and CI mode detection.
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping, Optional


class ColorMode(Enum):
    """Color output mode."""
    AUTO = "auto"
    COLOR = "color"
    NO_COLOR = "no-color"


class CliColor:
    """ANSI color codes for CLI output."""

    # Basic colors
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    
    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright foreground colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # Semantic colors for routing layer components
    DETERMINISM = BRIGHT_CYAN      # Determinism gates & confidence
    REPLAY = BRIGHT_BLUE           # Replay equivalence
    GOVERNANCE = BRIGHT_MAGENTA    # Governance chains & decisions
    PROVENANCE = BRIGHT_YELLOW     # Provenance lineages
    REGISTRY = BRIGHT_GREEN        # Registry consistency
    ROUTING = BRIGHT_CYAN          # Routing decisions
    
    # Status colors
    SUCCESS = GREEN
    ERROR = RED
    WARNING = YELLOW
    INFO = CYAN
    DEBUG = BRIGHT_BLACK


@dataclass(frozen=True, slots=True)
class ColorPalette:
    """Color palette for CLI output."""
    
    determinism: str = CliColor.DETERMINISM
    replay: str = CliColor.REPLAY
    governance: str = CliColor.GOVERNANCE
    provenance: str = CliColor.PROVENANCE
    registry: str = CliColor.REGISTRY
    routing: str = CliColor.ROUTING
    success: str = CliColor.SUCCESS
    error: str = CliColor.ERROR
    warning: str = CliColor.WARNING
    info: str = CliColor.INFO
    debug: str = CliColor.DEBUG
    
    def disable_colors(self) -> ColorPalette:
        """Return a palette with all colors disabled."""
        return ColorPalette(
            determinism="",
            replay="",
            governance="",
            provenance="",
            registry="",
            routing="",
            success="",
            error="",
            warning="",
            info="",
            debug="",
        )


class CliFormatter:
    """CLI output formatter with color support."""
    
    def __init__(self, mode: ColorMode = ColorMode.AUTO, palette: Optional[ColorPalette] = None):
        """
        Initialize formatter.
        
        Args:
            mode: Color mode (auto, color, no-color)
            palette: Custom color palette
        """
        self.mode = mode
        self.palette = palette or ColorPalette()
        self._enable_colors = self._should_enable_colors()
        
        if not self._enable_colors:
            self.palette = self.palette.disable_colors()
    
    def _should_enable_colors(self) -> bool:
        """Determine if colors should be enabled."""
        if self.mode == ColorMode.COLOR:
            return True
        if self.mode == ColorMode.NO_COLOR:
            return False
        
        # Auto mode: disable in CI
        if self._is_ci_environment():
            return False
        
        # Auto mode: check if stdout is a tty
        return sys.stdout.isatty()
    
    @staticmethod
    def _is_ci_environment() -> bool:
        """Detect if running in CI environment."""
        ci_vars = {
            "CI", "CONTINUOUS_INTEGRATION",
            "GITHUB_ACTIONS", "GITLAB_CI",
            "CIRCLECI", "JENKINS_URL",
            "TRAVIS", "BUILDKITE",
        }
        return any(os.environ.get(var) for var in ci_vars)
    
    def colorize(self, text: str, color: str) -> str:
        """
        Apply color to text.
        
        Args:
            text: Text to colorize
            color: Color code
            
        Returns:
            Colorized text
        """
        if not self._enable_colors or not color:
            return text
        return f"{color}{text}{CliColor.RESET}"
    
    def determinism(self, text: str) -> str:
        """Format determinism text."""
        return self.colorize(text, self.palette.determinism)
    
    def replay(self, text: str) -> str:
        """Format replay text."""
        return self.colorize(text, self.palette.replay)
    
    def governance(self, text: str) -> str:
        """Format governance text."""
        return self.colorize(text, self.palette.governance)
    
    def provenance(self, text: str) -> str:
        """Format provenance text."""
        return self.colorize(text, self.palette.provenance)
    
    def registry(self, text: str) -> str:
        """Format registry text."""
        return self.colorize(text, self.palette.registry)
    
    def routing(self, text: str) -> str:
        """Format routing text."""
        return self.colorize(text, self.palette.routing)
    
    def success(self, text: str) -> str:
        """Format success text."""
        return self.colorize(text, self.palette.success)
    
    def error(self, text: str) -> str:
        """Format error text."""
        return self.colorize(text, self.palette.error)
    
    def warning(self, text: str) -> str:
        """Format warning text."""
        return self.colorize(text, self.palette.warning)
    
    def info(self, text: str) -> str:
        """Format info text."""
        return self.colorize(text, self.palette.info)
    
    def debug(self, text: str) -> str:
        """Format debug text."""
        return self.colorize(text, self.palette.debug)
    
    def bold(self, text: str) -> str:
        """Format bold text."""
        if not self._enable_colors:
            return text
        return f"{CliColor.BOLD}{text}{CliColor.RESET}"
    
    def dim(self, text: str) -> str:
        """Format dimmed text."""
        if not self._enable_colors:
            return text
        return f"{CliColor.DIM}{text}{CliColor.RESET}"
    
    def format_table(self, headers: list[str], rows: list[list[str]]) -> str:
        """
        Format a simple table.
        
        Args:
            headers: Column headers
            rows: Table rows
            
        Returns:
            Formatted table
        """
        if not rows:
            return ""
        
        # Calculate column widths
        widths = [len(h) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(widths):
                    widths[i] = max(widths[i], len(cell))
        
        # Build table
        lines = []
        
        # Header
        header_cells = [h.ljust(w) for h, w in zip(headers, widths)]
        lines.append("  ".join(header_cells))
        lines.append("  ".join("-" * w for w in widths))
        
        # Rows
        for row in rows:
            cells = [str(cell).ljust(w) for cell, w in zip(row, widths)]
            lines.append("  ".join(cells))
        
        return "\n".join(lines)
    
    def format_summary(self, data: Mapping[str, Any], indent: int = 0) -> str:
        """
        Format a summary of key-value pairs.
        
        Args:
            data: Key-value data
            indent: Indentation level
            
        Returns:
            Formatted summary
        """
        lines = []
        prefix = "  " * indent
        
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                lines.append(self.format_summary(value, indent + 1))
            elif isinstance(value, (list, tuple)):
                lines.append(f"{prefix}{key}:")
                for item in value:
                    lines.append(f"{prefix}  - {item}")
            else:
                lines.append(f"{prefix}{key}: {value}")
        
        return "\n".join(lines)


# Global formatter instance
_global_formatter: Optional[CliFormatter] = None


def get_formatter() -> CliFormatter:
    """Get global formatter instance."""
    global _global_formatter
    if _global_formatter is None:
        _global_formatter = CliFormatter()
    return _global_formatter


def set_formatter(formatter: CliFormatter) -> None:
    """Set global formatter instance."""
    global _global_formatter
    _global_formatter = formatter


def set_color_mode(mode: ColorMode) -> None:
    """Set global color mode."""
    set_formatter(CliFormatter(mode=mode))
