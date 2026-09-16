"""
QNC 1.0: Query Normalization Contract - Query Hash Module

Computes and validates determinism hashing for queries (SHA-256).
"""

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Optional, Any
from enum import Enum


class HashAlgorithm(Enum):
    """Supported hash algorithms."""
    SHA256 = "SHA256"


@dataclass
class QueryHashRecord:
    """Record of a query hash for determinism verification."""
    query_hash: str  # SHA-256 hex digest
    normalized_query: str
    normalized_query_bytes: bytes  # UTF-8 encoded
    algorithm: str = "SHA256"
    hash_timestamp: str = ""  # ISO-8601
    query_id: str = ""  # Optional reference
    
    def __post_init__(self):
        if not self.hash_timestamp:
            self.hash_timestamp = datetime.now(timezone.utc).isoformat()
        if not self.query_id:
            self.query_id = self.query_hash[:16]  # First 16 chars as ID
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "query_hash": self.query_hash,
            "normalized_query": self.normalized_query,
            "normalized_query_bytes_length": len(self.normalized_query_bytes),
            "algorithm": self.algorithm,
            "hash_timestamp": self.hash_timestamp,
            "query_id": self.query_id
        }
    
    def is_deterministic_match(self, other: "QueryHashRecord") -> bool:
        """Check if two hash records represent byte-identical normalized queries."""
        if not isinstance(other, QueryHashRecord):
            return False
        return (self.query_hash == other.query_hash and
                self.normalized_query_bytes == other.normalized_query_bytes)


class QueryHasher:
    """Computes deterministic hashes for queries."""
    
    @staticmethod
    def compute_query_hash(normalized_query: str) -> str:
        """
        Compute SHA-256 hash of normalized query.
        Returns hex digest.
        """
        query_bytes = normalized_query.encode('utf-8')
        hash_obj = hashlib.sha256(query_bytes)
        return hash_obj.hexdigest()
    
    @staticmethod
    def compute_query_hash_bytes(normalized_query_bytes: bytes) -> str:
        """
        Compute SHA-256 hash of query bytes directly.
        Returns hex digest.
        """
        hash_obj = hashlib.sha256(normalized_query_bytes)
        return hash_obj.hexdigest()
    
    @staticmethod
    def create_hash_record(
        normalized_query: str,
        query_id: Optional[str] = None
    ) -> QueryHashRecord:
        """
        Create complete hash record for a normalized query.
        """
        query_bytes = normalized_query.encode('utf-8')
        query_hash = QueryHasher.compute_query_hash_bytes(query_bytes)
        
        record = QueryHashRecord(
            query_hash=query_hash,
            normalized_query=normalized_query,
            normalized_query_bytes=query_bytes,
            query_id=query_id or query_hash[:16]
        )
        return record
    
    @staticmethod
    def hash_query_parameters(
        max_tokens: int,
        timeout_ms: int,
        temperature: float,
        provider: str
    ) -> str:
        """
        Compute hash of query parameters for additional determinism tracking.
        Useful for identifying parameter variations.
        """
        params_dict = {
            "max_tokens": max_tokens,
            "timeout_ms": timeout_ms,
            "temperature": temperature,
            "provider": provider
        }
        params_json = json.dumps(params_dict, sort_keys=True)
        params_bytes = params_json.encode('utf-8')
        return hashlib.sha256(params_bytes).hexdigest()
    
    @staticmethod
    def hash_combined(
        normalized_query: str,
        max_tokens: int,
        timeout_ms: int,
        temperature: float,
        provider: str
    ) -> str:
        """
        Compute combined hash of query + parameters.
        Useful for full request determinism.
        """
        combined_dict = {
            "query": normalized_query,
            "max_tokens": max_tokens,
            "timeout_ms": timeout_ms,
            "temperature": temperature,
            "provider": provider
        }
        combined_json = json.dumps(combined_dict, sort_keys=True)
        combined_bytes = combined_json.encode('utf-8')
        return hashlib.sha256(combined_bytes).hexdigest()


class DeterminismVerifier:
    """Verifies deterministic query properties."""
    
    @staticmethod
    def verify_replay_determinism(
        original_record: QueryHashRecord,
        replay_record: QueryHashRecord
    ) -> tuple[bool, Optional[str]]:
        """
        Verify that replayed query has byte-identical normalized form.
        Returns (matches, difference_description).
        """
        if original_record.query_hash != replay_record.query_hash:
            return False, "query_hash_mismatch"
        
        if original_record.normalized_query_bytes != replay_record.normalized_query_bytes:
            return False, "byte_content_mismatch"
        
        if len(original_record.normalized_query_bytes) != len(replay_record.normalized_query_bytes):
            return False, "byte_length_mismatch"
        
        return True, None
    
    @staticmethod
    def verify_hash_consistency(
        normalized_query: str,
        stored_hash: str
    ) -> bool:
        """Verify that a normalized query produces the stored hash."""
        computed_hash = QueryHasher.compute_query_hash(normalized_query)
        return computed_hash == stored_hash
    
    @staticmethod
    def verify_byte_identity(
        query_bytes_1: bytes,
        query_bytes_2: bytes
    ) -> bool:
        """Verify two byte sequences are identical."""
        return query_bytes_1 == query_bytes_2
    
    @staticmethod
    def get_hash_difference_report(
        record1: QueryHashRecord,
        record2: QueryHashRecord
    ) -> Dict[str, Any]:
        """Get detailed report of differences between two hash records."""
        return {
            "hash_match": record1.query_hash == record2.query_hash,
            "hash_1": record1.query_hash,
            "hash_2": record2.query_hash,
            "bytes_match": record1.normalized_query_bytes == record2.normalized_query_bytes,
            "bytes_length_1": len(record1.normalized_query_bytes),
            "bytes_length_2": len(record2.normalized_query_bytes),
            "text_match": record1.normalized_query == record2.normalized_query,
            "text_1_length": len(record1.normalized_query),
            "text_2_length": len(record2.normalized_query),
            "timestamp_1": record1.hash_timestamp,
            "timestamp_2": record2.hash_timestamp
        }


class QueryHashValidator:
    """Validates query hashes."""
    
    @staticmethod
    def validate_hash_format(query_hash: str) -> bool:
        """Validate SHA-256 hash format (64 hex characters)."""
        return (isinstance(query_hash, str) and
                len(query_hash) == 64 and
                all(c in '0123456789abcdef' for c in query_hash.lower()))
    
    @staticmethod
    def validate_hash_record(record: QueryHashRecord) -> bool:
        """Validate hash record is well-formed."""
        if not isinstance(record, QueryHashRecord):
            return False
        
        if not QueryHashValidator.validate_hash_format(record.query_hash):
            return False
        
        if not record.normalized_query or not record.normalized_query_bytes:
            return False
        
        # Verify hash matches query bytes
        computed_hash = QueryHasher.compute_query_hash_bytes(record.normalized_query_bytes)
        if computed_hash != record.query_hash:
            return False
        
        # Verify query bytes match normalized query encoding
        if record.normalized_query.encode('utf-8') != record.normalized_query_bytes:
            return False
        
        return True
    
    @staticmethod
    def validate_parameter_hash_format(param_hash: str) -> bool:
        """Validate parameter hash format."""
        return QueryHashValidator.validate_hash_format(param_hash)
