from __future__ import annotations

import argparse
import getpass
import json
import os
import sys
from typing import Sequence, Any
from pathlib import Path

from ..runtime.core import SutartiRuntime, RuntimeMode
from .client import SutartiClient
from .certs import ensure_local_cert, get_default_cert_paths

# Import standardized argument parsing from chorais CLI utilities
try:
    from chorais.cli.argparse_utils import (
        add_global_versioning_flags,
        parse_args_with_standard_behavior,
        get_output_format_from_args_or_env,
        should_use_color,
        create_version_context_from_args,
        colorize_json_output,
    )
except ImportError:
    # Fallback if not available
    def add_global_versioning_flags(parser):
        parser.add_argument('--envelope-version', type=int, choices=[1, 2], default=1,
                          help='NatosEnvelope version (1=backward compat, 2=namespace-aware)')
        parser.add_argument('--namespace', type=str, default=None,
                          help='Abyss namespace prefix (format: prefix/identifier)')
        parser.add_argument('--output-format', type=str, choices=['json', 'yaml', 'text'], 
                          dest='output_format',
                          help='Output format (overrides CHORAIS_OUTPUT_FORMAT)')
        parser.add_argument('--no-color', action='store_true',
                          help='Disable ANSI color output')


def _get_endpoint_config_path() -> Path:
    """Get path to endpoint config file."""
    return Path.home() / ".sutarti" / "endpoint"


def _save_active_endpoint(endpoint: str) -> None:
    """Store the active server endpoint for subsequent commands."""
    config_path = _get_endpoint_config_path()
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(endpoint)


def _load_active_endpoint() -> str | None:
    """Load the active server endpoint from config."""
    config_path = _get_endpoint_config_path()
    if config_path.exists():
        return config_path.read_text().strip()
    return None


def _get_token_config_path() -> Path:
    """Get path to the stored governed API token (AL3-WP-3 Stream A)."""
    return Path.home() / ".sutarti" / "token"


def _save_token(token: str) -> None:
    """Store the governed API token with owner-only file permissions."""
    token_path = _get_token_config_path()
    token_path.parent.mkdir(parents=True, exist_ok=True)
    token_path.write_text(token)
    token_path.chmod(0o600)


def _load_token() -> str | None:
    """Load the governed API token.

    The SUTARTI_TOKEN environment variable takes precedence over the
    stored token file, mirroring the CHORAIS_/SUTARTI_ env-override
    pattern used elsewhere in the CLI.
    """
    env_token = os.environ.get("SUTARTI_TOKEN")
    if env_token:
        return env_token.strip()
    token_path = _get_token_config_path()
    if token_path.exists():
        token = token_path.read_text().strip()
        return token or None
    return None


def _clear_token() -> None:
    """Remove the stored governed API token, if present."""
    token_path = _get_token_config_path()
    if token_path.exists():
        token_path.unlink()


def _authed_client(args: argparse.Namespace) -> SutartiClient:
    """Build a SutartiClient carrying the governed token, if one is configured."""
    insecure = getattr(args, "insecure", False)
    return SutartiClient(
        _get_server_endpoint(args),
        insecure=insecure,
        token=_load_token(),
    )


