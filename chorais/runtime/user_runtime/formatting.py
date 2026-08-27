"""
Formatting primitives for user_runtime.

Provides color tags, semantic tags, indentation, and icons.
Web UI safe (all structured, no direct ANSI).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Literal
from enum import Enum


class ColorTag(str, Enum):
    """Semantic color tags (Web UI safe)."""
    
    SUCCESS = "success"
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"
    DEBUG = "debug"
    NEUTRAL = "neutral"
    HIGHLIGHT = "highlight"


class IconTag(str, Enum):
    """Semantic icon tags."""
    
    CHECK = "✓"
    CROSS = "✗"
    ARROW_RIGHT = "→"
    ARROW_DOWN = "↓"
    CIRCLE = "●"
    DIAMOND = "◆"
    PLUS = "+"
    MINUS = "-"
    ELLIPSIS = "…"


@dataclass(frozen=True, slots=True)
class FormattedText:
    """Formatted text with semantic tags."""
    
    text: str
    """Text content."""
    
    color: Optional[ColorTag] = None
    """Color tag for Web UI."""
    
    icon: Optional[IconTag] = None
    """Icon tag."""
    
    bold: bool = False
    """Bold formatting."""
    
    indent_level: int = 0
    """Indentation level."""
    
    def to_dict(self) -> dict:
        """Convert to dict."""
        return {
            "text": self.text,
            "color": self.color.value if self.color else None,
            "icon": self.icon.value if self.icon else None,
            "bold": self.bold,
            "indent_level": self.indent_level,
        }


class TextFormatter:
    """Format text with semantic tags."""
    
    def __init__(self, enable_colors: bool = True):
        """Initialize formatter."""
        self.enable_colors = enable_colors
    
    def success(self, text: str, indent: int = 0) -> FormattedText:
        """Create success text."""
        return FormattedText(
            text=text,
            color=ColorTag.SUCCESS,
            icon=IconTag.CHECK,
            indent_level=indent,
        )
    
    def error(self, text: str, indent: int = 0) -> FormattedText:
        """Create error text."""
        return FormattedText(
            text=text,
            color=ColorTag.ERROR,
            icon=IconTag.CROSS,
            indent_level=indent,
        )
    
    def warning(self, text: str, indent: int = 0) -> FormattedText:
        """Create warning text."""
        return FormattedText(
            text=text,
            color=ColorTag.WARNING,
            indent_level=indent,
        )
    
    def info(self, text: str, indent: int = 0) -> FormattedText:
        """Create info text."""
        return FormattedText(
            text=text,
            color=ColorTag.INFO,
            indent_level=indent,
        )
    
    def heading(self, text: str, level: int = 1) -> FormattedText:
        """Create heading text."""
        return FormattedText(
            text=text,
            bold=True,
            color=ColorTag.HIGHLIGHT,
            indent_level=0,
        )
    
    def format_ansi(self, fmt: FormattedText) -> str:
        """Format with ANSI codes (CLI only)."""
        if not self.enable_colors:
            return "  " * fmt.indent_level + fmt.text
        
        # Map colors to ANSI
        color_map = {
            ColorTag.SUCCESS: "\033[92m",
            ColorTag.ERROR: "\033[91m",
            ColorTag.WARNING: "\033[93m",
            ColorTag.INFO: "\033[94m",
            ColorTag.DEBUG: "\033[90m",
            ColorTag.HIGHLIGHT: "\033[96m",
        }
        
        reset = "\033[0m"
        bold = "\033[1m" if fmt.bold else ""
        color = color_map.get(fmt.color, "")
        indent = "  " * fmt.indent_level
        icon = f"{fmt.icon} " if fmt.icon else ""
        
        return f"{indent}{bold}{color}{icon}{fmt.text}{reset}"


@dataclass(frozen=True, slots=True)
class Table:
    """Structured table output."""
    
    headers: list[str]
    """Column headers."""
    
    rows: list[list[str]]
    """Table rows."""
    
    title: Optional[str] = None
    """Table title."""
    
    def to_dict(self) -> dict:
        """Convert to dict."""
        return {
            "title": self.title,
            "headers": self.headers,
            "rows": self.rows,
        }
    
    def to_markdown(self) -> str:
        """Convert to Markdown."""
        lines = []
        
        if self.title:
            lines.append(f"### {self.title}\n")
        
        # Header
        lines.append("| " + " | ".join(self.headers) + " |")
        lines.append("|" + "|".join([" --- "] * len(self.headers)) + "|")
        
        # Rows
        for row in self.rows:
            lines.append("| " + " | ".join(row) + " |")
        
        return "\n".join(lines)
