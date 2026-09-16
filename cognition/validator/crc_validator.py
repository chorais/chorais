"""
Module for CEIT-1.3: CRC Schema Validator implementation scaffolding.
This module provides the structural skeleton for validating Cognitive Response Contract (CRC) 1.0 payloads.
"""

import json


def validate_crc(response: dict) -> dict:
    """
    Validates a provider response dictionary against the CRC 1.0 schema and constraints.

    This function MUST:
    - Return a deterministic result structure: {"valid": bool, "errors": list}
    - Ensure no structural or type violations exist in the payload
    - Identify any presence of forbidden fields (CIC or Execution-layer)
    - Enforce strictness on required vs. optional field presence
    """
    errors = []

    # Define schema definitions
    required_fields = {
        "version": str,
        "persona": dict,
        "answer": str,
        "risk": (int, float),
        "confidence": (int, float),
    }

    optional_fields = {"citations": list, "tools_used": list, "dissent": str}

    # All allowed keys in the CRC payload
    allowed_keys = set(required_fields.keys()) | set(optional_fields.keys())

    # 1. Check for forbidden or extra top-level fields
    for key in response:
        if key not in allowed_keys:
            errors.append(f"Forbidden or unknown field detected: {key}")

    # 2. Validate required fields presence and type
    for field, expected_type in required_fields.items():
        if field not in response:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(response[field], expected_type):
            errors.append(
                f"Incorrect type for required field '{field}': expected {expected_type}, got {type(response[field])}"
            )

    # 3. Validate optional fields if present and their types
    for field, expected_type in optional_fields.items():
        if field in response:
            val = response[field]
            if not isinstance(val, expected_type):
                errors.append(
                    f"Incorrect type for optional field '{field}': expected {expected_type}, got {type(val)}"
                )

            # Specific structural checks for lists (must contain strings)
            if expected_type is list and val:  # if list is not empty
                for item in val:
                    if not isinstance(item, str):
                        errors.append(
                            f"Incorrect type in '{field}' list: items must be un-typed string, got {type(item)}"
                        )

    # 4. Final result construction (sorted errors for determinism)
    return {"valid": len(errors) == 0, "errors": sorted(list(set(errors)))}
