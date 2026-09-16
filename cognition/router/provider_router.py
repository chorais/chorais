"""
Implementation skeleton for CEIT-1.4: Provider Capability Router.
"""

from typing import Any, Dict


def route_provider(cic_data: Dict[str, Any], registry: Dict[str, Any]) -> Dict[str, Any]:
    """
    Selects the correct provider for a CIC request based on declared provider capabilities,
    routing metadata, and constraints.

    Intent:
    To provide a deterministic routing decision structure by evaluating CIC 1.0 requests
    against the Provider Registry v2. The router must evaluate capabilities, health,
    policy, and persona compatibility without mutating inputs or performing I/O.

    Args:
        cic_data (Dict[str, Any]): CIC-1.0 dictionary containing request metadata.
        registry (Dict[str, Any]): Provider Registry v2 dictionary containing provider details.

    Returns:
        Dict[str, Any]: A dictionary with the following keys:
            - selected_provider (str or None): The identifier of the chosen provider.
            - reason (str): Explanation for the routing decision.
            - errors (list[str]): List of encountered issues during routing.

    TODOs:
        - [ ] Input format validation (CIC-1.0 and Registry v2 schemas)
        - [ ] Handling unsupported CIC modes (e.g., JSON vs Text input support)
        - [ ] Provider filtering based on:
            - provider.supports_json_input
            - provider.supports_text_input
            - provider.capabilities (list matching request requirements)
            - provider.max_tokens
            - provider.health.status
            - provider.policy.restrictions
            - provider.persona_compatibility
        - [ ] Provider ranking using optional factors:
            - provider.cost_weight
            - provider.latency_weight
            - provider.region
            - provider.model_family
        - [ ] Capability matching logic
        - [ ] Handling missing or malformed registry entries
        - [ ] Handling persona routing constraints
        - [ ] Handling provider health metadata
        - [ ] Handling provider policy constraints
        - [ ] Deterministic tie-breaking (e.g., based on alphabetical order of provider ID)
        - [ ] Deterministic error formatting
    """
    # 1. Validate registry structure
    all_errors = []
    if not registry:
        return {
            "selected_provider": None,
            "reason": "Registry is empty.",
            "errors": ["registry_empty"],
        }

    valid_providers = []

    # Extract CIC persona and constraints safely
    persona = cic_data.get("persona", {})
    persona_id = persona.get("id")
    persona_constraints = persona.get("constraints", [])
    if not isinstance(persona_constraints, list):
        persona_constraints = []

    mode = cic_data.get("mode")

    # Iterate through registry (assuming registry is { provider_name: provider_data })
    # We sort keys to ensure deterministic iteration order
    for p_name in sorted(registry.keys()):
        p_data = registry[p_name]
        provider_errors = []

        # 2. Filter by CIC mode
        if mode == "json":
            if not p_data.get("supports_json_input", False):
                provider_errors.append("unsupported_mode_json")
        elif mode == "text":
            if not p_data.get("supports_text_input", False):
                provider_errors.append("unsupported_mode_text")

        # 3. Filter by provider health
        health = p_data.get("health", {})
        if health.get("status") != "healthy":
            provider_errors.append(f"provider_unhealthy_{health.get('status', 'unknown')}")

        # 4. Filter by persona compatibility
        persona_comp = p_data.get("persona_compatibility")
        if persona_comp is not None:
            if persona_id not in persona_comp:
                provider_errors.append("persona_incompatible")

        # 5. Filter by policy restrictions (conflict with persona constraints)
        policy = p_data.get("policy", {})
        restrictions = policy.get("restrictions", [])
        for constraint in persona_constraints:
            if constraint in restrictions:
                provider_errors.append("policy_restriction_conflict")
                break

        # 6. Filter by capability requirements
        p_capabilities = p_data.get("capabilities", [])
        for req_cap in persona_constraints:
            # We assume constraints are capabilities that MUST be met if they aren't "restrictions"
            # But the prompt says 'if persona.constraints includes required capabilities'.
            # It doesn't distinguish between a restriction and a requirement in the list itself.
            # However, Step 6 specifically says: "If CIC persona.constraints includes required capabilities..."
            # I will assume any capability in constraints that is NOT in restrictions is a requirement.
            if req_cap not in restrictions and req_cap not in p_capabilities:
                provider_errors.append(f"missing_capability_{req_cap}")

        if provider_errors:
            all_errors.extend(provider_errors)
        else:
            # Add to candidates for ranking
            valid_providers.append((p_name, p_data))

    if not valid_providers:
        return {
            "selected_provider": None,
            "reason": "No suitable provider found.",
            "errors": sorted(list(set(all_errors))),
        }

    # 7. Deterministic ranking
    # Sort by cost_weight (asc), then latency_weight (asc), then name (asc)
    def ranking_key(item):
        name, data = item
        cost = data.get("cost_weight", 0.0)
        latency = data.get("latency_weight", 0.0)
        return (cost, latency, name)

    valid_providers.sort(key=ranking_key)

    selected_name, selected_data = valid_providers[0]

    return {
        "selected_provider": selected_name,
        "reason": f"Selected provider based on optimal weights: {selected_name}",
        "errors": sorted(list(set(all_errors))),
    }
