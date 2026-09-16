"""
Implementation skeleton for CEIT-1.5: Provider Invocation Layer.
"""

from typing import Any, Dict

from cognition.renderer.text_renderer import render_text_mode


def invoke_provider(
    provider_name: str, cic_data: Dict[str, Any], registry: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Invokes the selected provider using the correct input mode (JSON or Text),
    prepares the provider request payload, calls the provider adapter, and
    returns the raw provider response for CRC validation.

    MUST return:
        {
            "provider": str,
            "request_payload": <dict or str>,
            "raw_response": dict or None,
            "errors": list[str]
        }

    MUST be deterministic.
    MUST NOT raise exceptions for invocation failures.
    MUST NOT modify cic_data or registry.
    """
    errors = []
    request_payload = None
    raw_response = None
    adapter = None

    # 1. Validate provider existence
    if provider_name not in registry:
        errors.append(f"provider_not_found: {provider_name}")
        return {
            "provider": provider_name,
            "request_payload": None,
            "raw_response": None,
            "errors": sorted(list(set(errors))),
        }

    provider_entry = registry[provider_name]
    adapter = provider_entry.get("adapter")

    # 2. Validate provider supports CIC mode
    mode = cic_data.get("mode")
    if mode == "json":
        if not provider_entry.get("supports_json_input", False):
            errors.append("unsupported_mode: json_not_supported_by_provider")
    elif mode == "text":
        if not provider_entry.get("supports_text_input", False):
            errors.append("unsupported_mode: text_not_supported_by_provider")
    else:
        errors.append(f"invalid_cic_mode: {mode}")

    # If we already have errors, return early to avoid payload construction attempt with invalid mode
    if errors:
        return {
            "provider": provider_name,
            "request_payload": None,
            "raw_response": None,
            "errors": sorted(list(set(errors))),
        }

    # 3. Construct deterministic request payload
    try:
        if mode == "json":
            # JSON mode payload construction (strictly controlled keys)
            payload_dict = {"persona": cic_data.get("persona", {})}
            query = cic_data.get("query")
            if query is not None:
                payload_dict["query"] = query

            for opt in ["context", "behaviour_state"]:
                val = cic_data.get(opt)
                if val:  # Only include if non-empty/non-None
                    payload_dict[opt] = val
            request_payload = payload_dict
        elif mode == "text":
            # Text mode payload construction using the text renderer
            request_payload = render_text_mode(cic_data)
        else:
            # This case should technically be caught by step 2, but for safety:
            errors.append("invalid_mode_for_payload_construction")
    except Exception as e:
        errors.append(mode_err := f"payload_construction_error: {str(e)}")

    # 4/5. Invoke adapter (placeholder)
    if not errors and adapter is not None:
        try:
            # For testing purposes, we assume the adapter is a callable.
            # In a real implementation, this would be the actual provider logic.
            raw_response = adapter(request_payload)
        except Exception as e:
            errors.append(f"adapter_invocation_error: {str(e)}")
            raw_response = None

    return {
        "provider": provider_name,
        "request_payload": request_payload,
        "raw_response": raw_response,
        "errors": sorted(list(set(errors))),
    }
