"""Audit logging for Chorais Web API (CEIT-2.8.4.7)."""

import json
import logging
import hashlib
import gzip
import os
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from enum import Enum
from typing import Optional, Dict, Any
from logging.handlers import RotatingFileHandler
import threading


class AuditEventType(str, Enum):
    """Types of audit events."""
    # Authentication
    LOGIN_ATTEMPT = "login_attempt"
    LOGIN_SUCCESS = "login_success"
    LOGIN_FAILURE = "login_failure"
    LOGOUT = "logout"

    # OAuth
    OAUTH_CALLBACK = "oauth_callback"
    OAUTH_FAILURE = "oauth_failure"

    # RBAC
    RBAC_DENIAL = "rbac_denial"
    RBAC_GRANT = "rbac_grant"

    # Plugins
    PLUGIN_ACCESS = "plugin_access"
    PLUGIN_ACCESS_DENIED = "plugin_access_denied"
    PLUGIN_LOAD_ERROR = "plugin_load_error"

    # Live channels
    LIVE_SUBSCRIBE = "live_subscribe"
    LIVE_UNSUBSCRIBE = "live_unsubscribe"
    LIVE_SUBSCRIBE_DENIED = "live_subscribe_denied"

    # Security
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"
    CSRF_VIOLATION = "csrf_violation"
    SESSION_EXPIRED = "session_expired"
    SESSION_INVALIDATED = "session_invalidated"


