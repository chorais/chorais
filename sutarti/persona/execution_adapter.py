from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Any

from ..engine.execution.executor import ExecutorRuntime
from .errors import PersonaExecutionError
from .memory_adapter import PersonaMemoryAdapter
from .registry import PersonaRegistry
from .safety import PersonaSafetyEnforcer
from .verification import PersonaVerifier
from ..scena.execution_adapter import ScenaExecutionAdapter
from ..persona_scena.runtime import PersonaScenaIntegrationRuntime


@dataclass(slots=True)
class PersonaExecutionAdapter:
    registry: PersonaRegistry
    memory: PersonaMemoryAdapter | None = None
    scena: ScenaExecutionAdapter | None = None
    safety: PersonaSafetyEnforcer = field(default_factory=PersonaSafetyEnforcer)
    verifier: PersonaVerifier = field(default_factory=PersonaVerifier)
    ir_registry: Any | None = None
    ir_execution_mapper: Any | None = None
    persona_scena_runtime: PersonaScenaIntegrationRuntime = field(default_factory=PersonaScenaIntegrationRuntime)
    cluster_registry: Any | None = None
    cluster_adapter: Any | None = None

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
        ir_request: dict[str, Any] | None = None,
        cluster_request: dict[str, Any] | None = None,
        cluster_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        delegation_mode = str(getattr(executor, "delegation_mode", "permissive") or "permissive").lower()
        if delegation_mode not in {"strict", "permissive"}:
            delegation_mode = "permissive"
        if getattr(executor, "chorais_execution_engine", None) is None:
            if delegation_mode == "strict":
                raise PersonaExecutionError(
                    code="E-SUT-DELEGATION-PERSONA",
                    message="strict delegation requires chorais execution engine",
                    details={"persona_id": persona_id, "mode": delegation_mode},
                )
            warnings.warn(
                "chorais execution engine unavailable in persona adapter; falling back to local persona execution",
                RuntimeWarning,
                stacklevel=2,
            )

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

        resolved_cluster_context = dict(cluster_context) if isinstance(cluster_context, dict) else None
        if resolved_cluster_context is None and cluster_request is not None:
            if not isinstance(cluster_request, dict):
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-CLUSTER",
                    message="persona cluster request must be a mapping",
                    details={"persona_id": contract.persona_id},
                )
            if self.cluster_registry is None or self.cluster_adapter is None:
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-CLUSTER",
                    message="persona cluster runtime is not loaded",
                    details={"persona_id": contract.persona_id},
                )
            cluster_id = str(cluster_request.get("cluster_id", "")).strip()
            if cluster_id:
                try:
                    self.cluster_registry.lookup(cluster_id)
                    resolved_cluster_context = self.cluster_adapter.route_request(
                        cluster_id=cluster_id,
                        request={
                            "cluster_id": cluster_id,
                            "route_kind": "persona",
                            "persona_id": contract.persona_id,
                            "scena_id": str(scena_request.get("scena_id", "")) if isinstance(scena_request, dict) else "",
                            "ir_id": str(ir_request.get("ir_id", "")) if isinstance(ir_request, dict) else "",
                            "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip(),
                            "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip(),
                            "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip(),
                            "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip(),
                            "max_attempts": int(cluster_request.get("max_attempts", 2) or 2),
                            "metadata": dict(cluster_request.get("metadata", {})) if isinstance(cluster_request.get("metadata", {}), dict) else {},
                        },
                        logical_time=int(logical_time),
                        source="persona",
                    )
                except Exception as exc:
                    raise PersonaExecutionError(
                        code="E-SUT-PER-EXEC-CLUSTER",
                        message="persona cluster routing failed",
                        details={"persona_id": contract.persona_id, "cluster_id": cluster_id, "error": str(exc)},
                    ) from exc

        ir_context: dict[str, Any] | None = None
        scena_result: dict[str, Any] | None = None
        persona_scena_context: dict[str, Any] | None = None
        try:
            if ir_request is not None:
                if not isinstance(ir_request, dict):
                    raise PersonaExecutionError(
                        code="E-SUT-PER-EXEC-IR",
                        message="persona ir request must be a mapping",
                        details={"persona_id": contract.persona_id},
                    )
                if self.ir_registry is None or self.ir_execution_mapper is None:
                    raise PersonaExecutionError(
                        code="E-SUT-PER-EXEC-IR",
                        message="persona ir runtime is not loaded",
                        details={"persona_id": contract.persona_id},
                    )
                ir_contract = self.ir_registry.lookup(str(ir_request.get("ir_id", "")))
                mapped_ir = self.ir_execution_mapper.map_request(
                    ir_contract,
                    cluster_request={
                        "cluster_id": str(resolved_cluster_context.get("cluster_id", "")),
                        "metadata": {"visibility": {"mode": "public", "exported": True}},
                        "logical_time": int(logical_time),
                        "delegation_mode": delegation_mode,
                        "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip() if isinstance(cluster_request, dict) else "",
                        "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip() if isinstance(cluster_request, dict) else "",
                        "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip() if isinstance(cluster_request, dict) else "",
                        "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip() if isinstance(cluster_request, dict) else "",
                        "max_attempts": int(cluster_request.get("max_attempts", 2) or 2) if isinstance(cluster_request, dict) else 2,
                    }
                    if isinstance(resolved_cluster_context, dict)
                    else None,
                )
                ir_context = {
                    "ir_id": ir_contract.ir_id,
                    "ir_version": ir_contract.ir_version,
                    "ir_type": ir_contract.ir_type,
                    "ir_hash": ir_contract.ir_hash,
                    "ir_request": mapped_ir,
                    "ir_transform": dict(mapped_ir.get("ir_transform", {})) if isinstance(mapped_ir.get("ir_transform", {}), dict) else {},
                }
        except PersonaExecutionError:
            raise
        except Exception as exc:
            raise PersonaExecutionError(
                code="E-SUT-PER-EXEC-IR",
                message="persona ir execution failed",
                details={"persona_id": contract.persona_id, "error": str(exc)},
            ) from exc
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
            try:
                scena_id = str(scena_request.get("scena_id", ""))
                scena_contract = self.scena.registry.lookup(scena_id)
                self.persona_scena_runtime.set_telemetry(getattr(self.scena, "telemetry", None))
                self.persona_scena_runtime.validate_persona_to_scena(
                    persona_contract=contract,
                    scena_contract=scena_contract,
                    scena_request=scena_request,
                    persona_metadata=dict(request.get("metadata", {})) if isinstance(request.get("metadata", {}), dict) else {},
                    memory_context={"state": memory_state_before, "operations": memory_results},
                )
                persona_scena_context = self.persona_scena_runtime.build_envelope(
                    persona_id=contract.persona_id,
                    scena_id=scena_id,
                    persona_metadata={
                        "persona_id": contract.persona_id,
                        "persona_version": contract.persona_version,
                        "persona_hash": contract.contract_hash,
                        "visibility": {"mode": "public", "exported": True},
                    },
                    scena_metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {"visibility": {"mode": "public", "exported": True}},
                    scena_transition_metadata={"direction": "persona_to_scena", "logical_time": int(scena_request.get("logical_time", logical_time))},
                    persona_memory_metadata={"state": memory_state_before, "operations": memory_results},
                )
                scena_result = self.scena.execute(
                    executor,
                    scena_id=scena_id,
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
                    ir_context=ir_context,
                    cluster_context=resolved_cluster_context,
                )
            except PersonaExecutionError:
                raise
            except Exception as exc:
                raise PersonaExecutionError(
                    code="E-SUT-PER-EXEC-SCENA",
                    message="persona scena execution failed",
                    details={"persona_id": contract.persona_id, "error": str(exc)},
                ) from exc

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
        adapted = self._inject_persona_metadata(
            executor,
            envelope,
            contract,
            metadata or {},
            memory_state,
            memory_results,
            scena_result,
            ir_context,
            persona_scena_context,
            resolved_cluster_context,
        )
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
                "integration_envelope": dict(persona_scena_context or {}),
            }
        if ir_context is not None:
            result["ir_id"] = ir_context["ir_id"]
            result["ir_hash"] = ir_context["ir_hash"]
            result["ir_execution_request"] = ir_context["ir_request"]
            result["ir_transform"] = dict(ir_context.get("ir_transform", {}))
        if resolved_cluster_context is not None:
            result["cluster"] = dict(resolved_cluster_context)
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
        ir_context: dict[str, Any] | None,
        persona_scena_context: dict[str, Any] | None,
        cluster_context: dict[str, Any] | None,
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
        if persona_scena_context is not None:
            input_metadata["persona_scena"] = dict(persona_scena_context)
        if ir_context is not None:
            input_metadata["ir"] = ir_context
        if cluster_context is not None:
            input_metadata["cluster"] = dict(cluster_context)
        safety_metadata["persona_id"] = contract.persona_id
        safety_metadata["persona_version"] = contract.persona_version
        safety_metadata["persona_hash"] = contract.contract_hash
        safety_metadata["persona_memory_operations"] = memory_results
        if scena_result is not None:
            safety_metadata["scena_id"] = scena_result.get("scena_id")
            safety_metadata["scena_hash"] = scena_result.get("scena_hash")
        if persona_scena_context is not None:
            safety_metadata["persona_scena_envelope_hash"] = str(persona_scena_context.get("envelope_hash", ""))
        if ir_context is not None:
            safety_metadata["ir_id"] = ir_context["ir_id"]
            safety_metadata["ir_hash"] = ir_context["ir_hash"]
            safety_metadata["ir_transform"] = dict(ir_context.get("ir_transform", {}))
        if cluster_context is not None:
            safety_metadata["cluster_id"] = str(cluster_context.get("cluster_id", ""))
            safety_metadata["cluster_hash"] = str(cluster_context.get("cluster_hash", ""))
            safety_metadata["cluster_node_id"] = str(cluster_context.get("node_id", ""))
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
        if persona_scena_context is not None:
            metadata_block["persona_scena"] = dict(persona_scena_context)
        if ir_context is not None:
            metadata_block["ir"] = ir_context
        if cluster_context is not None:
            metadata_block["cluster"] = dict(cluster_context)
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
