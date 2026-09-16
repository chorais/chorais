"""Phase 8B.7: Standardized Argument Parsing Utility

Provides unified argument parsing across all CLI binaries (chorais, chord, sutarti, cognition).

This module ensures:
- Identical versioning flag behavior
- Identical help text formatting
- Identical error handling
- Consistent namespace semantics
- Consistent version semantics
"""

import argparse
import os
import sys
from typing import Optional, Dict, Any


class StandardizedArgumentParser(argparse.ArgumentParser):
    """Extended ArgumentParser with standardized behavior."""
    
    def error(self, message: str) -> None:
        """Override error to provide consistent error formatting."""
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: error: {message}\n")


def add_global_versioning_flags(parser: argparse.ArgumentParser) -> None:
    """Add standard global versioning flags to any ArgumentParser.
    
    These flags are added at the parser level (not subparsers) to ensure they
    apply to all subcommands.
    
    Args:
        parser: ArgumentParser instance to add flags to
    """
    parser.add_argument(
        '--envelope-version',
        type=int,
        choices=[1, 2],
        default=1,
        help=(
            'NatosEnvelope version: '
            '1 (default, backward compatible) or '
            '2 (namespace-aware, deterministic rewriting)'
        ),
    )
    
    parser.add_argument(
        '--namespace',
        type=str,
        default=None,
        help=(
            'Abyss namespace for versioned storage. '
            'Default: exec/<execution_id>. '
            'Format: [team|user|system]/<identifier>[/<subpath>]*'
        ),
    )
    
    parser.add_argument(
        '--output-format',
        type=str,
        choices=['json', 'yaml', 'text'],
        default=None,
        help=(
            'Output format for structured commands. '
            'Default: json for structured, text for utilities. '
            'Can also be set via OUTPUT_FORMAT env var.'
        ),
    )
    
    parser.add_argument(
        '--no-color',
        action='store_true',
        help=(
            'Disable ANSI color and styling in output. '
            'Can also be set via NO_COLOR env var.'
        ),
    )


def add_standard_color_flags(parser: argparse.ArgumentParser) -> None:
    """Add standard color control flags.
    
    Note: This is included in add_global_versioning_flags but available separately
    for backward compatibility.
    
    Args:
        parser: ArgumentParser instance to add flags to
    """
    parser.add_argument(
        '--no-color',
        action='store_true',
        help='Disable ANSI color output',
    )


