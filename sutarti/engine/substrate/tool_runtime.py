from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from .compatibility import CompatibilityChecker
from .contracts import (
    canonicalize_envelope,
    capability_contains,
    enforce_privacy,
    validate_cross_instance_reference,
    validate_hash_and_signature,
    versions_compatible,
)
from .errors import SubstrateContractError, SubstrateSafetyError, SubstrateVerificationError

SubstrateHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class ToolRuntime:
    tools: dict[str, Any] = field(default_factory=dict)
    local_instance_id: str = "local"
    registry_hub: Any | None = None
    compatibility: CompatibilityChecker = field(default_factory=CompatibilityChecker)
    safety_hooks: dict[str, list[SubstrateHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[SubstrateHook]] = field(default_factory=lambda: {"pre": [], "post": []})

    def load(self, name: str, definition: Any) -> None:
        if not isinstance(definition, dict):
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-TOOL-IDENTITY",
                message="tool definition must be a mapping",
            )
        context = {"operation": "load", "name": name, "definition": dict(definition)}
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        envelope = canonicalize_envelope("tool", definition, local_instance_id=self.local_instance_id)
        if name and name != envelope["substrate_id"]:
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-TOOL-IDENTITY",
                message="tool runtime name does not match canonical tool_id",
                details={"name": name, "tool_id": envelope["substrate_id"]},
            )
        self.tools[envelope["substrate_id"]] = envelope
        context["envelope"] = envelope
        self._run_verification("post", context)
        self._run_safety("post", context)

    def get(self, name: str) -> Any:
        return self.resolve(
            name,
            requester_instance=self.local_instance_id,
            allow_private=True,
        )

    def resolve(
        self,
        name: str,
        *,
        requester_instance: str | None,
        requested_version: str | None = None,
        required_capability: str | None = None,
        metadata_requirements: dict[str, Any] | None = None,
        provider_claim: dict[str, Any] | None = None,
        cross_instance_reference: dict[str, Any] | None = None,
        allow_private: bool = False,
    ) -> dict[str, Any]:
        if name not in self.tools:
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-TOOL-IDENTITY",
                message="tool definition not found",
                details={"tool_id": name},
            )
        envelope = dict(self.tools[name])
        context = {
            "operation": "resolve",
            "tool_id": name,
            "requester_instance": requester_instance or self.local_instance_id,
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
                code="E-SUT-TM-VERIFY-TOOL-VERSION",
                message="tool version is incompatible with requested version",
                details={"requested": requested_version, "actual": envelope["substrate_version"]},
            )

        if required_capability is not None and not capability_contains(envelope, required_capability):
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                message="tool capability is not available",
                details={"capability": required_capability},
            )

        if metadata_requirements is not None:
            metadata = envelope.get("metadata", {})
            if not isinstance(metadata, dict):
                raise SubstrateContractError(
                    code="E-SUT-TM-VERIFY-TOOL-METADATA",
                    message="tool metadata is invalid",
                )
            for key, expected in metadata_requirements.items():
                if metadata.get(key) != expected:
                    raise SubstrateContractError(
                        code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                        message="tool metadata compatibility mismatch",
                        details={"key": key, "expected": expected, "actual": metadata.get(key)},
                    )

        if provider_claim is not None:
            self.compatibility.tool_provider_compatible(envelope, provider_claim)

        if cross_instance_reference is not None:
            validate_cross_instance_reference(envelope, cross_instance_reference)

        context["resolved"] = envelope
        self._run_verification("post", context)
        self._run_safety("post", context)
        return envelope

    def invocation_eligible(self, name: str, invocation_metadata: dict[str, Any]) -> bool:
        envelope = self.resolve(name, requester_instance=self.local_instance_id, allow_private=True)
        eligibility = envelope.get("metadata", {}).get("eligibility", {})
        if not isinstance(eligibility, dict):
            return True
        for key, expected in eligibility.items():
            if invocation_metadata.get(key) != expected:
                return False
        return True

    def verify(self, payload: Any) -> None:
        if not isinstance(payload, dict):
            raise SubstrateVerificationError(
                code="E-SUT-TM-VERIFY-TOOL-METADATA",
                message="tool verification payload must be mapping",
            )
        envelope = canonicalize_envelope("tool", payload, local_instance_id=self.local_instance_id)
        validate_hash_and_signature(envelope, local_instance_id=self.local_instance_id)

    def register_safety_hook(self, phase: str, hook: SubstrateHook) -> None:
        if phase not in self.safety_hooks:
            raise SubstrateSafetyError(
                code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: SubstrateHook) -> None:
        if phase not in self.verification_hooks:
            raise SubstrateVerificationError(
                code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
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
                    code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                    message="tool safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise SubstrateVerificationError(
                    code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                    message="tool verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc


__all__ = ["ToolRuntime"]
