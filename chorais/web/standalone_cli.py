#!/usr/bin/env python
"""
Standalone web server for Chorais (Deprecated).

Entry point for `chorais-web` console command (deprecated in favor of `chorais web`).

This command is maintained for backward compatibility and forwards to the
unified `chorais web` implementation with a deprecation notice.
"""

import sys
from pathlib import Path
import argparse

from chorais.web import run_unified_web


def main():
    """Main entry point for chorais-web command (deprecated)."""
    parser = argparse.ArgumentParser(
        prog="chorais-web",
        description="Start web server for Chorais (deprecated — use 'chorais web' instead).",
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="Path to chorais.yaml config file",
    )
    parser.add_argument(
        "--host",
        default=None,
        help="Host to bind to (default: 0.0.0.0)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port to listen on (default: 8080)",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload for development",
    )
    
    # Print deprecation warning
    print("", file=sys.stderr)
    print("⚠️  DEPRECATION NOTICE", file=sys.stderr)
    print("The 'chorais-web' command is deprecated and will be removed in a future release.", file=sys.stderr)
    print("Please use 'chorais web' instead, which provides identical functionality.", file=sys.stderr)
    print("", file=sys.stderr)
    
    args = parser.parse_args()
    
    try:
        run_unified_web(
            config_path=args.config,
            host=args.host,
            port=args.port,
            reload=args.reload,
        )
        return 0
    except KeyboardInterrupt:
        print("\nShutdown requested.")
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
