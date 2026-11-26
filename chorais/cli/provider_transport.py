"""CLI Mode B handler-layer provider transport boundary (ECOS-D:5).

Authority: AD-ECOS-D-5-CS-01 (ECOS-D:5 certified-surface gate satisfied —
CLI Mode B transport construction, provider-path wiring through the approved
provider transport seam, real-wired provider-path validation);
AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (ECOS-D:5 advance execution authority);
DECOR-ECOS.4 (ECOS-D:5 commissioning); D-R2/D-R3; P-S4–P-S8 and DP-7 remain
binding.

This module is the handler-layer transport construction boundary for
``chorais cognition run --provider``. It assembles the delegation request
(one identity source — the same construction the shared core performs), the
real runtime execution context (x1311/ScenaExecutor real-context pattern),
and the provider transport that crosses the ADR-0092 bridge. The transport
closes over the shared delegated-provider execution mechanism
(``chorais.runtime.delegated_provider``) — no second provider pipeline is
created (DP-1 discipline).

Loud resolution (no silent defaults; M-S9 family): a ``--provider``
invocation requires a non-empty ``--model`` and a provider registered in
the runtime hub's provider registry; every unmet precondition fails loudly
before any delegation. Deterministic-path byte-identity is preserved by
construction: when ``--provider`` is unset the handler constructs nothing
and the core receives exactly its prior arguments.

``CLI_STAGE_ID`` — the canonical stage identifier for the CLI delegation
ingress — now lives here (ECOS-D:5 home move from
``chorais.cli.cognition_integration``, which re-exports it for seam parity).
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from typing import Any

# Canonical stage identifier for the CLI delegation ingress (ECOS-D:5 home
# move from chorais.cli.cognition_integration, which re-exports it).
CLI_STAGE_ID = "cognition.cli"


def build_cli_delegation_request(
    *,
    query: str,
    actor_reference: str,
    provider: str = "",
    actor_type: str = "persona",
    execution_id: str = "",
    trace_id: str | None = None,
) -> Any:
    """Build the CLI delegation request (one identity source).

    Verbatim extraction of the former ``run_cognition_delegation`` request
    construction (ECOS-D:5): guards, counter, context values, execution
    parameters, delegation identity and the D-3/D-5 contract are unchanged,
    so a handler-built request and the shared core's request are identical
    by construction. The shared core keeps its own guards and delegates
    construction here when no request is supplied.
    """
    from cognition.delegation import ActorType, DelegationRequest
    from chorais.natos.execution_identity import compute_delegation_identity

    execution_id = str(execution_id or "").strip()
    if not execution_id:
        # Seam parity (persona_executor.py: loud identity requirement).
        raise ValueError(
            "delegation requires a non-empty execution identity"
        )

    actor_type_value = str(actor_type or "persona").strip().lower()
    if actor_type_value not in ("persona", "cluster"):
        raise ValueError(
            "actor_type must be 'persona' or 'cluster' at the CLI entry "
            f"(got {actor_type_value!r}; arbiter actors remain deferred)"
        )

    counter = 1
    context_values: dict[str, Any] = {
        "execution_id": execution_id,
        "trace_id": trace_id,
    }
    execution_parameters: dict[str, Any] = {
        "requested_provider": provider,
    }
    identity = compute_delegation_identity(
        execution_id=execution_id,
        stage_id=CLI_STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type_value,
        context_values=context_values,
        execution_parameters=execution_parameters,
        delegation_counter=counter,
    )

    request = DelegationRequest(
        execution_id=execution_id,
        stage_id=CLI_STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType(actor_type_value),
        # Canonical task input, verbatim (DR-S6-2 lineage).
        query=query,
        context=context_values,
        runtime_metadata={
            "provider": provider,
            "delegation_counter": counter,
            "delegation_identity": identity,
        },
        # D-5: read-only governance envelope — the CLI carries none; memory
        # persistence activation is M.5 work (Ruling 11), so no references.
        governance_metadata={},
        memory_references=(),
        execution_parameters=execution_parameters,
    )
    return request


def build_cli_provider_context(
    hub: Any,
    *,
    execution_id: str,
    actor_reference: str,
    actor_type: str,
) -> Any:
    """Build the real runtime execution context for the CLI provider path.

    ECOS-D:5 (real-wired mandate): the transport executes against a real
    ``ExecutionContext`` following the established real-context pattern
    (x1311 golden / ScenaExecutor): the hub's provider registry is wired
    into ``ProviderContext`` and the hub is wired as both ``registry_hub``
    and ``registry`` — the same surfaces the ``invoke_provider`` X.9 gate,
    backend resolution and provider-info writes consume. Persona/cluster
    identity mirrors the delegation request's actor resolution.
    """
    from chorais.runtime.context import ExecutionContext, ProviderContext

    actor_type_value = str(actor_type or "persona").strip().lower()
    return ExecutionContext(
        request_id=str(execution_id or ""),
        timestamp=datetime.now(timezone.utc),
        persona_id=actor_reference if actor_type_value == "persona" else None,
        cluster_id=actor_reference if actor_type_value == "cluster" else None,
        assembly_id=None,
        metadata={},
        provider_context=ProviderContext(
            provider_registry=getattr(hub, "providers", {}),
            registry_hub=hub,
            provider_config={},
        ),
        provider_info={},
        registry_hub=hub,
        registry=hub,
    )


# DP-7 demo activation (ALPHA-DEMO:2 AD2-WP2): registration metadata for the
# production Ollama transport backend, following the fc003b-ratified admission
# pattern (configuration requirements declared optional; redacted admission
# outcome recorded on the entry).
OLLAMA_PRODUCTION_METADATA_EXTENSIONS: dict[str, Any] = {
    "security_contract": {"trust_level": "low"},
    "governance_contract": {"risk_class": "low", "impact_class": "low"},
    "version_contract": {"version": "1.0.0"},
    "provenance_contract": {"source": "cli_provider_transport"},
    "federation_contract": {"scope": "local"},
    "configuration_requirements": {
        "optional": ["max_tokens", "temperature", "mirostat"]
    },
}


def activate_ollama_production_backend(hub: Any, *, provider_name: str = "ollama") -> None:
    """Activate the production Ollama transport backend for provider invocation.

    AD2-WP2 (ALPHA-DEMO:2): establishes one authoritative DP-7 provider route
    through the ratified production transport
    (``chorais.providers.ollama_runtime_transport``, Batch N N1) instead of a
    demo-only bridge. Opt-in and loud:

    - the base endpoint is read from ``CHORAIS_OLLAMA_ENDPOINT`` (base URL
      only — the transport appends ``/api/generate``); an absent or empty
      value fails loudly (no silent localhost default). The legacy
      ``OLLAMA_ENDPOINT`` convention is path-suffixed for the legacy client
      and is deliberately not consumed here;
    - ``OLLAMA_TIMEOUT_SECONDS`` (default 600) parameterises the transport;
    - an already-registered provider name is left untouched (idempotent);
    - registration goes through the conformance-checked
      ``register_backend`` admission seam with the fc003b-ratified metadata.

    The deterministic ``--provider``-unset path never reaches this helper.
    """
    from chorais.providers.ollama_runtime_transport import (
        register_ollama_production_provider,
    )

    endpoint = os.getenv("CHORAIS_OLLAMA_ENDPOINT", "").strip()
    if not endpoint:
        raise ValueError(
            f"provider {provider_name!r} activation requires CHORAIS_OLLAMA_ENDPOINT "
            "(base URL, e.g. http://192.168.68.86:11434) — loud resolution; "
            "no silent default endpoint"
        )
    providers_registry = getattr(hub, "providers", None)
    if providers_registry is None:
        raise ValueError("runtime hub carries no provider registry")
    if provider_name in providers_registry.list():
        return
    timeout_seconds = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "600"))
    register_ollama_production_provider(
        providers_registry,
        provider_name,
        endpoint,
        identity_version="1.0",
        timeout_seconds=timeout_seconds,
        metadata_extensions=dict(OLLAMA_PRODUCTION_METADATA_EXTENSIONS),
    )


def build_cli_provider_transport(
    *,
    provider_name: str,
    model_name: str,
    request: Any,
    context: Any,
) -> Any:
    """Build the CLI Mode B provider transport (loud resolution gates).

    ECOS-D:5 (AD-ECOS-D-5-CS-01): the transport closes over the shared
    delegated-provider execution mechanism with
    ``require_governance_carriage=False`` — the explicit operator-facing
    ``--provider`` invocation is the authorisation; the governance contract
    is carried as-is and the admission gate inside ``invoke_provider`` remains the
    enforcement instrument (recorded ECOS-D:5 §12 design decision; DP-7
    claim boundary).

    Gates fire loudly BEFORE any delegation (M-S9 family; no silent
    defaults): non-empty provider name, non-empty model name, and provider
    availability in the hub's provider registry.
    """
    from chorais.runtime.delegated_provider import execute_delegated_provider_request

    resolved_provider = str(provider_name or "").strip()
    if not resolved_provider:
        raise ValueError(
            "provider invocation requires a provider name: pass --provider "
            "(loud resolution; no silent default)"
        )
    resolved_model = str(model_name or "").strip()
    if not resolved_model:
        raise ValueError(
            f"provider invocation for {resolved_provider!r} requires a model: "
            "pass --model (loud resolution; no silent default)"
        )
    provider_context = getattr(context, "provider_context", None)
    if provider_context is None or not provider_context._has_provider(resolved_provider):
        raise ValueError(
            f"provider {resolved_provider!r} is not available in the runtime "
            "hub provider registry; register or install it before --provider "
            "invocation"
        )

    def transport(artefact: Any) -> dict[str, Any]:
        return execute_delegated_provider_request(
            artefact,
            provider_name=resolved_provider,
            model_name=resolved_model,
            request=request,
            context=context,
            require_governance_carriage=False,
        )

    return transport


__all__ = [
    "CLI_STAGE_ID",
    "OLLAMA_PRODUCTION_METADATA_EXTENSIONS",
    "activate_ollama_production_backend",
    "build_cli_delegation_request",
    "build_cli_provider_context",
    "build_cli_provider_transport",
]