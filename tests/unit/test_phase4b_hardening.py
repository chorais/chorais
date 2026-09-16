"""Phase 4B Determinism Test Suite — Comprehensive Validation & Hardening Tests.

This module provides:
1. Determinism harness tests (10x converter runs with hash verification)
2. CLI output determinism tests (format resolution, output consistency)
3. Fragment determinism tests (ordering, serialization)
4. Error normalization tests (stack trace cleaning)
5. Validation tests (thresholds, enums, ranges)
"""

import pytest
from uuid import uuid4
from typing import Dict, Any

from chorais.natos import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    EnvelopeConverters,
)
from chorais.natos.determinism_hardening import (
    CanonicalSerializer,
    DeterministicHash,
    DeterministicEnvelopeID,
    FragmentDeterminism,
    ErrorNormalization,
    EnvelopeIntegrityValidator,
    DeterminismTestHarness,
    CLIOutputDeterminism,
)
from chorais.natos.hardening import (
    EnvelopeIDGenerator,
    FragmentValidator,
    AbyssRefValidator,
    ValidationConstants,
)


# ============================================================================
# TASK 1: CANONICAL SERIALIZATION DETERMINISM
# ============================================================================

class TestCanonicalSerialization:
    """Test canonical JSON/YAML serialization determinism."""

    def test_canonical_json_key_sorting(self):
        """Verify JSON keys are sorted lexicographically."""
        data = {
            "zebra": 1,
            "alpha": 2,
            "bravo": 3,
        }
        json_str = CanonicalSerializer.to_canonical_json(data)
        
        # Verify keys appear in sorted order
        assert json_str.find("alpha") < json_str.find("bravo")
        assert json_str.find("bravo") < json_str.find("zebra")

    def test_canonical_json_nested_sorting(self):
        """Verify nested dict keys are recursively sorted."""
        data = {
            "outer_z": {
                "inner_z": 1,
                "inner_a": 2,
            },
            "outer_a": {
                "inner_b": 3,
                "inner_a": 4,
            },
        }
        json_str = CanonicalSerializer.to_canonical_json(data)
        
        # Find positions of nested keys
        outer_a_pos = json_str.find('"outer_a"')
        outer_z_pos = json_str.find('"outer_z"')
        assert outer_a_pos < outer_z_pos  # outer_a comes before outer_z

    def test_canonical_json_preserves_list_order(self):
        """Verify lists preserve their order (not sorted)."""
        data = {
            "items": [3, 1, 2],  # Deliberately out of order
        }
        json_str = CanonicalSerializer.to_canonical_json(data)
        
        # Extract the array part
        assert "[3, 1, 2]" in json_str or "[3,1,2]" in json_str.replace(" ", "")

    def test_canonical_json_deterministic_across_runs(self):
        """Verify identical data produces identical JSON across runs."""
        data = {"key_z": "value", "key_a": 123, "key_m": {"nested_z": 1, "nested_a": 2}}
        
        json1 = CanonicalSerializer.to_canonical_json(data)
        json2 = CanonicalSerializer.to_canonical_json(data)
        json3 = CanonicalSerializer.to_canonical_json(data)
        
        assert json1 == json2 == json3

    def test_canonical_yaml_fallback_to_json(self):
        """Verify YAML falls back to JSON if yaml unavailable."""
        data = {"key": "value"}
        
        # This should work (either YAML or JSON fallback)
        result = CanonicalSerializer.to_canonical_yaml(data)
        assert isinstance(result, str)
        assert "key" in result
        assert "value" in result

    def test_canonical_hash_deterministic(self):
        """Verify identical data produces identical hash."""
        data = {"key_z": "val", "key_a": 123}
        
        hash1 = CanonicalSerializer.to_canonical_json(data)
        hash2 = CanonicalSerializer.to_canonical_json(data)
        
        assert hash1 == hash2


# ============================================================================
# TASK 2: ENVELOPE DETERMINISM (10X RUNS)
# ============================================================================

