"""
Node executor - executes a single node during graph traversal.

NodeExecutor is responsible for:
- Preparing node inputs from args and context
- Fetching the backend from the registry
- Invoking the backend with prepared arguments
- Capturing and storing the output in context
- Recording events and logs

NodeExecutor works with the ExecutionEngine to handle individual node execution
as the engine traverses the normalized execution graph.
"""

from __future__ import annotations

import ast
from typing import Any

from chord.ir.pipe_registry import PipeRegistry
from chorais.execution.registry import ProviderRegistry
from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import (
    FilterCallIR,
    BooleanIR,
    HeredocIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    NodeIR,
    NullIR,
    NumberIR,
    ReferenceIR,
    StringIR,
    ValueIR,
)
from datetime import datetime


class NodeExecutor:
    """
    Executes a single node in the execution graph.

    NodeExecutor bridges the gap between the ExecutionEngine (which orchestrates
    graph traversal) and the ProviderRegistry (which provides backends).

    Responsibilities:
    - Prepare node arguments (resolve references, gather inputs)
    - Fetch the appropriate backend from the registry
    - Invoke the backend with prepared arguments
    - Capture the output and update execution context
    - Record execution events and logs
    - Handle errors gracefully
    """

    def execute_node(
        self,
        node_ir: NodeIR,
        context: ExecutionContext,
        registry: ProviderRegistry,
    ) -> dict[str, Any]:
        """
        Execute a single node and return its output.

        Args:
            node_ir: The NodeIR to execute
            context: Current execution context
            registry: Provider registry for backend lookup

        Returns:
            Output from the backend execution

        Raises:
            NodeExecutionError: If node execution fails
        """
        try:
            # Extract provider name from node
            provider_name = self._extract_provider_name(node_ir)

            # Prepare arguments for the backend
            prepared_args = self._prepare_node_inputs(node_ir, context)

            # Extract model name from node
            model_name = self._extract_model_name(node_ir)

            # Get backend from registry
            backend = registry.get_backend(provider_name)

            # Log execution start
            context.log(
                level="INFO",
                message=f"Executing node {node_ir.id} with provider {provider_name}, model {model_name}",
                source="NodeExecutor",
                category="node",
                action="start",
                metadata={
                    "node_id": node_ir.id,
                    "provider": provider_name,
                    "model": model_name,
                },
            )

            # Record execution event
            context.record_event(
                Event(
                    type="node_started",
                    timestamp=datetime.now(),
                    node=node_ir.id,
                    data={"provider": provider_name, "model": model_name},
                )
            )

            # Execute the backend
            result = backend.execute(model_name, prepared_args, context)

            # Capture output in context
            self._capture_output(node_ir.id, result, context)

            # Log execution completion
            context.log(
                level="INFO",
                message=f"Node {node_ir.id} executed successfully",
                source="NodeExecutor",
                category="node",
                action="complete",
                metadata={"node_id": node_ir.id, "status": "success"},
            )

            # Record completion event
            context.record_event(
                Event(
                    type="node_completed",
                    timestamp=datetime.now(),
                    node=node_ir.id,
                    data={"status": "success"},
                )
            )

            return result

        except Exception as e:
            # Log execution error
            context.log(
                level="ERROR",
                message=f"Node {node_ir.id} execution failed: {str(e)}",
                source="NodeExecutor",
                category="error",
                action="node_failed",
                metadata={
                    "node_id": node_ir.id,
                    "status": "failure",
                    "error": str(e),
                },
            )

            # Record error event
            context.record_event(
                Event(
                    type="node_failed",
                    timestamp=datetime.now(),
                    node=node_ir.id,
                    data={"error": str(e)},
                )
            )

            # Record error in context
            context.record_node_error(node_ir.id, e)

            # Re-raise for engine to handle
            raise

    def __init__(self) -> None:
        self._pipe_registry = PipeRegistry()

    def _extract_provider_name(self, node_ir: NodeIR) -> str:
        """
        Extract provider name from node.

        The provider is typically defined in the node's providers block
        or inherited from persona/cluster defaults.

        Args:
            node_ir: The node to extract provider from

        Returns:
            Provider name (e.g., 'openai', 'anthropic')
        """
        # For now, assume provider is specified in the node's providers block
        # In a full implementation, would need to check persona/cluster inheritance
        if not node_ir.providers:
            raise ValueError(f"Node {node_ir.id} has no provider specified")

        # Get the first (or only) provider defined
        provider_key = next(iter(node_ir.providers.keys()))
        return provider_key

    def _extract_model_name(self, node_ir: NodeIR) -> str:
        """
        Extract model name from node.

        The model is typically defined in the node's models block.

        Args:
            node_ir: The node to extract model from

        Returns:
            Model name (e.g., 'gpt-4', 'claude-3-opus')
        """
        if not node_ir.models:
            raise ValueError(f"Node {node_ir.id} has no model specified")

        # Get the first (or only) model defined
        model_key = next(iter(node_ir.models.keys()))
        return model_key

    def _prepare_node_inputs(
        self, node_ir: NodeIR, context: ExecutionContext
    ) -> dict[str, Any]:
        """
        Prepare arguments for backend execution.

        Converts ValueIR objects to native Python values that the backend
        can process. This is the point where node inputs, memory values,
        and routing parameters are resolved and prepared.

        Args:
            node_ir: The node being executed
            context: Current execution context (for memory access)

        Returns:
            Dictionary of prepared arguments for the backend
        """
        prepared = {}

        # Convert node args to Python values
        for key, value_ir in node_ir.args.items():
            prepared[f"arg_{key}"] = self._value_ir_to_python(value_ir, context)

        # Add routing parameters
        for key, value_ir in node_ir.routing.items():
            prepared[f"route_{key}"] = self._value_ir_to_python(value_ir, context)

        # Add execution parameters
        for key, value_ir in node_ir.execution.items():
            prepared[f"exec_{key}"] = self._value_ir_to_python(value_ir, context)

        return prepared

    def _value_ir_to_python(
        self, value_ir: ValueIR, context: ExecutionContext
    ) -> Any:
        """
        Convert a ValueIR to a native Python value.

        In a full implementation, this would handle:
        - StringIR, NumberIR, BooleanIR, NullIR, ListIR, MapIR
        - ReferenceIR (resolve from context memory or previous outputs)
        - InterpolatedStringIR (interpolate references)
        - HeredocIR (process heredoc content)

        For now, returns a stub representation.

        Args:
            value_ir: The value IR to convert
            context: Execution context (for reference resolution)

        Returns:
            Native Python value
        """
        if isinstance(value_ir, StringIR):
            return value_ir.value
        if isinstance(value_ir, NumberIR):
            return value_ir.value
        if isinstance(value_ir, BooleanIR):
            return value_ir.value
        if isinstance(value_ir, NullIR):
            return None
        if isinstance(value_ir, ListIR):
            return [self._value_ir_to_python(item, context) for item in value_ir.items]
        if isinstance(value_ir, MapIR):
            return {
                key: self._value_ir_to_python(item, context)
                for key, item in value_ir.entries.items()
            }
        if isinstance(value_ir, ReferenceIR):
            return self._resolve_reference(value_ir.path, context)
        if isinstance(value_ir, InterpolatedStringIR):
            return self._resolve_interpolated_string(value_ir, context)
        if isinstance(value_ir, HeredocIR):
            return value_ir.content

        # Safe fallback to preserve current behavior for unknown/extended IR.
        return str(value_ir)

    def _resolve_interpolated_string(
        self,
        value_ir: InterpolatedStringIR,
        context: ExecutionContext,
    ) -> str:
        chunks: list[str] = []
        for part in value_ir.parts:
            if isinstance(part, str):
                chunks.append(part)
                continue

            base_value, missing_error = self._resolve_interpolation_base(
                part.reference.path, context
            )

            if missing_error is not None:
                # exists is a probe: it short-circuits the whole chain and
                # answers presence rather than failing on absence.
                if self._interpolation_has_filter(part, "exists"):
                    chunks.append("false")
                    continue

                # default is the sanctioned escape valve: substitute only on
                # value-absence. Structural errors (unknown reference root,
                # unknown filter) still propagate and fail loudly.
                default_value = self._interpolation_default_value(part)
                if default_value is not _UNSET:
                    transformed = self._apply_filter_calls(
                        default_value,
                        self._interpolation_remaining_filters(part),
                    )
                    transformed = self._apply_format_if_present(transformed, part)
                    chunks.append("" if transformed is None else str(transformed))
                    continue

                raise missing_error

            if self._interpolation_has_filter(part, "exists"):
                chunks.append("true")
                continue

            transformed = self._apply_filter_calls(
                base_value,
                self._interpolation_remaining_filters(part),
            )
            transformed = self._apply_format_if_present(transformed, part)
            chunks.append("" if transformed is None else str(transformed))

        return "".join(chunks)

    def _apply_format_if_present(self, value: Any, part: InterpolationIR) -> Any:
        # One-shot shorthand transform when no explicit pipe chain is present.
        if part.filters or not part.format or not part.format.strip():
            return value
        return self._pipe_registry.execute(part.format.strip(), value)

    def _resolve_interpolation_base(
        self,
        path: list[str],
        context: ExecutionContext,
    ) -> tuple[Any, Exception | None]:
        """Resolve an interpolation base value, returning absence errors for
        default()/exists() to handle. Only KeyError/IndexError count as
        value-absence; structural errors (e.g. unknown reference root) are
        raised here and never suppressed."""
        try:
            return self._resolve_reference(path, context), None
        except (KeyError, IndexError) as exc:
            return None, exc

    def _interpolation_has_filter(
        self,
        interpolation: InterpolationIR,
        name: str,
    ) -> bool:
        return any(pipe.name == name for pipe in interpolation.pipes)

    def _interpolation_default_value(
        self,
        interpolation: InterpolationIR,
    ) -> Any:
        for pipe in interpolation.pipes:
            if pipe.name != "default":
                continue
            if not pipe.args:
                return ""
            return self._filter_arg_to_primitive(pipe.args[0])
        return _UNSET

    def _interpolation_remaining_filters(
        self,
        interpolation: InterpolationIR,
    ) -> list[FilterCallIR]:
        return [pipe for pipe in interpolation.pipes if pipe.name != "default"]

    def _apply_filter_calls(self, value: Any, filters: list[FilterCallIR]) -> Any:
        current = value
        for pipe_call in filters:
            current = self._apply_pipe_call(current, pipe_call)
        return current

    def _apply_pipe_call(self, value: Any, pipe_call: FilterCallIR) -> Any:
        args = [self._filter_arg_to_primitive(arg) for arg in pipe_call.args]
        return self._pipe_registry.execute(pipe_call.name, value, *args)

    def _filter_arg_to_primitive(self, arg: Any) -> Any:
        """Unwrap a filter argument (ValueIR or primitive) to its primitive
        form. Raw strings are still routed through _parse_argument so legacy
        string-encoded literals keep their existing semantics."""
        if isinstance(arg, str):
            return self._parse_argument(arg)
        if isinstance(arg, StringIR):
            return arg.value
        if isinstance(arg, NumberIR):
            return arg.value
        if isinstance(arg, BooleanIR):
            return arg.value
        if isinstance(arg, NullIR):
            return None
        if isinstance(arg, ReferenceIR):
            return ".".join(arg.path)
        return arg

    def _parse_argument(self, text: str) -> Any:
        stripped = text.strip()
        if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ('"', "'"):
            try:
                return ast.literal_eval(stripped)
            except (ValueError, SyntaxError):
                return stripped

        lowered = stripped.lower()
        if lowered == "true":
            return True
        if lowered == "false":
            return False
        if lowered == "null":
            return None

        try:
            if any(ch in stripped for ch in (".", "e", "E")):
                return float(stripped)
            return int(stripped)
        except ValueError:
            return stripped

    def _resolve_reference(self, path: list[str], context: ExecutionContext) -> Any:
        if not path:
            raise ValueError("Reference path cannot be empty")

        # Support literal interpolation base values from parser extraction.
        if len(path) == 1:
            literal = self._parse_scalar_literal(path[0])
            if literal is not _UNSET:
                return literal

        head = path[0]
        if head == "memory":
            root = context.memory
            return self._walk_path(root, path[1:])

        if head in context.node_outputs:
            root = context.node_outputs[head]
            return self._walk_path(root, path[1:])

        raise ValueError(f"Unable to resolve reference path: {'.'.join(path)}")

    def _walk_path(self, root: Any, tail: list[str]) -> Any:
        current = root
        for segment in tail:
            if isinstance(current, dict):
                if segment not in current:
                    raise KeyError(f"Missing key '{segment}' in reference resolution")
                current = current[segment]
                continue

            if isinstance(current, list):
                try:
                    idx = int(segment)
                except ValueError as exc:
                    raise KeyError(f"List index '{segment}' is not an integer") from exc
                if idx < 0 or idx >= len(current):
                    raise IndexError(f"List index '{idx}' out of range")
                current = current[idx]
                continue

            raise KeyError(f"Cannot dereference segment '{segment}' on non-container value")

        return current

    def _parse_scalar_literal(self, text: str) -> Any:
        stripped = text.strip()
        if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ('"', "'"):
            try:
                return ast.literal_eval(stripped)
            except (ValueError, SyntaxError):
                return _UNSET
        return _UNSET

    def _capture_output(
        self,
        node_id: str,
        result: dict[str, Any],
        context: ExecutionContext,
    ) -> None:
        """
        Capture node output and update execution context.

        Args:
            node_id: ID of the executed node
            result: Result from the backend
            context: Current execution context
        """
        context.record_node_output(node_id, result)


__all__ = ["NodeExecutor"]


_UNSET = object()