def _build_parser() -> argparse.ArgumentParser:
    """Build full Sutarti CLI parser with all commands."""
    parser = argparse.ArgumentParser(
        prog="sutarti",
        description="Sutarti Distributed Runtime CLI - unified execution and mesh management.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    # Add global versioning flags BEFORE subparsers
    add_global_versioning_flags(parser)
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Global options
    parser.add_argument(
        "--mode",
        choices=["standalone", "mesh"],
        default="standalone",
        help="Runtime mode: standalone (single node) or mesh (distributed)",
    )
    parser.add_argument(
        "--node-id",
        help="Unique node identifier (auto-generated if not provided)",
    )
    parser.add_argument(
        "--mesh-id",
        help="Mesh cluster ID (required for mesh mode)",
    )
    parser.add_argument(
        "--endpoint",
        default="http://127.0.0.1:8080",
        help="HTTP endpoint for Sutarti server (default: http://127.0.0.1:8080)",
    )
    parser.add_argument(
        "--insecure",
        action="store_true",
        help="Skip SSL certificate verification (for self-signed certs)",
    )
    parser.add_argument(
        "--output",
        choices=["text", "json", "yaml"],
        default="text",
        help="Output format",
    )
    
    # 1. sutarti start
    start_parser = subparsers.add_parser(
        "start",
        help="Start Sutarti runtime",
        description="Start the Sutarti runtime with health gates and initialization.",
    )
    start_parser.add_argument(
        "--cert",
        help="Path to SSL certificate file (.crt) for HTTPS",
    )
    start_parser.add_argument(
        "--key",
        help="Path to SSL private key file (.key) for HTTPS",
    )
    start_parser.add_argument(
        "--generate-cert",
        action="store_true",
        help="Auto-generate self-signed certificate for local testing",
    )
    
    # 2. sutarti stop
    subparsers.add_parser(
        "stop",
        help="Stop Sutarti runtime",
        description="Gracefully shut down the runtime.",
    )
    
    # 3. sutarti status
    subparsers.add_parser(
        "status",
        help="Show runtime status",
        description="Display current runtime health and state.",
    )
    
    # 4. sutarti exec
    exec_parser = subparsers.add_parser(
        "exec",
        help="Execute a Chord file",
        description="Execute a Chord file or persona-based execution.",
    )
    exec_parser.add_argument(
        "file",
        help="Path to .chord file to execute",
    )
    exec_parser.add_argument(
        "--persona",
        help=(
            "Persona to record for the execution (echoed in the result; "
            "not yet consumed by the runtime execution pathway)"
        ),
    )
    exec_parser.add_argument(
        "--scenario",
        help=(
            "Scenario/scena to record for the execution (echoed in the "
            "result; not yet consumed by the runtime execution pathway)"
        ),
    )
    exec_parser.add_argument(
        "--query",
        help="Query or input for execution (passed to the executed Chord program)",
    )
    
    # 5. sutarti registry snapshot
    reg_subparsers = subparsers.add_parser(
        "registry",
        help="Registry operations",
        description="Manage local and distributed registries.",
    ).add_subparsers(dest="registry_command")
    
    snapshot_parser = reg_subparsers.add_parser(
        "snapshot",
        help="Export registry snapshot",
    )
    snapshot_parser.add_argument(
        "--output-file",
        help="Save snapshot to file",
    )
    
    # 6. sutarti registry merge
    merge_parser = reg_subparsers.add_parser(
        "merge",
        help="Merge distributed registry from peer",
    )
    merge_parser.add_argument(
        "snapshot_file",
        help="Snapshot file to merge",
    )
    
    # 7. sutarti registry export
    export_parser = reg_subparsers.add_parser(
        "export",
        help="Export registry to distributed peers",
    )
    export_parser.add_argument(
        "--object-type",
        help="Filter by object type (personas, scenas, providers, etc.)",
    )
    
    # 8. sutarti cluster join
    cluster_subparsers = subparsers.add_parser(
        "cluster",
        help="Cluster operations",
        description="Manage mesh cluster membership.",
    ).add_subparsers(dest="cluster_command")
    
    cluster_subparsers.add_parser(
        "list",
        help="List cluster members",
    )
    
    join_parser = cluster_subparsers.add_parser(
        "join",
        help="Join mesh cluster",
    )
    join_parser.add_argument(
        "peer_node",
        help="Peer node ID",
    )
    join_parser.add_argument(
        "peer_endpoint",
        help="Peer HTTP endpoint",
    )
    
    # 9. sutarti cluster leave
    cluster_subparsers.add_parser(
        "leave",
        help="Leave mesh cluster",
    )
    
    # 10. sutarti health
    subparsers.add_parser(
        "health",
        help="Check runtime health",
        description="Detailed health check and diagnostics.",
    )
    
    # 11. sutarti observe
    observe_parser = subparsers.add_parser(
        "observe",
        help="Show observability events",
        description="Display runtime observability and event log.",
    )
    observe_parser.add_argument(
        "--tail",
        type=int,
        default=50,
        help="Number of recent events to show",
    )
    observe_parser.add_argument(
        "--filter",
        help="Filter events by type (startup, execution, mesh, etc.)",
    )
    
    # 12. sutarti login
    login_parser = subparsers.add_parser(
        "login",
        help="Authenticate and store a governed API token",
        description=(
            "Exchange operator credentials for a governed API token "
            "(AL3-WP-3 Stream A). The token is stored at ~/.sutarti/token "
            "with owner-only permissions and presented as a Bearer "
            "credential by subsequent commands."
        ),
    )
    login_parser.add_argument(
        "--username",
        default="admin",
        help="Operator username (default: admin)",
    )
    login_parser.add_argument(
        "--password",
        default=None,
        help="Operator password (prompted interactively if omitted)",
    )
    
    # 13. sutarti logout
    subparsers.add_parser(
        "logout",
        help="Revoke and remove the stored governed API token",
        description=(
            "Revoke the governed API token server-side and remove the "
            "locally stored credential."
        ),
    )
    
    return parser


# Global runtime instance (for CLI state management)
_runtime_instance: SutartiRuntime | None = None


def _create_chorais_runtime_hub() -> Any:
    """Create a Chorais RuntimeRegistryHub with all required registries."""
    try:
        from chorais.cluster.registry import ClusterRegistry
        from chorais.execution.hub import RuntimeRegistryHub
        from chorais.governor.registry import GovernorRegistry
        from chorais.ingress.registry import IngressRegistry
        from chorais.memory.registry import MemoryRegistry
        from chorais.persona.registry import PersonaRegistry
        from chorais.providers.registry import ProviderRegistry
        from chorais.safety.registry import SafetyRegistry
        
        return RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            ingress=IngressRegistry(),
            governors=GovernorRegistry(),
            personas=PersonaRegistry(),
            clusters=ClusterRegistry(),
        )
    except Exception as e:
        print(f"⚠️  Failed to create Chorais runtime hub: {e}", file=sys.stderr)
        return None