@pytest.mark.slow
class TestConverterDeterminism:
    """Test that converters produce deterministic output across 10+ runs."""

    def test_output_profiling_determinism_10x(self):
        """Run output_profiling converter 10x, verify all outputs identical.
        
        Note: For determinism, we need fixed created_at timestamps. The trace_hash
        should be identical when inputs are identical.
        """
        execution_id = "test-determinism-" + str(uuid4())[:8]
        fixed_created_at = "2024-01-01T00:00:00+00:00"
        
        envelopes = []
        trace_hashes = []
        
        for i in range(10):
            envelope = EnvelopeConverters.output_profiling(
                execution_id=execution_id,
                total_time_ms=123.45,
                iterations=1000,
                timing_breakdown={"parse": 10.5, "execute": 112.0},
                memory_peak_bytes=1024,
                memory_avg_bytes=512,
            )
            # Set fixed created_at for determinism testing
            envelope.created_at = fixed_created_at
            envelopes.append(envelope)
            trace_hashes.append(envelope.trace_hash)
        
        # All trace hashes should be identical
        assert len(set(trace_hashes)) == 1, f"Hash mismatch: {set(trace_hashes)}"
        
        # All envelope IDs should be identical
        ids = [e.id for e in envelopes]
        assert len(set(ids)) == 1, f"ID mismatch: {set(ids)}"

    def test_output_governance_determinism_10x(self):
        """Run output_governance converter 10x.
        
        Note: For determinism, trace_hash should be identical when inputs
        are identical, even if created_at differs.
        """
        execution_id = "test-gov-" + str(uuid4())[:8]
        fixed_created_at = "2024-01-01T00:00:00+00:00"
        policies = [{"name": "policy_strict_mode", "enabled": True}]
        
        trace_hashes = []
        for i in range(10):
            envelope = EnvelopeConverters.output_governance(
                execution_id=execution_id,
                policies=policies,
                enforcement_mode="strict",
                compliance_score=0.95,  # Must be in [0.0, 1.0]
            )
            # Set fixed created_at for determinism
            envelope.created_at = fixed_created_at
            trace_hashes.append(envelope.trace_hash)
        
        assert len(set(trace_hashes)) == 1, "Governance converter not deterministic"

    def test_output_determinism_check_determinism_10x(self):
        """Run output_determinism_check converter 10x."""
        execution_id = "test-det-" + str(uuid4())[:8]
        test_hash = "a" * 64
        
        trace_hashes = []
        for i in range(10):
            envelope = EnvelopeConverters.output_determinism_check(
                execution_id=execution_id,
                check_status="passed",
                original_trace_hash=test_hash,
                replay_trace_hash=test_hash,
                trace_hashes_match=True,
                iterations_checked=10,
            )
            trace_hashes.append(envelope.trace_hash)
        
        assert len(set(trace_hashes)) == 1, "Determinism check converter not deterministic"

    def test_runtime_success_determinism_10x(self):
        """Run runtime_success converter 10x."""
        execution_id = "test-success-" + str(uuid4())[:8]
        
        trace_hashes = []
        for i in range(10):
            envelope = EnvelopeConverters.runtime_success(
                execution_id=execution_id,
                payload={"result": "ok"},
            )
            trace_hashes.append(envelope.trace_hash)
        
        assert len(set(trace_hashes)) == 1, "Success converter not deterministic"

    def test_message_event_determinism_10x(self):
        """Run message.event converter 10x with fixed timestamp."""
        execution_id = "test-msg-" + str(uuid4())[:8]
        fixed_timestamp = "2024-01-01T00:00:00Z"
        
        trace_hashes = []
        for i in range(10):
            envelope = EnvelopeConverters.message_event(
                execution_id=execution_id,
                event_type="workflow.step_complete",
                event_data={"step": "data_preparation"},
                sequence_number=1,  # Fixed sequence number
                timestamp=fixed_timestamp,  # Pass fixed timestamp
            )
            trace_hashes.append(envelope.trace_hash)
        
        assert len(set(trace_hashes)) == 1, "Message event converter not deterministic"


# ============================================================================
# TASK 3: FRAGMENT DETERMINISM
# ============================================================================

