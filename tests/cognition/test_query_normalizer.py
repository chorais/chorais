"""
Test suite for query_normalizer.py - QNC 1.0 query normalization.
"""

import pytest
import unicodedata

from cognition.query.query_normalizer import (
    QueryNormalizer, NormalizationErrorCode, WhitespaceNormalizationMode,
    QueryNormalizerValidator
)


class TestNormalizationErrorCode:
    """Test normalization error codes."""
    
    def test_error_codes_defined(self):
        assert NormalizationErrorCode.INVALID_UTF8.value == "QNC_ENCODING_001"
        assert NormalizationErrorCode.NULL_BYTE_DETECTED.value == "QNC_ENCODING_002"
        assert NormalizationErrorCode.INVALID_CONTROL_SEQUENCE.value == "QNC_ENCODING_003"
        assert NormalizationErrorCode.EMPTY_QUERY.value == "QNC_VALIDATION_001"


class TestQueryNormalizerUTF8:
    """Test UTF-8 decoding and validation."""
    
    def test_decode_utf8_valid(self):
        raw = b"Hello, World!"
        success, decoded, error = QueryNormalizer.decode_utf8(raw)
        assert success is True
        assert decoded == "Hello, World!"
        assert error is None
    
    def test_decode_utf8_valid_unicode(self):
        raw = "Café ☕".encode('utf-8')
        success, decoded, error = QueryNormalizer.decode_utf8(raw)
        assert success is True
        assert decoded == "Café ☕"
        assert error is None
    
    def test_decode_utf8_invalid(self):
        raw = b'\xff\xfe'  # Invalid UTF-8
        success, decoded, error = QueryNormalizer.decode_utf8(raw)
        assert success is False
        assert decoded is None
        assert error == NormalizationErrorCode.INVALID_UTF8.value
    
    def test_decode_utf8_empty(self):
        success, decoded, error = QueryNormalizer.decode_utf8(b'')
        assert success is False
        assert error == NormalizationErrorCode.EMPTY_QUERY.value


class TestQueryNormalizerNullBytes:
    """Test null byte detection."""
    
    def test_null_byte_detected(self):
        text = "Hello\x00World"
        success, error = QueryNormalizer.validate_no_null_bytes(text)
        assert success is False
        assert error == NormalizationErrorCode.NULL_BYTE_DETECTED.value
    
    def test_no_null_bytes(self):
        text = "Hello World"
        success, error = QueryNormalizer.validate_no_null_bytes(text)
        assert success is True
        assert error is None


class TestQueryNormalizerControlSequences:
    """Test control sequence validation."""
    
    def test_valid_text_no_control_chars(self):
        text = "Hello World 123 !@# $%&"
        success, error = QueryNormalizer.validate_no_control_sequences(text)
        assert success is True
        assert error is None
    
    def test_reject_null_character(self):
        text = "Hello\x00"
        success, error = QueryNormalizer.validate_no_control_sequences(text)
        # Null is in forbidden list
        assert success is False
        assert error == NormalizationErrorCode.INVALID_CONTROL_SEQUENCE.value
    
    def test_reject_bell_character(self):
        text = "Hello\x07"  # BEL
        success, error = QueryNormalizer.validate_no_control_sequences(text)
        assert success is False
    
    def test_reject_form_feed(self):
        text = "Hello\x0C"  # Form feed
        success, error = QueryNormalizer.validate_no_control_sequences(text)
        assert success is False
    
    def test_allow_tab_and_newline(self):
        text = "Hello\tWorld\nTest"  # Tab and newline are allowed
        success, error = QueryNormalizer.validate_no_control_sequences(text)
        assert success is True


class TestQueryNormalizerUnicode:
    """Test Unicode NFC normalization."""
    
    def test_unicode_nfc_normalization(self):
        # Decomposed form
        text_decomposed = "Café"  # é as separate character
        text_decomposed = unicodedata.normalize('NFD', text_decomposed)
        
        normalized = QueryNormalizer.normalize_unicode_nfc(text_decomposed)
        expected = "Café"  # NFC form
        
        assert normalized == expected
    
    def test_unicode_already_normalized(self):
        text = "Café"  # Already NFC
        normalized = QueryNormalizer.normalize_unicode_nfc(text)
        assert normalized == text
    
    def test_unicode_normalization_consistency(self):
        # Two different representations of the same text
        text1 = "Café"
        text2 = unicodedata.normalize('NFD', "Café")
        
        norm1 = QueryNormalizer.normalize_unicode_nfc(text1)
        norm2 = QueryNormalizer.normalize_unicode_nfc(text2)
        
        assert norm1 == norm2


