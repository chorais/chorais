"""
Unit tests for password file handling.
"""

import pytest
import tempfile
from pathlib import Path
from chorais.web.auth.password_file import PasswordManager, load_admin_password


class TestPasswordManager:
    """Tests for PasswordManager."""
    
    def test_generate_password(self):
        """Test password generation."""
        password = PasswordManager._generate_password()
        
        assert len(password) == 8
        assert password.isalnum()
    
    def test_generate_password_randomness(self):
        """Test passwords are random."""
        passwords = [PasswordManager._generate_password() for _ in range(10)]
        
        # All should be unique
        assert len(set(passwords)) == 10
    
    def test_hash_password(self):
        """Test password hashing."""
        password = "test_password_123"
        hashed = PasswordManager._hash_password(password)
        
        assert hashed is not None
        assert len(hashed) > 0
        assert isinstance(hashed, bytes)
    
    def test_verify_password_correct(self):
        """Test password verification with correct password."""
        password = "test_password_123"
        hashed = PasswordManager._hash_password(password)
        
        assert PasswordManager._verify_password(password, hashed)
    
    def test_verify_password_incorrect(self):
        """Test password verification with incorrect password."""
        password = "test_password_123"
        wrong_password = "wrong_password_456"
        hashed = PasswordManager._hash_password(password)
        
        assert not PasswordManager._verify_password(wrong_password, hashed)
    
    def test_load_or_create_new(self):
        """Test creating new password file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "admin.pass"
            manager = PasswordManager(password_file=password_file)
            
            hashed, is_new, plaintext = manager.load_or_create()
            
            assert is_new is True
            assert plaintext is not None
            assert len(plaintext) == 8
            assert password_file.exists()
            assert len(hashed) > 0
    
    def test_load_or_create_existing(self):
        """Test loading existing password file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "admin.pass"
            manager = PasswordManager(password_file=password_file)
            
            # Create first time
            hashed1, is_new1, plaintext1 = manager.load_or_create()
            assert is_new1 is True
            assert plaintext1 is not None
            
            # Load second time
            hashed2, is_new2, plaintext2 = manager.load_or_create()
            assert is_new2 is False
            assert plaintext2 is None  # No plaintext returned for existing
            assert hashed1 == hashed2
    
    def test_load_or_create_creates_directory(self):
        """Test that load_or_create creates parent directory."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "subdir" / "admin.pass"
            manager = PasswordManager(password_file=password_file)
            
            hashed, is_new, plaintext = manager.load_or_create()
            
            assert password_file.parent.exists()
            assert password_file.exists()
    
    def test_file_permissions(self):
        """Test password file has restricted permissions."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "admin.pass"
            manager = PasswordManager(password_file=password_file)
            
            manager.load_or_create()
            
            # Check permissions (0o600 = rw-------)
            perms = password_file.stat().st_mode & 0o777
            assert perms == 0o600


class TestLoadAdminPassword:
    """Tests for load_admin_password function."""
    
    def test_load_new_password(self):
        """Test loading new password."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "admin.pass"
            
            hashed, is_new, plaintext = load_admin_password(password_file)
            
            assert is_new is True
            assert plaintext is not None
            assert len(plaintext) == 8
            assert len(hashed) > 0
    
    def test_load_existing_password(self):
        """Test loading existing password."""
        with tempfile.TemporaryDirectory() as tmpdir:
            password_file = Path(tmpdir) / "admin.pass"
            
            hashed1, is_new1, plaintext1 = load_admin_password(password_file)
            hashed2, is_new2, plaintext2 = load_admin_password(password_file)
            
            assert is_new1 is True
            assert plaintext1 is not None
            assert is_new2 is False
            assert plaintext2 is None
            assert hashed1 == hashed2
