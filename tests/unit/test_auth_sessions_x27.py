"""
Unit tests for session management.
"""

import pytest
import time
from chorais.web.auth.sessions import Session, SessionStore, get_session_store


class TestSession:
    """Tests for Session dataclass."""
    
    def test_create_session(self):
        """Test creating session."""
        session = Session(
            session_id="test_session",
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
            csrf_token="csrf_token_123",
        )
        
        assert session.session_id == "test_session"
        assert session.user_id == "user123"
        assert session.email == "user@example.com"
        assert session.roles == ["viewer"]
        assert session.csrf_token == "csrf_token_123"
    
    def test_session_not_expired(self):
        """Test session is not expired on creation."""
        session = Session(
            session_id="test",
            user_id="user",
            email="user@example.com",
            roles=["viewer"],
            csrf_token="csrf",
        )
        
        assert not session.is_expired()
    
    def test_session_expiration(self):
        """Test session expiration."""
        session = Session(
            session_id="test",
            user_id="user",
            email="user@example.com",
            roles=["viewer"],
            csrf_token="csrf",
        )
        
        # Manually set expiration to past
        object.__setattr__(session, 'expires_at', time.time() - 1)
        
        assert session.is_expired()
    
    def test_session_renew(self):
        """Test session renewal."""
        session = Session(
            session_id="test",
            user_id="user",
            email="user@example.com",
            roles=["viewer"],
            csrf_token="csrf",
        )
        
        old_expiry = session.expires_at
        old_activity = session.last_activity
        
        # Renew session
        time.sleep(0.1)
        session.renew()
        
        # Activity and expiry should be updated
        assert session.last_activity > old_activity
        assert session.expires_at > old_expiry
    
    def test_session_to_dict(self):
        """Test session conversion to dict."""
        session = Session(
            session_id="test",
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
            csrf_token="csrf_token",
        )
        
        data = session.to_dict()
        
        assert data["session_id"] == "test"
        assert data["user_id"] == "user123"
        assert data["email"] == "user@example.com"
        assert data["roles"] == ["viewer"]
        assert data["csrf_token"] == "csrf_token"
        assert "created_at" in data
        assert "expires_at" in data


class TestSessionStore:
    """Tests for SessionStore."""
    
    def test_create_session(self):
        """Test creating session in store."""
        store = SessionStore()
        
        session = store.create(
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
        )
        
        assert session.user_id == "user123"
        assert session.email == "user@example.com"
        assert session.roles == ["viewer"]
        assert not session.is_expired()
    
    def test_get_session_exists(self):
        """Test getting existing session."""
        store = SessionStore()
        session1 = store.create(
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
        )
        
        session2 = store.get(session1.session_id)
        
        assert session2 is not None
        assert session2.user_id == "user123"
    
    def test_get_session_not_exists(self):
        """Test getting nonexistent session."""
        store = SessionStore()
        
        session = store.get("nonexistent_session_id")
        
        assert session is None
    
    def test_get_expired_session(self):
        """Test getting expired session."""
        store = SessionStore()
        session1 = store.create(
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
            duration_seconds=1,
        )
        
        # Wait for expiration
        time.sleep(1.1)
        
        session2 = store.get(session1.session_id)
        
        # Should return None and delete
        assert session2 is None
        assert session1.session_id not in store.sessions
    
    def test_delete_session(self):
        """Test deleting session."""
        store = SessionStore()
        session = store.create(
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
        )
        
        store.delete(session.session_id)
        
        assert store.get(session.session_id) is None
    
    def test_renew_session(self):
        """Test renewing session."""
        store = SessionStore()
        session1 = store.create(
            user_id="user123",
            email="user@example.com",
            roles=["viewer"],
        )
        
        old_expiry = session1.expires_at
        
        time.sleep(0.1)
        session2 = store.renew(session1.session_id)
        
        assert session2 is not None
        assert session2.expires_at > old_expiry
    
    def test_cleanup_expired(self):
        """Test cleaning up expired sessions."""
        store = SessionStore()
        
        # Create sessions with short duration
        session1 = store.create(
            user_id="user1",
            email="user1@example.com",
            roles=["viewer"],
            duration_seconds=0,
        )
        
        # Wait for expiration
        time.sleep(0.1)
        
        # Create a valid session
        session2 = store.create(
            user_id="user2",
            email="user2@example.com",
            roles=["viewer"],
        )
        
        assert len(store.sessions) == 2
        
        store.cleanup_expired()
        
        # Only valid session should remain
        assert len(store.sessions) == 1
        assert session2.session_id in store.sessions


class TestGetSessionStore:
    """Tests for get_session_store global."""
    
    def test_get_session_store_singleton(self):
        """Test session store is singleton."""
        store1 = get_session_store()
        store2 = get_session_store()
        
        assert store1 is store2
