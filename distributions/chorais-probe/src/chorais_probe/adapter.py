"""System Probe provider adapter — the ``chorus.providers`` entry-point target.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §6 (A1),
CS-P1. The canonical Chorais admission machinery discovers this class through
the declared entry point::

    [project.entry-points."chorus.providers"]
    "probe@0.1.0" = "chorais_probe.adapter:ProbeProviderAdapter"

The loader instantiates the bare class with no arguments; the instance
structurally satisfies the canonical ``ProviderAdapter`` seam (``invoke`` /
``capabilities``, ``chorais/providers/adapter.py``) without importing
``chorais`` — the plugin is independently installable and chorais-free
(commission §6 A1; pyproject independence requirement).

Invocation contract (consumed by the A2 plugin-invocation bridge, Phase 3):

- ``request.parameters["operation"]`` — one of the four declared operations.
- ``request.parameters["arguments"]`` — mapping of typed operation arguments.
- Any other ``parameters`` key fails closed (no silent drop — EBC-1A).
- ``request.metadata`` is open carriage: a caller-supplied ``invocation_id``
  is echoed into result provenance (SP-10) when present.
- Results are deterministic :class:`ProbeResult` values mirroring the
  canonical response field shape (``provider_name``, ``model_name``,
  ``output_text``, ``raw_output``, ``latency_ms``, ``metadata``).
- Unknown operations, mistyped or unexpected arguments and subprocess
  failures all fail loudly — never a silent or synthetic success (SP-09).
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Mapping

from chorais_probe.operations import OPERATIONS, ProbeOperationError, execute_operation
from chorais_probe.provenance import (
    PROBE_ADAPTER,
    PROBE_DISTRIBUTION,
    PROBE_ENTRY_POINT_GROUP,
    PROBE_ENTRY_POINT_NAME,
    PROBE_NAMESPACE,
    PROBE_PLUGIN_IDENTITY,
    PROBE_PLUGIN_NAME,
    PROBE_PLUGIN_VERSION,
    probe_provenance,
)

__all__ = [
    "PROBE_ADAPTER_TARGET",
    "PROBE_ENTRY_POINT_DECLARATION",
    "ProbeCapabilities",
    "ProbeOperationError",
    "ProbeResult",
    "ProbeResultContractError",
    "ProbeProviderAdapter",
]

# The exact declared entry-point identity (A-1 source 1: name-encoded
# Name@Version; source 2 is this distribution's version 0.1.0; source 3 is the
# packaged plugin_manifest.yaml, which agrees exactly with both).
PROBE_ENTRY_POINT_DECLARATION = "probe@0.1.0"
PROBE_ADAPTER_TARGET = "chorais_probe.adapter:ProbeProviderAdapter"

_ALLOWED_PARAMETER_KEYS = ("operation", "arguments")


@dataclass(frozen=True)
class ProbeResult:
    """Deterministic probe result mirroring the canonical response shape."""

    provider_name: str
    model_name: str | None
    output_text: str
    raw_output: Mapping[str, Any] = field(default_factory=dict)
    latency_ms: float = 0.0
    metadata: Mapping[str, Any] = field(default_factory=dict)


class ProbeResultContractError(RuntimeError):
    """Raised when an invocation request violates the adapter's declared contract."""


@dataclass(frozen=True)
class ProbeCapabilities:
    """Backend capability declaration mirroring the canonical capabilities shape."""

    supports_streaming: bool = False
    supports_batch: bool = False
    supported_models: tuple[str, ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)


class ProbeProviderAdapter:
    """System Probe adapter: four shell-subprocess operations, fail-closed."""

    PLUGIN_IDENTITY = PROBE_PLUGIN_IDENTITY
    PLUGIN_NAME = PROBE_PLUGIN_NAME
    PLUGIN_VERSION = PROBE_PLUGIN_VERSION

    def invoke(self, request: Any) -> ProbeResult:
        parameters = getattr(request, "parameters", None)
        if parameters is not None and not isinstance(parameters, Mapping):
            raise ProbeResultContractError(
                f"probe invocation parameters must be a mapping; got {type(parameters).__name__} "
                "(fail-closed; EBC-1A)"
            )
        params: Mapping[str, Any] = dict(parameters or {})

        unexpected = sorted(set(params) - set(_ALLOWED_PARAMETER_KEYS))
        if unexpected:
            raise ProbeResultContractError(
                f"probe invocation received unexpected parameter keys {unexpected}; "
                f"allowed keys are {list(_ALLOWED_PARAMETER_KEYS)} "
                "(fail-closed; no silent drop — EBC-1A)"
            )
        if "operation" not in params:
            raise ProbeResultContractError(
                "probe invocation requires parameters['operation'] naming one of "
                f"{list(OPERATIONS)} (fail-closed; SP-09)"
            )

        operation = params["operation"]
        arguments = params.get("arguments")
        if arguments is not None and not isinstance(arguments, Mapping):
            raise ProbeResultContractError(
                f"probe invocation parameters['arguments'] must be a mapping; got "
                f"{type(arguments).__name__} (fail-closed; EBC-1A)"
            )

        request_metadata = getattr(request, "metadata", None)
        if request_metadata is not None and not isinstance(request_metadata, Mapping):
            raise ProbeResultContractError(
                f"probe invocation request metadata must be a mapping; got "
                f"{type(request_metadata).__name__} (fail-closed; EBC-1A)"
            )
        request_meta: Mapping[str, Any] = dict(request_metadata or {})

        provider_name = str(getattr(request, "provider_name", "") or PROBE_PLUGIN_NAME)
        model_name = getattr(request, "model_name", None)

        started = time.monotonic()
        output = execute_operation(operation, arguments)
        latency_ms = (time.monotonic() - started) * 1000.0

        invocation_id = request_meta.get("invocation_id")
        provenance = probe_provenance()
        raw_output: dict[str, Any] = {
            "operation": operation,
            "plugin_identity": PROBE_PLUGIN_IDENTITY,
            "exit_status": 0,
        }
        if isinstance(invocation_id, str) and invocation_id.strip():
            raw_output["invocation_id"] = invocation_id
        metadata: dict[str, Any] = {
            "probe_provenance": provenance,
            "execution_model": "independent-shell-subprocess",
        }
        if isinstance(invocation_id, str) and invocation_id.strip():
            metadata["invocation_id"] = invocation_id

        return ProbeResult(
            provider_name=provider_name,
            model_name=model_name if isinstance(model_name, str) else None,
            output_text=output,
            raw_output=raw_output,
            latency_ms=latency_ms,
            metadata=metadata,
        )

    def capabilities(self) -> ProbeCapabilities:
        return ProbeCapabilities(
            supports_streaming=False,
            supports_batch=False,
            supported_models=(),
            metadata={
                "plugin_identity": PROBE_PLUGIN_IDENTITY,
                "plugin_name": PROBE_PLUGIN_NAME,
                "plugin_version": PROBE_PLUGIN_VERSION,
                "distribution": PROBE_DISTRIBUTION,
                "namespace": PROBE_NAMESPACE,
                "entry_point_group": PROBE_ENTRY_POINT_GROUP,
                "entry_point_name": PROBE_ENTRY_POINT_NAME,
                "adapter": PROBE_ADAPTER,
                "operations": list(OPERATIONS),
                "execution_model": "independent-shell-subprocess",
            },
        )
