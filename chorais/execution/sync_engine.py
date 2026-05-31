"""
Synchronous execution engine.

SyncExecutionEngine executes nodes sequentially in deterministic order
using the NormalizedGraph's topologically sorted node list.

This is the basic, non-concurrent execution strategy. It executes each node
in the order specified by the NormalizedGraph's topological sort, waiting
for each node to complete before starting the next one.

For async or distributed execution, use other ExecutionEngine variants.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.engine import ExecutionEngine
from chorais.execution.error_router import ErrorRouter, NodeExecutionError
from chorais.execution.event_router import EventRouter
from chorais.execution.hook_manager import HookManager
from chorais.execution.memory_store import MemoryStore
from chorais.execution.node_executor import NodeExecutor
from chorais.execution.registry import ProviderRegistry
from chorais.execution.signal_manager import SignalManager
from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry, ExecutionResult
from chord.ir.types import EffectiveAssemblyIR, StringIR


class SyncExecutionEngine(ExecutionEngine):
    """
    Synchronous execution engine.

    Executes nodes sequentially in deterministic topological order.
    Each node completes before the next begins.

    Features:
    - Deterministic execution order (from NormalizedGraph)
    - Event/error routing support
    - Comprehensive logging and event tracking
    - Error recovery and propagation
    - Final output assembly

    Usage:
    ```python
    engine = SyncExecutionEngine(registry)
    result = engine.run(effective_ir)
    ```
    """

    def __init__(self, registry: ProviderRegistry, fail_fast: bool = False):
        """
        Initialize the synchronous execution engine.

        Args:
            registry:  ProviderRegistry for backend lookups.
            fail_fast: When True, stop execution immediately if a node fails
                       and no error route is defined for it.  When False
                       (default), record the failure and continue with
                       remaining nodes.
        """
        self.registry = registry
        self.fail_fast = fail_fast
        self.node_executor = NodeExecutor()
        self.event_router = EventRouter()
        self.error_router = ErrorRouter()
        self.hook_manager = HookManager()
        self.memory_store = MemoryStore()
        self.signal_manager = SignalManager()

    def run(self, effective_ir: EffectiveAssemblyIR, trace_id: str | None = None) -> ExecutionResult:
        """
        Execute an assembly synchronously.

        Executes all nodes in topological order specified by the NormalizedGraph.
        Returns a complete ExecutionResult with outputs, events, logs, and errors.

        Args:
            effective_ir: The effective assembly IR to execute
            trace_id: Optional trace ID for distributed tracing correlation (if not provided, generated)

        Returns:
            ExecutionResult with execution outcomes

        Raises:
            ExecutionError: If critical execution failure occurs
        """
        # Initialize execution context
        context = ExecutionContext()
        if trace_id is not None:
            context.trace_id = trace_id
        context.start_time = datetime.now()

        try:
            # Log execution start
            context.log(
                level="INFO",
                message=f"Starting execution of assembly {effective_ir.name}@{effective_ir.version}",
                source="SyncExecutionEngine",
                category="execution",
                action="start",
                metadata={
                    "assembly": effective_ir.name,
                    "version": effective_ir.version,
                    "metadata": context.metadata,
                },
            )

            # Record execution start event
            context.record_event(
                Event(
                    type="execution_started",
                    timestamp=datetime.now(),
                    data={
                        "assembly": effective_ir.name,
                        "version": effective_ir.version,
                    },
                )
            )

            # Get the ordered node list from NormalizedGraph
            if not hasattr(effective_ir.graph, "nodes") or not effective_ir.graph.nodes:
                raise ValueError("Normalized graph has no nodes to execute")

            ordered_nodes = effective_ir.graph.nodes
            context.metadata["total_nodes"] = len(ordered_nodes)

            # Track nodes to execute (includes those triggered by events)
            nodes_to_execute = set(ordered_nodes)
            executed_nodes = set()
            failed_nodes = set()
            assembly_error_emitted = False

            self.signal_manager.emit_assembly_signal(
                effective_ir,
                "on_start",
                context,
                data={"assembly": effective_ir.name, "version": effective_ir.version},
            )
            self.hook_manager.execute_assembly_hook(
                effective_ir,
                "on_start",
                context,
                payload={"assembly": effective_ir.name, "version": effective_ir.version},
            )
            for triggered_node in self.event_router.process_events(context, effective_ir):
                if triggered_node not in executed_nodes:
                    nodes_to_execute.add(triggered_node)

            # Keep processing nodes until all executed (including event-triggered nodes)
            while nodes_to_execute:
                node_id = None
                # Get next node in topological order
                for n in ordered_nodes:
                    if n in nodes_to_execute and n not in executed_nodes:
                        node_id = n
                        break

                # If no topologically ordered node left, check for event-triggered nodes
                if node_id is None:
                    for n in nodes_to_execute:
                        if n not in executed_nodes:
                            node_id = n
                            break

                if node_id is None:
                    break

                nodes_to_execute.discard(node_id)
                executed_nodes.add(node_id)

                if node_id in failed_nodes:
                    # Skip nodes that have already failed
                    context.log(
                        level="INFO",
                        message=f"Skipping node {node_id} (dependency failed)",
                        source="SyncExecutionEngine",
                        category="node",
                        action="skip",
                        metadata={"node_id": node_id, "reason": "dependency_failed"},
                    )
                    continue

                # Get the node IR
                if node_id not in effective_ir.nodes:
                    context.log(
                        level="ERROR",
                        message=f"Node {node_id} not found in assembly",
                        source="SyncExecutionEngine",
                        category="error",
                        action="missing_node",
                        metadata={"node_id": node_id},
                    )
                    continue

                node_ir = effective_ir.nodes[node_id]

                # Track event count before execution
                events_before = len(context.events)

                # Execute the node
                try:
                    self.signal_manager.emit_node_signal(
                        node_ir,
                        "on_start",
                        context,
                        data={"node_id": node_id},
                    )
                    self.hook_manager.execute_node_hook(
                        node_ir,
                        "on_start",
                        context,
                        payload={"node_id": node_id},
                    )

                    # Apply memory reads before execution
                    self.memory_store.apply_pre_execution(node_ir, context)

                    result = self.node_executor.execute_node(node_ir, context, self.registry)

                    # Apply memory writes/updates/clears after successful execution
                    self.memory_store.apply_post_execution(
                        node_ir, context, context.node_outputs.get(node_id)
                    )

                    self.signal_manager.emit_node_signal(
                        node_ir,
                        "on_complete",
                        context,
                        data={"node_id": node_id, "status": "success"},
                    )
                    self.hook_manager.execute_node_hook(
                        node_ir,
                        "on_complete",
                        context,
                        payload={"node_id": node_id, "status": "success"},
                    )
                    emitted_signals = self.signal_manager.emit_custom_node_signals(
                        node_ir, result, context
                    )
                    for signal_name in emitted_signals:
                        self.hook_manager.execute_node_hook(
                            node_ir,
                            signal_name,
                            context,
                            payload={"node_id": node_id, "signal": signal_name},
                        )

                    context.metadata["executed_nodes"] = context.metadata.get(
                        "executed_nodes", 0
                    ) + 1

                    # Process any events emitted by this node
                    triggered_nodes = self.event_router.process_events(context, effective_ir)
                    for triggered_node in triggered_nodes:
                        if triggered_node not in executed_nodes:
                            nodes_to_execute.add(triggered_node)

                except Exception as e:
                    # Record execution failure
                    context.log(
                        level="ERROR",
                        message=f"Node {node_id} execution failed",
                        source="SyncExecutionEngine",
                        category="error",
                        action="node_failed",
                        metadata={"node_id": node_id, "error": str(e)},
                    )

                    failed_nodes.add(node_id)
                    context.metadata["failed_nodes"] = context.metadata.get(
                        "failed_nodes", 0
                    ) + 1

                    self.signal_manager.emit_node_signal(
                        node_ir,
                        "on_error",
                        context,
                        data={"node_id": node_id, "error": str(e)},
                    )
                    self.hook_manager.execute_node_hook(
                        node_ir,
                        "on_error",
                        context,
                        payload={"node_id": node_id, "error": str(e)},
                    )
                    if not assembly_error_emitted:
                        assembly_error_emitted = self.signal_manager.emit_assembly_signal(
                            effective_ir,
                            "on_error",
                            context,
                            data={"node_id": node_id, "error": str(e)},
                        )
                        self.hook_manager.execute_assembly_hook(
                            effective_ir,
                            "on_error",
                            context,
                            payload={"node_id": node_id, "error": str(e)},
                        )

                    triggered_nodes = self.event_router.process_events(context, effective_ir)
                    for triggered_node in triggered_nodes:
                        if triggered_node not in executed_nodes:
                            nodes_to_execute.add(triggered_node)

                    # Route the error; collect any fallback nodes to execute
                    try:
                        fallback_nodes = self.error_router.route_error(
                            node_id, e, context, effective_ir, self.fail_fast
                        )
                        for fn in fallback_nodes:
                            if fn not in executed_nodes:
                                nodes_to_execute.add(fn)
                    except NodeExecutionError:
                        # fail-fast: no route exists — stop the loop
                        context.metadata["fail_fast_triggered"] = True
                        break

            # Assemble final outputs
            self.signal_manager.emit_assembly_signal(
                effective_ir,
                "on_complete",
                context,
                data={
                    "assembly": effective_ir.name,
                    "failed_nodes": len(failed_nodes),
                },
            )
            self.hook_manager.execute_assembly_hook(
                effective_ir,
                "on_complete",
                context,
                payload={
                    "assembly": effective_ir.name,
                    "failed_nodes": len(failed_nodes),
                },
            )

            final_outputs = self._assemble_outputs(effective_ir, context)

            # Mark execution as complete
            context.mark_complete()

            # Determine overall status
            if failed_nodes:
                status = "failure"
                context.log(
                    level="WARNING",
                    message=f"Execution completed with {len(failed_nodes)} node failures",
                    source="SyncExecutionEngine",
                    category="execution",
                    action="complete",
                    metadata={"failed_count": len(failed_nodes), "status": "failure"},
                )
            else:
                status = "success"
                context.log(
                    level="INFO",
                    message="Execution completed successfully",
                    source="SyncExecutionEngine",
                    category="execution",
                    action="complete",
                    metadata={"status": "success"},
                )

            # Record completion event
            context.record_event(
                Event(
                    type="execution_completed",
                    timestamp=datetime.now(),
                    data={"status": status, "failed_nodes": len(failed_nodes)},
                )
            )

            # Build result
            return ExecutionResult(
                outputs=final_outputs,
                memory=dict(context.memory),
                logs=self._assemble_execution_logs(context),
                metadata={
                    "status": status,
                    "execution_id": context.execution_id,
                    "trace_id": context.trace_id,
                    "duration_seconds": context.get_execution_duration() or 0,
                    "nodes_executed": context.metadata.get("executed_nodes", 0),
                    "nodes_total": len(ordered_nodes),
                    "failed_nodes": len(failed_nodes),
                    "logs_total": len(context.logs),
                },
                signals=dict(context.signals),
            )

        except Exception as e:
            # Critical execution error
            self.signal_manager.emit_assembly_signal(
                effective_ir,
                "on_error",
                context,
                data={"error": str(e), "critical": True},
            )
            self.hook_manager.execute_assembly_hook(
                effective_ir,
                "on_error",
                context,
                payload={"error": str(e), "critical": True},
            )
            context.mark_complete()
            context.log(
                level="CRITICAL",
                message=f"Critical execution error: {str(e)}",
                source="SyncExecutionEngine",
                category="error",
                action="critical",
                metadata={"error": str(e)},
            )

            return ExecutionResult(
                outputs={},
                memory=dict(context.memory),
                logs=self._assemble_execution_logs(context),
                metadata={
                    "status": "error",
                    "execution_id": context.execution_id,
                    "trace_id": context.trace_id,
                    "duration_seconds": context.get_execution_duration() or 0,
                    "logs_total": len(context.logs),
                },
                signals=dict(context.signals),
            )

    # _handle_error_route removed — replaced by ErrorRouter.route_error()

    def _assemble_outputs(
        self,
        effective_ir: EffectiveAssemblyIR,
        context: ExecutionContext,
    ) -> dict[str, Any]:
        """
        Assemble final assembly outputs.

        Gathers outputs from either direct assembly outputs or node outputs
        as specified in the assembly definition.

        Args:
            effective_ir: The effective assembly IR
            context: Execution context with node outputs

        Returns:
            Dictionary of final assembly outputs
        """
        outputs = {}

        # If assembly has explicit outputs, use those
        if effective_ir.outputs:
            for output_key, output_value_ir in effective_ir.outputs.items():
                # For now, use a stub output value
                # Full implementation would resolve OutputReference values
                outputs[output_key] = {"type": "output", "key": output_key}
        else:
            # Otherwise, include all node outputs
            for node_id, node_output in context.node_outputs.items():
                outputs[f"{node_id}_output"] = node_output

        return outputs

    def _assemble_execution_logs(
        self,
        context: ExecutionContext,
    ) -> list[ExecutionLogEntry]:
        """
        Assemble complete execution logs including explicit logs and event-derived logs.
        
        Combines all explicit log entries from ExecutionContext with derived log entries
        for recorded events, sorted by timestamp.
        """
        # Start with explicit logs
        all_logs = list(context.logs)
        
        # Add derived log entries for each event
        for event in context.events:
            event_log = ExecutionLogEntry(
                level="INFO",
                timestamp=event.timestamp,
                message=f"Event recorded: {event.type}",
                source="ExecutionContext",
                category="event",
                action=event.type,
                metadata={
                    "execution_id": context.execution_id,
                    "trace_id": context.trace_id,
                    "event_type": event.type,
                    "node": event.node,
                    "event_data": dict(event.data),
                },
            )
            all_logs.append(event_log)
        
        # Sort by timestamp
        return sorted(all_logs, key=lambda log: log.timestamp)


__all__ = ["SyncExecutionEngine"]
