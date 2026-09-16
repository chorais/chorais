"""
Module providing the Provider Response Normalisation Layer as per CEIT‑1.7.
"""

from typing import Any, Dict


def normalise_provider_response(provider_name: str, raw_response: dict, registry: dict) -> dict:
    """
    Normalises raw provider responses into a deterministic, provider‑agnostic structure suitable for CRC validation.

    Parameters
    ----------
    provider_name : str
        The name of the provider as defined in CEIT‑1.4.
    raw_response : dict
        The raw response dictionary returned by a CEIT‑1.6 adapter.
    registry : dict
        The Provider Registry v2 dictionary containing metadata for all supported providers.

    Returns
    -------
    dict
        A deterministic normalised response structure as defined in the ticket.  This skeleton contains only TODO markers; no logic is implemented yet.
    """

    errors = []

    if provider_name not in registry:
        errors.append(f"Provider '{provider_name}' not found in registry.")
        return {
            "provider": provider_name,
            "normalised": {
                "answer": None,
                "citations": [],
                "risk": None,
                "confidence": None,
                "dissent": None,
                "tools_used": [],
            },
            "errors": sorted(errors),
        }

    provider_entry = registry[provider_name]

    # Validate raw_response is a dict
    if not isinstance(raw_response, dict):
        errors.append("raw_response must be a dictionary.")
        return {
            "provider": provider_name,
            "normalised": {
                "answer": None,
                "citations": [],
                "risk": None,
                "confidence": None,
                "dissent": None,
                "tools_used": [],
            },
            "errors": sorted(errors),
        }

    # Extract provider‑specific metadata
    normalisation_map = provider_entry.get("normalisation_map", {}) or {}
    nested_field_paths = provider_entry.get("nested_field_paths", {}) or {}
    citation_field = provider_entry.get("citation_field")
    risk_field = provider_entry.get("risk_field")
    confidence_field = provider_entry.get("confidence_field")
    dissent_field = provider_entry.get("dissent_field")
    tools_used_field = provider_entry.get("tools_used_field")

    # Helper to resolve nested paths with optional array indices (e.g., choices[0].text)
    import re

    def resolve_path(data: Dict[str, Any], path):
        if not isinstance(path, str):
            return None
        current = data
        for part in re.finditer(r"([^\.\[\]]+)(?:\[(\d+)\])?", path):
            key = part.group(1)
            idx = part.group(2)
            if not isinstance(current, dict):
                return None
            current = current.get(key)
            if current is None:
                return None
            if idx is not None:
                if isinstance(current, list):
                    i = int(idx)
                    if 0 <= i < len(current):
                        current = current[i]
                    else:
                        return None
                else:
                    return None
        return current

    # Resolve value by map or nested path
    def get_value(field_name: str):
        mapping = normalisation_map.get(field_name)
        if mapping is not None:
            val = resolve_path(raw_response, mapping) if isinstance(mapping, str) else None
        else:
            nested = nested_field_paths.get(field_name)
            val = resolve_path(raw_response, nested) if isinstance(nested, str) else None
        return val

    # Extract answer
    answer_val = get_value("answer")
    answer = None
    if isinstance(answer_val, str):
        answer = answer_val.strip()
    elif isinstance(answer_val, list):
        # choose first string candidate
        for cand in answer_val:
            if isinstance(cand, str):
                answer = cand.strip()
                break
    else:
        errors.append("'answer' field missing or not a string/list.")

    # Extract citations
    citations_raw = get_value("citations")
    citations: list[str] = []
    if isinstance(citations_raw, list):
        for item in citations_raw:
            if isinstance(item, str):
                citations.append(item.strip())
            else:
                errors.append("Citation entry is not a string.")
    elif citations_raw is None:
        pass  # keep empty
    else:
        errors.append("'citations' field is not a list.")
    # dedupe and sort
    citations = sorted(set(citations))

    # Extract risk
    risk_val = get_value("risk")
    risk: int | float | None = None
    if isinstance(risk_val, (int, float)):
        risk = risk_val
    elif risk_val is not None:
        errors.append("'risk' field is not numeric.")

    # Extract confidence
    conf_val = get_value("confidence")
    confidence: int | float | None = None
    if isinstance(conf_val, (int, float)):
        confidence = conf_val
    elif conf_val is not None:
        errors.append("'confidence' field is not numeric.")

    # Extract dissent
    dissent_raw = get_value("dissent")
    dissent: str | None = None
    if isinstance(dissent_raw, str):
        dissent = dissent_raw.strip()
    elif dissent_raw is not None:
        errors.append("'dissent' field is not a string.")

    # Extract tools_used
    tools_raw = get_value("tools_used")
    tools: list[str] = []
    if isinstance(tools_raw, list):
        for item in tools_raw:
            if isinstance(item, str):
                tools.append(item.strip())
            else:
                errors.append("'tools_used' entry is not a string.")
    elif tools_raw is None:
        pass
    else:
        errors.append("'tools_used' field is not a list.")
    tools = sorted(set(tools))

    # Ensure deterministic output structure
    normalised = {
        "answer": answer,
        "citations": citations,
        "risk": risk,
        "confidence": confidence,
        "dissent": dissent,
        "tools_used": tools,
    }

    return {"provider": provider_name, "normalised": normalised, "errors": sorted(set(errors))}

    # TODO: Validate raw_response is a dict

    # TODO: Extract provider‑specific fields using registry metadata

    # TODO: Map provider‑specific fields to normalised fields:
    #       answer (string)
    #       citations (list[str])
    #       risk (float or int)
    #       confidence (float or int)
    #       dissent (optional string)
    #       tools_used (optional list[str])

    # TODO: Normalisation of text vs JSON responses

    # TODO: Deterministic extraction of answer text

    # TODO: Deterministic extraction of citations

    # TODO: Deterministic extraction of safety/risk metadata

    # TODO: Deterministic extraction of confidence scores

    # TODO: Handling missing fields with deterministic fallbacks

    # TODO: Handling malformed provider responses

    # TODO: Handling provider‑specific quirks:
    #       - Providers that return nested JSON
    #       - Providers that return text‑only responses
    #       - Providers that return arrays instead of objects
    #       - Providers that return metadata wrappers
    #       - Providers that return multiple candidate answers
    #       - Providers that return safety blocks or DISCLAIMERS

    # TODO: Ensuring no mutation of raw_response or registry

    # TODO: Ensuring no hallucinated fields

    # TODO: Ensuring no CRC fields are invented

    # TODO: Deterministic error formatting

    # Skeleton placeholder return value; replace with actual implementation.
    return {}
