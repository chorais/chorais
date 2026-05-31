from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from .contracts import canonical_family_name
from .errors import RegistrySafetyError, RegistryVerificationError
from .loader import RegistryLoader
from .resolver import RegistryResolver
from .sync_adapter import RegistrySyncAdapter

VerificationHook = Callable[[dict[str, Any]], None]
SafetyHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class RegistryHubRuntime:
    families: dict[str, dict[str, Any]] = field(default_factory=dict)
    local_instance_id: str = "local"
    loader: RegistryLoader = field(init=False)
    resolver: RegistryResolver = field(init=False)
    sync_adapter: RegistrySyncAdapter = field(init=False)
    verification_hooks: dict[str, list[VerificationHook]] = field(init=False)
    safety_hooks: dict[str, list[SafetyHook]] = field(init=False)

    def __post_init__(self) -> None:
        self.loader = RegistryLoader(self.families, local_instance_id=self.local_instance_id)
        self.families = self.loader.load()
        self.resolver = RegistryResolver(self.families, local_instance_id=self.local_instance_id)
        self.sync_adapter = RegistrySyncAdapter(local_instance_id=self.local_instance_id)
        self.verification_hooks = {"pre": [], "post": []}
        self.safety_hooks = {"pre": [], "post": []}

    def load(self) -> dict[str, dict[str, list[dict[str, Any]]]]:
        self.families = self.loader.load()
        self.resolver.entries = self.families
        return self.families

    def lookup(
        self,
        family: str,
        entry_id: str,
        *,
        requested_version: str | None = None,
        capability: str | None = None,
        metadata_requirements: dict[str, Any] | None = None,
        requester_instance: str | None = None,
        cross_instance_reference: dict[str, Any] | None = None,
        allow_private: bool = False,
    ) -> dict[str, Any]:
        context = {
            "family": canonical_family_name(family),
            "entry_id": entry_id,
            "requested_version": requested_version,
            "capability": capability,
            "metadata_requirements": metadata_requirements or {},
            "requester_instance": requester_instance or self.local_instance_id,
            "cross_instance_reference": cross_instance_reference or {},
            "allow_private": allow_private,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        resolved = self.resolver.resolve(
            family,
            entry_id,
            requested_version=requested_version,
            capability=capability,
            metadata_requirements=metadata_requirements,
            requester_instance=requester_instance,
            cross_instance_reference=cross_instance_reference,
            allow_private=allow_private,
        )
        context["resolved"] = resolved
        self._run_verification("post", context)
        self._run_safety("post", context)
        return resolved

    def sync(self, payload: Any) -> dict[str, Any]:
        family_name = ""
        if isinstance(payload, dict) and "family" in payload:
            try:
                family_name = canonical_family_name(str(payload.get("family", "")))
            except Exception:
                family_name = ""
        context = {
            "family": family_name,
            "sync_payload": payload,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        result = self.sync_adapter.sync(payload, families=self.families)
        self.resolver.entries = self.families
        context["sync_result"] = result
        self._run_verification("post", context)
        self._run_safety("post", context)
        return result

    def enforce_safety(self, payload: Any) -> None:
        context = payload if isinstance(payload, dict) else {"payload": payload}
        self._run_safety("pre", context)
        self._run_safety("post", context)

    def verify(self, payload: Any) -> None:
        context = payload if isinstance(payload, dict) else {"payload": payload}
        self._run_verification("pre", context)
        self._run_verification("post", context)

    def register_safety_hook(self, phase: str, hook: SafetyHook) -> None:
        if phase not in self.safety_hooks:
            raise RegistrySafetyError(
                code="E-SUT-SAFE-IDENTITY",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: VerificationHook) -> None:
        if phase not in self.verification_hooks:
            raise RegistryVerificationError(
                code="E-SUT-REG-VERIFY-IDENTITY",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.safety_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise RegistrySafetyError(
                    code="E-SUT-SAFE-PRECEDENCE-CONFLICT",
                    message="safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise RegistryVerificationError(
                    code="E-SUT-REG-VERIFY-ENVELOPE",
                    message="verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc


__all__ = ["RegistryHubRuntime"]
