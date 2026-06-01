from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from ..engine.execution.executor import ExecutorRuntime
from ..persona.errors import PersonaExecutionError
from .contracts import ScenaContract
from .errors import ScenaExecutionError, propagate_execution_error
from .flow_control import ScenaFlowController
from .graph_builder import ScenaExecutionGraph, ScenaGraphBuilder
from .registry import ScenaRegistry
from .safety import ScenaSafetyEnforcer
from .transition_engine import ScenaTransitionEngine
from .verification import ScenaVerifier


@dataclass(slots=True)
class ScenaExecutionAdapter:
    registry: ScenaRegistry
    graph_builder: ScenaGraphBuilder = field(default_factory=ScenaGraphBuilder)
    transition_engine: ScenaTransitionEngine = field(default_factory=ScenaTransitionEngine)
    safety: ScenaSafetyEnforcer = field(default_factory=ScenaSafetyEnforcer)
    verifier: ScenaVerifier = field(default_factory=ScenaVerifier)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    telemetry: Any | None = None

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
        persona_id: str | None = None,
        persona_adapter: Any | None = None,
        persona_context: dict[str, Any] | None = None,
        memory_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        try:
            request = {
                "scena_id": scena_id,
                "scena_version": scena_version or "",
                "metadata": metadata or {"visibility": {"mode": "public", "exported": True}},
                "persona_id": persona_id or "",
                "decision_inputs": decision_inputs or {},
            }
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
                persona_adapter=persona_adapter,
                persona_context=persona_context or {},
                memory_context=memory_context or {},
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
                persona_context=persona_context or {},
                memory_context=memory_context or {},
            )
            result["envelope"] = adapted
            result["scena_id"] = contract.scena_id
            result["scena_hash"] = contract.scena_hash
            result["graph_hash"] = graph.schema.graph_hash
            result["scena_nodes_executed"] = node_results
            result["scena_transitions_executed"] = transition_results
            result["scena_node_envelopes"] = node_envelopes
            result["scena_terminal_transition_id"] = terminal_transition_id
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
        persona_adapter: Any | None,
        persona_context: dict[str, Any],
        memory_context: dict[str, Any],
    ) -> dict[str, Any]:
        self.transition_engine.branching = self.transition_engine.branching
        controller = ScenaFlowController(transition_engine=self.transition_engine)
        controller.telemetry = self.telemetry
        context = {
            "executor": executor,
            "logical_time": logical_time,
            "requester_instance": requester_instance,
            "registry_hub": registry_hub,
            "persona_adapter": persona_adapter,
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
        persona_context: dict[str, Any],
        memory_context: dict[str, Any],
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
        safety_metadata["scena_id"] = contract.scena_id
        safety_metadata["scena_version"] = contract.scena_version
        safety_metadata["scena_hash"] = contract.scena_hash
        safety_metadata["scena_transition_id"] = terminal_transition_id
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
