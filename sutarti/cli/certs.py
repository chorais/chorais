"""
HTTPS certificate utilities for Sutarti.

Provides self-signed certificate generation for local testing
and certificate management utilities.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from datetime import datetime, timedelta


def generate_self_signed_cert(
    cert_path: Path,
    key_path: Path,
    hostname: str = "localhost",
    days: int = 365,
) -> bool:
    """
    Generate a self-signed certificate for local testing.
    
    Args:
        cert_path: Path to save certificate (.crt)
        key_path: Path to save private key (.key)
        hostname: Hostname for certificate (localhost, 127.0.0.1, etc.)
        days: Validity period in days
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Create parent directories if needed
        cert_path.parent.mkdir(parents=True, exist_ok=True)
        key_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Use openssl to generate self-signed cert
        cmd = [
            "openssl",
            "req",
            "-x509",
            "-newkey",
            "rsa:2048",
            "-keyout",
            str(key_path),
            "-out",
            str(cert_path),
            "-days",
            str(days),
            "-nodes",
            "-subj",
            f"/CN={hostname}",
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        
        if result.returncode != 0:
            print(f"❌ Failed to generate certificate: {result.stderr}", file=sys.stderr)
            return False
        
        print(f"✅ Generated self-signed certificate:")
        print(f"   Certificate: {cert_path}")
        print(f"   Private key: {key_path}")
        print(f"   Hostname: {hostname}")
        print(f"   Valid for: {days} days")
        
        return True
        
    except FileNotFoundError:
        print("❌ OpenSSL not found. Install it with:", file=sys.stderr)
        print("   Ubuntu/Debian: sudo apt install openssl", file=sys.stderr)
        print("   macOS: brew install openssl", file=sys.stderr)
        print("   Windows: choco install openssl", file=sys.stderr)
        return False
    except subprocess.TimeoutExpired:
        print("❌ Certificate generation timed out", file=sys.stderr)
        return False
    except Exception as e:
        print(f"❌ Error generating certificate: {e}", file=sys.stderr)
        return False


def cert_exists(cert_path: Path, key_path: Path) -> bool:
    """Check if certificate and key files exist."""
    return cert_path.exists() and key_path.exists()


def get_cert_expiration(cert_path: Path) -> datetime | None:
    """Get certificate expiration date."""
    try:
        cmd = [
            "openssl",
            "x509",
            "-in",
            str(cert_path),
            "-noout",
            "-enddate",
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0:
            # Parse "notAfter=MMM DD HH:MM:SS YYYY GMT" format
            line = result.stdout.strip()
            if "notAfter=" in line:
                date_str = line.split("notAfter=")[1]
                # Parse the date string
                expiration = datetime.strptime(date_str, "%b %d %H:%M:%S %Y %Z")
                return expiration
    except Exception:
        pass
    
    return None


def cert_is_expired(cert_path: Path) -> bool:
    """Check if certificate is expired."""
    expiration = get_cert_expiration(cert_path)
    if expiration:
        return datetime.utcnow() > expiration
    return False


def get_default_cert_paths(base_dir: Path = None) -> tuple[Path, Path]:
    """Get default certificate paths for local testing."""
    if base_dir is None:
        # Use ~/.sutarti/certs by default
        base_dir = Path.home() / ".sutarti" / "certs"
    
    return (
        base_dir / "sutarti-local.crt",
        base_dir / "sutarti-local.key",
    )


def ensure_local_cert(
    cert_path: Path | None = None,
    key_path: Path | None = None,
    hostname: str = "localhost",
) -> tuple[Path, Path] | None:
    """
    Ensure a local self-signed certificate exists.
    
    Generates one if it doesn't exist. Returns (cert_path, key_path) or None on error.
    """
    if cert_path is None or key_path is None:
        cert_path, key_path = get_default_cert_paths()
    
    cert_path = Path(cert_path)
    key_path = Path(key_path)
    
    # Check if cert already exists
    if cert_exists(cert_path, key_path):
        if not cert_is_expired(cert_path):
            return cert_path, key_path
        else:
            print(f"⚠️  Certificate expired, regenerating...")
    
    # Generate new certificate
    if generate_self_signed_cert(cert_path, key_path, hostname):
        return cert_path, key_path
    
    return None
