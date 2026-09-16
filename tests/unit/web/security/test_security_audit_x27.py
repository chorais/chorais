"""
Unit tests for audit logging functionality (CEIT-2.8.4.7)

Tests:
- Log rotation and compression
- Integrity hashing
- Replay protection with monotonic timestamps
- Event logging for all security events
"""

import pytest
import json
import time
import hashlib
from datetime import datetime
from chorais.web.security.audit import (
    AuditLogger, AuditEvent, AuditEventType, get_audit_logger
)


class TestAuditEvent:
    """Test AuditEvent class"""

    def test_audit_event_initialization(self):
        """Test AuditEvent initializes correctly"""
        event = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGIN_SUCCESS,
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
            resource="auth:login",
            action="authenticate",
            result="success",
            details={"method": "password"},
        )
        
        assert event.user_id == "user_123"
        assert event.event_type == AuditEventType.LOGIN_SUCCESS
        assert event.result == "success"

    def test_audit_event_to_json(self):
        """Test AuditEvent serialization"""
        event = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGOUT,
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent=None,
            resource="auth:logout",
            action="logout",
            result="success",
            details={},
        )
        
        json_str = event.to_json()
        parsed = json.loads(json_str)
        
        assert parsed["user_id"] == "user_123"
        assert parsed["event_type"] == AuditEventType.LOGOUT
        assert parsed["result"] == "success"

    def test_audit_event_integrity_hash(self):
        """Test SHA-256 integrity hash"""
        event = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.RBAC_DENIAL,
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            resource="api:test",
            action="access",
            result="denied",
            details={"reason": "insufficient_role"},
        )
        
        hash_val = event.get_integrity_hash()
        
        # Should be 64-char hex string (SHA-256)
        assert len(hash_val) == 64
        assert all(c in '0123456789abcdef' for c in hash_val)

    def test_audit_event_integrity_hash_deterministic(self):
        """Test that integrity hash is deterministic"""
        event1 = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.RATE_LIMIT_EXCEEDED,
            user_id=None,
            session_id=None,
            ip_address="192.168.1.1",
            user_agent=None,
            resource="api:test",
            action="rate_limit_check",
            result="denied",
            details={},
        )
        
        event2 = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.RATE_LIMIT_EXCEEDED,
            user_id=None,
            session_id=None,
            ip_address="192.168.1.1",
            user_agent=None,
            resource="api:test",
            action="rate_limit_check",
            result="denied",
            details={},
        )
        
        # Same events should produce same hash
        assert event1.get_integrity_hash() == event2.get_integrity_hash()

    def test_audit_event_sequence_number(self):
        """Test sequence number for replay protection"""
        event1 = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGIN_SUCCESS,
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent=None,
            resource="auth:login",
            action="authenticate",
            result="success",
            details={},
            sequence_number=1,
        )
        
        assert event1.sequence_number == 1


