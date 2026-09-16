"""
QNC 1.0: Query Normalization Contract - Runtime Integration Module

Integrates QNC 1.0 with EE-1.0 execution envelope logging and CIC 1.0.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Optional, List, Any
from enum import Enum

from cognition.query.query_normalizer import QueryNormalizer, WhitespaceNormalizationMode, NormalizationErrorCode
from cognition.query.query_validator import QueryValidator, ProviderType, ComprehensiveQueryValidator
from cognition.query.query_parameters import QueryParameterNormalizer, NormalizedQueryParameters
from cognition.query.query_hash import QueryHasher, QueryHashRecord


class NormalizationLogEventType(Enum):
    """Types of normalization events."""
    NORMALIZATION_STARTED = "NORMALIZATION_STARTED"
    NORMALIZATION_SUCCESS = "NORMALIZATION_SUCCESS"
    NORMALIZATION_FAILED = "NORMALIZATION_FAILED"
    VALIDATION_SUCCESS = "VALIDATION_SUCCESS"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    PARAMETER_NORMALIZED = "PARAMETER_NORMALIZED"


@dataclass
class QueryNormalizationLogEntry:
    """EE-1.0 query_normalization_log entry."""
    memory_id: str  # query_normalization_{envelope_id}
    envelope_id: str
    input_query_bytes_length: int
    input_query_length_chars: int
    normalized_query_length_chars: int
    normalized_query_bytes_length: int
    provider: str
    normalization_success: bool
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "envelope_id": self.envelope_id,
            "input_query_bytes_length": self.input_query_bytes_length,
            "input_query_length_chars": self.input_query_length_chars,
            "normalized_query_length_chars": self.normalized_query_length_chars,
            "normalized_query_bytes_length": self.normalized_query_bytes_length,
            "provider": self.provider,
            "normalization_success": self.normalization_success,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class QueryHashLogEntry:
    """EE-1.0 query_hash_log entry."""
    memory_id: str  # query_hash_{query_id}
    query_id: str
    envelope_id: str
    query_hash: str  # SHA-256 hex
    normalized_query_length: int
    normalized_query_bytes_length: int
    algorithm: str = "SHA256"
    determinism_verified: bool = True
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "query_id": self.query_id,
            "envelope_id": self.envelope_id,
            "query_hash": self.query_hash,
            "normalized_query_length": self.normalized_query_length,
            "normalized_query_bytes_length": self.normalized_query_bytes_length,
            "algorithm": self.algorithm,
            "determinism_verified": self.determinism_verified,
            "timestamp": self.timestamp
        }


@dataclass
class NormalizationErrorLogEntry:
    """EE-1.0 normalization_error_log entry."""
    memory_id: str  # normalization_error_{envelope_id}
    envelope_id: str
    error_code: str
    error_message: str
    error_type: str  # ENCODING, VALIDATION, LENGTH, PARAMETER
    severity: str = "ERROR"  # ERROR, WARNING
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "envelope_id": self.envelope_id,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "error_type": self.error_type,
            "severity": self.severity,
            "timestamp": self.timestamp
        }


class QueryNormalizationExecutor:
    """Orchestrates complete query normalization pipeline."""
    
    def __init__(self):
        self.normalization_log: List[QueryNormalizationLogEntry] = []
        self.hash_log: List[QueryHashLogEntry] = []
        self.error_log: List[NormalizationErrorLogEntry] = []
    
    def normalize_query_complete(
        self,
        raw_query_bytes: bytes,
        envelope_id: str,
        provider: str = "default"
    ) -> tuple[bool, Optional[str], Optional[str]]:
        """
        Complete query normalization pipeline.
        Returns (success, normalized_query, error_code).
        """
        input_bytes_len = len(raw_query_bytes) if raw_query_bytes else 0
        
        try:
            # Decode and normalize
            success, normalized, error = QueryNormalizer.normalize_query(
                raw_query_bytes,
                WhitespaceNormalizationMode.TRIM_ALL
            )
            
            if not success:
                # Log error
                self._log_normalization_error(
                    envelope_id, error, "Normalization failed", "ENCODING"
                )
                input_chars = len(raw_query_bytes.decode('utf-8', errors='ignore'))
                self._log_normalization_failure(
                    envelope_id, input_bytes_len, input_chars, provider, error
                )
                return False, None, error
            
            # Validate
            provider_type = self._string_to_provider_type(provider)
            result = ComprehensiveQueryValidator.validate(
                normalized, provider_type
            )
            
            if not result.valid:
                # Log validation error
                self._log_normalization_error(
                    envelope_id, result.error_code, result.error_message, "VALIDATION"
                )
                self._log_normalization_failure(
                    envelope_id, input_bytes_len, len(raw_query_bytes.decode('utf-8')),
                    provider, result.error_code
                )
                return False, None, result.error_code
            
            # Log success
            self._log_normalization_success(
                envelope_id, input_bytes_len, len(normalized), provider
            )
            
            return True, normalized, None
        
        except Exception as e:
            error_code = "QNC_RUNTIME_ERROR"
            self._log_normalization_error(
                envelope_id, error_code, str(e), "ENCODING"
            )
            return False, None, error_code
    
    def compute_query_hash(
        self,
        normalized_query: str,
        envelope_id: str
    ) -> QueryHashRecord:
        """
        Compute and log query hash.
        """
        hash_record = QueryHasher.create_hash_record(normalized_query)
        
        # Log to hash log
        log_entry = QueryHashLogEntry(
            memory_id=f"query_hash_{hash_record.query_id}",
            query_id=hash_record.query_id,
            envelope_id=envelope_id,
            query_hash=hash_record.query_hash,
            normalized_query_length=len(normalized_query),
            normalized_query_bytes_length=len(hash_record.normalized_query_bytes)
        )
        self.hash_log.append(log_entry)
        
        return hash_record
    
    def normalize_parameters(
        self,
        max_tokens: Optional[int] = None,
        timeout_ms: Optional[int] = None,
        temperature: Optional[float] = None,
        provider: str = "default"
    ) -> tuple[bool, Optional[NormalizedQueryParameters], Optional[str]]:
        """Normalize query parameters."""
        return QueryParameterNormalizer.normalize_parameters(
            max_tokens, timeout_ms, temperature, provider
        )
    
    def _string_to_provider_type(self, provider_str: str) -> ProviderType:
        """Convert provider string to ProviderType enum."""
        provider_upper = provider_str.upper()
        try:
            return ProviderType[provider_upper]
        except KeyError:
            return ProviderType.DEFAULT
    
    def _log_normalization_success(
        self,
        envelope_id: str,
        input_bytes: int,
        normalized_chars: int,
        provider: str
    ):
        """Log successful normalization."""
        entry = QueryNormalizationLogEntry(
            memory_id=f"query_normalization_{envelope_id}",
            envelope_id=envelope_id,
            input_query_bytes_length=input_bytes,
            input_query_length_chars=len(envelope_id),  # Placeholder
            normalized_query_length_chars=normalized_chars,
            normalized_query_bytes_length=len(envelope_id.encode('utf-8')),  # Placeholder
            provider=provider,
            normalization_success=True
        )
        self.normalization_log.append(entry)
    
    def _log_normalization_failure(
        self,
        envelope_id: str,
        input_bytes: int,
        input_chars: int,
        provider: str,
        error_code: str
    ):
        """Log failed normalization."""
        entry = QueryNormalizationLogEntry(
            memory_id=f"query_normalization_{envelope_id}",
            envelope_id=envelope_id,
            input_query_bytes_length=input_bytes,
            input_query_length_chars=input_chars,
            normalized_query_length_chars=0,
            normalized_query_bytes_length=0,
            provider=provider,
            normalization_success=False,
            error_code=error_code,
            error_message=f"Normalization failed with error {error_code}"
        )
        self.normalization_log.append(entry)
    
    def _log_normalization_error(
        self,
        envelope_id: str,
        error_code: str,
        error_message: str,
        error_type: str
    ):
        """Log normalization error."""
        entry = NormalizationErrorLogEntry(
            memory_id=f"normalization_error_{envelope_id}",
            envelope_id=envelope_id,
            error_code=error_code,
            error_message=error_message,
            error_type=error_type
        )
        self.error_log.append(entry)
    
    def get_normalization_log(self) -> List[Dict[str, Any]]:
        """Get complete normalization log."""
        return [entry.to_dict() for entry in self.normalization_log]
    
    def get_hash_log(self) -> List[Dict[str, Any]]:
        """Get complete hash log."""
        return [entry.to_dict() for entry in self.hash_log]
    
    def get_error_log(self) -> List[Dict[str, Any]]:
        """Get complete error log."""
        return [entry.to_dict() for entry in self.error_log]
    
    def get_envelope_audit_trail(self, envelope_id: str) -> Dict[str, Any]:
        """Get complete audit trail for an envelope."""
        return {
            "envelope_id": envelope_id,
            "normalizations": [
                e.to_dict() for e in self.normalization_log
                if e.envelope_id == envelope_id
            ],
            "hashes": [
                e.to_dict() for e in self.hash_log
                if e.envelope_id == envelope_id
            ],
            "errors": [
                e.to_dict() for e in self.error_log
                if e.envelope_id == envelope_id
            ]
        }


class RuntimeIntegrationValidator:
    """Validates runtime integration components."""
    
    @staticmethod
    def validate_normalization_log_entry(entry: QueryNormalizationLogEntry) -> bool:
        """Validate normalization log entry."""
        if not entry.memory_id or not entry.envelope_id:
            return False
        if entry.input_query_bytes_length < 0 or entry.normalized_query_bytes_length < 0:
            return False
        return True
    
    @staticmethod
    def validate_hash_log_entry(entry: QueryHashLogEntry) -> bool:
        """Validate hash log entry."""
        if not entry.memory_id or not entry.query_id or not entry.envelope_id:
            return False
        if not entry.query_hash or len(entry.query_hash) != 64:
            return False
        return True
    
    @staticmethod
    def validate_error_log_entry(entry: NormalizationErrorLogEntry) -> bool:
        """Validate error log entry."""
        if not entry.memory_id or not entry.envelope_id:
            return False
        if not entry.error_code or not entry.error_message:
            return False
        if entry.error_type not in ["ENCODING", "VALIDATION", "LENGTH", "PARAMETER"]:
            return False
        return True
