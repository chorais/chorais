# Ticket CEIT‑1.1: JSON Mode Renderer 

## Ticket Summary
**Title**: Implement Canonical JSON Rendering Logic  
**Scope**: Transform CIC 1.0 into a deterministic JSON input envelope suitable for providers supporting `supports_json_input`. The renderer produces the *provider input*, not the CRC output.  
**Acceptance Criteria**:
- Produces valid JSON matching the canonical CIC→Provider Input schema.
- Includes `"expected_output_contract": "CRC-1.0"`.
- Omits all optional fields if empty.
- Does **not** include execution‑layer fields (`trace_hash`, `timestamp`).
- Deterministic: byte‑for‑byte identical output for identical CIC inputs.

## Implementation Plan
1. **Define Provider Input Schema**  
   - Required fields: `version`, `persona`, `behaviour_state`, `context`, `query`, `expected_output_contract`.  
   - Optional fields: none (renderer should not fabricate CRC fields).

2. **Input Mapping**  
   - Map CIC fields directly into the provider input envelope.  
   - Insert `"expected_output_contract": "CRC-1.0"`.

3. **Optional Field Handling**  
   - Remove any empty substructures from persona/style/constraints/weights if present.

4. **Serialization**  
   - Use deterministic JSON serialization:  
     `json.dumps(obj, sort_keys=True, separators=(',', ':'))`.

5. **Validation Tests**  
   - Ensure empty optional persona/style/weights fields are omitted.  
   - Ensure output is stable across repeated runs.

## Determinism Considerations
- Pure function: no timestamps, no randomness.  
- Sorted keys and stable separators.  
- No whitespace variance.

## Contract References
- `cognitive-input-contract.md`  
- `cognitive-response-contract.md` (for expected output contract declaration)

## Persona Routing
Engineer

## Handoff Instructions for Local Model Implementation
Implement:

```
render_json_mode(cic_data: dict) -> str
```

Requirements:

- Input: CIC 1.0 dictionary.  
- Output: Deterministic JSON provider input envelope.  
- MUST include `"expected_output_contract": "CRC-1.0"`.  
- MUST NOT include CRC output fields (`answer`, `risk`, `confidence`, etc.).  
- MUST NOT include execution fields (`trace_hash`, `timestamp`).  
- MUST use deterministic JSON serialization.

---
