"""
QNC 1.0: Query Normalization Contract - Query Validator Module

Validates queries against provider-specific constraints and formats.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple
from enum import Enum


class ProviderType(Enum):
    """Supported provider types."""
    OPENAI = "OPENAI"
    CLAUDE = "CLAUDE"
    OLLAMA = "OLLAMA"
    DEFAULT = "DEFAULT"


@dataclass
class ProviderConstraints:
    """Provider-specific query constraints."""
    max_chars: int
    max_bytes: int
    error_code: str = "QNC_LENGTH_001"


class ProviderLimitRegistry:
    """Registry of provider-specific query limits."""
    
    CONSTRAINTS: Dict[ProviderType, ProviderConstraints] = {
        ProviderType.OPENAI: ProviderConstraints(max_chars=4000, max_bytes=12000),
        ProviderType.CLAUDE: ProviderConstraints(max_chars=5000, max_bytes=15000),
        ProviderType.OLLAMA: ProviderConstraints(max_chars=8000, max_bytes=24000),
        ProviderType.DEFAULT: ProviderConstraints(max_chars=10000, max_bytes=30000),
    }
    
    @classmethod
    def get_constraints(cls, provider: ProviderType) -> ProviderConstraints:
        """Get constraints for a provider, defaulting to DEFAULT if not found."""
        return cls.CONSTRAINTS.get(provider, cls.CONSTRAINTS[ProviderType.DEFAULT])
    
    @classmethod
    def get_constraint_string(cls) -> str:
        """Get human-readable constraint summary."""
        constraints_list = []
        for provider, constraint in cls.CONSTRAINTS.items():
            constraints_list.append(
                f"{provider.value}: {constraint.max_chars} chars / {constraint.max_bytes} bytes"
            )
        return "; ".join(constraints_list)


class QueryValidator:
    """Validates queries against constraints."""
    
    @staticmethod
    def validate_query_length(
        normalized_query: str,
        provider: ProviderType = ProviderType.DEFAULT
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate normalized query against provider length limits.
        Returns (success, error_code).
        """
        constraints = ProviderLimitRegistry.get_constraints(provider)
        
        # Check character count
        if len(normalized_query) > constraints.max_chars:
            return False, constraints.error_code
        
        # Check byte count (UTF-8 encoded)
        query_bytes = normalized_query.encode('utf-8')
        if len(query_bytes) > constraints.max_bytes:
            return False, constraints.error_code
        
        return True, None
    
    @staticmethod
    def validate_query_non_empty(query: str) -> bool:
        """Validate query is non-empty."""
        return bool(query and len(query.strip()) > 0)
    
    @staticmethod
    def validate_query_type(query) -> bool:
        """Validate query is a string."""
        return isinstance(query, str)
    
    @staticmethod
    def validate_query_format(
        normalized_query: str,
        allow_multiline: bool = True
    ) -> bool:
        """
        Validate query format and structure.
        Returns True if query is well-formed.
        """
        if not normalized_query:
            return False
        
        if not allow_multiline and '\n' in normalized_query:
            return False
        
        # Check for suspicious patterns
        if '\x00' in normalized_query:
            return False
        
        return True


class QueryLengthValidator:
    """Specialized validator for query length analysis."""
    
    @staticmethod
    def get_query_stats(query: str) -> Dict[str, int]:
        """Get detailed stats about query length."""
        query_bytes = query.encode('utf-8')
        return {
            "char_count": len(query),
            "byte_count": len(query_bytes),
            "line_count": len(query.split('\n')),
            "word_count": len(query.split())
        }
    
    @staticmethod
    def get_remaining_capacity(
        query: str,
        provider: ProviderType = ProviderType.DEFAULT
    ) -> Dict[str, int]:
        """Get remaining capacity in provider limits."""
        constraints = ProviderLimitRegistry.get_constraints(provider)
        query_bytes = query.encode('utf-8')
        
        return {
            "remaining_chars": constraints.max_chars - len(query),
            "remaining_bytes": constraints.max_bytes - len(query_bytes),
            "max_chars": constraints.max_chars,
            "max_bytes": constraints.max_bytes
        }
    
    @staticmethod
    def is_near_limit(
        query: str,
        provider: ProviderType = ProviderType.DEFAULT,
        threshold_percent: float = 0.9
    ) -> bool:
        """Check if query is near provider limit (default: 90%)."""
        constraints = ProviderLimitRegistry.get_constraints(provider)
        char_ratio = len(query) / constraints.max_chars
        byte_ratio = len(query.encode('utf-8')) / constraints.max_bytes
        
        return char_ratio > threshold_percent or byte_ratio > threshold_percent


class QueryValidationResult:
    """Result of comprehensive query validation."""
    
    def __init__(self, valid: bool, error_code: Optional[str] = None,
                 error_message: Optional[str] = None):
        self.valid = valid
        self.error_code = error_code
        self.error_message = error_message
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            "valid": self.valid,
            "error_code": self.error_code,
            "error_message": self.error_message
        }
    
    def __bool__(self):
        """Allow direct boolean evaluation."""
        return self.valid


class ComprehensiveQueryValidator:
    """Performs comprehensive validation across all checks."""
    
    @staticmethod
    def validate(
        normalized_query: str,
        provider: ProviderType = ProviderType.DEFAULT,
        allow_multiline: bool = True
    ) -> QueryValidationResult:
        """
        Perform comprehensive validation.
        Returns QueryValidationResult with detailed status.
        """
        # Check type
        if not QueryValidator.validate_query_type(normalized_query):
            return QueryValidationResult(
                valid=False,
                error_code="QNC_VALIDATION_002",
                error_message="Query must be string type"
            )
        
        # Check non-empty
        if not QueryValidator.validate_query_non_empty(normalized_query):
            return QueryValidationResult(
                valid=False,
                error_code="QNC_VALIDATION_001",
                error_message="Query is empty after normalization"
            )
        
        # Check format
        if not QueryValidator.validate_query_format(normalized_query, allow_multiline):
            return QueryValidationResult(
                valid=False,
                error_code="QNC_VALIDATION_003",
                error_message="Query format invalid"
            )
        
        # Check length
        success, error_code = QueryValidator.validate_query_length(normalized_query, provider)
        if not success:
            return QueryValidationResult(
                valid=False,
                error_code=error_code,
                error_message=f"Query exceeds {provider.value} limits"
            )
        
        return QueryValidationResult(valid=True)
