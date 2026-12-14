"""A2 plugin-invocation bridge (Phase 3, WS-1).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §4 (A-2
Option 1) as continued by AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-
DISPOSITION-01 §7. This module is a new, unpinned Class-A2 surface.

The bridge sits at the existing workspace-adapter seam consumed by
``DefaultProviderAdapter`` (``chorais/runtime/provider_adapter.py``). It
connects canonically admitted plugin capabilities — discovered through the
canonical admission machinery (``RuntimeRegistryHubBuilder.ingest``) — to the
governed Chord bootstrap execution pathway. It implements the same
``ProviderWorkspaceProtocol`` shape as ``ProviderBackedWorkspaceAdapter`` and
``OllamaWorkspaceBridge``: plugin identities are routed to the admitted
plugin adapter, everything else delegates to the inner adapter unchanged.

Authority boundaries (binding; stop conditions §10 of the I-11 acceptance
disposition and §4.7/§15 of the parent commission):

- No second plugin registry: the ONLY source of registrations is the
  canonical hub built by ``RuntimeRegistryHubBuilder`` with the I-11
  local-development policy.
- No admission, governance or capability-resolution mechanism is created or
  bypassed here: governance refusal happens in ``DefaultToolGovernanceEnforcer``
  BEFORE ``execute_tool`` is reached; the bridge adds no invocation authority.
- Successful loading/admission is not execution permission: a plugin identity
  reaches this bridge only through canonical discovery (``discover_provider``)
  and canonical binding (``bind_target``), and every invocation is still
  validated fail-closed below.
- The frozen intrinsic tool vocabulary is untouched: plugin tool ids are not
  in ``capability_for_tool_id`` and therefore resolve through the existing
  unbound-target path, which requires the tool id to appear in this bridge's
  ``discover_provider`` ``supported_tools``.
- Fail-closed: unknown/unadmitted/unresolved plugin capabilities, mistyped
  arguments and ambiguous carriage fail loudly — never silent success, never
  fallback to an unrelated intrinsic tool, never provider substitution.
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from typing import Any, Mapping, cast

from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.providers.registry import ProviderRegistry

__all__ = [
    "BRIDGE_ENVIRONMENT_VARIABLE",
    "PluginInvocationBridge",
    "PluginInvocationBridgeError",
    "PluginProviderRegistration",
    "create_plugin_invocation_bridge",
]


BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

_BRIDGE_IDENTITY = "chorais.runtime.plugin_invocation_bridge"


class PluginInvocationBridgeError(RuntimeError):
    """Raised when a plugin invocation violates the fail-closed bridge contract."""


@dataclass(frozen=True)
class PluginProviderRegistration:
    """A canonically admitted plugin capability, ready for governed invocation.

    ``adapter`` is the admitted adapter instance from the canonical hub;
    ``version`` is the A-1 exact-match version recorded at admission;
    ``operations`` are the operations declared by the adapter's canonical
    ``capabilities()`` metadata (empty tuple means fail-closed resolution:
    every invocation fails loudly as an unknown capability).
    """

    adapter: Any
    version: str
    operations: tuple[str, ...]
    capabilities_metadata: Mapping[str, Any] = field(default_factory=dict)


class PluginInvocationBridge:
    """Workspace adapter connecting admitted plugin capabilities to the seam.

    Plugin identities are served from the registrations captured from the
    canonical hub at construction; every other provider id is delegated to
    the inner adapter unchanged (composition: bridge outermost → optional
    ``OllamaWorkspaceBridge`` → ``ProviderBackedWorkspaceAdapter`` innermost).
    """

    def __init__(
        self,
        *,
        inner: Any,
        registrations: Mapping[str, PluginProviderRegistration],
        boundary_diagnostics: tuple[Mapping[str, Any], ...] = (),
    ) -> None:
        if inner is None:
            raise PluginInvocationBridgeError(
                "PluginInvocationBridge requires an inner workspace adapter "
                "(fail-closed: the bridge never replaces intrinsic execution)"
            )
        if not registrations or not isinstance(registrations, Mapping):
            raise PluginInvocationBridgeError(
                "PluginInvocationBridge requires at least one canonically "
                "admitted plugin registration (fail-closed: an empty bridge "
                "must not be constructed; the factory returns the inner "
                "adapter unchanged instead)"
            )
        self._inner = inner
        self._registrations: dict[str, PluginProviderRegistration] = dict(registrations)
        self._boundary_diagnostics: tuple[Mapping[str, Any], ...] = tuple(
            dict(item) for item in boundary_diagnostics
        )

    # -- evidence carriage -------------------------------------------------

    @property
    def registered_plugin_identities(self) -> tuple[str, ...]:
        return tuple(sorted(self._registrations))

    @property
    def boundary_diagnostics(self) -> tuple[Mapping[str, Any], ...]:
        return self._boundary_diagnostics

    # -- ProviderWorkspaceProtocol -----------------------------------------

    def discover_provider(
        self, provider_id: str, *, context: Any
    ) -> Mapping[str, Any] | None:
        registration = self._registrations.get(str(provider_id))
        if registration is None:
            return self._inner.discover_provider(provider_id, context=context)
        capabilities_metadata = dict(registration.capabilities_metadata)
        metadata: dict[str, Any] = {
            "provider_name": str(provider_id),
            "provider_version": str(registration.version),
            "enabled": True,
            "capabilities": list(registration.operations),
            "bridge": _BRIDGE_IDENTITY,
        }
        # Carry the adapter's own canonical capabilities metadata through so
        # provenance (plugin identity, distribution, namespace, entry point)
        # reaches the runtime evidence plane (SP-10) without fabrication.
        for key, value in capabilities_metadata.items():
            metadata.setdefault(key, value)
        return {
            "supported_tools": list(registration.operations),
            "supported_models": [],
            "supports_streaming": False,
            "supports_structured_output": False,
            "metadata": metadata,
        }

    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: Any,
    ) -> Any:
        registration = self._registrations.get(str(provider_id))
        if registration is None:
            return self._inner.execute_tool(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=arguments,
                context=context,
            )
        return self._execute_plugin_tool(
            registration,
            tool_id=tool_id,
            provider_id=str(provider_id),
            arguments=arguments,
        )

    # -- plugin invocation ---------------------------------------------------

    def _execute_plugin_tool(
        self,
        registration: PluginProviderRegistration,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Any,
    ) -> Any:
        if not isinstance(arguments, Mapping):
            raise PluginInvocationBridgeError(
                f"plugin invocation arguments for {provider_id!r}.{tool_id!r} "
                f"must be a mapping; got {type(arguments).__name__} "
                "(fail-closed; EBC-1A)"
            )
        operation_arguments = dict(arguments)
        if "operation" in operation_arguments:
            raise PluginInvocationBridgeError(
                f"plugin invocation arguments for {provider_id!r}.{tool_id!r} "
                "contain an 'operation' key; operation carriage is exclusively "
                "the resolved tool id and authored 'operation' keys are "
                "ambiguous (fail-closed; no silent reinterpretation)"
            )
        if tool_id not in registration.operations:
            raise PluginInvocationBridgeError(
                f"unknown capability {tool_id!r} for plugin {provider_id!r}; "
                f"declared operations are {list(registration.operations)} "
                "(fail-closed; SP-09: no fallback, no synthetic success)"
            )

        invocation_id = self._deterministic_invocation_id(
            provider_id=provider_id,
            tool_id=tool_id,
            arguments=operation_arguments,
        )
        request = ProviderRequest(
            provider_name=provider_id,
            model_name=None,
            signal=ProviderSignal(
                text=json.dumps(
                    {"operation": tool_id, "arguments": operation_arguments},
                    sort_keys=True,
                    separators=(",", ":"),
                ),
                source="user",
            ),
            parameters={"operation": tool_id, "arguments": operation_arguments},
            metadata={
                "invocation_id": invocation_id,
                "bridge": _BRIDGE_IDENTITY,
            },
        )
        result = registration.adapter.invoke(request)
        return self._canonicalise_result(
            result,
            provider_id=provider_id,
            tool_id=tool_id,
            invocation_id=invocation_id,
        )

    @staticmethod
    def _deterministic_invocation_id(
        *, provider_id: str, tool_id: str, arguments: Mapping[str, Any]
    ) -> str:
        try:
            canonical = json.dumps(arguments, sort_keys=True, separators=(",", ":"))
        except (TypeError, ValueError):
            canonical = repr(
                {key: arguments[key] for key in sorted(arguments, key=str)}
            )
        payload = "\x1f".join((provider_id, tool_id, canonical))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @staticmethod
    def _canonicalise_result(
        result: Any,
        *,
        provider_id: str,
        tool_id: str,
        invocation_id: str,
    ) -> dict[str, Any]:
        # Minimal structural validation: a result that does not carry the
        # canonical response fields fails loudly instead of being silently
        # wrapped as success.
        provider_name = getattr(result, "provider_name", None)
        output_text = getattr(result, "output_text", None)
        if not isinstance(provider_name, str) or not provider_name:
            raise PluginInvocationBridgeError(
                f"plugin {provider_id!r}.{tool_id!r} returned a result without "
                "a non-empty provider_name (fail-closed; no silent success)"
            )
        if not isinstance(output_text, str):
            raise PluginInvocationBridgeError(
                f"plugin {provider_id!r}.{tool_id!r} returned a result without "
                "string output_text (fail-closed; no silent success)"
            )
        raw_output = getattr(result, "raw_output", None)
        metadata = getattr(result, "metadata", None)
        model_name = getattr(result, "model_name", None)
        latency_ms = getattr(result, "latency_ms", None)
        canonical: dict[str, Any] = {
            "provider_name": provider_name,
            "model_name": model_name if isinstance(model_name, str) else None,
            "output_text": output_text,
            "raw_output": dict(raw_output) if isinstance(raw_output, Mapping) else {},
            "metadata": dict(metadata) if isinstance(metadata, Mapping) else {},
            "latency_ms": latency_ms if isinstance(latency_ms, (int, float)) else 0.0,
            "invocation_id": invocation_id,
            "bridge": _BRIDGE_IDENTITY,
        }
        return canonical


def _policy_from_environment() -> dict[str, Any] | None:
    """Read the I-11 local-development plugin policy from the environment.

    Absent or empty → ``None`` (strict loading posture; the factory returns
    the inner adapter unchanged). Malformed JSON or a non-mapping value fails
    loudly — never silently ignored (I11-25/I11-26 posture; record-field
    validation remains with the admission normaliser, which is also loud).
    """
    raw = os.environ.get(BRIDGE_ENVIRONMENT_VARIABLE)
    if raw is None or not raw.strip():
        return None
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"{BRIDGE_ENVIRONMENT_VARIABLE} is not valid JSON: {exc} "
            "(fail-closed; malformed local-development plugin policy is never "
            "silently ignored)"
        ) from exc
    if not isinstance(value, dict):
        raise ValueError(
            f"{BRIDGE_ENVIRONMENT_VARIABLE} must decode to a mapping of "
            f"entry-point names to policy records; got {type(value).__name__} "
            "(fail-closed)"
        )
    return value


def _build_registrations(hub: Any) -> dict[str, PluginProviderRegistration]:
    registrations: dict[str, PluginProviderRegistration] = {}
    # The hub types ``providers`` as the narrow RuntimeRegistry protocol; the
    # concrete canonical ProviderRegistry carries the entry-level version
    # access used here. Import-only consumption: registry.py is not modified.
    providers = cast(ProviderRegistry, hub.providers)
    for name in providers.list_providers():
        entry = providers.get_entry(name)
        adapter = providers.get(name)
        version = str(getattr(entry, "version", "") or "").strip()
        if not version:
            raise PluginInvocationBridgeError(
                f"admitted plugin {name!r} has no recorded version (fail-closed; "
                "A-1 exact-match identity requires a declared version)"
            )
        capabilities_metadata: dict[str, Any] = {}
        operations: tuple[str, ...] = ()
        capabilities = adapter.capabilities()
        raw_metadata = getattr(capabilities, "metadata", None)
        if isinstance(raw_metadata, Mapping):
            capabilities_metadata = dict(raw_metadata)
        raw_operations = capabilities_metadata.get("operations")
        if isinstance(raw_operations, (list, tuple)) and all(
            isinstance(op, str) and op.strip() for op in raw_operations
        ):
            operations = tuple(dict.fromkeys(str(op) for op in raw_operations))
        # Otherwise operations stay empty: fail-closed resolution (every
        # invocation fails loudly as an unknown capability) rather than a
        # silent broad grant.
        registrations[str(name)] = PluginProviderRegistration(
            adapter=adapter,
            version=version,
            operations=operations,
            capabilities_metadata=capabilities_metadata,
        )
    return registrations


def create_plugin_invocation_bridge(
    *, inner: Any, policy: Mapping[str, Mapping[str, Any]] | None = None
) -> Any:
    """Build the bridge over ``inner`` when canonically admitted plugins exist.

    The canonical hub is built through ``RuntimeRegistryHubBuilder.ingest``
    with the I-11 local-development policy (explicit argument, or the
    ``CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`` environment variable). With no
    policy or no admitted providers, ``inner`` is returned unchanged so the
    bootstrap behaviour is byte-identical to the pre-bridge pathway.

    This factory grants no authority: it consumes the canonical admission
    machinery and its recorded decisions, nothing else.
    """
    effective_policy = policy if policy is not None else _policy_from_environment()
    # Lazy import: admission.py is a large certified surface and the runtime
    # module must not create import-order coupling with it.
    from chorais.execution.admission import RuntimeRegistryHubBuilder

    hub = RuntimeRegistryHubBuilder().ingest(
        local_development_plugins=effective_policy
    ).build()
    providers = cast(ProviderRegistry, hub.providers)
    if not providers.list_providers():
        return inner
    registrations = _build_registrations(hub)
    return PluginInvocationBridge(
        inner=inner,
        registrations=registrations,
        boundary_diagnostics=tuple(
            dict(item) for item in (getattr(hub, "boundary_diagnostics", ()) or ())
        ),
    )