class TestQueryNormalizerWhitespace:
    """Test whitespace normalization."""
    
    def test_trim_leading_trailing(self):
        text = "  Hello World  "
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.TRIM_ALL)
        assert normalized == "Hello World"
    
    def test_collapse_multiple_spaces(self):
        text = "Hello   World"
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.TRIM_ALL)
        assert normalized == "Hello World"
    
    def test_preserve_newlines(self):
        text = "Hello\nWorld\nTest"
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.TRIM_ALL)
        assert normalized == "Hello\nWorld\nTest"
    
    def test_preserve_tabs_in_lines(self):
        text = "Hello\tWorld"
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.TRIM_ALL)
        assert "Hello" in normalized
        assert "World" in normalized
    
    def test_preserve_internal_mode(self):
        text = "  Hello   World  "
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.PRESERVE_INTERNAL)
        assert normalized == "Hello   World"  # Internal spaces preserved
    
    def test_multiline_with_spaces(self):
        text = "  Line 1  \n  Line 2  "
        normalized = QueryNormalizer.normalize_whitespace(text, WhitespaceNormalizationMode.TRIM_ALL)
        lines = normalized.split('\n')
        assert lines[0] == "Line 1"
        assert lines[1] == "Line 2"


class TestQueryNormalizerComplete:
    """Test complete normalization pipeline."""
    
    def test_normalize_simple_query(self):
        query = b"  Hello World  "
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is True
        assert normalized == "Hello World"
        assert error is None
    
    def test_normalize_unicode_query(self):
        query = "Café ☕".encode('utf-8')
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is True
        assert "Café" in normalized
        assert error is None
    
    def test_normalize_fails_invalid_utf8(self):
        query = b'\xff\xfe'
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is False
        assert error == NormalizationErrorCode.INVALID_UTF8.value
    
    def test_normalize_fails_null_byte(self):
        query = b'Hello\x00World'
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is False
        assert error == NormalizationErrorCode.NULL_BYTE_DETECTED.value
    
    def test_normalize_multiline_query(self):
        query = b"  Question 1?\n  Question 2?  "
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is True
        assert "Question 1?" in normalized
        assert "Question 2?" in normalized
        assert error is None
    
    def test_normalize_empty_after_normalization(self):
        query = b"   \n   "
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is False
        assert error == NormalizationErrorCode.EMPTY_QUERY.value


class TestQueryNormalizerValidator:
    """Test normalization validator."""
    
    def test_validate_normalized_query_valid(self):
        normalized = "Hello World"
        assert QueryNormalizerValidator.validate_normalized_query(normalized) is True
    
    def test_validate_normalized_query_with_null(self):
        normalized = "Hello\x00World"
        assert QueryNormalizerValidator.validate_normalized_query(normalized) is False
    
    def test_validate_normalized_query_empty(self):
        assert QueryNormalizerValidator.validate_normalized_query("") is False
    
    def test_validate_nfc_normalization(self):
        text = "Café"  # NFC form
        assert QueryNormalizerValidator.validate_nfc_normalization(text) is True
        
        text_nfd = unicodedata.normalize('NFD', "Café")  # NFD form
        assert QueryNormalizerValidator.validate_nfc_normalization(text_nfd) is False
    
    def test_validate_whitespace_trimmed(self):
        assert QueryNormalizerValidator.validate_whitespace_trimmed("Hello") is True
        assert QueryNormalizerValidator.validate_whitespace_trimmed("  Hello  ") is False
    
    def test_validate_single_space_collapsing(self):
        assert QueryNormalizerValidator.validate_single_space_collapsing("Hello World") is True
        assert QueryNormalizerValidator.validate_single_space_collapsing("Hello  World") is False


@pytest.mark.slow
class TestQueryNormalizerIntegration:
    """Integration tests for complete normalization."""
    
    def test_normalize_complex_multilingual_query(self):
        query = "  Café café CAFÉ ☕ 🎯 test test   test  ".encode('utf-8')
        success, normalized, error = QueryNormalizer.normalize_query(query)
        assert success is True
        # Should preserve case and unicode
        assert "test" in normalized
        assert error is None
    
    def test_normalize_repeated_operations_consistent(self):
        query_bytes = b"  Hello   World  "
        
        success1, norm1, error1 = QueryNormalizer.normalize_query(query_bytes)
        assert success1 is True
        
        # Normalizing already-normalized should give consistent result
        success2, norm2, error2 = QueryNormalizer.normalize_query(norm1.encode('utf-8'))
        assert success2 is True
        assert norm1 == norm2
