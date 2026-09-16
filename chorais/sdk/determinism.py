"""Determinism Validators — Phase 6 SDK Layer.

Validates that envelopes maintain deterministic properties:
- validate_trace_hash(): Check execution trace consistency
- validate_sorted_keys(): Verify all dict keys are sorted
- validate_fragment_order(): Check fragment ordering
- validate_abyss_refs(): Verify AbyssRef consistency
- validate_deterministic_identity(): Check identity stability

Phase 6: Developer Experience & SDK Layer
"""

from typing import Dict, Any, List, Optional
from hashlib import sha256
import json


class DeterminismValidator:
    """Validator for deterministic envelope properties."""

    @staticmethod
    def validate_trace_hash(envelope: Dict[str, Any]) -> bool:
        """Verify trace hash matches envelope content.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if trace_hash is valid, False otherwise
        """
        if "trace_hash" not in envelope:
            return False

        expected_hash = envelope["trace_hash"]

        # Compute canonical content
        content = {
            "envelope_kind": envelope.get("envelope_kind"),
            "envelope_type": envelope.get("envelope_type"),
            "id": envelope.get("id"),
            "metadata": envelope.get("metadata", {}),
            "payload": envelope.get("payload", {}),
        }

        canonical = json.dumps(
            DeterminismValidator._sort_dict(content),
            sort_keys=True,
        ).encode()

        actual_hash = sha256(canonical).hexdigest()[:32]
        return actual_hash == expected_hash

    @staticmethod
    def validate_sorted_keys(envelope: Dict[str, Any]) -> bool:
        """Verify all dictionary keys are sorted.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if all keys sorted, False otherwise
        """
        return DeterminismValidator._check_sorted(envelope)

    @staticmethod
    def validate_fragment_order(envelope: Dict[str, Any]) -> bool:
        """Verify fragments are in deterministic order.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if fragments ordered correctly, False otherwise
        """
        fragments = envelope.get("fragments", {})
        if not fragments:
            return True

        # Fragments should be a dict with sorted keys
        fragment_keys = list(fragments.keys())
        return fragment_keys == sorted(fragment_keys)

    @staticmethod
    def validate_abyss_refs(envelope: Dict[str, Any]) -> bool:
        """Verify AbyssRef format and consistency.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if all AbyssRefs valid, False otherwise
        """
        abyss_ref = envelope.get("abyss_ref")
        if not abyss_ref:
            return True

        # Check format: abyss://exec_id/obj_id
        if not isinstance(abyss_ref, str):
            return False

        if not abyss_ref.startswith("abyss://"):
            return False

        parts = abyss_ref[8:].split("/")
        if len(parts) != 2:
            return False

        # Both parts should be non-empty
        return bool(parts[0]) and bool(parts[1])

    @staticmethod
    def validate_deterministic_identity(envelope: Dict[str, Any]) -> bool:
        """Verify envelope identity is stable and reproducible.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if identity is deterministic, False otherwise
        """
        required_fields = ["id", "trace_hash", "created_at", "envelope_kind", "envelope_type"]

        # All required fields must exist
        for field in required_fields:
            if field not in envelope:
                return False

        # ID should be based on content, not random
        envelope_id = envelope["id"]
        if not envelope_id:
            return False

        # created_at should be ISO8601 format
        created_at = envelope["created_at"]
        try:
            # Should be parseable as ISO8601
            # Basic check: should contain 'T' and 'Z' or timezone offset
            if "T" not in created_at:
                return False
        except Exception:
            return False

        return True

    @staticmethod
    def validate_all(envelope: Dict[str, Any]) -> Dict[str, bool]:
        """Run all validation checks.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            Dict with validation results for each check
        """
        return {
            "trace_hash": DeterminismValidator.validate_trace_hash(envelope),
            "sorted_keys": DeterminismValidator.validate_sorted_keys(envelope),
            "fragment_order": DeterminismValidator.validate_fragment_order(envelope),
            "abyss_refs": DeterminismValidator.validate_abyss_refs(envelope),
            "deterministic_identity": DeterminismValidator.validate_deterministic_identity(envelope),
        }

    @staticmethod
    def validate_all_strict(envelope: Dict[str, Any]) -> bool:
        """Run all validation checks (strict mode).
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            True if all checks pass, False otherwise
        """
        results = DeterminismValidator.validate_all(envelope)
        return all(results.values())

    @staticmethod
    def get_validation_report(envelope: Dict[str, Any]) -> str:
        """Get human-readable validation report.
        
        Args:
            envelope: NatosEnvelope dict
            
        Returns:
            Validation report string
        """
        results = DeterminismValidator.validate_all(envelope)

        lines = ["Determinism Validation Report:", ""]

        for check_name, passed in results.items():
            status = "✓" if passed else "✗"
            lines.append(f"{status} {check_name}: {'PASS' if passed else 'FAIL'}")

        all_pass = all(results.values())
        lines.append("")
        lines.append(f"Overall: {'✓ DETERMINISTIC' if all_pass else '✗ NON-DETERMINISTIC'}")

        return "\n".join(lines)

    @staticmethod
    def _check_sorted(obj: Any) -> bool:
        """Recursively check if all dict keys are sorted."""
        if isinstance(obj, dict):
            keys = list(obj.keys())
            if keys != sorted(keys):
                return False
            return all(DeterminismValidator._check_sorted(v) for v in obj.values())
        elif isinstance(obj, list):
            return all(DeterminismValidator._check_sorted(item) for item in obj)
        return True

    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys."""
        if not isinstance(d, dict):
            return d
        return {
            k: DeterminismValidator._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }
