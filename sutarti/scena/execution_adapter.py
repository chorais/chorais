from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from ..engine.execution.executor import ExecutorRuntime
from ..persona.errors import PersonaExecutionError
from ..persona_scena.runtime import PersonaScenaIntegrationRuntime
from ..scena_ir.runtime import ScenaIRIntegrationRuntime
from .contracts import ScenaContract
from .errors import ScenaExecutionError, propagate_execution_error
from .flow_control import ScenaFlowController
from .graph_builder import ScenaExecutionGraph, ScenaGraphBuilder
from .registry import ScenaRegistry
from .safety import ScenaSafetyEnforcer
from .transition_engine import ScenaTransitionEngine
from .verification import ScenaVerifier


@dataclass(slots=True)
class _ScenaPersonaInvocationProxy:
    adapter: Any
    scena_contract: ScenaContract
    scena_metadata: dict[str, Any]
    transition_metadata: dict[str, Any]
    runtime: PersonaScenaIntegrationRuntime
    telemetry: Any | None = None

    def execute(self, executor: ExecutorRuntime, **kwargs: Any) -> dict[str, Any]:
        persona_contract = self.adapter.registry.lookup(str(kwargs.get("persona_id", "")))
        self.runtime.validate_scena_to_persona(
            scena_contract=self.scena_contract,
            persona_contract=persona_contract,
            persona_request=dict(kwargs),
            scena_metadata=dict(self.scena_metadata),
            transition_metadata=dict(self.transition_metadata),
        )
        result = self.adapter.execute(executor, **kwargs)
        integration_envelope = self.runtime.build_envelope(
            persona_id=persona_contract.persona_id,
            scena_id=self.scena_contract.scena_id,
            persona_metadata={
                "persona_id": persona_contract.persona_id,
                "persona_version": persona_contract.persona_version,
                "persona_hash": persona_contract.contract_hash,
                "visibility": {"mode": "public", "exported": True},
            },
            scena_metadata=dict(self.scena_metadata),
            scena_transition_metadata=dict(self.transition_metadata),
            persona_memory_metadata={
                "state": list(result.get("persona_memory_state", [])) if isinstance(result.get("persona_memory_state", []), list) else [],
                "operations": list(result.get("persona_memory_operations", [])) if isinstance(result.get("persona_memory_operations", []), list) else [],
            },
        )
        result["persona_scena"] = {
            "direction": "scena_to_persona",
            "integration_envelope": integration_envelope,
            "persona_id": persona_contract.persona_id,
            "scena_id": self.scena_contract.scena_id,
        }
        return result


