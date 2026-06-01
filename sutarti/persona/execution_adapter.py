from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.execution.executor import ExecutorRuntime
from .errors import PersonaExecutionError
from .memory_adapter import PersonaMemoryAdapter
from .registry import PersonaRegistry
from .safety import PersonaSafetyEnforcer
from .verification import PersonaVerifier
from ..scena.execution_adapter import ScenaExecutionAdapter


@dataclass(slots=True)
class PersonaExecutionAdapter:
    registry: PersonaRegistry
    memory: PersonaMemoryAdapter | None = None
    scena: ScenaExecutionAdapter | None = None
    safety: PersonaSafetyEnforcer = field(default_factory=PersonaSafetyEnforcer)
    verifier: PersonaVerifier = field(default_factory=PersonaVerifier)

    def execute(
        self,
        executor: ExecutorRuntime,
        *,
        persona_id: str,
        steps: list[Any],
        logical_time: int = 0,
        requester_instance: str | None = None,
        registry_hub: Any | None = None,
        substrate: Any | None = None,
        execution_id: str | None = None,
        remote_claim: dict[str, Any] | None = None,
        persona_version: str | None = None,
        metadata: dict[str, Any] | None = None,
        memory_operations: list[dict[str, Any]] | None = None,
        scena_request: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        request = {
            "persona_id": persona_id,
            "persona_version": persona_version or "",
            "steps": steps,
            "metadata": metadata or {"visibility": {"mode": "public", "exported": True}},
            "required_capability": "execute",
        }
        self.verifier.verify_execution_request(request)
        contract = self.registry.lookup(persona_id)
        self.verifier.verify_contract(contract)
        self.safety.enforce_execution_request(
            contract,
            {
                **request,
                "persona_version": persona_version or contract.persona_version,
            },
        )

        before_operations: list[dict[str, Any]] = []
        after_operations: list[dict[str, Any]] = []
        for operation in memory_operations or []:
            if not isinstance(operation, dict):
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-MEMORY",
                    message="persona memory operation must be a mapping",
                    details={"persona_id": contract.persona_id},
                )
            phase = str(operation.get("phase", "before") or "before")
            if phase == "after":
                after_operations.append(dict(operation))
            else:
                before_operations.append(dict(operation))

        memory_results: list[dict[str, Any]] = []
        if self.memory is not None and before_operations:
            memory_results.extend(self.memory.apply_operations(before_operations))
        memory_state_before: list[dict[str, Any]] = []
        if self.memory is not None:
            memory_state_before = self.memory.memory_state(contract.persona_id)

        scena_result: dict[str, Any] | None = None
        if scena_request is not None:
            if not isinstance(scena_request, dict):
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-SCENA",
                    message="persona scena request must be a mapping",
                    details={"persona_id": contract.persona_id},
                )
            if self.scena is None:
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-SCENA",
                    message="persona scena runtime is not loaded",
                    details={"persona_id": contract.persona_id},
                )
            scena_result = self.scena.execute(
                executor,
                scena_id=str(scena_request.get("scena_id", "")),
                scena_version=str(scena_request.get("scena_version", "")) or None,
                logical_time=int(scena_request.get("logical_time", logical_time)),
                requester_instance=requester_instance,
                registry_hub=registry_hub,
                substrate=substrate,
                metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {},
                decision_inputs=dict(scena_request.get("decision_inputs", {})) if isinstance(scena_request.get("decision_inputs", {}), dict) else {},
                persona_id=contract.persona_id,
                persona_adapter=self,
                persona_context={
                    "persona_id": contract.persona_id,
                    "persona_version": contract.persona_version,
                    "persona_hash": contract.contract_hash,
                },
                memory_context={"state": memory_state_before, "operations": memory_results},
            )

        try:
            result = executor.execute(
                steps,
                registry_hub=registry_hub,
                substrate=substrate,
                logical_time=logical_time,
                execution_id=execution_id,
                remote_claim=remote_claim,
                requester_instance=requester_instance,
            )
        except Exception as exc:
            raise PersonaExecutionError(
                code="E-SUT-PER-EXEC",
                message="persona execution failed before envelope adaptation",
                details={"persona_id": contract.persona_id, "error": str(exc)},
            ) from exc

        envelope = result.get("envelope")
        if not isinstance(envelope, dict):
            raise PersonaExecutionError(
                code="E-SUT-PER-EXEC",
                message="execution runtime returned malformed envelope",
                details={"persona_id": contract.persona_id},
            )
        memory_state: list[dict[str, Any]] = []
        if self.memory is not None:
            if after_operations:
                memory_results.extend(self.memory.apply_operations(after_operations))
            memory_state = self.memory.memory_state(contract.persona_id)
        adapted = self._inject_persona_metadata(executor, envelope, contract, metadata or {}, memory_state, memory_results, scena_result)
        result["envelope"] = adapted
        result["persona_id"] = contract.persona_id
        result["persona_hash"] = contract.contract_hash
        result["persona_memory_state"] = memory_state
        if memory_results:
            result["persona_memory_operations"] = memory_results
        if scena_result is not None:
            result["persona_scena"] = {
                "scena_id": scena_result.get("scena_id"),
                "scena_hash": scena_result.get("scena_hash"),
                "scena_nodes_executed": scena_result.get("scena_nodes_executed", []),
            }
        return result

    def _inject_persona_metadata(
        self,
        executor: ExecutorRuntime,
        envelope: dict[str, Any],
        contract: Any,
        metadata: dict[str, Any],
        memory_state: list[dict[str, Any]],
        memory_results: list[dict[str, Any]],
        scena_result: dict[str, Any] | None,
    ) -> dict[str, Any]:
        adapted = dict(envelope)
        input_metadata = dict(adapted.get("input_metadata", {}))
        safety_metadata = dict(adapted.get("safety_metadata", {}))
        metadata_block = dict(adapted.get("metadata", {}))
        input_metadata["persona"] = {
            "persona_id": contract.persona_id,
            "persona_version": contract.persona_version,
            "persona_name": contract.persona_name,
            "persona_hash": contract.contract_hash,
            "capabilities": list(contract.capabilities),
        }
        input_metadata["persona_memory_state"] = memory_state
        if scena_result is not None:
            input_metadata["scena"] = {
                "scena_id": scena_result.get("scena_id"),
                "scena_hash": scena_result.get("scena_hash"),
                "executed_nodes": scena_result.get("scena_nodes_executed", []),
            }
        safety_metadata["persona_id"] = contract.persona_id
        safety_metadata["persona_version"] = contract.persona_version
        safety_metadata["persona_hash"] = contract.contract_hash
        safety_metadata["persona_memory_operations"] = memory_results
        if scena_result is not None:
            safety_metadata["scena_id"] = scena_result.get("scena_id")
            safety_metadata["scena_hash"] = scena_result.get("scena_hash")
        metadata_block["persona"] = {
            "persona_id": contract.persona_id,
            "persona_version": contract.persona_version,
            "persona_hash": contract.contract_hash,
            "metadata": metadata,
        }
        metadata_block["persona_memory"] = {
            "state": memory_state,
            "operations": memory_results,
        }
        if scena_result is not None:
            metadata_block["scena"] = {
                "scena_id": scena_result.get("scena_id"),
                "scena_hash": scena_result.get("scena_hash"),
                "executed_nodes": scena_result.get("scena_nodes_executed", []),
            }
        metadata_block.setdefault("visibility", {"mode": "private", "exported": False})
        adapted["input_metadata"] = executor.envelope_builder._canonicalize_mapping(input_metadata)
        adapted["safety_metadata"] = executor.envelope_builder._canonicalize_mapping(safety_metadata)
        adapted["metadata"] = executor.envelope_builder._canonicalize_mapping(metadata_block)
        projection = executor.envelope_builder.canonical_projection(adapted)
        claim_hash = executor.signer.canonical_hash(projection, apply_redaction=False)
        adapted["envelope_id"] = claim_hash[:24]
        adapted["claim_hash"] = claim_hash
        adapted["signature"] = claim_hash
        executor.envelope_builder.verify(adapted, local_instance_id=executor.local_instance_id)
        return executor.envelope_builder._canonicalize_mapping(adapted)


__all__ = ["PersonaExecutionAdapter"]
