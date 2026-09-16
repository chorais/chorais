"""
SIT 1.0: Semantic Invariant Tests - Query Invariants

Checks query normalization stability, hash correctness, and provider limits.
"""

from typing import Optional, Tuple, Dict, Any
import hashlib
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class QueryInvariantChecker:
    """Checks query semantic invariants."""
    
    @staticmethod
    def check_normalized_query_stability(
        normalized_query_1: str,
        normalized_query_2: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that normalized_query is byte-stable.
        Returns (valid, error_code).
        """
        if normalized_query_1.encode('utf-8') != normalized_query_2.encode('utf-8'):
            return False, "SIT_QUERY_001"
        
        return True, None
    
    @staticmethod
    def check_query_hash_correctness(
        normalized_query: str,
        provided_hash: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that query_hash matches SHA-256(normalized_query).
        Returns (valid, error_code).
        """
        computed_hash = hashlib.sha256(normalized_query.encode('utf-8')).hexdigest()
        
        if computed_hash != provided_hash:
            return False, "SIT_QUERY_002"
        
        return True, None
    
    @staticmethod
    def check_provider_limits(
        provider_name: str,
        query_length_chars: int,
        query_length_bytes: int
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that provider limits are respected.
        Returns (valid, error_code).
        """
        provider_limits = {
            "openai": {"chars": 4000, "bytes": 12000},
            "claude": {"chars": 5000, "bytes": 15000},
            "ollama": {"chars": 8000, "bytes": 24000},
            "default": {"chars": 10000, "bytes": 30000}
        }
        
        limits = provider_limits.get(provider_name.lower(), provider_limits["default"])
        
        if query_length_chars > limits["chars"]:
            return False, "SIT_QUERY_003"
        
        if query_length_bytes > limits["bytes"]:
            return False, "SIT_QUERY_004"
        
        return True, None


class QueryInvariant(SemanticInvariant):
    """Query normalization semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.QUERY, "query_hash_correctness")
    
    def check(
        self,
        normalized_query: str,
        provided_hash: str,
        **kwargs
    ) -> InvariantCheckResult:
        """Check query hash correctness."""
        valid, error_code = QueryInvariantChecker.check_query_hash_correctness(
            normalized_query, provided_hash
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.QUERY,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Query hash does not match normalized query" if not valid else None,
            severity=InvariantSeverity.HIGH if not valid else InvariantSeverity.INFO
        )
