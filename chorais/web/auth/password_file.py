"""
Admin password file handling.

Generates, loads, and manages admin password with bcrypt hashing.
"""

from __future__ import annotations

import secrets
import string
from dataclasses import dataclass
from pathlib import Path

import bcrypt


@dataclass(frozen=True)
class PasswordManager:
    """Manages admin password file."""
    
    password_file: Path
    
    @staticmethod
    def _generate_password(length: int = 8) -> str:
        """Generate random password."""
        alphabet = string.ascii_letters + string.digits
        return ''.join(secrets.choice(alphabet) for _ in range(length))
    
    @staticmethod
    def _hash_password(password: str) -> bytes:
        """Hash password with bcrypt."""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    @staticmethod
    def _verify_password(password: str, hashed: bytes) -> bool:
        """Verify password against hash."""
        return bcrypt.checkpw(password.encode('utf-8'), hashed)
    
    def load_or_create(self) -> tuple[str, bool, str | None]:
        """
        Load admin password from file or create if missing.
        
        Returns:
            Tuple of (password_hash, is_new, plaintext_password_if_new)
            - password_hash: bcrypt hash for storage
            - is_new: True if password was just generated
            - plaintext_password_if_new: plaintext password (only if is_new=True)
        """
        # Ensure directory exists
        self.password_file.parent.mkdir(parents=True, exist_ok=True)
        
        if self.password_file.exists():
            # Load existing hashed password
            hashed = self.password_file.read_bytes()
            return hashed.decode('utf-8'), False, None
        
        # Generate new password
        password = self._generate_password()
        hashed = self._hash_password(password)
        
        # Write hashed password to file
        self.password_file.write_bytes(hashed)
        
        # Restrict file permissions
        self.password_file.chmod(0o600)
        
        return hashed.decode('utf-8'), True, password
    
    def verify(self, password: str, hashed: str) -> bool:
        """Verify password against stored hash."""
        try:
            return self._verify_password(password, hashed.encode('utf-8'))
        except (ValueError, TypeError):
            return False


def load_admin_password(password_file: Path) -> tuple[str, bool, str | None]:
    """
    Load or create admin password.
    
    Args:
        password_file: Path to password file
        
    Returns:
        Tuple of (hashed_password, is_new, plaintext_if_new)
    """
    manager = PasswordManager(password_file=password_file)
    hashed, is_new, plaintext = manager.load_or_create()
    
    return hashed, is_new, plaintext