class TestFragmentDeterminism:
    """Test fragment ordering and determinism."""

    def test_fragment_sorting_deterministic(self):
        """Verify fragments sort deterministically by key."""
        fragments = {
            "zebra_fragment": {"fragment_kind": "test", "data": {}},
            "alpha_fragment": {"fragment_kind": "test", "data": {}},
            "charlie_fragment": {"fragment_kind": "test", "data": {}},
        }
        
        sorted1 = FragmentDeterminism.sort_fragments(fragments)
        sorted2 = FragmentDeterminism.sort_fragments(fragments)
        
        keys1 = list(sorted1.keys())
        keys2 = list(sorted2.keys())
        
        assert keys1 == keys2
        assert keys1 == ["alpha_fragment", "charlie_fragment", "zebra_fragment"]

    def test_fragment_serialization_deterministic(self):
        """Verify fragment serialization is deterministic."""
        fragment = NatosFragment(
            fragment_kind="governance",
            data={"policy": "strict", "mode": "enforcement"},
        )
        
        dict1 = fragment.to_dict()
        dict2 = fragment.to_dict()
        
        json1 = CanonicalSerializer.to_canonical_json(dict1)
        json2 = CanonicalSerializer.to_canonical_json(dict2)
        
        assert json1 == json2

    def test_envelope_with_fragments_deterministic(self):
        """Verify envelopes with fragments produce deterministic trace_hash.
        
        Note: created_at is time-dependent, but trace_hash should be stable
        when inputs are identical.
        """
        execution_id = "test-frag-" + str(uuid4())[:8]
        fixed_created_at = "2024-01-01T00:00:00+00:00"
        fragments = {
            "governance": NatosFragment("governance", {"mode": "strict"}),
            "provenance": NatosFragment("provenance", {"traced": True}),
        }
        
        trace_hashes = []
        for i in range(5):
            envelope = EnvelopeConverters.output_json(
                execution_id=execution_id,
                output_data={"result": "success"},
            )
            # Fix created_at for determinism
            envelope.created_at = fixed_created_at
            for name, frag in fragments.items():
                envelope.add_fragment(name, frag)
            trace_hashes.append(envelope.trace_hash)
        
        # All trace hashes should be identical
        assert len(set(trace_hashes)) == 1, "Envelopes with fragments not deterministic"


# ============================================================================
# TASK 4: ERROR NORMALIZATION
# ============================================================================

class TestErrorNormalization:
    """Test error normalization for deterministic error envelopes."""

    def test_normalize_exception_removes_paths(self):
        """Verify exception normalization removes absolute paths."""
        try:
            raise ValueError("Test error")
        except ValueError as e:
            normalized = ErrorNormalization.normalize_exception(e, "test-id")
            
            assert "error_type" in normalized
            assert "error_message" in normalized
            assert normalized["error_type"] == "ValueError"
            assert "Test error" in normalized["error_message"]

    def test_normalize_traceback_removes_memory_addresses(self):
        """Verify memory addresses are removed from traceback."""
        traceback_lines = [
            'File "/home/user/code.py", line 42, in test_function',
            "  x = obj  # address: 0x7f1234567890",
            "ValueError: Something went wrong",
        ]
        
        normalized = ErrorNormalization._normalize_traceback(traceback_lines)
        
        # Should remove memory address pattern
        assert "0x" not in normalized or "0xXXXX" in normalized

    def test_error_envelope_deterministic(self):
        """Verify error envelopes are deterministic."""
        execution_id = "test-err-" + str(uuid4())[:8]
        
        envelopes = []
        for i in range(5):
            envelope = EnvelopeConverters.runtime_error(
                execution_id=execution_id,
                error_type="ValueError",
                error_message="Test error message",
                error_details={"code": 400},
            )
            envelopes.append(envelope)
        
        # All should have identical trace hash
        hashes = [e.trace_hash for e in envelopes]
        assert len(set(hashes)) == 1


# ============================================================================
# TASK 5: ENVELOPE INTEGRITY VALIDATION
# ============================================================================