@dataclass
class AuditEvent:
    """Audit log entry."""
    timestamp: str
    event_type: str
    user_id: Optional[str]
    session_id: Optional[str]
    ip_address: str
    user_agent: Optional[str]
    resource: str
    action: str
    result: str  # "success", "failure", "denied"
    details: Dict[str, Any]
    error_message: Optional[str] = None
    sequence_number: int = 0  # For replay protection

    def to_json(self) -> str:
        """Serialize to JSON line."""
        return json.dumps(asdict(self))

    def get_integrity_hash(self) -> str:
        """Compute SHA-256 hash of event for integrity verification."""
        # Serialize event without hash field
        event_dict = asdict(self)
        event_str = json.dumps(event_dict, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(event_str.encode()).hexdigest()


class AuditLogger:
    """Centralized audit logging with rotation, compression, and integrity hashing."""

    def __init__(self, logger_name: str = "chorais.audit", log_file: str = "audit.jsonl", max_bytes: int = 52428800, backup_count: int = 10):
        """Initialize audit logger with rotation support.
        
        Args:
            logger_name: Logger name
            log_file: Audit log file path
            max_bytes: Max file size before rotation (50MB default)
            backup_count: Number of backup files to keep
        """
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(logging.INFO)
        self.log_file = log_file
        self.lock = threading.Lock()
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # Create rotating file handler
        handler = RotatingFileHandler(
            log_file,
            maxBytes=max_bytes,
            backupCount=backup_count
        )
        handler.setFormatter(logging.Formatter("%(message)s"))
        self.logger.addHandler(handler)
        
        # For replay protection (monotonic timestamps)
        self.last_timestamp_ns = 0
        self.sequence_number = 0

    def _get_monotonic_timestamp(self) -> str:
        """Get monotonically increasing ISO timestamp for replay protection."""
        with self.lock:
            now_ns = int(datetime.utcnow().timestamp() * 1e9)
            if now_ns <= self.last_timestamp_ns:
                # Clock went backwards or same time - increment by 1ns
                now_ns = self.last_timestamp_ns + 1
            self.last_timestamp_ns = now_ns
            self.sequence_number += 1
            
            # Convert back to ISO format
            dt = datetime.utcfromtimestamp(now_ns / 1e9)
            # Add nanoseconds for uniqueness
            return dt.isoformat() + f"Z_seq{self.sequence_number}"

    def _get_sequence_number(self) -> int:
        """Get next sequence number for replay protection."""
        with self.lock:
            self.sequence_number += 1
            return self.sequence_number

    def log(self, event: AuditEvent) -> None:
        """Log audit event with integrity hash."""
        # Add monotonic timestamp
        event.timestamp = self._get_monotonic_timestamp()
        event.sequence_number = self._get_sequence_number()
        
        # Log with integrity hash as comment
        json_line = event.to_json()
        integrity_hash = event.get_integrity_hash()
        
        # Log event with integrity metadata
        log_entry = json.dumps({
            "event": json.loads(json_line),
            "hash": integrity_hash,
            "timestamp_ns": int(datetime.utcnow().timestamp() * 1e9)
        })
        
        self.logger.info(log_entry)

    def compress_old_logs(self, days: int = 7) -> None:
        """Compress backup logs older than specified days."""
        import glob
        
        now = datetime.utcnow()
        cutoff_time = now - timedelta(days=days)
        
        # Find backup files
        backup_pattern = f"{self.log_file}.*"
        for backup_file in glob.glob(backup_pattern):
            if backup_file.endswith('.gz'):
                continue
                
            try:
                mtime = os.path.getmtime(backup_file)
                mtime_dt = datetime.utcfromtimestamp(mtime)
                
                if mtime_dt < cutoff_time:
                    # Compress the file
                    with open(backup_file, 'rb') as f_in:
                        with gzip.open(f"{backup_file}.gz", 'wb') as f_out:
                            f_out.write(f_in.read())
                    
                    # Remove original
                    os.remove(backup_file)
                    logger.info(f"Compressed audit log: {backup_file}")
            except Exception as e:
                logger.error(f"Error compressing log file {backup_file}: {e}")

    def login_attempt(
        self,
        user_id: str,
        ip_address: str,
        user_agent: Optional[str],
        success: bool,
        details: Optional[Dict] = None,
    ) -> None:
        """Log login attempt."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.LOGIN_SUCCESS if success else AuditEventType.LOGIN_FAILURE,
            user_id=user_id,
            session_id=None,
            ip_address=ip_address,
            user_agent=user_agent,
            resource="auth:login",
            action="authenticate",
            result="success" if success else "failure",
            details=details or {},
        )
        self.log(event)

    def logout(
        self,
        user_id: str,
        session_id: str,
        ip_address: str,
        user_agent: Optional[str],
    ) -> None:
        """Log logout."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.LOGOUT,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource="auth:logout",
            action="logout",
            result="success",
            details={},
        )
        self.log(event)

    def oauth_callback(
        self,
        provider: str,
        user_id: str,
        ip_address: str,
        user_agent: Optional[str],
        success: bool,
        details: Optional[Dict] = None,
    ) -> None:
        """Log OAuth callback."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.OAUTH_CALLBACK if success else AuditEventType.OAUTH_FAILURE,
            user_id=user_id,
            session_id=None,
            ip_address=ip_address,
            user_agent=user_agent,
            resource=f"auth:oauth:{provider}",
            action="oauth_callback",
            result="success" if success else "failure",
            details=details or {},
        )
        self.log(event)

    def rbac_denial(
        self,
        user_id: str,
        session_id: Optional[str],
        ip_address: str,
        user_agent: Optional[str],
        resource: str,
        required_role: str,
        user_roles: list,
        details: Optional[Dict] = None,
    ) -> None:
        """Log RBAC denial."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.RBAC_DENIAL,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource=resource,
            action="access_denied",
            result="denied",
            details={
                "required_role": required_role,
                "user_roles": user_roles,
                **(details or {}),
            },
        )
        self.log(event)

    def plugin_access(
        self,
        user_id: str,
        session_id: Optional[str],
        ip_address: str,
        user_agent: Optional[str],
        plugin_name: str,
        component: str,
        success: bool,
        details: Optional[Dict] = None,
    ) -> None:
        """Log plugin access."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.PLUGIN_ACCESS if success else AuditEventType.PLUGIN_ACCESS_DENIED,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource=f"plugin:{plugin_name}:{component}",
            action="access",
            result="success" if success else "denied",
            details=details or {},
        )
        self.log(event)

    def live_channel_access(
        self,
        user_id: str,
        session_id: Optional[str],
        ip_address: str,
        user_agent: Optional[str],
        channel: str,
        action: str,
        success: bool,
        details: Optional[Dict] = None,
    ) -> None:
        """Log live channel access."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.LIVE_SUBSCRIBE if action == "subscribe" and success else AuditEventType.LIVE_SUBSCRIBE_DENIED,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource=f"live:{channel}",
            action=action,
            result="success" if success else "denied",
            details=details or {},
        )
        self.log(event)

    def rate_limit_exceeded(
        self,
        ip_address: str,
        user_agent: Optional[str],
        endpoint: str,
        details: Optional[Dict] = None,
    ) -> None:
        """Log rate limit violation."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.RATE_LIMIT_EXCEEDED,
            user_id=None,
            session_id=None,
            ip_address=ip_address,
            user_agent=user_agent,
            resource=f"api:{endpoint}",
            action="rate_limit_check",
            result="denied",
            details=details or {},
        )
        self.log(event)

    def csrf_violation(
        self,
        ip_address: str,
        user_agent: Optional[str],
        user_id: Optional[str],
        session_id: Optional[str],
        details: Optional[Dict] = None,
    ) -> None:
        """Log CSRF violation."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=AuditEventType.CSRF_VIOLATION,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource="security:csrf",
            action="csrf_check",
            result="denied",
            details=details or {},
        )
        self.log(event)

    def session_event(
        self,
        event_type: AuditEventType,
        user_id: str,
        session_id: str,
        ip_address: str,
        user_agent: Optional[str],
        details: Optional[Dict] = None,
    ) -> None:
        """Log session event."""
        event = AuditEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=event_type.value,
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent,
            resource="auth:session",
            action=event_type.value,
            result="success",
            details=details or {},
        )
        self.log(event)


# Global instance
_audit_logger: AuditLogger = None


def get_audit_logger() -> AuditLogger:
    """Get or create global audit logger instance."""
    global _audit_logger
    if _audit_logger is None:
        _audit_logger = AuditLogger()
    return _audit_logger