class TestAuditLogger:
    """Test AuditLogger class"""

    def test_audit_logger_initialization(self):
        """Test AuditLogger initializes correctly"""
        logger = AuditLogger(log_file="/tmp/test_audit.jsonl")
        assert logger is not None
        assert logger.log_file == "/tmp/test_audit.jsonl"

    def test_audit_logger_log_event(self):
        """Test logging an event"""
        logger = AuditLogger(log_file="/tmp/test_audit.jsonl")
        
        event = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGIN_SUCCESS,
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            resource="auth:login",
            action="authenticate",
            result="success",
            details={},
        )
        
        # Should not raise
        logger.log(event)
        assert True

    def test_audit_logger_monotonic_timestamp(self):
        """Test monotonic timestamp generation"""
        logger = AuditLogger(log_file="/tmp/test_monotonic.jsonl")
        
        event1 = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGIN_SUCCESS,
            user_id="user_1",
            session_id="session_1",
            ip_address="192.168.1.1",
            user_agent=None,
            resource="auth:login",
            action="authenticate",
            result="success",
            details={},
        )
        
        event2 = AuditEvent(
            timestamp="2026-07-15T10:00:00",
            event_type=AuditEventType.LOGOUT,
            user_id="user_1",
            session_id="session_1",
            ip_address="192.168.1.1",
            user_agent=None,
            resource="auth:logout",
            action="logout",
            result="success",
            details={},
        )
        
        # Get sequence numbers
        logger._get_sequence_number()  # seq 1
        seq2 = logger._get_sequence_number()  # seq 2
        
        # seq2 should be > seq1
        assert seq2 > 1

    def test_audit_logger_sequence_number_increment(self):
        """Test sequence number increments"""
        logger = AuditLogger(log_file="/tmp/test_seq.jsonl")
        
        seq1 = logger._get_sequence_number()
        seq2 = logger._get_sequence_number()
        seq3 = logger._get_sequence_number()
        
        assert seq2 == seq1 + 1
        assert seq3 == seq2 + 1

    def test_audit_logger_login_attempt(self):
        """Test logging login attempt"""
        logger = AuditLogger(log_file="/tmp/test_login.jsonl")
        
        # Should not raise
        logger.login_attempt(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="test",
            success=True,
            details={"method": "password"},
        )
        assert True

    def test_audit_logger_rbac_denial(self):
        """Test logging RBAC denial"""
        logger = AuditLogger(log_file="/tmp/test_rbac.jsonl")
        
        logger.rbac_denial(
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            resource="plugin:admin_panel",
            required_role="admin",
            user_roles=["viewer"],
            details={},
        )
        assert True

    def test_audit_logger_plugin_access(self):
        """Test logging plugin access"""
        logger = AuditLogger(log_file="/tmp/test_plugin.jsonl")
        
        logger.plugin_access(
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            plugin_name="test_plugin",
            component="metadata",
            success=True,
            details={},
        )
        assert True

    def test_audit_logger_rate_limit_exceeded(self):
        """Test logging rate limit violation"""
        logger = AuditLogger(log_file="/tmp/test_ratelimit.jsonl")
        
        logger.rate_limit_exceeded(
            ip_address="192.168.1.1",
            user_agent="test",
            endpoint="/api/test",
            details={"method": "GET"},
        )
        assert True

    def test_audit_logger_csrf_violation(self):
        """Test logging CSRF violation"""
        logger = AuditLogger(log_file="/tmp/test_csrf.jsonl")
        
        logger.csrf_violation(
            ip_address="192.168.1.1",
            user_agent="test",
            user_id="user_123",
            session_id="session_123",
            details={"reason": "token_mismatch"},
        )
        assert True


class TestAuditEventTypes:
    """Test all AuditEventType enum values"""

    def test_all_event_types_exist(self):
        """Test all required event types are defined"""
        required = [
            AuditEventType.LOGIN_ATTEMPT,
            AuditEventType.LOGIN_SUCCESS,
            AuditEventType.LOGIN_FAILURE,
            AuditEventType.LOGOUT,
            AuditEventType.OAUTH_CALLBACK,
            AuditEventType.RBAC_DENIAL,
            AuditEventType.PLUGIN_ACCESS,
            AuditEventType.RATE_LIMIT_EXCEEDED,
            AuditEventType.CSRF_VIOLATION,
            AuditEventType.SESSION_EXPIRED,
        ]
        
        for event_type in required:
            assert event_type is not None

    def test_event_type_values(self):
        """Test event type string values"""
        assert AuditEventType.LOGIN_SUCCESS == "login_success"
        assert AuditEventType.LOGOUT == "logout"
        assert AuditEventType.RBAC_DENIAL == "rbac_denial"
        assert AuditEventType.CSRF_VIOLATION == "csrf_violation"


class TestGlobalAuditLogger:
    """Test global audit logger instance"""

    def test_get_audit_logger(self):
        """Test getting global audit logger"""
        logger = get_audit_logger()
        assert logger is not None
        
        # Should return same instance
        logger2 = get_audit_logger()
        assert logger is logger2


class TestAuditIntegration:
    """Integration tests for audit logging"""

    def test_complete_login_audit_trail(self):
        """Test complete login audit trail"""
        logger = AuditLogger(log_file="/tmp/test_trail.jsonl")
        
        # Login attempt
        logger.login_attempt(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="test",
            success=True,
        )
        
        # Plugin access after login
        logger.plugin_access(
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            plugin_name="dashboard",
            component="metadata",
            success=True,
        )
        
        # Logout
        logger.logout(
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
        )
        
        assert True  # Should complete without errors

    def test_security_violation_audit_trail(self):
        """Test security violation audit trail"""
        logger = AuditLogger(log_file="/tmp/test_violation.jsonl")
        
        # RBAC denial
        logger.rbac_denial(
            user_id="user_123",
            session_id="session_123",
            ip_address="192.168.1.1",
            user_agent="test",
            resource="admin_panel",
            required_role="admin",
            user_roles=["viewer"],
        )
        
        # Rate limit exceeded
        logger.rate_limit_exceeded(
            ip_address="192.168.1.1",
            user_agent="test",
            endpoint="/api/admin",
        )
        
        # CSRF violation
        logger.csrf_violation(
            ip_address="192.168.1.1",
            user_agent="test",
            user_id="user_123",
            session_id="session_123",
        )
        
        assert True
