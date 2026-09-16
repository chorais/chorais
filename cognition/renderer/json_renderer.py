"""
Module for CEIT-1.1: JSON Mode Renderer implementation scaffolding.
This module provides the structural skeleton for the deterministic
rendering of CIC 1.0 into a provider-compatible JSON envelope.
"""

import json


def render_json_mode(cic_data: dict) -> str:
    """
    Deterministically render the CIC 1.0 dictionary into a JSON provider input envelope.

    This function MUST:
    - Produce a deterministic JSON string
    - Include "expected_output_contract": "CRC-1.0"
    - Omit empty optional fields
    - NOT include execution-layer fields (trace_hash, timestamp)
    - NOT include CRC output fields (answer, risk, confidence, etc.)
    """
    # 1. Initialize envelope with required top-level fields from CIC
    envelope = {
        "version": cic_data.get("version"),
        "query": cic_data.get("query"),
        "expected_output_contract": "CRC-1.0",
    }

    # 2. Process Persona (Prune empty style, constraints, weights)
    persona = {}
    cic_persona = cic_data.get("persona", {})
    if cic_persona:
        # Start with required persona identity fields if they exist
        for key in ["id", "revision", "cognition"]:
            if key in cic_persona:
                persona[key] = cic_persona[key]

        # Add optional components only if they are non-empty
        for opt in ["style", "constraints", "weights"]:
            val = cic_persona.get(opt)
            if val:  # Checks for not None and not empty (dict/list/str)
                persona[opt] = val

        if persona:
            envelope["persona"] = persona

    # 3. Process Behaviour State (Prune extensions if empty)
    behaviour_state = {}
    cic_bs = cic_data.get("behaviour_state", {})
    if cic_bs:
        for key, val in cic_bs.items():
            if val:  # Only include non-empty/non-null fields
                behaviour_state[key] = val

        if behaviour_state:
            envelope["behaviour_state"] = behaviour_state

    # 4. Process Context (Omit if empty, specifically checking memory_items)
    context = cic_data.get("context")
    if context:
        # Check for meaningful content in context (e.g., memory_items)
        # Test 2 requirement: If context is effectively empty, omit it.
        has_memory = any(
            context.get(k)
            for k in ["memory_items", "conversation_turn", "session_id"]
            if context.get(k)
        )
        if has_memory:
            envelope["context"] = context

    # 5. Deterministic Serialization
    return json.dumps(envelope, sort_keys=True, separators=(",", ":"))