def _get_or_create_runtime(args: argparse.Namespace) -> SutartiRuntime:
    """Get or create global runtime instance with Chorais integration."""
    global _runtime_instance
    
    if _runtime_instance is None:
        mode = RuntimeMode.MESH if args.mode == "mesh" else RuntimeMode.STANDALONE
        
        # Create Chorais runtime hub for execution support
        chorais_hub = _create_chorais_runtime_hub()
        
        _runtime_instance = SutartiRuntime(
            node_id=args.node_id,
            chorais_runtime_hub=chorais_hub,
            runtime_mode=mode,
            mesh_id=getattr(args, "mesh_id", None),
            endpoint=getattr(args, "endpoint", None),
        )
    
    return _runtime_instance


def _format_output(data: dict, format_type: str) -> str:
    """Format output according to specified format."""
    if format_type == "json":
        return json.dumps(data, sort_keys=True, indent=2)
    elif format_type == "yaml":
        # Simple YAML-like output (would use proper YAML library in production)
        lines = []
        def format_yaml_dict(d, indent=0):
            for k, v in sorted(d.items()):
                prefix = "  " * indent
                if isinstance(v, dict):
                    lines.append(f"{prefix}{k}:")
                    format_yaml_dict(v, indent + 1)
                elif isinstance(v, list):
                    lines.append(f"{prefix}{k}:")
                    for item in v:
                        if isinstance(item, dict):
                            format_yaml_dict(item, indent + 1)
                        else:
                            lines.append(f"{prefix}  - {item}")
                else:
                    lines.append(f"{prefix}{k}: {v}")
        format_yaml_dict(data)
        return "\n".join(lines)
    else:  # text
        return str(data)


