"""
QNC 1.0: Query Normalization Contract - Query Normalizer Module

Handles UTF-8 decoding, Unicode NFC normalization, null-byte rejection,
and whitespace normalization for canonical query representation.
"""

import unicodedata
from typing import Tuple, Optional
from enum import Enum


class NormalizationErrorCode(Enum):
    """Error codes for query normalization failures."""
    INVALID_UTF8 = "QNC_ENCODING_001"
    NULL_BYTE_DETECTED = "QNC_ENCODING_002"
    INVALID_CONTROL_SEQUENCE = "QNC_ENCODING_003"
    EMPTY_QUERY = "QNC_VALIDATION_001"


class WhitespaceNormalizationMode(Enum):
    """Whitespace normalization strategies."""
    TRIM_ALL = "TRIM_ALL"  # Strip leading/trailing, collapse internal spaces
    PRESERVE_INTERNAL = "PRESERVE_INTERNAL"  # Keep all internal whitespace


class QueryNormalizer:
    """Normalizes queries to canonical UTF-8/Unicode representation."""
    
    # Control characters to reject (0x00-0x08, 0x0B-0x0C, 0x0E-0x1F, 0x7F, 0x80-0x9F)
    FORBIDDEN_CONTROL_CHARS = (
        list(range(0x00, 0x09)) +  # 0x00-0x08
        list(range(0x0B, 0x0D)) +  # 0x0B-0x0C
        list(range(0x0E, 0x20)) +  # 0x0E-0x1F
        [0x7F] +  # DEL
        list(range(0x80, 0xA0))  # C1 controls
    )
    
    @staticmethod
    def decode_utf8(raw_bytes: bytes) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Decode raw bytes as UTF-8.
        Returns (success, decoded_string, error_code).
        """
        if not raw_bytes:
            return False, None, NormalizationErrorCode.EMPTY_QUERY.value
        
        try:
            decoded = raw_bytes.decode('utf-8')
            return True, decoded, None
        except UnicodeDecodeError:
            return False, None, NormalizationErrorCode.INVALID_UTF8.value
    
    @staticmethod
    def validate_no_null_bytes(text: str) -> Tuple[bool, Optional[str]]:
        """
        Check for null bytes in decoded string.
        Returns (success, error_code).
        """
        if '\x00' in text:
            return False, NormalizationErrorCode.NULL_BYTE_DETECTED.value
        return True, None
    
    @staticmethod
    def validate_no_control_sequences(text: str) -> Tuple[bool, Optional[str]]:
        """
        Check for forbidden control sequences.
        Returns (success, error_code).
        """
        for char in text:
            if ord(char) in QueryNormalizer.FORBIDDEN_CONTROL_CHARS:
                return False, NormalizationErrorCode.INVALID_CONTROL_SEQUENCE.value
        return True, None
    
    @staticmethod
    def normalize_unicode_nfc(text: str) -> str:
        """Apply Unicode NFC normalization."""
        return unicodedata.normalize('NFC', text)
    
    @staticmethod
    def normalize_whitespace(text: str, mode: WhitespaceNormalizationMode = WhitespaceNormalizationMode.TRIM_ALL) -> str:
        """
        Normalize whitespace according to mode.
        
        TRIM_ALL: Strip leading/trailing, collapse multiple internal spaces to single space
        PRESERVE_INTERNAL: Strip leading/trailing only, preserve all internal whitespace
        """
        if mode == WhitespaceNormalizationMode.TRIM_ALL:
            # Strip leading/trailing
            text = text.strip()
            # Collapse multiple spaces to single space, but preserve newlines and tabs
            lines = text.split('\n')
            normalized_lines = []
            for line in lines:
                # Collapse multiple spaces within the line
                normalized_line = ' '.join(line.split())
                normalized_lines.append(normalized_line)
            return '\n'.join(normalized_lines)
        else:  # PRESERVE_INTERNAL
            return text.strip()
    
    @staticmethod
    def normalize_query(
        raw_query: bytes,
        whitespace_mode: WhitespaceNormalizationMode = WhitespaceNormalizationMode.TRIM_ALL
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Perform full query normalization pipeline.
        Returns (success, normalized_query, error_code).
        """
        # Step 1: Decode UTF-8
        success, decoded, error = QueryNormalizer.decode_utf8(raw_query)
        if not success:
            return False, None, error
        
        # Step 2: Check for null bytes
        success, error = QueryNormalizer.validate_no_null_bytes(decoded)
        if not success:
            return False, None, error
        
        # Step 3: Check for invalid control sequences
        success, error = QueryNormalizer.validate_no_control_sequences(decoded)
        if not success:
            return False, None, error
        
        # Step 4: Normalize Unicode to NFC
        normalized_unicode = QueryNormalizer.normalize_unicode_nfc(decoded)
        
        # Step 5: Normalize whitespace
        normalized_ws = QueryNormalizer.normalize_whitespace(normalized_unicode, whitespace_mode)
        
        # Step 6: Final validation - ensure not empty after normalization
        if not normalized_ws:
            return False, None, NormalizationErrorCode.EMPTY_QUERY.value
        
        return True, normalized_ws, None


class QueryNormalizerValidator:
    """Validates normalized query results."""
    
    @staticmethod
    def validate_normalized_query(normalized: str) -> bool:
        """Validate normalized query is well-formed."""
        if not isinstance(normalized, str):
            return False
        if not normalized:
            return False
        if '\x00' in normalized:
            return False
        # Check no forbidden control chars
        for char in normalized:
            if ord(char) in QueryNormalizer.FORBIDDEN_CONTROL_CHARS:
                return False
        return True
    
    @staticmethod
    def validate_nfc_normalization(text: str) -> bool:
        """Verify text is NFC normalized."""
        nfc_form = unicodedata.normalize('NFC', text)
        return text == nfc_form
    
    @staticmethod
    def validate_whitespace_trimmed(text: str) -> bool:
        """Verify text is leading/trailing trimmed."""
        return text == text.strip()
    
    @staticmethod
    def validate_single_space_collapsing(text: str) -> bool:
        """Verify multiple spaces are collapsed to single space (but preserve structure)."""
        # Check for multiple consecutive spaces
        return '  ' not in text.replace('\n\n', '\n').replace('\t\t', '\t')
