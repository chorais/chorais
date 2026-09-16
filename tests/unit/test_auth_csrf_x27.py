"""
Unit tests for CSRF protection.
"""

import pytest
from chorais.web.auth.csrf import CSRFToken, CSRFProtection


class TestCSRFToken:
    """Tests for CSRFToken."""
    
    def test_generate_token(self):
        """Test CSRF token generation."""
        token = CSRFToken.generate()
        
        assert token is not None
        assert len(token) > 0
    
    def test_generate_unique_tokens(self):
        """Test CSRF tokens are unique."""
        tokens = [CSRFToken.generate() for _ in range(10)]
        
        assert len(set(tokens)) == 10
    
    def test_validate_matching_tokens(self):
        """Test validating matching tokens."""
        token = CSRFToken.generate()
        
        assert CSRFToken.validate(token, token)
    
    def test_validate_different_tokens(self):
        """Test validating different tokens."""
        token1 = CSRFToken.generate()
        token2 = CSRFToken.generate()
        
        assert not CSRFToken.validate(token1, token2)
    
    def test_validate_empty_cookie(self):
        """Test validating with empty cookie token."""
        token = CSRFToken.generate()
        
        assert not CSRFToken.validate("", token)
    
    def test_validate_empty_header(self):
        """Test validating with empty header token."""
        token = CSRFToken.generate()
        
        assert not CSRFToken.validate(token, "")
    
    def test_validate_none_tokens(self):
        """Test validating with None tokens."""
        assert not CSRFToken.validate(None, "token")
        assert not CSRFToken.validate("token", None)


class TestCSRFProtection:
    """Tests for CSRFProtection."""
    
    def test_protected_method_post(self):
        """Test POST is protected method."""
        assert CSRFProtection.is_protected_method("POST")
    
    def test_protected_method_put(self):
        """Test PUT is protected method."""
        assert CSRFProtection.is_protected_method("PUT")
    
    def test_protected_method_patch(self):
        """Test PATCH is protected method."""
        assert CSRFProtection.is_protected_method("PATCH")
    
    def test_protected_method_delete(self):
        """Test DELETE is protected method."""
        assert CSRFProtection.is_protected_method("DELETE")
    
    def test_unprotected_method_get(self):
        """Test GET is not protected method."""
        assert not CSRFProtection.is_protected_method("GET")
    
    def test_validate_get_request(self):
        """Test GET request doesn't need CSRF."""
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "GET",
            None,
            None,
        )
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_post_missing_header_token(self):
        """Test POST without header token."""
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST",
            None,
            "session_token",
        )
        
        assert is_valid is False
        assert "header" in error_msg.lower()
    
    def test_validate_post_missing_session_token(self):
        """Test POST without session token."""
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST",
            "header_token",
            None,
        )
        
        assert is_valid is False
        assert "session" in error_msg.lower()
    
    def test_validate_post_token_mismatch(self):
        """Test POST with mismatched tokens."""
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST",
            "header_token1",
            "session_token2",
        )
        
        assert is_valid is False
        assert "mismatch" in error_msg.lower()
    
    def test_validate_post_matching_tokens(self):
        """Test POST with matching tokens."""
        token = CSRFToken.generate()
        
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST",
            token,
            token,
        )
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_put_matching_tokens(self):
        """Test PUT with matching tokens."""
        token = CSRFToken.generate()
        
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "PUT",
            token,
            token,
        )
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_patch_matching_tokens(self):
        """Test PATCH with matching tokens."""
        token = CSRFToken.generate()
        
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "PATCH",
            token,
            token,
        )
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_delete_matching_tokens(self):
        """Test DELETE with matching tokens."""
        token = CSRFToken.generate()
        
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "DELETE",
            token,
            token,
        )
        
        assert is_valid is True
        assert error_msg is None