def _print_startup_banner(
    node_id: str,
    endpoint: str,
    mode: str,
    is_https: bool = False,
    status: str | None = None,
) -> None:
    """Print colored startup banner.

    AD2-WP3.3 (AP-1): the banner is printed after ``runtime.startup()``
    completes and displays the real startup status returned by the health
    gates — previously it printed pre-startup placeholder text before any
    real state existed.
    """
    # ANSI color codes
    CYAN = "\033[36m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BOLD = "\033[1m"
    RESET = "\033[0m"
    
    protocol = "HTTPS 🔒" if is_https else "HTTP"
    status_line = f"{status or 'starting'}"
    
    banner = f"""
{BOLD}{CYAN}╔════════════════════════════════════════════════════════════╗{RESET}
{BOLD}{CYAN}║{RESET}                                                              {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  {BOLD}{GREEN}Sutarti Distributed Runtime{RESET}                           {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  {YELLOW}🚀 Runtime Server Starting{RESET}                              {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}                                                              {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}╠════════════════════════════════════════════════════════════╣{RESET}
{BOLD}{CYAN}║{RESET}  Mode:      {GREEN}{mode.upper():<45}{BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  Node ID:   {GREEN}{node_id:<45}{BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  Endpoint:  {GREEN}{endpoint:<45}{BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  Protocol:  {GREEN}{protocol:<45}{BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}                                                              {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  Status:    {GREEN}{status_line:<45}{BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}  {YELLOW}➜  Press Ctrl+C to shutdown{RESET}                         {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}║{RESET}                                                              {BOLD}{CYAN}║{RESET}
{BOLD}{CYAN}╚════════════════════════════════════════════════════════════╝{RESET}
"""
    print(banner)


def _get_server_endpoint(args: argparse.Namespace) -> str:
    """Get HTTP endpoint for Sutarti server.
    
    Checks in order:
    1. Explicit --endpoint argument (if not default)
    2. Stored active endpoint from last `sutarti start` command
    3. Default http://127.0.0.1:8080 (or https:// if --insecure flag set)
    
    Note: --insecure flag implies HTTPS connection (with cert verification skipped)
    """
    # Check if user explicitly provided endpoint (not using default)
    using_explicit_endpoint = args.endpoint and args.endpoint != "http://127.0.0.1:8080"
    
    endpoint = args.endpoint or "http://127.0.0.1:8080"
    
    # If using default endpoint, check for stored active endpoint
    if not using_explicit_endpoint and endpoint == "http://127.0.0.1:8080":
        stored = _load_active_endpoint()
        if stored:
            endpoint = stored
    
    # If --insecure flag is set and endpoint is still http (not explicitly set to something else),
    # assume HTTPS (user wants to skip cert verification for self-signed cert)
    if getattr(args, "insecure", False) and endpoint.startswith("http://"):
        # Only convert if this is the default endpoint or stored default
        if not using_explicit_endpoint or endpoint == "http://127.0.0.1:8080":
            endpoint = endpoint.replace("http://", "https://")
    
    # Ensure it has http:// or https:// prefix
    if not endpoint.startswith("http://") and not endpoint.startswith("https://"):
        endpoint = f"http://{endpoint}"
    
    return endpoint


def _parse_endpoint_host_port(endpoint: str) -> tuple[str, int]:
    """Parse endpoint URL into (host, port)."""
    # Remove http:// or https:// prefix
    if endpoint.startswith("http://"):
        endpoint = endpoint[7:]
    elif endpoint.startswith("https://"):
        endpoint = endpoint[8:]
    
    # Split by colon
    parts = endpoint.split(":")
    if len(parts) == 2:
        return parts[0], int(parts[1])
    else:
        # Default port
        return endpoint, 8080


def _cmd_start(args: argparse.Namespace) -> int:
    """Handle 'sutarti start' command - runs persistent HTTP(S) server.
    
    Note: Server startup uses explicit --endpoint or default, NOT stored endpoint
    (stored endpoint is only for clients to discover which server they should connect to)
    """
    mode = args.mode.upper() if args.mode else "STANDALONE"
    node_id = args.node_id or "sutarti-local"
    
    # Get endpoint from global option (or default)
    # IMPORTANT: Don't use _get_server_endpoint() here as it loads the stored endpoint
    # which is meant for client discovery, not server startup
    endpoint_str = args.endpoint or "http://127.0.0.1:8080"
    
    # Ensure it has http:// or https:// prefix
    if not endpoint_str.startswith("http://") and not endpoint_str.startswith("https://"):
        endpoint_str = f"http://{endpoint_str}"
    
    host, port = _parse_endpoint_host_port(endpoint_str)
    host_port = f"{host}:{port}"
    
    # Handle HTTPS certificate setup
    cert_file = getattr(args, "cert", None)
    key_file = getattr(args, "key", None)
    generate_cert = getattr(args, "generate_cert", False)
    
    is_https = endpoint_str.startswith("https://") or cert_file or key_file or generate_cert
    
    # Build final endpoint with correct scheme
    if is_https and not endpoint_str.startswith("https://"):
        final_endpoint = endpoint_str.replace("http://", "https://")
    else:
        final_endpoint = endpoint_str
    
    if is_https:
        # Handle certificate generation/loading
        if generate_cert:
            # Auto-generate self-signed cert
            from .certs import ensure_local_cert
            cert_result = ensure_local_cert(cert_file, key_file, hostname=host)
            if cert_result is None:
                print("❌ Failed to generate certificate", file=sys.stderr)
                return 1
            cert_file, key_file = cert_result
        elif cert_file and key_file:
            # Verify provided certificate paths exist
            cert_path = Path(cert_file)
            key_path = Path(key_file)
            if not cert_path.exists() or not key_path.exists():
                print(f"❌ Certificate or key file not found", file=sys.stderr)
                print(f"   Cert: {cert_path} (exists: {cert_path.exists()})", file=sys.stderr)
                print(f"   Key:  {key_path} (exists: {key_path.exists()})", file=sys.stderr)
                return 1
        else:
            print("❌ HTTPS endpoint requires --cert, --key, or --generate-cert", file=sys.stderr)
            return 1
    
    # Save active endpoint for subsequent commands to find server
    _save_active_endpoint(final_endpoint)
    
    try:
        # Create runtime with Chorais integration
        runtime_mode = RuntimeMode.MESH if args.mode == "mesh" else RuntimeMode.STANDALONE
        
        # Create Chorais runtime hub for execution support
        chorais_hub = _create_chorais_runtime_hub()
        
        runtime = SutartiRuntime(
            node_id=node_id,
            chorais_runtime_hub=chorais_hub,
            runtime_mode=runtime_mode,
            mesh_id=getattr(args, "mesh_id", None),
            endpoint=host_port,
        )
        
        # Startup
        startup_result = runtime.startup()
        
        # AD2-WP3.3 (AP-1): banner printed after real startup so displayed
        # state is actual runtime state, not pre-startup placeholder text.
        _print_startup_banner(
            node_id,
            final_endpoint,
            mode,
            is_https=is_https,
            status=startup_result.get("status", "unknown"),
        )
        
        # Import and run FastAPI server
        from ..web.api import create_sutarti_api
        import uvicorn
        
        app = create_sutarti_api(runtime)
        
        # Prepare Uvicorn config kwargs
        uvicorn_kwargs = {
            "host": host,
            "port": port,
            "log_level": "info",
        }
        
        # Add SSL configuration for HTTPS
        if is_https:
            uvicorn_kwargs["ssl_certfile"] = str(cert_file)
            uvicorn_kwargs["ssl_keyfile"] = str(key_file)
        
        # AL5-WP2 (R-02): run an explicit uvicorn.Server so the governed
        # /api/shutdown surface can terminate the process. The server handle
        # is exposed on app.state; the shutdown handler sets should_exit and
        # uvicorn completes the in-flight response, then exits gracefully.
        # TestClient-constructed apps (no server handle) are unaffected.
        config = uvicorn.Config(app, **uvicorn_kwargs)
        server = uvicorn.Server(config)
        app.state.uvicorn_server = server
        
        # Run server (blocking until shutdown or interrupt)
        server.run()
        return 0
        
    except Exception as e:
        print(f"\n❌ Error starting runtime: {e}", file=sys.stderr)
        return 1


def _cmd_login(args: argparse.Namespace) -> int:
    """Handle 'sutarti login' - exchange credentials for a governed API token."""
    password = args.password
    if password is None:
        password = getpass.getpass(f"Password for {args.username}: ")
    
    client = SutartiClient(_get_server_endpoint(args), insecure=getattr(args, "insecure", False))
    try:
        result = client.issue_token(args.username, password)
    finally:
        client.close()
    
    if "token" not in result:
        detail = result.get("detail") or result.get("error") or "authentication failed"
        print(f"❌ Login failed: {detail}", file=sys.stderr)
        return 1
    
    _save_token(result["token"])
    user = result.get("user") or {}
    print(f"✅ Authenticated as {user.get('username') or args.username}")
    print(f"   Token stored: {_get_token_config_path()}")
    return 0


def _cmd_logout(args: argparse.Namespace) -> int:
    """Handle 'sutarti logout' - revoke the governed API token."""
    token = _load_token()
    if token is None:
        print("ℹ️  No stored token — nothing to revoke.")
        return 0
    
    client = SutartiClient(_get_server_endpoint(args), insecure=getattr(args, "insecure", False), token=token)
    try:
        result = client.revoke_token()
    finally:
        client.close()
    
    # Clear the local credential regardless of server outcome: the local
    # copy must never outlive a logout attempt.
    _clear_token()
    
    if "error" in result:
        print(f"⚠️  Server revocation reported: {result.get('detail') or result['error']}")
        print("   Local token removed regardless.")
    else:
        print("✅ Token revoked and local credential removed.")
    return 0


def _cmd_stop(args: argparse.Namespace) -> int:
    """Handle 'sutarti stop' command - stops running server."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running", file=sys.stderr)
        client.close()
        return 1
    
    try:
        # AL5-WP2 (R-01/R-02): the stop journey calls the authoritative
        # /api/shutdown surface directly — the previous cluster-proxy route
        # 404'd for peer "local" in standalone mode. A structured error
        # payload fails the command (exit 1) instead of exiting 0 (R-05
        # truthfulness convention).
        result = client.shutdown()
        output = _format_output(result, args.output)
        print(output)
        client.close()
        if isinstance(result, dict) and "error" in result:
            return 1
        return 0
    except Exception as e:
        print(f"❌ Error stopping runtime: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_status(args: argparse.Namespace) -> int:
    """Handle 'sutarti status' command - queries running server."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running", file=sys.stderr)
        client.close()
        return 1
    
    try:
        result = client.get_status()
        output = _format_output(result, args.output)
        print(output)
        client.close()
        return 0
    except Exception as e:
        print(f"❌ Error getting status: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_exec(args: argparse.Namespace) -> int:
    """Handle 'sutarti exec' command - executes on running server."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running. Start with: sutarti start", file=sys.stderr)
        client.close()
        return 1
    
    try:
        result = client.execute(
            file=args.file,
            persona=getattr(args, "persona", None),
            scenario=getattr(args, "scenario", None),
            query=getattr(args, "query", None),
        )
        output = _format_output(result, args.output)
        print(output)
        client.close()
        return 0
    except Exception as e:
        print(f"❌ Error executing: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_registry(args: argparse.Namespace) -> int:
    """Handle 'sutarti registry' subcommands."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running. Start with: sutarti start", file=sys.stderr)
        client.close()
        return 1
    
    try:
        if args.registry_command == "snapshot":
            result = client.registry_snapshot(getattr(args, "output_file", None))
        elif args.registry_command == "merge":
            result = client.registry_merge(args.snapshot_file)
        elif args.registry_command == "export":
            result = client.registry_export(getattr(args, "object_type", None))
        else:
            print("❌ Unknown registry command", file=sys.stderr)
            client.close()
            return 1
        
        output = _format_output(result, args.output)
        print(output)
        client.close()
        # AL5-WP2 (R-05): structured error payloads (e.g. the truthful 501
        # signals from /api/registry/export and /api/registry/merge under
        # AD-DEMO-AL2-COMPOSITE-01 Q4) fail the command with exit 1 instead
        # of exiting 0 after printing the error.
        if isinstance(result, dict) and "error" in result:
            return 1
        return 0
    except Exception as e:
        print(f"❌ Error with registry command: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_cluster(args: argparse.Namespace) -> int:
    """Handle 'sutarti cluster' subcommands."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running. Start with: sutarti start", file=sys.stderr)
        client.close()
        return 1
    
    try:
        if getattr(args, "cluster_command", None) is None:
            print("❌ Please specify a cluster command: list, join, or leave", file=sys.stderr)
            client.close()
            return 1
        
        if args.cluster_command == "list":
            result = client.cluster_list()
        elif args.cluster_command == "join":
            result = client.cluster_join(args.peer_node, args.peer_endpoint)
        elif args.cluster_command == "leave":
            result = client.cluster_leave()
        else:
            print("❌ Unknown cluster command", file=sys.stderr)
            client.close()
            return 1
        
        output = _format_output(result, args.output)
        print(output)
        client.close()
        return 0
    except Exception as e:
        print(f"❌ Error with cluster command: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_health(args: argparse.Namespace) -> int:
    """Handle 'sutarti health' command."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running", file=sys.stderr)
        client.close()
        return 1
    
    try:
        result = client.health_check()
        output = _format_output(result, args.output)
        print(output)
        client.close()
        return 0
    except Exception as e:
        print(f"❌ Error checking health: {e}", file=sys.stderr)
        client.close()
        return 1