@dataclass(slots=True)
class ScenaExecutionAdapter:
    registry: ScenaRegistry
    graph_builder: ScenaGraphBuilder = field(default_factory=ScenaGraphBuilder)
    transition_engine: ScenaTransitionEngine = field(default_factory=ScenaTransitionEngine)
    safety: ScenaSafetyEnforcer = field(default_factory=ScenaSafetyEnforcer)
    verifier: ScenaVerifier = field(default_factory=ScenaVerifier)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    telemetry: Any | None = None
    ir_registry: Any | None = None
    ir_execution_mapper: Any | None = None
    persona_scena_runtime: PersonaScenaIntegrationRuntime = field(default_factory=PersonaScenaIntegrationRuntime)
    scena_ir_runtime: ScenaIRIntegrationRuntime = field(default_factory=ScenaIRIntegrationRuntime)
    cluster_registry: Any | None = None
    cluster_adapter: Any | None = None

    def execute(
        self,
        executor: ExecutorRuntime,
        *,
        scena_id: str,
        logical_time: int = 0,
        requester_instance: str | None = None,
        registry_hub: Any | None = None,
        substrate: Any | None = None,
        execution_id: str | None = None,
        remote_claim: dict[str, Any] | None = None,
        scena_version: str | None = None,
        metadata: dict[str, Any] | None = None,
        decision_inputs: dict[str, Any] | None = None,
        ir_request: dict[str, Any] | None = None,
        persona_id: str | None = None,
        persona_adapter: Any | None = None,
        persona_context: dict[str, Any] | None = None,
        memory_context: dict[str, Any] | None = None,
        ir_context: dict[str, Any] | None = None,
        cluster_request: dict[str, Any] | None = None,
        cluster_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        delegation_mode = str(getattr(executor, "delegation_mode", "permissive") or "permissive").lower()
        if delegation_mode not in {"strict", "permissive"}:
            delegation_mode = "permissive"
        if getattr(executor, "chorais_execution_engine", None) is None:
            if delegation_mode == "strict":
                raise ScenaExecutionError(
                    code="E-SUT-DELEGATION-SCENA",
                    message="strict delegation requires chorais execution engine",
                    details={"scena_id": scena_id, "mode": delegation_mode},
                )
            warnings.warn(
                "chorais execution engine unavailable in scena adapter; falling back to local scena execution",
                RuntimeWarning,
                stacklevel=2,
            )

        try:
            request = {
                "scena_id": scena_id,
                "scena_version": scena_version or "",
                "metadata": metadata or {"visibility": {"mode": "public", "exported": True}},
                "persona_id": persona_id or "",
                "decision_inputs": decision_inputs or {},
            }
            self.persona_scena_runtime.set_telemetry(self.telemetry)
            self.scena_ir_runtime.set_telemetry(self.telemetry)
            self.verifier.verify_execution_request(request)
            contract = self.registry.lookup(scena_id)
            self.verifier.verify_contract(contract)
            self.safety.enforce_execution_request(
                contract,
                {
                    **request,
                    "scena_version": scena_version or contract.scena_version,
                },
            )
            resolved_cluster_context = dict(cluster_context) if isinstance(cluster_context, dict) else None
            if resolved_cluster_context is None and cluster_request is not None:
                if not isinstance(cluster_request, dict):
                    raise ScenaExecutionError(
                        code="E-SUT-SCENA-EXEC-CLUSTER",
                        message="cluster request must be a mapping",
                        details={"scena_id": contract.scena_id},
                    )
                if self.cluster_registry is None or self.cluster_adapter is None:
                    raise ScenaExecutionError(
                        code="E-SUT-SCENA-EXEC-CLUSTER",
                        message="cluster runtime is not loaded",
                        details={"scena_id": contract.scena_id},
                    )
                cluster_id = str(cluster_request.get("cluster_id", "")).strip()
                if cluster_id:
                    try:
                        self.cluster_registry.lookup(cluster_id)
                        resolved_cluster_context = self.cluster_adapter.route_request(
                            cluster_id=cluster_id,
                            request={
                                "cluster_id": cluster_id,
                                "route_kind": "scena",
                                "scena_id": contract.scena_id,
                                "ir_id": str(ir_request.get("ir_id", "")) if isinstance(ir_request, dict) else "",
                                "persona_id": str(persona_id or ""),
                                "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip(),
                                "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip(),
                                "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip(),
                                "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip(),
                                "max_attempts": int(cluster_request.get("max_attempts", 2) or 2),
                                "metadata": dict(cluster_request.get("metadata", {})) if isinstance(cluster_request.get("metadata", {}), dict) else {},
                            },
                            logical_time=int(logical_time),
                            source="scena",
                        )
                    except Exception as exc:
                        raise ScenaExecutionError(
                            code="E-SUT-SCENA-EXEC-CLUSTER",
                            message="cluster routing failed",
                            details={"scena_id": contract.scena_id, "cluster_id": cluster_id, "error": str(exc)},
                        ) from exc
            ir_context: dict[str, Any] | None = None
            if ir_request is not None:
                if not isinstance(ir_request, dict):
                    raise ScenaExecutionError(
                        code="E-SUT-SCENA-EXEC-IR",
                        message="ir request must be a mapping",
                        details={"scena_id": contract.scena_id},
                    )
                if self.ir_registry is None or self.ir_execution_mapper is None:
                    raise ScenaExecutionError(
                        code="E-SUT-SCENA-EXEC-IR",
                        message="ir runtime is not loaded",
                        details={"scena_id": contract.scena_id},
                    )
                ir_contract = self.ir_registry.lookup(str(ir_request.get("ir_id", "")))
                self.scena_ir_runtime.validate_scena_to_ir(
                    scena_contract=contract,
                    ir_contract=ir_contract,
                    ir_request=ir_request,
                    scena_metadata=dict(request.get("metadata", {})) if isinstance(request.get("metadata", {}), dict) else {},
                    transition_metadata={
                        "direction": "scena_to_ir",
                        "logical_time": int(logical_time),
                        "scena_id": contract.scena_id,
                    },
                )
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
                scena_ir_envelope = self.scena_ir_runtime.build_envelope(
                    scena_id=contract.scena_id,
                    ir_id=ir_contract.ir_id,
                    scena_metadata={
                        "scena_id": contract.scena_id,
                        "scena_hash": contract.scena_hash,
                        "visibility": {"mode": contract.scena_visibility, "exported": contract.scena_visibility != "private"},
                    },
                    ir_metadata={
                        "ir_id": ir_contract.ir_id,
                        "ir_hash": ir_contract.ir_hash,
                        "visibility": {"mode": ir_contract.ir_visibility, "exported": ir_contract.ir_visibility != "private"},
                    },
                    scena_transition_metadata={"direction": "scena_to_ir", "logical_time": int(logical_time)},
                    ir_transform_metadata=dict(mapped_ir.get("ir_transform", {})) if isinstance(mapped_ir.get("ir_transform", {}), dict) else {},
                )
                ir_context = {
                    "ir_id": ir_contract.ir_id,
                    "ir_version": ir_contract.ir_version,
                    "ir_type": ir_contract.ir_type,
                    "ir_hash": ir_contract.ir_hash,
                    "ir_request": mapped_ir,
                    "ir_transform": dict(mapped_ir.get("ir_transform", {})) if isinstance(mapped_ir.get("ir_transform", {}), dict) else {},
                    "scena_ir": dict(scena_ir_envelope),
                }
                if resolved_cluster_context is not None:
                    ir_context["cluster"] = dict(resolved_cluster_context)
            graph = self._build_graph(contract)
            flow = self._execute_graph(
                graph,
                contract=contract,
                executor=executor,
                request=request,
                logical_time=int(logical_time),
                requester_instance=requester_instance,
                registry_hub=registry_hub,
                decision_inputs=decision_inputs or {},
                ir_context=ir_context,
                persona_adapter=persona_adapter,
                persona_context=persona_context or {},
                memory_context=memory_context or {},
                cluster_context=resolved_cluster_context,
            )
            node_results = flow["node_results"]
            transition_results = flow["transition_results"]
            node_envelopes = flow["node_envelopes"]
            terminal_transition_id = str(flow.get("terminal_transition_id", "") or "")
            execution_steps = [
                {
                    "step_id": f"scena.{contract.scena_id}.{node['node_id']}",
                    "step_version": contract.scena_version,
                    "depends_on": [],
                }
                for node in node_results
            ]
            result = executor.execute(
                execution_steps,
                registry_hub=registry_hub,
                substrate=substrate,
                logical_time=logical_time,
                execution_id=execution_id,
                remote_claim=remote_claim,
                requester_instance=requester_instance,
            )

            envelope = result.get("envelope")
            if not isinstance(envelope, dict):
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-EXEC",
                    message="execution runtime returned malformed envelope",
                    details={"scena_id": contract.scena_id},
                )
            adapted = self._inject_scena_metadata(
                executor,
                envelope,
                contract,
                metadata or {},
                node_results,
                transition_results,
                node_envelopes,
                terminal_transition_id,
                ir_context=ir_context,
                persona_context=persona_context or {},
                memory_context=memory_context or {},
                cluster_context=resolved_cluster_context,
            )
            result["envelope"] = adapted
            result["scena_id"] = contract.scena_id
            result["scena_hash"] = contract.scena_hash
            result["graph_hash"] = graph.schema.graph_hash
            result["scena_nodes_executed"] = node_results
            result["scena_transitions_executed"] = transition_results
            result["scena_node_envelopes"] = node_envelopes
            result["scena_terminal_transition_id"] = terminal_transition_id
            if ir_context is not None:
                result["ir_id"] = ir_context["ir_id"]
                result["ir_hash"] = ir_context["ir_hash"]
                result["ir_execution_request"] = ir_context["ir_request"]
                result["ir_transform"] = dict(ir_context.get("ir_transform", {}))
                result["scena_ir"] = dict(ir_context.get("scena_ir", {}))
            if resolved_cluster_context is not None:
                result["cluster"] = dict(resolved_cluster_context)
            self._emit_execution_events(
                contract,
                graph_hash=graph.schema.graph_hash,
                node_results=node_results,
                transition_results=transition_results,
                logical_time=int(logical_time),
                result=result,
            )
            return result
        except Exception as exc:
            self._emit_error_event(scena_id=scena_id, logical_time=int(logical_time), error=exc)
            raise propagate_execution_error(exc, scena_id=scena_id) from exc

    def _build_graph(self, contract: ScenaContract) -> ScenaExecutionGraph:
        self.graph_builder.telemetry = self.telemetry
        graph = self.graph_builder.build(contract)
        self._emit_graph_execution_event(contract=contract, graph_hash=graph.schema.graph_hash)
        return graph

    def _execute_graph(
        self,
        graph: ScenaExecutionGraph,
        *,
        contract: ScenaContract,
        executor: ExecutorRuntime,
        request: dict[str, Any],
        logical_time: int,
        requester_instance: str | None,
        registry_hub: Any | None,
        decision_inputs: dict[str, Any],
        ir_context: dict[str, Any] | None,
        persona_adapter: Any | None,
        persona_context: dict[str, Any],
        memory_context: dict[str, Any],
        cluster_context: dict[str, Any] | None,
    ) -> dict[str, Any]:
        self.transition_engine.branching = self.transition_engine.branching
        self.transition_engine.telemetry = self.telemetry
        controller = ScenaFlowController(transition_engine=self.transition_engine)
        controller.telemetry = self.telemetry
        persona_adapter_runtime = persona_adapter
        if persona_adapter is not None:
            persona_adapter_runtime = _ScenaPersonaInvocationProxy(
                adapter=persona_adapter,
                scena_contract=contract,
                scena_metadata=dict(request.get("metadata", {})) if isinstance(request.get("metadata", {}), dict) else {},
                transition_metadata={
                    "direction": "scena_to_persona",
                    "logical_time": logical_time,
                },
                runtime=self.persona_scena_runtime,
                telemetry=self.telemetry,
            )
        context = {
            "executor": executor,
            "logical_time": logical_time,
            "requester_instance": requester_instance,
            "registry_hub": registry_hub,
            "persona_adapter": persona_adapter_runtime,
            "persona_context": persona_context,
            "memory_context": memory_context,
            "request": {
                "decision_inputs": decision_inputs,
                "metadata": request.get("metadata", {}),
            },
        }
        node_results, transition_results, terminal_transition_id = controller.execute_graph(
            graph,
            context=context,
        )
        node_envelopes = [
            self._execution_envelope(
                contract=contract,
                graph_hash=graph.schema.graph_hash,
                node_result=node_result,
                transition_id=transition_results[index - 1]["scena_transition_id"] if index > 0 and index - 1 < len(transition_results) else "start",
                persona_context=persona_context,
                memory_context=memory_context,
                ir_context=ir_context,
                cluster_context=cluster_context,
            )
            for index, node_result in enumerate(node_results)
        ]
        return {
            "node_results": node_results,
            "transition_results": transition_results,
            "node_envelopes": node_envelopes,
            "terminal_transition_id": terminal_transition_id,
        }

    def _execution_envelope(
        self,
        *,
        contract: ScenaContract,
        graph_hash: str,
        node_result: dict[str, Any],
        transition_id: str,
        persona_context: dict[str, Any],
        memory_context: dict[str, Any],
        ir_context: dict[str, Any] | None,
        cluster_context: dict[str, Any] | None,
    ) -> dict[str, Any]:
        envelope = {
            "scena_id": contract.scena_id,
            "scena_version": contract.scena_version,
            "scena_node_id": str(node_result.get("node_id", "")),
            "scena_transition_id": str(transition_id),
            "scena_metadata": {
                "graph_hash": graph_hash,
                "node_type": str(node_result.get("node_type", "")),
                "status": str(node_result.get("status", "")),
            },
            "persona_metadata": dict(persona_context),
            "memory_metadata": dict(memory_context),
        }
        if ir_context is not None:
            envelope["ir_metadata"] = {
                "ir_id": ir_context["ir_id"],
                "ir_version": ir_context["ir_version"],
                "ir_type": ir_context["ir_type"],
                "ir_hash": ir_context["ir_hash"],
                "ir_transform": dict(ir_context.get("ir_transform", {})),
                "scena_ir": dict(ir_context.get("scena_ir", {})),
            }
        if cluster_context is not None:
            envelope["cluster_metadata"] = {
                "cluster_id": str(cluster_context.get("cluster_id", "")),
                "cluster_hash": str(cluster_context.get("cluster_hash", "")),
                "cluster_node_id": str(cluster_context.get("node_id", "")),
                "cluster_routing_strategy": str(cluster_context.get("routing_strategy", "")),
            }
        envelope_hash = self.signer.canonical_hash(envelope, apply_redaction=False)
        return {**envelope, "envelope_hash": envelope_hash}

    def _inject_scena_metadata(
        self,
        executor: ExecutorRuntime,
        envelope: dict[str, Any],
        contract: ScenaContract,
        metadata: dict[str, Any],
        node_results: list[dict[str, Any]],
        transition_results: list[dict[str, Any]],
        node_envelopes: list[dict[str, Any]],
        terminal_transition_id: str,
        *,
        ir_context: dict[str, Any] | None,
        persona_context: dict[str, Any],
        memory_context: dict[str, Any],
        cluster_context: dict[str, Any] | None,
    ) -> dict[str, Any]:
        adapted = dict(envelope)
        input_metadata = dict(adapted.get("input_metadata", {}))
        safety_metadata = dict(adapted.get("safety_metadata", {}))
        metadata_block = dict(adapted.get("metadata", {}))
        scena_envelope_hash = self.signer.canonical_hash(
            {
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "nodes": node_results,
                "transitions": transition_results,
                "terminal_transition_id": terminal_transition_id,
                "persona_metadata": persona_context,
                "memory_metadata": memory_context,
            },
            apply_redaction=False,
        )
        input_metadata["scena"] = {
            "scena_id": contract.scena_id,
            "scena_version": contract.scena_version,
            "scena_type": contract.scena_type,
            "scena_hash": contract.scena_hash,
            "scena_node_id": str(node_results[-1].get("node_id", "")) if node_results else "",
            "scena_transition_id": terminal_transition_id,
            "scena_metadata": metadata,
            "persona_metadata": persona_context,
            "memory_metadata": memory_context,
            "executed_nodes": node_results,
            "transitions": transition_results,
            "envelope_hash": scena_envelope_hash,
        }
        if cluster_context is not None:
            input_metadata["cluster"] = dict(cluster_context)
        safety_metadata["scena_id"] = contract.scena_id
        safety_metadata["scena_version"] = contract.scena_version
        safety_metadata["scena_hash"] = contract.scena_hash
        safety_metadata["scena_transition_id"] = terminal_transition_id
        if ir_context is not None:
            input_metadata["ir"] = ir_context
            safety_metadata["ir_transform"] = dict(ir_context.get("ir_transform", {}))
            safety_metadata["scena_ir_envelope_hash"] = str(dict(ir_context.get("scena_ir", {})).get("envelope_hash", ""))
        if cluster_context is not None:
            safety_metadata["cluster_id"] = str(cluster_context.get("cluster_id", ""))
            safety_metadata["cluster_hash"] = str(cluster_context.get("cluster_hash", ""))
            safety_metadata["cluster_node_id"] = str(cluster_context.get("node_id", ""))
        metadata_block["scena"] = {
            "scena_id": contract.scena_id,
            "scena_version": contract.scena_version,
            "scena_hash": contract.scena_hash,
            "scena_node_id": str(node_results[-1].get("node_id", "")) if node_results else "",
            "scena_transition_id": terminal_transition_id,
            "metadata": metadata,
            "contract_metadata": contract.scena_metadata.canonical_projection(),
            "persona_metadata": persona_context,
            "memory_metadata": memory_context,
            "node_envelopes": node_envelopes,
            "envelope_hash": scena_envelope_hash,
        }
        if cluster_context is not None:
            metadata_block["cluster"] = dict(cluster_context)
        if ir_context is not None:
            metadata_block["ir"] = ir_context
            metadata_block["scena_ir"] = dict(ir_context.get("scena_ir", {}))
        metadata_block.setdefault("visibility", {"mode": "private", "exported": False})
        adapted["input_metadata"] = executor.envelope_builder._canonicalize_mapping(input_metadata)
        adapted["safety_metadata"] = executor.envelope_builder._canonicalize_mapping(safety_metadata)
        adapted["metadata"] = executor.envelope_builder._canonicalize_mapping(metadata_block)
        projection = executor.envelope_builder.canonical_projection(adapted)
        claim_hash = executor.signer.canonical_hash(projection, apply_redaction=False)
        chorais_hash = ""
        if isinstance(adapted.get("metadata", {}), dict):
            chorais_hash = str(adapted["metadata"].get("chorais_identity_hash", "")).strip()
        canonical_hash = chorais_hash or claim_hash
        adapted["envelope_id"] = canonical_hash[:24]
        adapted["claim_hash"] = canonical_hash
        adapted["signature"] = canonical_hash
        executor.envelope_builder.verify(adapted, local_instance_id=executor.local_instance_id)
        return executor.envelope_builder._canonicalize_mapping(adapted)

    def _emit_execution_events(
        self,
        contract: ScenaContract,
        *,
        graph_hash: str,
        node_results: list[dict[str, Any]],
        transition_results: list[dict[str, Any]],
        logical_time: int,
        result: dict[str, Any],
    ) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_scena_event(
            message="scena graph execution executed",
            operation="scena_graph_execute",
            logical_time=logical_time,
            metadata={
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "graph_hash": graph_hash,
                "executed_nodes": len(node_results),
                "executed_transitions": len(transition_results),
                "visibility": {"mode": "public", "exported": True},
            },
            execution_id=str(result.get("execution_id", "")) or None,
            envelope_id=str(result.get("envelope", {}).get("envelope_id", "")) if isinstance(result.get("envelope"), dict) else None,
            lineage=dict(result.get("lineage", {})) if isinstance(result.get("lineage", {}), dict) else None,
        )
        self.telemetry.emit_scena_event(
            level="INFO",
            message="scena execution executed",
            operation="scena_execute",
            logical_time=logical_time,
            metadata={
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "executed_nodes": len(node_results),
                "visibility": {"mode": "public", "exported": True},
            },
            execution_id=str(result.get("execution_id", "")) or None,
            envelope_id=str(result.get("envelope", {}).get("envelope_id", "")) if isinstance(result.get("envelope"), dict) else None,
            lineage=dict(result.get("lineage", {})) if isinstance(result.get("lineage", {}), dict) else None,
        )
        for transition in transition_results:
            self._emit_transition_event(
                contract,
                source_node=str(transition.get("source_node_id", "")),
                target_node=str(transition.get("target_node_id", "")),
                transition_key=str(transition.get("transition_key", "")),
                logical_time=logical_time,
            )

    def _emit_graph_execution_event(self, *, contract: ScenaContract, graph_hash: str) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_scena_event(
            message="scena graph execution started",
            operation="scena_graph_execute",
            logical_time=0,
            metadata={
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "graph_hash": graph_hash,
                "visibility": {"mode": "public", "exported": True},
            },
        )

    def _emit_transition_event(self, contract: ScenaContract, source_node: str, target_node: str, transition_key: str, logical_time: int) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_scena_event(
            message="scena transition executed",
            operation="scena_transition",
            logical_time=logical_time,
            metadata={
                "scena_id": contract.scena_id,
                "source_node": source_node,
                "target_node": target_node,
                "transition_key": transition_key,
                "visibility": {"mode": "public", "exported": True},
            },
        )

    def _emit_error_event(self, *, scena_id: str, logical_time: int, error: Exception) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_scena_event(
            level="ERROR",
            message="scena execution failed",
            operation="scena_error",
            logical_time=logical_time,
            metadata={
                "scena_id": scena_id,
                "error": type(error).__name__,
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["ScenaExecutionAdapter"]
