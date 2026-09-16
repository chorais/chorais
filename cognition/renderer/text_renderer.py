"""
Module for CEIT-1.2: Text Mode Renderer implementation scaffolding.
This module provides the structural skeleton for the deterministic
rendering of CIC 1.0 into a provider-compatible text prompt (System/User/Assistant).
"""

import json


def render_text_mode(cic_data: dict) -> str:
    """
    Deterministically render the CIC 1.0 dictionary into a text-mode provider input prompt.

    This function MUST:
    - Produce a deterministic text prompt
    - Include persona JSON embedded in the System block
    - Include the CIC query in the User block
    - Omit empty optional fields
    - NOT include execution-layer fields (trace_hash, timestamp)
    - NOT include CRC output fields (answer, risk, confidence, etc.)
    - NOT include provider metadata
    - Maintain deterministic whitespace and newline structure
    """
    # 1. Extract required components from CIC
    query = cic_data.get("query", "")
    persona_orig = cic_data.get("persona", {})

    # 2. Process Persona (Prune empty style, constraints, weights)
    persona = {}
    if persona_orig:
        # Identity fields
        for key in ["id", "revision", "cognition"]:
            if key in persona_orig and persona_orig[key]:
                persona[key] = persona_orig[key]

        # Optional components (prune if empty)
        for opt in ["style", "constraints", "weights"]:
            val = persona_orig.get(opt)
            if val:  # Checks for not None and not empty (dict/list/str)
                persona[opt] = val

    # 3. Serialize Persona to JSON with deterministic settings
    persona_json = json.dumps(persona, sort_keys=True, separators=(",", ":"))

    # 4. Construct the Blocks
    # System Block: "System:\n<persona_json>" (No trailing newline after JSON per instructions)
    system_block = f"System:\n{persona_json}"

    # User Block: "User:\n<query>"
    user_block = f"User:\n{query.strip()}"

    # Assistant Block: "Assistant:"
    assistant_block = "Assistant:"

    # 5. Assemble the Prompt
    # We separate blocks using a newline.
    # System block ends without a trailing newline, so we add it before User starts.
    prompt = f"{system_block}\n{user_block}\n{assistant_block}\n"

    return prompt
