"""Shared delegated-provider execution substrate (ECOS-D:5).

Authority: AD-ECOS-D-5-CS-01 (ECOS-D:5 certified-surface gate satisfied,
implementation authorised); AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (ECOS-D:5
advance execution authority; foundational plugin-substrate realisation
authority); DECOR-ECOS.4 (ECOS-D:5 commissioning); D-R2 (architecture-led
posture); D-R3 (§A1 adopt).

ECOS-D:5 extracts the delegated-provider execution mechanism out of
``PersonaExecutor`` into this single shared substrate module so that the
host persona path and the CLI Mode B handler-layer transport
(``chorais.cli.provider_transport``) execute ONE mechanism — no second
pipeline, no second provider protocol, no shadow path (M.5.3 DP-1
discipline preserved).

``invoke_provider`` remains the single provider execution authority: the
extracted function builds the canonical provider request (prompt, resolved
model, provider_config, delegation carriage metadata) and delegates to the
existing runtime pipeline unchanged.

Governance carriage (CR-08) is parameterised, not removed:

- ``require_governance_carriage=True`` (host persona path, pinned by
  ``PersonaExecutor._delegated_provider_execution``): a delegated artefact
  without an authored governance contract fails loudly — the
  ungoverned-default path must never become the operational execution path.
- ``require_governance_carriage=False`` (CLI Mode B transport, under
  AD-ECOS-D-5-CS-01): the explicit operator-facing ``--provider``
  invocation is the authorisation; the governance contract is carried
  as-is (empty for the CLI D-5 read-only governance posture) and the X.9
  gate inside ``invoke_provider`` remains the enforcement instrument.

Routing drift and identity/replay echo drift gates are unconditional for
both callers (DP-7: routing stays host-owned; drift fails loudly before
any provider call).
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Mapping

from chorais.runtime.provider_runtime import invoke_provider

# M.5.4.F (F-1 remediation, tech-lead ruling 2026-10-05): the host completion
# budget is configuration-driven. Resolution order lives in
# PersonaExecutor._resolve_completion_budget: persona expansion
# provider_config, then persona fields, then host provider configuration
# (provider_context.provider_config['max_tokens']), then this authorised
# last-resort default. The former scattered literal-512 execution default is
# retired; 1024 is the tech-lead-authorised unconfigured baseline.
# ECOS-D:5: the constant's home moved here together with the delegated-provider
# execution mechanism; ``chorais.runtime.persona_executor`` re-imports it so
# the recorded host home remains importable (value unchanged: 1024).
DEFAULT_COMPLETION_BUDGET = 1024


def execute_delegated_provider_request(
    artefact: Any,
    *,
    provider_name: str,
    model_name: str,
    request: Any,
    context: Any,
    require_governance_carriage: bool,
) -> dict[str, Any]:
    """Execute one delegated provider request under host authority.

    Verbatim extraction of the former ``PersonaExecutor``
    ``_delegated_provider_execution`` body (ECOS-D:5). The only behavioural
    parameterisation is the CR-08 governance-carriage gate
    (``require_governance_carriage`` — see module docstring); artefact
    validation, routing drift, replay echo drift, signal validation, budget
    defaults and the ``invoke_provider`` delegation are identical to the
    host path.
    """
    if not isinstance(artefact, Mapping):
        raise TypeError("delegated provider artefact must be a mapping")
    artefact_metadata = artefact.get("metadata")
    if not isinstance(artefact_metadata, Mapping):
        raise TypeError("delegated provider artefact must carry mapping metadata")

    # CR-08 (tranche-critical): governance carriage is required. The
    # ungoverned-default path must never become the operational execution
    # path — a delegated artefact without an authored governance contract
    # fails loudly instead of executing. ECOS-D:5: the gate is parameterised
    # (require_governance_carriage) — the host persona path pins it True;
    # the CLI Mode B transport passes False under AD-ECOS-D-5-CS-01, where
    # the explicit operator-facing --provider invocation is the authorisation
    # and the admission gate remains the enforcement instrument.
    governance = artefact_metadata.get("governance")
    governance_contract = (
        governance.get("governance_contract") if isinstance(governance, Mapping) else None
    )
    if require_governance_carriage and (
        not isinstance(governance_contract, Mapping)
        or not str(governance_contract.get("governance_schema_version") or "").strip()
    ):
        raise ValueError(
            "delegated provider execution requires governance carriage "
            "(artefact metadata governance_contract with governance_schema_version); "
            "refusing to execute ungoverned (CR-08)"
        )
    if not isinstance(governance_contract, Mapping):
        governance_contract = {}

    # Routing drift (DP-7): the artefact's routing must match the provider
    # the host authorised for this delegation. Routing stays host-owned.
    artefact_provider = artefact.get("provider_name")
    if artefact_provider != provider_name:
        raise ValueError(
            "delegation routing drift: artefact provider_name "
            f"{artefact_provider!r} != requested provider {provider_name!r}"
        )

    # D-M5.3-5: identity/replay echo drift check BEFORE execution. The
    # artefact must echo the counter/identity Chorais assigned at
    # delegation time (D-8); drift fails loudly before any provider call.
    replay = artefact_metadata.get("replay_metadata")
    counter = request.runtime_metadata.get("delegation_counter")
    identity = request.runtime_metadata.get("delegation_identity")
    if counter is not None or identity is not None:
        if (
            not isinstance(replay, Mapping)
            or replay.get("delegation_counter") != counter
            or replay.get("delegation_identity") != identity
        ):
            raise ValueError(
                "delegation artefact replay drift: replay_metadata does not "
                "echo request delegation_counter/delegation_identity"
            )

    signal = artefact.get("signal")
    if not isinstance(signal, Mapping) or not isinstance(signal.get("text"), str):
        raise TypeError("delegated provider artefact signal must carry a string text")

    parameters = artefact.get("parameters")
    parameters = parameters if isinstance(parameters, Mapping) else {}
    artefact_model = artefact.get("model_name")
    resolved_model = (
        artefact_model if isinstance(artefact_model, str) and artefact_model else model_name
    )

    provider_request = {
        "prompt": signal["text"],
        "model": resolved_model,
        "provider_config": {
            "temperature": parameters.get("temperature", 0.0),
            "max_tokens": parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET),
        },
        # Delegation carriage into the provider runtime (AC-5/AC-6/AC-8
        # evidence): governance, identity and query lineage travel with
        # the request. No provider_allowlist override is set — the
        # context governance gate remains authoritative.
        "metadata": {
            "delegation_execution_id": request.execution_id,
            "delegation_stage_id": request.stage_id,
            "actor_reference": request.actor_reference,
            "actor_type": request.actor_type.value,
            "delegation_counter": counter,
            "delegation_identity": identity,
            "query": artefact_metadata.get("query"),
            "governance_contract": dict(governance_contract),
        },
    }
    response = invoke_provider(context, provider_name, provider_request)
    return {
        "provider_name": response.provider_name,
        "model_name": response.model_name,
        "output_text": response.output_text,
        "raw_output": deepcopy(dict(response.raw_output)),
        "metadata": deepcopy(dict(response.metadata)),
    }


__all__ = ["DEFAULT_COMPLETION_BUDGET", "execute_delegated_provider_request"]