"""
Unit tests for OAuth state management.

Tests state generation, validation, tampering detection.
"""

import pytest
import time
import secrets

from chorais.web.auth.oauth import OAuthState, OAuthStateStore


class TestOAuthState:
    """Tests for OAuth state token."""
    
    def test_state_creation(self):
        """Test creating OAuth state."""
        state = OAuthState(
            state_token="test_token_12345",
            created_at=time.time(),
            ttl_seconds=600,
        )
        
        assert state.state_token == "test_token_12345"
        assert state.ttl_seconds == 600
        assert not state.is_expired()
    
    def test_state_default_ttl(self):
        """Test OAuth state default TTL is 10 minutes."""
        state = OAuthState(
            state_token="token",
            created_at=time.time(),
        )
        
        assert state.ttl_seconds == 600  # 10 minutes
    
    def test_state_expiration(self):
        """Test OAuth state expiration."""
        past_time = time.time() - 700  # 11 minutes ago
        state = OAuthState(
            state_token="token",
            created_at=past_time,
            ttl_seconds=600,
        )
        
        assert state.is_expired()
    
    def test_state_not_expired(self):
        """Test OAuth state not expired."""
        current_time = time.time()
        state = OAuthState(
            state_token="token",
            created_at=current_time,
            ttl_seconds=600,
        )
        
        assert not state.is_expired()
    
    def test_state_token_validation_matching(self):
        """Test validating matching token."""
        state = OAuthState(
            state_token="exact_token",
            created_at=time.time(),
            ttl_seconds=600,
        )
        
        assert state.is_valid_token("exact_token")
    
    def test_state_token_validation_different(self):
        """Test validating different token fails."""
        state = OAuthState(
            state_token="correct_token",
            created_at=time.time(),
            ttl_seconds=600,
        )
        
        assert not state.is_valid_token("wrong_token")
    
    def test_state_token_validation_expired(self):
        """Test validating expired token fails."""
        past_time = time.time() - 700
        state = OAuthState(
            state_token="token",
            created_at=past_time,
            ttl_seconds=600,
        )
        
        assert not state.is_valid_token("token")


class TestOAuthStateStore:
    """Tests for OAuth state store."""
    
    def test_state_store_create(self):
        """Test creating state in store."""
        store = OAuthStateStore()
        
        state = store.create()
        
        assert state.state_token is not None
        assert len(state.state_token) > 20
        assert not state.is_expired()
    
    def test_state_store_get_created(self):
        """Test retrieving created state."""
        store = OAuthStateStore()
        
        state = store.create()
        retrieved = store.get(state.state_token)
        
        assert retrieved is not None
        assert retrieved.state_token == state.state_token
    
    def test_state_store_get_nonexistent(self):
        """Test retrieving nonexistent state."""
        store = OAuthStateStore()
        
        retrieved = store.get("nonexistent_token")
        
        assert retrieved is None
    
    def test_state_store_validate_success(self):
        """Test validating and consuming state."""
        store = OAuthStateStore()
        
        state = store.create()
        token = state.state_token
        
        is_valid = store.validate(token)
        
        assert is_valid is True
        # After validation, state should be removed
        assert store.get(token) is None
    
    def test_state_store_validate_nonexistent(self):
        """Test validating nonexistent state."""
        store = OAuthStateStore()
        
        is_valid = store.validate("nonexistent_token")
        
        assert is_valid is False
    
    def test_state_store_cleanup_expired(self):
        """Test cleanup of expired states."""
        store = OAuthStateStore()
        
        # Create a current state
        current_state = store.create()
        
        # Create an expired state
        past_time = time.time() - 700
        expired_state = OAuthState(
            state_token=secrets.token_urlsafe(32),
            created_at=past_time,
            ttl_seconds=600,
        )
        store._states[expired_state.state_token] = expired_state
        
        # Cleanup
        store.cleanup_expired()
        
        # Current state should remain
        assert store.get(current_state.state_token) is not None
        # Expired state should be removed
        assert store.get(expired_state.state_token) is None
    
    def test_state_store_singleton_pattern(self):
        """Test OAuth state store singleton."""
        from chorais.web.auth.oauth import get_oauth_state_store
        
        store1 = get_oauth_state_store()
        store2 = get_oauth_state_store()
        
        assert store1 is store2
