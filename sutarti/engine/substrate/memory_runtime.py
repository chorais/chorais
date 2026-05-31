from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from .compatibility import CompatibilityChecker
from .contracts import (
    access_rule_allows,
    canonicalize_envelope,
    enforce_privacy,
    validate_cross_instance_reference,
    validate_hash_and_signature,
    versions_compatible,
)
from .errors import SubstrateContractError, SubstrateSafetyError, SubstrateVerificationError

SubstrateHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class MemoryRuntime:
    memories: dict[str, Any] = field(default_factory=dict)
    local_instance_id: str = "local"
    registry_hub: Any | None = None
    compatibility: CompatibilityChecker = field(default_factory=CompatibilityChecker)
    safety_hooks: dict[str, list[SubstrateHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[SubstrateHook]] = field(default_factory=lambda: {"pre": [], "post": []})

    def load(self, name: str, definition: Any) -> None:
        if not isinstance(definition, dict):
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-MEMORY-IDENTITY",
                message="memory definition must be a mapping",
            )
        context = {"operation": "load", "name": name, "definition": dict(definition)}
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        envelope = canonicalize_envelope("memory", definition, local_instance_id=self.local_instance_id)
        if name and name != envelope["substrate_id"]:
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-MEMORY-IDENTITY",
                message="memory runtime name does not match canonical memory_id",
                details={"name": name, "memory_id": envelope["substrate_id"]},
            )
        self.memories[envelope["substrate_id"]] = envelope
        context["envelope"] = envelope
        self._run_verification("post", context)
        self._run_safety("post", context)

    def get(self, name: str) -> Any:
        return self.resolve(
            name,
            requester_instance=self.local_instance_id,
            access_mode="read",
            allow_private=True,
        )

    def resolve(
        self,
        name: str,
        *,
        requester_instance: str | None,
        access_mode: str,
        requested_version: str | None = None,
        metadata_requirements: dict[str, Any] | None = None,
        provider_claim: dict[str, Any] | None = None,
        cross_instance_reference: dict[str, Any] | None = None,
        allow_private: bool = False,
    ) -> dict[str, Any]:
        if name not in self.memories:
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-MEMORY-IDENTITY",
                message="memory definition not found",
                details={"memory_id": name},
            )
        envelope = dict(self.memories[name])
        context = {
            "operation": "resolve",
            "memory_id": name,
            "requester_instance": requester_instance or self.local_instance_id,
            "access_mode": access_mode,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)

        enforce_privacy(
            envelope,
            local_instance_id=self.local_instance_id,
            requester_instance=requester_instance,
            allow_private=allow_private,
        )
        validate_hash_and_signature(envelope, local_instance_id=self.local_instance_id)

        if requested_version is not None and not versions_compatible(envelope["substrate_version"], requested_version):
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-MEMORY-VERSION",
                message="memory version is incompatible with requested version",
                details={"requested": requested_version, "actual": envelope["substrate_version"]},
            )

        if not access_rule_allows(envelope, access_mode):
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-MEMORY-ACCESS",
                message="memory access mode is not allowed",
                details={"access_mode": access_mode},
            )

        if metadata_requirements is not None:
            metadata = envelope.get("metadata", {})
            if not isinstance(metadata, dict):
                raise SubstrateContractError(
                    code="E-SUT-TM-VERIFY-MEMORY-METADATA",
                    message="memory metadata is invalid",
                )
            for key, expected in metadata_requirements.items():
                if metadata.get(key) != expected:
                    raise SubstrateContractError(
                        code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                        message="memory metadata compatibility mismatch",
                        details={"key": key, "expected": expected, "actual": metadata.get(key)},
                    )

        if provider_claim is not None:
            self.compatibility.memory_provider_compatible(envelope, provider_claim, access_mode=access_mode)

        if cross_instance_reference is not None:
            validate_cross_instance_reference(envelope, cross_instance_reference)

        context["resolved"] = envelope
        self._run_verification("post", context)
        self._run_safety("post", context)
        return envelope

    def read_eligible(self, name: str, access_metadata: dict[str, Any]) -> bool:
        envelope = self.resolve(name, requester_instance=self.local_instance_id, access_mode="read", allow_private=True)
        policy = envelope.get("metadata", {}).get("read_policy", {})
        if not isinstance(policy, dict):
            return True
        for key, expected in policy.items():
            if access_metadata.get(key) != expected:
                return False
        return True

    def write_eligible(self, name: str, access_metadata: dict[str, Any]) -> bool:
        envelope = self.resolve(name, requester_instance=self.local_instance_id, access_mode="write", allow_private=True)
        policy = envelope.get("metadata", {}).get("write_policy", {})
        if not isinstance(policy, dict):
            return True
        for key, expected in policy.items():
            if access_metadata.get(key) != expected:
                return False
        return True

    def verify(self, payload: Any) -> None:
        if not isinstance(payload, dict):
            raise SubstrateVerificationError(
                code="E-SUT-TM-VERIFY-MEMORY-METADATA",
                message="memory verification payload must be mapping",
            )
        envelope = canonicalize_envelope("memory", payload, local_instance_id=self.local_instance_id)
        validate_hash_and_signature(envelope, local_instance_id=self.local_instance_id)

    def register_safety_hook(self, phase: str, hook: SubstrateHook) -> None:
        if phase not in self.safety_hooks:
            raise SubstrateSafetyError(
                code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: SubstrateHook) -> None:
        if phase not in self.verification_hooks:
            raise SubstrateVerificationError(
                code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.safety_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise SubstrateSafetyError(
                    code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                    message="memory safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise SubstrateVerificationError(
                    code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                    message="memory verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc


__all__ = ["MemoryRuntime"]