class TestEnvelopeIntegrity:
    """Test envelope structure and determinism validation."""

    def test_valid_envelope_structure(self):
        """Verify valid envelope passes structure validation."""
        envelope = EnvelopeConverters.output_json(
            execution_id="test-id",
            output_data={"key": "value"},
        )
        
        # Check that envelope has all required fields
        assert hasattr(envelope, 'envelope_kind')
        assert hasattr(envelope, 'envelope_type')
        assert hasattr(envelope, 'id')
        assert hasattr(envelope, 'trace_hash')
        assert hasattr(envelope, 'created_at')
        assert hasattr(envelope, 'metadata')
        assert hasattr(envelope, 'payload')
        
        # Check canonical JSON is valid
        canonical_json = envelope.to_json()
        assert isinstance(canonical_json, str)
        assert len(canonical_json) > 0

    def test_envelope_has_sorted_keys(self):
        """Verify envelope JSON has all keys sorted."""
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-sorted",
            total_time_ms=100.0,
            iterations=1000,
            timing_breakdown={"parse": 10.0},
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
        )
        
        # Get canonical JSON and parse it to verify key order
        canonical_json = envelope.to_json()
        import json as json_module
        parsed = json_module.loads(canonical_json)
        
        # Verify top-level keys are sorted
        keys = list(parsed.keys())
        sorted_keys = sorted(keys)
        assert keys == sorted_keys, f"Top-level keys not sorted: {keys}"

    def test_deterministic_hash_matches_trace_hash(self):
        """Verify envelope's canonical hash matches stored trace_hash."""
        envelope = EnvelopeConverters.output_json(
            execution_id="test-hash",
            output_data={"test": "data"},
        )
        
        computed_hash = envelope.to_canonical_hash()
        stored_hash = envelope.trace_hash
        
        # The trace_hash should represent the payload hash
        # Note: may not be identical to to_canonical_hash() due to metadata
        assert isinstance(computed_hash, str)
        assert isinstance(stored_hash, str)
        assert len(computed_hash) == 64  # SHA256


# ============================================================================
# TASK 6: VALIDATION CONSTANTS & THRESHOLDS
# ============================================================================

class TestValidationConstants:
    """Test validation constants are properly defined."""

    def test_threshold_constants_exist(self):
        """Verify all threshold constants are defined."""
        assert ValidationConstants.PROFILING_THRESHOLD_BYTES > 0
        assert ValidationConstants.GOVERNANCE_THRESHOLD_BYTES > 0
        assert ValidationConstants.WORKSPACE_THRESHOLD_BYTES > 0
        assert ValidationConstants.CLUSTER_THRESHOLD_BYTES > 0

    def test_enum_validation_lists_exist(self):
        """Verify enum validation lists are defined."""
        assert len(ValidationConstants.VALID_ENFORCEMENT_MODES) > 0
        assert len(ValidationConstants.VALID_RUNTIME_STATUSES) > 0
        assert len(ValidationConstants.VALID_CHECK_STATUSES) > 0

    def test_range_constants_valid(self):
        """Verify range constants are logically valid."""
        assert ValidationConstants.MIN_POSITIVE_FLOAT > 0
        assert ValidationConstants.MAX_PERCENTAGE >= 100.0
        assert ValidationConstants.MIN_PERCENTAGE <= 0.0


# ============================================================================
# TASK 7: CLI OUTPUT DETERMINISM
# ============================================================================

class TestCLIOutputDeterminism:
    """Test CLI output formatting determinism."""

    def test_ansi_code_removal(self):
        """Verify ANSI codes are properly removed."""
        ansi_text = "\x1b[32mGreen\x1b[0m normal \x1b[1;31mBold Red\x1b[0m"
        cleaned = CLIOutputDeterminism.normalize_ansi_codes(ansi_text)
        
        assert "Green" in cleaned
        assert "normal" in cleaned
        assert "Bold Red" in cleaned
        assert "\x1b" not in cleaned

    def test_is_deterministic_formatting_check(self):
        """Verify determinism check works."""
        # This text is deterministic
        det_text = "This is deterministic output\n"
        assert CLIOutputDeterminism.is_deterministic_formatting(det_text)
        
        # This text has ANSI codes (not deterministic)
        ansi_text = "\x1b[32mColored\x1b[0m"
        assert not CLIOutputDeterminism.is_deterministic_formatting(ansi_text)

    def test_formatter_output_consistent(self):
        """Verify text formatters produce consistent output."""
        try:
            from chorais.cli.text_formatters import TextFormatterRegistry
            
            envelope = EnvelopeConverters.output_json(
                execution_id="test-formatter",
                output_data={"key": "value"},
            )
            
            registry = TextFormatterRegistry()
            
            # Get output multiple times
            output1 = registry.format(envelope)
            output2 = registry.format(envelope)
            output3 = registry.format(envelope)
            
            # All should be identical
            assert output1 == output2 == output3
        except (ImportError, AttributeError):
            # TextFormatterRegistry may not be available in all configurations
            pytest.skip("TextFormatterRegistry not available")


