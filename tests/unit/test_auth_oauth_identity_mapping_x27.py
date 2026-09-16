"""
Unit tests for OAuth identity to role mapping.

Tests email → roles mapping, unmapped identities, role assignment.
"""

import pytest
from pathlib import Path

from chorais.web.auth.oauth import OAuthIdentity, OAuthFlow
from chorais.web.auth.user_file import User


class TestOAuthIdentityMapping:
    """Tests for mapping OAuth identity to roles."""
    
    def test_identity_to_roles_found(self):
        """Test mapping identity that exists in user file."""
        users = [
            User(email="alice@example.com", roles=["viewer"]),
            User(email="bob@example.com", roles=["operator", "viewer"]),
        ]
        
        identity = OAuthIdentity(
            email="alice@example.com",
            subject="alice_sub_123",
            issuer="microsoft",
            id_token="token_alice",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles == ["viewer"]
    
    def test_identity_to_roles_multiple_roles(self):
        """Test mapping identity with multiple roles."""
        users = [
            User(email="bob@example.com", roles=["operator", "viewer"]),
        ]
        
        identity = OAuthIdentity(
            email="bob@example.com",
            subject="bob_sub_456",
            issuer="google",
            id_token="token_bob",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles == ["operator", "viewer"]
    
    def test_identity_to_roles_not_found(self):
        """Test mapping identity not in user file."""
        users = [
            User(email="alice@example.com", roles=["viewer"]),
        ]
        
        identity = OAuthIdentity(
            email="unknown@example.com",
            subject="unknown_sub",
            issuer="microsoft",
            id_token="token_unknown",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles is None
    
    def test_identity_to_roles_empty_users(self):
        """Test mapping with empty user file."""
        users = []
        
        identity = OAuthIdentity(
            email="any@example.com",
            subject="sub",
            issuer="google",
            id_token="token_any",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles is None
    
    def test_identity_case_insensitive_matching(self):
        """Test identity matching is case-insensitive."""
        users = [
            User(email="Alice@Example.com", roles=["admin"]),
        ]
        
        identity = OAuthIdentity(
            email="alice@example.com",
            subject="sub",
            issuer="microsoft",
            id_token="token_case",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        # find_user_by_email is case-insensitive
        assert roles == ["admin"]
    
    def test_identity_has_required_fields(self):
        """Test OAuthIdentity has required fields."""
        identity = OAuthIdentity(
            email="user@example.com",
            subject="subject_123",
            issuer="microsoft",
            id_token="token_req",
            name="Test User",
        )
        
        assert identity.email == "user@example.com"
        assert identity.subject == "subject_123"
        assert identity.issuer == "microsoft"
        assert identity.name == "Test User"
    
    def test_identity_issuer_values(self):
        """Test OAuth identity issuer can be microsoft or google."""
        microsoft_identity = OAuthIdentity(
            email="user@example.com",
            subject="sub1",
            issuer="microsoft",
            id_token="token_ms",
        )
        
        google_identity = OAuthIdentity(
            email="user@example.com",
            subject="sub2",
            issuer="google",
            id_token="token_gg",
        )
        
        assert microsoft_identity.issuer == "microsoft"
        assert google_identity.issuer == "google"


class TestOAuthAdminRoleMapping:
    """Tests for admin role mapping."""
    
    def test_admin_role_assignment(self):
        """Test mapping to admin role."""
        users = [
            User(email="admin@example.com", roles=["admin"]),
        ]
        
        identity = OAuthIdentity(
            email="admin@example.com",
            subject="admin_sub",
            issuer="microsoft",
            id_token="token_admin",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles == ["admin"]
    
    def test_operator_role_assignment(self):
        """Test mapping to operator role."""
        users = [
            User(email="op@example.com", roles=["operator"]),
        ]
        
        identity = OAuthIdentity(
            email="op@example.com",
            subject="op_sub",
            issuer="google",
            id_token="token_op",
        )
        
        roles = OAuthFlow.map_identity_to_roles(identity, users)
        
        assert roles == ["operator"]