def validate_namespace_format(namespace: str) -> bool:
    """Validate namespace format.
    
    Valid formats:
    - exec/<uuid>
    - team/<identifier>
    - user/<identifier>
    - system/<identifier>
    - <prefix>/<identifier>[/<subpath>]*
    
    Args:
        namespace: Namespace string to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not namespace:
        return False
    
    parts = namespace.split('/')
    if len(parts) < 2:
        return False
    
    # Each part must be non-empty and contain only alphanumeric, -, _
    for part in parts:
        if not part or not all(c.isalnum() or c in '-_' for c in part):
            return False
    
    return True


def parse_args_with_standard_behavior(
    parser: argparse.ArgumentParser,
    argv: Optional[list[str]] = None,
) -> argparse.Namespace:
    """Parse arguments with standard error handling and validation.
    
    Args:
        parser: ArgumentParser to use
        argv: Arguments to parse (default: sys.argv[1:])
        
    Returns:
        Parsed arguments namespace
        
    Raises:
        SystemExit: On parsing error or validation failure
    """
    args = parser.parse_args(argv)
    
    # Validate envelope version if provided
    if hasattr(args, 'envelope_version') and args.envelope_version not in [1, 2]:
        parser.error(
            f"Invalid envelope version: {args.envelope_version}. "
            "Must be 1 or 2."
        )
    
    # Validate namespace format if provided
    if hasattr(args, 'namespace') and args.namespace:
        if not validate_namespace_format(args.namespace):
            parser.error(
                f"Invalid namespace format: {args.namespace}. "
                "Must be: prefix/identifier[/subpath]* "
                "(alphanumeric, -, _ only)"
            )
    
    # Validate output format if provided
    if hasattr(args, 'output_format') and args.output_format:
        if args.output_format not in ['json', 'yaml', 'text']:
            parser.error(
                f"Invalid output format: {args.output_format}. "
                "Must be: json, yaml, or text."
            )
    
    return args


def get_output_format_from_args_or_env(args: argparse.Namespace) -> str:
    """Determine output format from args or environment variable.
    
    Priority:
    1. Command-line --output-format flag
    2. OUTPUT_FORMAT environment variable
    3. Default: 'json'
    
    Args:
        args: Parsed arguments namespace
        
    Returns:
        Output format string ('json', 'yaml', or 'text')
    """
    # Check if output_format attribute exists and was provided
    if hasattr(args, 'output_format') and args.output_format:
        return args.output_format
    
    # Check environment variable
    env_format = os.environ.get('OUTPUT_FORMAT', '').strip().lower()
    if env_format in ['json', 'yaml', 'text']:
        return env_format
    
    # Default to JSON for structured output
    return 'json'


def should_use_color(args: argparse.Namespace) -> bool:
    """Determine if color output should be used.
    
    Priority:
    1. Command-line --no-color flag
    2. NO_COLOR environment variable
    3. Default: True (use color)
    
    Args:
        args: Parsed arguments namespace
        
    Returns:
        True if color should be used, False otherwise
    """
    # Check if --no-color flag was provided
    if hasattr(args, 'no_color') and args.no_color:
        return False
    
    # Check NO_COLOR environment variable
    if os.environ.get('NO_COLOR'):
        return False
    
    # Default to using color
    return True


def create_version_context_from_args(
    args: argparse.Namespace,
    cli_name: str,
) -> Dict[str, Any]:
    """Create a version context dictionary from parsed arguments.
    
    This context is used throughout the CLI to track versioning and namespace
    information.
    
    Args:
        args: Parsed arguments namespace
        cli_name: Name of the CLI binary (chorais, chord, sutarti, cognition)
        
    Returns:
        Version context dictionary with:
        - envelope_version
        - namespace
        - output_format
        - use_color
        - cli_name
    """
    from uuid import uuid4
    
    envelope_version = getattr(args, 'envelope_version', 1)
    namespace = getattr(args, 'namespace', None)
    output_format = get_output_format_from_args_or_env(args)
    use_color = should_use_color(args)
    
    # Generate default namespace if not provided
    if not namespace:
        namespace = f"exec/{uuid4()}"
    
    return {
        'envelope_version': envelope_version,
        'namespace': namespace,
        'output_format': output_format,
        'use_color': use_color,
        'cli_name': cli_name,
        'execution_id': str(uuid4()),
        'trace_id': str(uuid4()),
    }


# Color constants for output formatting
class ANSIColors:
    """ANSI color codes for terminal output."""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    
    # Foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    @classmethod
    def colorize(cls, text: str, color: str, use_color: bool = True) -> str:
        """Apply color to text if color output is enabled.
        
        Args:
            text: Text to colorize
            color: Color code from ANSIColors
            use_color: Whether to apply color
            
        Returns:
            Colorized text (with ANSI codes) or plain text
        """
        if not use_color:
            return text
        return f"{color}{text}{cls.RESET}"


def colorize_json_output(json_text: str, use_color: bool = True) -> str:
    """Colorize JSON output for terminal display.
    
    Color rules:
    - Keys (field names) → cyan
    - String values → green
    - Numbers → yellow
    - Booleans → magenta
    - null → dim gray
    - Brackets/braces → blue
    - AbyssRef URIs → bold + underline
    
    Args:
        json_text: JSON string to colorize
        use_color: Whether to apply color
        
    Returns:
        Colorized JSON string
    """
    if not use_color:
        return json_text
    
    import re
    result = json_text
    
    # Color keys (in quotes followed by colon)
    result = re.sub(
        r'"([^"]+)"\s*:',
        lambda m: f'{ANSIColors.CYAN}"{m.group(1)}"{ANSIColors.RESET}:',
        result
    )
    
    # Color string values (but not keys)
    result = re.sub(
        r':\s*"([^"]*)"',
        lambda m: f': {ANSIColors.GREEN}"{m.group(1)}"{ANSIColors.RESET}',
        result
    )
    
    # Color numbers
    result = re.sub(
        r'(:\s*)(\d+\.?\d*)',
        lambda m: f'{m.group(1)}{ANSIColors.YELLOW}{m.group(2)}{ANSIColors.RESET}',
        result
    )
    
    # Color booleans
    result = re.sub(
        r'\b(true|false)\b',
        lambda m: f'{ANSIColors.MAGENTA}{m.group(1)}{ANSIColors.RESET}',
        result
    )
    
    # Color null
    result = re.sub(
        r'\bnull\b',
        lambda m: f'{ANSIColors.DIM}{ANSIColors.BRIGHT_BLACK}null{ANSIColors.RESET}',
        result
    )
    
    # Color brackets and braces
    result = result.replace('{', f'{ANSIColors.BLUE}{{{ANSIColors.RESET}')
    result = result.replace('}', f'{ANSIColors.BLUE}}}{ANSIColors.RESET}')
    result = result.replace('[', f'{ANSIColors.BLUE}[{ANSIColors.RESET}')
    result = result.replace(']', f'{ANSIColors.BLUE}]{ANSIColors.RESET}')
    
    # Color AbyssRef URIs (abyss://...)
    result = re.sub(
        r'(abyss://[^\s"]+)',
        lambda m: f'{ANSIColors.BOLD}{ANSIColors.UNDERLINE}{ANSIColors.GREEN}{m.group(1)}{ANSIColors.RESET}',
        result
    )
    
    return result


def colorize_yaml_output(yaml_text: str, use_color: bool = True) -> str:
    """Colorize YAML output for terminal display.
    
    Color rules (similar to JSON):
    - Keys → cyan
    - String values → green
    - Numbers → yellow
    - Booleans → magenta
    - null → dim gray
    - Dashes/colons → blue
    - AbyssRef URIs → bold + underline
    
    Args:
        yaml_text: YAML string to colorize
        use_color: Whether to apply color
        
    Returns:
        Colorized YAML string
    """
    if not use_color:
        return yaml_text
    
    import re
    lines = yaml_text.split('\n')
    result_lines = []
    
    for line in lines:
        if not line.strip():
            result_lines.append(line)
            continue
        
        # Match YAML key-value pattern: "key: value"
        match = re.match(r'^(\s*)([^\s:]+):\s*(.*)$', line)
        if match:
            indent, key, value = match.groups()
            # Colorize key
            colored_key = f'{ANSIColors.CYAN}{key}{ANSIColors.RESET}'
            
            # Colorize value
            colored_value = value
            if value:
                if value.lower() in ('true', 'false'):
                    colored_value = f'{ANSIColors.MAGENTA}{value}{ANSIColors.RESET}'
                elif value.lower() == 'null':
                    colored_value = f'{ANSIColors.DIM}{ANSIColors.BRIGHT_BLACK}null{ANSIColors.RESET}'
                elif value.isdigit() or (value.startswith('-') and value[1:].replace('.', '', 1).isdigit()):
                    colored_value = f'{ANSIColors.YELLOW}{value}{ANSIColors.RESET}'
                elif value.startswith('abyss://'):
                    colored_value = f'{ANSIColors.BOLD}{ANSIColors.UNDERLINE}{ANSIColors.GREEN}{value}{ANSIColors.RESET}'
                elif value.startswith('"') and value.endswith('"'):
                    colored_value = f'{ANSIColors.GREEN}{value}{ANSIColors.RESET}'
            
            colored_line = f'{indent}{colored_key}: {colored_value}'
            result_lines.append(colored_line)
        else:
            result_lines.append(line)
    
    return '\n'.join(result_lines)
