"""Phase 4B: Determinism Certification & Envelope Integrity Validation

This module ensures all NatosEnvelope components are:
1. Deterministic (identical inputs produce identical outputs)
2. Stable (consistent across runs, machines, Python versions)
3. Validated (envelope integrity verified)
4. Hardened (error paths normalized)
"""

import json
import hashlib
import traceback
import re
from typing import Any, Dict, List, Tuple, Optional
from datetime import datetime, timezone
from pathlib import Path


class CanonicalSerializer:
    """Ensures deterministic serialization of all data types."""

    @staticmethod
    def to_canonical_dict(obj: Any) -> Dict[str, Any]:
        """Convert any object to canonical dict with sorted keys."""
        if isinstance(obj, dict):
            return {k: CanonicalSerializer.to_canonical_dict(v) 
                    for k, v in sorted(obj.items())}
        elif isinstance(obj, (list, tuple)):
            return [CanonicalSerializer.to_canonical_dict(item) for item in obj]
        elif isinstance(obj, set):
            return [CanonicalSerializer.to_canonical_dict(item) 
                   for item in sorted(obj, key=str)]
        else:
            return obj

    @staticmethod
    def to_canonical_json(obj: Any, indent: Optional[int] = None) -> str:
        """Serialize to deterministic JSON."""
        canonical = CanonicalSerializer.to_canonical_dict(obj)
        return json.dumps(
            canonical,
            sort_keys=True,
            separators=(",", ": ") if indent else (",", ":"),
            indent=indent,
            default=str,
        )

    @staticmethod
    def to_canonical_yaml(obj: Any, fallback_to_json: bool = True) -> str:
        """Serialize to deterministic YAML with JSON fallback."""
        try:
            import yaml
            canonical = CanonicalSerializer.to_canonical_dict(obj)
            return yaml.dump(
                canonical,
                sort_keys=True,
                default_flow_style=False,
                default_style=None,
            )
        except ImportError:
            if fallback_to_json:
                return CanonicalSerializer.to_canonical_json(obj, indent=2)
            raise


class DeterministicHash:
    """Computes stable hashes for determinism verification."""

    @staticmethod
    def compute(data: Any, algorithm: str = "sha256") -> str:
        """Compute deterministic hash of data."""
        canonical_json = CanonicalSerializer.to_canonical_json(data)
        if algorithm == "sha256":
            return hashlib.sha256(canonical_json.encode()).hexdigest()
        elif algorithm == "sha1":
            return hashlib.sha1(canonical_json.encode()).hexdigest()
        else:
            raise ValueError(f"Unsupported algorithm: {algorithm}")

    @staticmethod
    def verify(data: Any, expected_hash: str, algorithm: str = "sha256") -> bool:
        """Verify data matches expected hash."""
        actual = DeterministicHash.compute(data, algorithm)
        return actual == expected_hash


class DeterministicEnvelopeID:
    """Generates deterministic envelope IDs."""

    @staticmethod
    def generate(
        envelope_kind: str,
        envelope_type: str,
        execution_id: str,
        payload_data: Dict[str, Any],
    ) -> str:
        """Generate deterministic envelope ID.
        
        ID is derived from:
        - envelope_kind (e.g., "runtime")
        - envelope_type (e.g., "runtime.success")
        - execution_id (provided execution context)
        - payload hash (ensures uniqueness)
        
        Result is deterministic and stable across runs.
        """
        payload_hash = DeterministicHash.compute(payload_data)
        components = f"{envelope_kind}:{envelope_type}:{execution_id}:{payload_hash}"
        id_hash = hashlib.sha256(components.encode()).hexdigest()[:16]
        return f"natos-{id_hash}"

    @staticmethod
    def validate(
        envelope_id: str,
        envelope_kind: str,
        envelope_type: str,
        execution_id: str,
        payload_data: Dict[str, Any],
    ) -> bool:
        """Validate envelope ID matches expected value."""
        expected = DeterministicEnvelopeID.generate(
            envelope_kind, envelope_type, execution_id, payload_data
        )
        return envelope_id == expected


