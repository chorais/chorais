"""Abyss CLI Commands — Phase 8B.10.

Implements:
- chorais abyss store <file>
- chorais abyss get <ref>
- chorais abyss list <namespace>
"""

import argparse
import sys
from typing import Dict, Any, Optional
from pathlib import Path

from chorais.natos.abyss_backend_file import get_abyss_file_store
from chorais.natos.natos_envelope_v2 import (
    get_natos_envelope_v2, NatosEnvelopeType
)
from chorais.cli.envelope_formatter import format_envelope


# ============================================================================
# ABYSS COMMAND HANDLERS
# ============================================================================

def handle_abyss_store(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais abyss store <file>
    
    Stores a file in Abyss and returns versioned reference.
    """
    file_path = Path(args.file)
    
    if not file_path.exists():
        return {
            "status": "error",
            "message": f"File not found: {file_path}",
        }
    
    try:
        # Read file
        with open(file_path, "rb") as f:
            data = f.read()
        
        # Store in Abyss
        store = get_abyss_file_store()
        
        namespace = args.namespace or "default"
        version = getattr(args, 'version', 1)
        
        uri = store.store_versioned(
            namespace=namespace,
            folder_path=["cli", "store"],
            object_type="file",
            object_name=file_path.stem,
            version=version,
            data=data,
            kind=1,  # JSON
        )
        
        return {
            "status": "success",
            "file": str(file_path),
            "namespace": namespace,
            "version": version,
            "abyss_ref": uri,
            "size_bytes": len(data),
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_abyss_get(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais abyss get <ref>
    
    Retrieves object from Abyss by reference.
    """
    ref = args.ref
    
    try:
        store = get_abyss_file_store()
        
        # Parse reference
        # Format: abyss://namespace/path/type/name@vN
        if not ref.startswith("abyss://"):
            return {
                "status": "error",
                "message": "Invalid Abyss reference format (must start with abyss://)",
            }
        
        # Extract components
        path_part = ref[8:]  # Remove "abyss://"
        parts = path_part.split("/")
        
        if len(parts) < 4:
            return {
                "status": "error",
                "message": "Invalid Abyss reference format",
            }
        
        namespace = parts[0]
        folder_parts = []
        
        # Find where type/name starts (look for @vN at end)
        version = 1
        name_part = parts[-1]
        object_type = parts[-2]
        
        if "@v" in name_part:
            name, version_str = name_part.split("@v")
            version = int(version_str)
            object_type = parts[-2]
            folder_parts = parts[1:-2]
        else:
            name = name_part
            folder_parts = parts[1:-2]
        
        # Retrieve
        data, metadata = store.retrieve_versioned(
            namespace=namespace,
            folder_path=folder_parts,
            object_type=object_type,
            object_name=name,
            version=version,
        )
        
        return {
            "status": "success",
            "ref": ref,
            "namespace": namespace,
            "type": object_type,
            "name": name,
            "version": version,
            "size_bytes": len(data),
            "data_preview": data[:100].decode('utf-8', errors='ignore'),
            "metadata": {
                "kind": metadata.kind,
                "version": metadata.version,
            },
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_abyss_list(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais abyss list <namespace>
    
    Lists all objects in namespace.
    """
    namespace = args.namespace or "default"
    
    try:
        store = get_abyss_file_store()
        
        # List objects
        objects = store.list(namespace=namespace)
        
        return {
            "status": "success",
            "namespace": namespace,
            "count": len(objects),
            "objects": [
                {
                    "ref": obj.to_uri() if hasattr(obj, 'to_uri') else str(obj),
                    "kind": str(obj.kind) if hasattr(obj, 'kind') else "unknown",
                }
                for obj in objects
            ],
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


# ============================================================================
# SUBCOMMAND SETUP
# ============================================================================

def setup_abyss_commands(parent_parser: argparse.ArgumentParser) -> None:
    """Setup all abyss subcommands.
    
    Args:
        parent_parser: Parent ArgumentParser (chorais or chord)
    """
    # Create abyss subparser
    abyss_parser = parent_parser.add_parser(
        "abyss",
        help="Abyss object store operations",
    )
    
    abyss_subparsers = abyss_parser.add_subparsers(dest="abyss_command")
    
    # abyss store <file>
    store_parser = abyss_subparsers.add_parser(
        "store",
        help="Store file in Abyss",
    )
    store_parser.add_argument("file", help="File to store")
    store_parser.add_argument(
        "--namespace",
        default="default",
        help="Abyss namespace (default: 'default')",
    )
    store_parser.add_argument(
        "--version",
        type=int,
        default=1,
        help="Object version (default: 1)",
    )
    store_parser.set_defaults(handler=handle_abyss_store)
    
    # abyss get <ref>
    get_parser = abyss_subparsers.add_parser(
        "get",
        help="Retrieve object from Abyss",
    )
    get_parser.add_argument("ref", help="Abyss reference URI")
    get_parser.set_defaults(handler=handle_abyss_get)
    
    # abyss list [namespace]
    list_parser = abyss_subparsers.add_parser(
        "list",
        help="List objects in namespace",
    )
    list_parser.add_argument(
        "--namespace",
        default="default",
        help="Namespace to list (default: 'default')",
    )
    list_parser.set_defaults(handler=handle_abyss_list)


# ============================================================================
# COMMAND EXECUTION
# ============================================================================

def execute_abyss_command(
    args: argparse.Namespace,
    cli_name: str,
    envelope_version: int = 2,
    output_format: str = "json",
    use_color: bool = True,
) -> None:
    """Execute abyss command and output envelope.
    
    Args:
        args: Parsed arguments
        cli_name: CLI name (chorais, chord)
        envelope_version: Envelope version (1 or 2)
        output_format: Output format (json, yaml, text)
        use_color: Whether to use ANSI colors
    """
    if not hasattr(args, 'handler'):
        print("Error: No abyss command specified", file=sys.stderr)
        sys.exit(1)
    
    # Execute handler
    result = args.handler(args)
    
    # Create envelope
    envelope = get_natos_envelope_v2(
        execution_id=args.execution_id,
        namespace=args.namespace or "default",
        envelope_type=NatosEnvelopeType.ABYSS_STORE if getattr(args, 'abyss_command') == 'store' else NatosEnvelopeType.ABYSS_GET,
    )
    
    envelope.runtime_result = result
    envelope.source_file = __file__
    
    # Set governance
    if result.get("status") == "success":
        envelope.set_governance("pass", "none", "ok")
    else:
        envelope.set_governance("fail", "none", "ok")
    
    # Format and output
    output = format_envelope(
        envelope.to_dict(),
        output_format=output_format,
        use_color=use_color,
    )
    
    print(output)
