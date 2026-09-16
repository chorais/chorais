"""
Network utilities for Chorais web server.

Includes IP address detection and URL generation.
"""

from __future__ import annotations

import socket
from typing import Optional


def get_machine_ip() -> str:
    """
    Get the machine's actual IP address.
    
    Returns the IP that external hosts can use to reach this machine.
    Falls back to "127.0.0.1" if detection fails.
    """
    try:
        # Create a dummy socket to determine the IP
        # This works by connecting to an external host without actually sending data
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            # Use Google's DNS as the external host
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            return ip
    except Exception:
        pass
    
    # Fallback: try to resolve hostname
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        if ip and ip != "127.0.0.1":
            return ip
    except Exception:
        pass
    
    # Final fallback
    return "127.0.0.1"


def get_accessible_urls(host: str, port: int) -> list[str]:
    """
    Get list of accessible URLs for the server.
    
    Args:
        host: Bind host (0.0.0.0, 127.0.0.1, etc.)
        port: Port number
        
    Returns:
        List of user-friendly URLs
    """
    urls = []
    
    # Always add localhost
    urls.append(f"http://localhost:{port}/")
    
    # If binding to 0.0.0.0 or ::/0, also add machine IP
    if host in ("0.0.0.0", "::"):
        machine_ip = get_machine_ip()
        if machine_ip != "127.0.0.1":
            urls.append(f"http://{machine_ip}:{port}/")
    elif host not in ("127.0.0.1", "localhost"):
        # If binding to a specific IP, use that
        urls.append(f"http://{host}:{port}/")
    
    return urls


def format_startup_banner(
    host: str,
    port: int,
    mode: str = "standalone",
    reload: bool = False,
) -> str:
    """
    Format a startup banner with accessible URLs.
    
    Args:
        host: Bind host
        port: Port number
        mode: Server mode (standalone, embedded, etc.)
        reload: Whether reload is enabled
        
    Returns:
        Formatted banner string
    """
    lines = [
        f"Starting Chorais Web ({mode.capitalize()} Mode)",
        f"  Bind address: {host}:{port}",
    ]
    
    if reload:
        lines.append(f"  Reload enabled: Yes")
    
    urls = get_accessible_urls(host, port)
    if urls:
        lines.append("")
        lines.append("Accessible URLs:")
        for url in urls:
            lines.append(f"  {url}")
    
    lines.append("")
    lines.append(f"API docs: http://{'localhost' if host == '127.0.0.1' else get_machine_ip()}:{port}/docs")
    
    return "\n".join(lines)
