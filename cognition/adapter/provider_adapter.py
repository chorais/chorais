"""
CEIT-1.6: Provider Adapter Layer implementation skeleton.

This module defines the deterministic adapter interface for invoking external model providers.
"""

from typing import Any, Dict, Union


def call_provider(
    provider_name: str, payload: Union[Dict[str, Any], str], registry: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Invokes an external model provider using a deterministic adapter interface.

    This function is responsible for looking up the provider configuration in the
    provided registry, preparing the request payload, and performing the invocation
    while ensuring no mutation of inputs or leakage of execution-layer metadata.

    Args:
        provider_name: The name of the provider to invoke (selected by CEIT-1.4).
        payload: The input data for the model (JSON dict or text-mode string from CEIT-1.5).
        registry: The Provider Registry v2 dictionary containing configuration and metadata.

    Returns:
        A dictionary containing the results of the provider invocation.
        The structure is:
        {
            "provider": str,
            "request_payload": dict | str,
            "response_payload": dict | None,
            "errors": list[str]
        }

    Note:
        The following behaviors must be implemented via TODO markers:
        - TODO: Validate that the provider exists in the registry.
        - TODO: Validate that 'adapter_config' exists for the provider in the registry (registry[provider_name]["adapter_config"]).
        - TODO: Ensure no mutation of the original payload or registry.
        - TODO: Ensure no CRC fields appear in the adapter output.
        - TODO: Ensure no execution-layer fields appear in the adapter output.
        - TODO: Ensure no provider metadata is added or modified during preparation.
        - TODO: Prepare deterministic adapter request (JSON dict vs text string).
        - TODO: Placeholder for Preparing HTTP request (URL, headers, body).
        - TODO: Placeholder for Handling network errors deterministically.
        - TODO: Placeholder for Handling provider errors deterministically.
        - TODO: Placeholder for Parsing provider response deterministically.
        - TODO: Placeholder for Returning raw provider output as a dict.
    """

    # 1. Initialize errors and output structure
    errors = []
    response_payload = None
    request_payload = payload

    # 2. Validate provider existence in registry
    if provider_name not in registry:
        errors.append(f"Provider '{provider_name}' not found in registry.")
        return {
            "provider": provider_name,
            "request_payload": request_payload,
            "response_payload": response_payload,
            "errors": sorted(list(set(errors))),
        }

    provider_entry = registry[provider_name]

    # 3. Validate adapter configuration exists
    if "adapter_config" not in provider_entry:
        errors.append("Missing 'adapter_config' for provider.")

    # 4. Validate payload type
    if not isinstance(payload, (dict, str)):
        errors.append(f"Invalid payload type: {type(payload).__name__}. Must be dict or str.")

    # If we have errors in validation, stop and return
    if errors:
        return {
            "provider": provider_name,
            "request_payload": request_payload,
            "response_payload": response_payload,
            "errors": sorted(list(set(errors))),
        }

    # 5. Prepare deterministic adapter request (no mutation of original payload)
    crc_fields = {"answer", "risk", "confidence", "dissent", "citations", "tools_used"}
    if isinstance(payload, dict):
        request_payload = {k: v for k, v in payload.items() if k not in crc_fields}
    else:
        cleaned_text = payload
        for marker in ["| trace_hash:", "| timestamp:"]:
            cleaned_text = cleaned_text.replace(marker, "")
        request_payload = cleaned_text.strip()

    # 6. Invoke adapter (placeholder logic)
    try:
        # In a real implementation, this would be the actual provider-specific call.
        # For now, we look for an 'adapter' entry in the registry.
        adapter = provider_entry.get("adapter")

        if adapter is None:
            errors.append("No adapter callable found in provider configuration.")
        elif callable(adapter):
            # Simulate the call to the adapter
            response_payload = adapter(request_payload, provider_entry.get("adapter_config", {}))
        else:
            errors.append("Provider adapter is not a callable.")

    except Exception as e:
        # 7. Deterministic error handling (no exceptions escaped)
        errors.append(f"Provider invocation failed: {str(e)}")

    # Final return construction
    return {
        "provider": provider_name,
        "request_payload": request_payload,
        "response_payload": response_payload,
        "errors": sorted(list(set(errors))),
    }
