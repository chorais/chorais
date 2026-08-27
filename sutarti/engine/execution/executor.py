from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Callable
from typing import Any

from ..communication.signer import CanonicalSigner
from ..communication.verifier import CanonicalVerifier
from ..registry.hub import RegistryHubRuntime
from ..substrate.substrate_state import SubstrateState
from .backoff import BackoffPolicy
from .envelope_builder import ExecutionEnvelopeBuilder
from .errors import (
    CrossInstanceExecutionError,
    ExecutionContractError,
    ExecutionSafetyError,
    ExecutionVerificationError,
)
from .lineage import LineageBuilder
from .retry import RetryPolicy
from .scheduler import ExecutionScheduler

ExecutionHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class ExecutorRuntime:
    scheduler: ExecutionScheduler = field(default_factory=ExecutionScheduler)
    retry_policy: RetryPolicy = field(default_factory=RetryPolicy)
    backoff_policy: BackoffPolicy = field(default_factory=BackoffPolicy)
    envelope_builder: ExecutionEnvelopeBuilder = field(default_factory=ExecutionEnvelopeBuilder)
    lineage_builder: LineageBuilder = field(default_factory=LineageBuilder)
    local_instance_id: str = "local"
    registry_hub: RegistryHubRuntime = field(default_factory=RegistryHubRuntime)
    substrate_runtime: dict[str, Any] | None = None
    sync_runtime: Any | None = None
    communication_runtime: dict[str, Any] | None = None
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: CanonicalVerifier = field(default_factory=CanonicalVerifier)
    chorais_runtime_hub: Any | None = None
    chorais_execution_engine: Any | None = None
    delegation_mode: str = "permissive"
    safety_hooks: dict[str, list[ExecutionHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[ExecutionHook]] = field(default_factory=lambda: {"pre": [], "post": []})

    def execute(
        self,
        steps: list[Any],
        *,
        registry_hub: RegistryHubRuntime | None = None,
        substrate: SubstrateState | None = None,
        logical_time: int = 0,
        execution_id: str | None = None,
        remote_claim: dict[str, Any] | None = None,
        requester_instance: str | None = None,
    ) -> dict[str, Any]:
        if not isinstance(steps, list) or not steps:
            raise ExecutionContractError(
                code="E-SUT-EXEC-SCHED-IDENTITY",
                message="steps must be a non-empty list",
            )
        active_registry = registry_hub or self.registry_hub
        active_substrate = substrate or (self.substrate_runtime or {}).get("state")
        resolved_substrate_runtime = self.substrate_runtime or {}
        requester = requester_instance or self.local_instance_id

        context = {
            "operation": "execute",
            "step_count": len(steps),
            "logical_time": logical_time,
            "requester_instance": requester,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)

        ordered = self.scheduler.order(steps)
        schedule = self.scheduler.plan(ordered)

        resolved_execution_id = execution_id or self.signer.canonical_hash(
            {
                "steps": ordered,
                "logical_time": int(logical_time),
            },
            apply_redaction=False,
        )[:24]

        lineage = self.lineage_builder.build(
            {"steps": ordered},
            execution_id=resolved_execution_id,
            logical_time=int(logical_time),
            source_instance=requester,
        )
        self.lineage_builder.verify(lineage)

        retry_plan = [
            self.retry_policy.retry_envelope(attempt=0, error_code=None, backoff=self.backoff_policy)
            for _ in ordered
        ]
        backoff_metadata = self.backoff_policy.metadata_for(self.retry_policy.attempts)

        resolutions = self._resolve_dependencies(ordered, active_registry, resolved_substrate_runtime)
        envelope = self.envelope_builder.build(
            {
                "steps": ordered,
                "schedule": schedule,
                "resolutions": resolutions,
            },
            execution_id=resolved_execution_id,
            step_id="execution.plan",
            step_version="1.0.0",
            lineage=lineage,
            input_metadata={"step_count": len(ordered), "requester_instance": requester},
            output_metadata={"status": "planned", "batch_count": len(schedule)},
            safety_metadata={
                "profile": "execution",
                "cross_instance": bool(remote_claim),
                "registry_bound": active_registry is not None,
                "substrate_bound": active_substrate is not None,
            },
            timing_metadata={"logical_time": int(logical_time), "batch_count": len(schedule)},
            retry_metadata={
                "policy": {
                    "attempts": self.retry_policy.attempts,
                    "retryable_errors": list(self.retry_policy.retryable_errors),
                },
                "backoff": backoff_metadata,
            },
            instance_id=requester,
        )
        self.envelope_builder.verify(envelope, local_instance_id=self.local_instance_id)

        if remote_claim is not None:
            self.verify_cross_instance_claim(envelope, remote_claim)

        context["execution_id"] = resolved_execution_id
        context["ordered_steps"] = ordered
        context["schedule"] = schedule
        context["retry_plan"] = retry_plan
        context["lineage"] = lineage
        context["envelope"] = envelope
        self._run_verification("post", context)
        self._run_safety("post", context)

        return {
            "ordered_steps": ordered,
            "schedule": schedule,
            "retry_plan": retry_plan,
            "backoff_metadata": backoff_metadata,
            "lineage": lineage,
            "envelope": envelope,
            "resolutions": resolutions,
            "registry_hub": registry_hub,
            "substrate": substrate,
            "execution_id": resolved_execution_id,
            "sync_runtime": self.sync_runtime,
        }

    def verify_cross_instance_claim(self, local_envelope: dict[str, Any], remote_claim: dict[str, Any]) -> None:
        if not isinstance(remote_claim, dict):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-MISMATCH",
                message="remote claim must be a mapping",
            )
        required = ("instance_id", "envelope", "version", "capabilities", "metadata", "privacy")
        missing = [field for field in required if field not in remote_claim]
        if missing:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-MISMATCH",
                message="remote claim is missing required fields",
                details={"missing": missing},
            )

        remote_instance = str(remote_claim.get("instance_id", ""))
        if not remote_instance:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-IDENTITY-MISMATCH",
                message="remote instance identity is missing",
            )

        local_version = str(local_envelope.get("envelope_version", "1.0"))
        remote_version = str(remote_claim.get("version", ""))
        if not self._versions_compatible(remote_version, local_version):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-VERSION-MISMATCH",
                message="remote execution version is incompatible",
                details={"local_version": local_version, "remote_version": remote_version},
            )

        remote_envelope = remote_claim.get("envelope")
        if not isinstance(remote_envelope, dict):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-MISMATCH",
                message="remote envelope must be a mapping",
            )
        self.envelope_builder.verify(remote_envelope, local_instance_id=self.local_instance_id)

        if str(remote_envelope.get("execution_id", "")) != str(local_envelope.get("execution_id", "")):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-MISMATCH",
                message="remote execution_id does not match local execution",
            )

        capabilities = remote_claim.get("capabilities")
        if not isinstance(capabilities, list) or "execute" not in [str(item) for item in capabilities]:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-CAPABILITY",
                message="remote execution capability is incompatible",
            )

        metadata = remote_claim.get("metadata")
        if not isinstance(metadata, dict):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-METADATA",
                message="remote metadata must be a mapping",
            )
        local_lane = str(local_envelope.get("safety_metadata", {}).get("lane", "stable"))
        remote_lane = str(metadata.get("lane", "stable"))
        if local_lane != remote_lane:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-XI-METADATA",
                message="remote metadata compatibility mismatch",
                details={"local_lane": local_lane, "remote_lane": remote_lane},
            )

        privacy = remote_claim.get("privacy")
        if not isinstance(privacy, dict):
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-PRIVACY-VIOLATION",
                message="remote privacy metadata must be a mapping",
            )
        mode = str(privacy.get("mode", "private"))
        exported = bool(privacy.get("exported", False))
        if remote_instance != self.local_instance_id and mode == "private":
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-PRIVACY-VIOLATION",
                message="private remote execution cannot be consumed cross-instance",
            )
        if mode == "explicit_export" and not exported:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-PRIVACY-VIOLATION",
                message="explicit export remote execution requires exported metadata",
            )

    def register_safety_hook(self, phase: str, hook: ExecutionHook) -> None:
        if phase not in self.safety_hooks:
            raise ExecutionSafetyError(
                code="E-SUT-EXEC-SAFETY",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: ExecutionHook) -> None:
        if phase not in self.verification_hooks:
            raise ExecutionVerificationError(
                code="E-SUT-EXEC-VERIFY",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _resolve_dependencies(
        self,
        ordered_steps: list[dict[str, Any]],
        registry_hub: RegistryHubRuntime,
        substrate_runtime: dict[str, Any],
    ) -> dict[str, Any]:
        registry_resolutions: list[dict[str, Any]] = []
        tool_resolutions: list[dict[str, Any]] = []
        memory_resolutions: list[dict[str, Any]] = []

        tool_runtime = substrate_runtime.get("tool_runtime") if isinstance(substrate_runtime, dict) else None
        memory_runtime = substrate_runtime.get("memory_runtime") if isinstance(substrate_runtime, dict) else None

        for step in ordered_steps:
            if not isinstance(step, dict):
                continue
            registry_ref = step.get("registry_ref")
            if isinstance(registry_ref, dict) and registry_hub is not None:
                family = str(registry_ref.get("family", ""))
                entry_id = str(registry_ref.get("entry_id", ""))
                if family and entry_id:
                    registry_resolutions.append(
                        self._stable_dependency_projection(
                            registry_hub.lookup(
                                family,
                                entry_id,
                                requested_version=registry_ref.get("requested_version"),
                                capability=registry_ref.get("capability"),
                                metadata_requirements=registry_ref.get("metadata_requirements"),
                                requester_instance=self.local_instance_id,
                                allow_private=True,
                            )
                        )
                    )

            tool_id = step.get("tool_id")
            if isinstance(tool_id, str) and tool_id and tool_runtime is not None:
                self._attempt_chorais_dependency(category="providers", entry_id=tool_id)
                tool_resolutions.append(
                    self._stable_dependency_projection(
                        tool_runtime.resolve(
                            tool_id,
                            requester_instance=self.local_instance_id,
                            required_capability="invoke",
                            allow_private=True,
                        )
                    )
                )

            memory_id = step.get("memory_id")
            if isinstance(memory_id, str) and memory_id and memory_runtime is not None:
                self._attempt_chorais_dependency(category="memory", entry_id=memory_id)
                memory_resolutions.append(
                    self._stable_dependency_projection(
                        memory_runtime.resolve(
                            memory_id,
                            requester_instance=self.local_instance_id,
                            access_mode="read",
                            allow_private=True,
                        )
                    )
                )

        return {
            "registry": registry_resolutions,
            "tools": tool_resolutions,
            "memory": memory_resolutions,
        }

    def _stable_dependency_projection(self, value: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(value, dict):
            return {"value": value}
        keys = (
            "family",
            "registry_id",
            "registry_version",
            "substrate_type",
            "substrate_id",
            "substrate_version",
            "tool_id",
            "tool_version",
            "memory_id",
            "memory_version",
            "contract_version",
        )
        projection = {key: value[key] for key in keys if key in value}
        if projection:
            return projection
        for key, item in value.items():
            if key in {"instance_id", "claim_hash", "signature", "metadata", "provenance", "timing_metadata"}:
                continue
            projection[key] = item
        return projection

    def _attempt_chorais_dependency(self, *, category: str, entry_id: str) -> None:
        if self.chorais_runtime_hub is None:
            self._handle_delegation_failure(
                code="E-SUT-EXEC-DELEGATION",
                message="chorais runtime hub unavailable for dependency delegation",
                details={"category": category, "entry_id": entry_id},
            )
            return
        try:
            self.chorais_runtime_hub.get_entry(category, entry_id)
        except Exception as exc:
            self._handle_delegation_failure(
                code="E-SUT-EXEC-DELEGATION",
                message="chorais dependency delegation failed",
                details={"category": category, "entry_id": entry_id, "error": str(exc)},
            )

    def _handle_delegation_failure(self, *, code: str, message: str, details: dict[str, Any]) -> None:
        if str(self.delegation_mode).lower() == "strict":
            raise ExecutionVerificationError(code=code, message=message, details=details)
        warnings.warn(f"{message}; proceeding with local substrate fallback", RuntimeWarning, stacklevel=3)

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.safety_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise ExecutionSafetyError(
                    code="E-SUT-EXEC-SAFETY",
                    message="execution safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise ExecutionVerificationError(
                    code="E-SUT-EXEC-VERIFY",
                    message="execution verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _versions_compatible(self, candidate: str, requested: str) -> bool:
        left = self._parse_version(candidate)
        right = self._parse_version(requested)
        return left[0] == right[0] and left[1] >= right[1]

    def _parse_version(self, version: str) -> tuple[int, int, int]:
        parts = version.split(".")
        if len(parts) < 2:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-VERSION-MISMATCH",
                message="version must include major.minor",
                details={"version": version},
            )
        try:
            major = int(parts[0])
            minor = int(parts[1])
            patch = int(parts[2]) if len(parts) > 2 else 0
        except ValueError as exc:
            raise CrossInstanceExecutionError(
                code="E-SUT-EXEC-VERSION-MISMATCH",
                message="version includes non-numeric components",
                details={"version": version},
            ) from exc
        return (major, minor, patch)


__all__ = ["ExecutorRuntime"]
