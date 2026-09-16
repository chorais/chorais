"""
Unit tests for user file handling.
"""

import pytest
import tempfile
from pathlib import Path
import yaml

from chorais.web.auth.user_file import (
    User,
    UserFileValidator,
    find_user_by_email,
    load_users,
)


class TestUser:
    """Tests for User dataclass."""
    
    def test_create_user(self):
        """Test creating user."""
        user = User(email="alice@example.com", roles=["viewer"])
        
        assert user.email == "alice@example.com"
        assert user.roles == ["viewer"]
    
    def test_user_invalid_email(self):
        """Test user with invalid email."""
        with pytest.raises(ValueError, match="Invalid email format"):
            User(email="not_an_email", roles=["viewer"])
    
    def test_user_invalid_role(self):
        """Test user with invalid role."""
        with pytest.raises(ValueError, match="Invalid role"):
            User(email="alice@example.com", roles=["invalid_role"])
    
    def test_user_multiple_roles(self):
        """Test user with multiple roles."""
        user = User(
            email="bob@example.com",
            roles=["operator", "viewer"],
        )
        
        assert len(user.roles) == 2
        assert "operator" in user.roles
        assert "viewer" in user.roles
    
    def test_user_frozen(self):
        """Test user is frozen (immutable)."""
        user = User(email="alice@example.com", roles=["viewer"])
        
        with pytest.raises(Exception):
            user.email = "bob@example.com"


class TestUserFileValidator:
    """Tests for UserFileValidator."""
    
    def test_validate_email_valid(self):
        """Test email validation with valid email."""
        # Should not raise
        UserFileValidator.validate_email("alice@example.com")
    
    def test_validate_email_invalid(self):
        """Test email validation with invalid email."""
        with pytest.raises(ValueError, match="Invalid email format"):
            UserFileValidator.validate_email("not_an_email")
    
    def test_validate_roles_valid(self):
        """Test role validation with valid roles."""
        # Should not raise
        UserFileValidator.validate_roles(["viewer"])
        UserFileValidator.validate_roles(["admin", "operator"])
    
    def test_validate_roles_empty(self):
        """Test role validation with empty roles."""
        with pytest.raises(ValueError, match="must have at least one role"):
            UserFileValidator.validate_roles([])
    
    def test_validate_roles_invalid(self):
        """Test role validation with invalid role."""
        with pytest.raises(ValueError, match="Invalid role"):
            UserFileValidator.validate_roles(["invalid_role"])
    
    def test_validate_users_valid(self):
        """Test validating valid users."""
        users = [
            {"email": "alice@example.com", "roles": ["viewer"]},
            {"email": "bob@example.com", "roles": ["operator"]},
        ]
        
        # Should not raise
        UserFileValidator.validate_users(users)
    
    def test_validate_users_missing_email(self):
        """Test validating users with missing email."""
        users = [
            {"roles": ["viewer"]},
        ]
        
        with pytest.raises(ValueError, match="missing email"):
            UserFileValidator.validate_users(users)
    
    def test_validate_users_duplicate_email(self):
        """Test validating users with duplicate email."""
        users = [
            {"email": "alice@example.com", "roles": ["viewer"]},
            {"email": "alice@example.com", "roles": ["operator"]},
        ]
        
        with pytest.raises(ValueError, match="Duplicate email"):
            UserFileValidator.validate_users(users)


class TestLoadUsers:
    """Tests for load_users function."""
    
    def test_load_users_nonexistent_file(self):
        """Test loading nonexistent file."""
        users = load_users(Path("/nonexistent/file.yaml"))
        
        assert users == []
    
    def test_load_users_empty_file(self):
        """Test loading empty YAML file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            user_file = Path(tmpdir) / "users.yaml"
            user_file.write_text("")
            
            users = load_users(user_file)
            
            assert users == []
    
    def test_load_users_no_users_key(self):
        """Test loading YAML file without users key."""
        with tempfile.TemporaryDirectory() as tmpdir:
            user_file = Path(tmpdir) / "users.yaml"
            user_file.write_text("other_key: value")
            
            users = load_users(user_file)
            
            assert users == []
    
    def test_load_users_valid(self):
        """Test loading valid users."""
        with tempfile.TemporaryDirectory() as tmpdir:
            user_file = Path(tmpdir) / "users.yaml"
            
            content = {
                "users": [
                    {"email": "alice@example.com", "roles": ["viewer"]},
                    {"email": "bob@example.com", "roles": ["operator", "viewer"]},
                ]
            }
            
            user_file.write_text(yaml.dump(content))
            
            users = load_users(user_file)
            
            assert len(users) == 2
            assert users[0].email == "alice@example.com"
            assert users[0].roles == ["viewer"]
            assert users[1].email == "bob@example.com"
            assert "operator" in users[1].roles
    
    def test_load_users_invalid_email(self):
        """Test loading users with invalid email."""
        with tempfile.TemporaryDirectory() as tmpdir:
            user_file = Path(tmpdir) / "users.yaml"
            
            content = {
                "users": [
                    {"email": "not_an_email", "roles": ["viewer"]},
                ]
            }
            
            user_file.write_text(yaml.dump(content))
            
            with pytest.raises(ValueError):
                load_users(user_file)
    
    def test_load_users_invalid_role(self):
        """Test loading users with invalid role."""
        with tempfile.TemporaryDirectory() as tmpdir:
            user_file = Path(tmpdir) / "users.yaml"
            
            content = {
                "users": [
                    {"email": "alice@example.com", "roles": ["invalid"]},
                ]
            }
            
            user_file.write_text(yaml.dump(content))
            
            with pytest.raises(ValueError):
                load_users(user_file)


class TestFindUserByEmail:
    """Tests for find_user_by_email function."""
    
    def test_find_user_exists(self):
        """Test finding existing user."""
        users = [
            User(email="alice@example.com", roles=["viewer"]),
            User(email="bob@example.com", roles=["operator"]),
        ]
        
        user = find_user_by_email(users, "alice@example.com")
        
        assert user is not None
        assert user.email == "alice@example.com"
    
    def test_find_user_not_exists(self):
        """Test finding nonexistent user."""
        users = [
            User(email="alice@example.com", roles=["viewer"]),
        ]
        
        user = find_user_by_email(users, "nonexistent@example.com")
        
        assert user is None
    
    def test_find_user_case_insensitive(self):
        """Test finding user is case-insensitive."""
        users = [
            User(email="alice@example.com", roles=["viewer"]),
        ]
        
        user = find_user_by_email(users, "ALICE@EXAMPLE.COM")
        
        assert user is not None
        assert user.email == "alice@example.com"
