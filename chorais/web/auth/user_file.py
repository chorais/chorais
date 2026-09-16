"""
User file loading and validation.

Loads and validates users from web_users.yaml.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    import yaml
except ImportError:
    yaml = None


EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')


@dataclass(frozen=True)
class User:
    """User with email and roles."""
    
    email: str
    roles: list[str]
    
    def __post_init__(self):
        """Validate user data."""
        if not EMAIL_PATTERN.match(self.email):
            raise ValueError(f"Invalid email format: {self.email}")
        
        for role in self.roles:
            if role not in {'admin', 'operator', 'viewer'}:
                raise ValueError(f"Invalid role: {role}")


class UserFileValidator:
    """Validates user file."""
    
    VALID_ROLES = {'admin', 'operator', 'viewer'}
    
    @staticmethod
    def validate_email(email: str) -> None:
        """Validate email format."""
        if not EMAIL_PATTERN.match(email):
            raise ValueError(f"Invalid email format: {email}")
    
    @staticmethod
    def validate_roles(roles: list[str]) -> None:
        """Validate role names."""
        if not roles:
            raise ValueError("User must have at least one role")
        
        for role in roles:
            if role not in UserFileValidator.VALID_ROLES:
                raise ValueError(f"Invalid role: {role}")
    
    @classmethod
    def validate_users(cls, users: list[dict]) -> None:
        """Validate all users."""
        emails = set()
        
        for user_data in users:
            email = user_data.get('email')
            roles = user_data.get('roles', [])
            
            if not email:
                raise ValueError("User missing email field")
            
            # Check email format
            cls.validate_email(email)
            
            # Check for duplicates
            if email in emails:
                raise ValueError(f"Duplicate email: {email}")
            emails.add(email)
            
            # Validate roles
            cls.validate_roles(roles)


def load_users(user_file: Path) -> list[User]:
    """
    Load users from YAML file.
    
    Args:
        user_file: Path to web_users.yaml
        
    Returns:
        List of User objects
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If validation fails
    """
    if not yaml:
        raise ImportError("PyYAML is required for user file loading")
    
    if not user_file.exists():
        return []
    
    content = user_file.read_text(encoding='utf-8')
    data = yaml.safe_load(content) or {}
    
    users_data = data.get('users', [])
    
    # Validate all users
    UserFileValidator.validate_users(users_data)
    
    # Convert to User objects
    users = []
    for user_data in users_data:
        user = User(
            email=user_data['email'],
            roles=user_data.get('roles', []),
        )
        users.append(user)
    
    return users


def find_user_by_email(users: list[User], email: str) -> Optional[User]:
    """Find user by email."""
    for user in users:
        if user.email.lower() == email.lower():
            return user
    return None