def _cmd_observe(args: argparse.Namespace) -> int:
    """Handle 'sutarti observe' command."""
    client = _authed_client(args)
    
    if not client.is_server_running():
        print("❌ Runtime not running", file=sys.stderr)
        client.close()
        return 1
    
    try:
        result = client.observe(
            tail=args.tail,
            filter_type=getattr(args, "filter", None),
        )
        output = _format_output(result, args.output)
        print(output)
        client.close()
        return 0
    except Exception as e:

        print(f"❌ Error observing events: {e}", file=sys.stderr)
        client.close()
        return 1


def main(argv: Sequence[str] | None = None) -> int:
    """Main CLI entry point."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # Dispatch to command handlers
    if args.command == "start":
        return _cmd_start(args)
    elif args.command == "stop":
        return _cmd_stop(args)
    elif args.command == "status":
        return _cmd_status(args)
    elif args.command == "exec":
        return _cmd_exec(args)
    elif args.command == "registry":
        return _cmd_registry(args)
    elif args.command == "cluster":
        return _cmd_cluster(args)
    elif args.command == "health":
        return _cmd_health(args)
    elif args.command == "observe":
        return _cmd_observe(args)
    elif args.command == "login":
        return _cmd_login(args)
    elif args.command == "logout":
        return _cmd_logout(args)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    raise SystemExit(main())

