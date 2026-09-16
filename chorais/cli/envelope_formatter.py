"""Complete Envelope Formatter with Colorization — Phase 8B.10.

Provides formatted output for NatosEnvelopeV2:
- JSON with syntax highlighting
- YAML with syntax highlighting
- Text with colorization
- Color rules (cyan keys, green strings, yellow numbers, etc.)
"""

from typing import Any, Dict, Optional, List
import json


# ============================================================================
# ANSI COLOR CODES
# ============================================================================

class ANSIColor:
    """ANSI color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"
    
    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"


# ============================================================================
# COLOR FORMATTER
# ============================================================================

class EnvelopeColorFormatter:
    """Formats envelopes with colorization."""
    
    def __init__(self, use_color: bool = True):
        """Initialize formatter.
        
        Args:
            use_color: If False, returns plain text without ANSI codes
        """
        self.use_color = use_color
    
    def format_json(self, envelope_dict: Dict[str, Any], indent: int = 2) -> str:
        """Format envelope as colorized JSON.
        
        Color rules:
        - Keys → cyan
        - Strings → green
        - Numbers → yellow
        - Booleans → magenta
        - Null → dim gray
        - Braces/brackets → blue
        """
        json_str = json.dumps(envelope_dict, sort_keys=True, indent=indent)
        
        if not self.use_color:
            return json_str
        
        return self._colorize_json(json_str)
    
    def format_yaml(self, envelope_dict: Dict[str, Any]) -> str:
        """Format envelope as colorized YAML.
        
        Color rules:
        - Keys → cyan
        - Strings → green
        - Numbers → yellow
        - Booleans → magenta
        - Null → dim gray
        - Bullets → blue
        """
        lines = []
        self._yaml_lines(envelope_dict, lines, indent=0)
        
        if not self.use_color:
            return "\n".join(lines)
        
        return self._colorize_yaml_lines(lines)
    
    def format_text(self, envelope_dict: Dict[str, Any]) -> str:
        """Format envelope as colorized text.
        
        Color rules:
        - Section headers → bold cyan
        - Keys → cyan
        - Values → green
        - Special: namespace → bold green
        - Special: version numbers → bold yellow
        - Special: AbyssRef URIs → bold + underline
        """
        lines = []
        self._text_lines(envelope_dict, lines, indent=0)
        
        if not self.use_color:
            return "\n".join(lines)
        
        return self._colorize_text_lines(lines)
    
    # ========================================================================
    # JSON COLORIZATION
    # ========================================================================
    
    def _colorize_json(self, json_str: str) -> str:
        """Colorize JSON string."""
        result = []
        in_string = False
        in_key = False
        escape = False
        i = 0
        
        while i < len(json_str):
            c = json_str[i]
            
            # Handle escape sequences
            if escape:
                result.append(c)
                escape = False
                i += 1
                continue
            
            if c == "\\":
                escape = True
                result.append(c)
                i += 1
                continue
            
            # Handle strings
            if c == '"':
                if in_string:
                    result.append('"')
                    result.append(ANSIColor.RESET)
                    in_string = False
                    in_key = False
                else:
                    # Check if this is a key (look ahead for colon)
                    j = i + 1
                    while j < len(json_str) and json_str[j] != '"':
                        if json_str[j] == "\\":
                            j += 2
                        else:
                            j += 1
                    if j + 1 < len(json_str):
                        k = j + 1
                        while k < len(json_str) and json_str[k] in " \t\n":
                            k += 1
                        if k < len(json_str) and json_str[k] == ":":
                            in_key = True
                            result.append(ANSIColor.CYAN)
                        else:
                            result.append(ANSIColor.GREEN)
                    else:
                        result.append(ANSIColor.GREEN)
                    result.append('"')
                    in_string = True
                i += 1
                continue
            
            # Handle special characters
            if c in "{}[]":
                result.append(ANSIColor.BLUE)
                result.append(c)
                result.append(ANSIColor.RESET)
                i += 1
                continue
            
            if c == ":" and in_key:
                result.append(ANSIColor.RESET)
                result.append(":")
                in_key = False
                i += 1
                continue
            
            # Handle numbers (not in strings)
            if not in_string and c.isdigit():
                j = i
                while j < len(json_str) and (json_str[j].isdigit() or json_str[j] in ".-e+E"):
                    j += 1
                result.append(ANSIColor.YELLOW)
                result.append(json_str[i:j])
                result.append(ANSIColor.RESET)
                i = j
                continue
            
            # Handle booleans and null (not in strings)
            if not in_string and json_str[i:i+4] == "true":
                result.append(ANSIColor.MAGENTA)
                result.append("true")
                result.append(ANSIColor.RESET)
                i += 4
                continue
            
            if not in_string and json_str[i:i+5] == "false":
                result.append(ANSIColor.MAGENTA)
                result.append("false")
                result.append(ANSIColor.RESET)
                i += 5
                continue
            
            if not in_string and json_str[i:i+4] == "null":
                result.append(ANSIColor.DIM)
                result.append("null")
                result.append(ANSIColor.RESET)
                i += 4
                continue
            
            result.append(c)
            i += 1
        
        return "".join(result)
    
    # ========================================================================
    # YAML FORMATTING & COLORIZATION
    # ========================================================================
    
    @staticmethod
    def _yaml_lines(obj: Any, lines: List[str], indent: int = 0) -> None:
        """Recursively format as YAML lines."""
        prefix = "  " * indent
        
        if isinstance(obj, dict):
            for k, v in sorted(obj.items()):
                if isinstance(v, dict):
                    lines.append(f"{prefix}{k}:")
                    EnvelopeColorFormatter._yaml_lines(v, lines, indent + 1)
                elif isinstance(v, list):
                    lines.append(f"{prefix}{k}:")
                    for item in v:
                        if isinstance(item, dict):
                            EnvelopeColorFormatter._yaml_lines(item, lines, indent + 1)
                        else:
                            lines.append(f"{prefix}  - {item}")
                else:
                    lines.append(f"{prefix}{k}: {v}")
        elif isinstance(obj, list):
            for item in obj:
                if isinstance(item, dict):
                    EnvelopeColorFormatter._yaml_lines(item, lines, indent)
                else:
                    lines.append(f"{prefix}- {item}")
    
    def _colorize_yaml_lines(self, lines: List[str]) -> str:
        """Colorize YAML lines."""
        colored = []
        for line in lines:
            colored.append(self._colorize_yaml_line(line))
        return "\n".join(colored)
    
    def _colorize_yaml_line(self, line: str) -> str:
        """Colorize a single YAML line."""
        if not line.strip():
            return line
        
        # Get indentation
        indent = len(line) - len(line.lstrip())
        indent_str = line[:indent]
        content = line[indent:]
        
        # Handle list items
        if content.startswith("- "):
            key_part = ANSIColor.BLUE + "- " + ANSIColor.RESET
            value_part = content[2:]
            return indent_str + key_part + self._colorize_yaml_value(value_part)
        
        # Handle key-value pairs
        if ":" in content:
            key, value = content.split(":", 1)
            key_part = ANSIColor.CYAN + key + ANSIColor.RESET
            if value.strip():
                return indent_str + key_part + ": " + self._colorize_yaml_value(value.strip())
            else:
                return indent_str + key_part + ":"
        
        return line
    
    @staticmethod
    def _colorize_yaml_value(value: str) -> str:
        """Colorize YAML value."""
        value = value.strip()
        
        if value == "true" or value == "false":
            return ANSIColor.MAGENTA + value + ANSIColor.RESET
        elif value == "null":
            return ANSIColor.DIM + value + ANSIColor.RESET
        elif value.startswith("abyss://"):
            return ANSIColor.BOLD + ANSIColor.UNDERLINE + value + ANSIColor.RESET
        elif value.isdigit() or (value.startswith("-") and value[1:].isdigit()):
            return ANSIColor.YELLOW + value + ANSIColor.RESET
        else:
            return ANSIColor.GREEN + value + ANSIColor.RESET
    
    # ========================================================================
    # TEXT FORMATTING & COLORIZATION
    # ========================================================================
    
    @staticmethod
    def _text_lines(obj: Any, lines: List[str], indent: int = 0) -> None:
        """Recursively format as text lines."""
        prefix = "  " * indent
        
        if isinstance(obj, dict):
            for k, v in sorted(obj.items()):
                if isinstance(v, dict):
                    lines.append(f"{prefix}{k}:")
                    EnvelopeColorFormatter._text_lines(v, lines, indent + 1)
                elif isinstance(v, list):
                    lines.append(f"{prefix}{k}: [")
                    for item in v:
                        if isinstance(item, dict):
                            EnvelopeColorFormatter._text_lines(item, lines, indent + 1)
                        else:
                            lines.append(f"{prefix}  - {item}")
                    lines.append(f"{prefix}]")
                else:
                    lines.append(f"{prefix}{k}: {v}")
    
    def _colorize_text_lines(self, lines: List[str]) -> str:
        """Colorize text lines."""
        colored = []
        for line in lines:
            colored.append(self._colorize_text_line(line))
        return "\n".join(colored)
    
    def _colorize_text_line(self, line: str) -> str:
        """Colorize a single text line."""
        if not line.strip():
            return line
        
        # Get indentation
        indent = len(line) - len(line.lstrip())
        indent_str = line[:indent]
        content = line[indent:]
        
        # Handle key-value pairs
        if ":" in content:
            parts = content.split(":", 1)
            key = parts[0].strip()
            value = parts[1].strip() if len(parts) > 1 else ""
            
            # Special coloring for specific keys
            if key == "namespace":
                key_colored = ANSIColor.CYAN + key + ANSIColor.RESET
                value_colored = ANSIColor.BOLD + ANSIColor.GREEN + value + ANSIColor.RESET
            elif key in ["envelope_version", "version", "patch", "minor", "major"]:
                key_colored = ANSIColor.CYAN + key + ANSIColor.RESET
                value_colored = ANSIColor.BOLD + ANSIColor.YELLOW + value + ANSIColor.RESET
            elif value.startswith("abyss://"):
                key_colored = ANSIColor.CYAN + key + ANSIColor.RESET
                value_colored = ANSIColor.BOLD + ANSIColor.UNDERLINE + value + ANSIColor.RESET
            else:
                key_colored = ANSIColor.CYAN + key + ANSIColor.RESET
                value_colored = ANSIColor.GREEN + value + ANSIColor.RESET
            
            return indent_str + key_colored + ": " + value_colored
        
        return line


# ============================================================================
# FORMATTER FUNCTIONS
# ============================================================================

def format_envelope(
    envelope_dict: Dict[str, Any],
    output_format: str = "json",
    use_color: bool = True,
) -> str:
    """Format envelope for output.
    
    Args:
        envelope_dict: Envelope dict to format
        output_format: "json", "yaml", or "text"
        use_color: If True, use ANSI colors
        
    Returns:
        Formatted string
    """
    formatter = EnvelopeColorFormatter(use_color=use_color)
    
    if output_format == "json":
        return formatter.format_json(envelope_dict)
    elif output_format == "yaml":
        return formatter.format_yaml(envelope_dict)
    elif output_format == "text":
        return formatter.format_text(envelope_dict)
    else:
        return formatter.format_json(envelope_dict)