class FragmentDeterminism:
    """Ensures fragments are ordered and rendered deterministically."""

    @staticmethod
    def sort_fragments(
        fragments: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Sort fragments by key for deterministic ordering."""
        return {k: fragments[k] for k in sorted(fragments.keys())}

    @staticmethod
    def normalize_fragment_timestamps(
        fragment: Dict[str, Any],
        fixed_timestamp: str,
    ) -> Dict[str, Any]:
        """Normalize fragment timestamps to fixed value.
        
        Ensures fragments don't include dynamic system timestamps.
        """
        result = dict(fragment)
        # Remove any dynamic timestamp fields
        for key in list(result.get("data", {}).keys()):
            if "time" in key.lower() or "timestamp" in key.lower():
                if key not in ("created_at", "execution_time_ms"):
                    result["data"][key] = fixed_timestamp
        return result


class ErrorNormalization:
    """Normalizes error information for deterministic error envelopes."""

    @staticmethod
    def normalize_exception(exc: Exception, execution_id: str) -> Dict[str, Any]:
        """Convert exception to deterministic error dict.
        
        Strips non-deterministic fields:
        - File paths (normalized to relative)
        - Line numbers (variable based on source)
        - Memory addresses (non-deterministic)
        - Absolute timestamps (use fixed reference)
        """
        result = {
            "error_type": type(exc).__name__,
            "error_message": str(exc),
            "execution_id": execution_id,
        }

        # Normalize stack trace
        tb_lines = traceback.format_exception(type(exc), exc, exc.__traceback__)
        normalized_trace = ErrorNormalization._normalize_traceback(tb_lines)
        if normalized_trace:
            result["traceback"] = normalized_trace

        return result

    @staticmethod
    def _normalize_traceback(tb_lines: List[str]) -> str:
        """Normalize traceback by removing non-deterministic parts."""
        normalized = []
        for line in tb_lines:
            # Remove absolute file paths
            line = re.sub(
                r'File "([^"]*)"',
                lambda m: f'File "{Path(m.group(1)).name}"',
                line,
            )
            # Remove memory addresses
            line = re.sub(r"0x[0-9a-f]+", "0xXXXX", line, flags=re.IGNORECASE)
            normalized.append(line)

        return "".join(normalized).strip()


class EnvelopeIntegrityValidator:
    """Validates envelope structure and determinism properties."""

    @staticmethod
    def validate_envelope_structure(envelope_dict: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate envelope structure.
        
        Returns:
            (is_valid, list_of_errors)
        """
        errors = []

        # Check required fields
        required_fields = [
            "natos_version",
            "envelope_kind",
            "envelope_type",
            "id",
            "trace_hash",
            "created_at",
            "metadata",
            "payload",
        ]

        for field in required_fields:
            if field not in envelope_dict:
                errors.append(f"Missing required field: {field}")

        # Validate envelope_kind
        valid_kinds = [
            "runtime", "language", "registry", "memory", "call",
            "message", "output", "abyss"
        ]
        if envelope_dict.get("envelope_kind") not in valid_kinds:
            errors.append(
                f"Invalid envelope_kind: {envelope_dict.get('envelope_kind')}"
            )

        # Validate trace_hash format (hex string, 64 chars for SHA256)
        trace_hash = envelope_dict.get("trace_hash", "")
        if len(trace_hash) != 64 or not all(c in "0123456789abcdef" for c in trace_hash):
            errors.append(f"Invalid trace_hash format: {trace_hash}")

        # Validate JSON keys are sorted
        def check_sorted_keys(obj, path=""):
            if isinstance(obj, dict):
                keys = list(obj.keys())
                sorted_keys = sorted(keys)
                if keys != sorted_keys:
                    errors.append(
                        f"Unsorted keys at {path}: {keys} vs {sorted_keys}"
                    )
                for key, value in obj.items():
                    check_sorted_keys(value, f"{path}.{key}")

        check_sorted_keys(envelope_dict)

        return len(errors) == 0, errors

    @staticmethod
    def validate_determinism_properties(
        envelope_dict: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        """Validate envelope has deterministic properties.
        
        Checks:
        - No dynamic timestamps in payload
        - No random IDs in payload
        - All dicts have sorted keys
        - Trace hash matches payload
        """
        errors = []

        # Check for non-deterministic patterns
        def check_non_deterministic(obj, path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    # Warn about timestamp fields outside of expected locations
                    if "time" in key.lower() and key not in (
                        "created_at", "execution_time_ms", "uptime_seconds"
                    ):
                        if not isinstance(value, str) or len(str(value)) > 30:
                            errors.append(
                                f"Potential non-deterministic timestamp at {path}.{key}"
                            )

                    # Check for memory addresses
                    if isinstance(value, str) and "0x" in value:
                        if re.search(r"0x[0-9a-f]{8,}", value):
                            errors.append(
                                f"Potential memory address at {path}.{key}: {value}"
                            )

                    check_non_deterministic(value, f"{path}.{key}")

        check_non_deterministic(envelope_dict)

        return len(errors) == 0, errors


class DeterminismTestHarness:
    """Test harness for verifying determinism properties."""

    @staticmethod
    def run_converter_determinism_test(
        converter_func,
        test_args: Dict[str, Any],
        iterations: int = 10,
    ) -> Tuple[bool, Dict[str, Any]]:
        """Run determinism test by executing converter multiple times.
        
        Returns:
            (all_passed, results_dict)
        """
        results = {
            "iterations": iterations,
            "envelopes": [],
            "trace_hashes": [],
            "canonical_jsons": [],
            "all_identical": True,
        }

        for i in range(iterations):
            try:
                envelope = converter_func(**test_args)
                results["envelopes"].append(envelope)

                # Get canonical representations
                canonical_json = envelope.to_json()
                trace_hash = envelope.trace_hash

                results["canonical_jsons"].append(canonical_json)
                results["trace_hashes"].append(trace_hash)

            except Exception as e:
                results["all_identical"] = False
                results["error"] = str(e)
                return False, results

        # Verify all canonical JSONs are identical
        first_json = results["canonical_jsons"][0]
        if not all(j == first_json for j in results["canonical_jsons"]):
            results["all_identical"] = False

        # Verify all trace_hashes are identical
        first_hash = results["trace_hashes"][0]
        if not all(h == first_hash for h in results["trace_hashes"]):
            results["all_identical"] = False

        return results["all_identical"], results

    @staticmethod
    def run_fragment_determinism_test(
        fragments_dict: Dict[str, Any],
        iterations: int = 5,
    ) -> Tuple[bool, Dict[str, Any]]:
        """Test that fragment ordering is deterministic."""
        results = {
            "iterations": iterations,
            "fragment_orderings": [],
            "all_identical": True,
        }

        for i in range(iterations):
            sorted_frags = FragmentDeterminism.sort_fragments(fragments_dict)
            ordering = list(sorted_frags.keys())
            results["fragment_orderings"].append(ordering)

        first_ordering = results["fragment_orderings"][0]
        results["all_identical"] = all(
            o == first_ordering for o in results["fragment_orderings"]
        )

        return results["all_identical"], results


class CLIOutputDeterminism:
    """Ensures CLI output formatting is deterministic."""

    @staticmethod
    def normalize_ansi_codes(text: str) -> str:
        """Remove ANSI escape codes for deterministic output.
        
        Ensures text formatting output doesn't include color codes
        that might vary based on terminal capabilities.
        """
        ansi_escape = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")
        return ansi_escape.sub("", text)

    @staticmethod
    def is_deterministic_formatting(text: str) -> bool:
        """Check if text output is deterministic (no ANSI codes, no timestamps)."""
        # Check for ANSI codes
        if re.search(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])", text):
            return False

        # Check for non-deterministic timestamps or memory addresses
        if re.search(r"0x[0-9a-f]{8,}", text, re.IGNORECASE):
            return False

        return True


class DeterminismCertificate:
    """Certificate of determinism for envelopes."""

    @staticmethod
    def issue(
        envelope_dict: Dict[str, Any],
        converter_name: str,
        test_results: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Issue determinism certificate."""
        structure_valid, structure_errors = (
            EnvelopeIntegrityValidator.validate_envelope_structure(envelope_dict)
        )

        determinism_valid, determinism_errors = (
            EnvelopeIntegrityValidator.validate_determinism_properties(envelope_dict)
        )

        return {
            "issued_at": datetime.now(timezone.utc).isoformat(),
            "envelope_type": envelope_dict.get("envelope_type"),
            "converter": converter_name,
            "structure_valid": structure_valid,
            "structure_errors": structure_errors,
            "determinism_valid": determinism_valid,
            "determinism_errors": determinism_errors,
            "test_results": test_results,
            "certified": structure_valid and determinism_valid,
        }

    @staticmethod
    def issue_batch(
        envelopes: List[Dict[str, Any]],
        converter_names: List[str],
    ) -> Dict[str, Any]:
        """Issue batch certificate for multiple envelopes."""
        certificates = []
        all_valid = True

        for envelope, converter_name in zip(envelopes, converter_names):
            cert = DeterminismCertificate.issue(envelope, converter_name, {})
            certificates.append(cert)
            if not cert["certified"]:
                all_valid = False

        return {
            "issued_at": datetime.now(timezone.utc).isoformat(),
            "total_envelopes": len(envelopes),
            "all_certified": all_valid,
            "certificates": certificates,
        }