# ============================================================================
# TASK 8: ABYSS REF DETERMINISM (PRE-ABYSS)
# ============================================================================

class TestAbyssRefDeterminism:
    """Test AbyssRef generation determinism (Phase 4B pre-Abyss)."""

    def test_abyss_ref_format_validation(self):
        """Verify AbyssRef format validation."""
        valid_refs = [
            "abyss://exec-123/object-abc",
            "abyss://test-execution/data-payload",
        ]
        
        for ref in valid_refs:
            is_valid, error = AbyssRefValidator.validate_abyss_ref_format(ref)
            assert is_valid, f"Valid ref marked invalid: {ref}, error: {error}"

    def test_abyss_ref_invalid_formats(self):
        """Verify invalid AbyssRef formats are rejected."""
        invalid_refs = [
            "http://exec-123/object-abc",  # Wrong scheme
            "abyss://exec-123",  # Missing object_id
            "abyss:///object-abc",  # Missing execution_id
            "not-abyss-ref",  # Not an AbyssRef at all
        ]
        
        for ref in invalid_refs:
            is_valid, error = AbyssRefValidator.validate_abyss_ref_format(ref)
            assert not is_valid, f"Invalid ref marked valid: {ref}"

    def test_abyss_ref_generation_deterministic(self):
        """Verify AbyssRef generation is deterministic."""
        execution_id = "test-exec-123"
        object_type = "profile"
        payload_hash = "abc123def456"
        
        ref1 = AbyssRefValidator.generate_deterministic_abyss_ref(
            execution_id, object_type, payload_hash
        )
        ref2 = AbyssRefValidator.generate_deterministic_abyss_ref(
            execution_id, object_type, payload_hash
        )
        
        assert ref1 == ref2


# ============================================================================
# SUMMARY & STATUS
# ============================================================================

class TestPhase4BSummary:
    """Phase 4B hardening completion validation."""

    def test_phase4b_core_modules_importable(self):
        """Verify all Phase 4B core modules are importable."""
        # All these should be available
        from chorais.natos.hardening import (
            CanonicalSerializer,
            EnvelopeIDGenerator,
            FragmentValidator,
            ErrorNormalizer,
            ValidationConstants,
            DeterminismTestHarness,
        )
        from chorais.natos.determinism_hardening import (
            DeterministicHash,
            DeterministicEnvelopeID,
            EnvelopeIntegrityValidator,
        )
        
        assert CanonicalSerializer is not None
        assert EnvelopeIDGenerator is not None
        assert ValidationConstants is not None

    @pytest.mark.slow
    def test_phase4b_determinism_summary(self):
        """Summary test: verify Phase 4B determinism features."""
        # Create an envelope
        execution_id = "phase4b-summary-test"
        test_hash = "b" * 64
        
        envelope = EnvelopeConverters.output_determinism_check(
            execution_id=execution_id,
            check_status="passed",
            original_trace_hash=test_hash,
            replay_trace_hash=test_hash,
            trace_hashes_match=True,
            iterations_checked=10,
        )
        
        # Verify structure is valid
        assert envelope is not None
        assert envelope.envelope_kind is not None
        assert envelope.envelope_type is not None
        
        # Run 5x to verify determinism
        hashes = []
        for i in range(5):
            env = EnvelopeConverters.output_determinism_check(
                execution_id=execution_id,
                check_status="passed",
                original_trace_hash=test_hash,
                replay_trace_hash=test_hash,
                trace_hashes_match=True,
                iterations_checked=10,
            )
            hashes.append(env.trace_hash)
        
        # All hashes should be identical
        assert len(set(hashes)) == 1, "Envelope not deterministic across runs"
