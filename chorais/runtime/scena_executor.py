from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
from typing import Any

from chord.ir.types import ClusterIR, PersonaIR, StringIR
from chorais.execution.hub import RuntimeRegistryHub
from chorais.pipes.adapter import PipeContext
from chorais.runtime.cluster_executor import (
    ClusterExecutor,
    _declared_payload_fields,
    _plain_value_to_value_ir,
)
from chorais.runtime.context import (
    ExecutionContext,
    MemoryContext,
    ProviderContext,
    normalize_memory_declarations,
    normalize_provider_declarations,
)
from chorais.runtime.errors import (
    ClusterRoutingError,
    GovernanceBlockedError,
    PersonaExecutionError,
    TypedMemoryError,
    TypedPipeError,
    TypedProviderError,
    TypedRuntimeError,
    TypedSnapshotAuthorityError,
    TypedSnapshotIntegrityError,
    TypedSnapshotMissingError,
    TypedScenaExecutionError,
    TypedScenaNormalizationError,
    TypedToolError,
    typed_error_payload,
)
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import RUNTIME_TRACE_EVENT_KINDS, RUNTIME_TRACE_EVENT_SOURCES
from chorais.runtime.scena_invocation import MemoryInvocationEngine, ProviderInvocationEngine
from chorais.scena.registry import ScenaConfig, ScenaLifecycleState


class ScenaGraphNormalizationError(ValueError):
    """Raised when scena graph normalization fails deterministic validation."""


class ScenaGraphCycleError(ScenaGraphNormalizationError):
    """Raised when scena graph normalization detects a cycle."""


class ScenaExecutionContractError(ValueError):
    """Raised when execution contract inputs are invalid."""


class ScenaNodeKindError(ScenaExecutionContractError):
    """Raised when a scena node kind is missing or unsupported."""


class ScenaVariableBindingError(ValueError):
    """Raised when scena variable binding is invalid or conflicting."""


class ScenaPipeResolutionError(ValueError):
    """Raised when a node pipe chain cannot be resolved during normalization."""


class PipeExecutionError(ValueError):
    """Raised when a pipe chain fails during runtime execution."""


class PipeArgumentResolutionError(ValueError):
    """Raised when pipe arguments cannot be resolved from runtime state."""


class PipeTypeError(TypeError):
    """Raised when a pipe receives unsupported input/output types."""


class PipePolicyError(ValueError):
    """Raised when a pipe policy or payload contract is invalid."""


class ScenaOutputBindingError(ScenaVariableBindingError):
    """Raised when deterministic output binding detects conflicts."""


class ScenaOutputTypeError(TypeError):
    """Raised when output values fail binding type or schema validation."""


class ScenaRuntimeProvenanceError(RuntimeError):
    """Raised when runtime provenance aggregation encounters malformed internal state."""


class ScenaRuntimeSnapshotError(RuntimeError):
    """Raised when runtime snapshot capture fails validation/serialization constraints."""


class ScenaRuntimeDiagnosticsError(RuntimeError):
    """Raised when diagnostics derivation encounters malformed internal state."""


class ScenaProvenanceNotFoundError(KeyError):
    """Raised when a requested scena provenance chain is not available."""


@dataclass(slots=True)
class ScenaNodeResult:
    node_id: str
    status: str
    target: str
    output: Any
    diagnostics: list[dict[str, Any]] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ScenaExecutionResult:
    run_id: str
    status: str
    outputs: dict[str, Any]
    node_results: dict[str, ScenaNodeResult]
    provenance_summary: dict[str, Any]
    provenance_chain: dict[str, Any]
    diagnostics: list[dict[str, Any]]
    trace_events: list[dict[str, Any]]


@dataclass(slots=True)
class NormalizedGraph:
    nodes: list[dict[str, Any]]
    edges: dict[str, list[str]]
    reverse_edges: dict[str, list[str]]
    order: list[str]


_ALLOWED_NODE_TYPES = {
    "persona",
    "cluster",
    "provider",
    "provider-direct",
    "tool",
    "memory",
    "memory-read",
    "memory-write",
    "memory-search",
    "memory-delete",
}


class ScenaExecutor:
    """X.11 scena executor with deterministic normalization + variable binding."""

    def __init__(
        self,
        registry_hub: RuntimeRegistryHub,
        *,
        persona_executor: PersonaExecutor | None = None,
        cluster_executor: ClusterExecutor | None = None,
        provider_engine: ProviderInvocationEngine | None = None,
        memory_engine: MemoryInvocationEngine | None = None,
    ) -> None:
        self._hub = registry_hub
        self._persona_executor = persona_executor or PersonaExecutor(registry_hub)
        self._cluster_executor = cluster_executor or ClusterExecutor(self._persona_executor)
        self._provider_engine = provider_engine or ProviderInvocationEngine(registry_hub)
        self._memory_engine = memory_engine or MemoryInvocationEngine(registry_hub)

    def execute_run_id(self, run_id: str, initial_context: Any) -> ScenaExecutionResult:
        if not isinstance(run_id, str) or not run_id.strip():
            raise ScenaExecutionContractError("run_id must be a non-empty string")
        return self._execute(run_id=run_id, scena_spec=None, initial_context=initial_context)

    def execute_spec(self, scena_spec: dict[str, Any], initial_context: Any) -> ScenaExecutionResult:
        if not isinstance(scena_spec, dict):
            raise ScenaExecutionContractError("scena_spec must be a mapping")
        run_id_value = scena_spec.get("run_id")
        if run_id_value is not None and (not isinstance(run_id_value, str) or not run_id_value.strip()):
            raise ScenaExecutionContractError("scena_spec.run_id must be a non-empty string when provided")
        run_id = str(run_id_value or "scena-spec")
        return self._execute(run_id=run_id, scena_spec=scena_spec, initial_context=initial_context)

    def _execute(
        self,
        *,
        run_id: str,
        scena_spec: dict[str, Any] | None,
        initial_context: Any,
    ) -> ScenaExecutionResult:
        self._validate_execution_contract(run_id=run_id, scena_spec=scena_spec, initial_context=initial_context)
        context = self._coerce_context(initial_context)
        execution_started_at = datetime.now(timezone.utc).isoformat()
        scena_start_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
        scena_start_snapshot_id = str(scena_start_snapshot.get("snapshot_id", ""))
        state = {
            "run_id": run_id,
            "logical_time": 0,
            "variables": {},
            "node_outputs": {},
            "trace": [],
            "diagnostics": [],
            "node_results": {},
            "provenance_summary": self._new_provenance_summary(run_id, execution_started_at),
            "snapshot_refs": {},
            "initial_input": dict(initial_context) if isinstance(initial_context, dict) else initial_context,
        }
        self._record_snapshot_ref(state, scena_start_snapshot)
        state["provenance_summary"]["scena_start_snapshot_id"] = scena_start_snapshot_id
        state["provenance_summary"]["scena_end_snapshot_id"] = ""
        if isinstance(initial_context, dict):
            state["variables"].update(dict(initial_context.get("variables", {})))

        self._emit_trace(
            state,
            "runtime_start",
            "runtime_loop",
            {
                "run_id": run_id,
                "scena_start_snapshot_id": scena_start_snapshot_id,
            },
        )

        resolved = self._resolve_scena(run_id=run_id, scena_spec=scena_spec, initial_context=initial_context)

        try:
            self._evaluate_execution_envelope(resolved)
        except Exception as exc:
            governance_error = GovernanceBlockedError(
                str(exc),
                details={
                    "run_id": run_id,
                    "phase": "envelope",
                    "source_error_type": type(exc).__name__,
                },
                underlying=exc,
            )
            self._record_diagnostic(
                state,
                "governance_blocked",
                governance_error.message,
                node_id="",
                typed_error=governance_error,
            )
            self._emit_trace(
                state,
                "error_raised",
                "runtime",
                {
                    "run_id": run_id,
                    "error": governance_error.message,
                    "phase": "envelope",
                    "error_code": governance_error.error_code,
                    "error_type": governance_error.error_type,
                },
            )
            self._finalize_lifecycle(run_id, "blocked")
            scena_end_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
            scena_end_snapshot_id = str(scena_end_snapshot.get("snapshot_id", ""))
            self._record_snapshot_ref(state, scena_end_snapshot)
            state["provenance_summary"]["scena_end_snapshot_id"] = scena_end_snapshot_id
            self._emit_trace(
                state,
                "runtime_end",
                "runtime_loop",
                {
                    "run_id": run_id,
                    "status": "blocked",
                    "scena_end_snapshot_id": scena_end_snapshot_id,
                },
            )
            self._finalize_provenance_summary(state, status="blocked")
            provenance_chain = self._build_provenance_chain(state)
            self._derive_and_attach_diagnostics(state, provenance_chain)
            self._publish_provenance_chain(run_id, provenance_chain)
            return ScenaExecutionResult(
                run_id=run_id,
                status="blocked",
                outputs=dict(state["node_outputs"]),
                node_results=dict(state["node_results"]),
                provenance_summary=dict(state["provenance_summary"]),
                provenance_chain=provenance_chain,
                diagnostics=list(state["diagnostics"]),
                trace_events=list(state["trace"]),
            )

        self._transition_lifecycle(run_id, ScenaLifecycleState.ACTIVE)

        try:
            normalized_graph = self._normalize_scena(resolved["scena_spec"], state["initial_input"])
        except (ScenaGraphNormalizationError, ScenaExecutionContractError, ScenaNodeKindError, ScenaPipeResolutionError) as exc:
            raise TypedScenaNormalizationError(
                str(exc),
                details={
                    "run_id": run_id,
                    "phase": "normalize_scena",
                    "source_error_type": type(exc).__name__,
                },
                underlying=exc,
            ) from exc
        self._emit_trace(
            state,
            "stage_observability_start",
            "runtime_loop",
            {
                "run_id": run_id,
                "trace_event": "scena_graph_normalized",
                "node_count": len(normalized_graph.nodes),
            },
        )

        status = "success"
        nodes_by_id = {node["id"]: node for node in normalized_graph.nodes}
        for node_id in normalized_graph.order:
            node = nodes_by_id[node_id]
            try:
                node_result = self._execute_node(node=node, state=state, context=context)
                state["node_results"][node_id] = node_result
                self._append_provenance_node(state, node_result.provenance)
            except Exception as exc:
                status = "failed"
                typed_failure = self._typed_error_for_failure(node=node, error=exc)
                failed_result = self._build_failed_node_result(
                    node=node,
                    run_id=run_id,
                    error=typed_failure,
                )
                pre_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
                pre_snapshot_id = str(pre_snapshot.get("snapshot_id", ""))
                self._record_snapshot_ref(state, pre_snapshot)
                post_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
                post_snapshot_id = str(post_snapshot.get("snapshot_id", ""))
                self._record_snapshot_ref(state, post_snapshot)
                failed_result.provenance["pre_node_snapshot_id"] = pre_snapshot_id
                failed_result.provenance["post_node_snapshot_id"] = post_snapshot_id
                failed_result.provenance["snapshot_refs"] = {
                    "pre": pre_snapshot_id,
                    "post": post_snapshot_id,
                }
                state["node_results"][node_id] = failed_result
                self._append_provenance_node(state, failed_result.provenance)
                self._record_diagnostic(
                    state,
                    "node_execution_failed",
                    str(typed_failure),
                    node_id=node_id,
                    typed_error=typed_failure if isinstance(typed_failure, TypedRuntimeError) else None,
                )
                if isinstance(exc, (ScenaOutputBindingError, ScenaOutputTypeError)):
                    self._record_diagnostic(
                        state,
                        "output_binding_failed",
                        str(typed_failure),
                        node_id=node_id,
                        typed_error=typed_failure if isinstance(typed_failure, TypedRuntimeError) else None,
                    )
                self._emit_trace(
                    state,
                    "stage_execution_end",
                    "runtime_loop",
                    {
                        "run_id": run_id,
                        "node_id": node_id,
                        "node_kind": self._canonical_node_kind(str(node.get("kind", "tool"))),
                        "status": "failed",
                        "post_node_snapshot_id": post_snapshot_id,
                    },
                )
                self._emit_trace(
                    state,
                    "error_raised",
                    "runtime",
                    {
                        "run_id": run_id,
                        "node_id": node_id,
                        "error": str(typed_failure),
                        "error_code": str(getattr(typed_failure, "error_code", "runtime.scena.execution_failed")),
                        "error_type": str(getattr(typed_failure, "error_type", type(typed_failure).__name__)),
                        "phase": "node_execution",
                    },
                )
                break

        self._finalize_lifecycle(run_id, status)
        scena_end_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
        scena_end_snapshot_id = str(scena_end_snapshot.get("snapshot_id", ""))
        self._record_snapshot_ref(state, scena_end_snapshot)
        state["provenance_summary"]["scena_end_snapshot_id"] = scena_end_snapshot_id
        self._emit_trace(
            state,
            "runtime_end",
            "runtime_loop",
            {
                "run_id": run_id,
                "status": status,
                "scena_end_snapshot_id": scena_end_snapshot_id,
            },
        )
        self._finalize_provenance_summary(state, status=status)
        provenance_chain = self._build_provenance_chain(state)
        self._derive_and_attach_diagnostics(state, provenance_chain)
        self._publish_provenance_chain(run_id, provenance_chain)

        return ScenaExecutionResult(
            run_id=run_id,
            status=status,
            outputs=dict(state["node_outputs"]),
            node_results=dict(state["node_results"]),
            provenance_summary=dict(state["provenance_summary"]),
            provenance_chain=provenance_chain,
            diagnostics=list(state["diagnostics"]),
            trace_events=list(state["trace"]),
        )

    def _resolve_scena(
        self,
        *,
        run_id: str,
        scena_spec: dict[str, Any] | None,
        initial_context: Any,
    ) -> dict[str, Any]:
        metadata_extensions: dict[str, Any] = {}
        has_registry_subject = False
        resolved_spec = dict(scena_spec or {})
        workspace_id = ""
        posture = "default"
        security_level = "trusted"

        if run_id:
            try:
                _ = self._hub.get_scena(run_id)
                scena_registry = self._hub.get_registry("scenas")
                entry = scena_registry.get_entry(run_id)
                metadata_extensions = dict(getattr(entry, "metadata_extensions", {}))
                # WU-6 (R9/T5): a conformant scena subject is a hub entry bound
                # to a real ScenaConfig adapter — the same bindability rule
                # ``ScenaRegistry.get_scena`` enforces. Entries without the
                # adapter binding cannot pass the contract envelope's X7C60
                # gate and keep the legacy evaluator gate.
                adapter = getattr(getattr(entry, "adapter_config", None), "get", lambda _key: None)("adapter")
                has_registry_subject = isinstance(adapter, ScenaConfig)
            except Exception:
                pass

        if not resolved_spec:
            if isinstance(initial_context, dict) and isinstance(initial_context.get("scena_spec"), dict):
                resolved_spec = dict(initial_context["scena_spec"])
            else:
                resolved_spec = {
                    "run_id": run_id,
                    "steps": list(initial_context.get("steps", [])) if isinstance(initial_context, dict) else [],
                }

        resolved_spec.setdefault("run_id", run_id)

        if isinstance(initial_context, dict):
            workspace_id = str(initial_context.get("workspace_id", ""))
            posture = str(initial_context.get("posture", posture))
            security_level = str(initial_context.get("security_level", security_level))

        security_contract = metadata_extensions.get("security_contract")
        if isinstance(security_contract, dict):
            posture = str(security_contract.get("posture") or posture)
            security_level = str(security_contract.get("trust_level") or security_level)
            workspace_id = str(security_contract.get("workspace_id") or workspace_id)

        return {
            "run_id": run_id,
            "scena_spec": resolved_spec,
            "metadata_extensions": metadata_extensions,
            "has_registry_subject": has_registry_subject,
            "workspace_id": workspace_id or None,
            "posture": posture,
            "security_level": security_level,
        }

    def _evaluate_execution_envelope(self, resolved: dict[str, Any]) -> None:
        run_id = str(resolved["run_id"])
        spec = resolved["scena_spec"]
        metadata_extensions = dict(resolved.get("metadata_extensions", {}))
        if not metadata_extensions:
            metadata_extensions = {
                "security_contract": {
                    "trust_level": str(resolved.get("security_level", "trusted")),
                    "workspace_id": str(resolved.get("workspace_id") or ""),
                },
                "provenance_contract": {
                    "source_type": "runtime",
                    "source_id": f"scena:{run_id}",
                },
                "governance_contract": {},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }

        # WU-6 (R9/T5): hub-resolved scena subjects bind through the
        # contract execution envelope (real capability binding, fail-closed
        # governance gates) — replacing the synthetic-subject hub path for
        # scena subjects per the R9 disposition. Ad-hoc transport specs
        # without a registry subject keep the legacy evaluator gate; a
        # spec-only posture is an open authority question (recorded).
        if resolved.get("has_registry_subject"):
            self._build_contract_execution_envelope(resolved)
            return

        scenario_payload = {
            "scena_payload": {
                "run_id": run_id,
                "steps": list(spec.get("steps", [])),
            },
        }
        self._hub.evaluate_scena_execution_envelope(
            run_id=run_id,
            metadata_extensions=metadata_extensions,
            workspace_id=resolved.get("workspace_id"),
            posture=str(resolved.get("posture", "default")),
            security_level=str(resolved.get("security_level", "trusted")),
            scenario_payload=scenario_payload,
        )

    def _build_contract_execution_envelope(self, resolved: dict[str, Any]) -> None:
        """Bind the scena subject through the contract execution envelope (R9/T5).

        ``build_scena_execution_envelope`` is fail-closed: any hard governance,
        trust-posture, registry-integrity or determinism violation raises, and
        the caller's existing envelope exception path converts it to a blocked
        run. Envelope evidence is recorded on the hub runtime-envelope cache by
        the builder itself; no result-surface fields change.
        """
        # Lazy import: keeps the executor's module import graph unchanged and
        # avoids the runtime → scena.envelope → execution.* load-order edge.
        from chorais.scena.execution_envelope import (
            RuntimeBindingContext,
            build_scena_execution_envelope,
        )

        run_id = str(resolved["run_id"])
        binding_context = RuntimeBindingContext(
            hub=self._hub,
            workspace_id=resolved.get("workspace_id") or None,
            posture=str(resolved.get("posture", "default")),
            security_level=str(resolved.get("security_level", "trusted")),
        )
        build_scena_execution_envelope(run_id, binding_context=binding_context)

    def _normalize_scena(self, scena_spec: dict[str, Any], initial_input: Any) -> NormalizedGraph:
        """Deterministically normalize scena steps into an execution graph."""
        raw_steps = scena_spec.get("steps")
        if not isinstance(raw_steps, list):
            raise ScenaGraphNormalizationError("scena.steps must be a list")
        if not raw_steps:
            raw_steps = [{"id": "stage-0", "kind": "tool", "prompt": ""}]

        nodes: dict[str, dict[str, Any]] = {}
        edges: dict[str, list[str]] = {}
        reverse_edges: dict[str, list[str]] = {}

        for index, step in enumerate(raw_steps):
            if not isinstance(step, dict):
                raise ScenaGraphNormalizationError(f"scena step at index {index} must be a mapping")
            node = dict(step)
            raw_node_id = node.get("id") or node.get("node_id")
            if not isinstance(raw_node_id, str) or not raw_node_id.strip():
                raise ScenaExecutionContractError(f"scena step at index {index} must declare a non-empty node id")
            node_id = raw_node_id.strip()
            if node_id in nodes:
                raise ScenaGraphNormalizationError(f"duplicate node id '{node_id}'")

            node_kind, node_ref = self._resolve_target(node)
            if node_kind not in _ALLOWED_NODE_TYPES:
                raise ScenaNodeKindError(f"invalid node type '{node_kind}' for node '{node_id}'")

            deps = node.get("depends_on") or node.get("deps") or node.get("upstream") or []
            if not isinstance(deps, list):
                deps = [deps]
            upstream_refs = [str(item) for item in deps if str(item).strip()]

            explicit_refs = []
            for key in ("input_ref", "from", "value_ref"):
                value = node.get(key)
                if isinstance(value, str) and value.strip():
                    explicit_refs.append(value.strip())
            input_refs = node.get("input_refs")
            if isinstance(input_refs, list):
                explicit_refs.extend(str(item).strip() for item in input_refs if str(item).strip())

            variable_refs: list[str] = []
            variable_ref_value = node.get("variable_ref")
            if isinstance(variable_ref_value, str) and variable_ref_value.strip():
                variable_refs.append(variable_ref_value.strip())
            variable_ref_list = node.get("variable_refs")
            if isinstance(variable_ref_list, list):
                variable_refs.extend(str(item).strip() for item in variable_ref_list if str(item).strip())

            initial_keys: list[str] = []
            initial_ref_value = node.get("initial_ref")
            if isinstance(initial_ref_value, str) and initial_ref_value.strip():
                initial_keys.append(initial_ref_value.strip())
            initial_ref_list = node.get("initial_refs")
            if isinstance(initial_ref_list, list):
                initial_keys.extend(str(item).strip() for item in initial_ref_list if str(item).strip())

            resolved_pre_pipes = self._resolve_pipe_chain(node.get("pre_pipes") or node.get("pipes_pre") or [], node_id)
            resolved_post_pipes = self._resolve_pipe_chain(node.get("post_pipes") or node.get("pipes_post") or [], node_id)
            resolved_post_memory_pipes = self._resolve_pipe_chain(node.get("post_memory_pipes") or [], node_id)

            normalized = {
                "id": node_id,
                "kind": node_kind,
                "target_ref": node_ref,
                "upstream_refs": sorted(set(upstream_refs)),
                "explicit_input_refs": sorted(set(explicit_refs)),
                "variable_refs": sorted(set(variable_refs)),
                "initial_keys": sorted(set(initial_keys)),
                "input": node.get("input"),
                "prompt": node.get("prompt"),
                "operation": node.get("operation") or node.get("memory_operation"),
                "provider": node.get("provider"),
                "model": node.get("model"),
                "retry_fallback_policy": node.get("retry_fallback_policy"),
                "retry_policy": node.get("retry_policy"),
                "fallback_policy": node.get("fallback_policy"),
                "provider_selection_policy": node.get("provider_selection_policy"),
                "provider_policy": node.get("provider_policy"),
                "memory_backend": node.get("memory_backend"),
                "memory_mode": node.get("memory_mode"),
                "use_legacy_memory_hooks": bool(node.get("use_legacy_memory_hooks")),
                "memory_write_policy": node.get("memory_write_policy"),
                "memory_read_policy": node.get("memory_read_policy"),
                "memory_policy": node.get("memory_policy"),
                "output_name": node.get("output_name") or node.get("bind") or node.get("output"),
                "output_keys": node.get("output_keys") or node.get("outputs") or [],
                "output_schema": node.get("output_schema"),
                "allow_null_output": bool(node.get("allow_null_output") or node.get("allow_null")),
                "resolved_pipes": {
                    "pre_provider": resolved_pre_pipes,
                    "post_provider": resolved_post_pipes,
                    "post_memory": resolved_post_memory_pipes,
                },
            }
            nodes[node_id] = normalized
            edges.setdefault(node_id, [])
            reverse_edges.setdefault(node_id, [])

        for node_id, node in nodes.items():
            for dep in node["upstream_refs"]:
                if dep not in nodes:
                    raise ScenaGraphNormalizationError(
                        f"node '{node_id}' depends on missing upstream node '{dep}'"
                    )
                edges.setdefault(dep, []).append(node_id)
                reverse_edges.setdefault(node_id, []).append(dep)

        for src in edges:
            edges[src] = sorted(set(edges[src]))
        for tgt in reverse_edges:
            reverse_edges[tgt] = sorted(set(reverse_edges[tgt]))

        order = self._topological_sort(sorted(nodes), edges)
        if len(order) != len(nodes):
            raise ScenaGraphCycleError("scena graph contains a cycle")

        normalized_nodes = [nodes[node_id] for node_id in order]
        return NormalizedGraph(
            nodes=normalized_nodes,
            edges=edges,
            reverse_edges=reverse_edges,
            order=order,
        )

    def _resolve_pipe_chain(self, pipe_chain: Any, node_id: str) -> list[dict[str, Any]]:
        if not pipe_chain:
            return []
        if not isinstance(pipe_chain, list):
            raise ScenaPipeResolutionError(f"node '{node_id}' pipe chain must be a list")

        resolved: list[dict[str, Any]] = []
        for index, pipe_spec in enumerate(pipe_chain):
            if isinstance(pipe_spec, str):
                pipe_name = pipe_spec.strip()
                pipe_args: dict[str, Any] = {}
            elif isinstance(pipe_spec, dict):
                pipe_name = str(pipe_spec.get("name") or pipe_spec.get("pipe") or "").strip()
                raw_args = pipe_spec.get("args") or {}
                if not isinstance(raw_args, dict):
                    raise ScenaPipeResolutionError(
                        f"node '{node_id}' pipe[{index}] args must be a mapping"
                    )
                pipe_args = dict(raw_args)
            else:
                raise ScenaPipeResolutionError(
                    f"node '{node_id}' pipe[{index}] must be a string or mapping"
                )

            if not pipe_name:
                raise ScenaPipeResolutionError(f"node '{node_id}' pipe[{index}] has empty name")

            pipe_type = str(pipe_spec.get("type") if isinstance(pipe_spec, dict) else "").strip().lower()
            if pipe_type in {"provider", "memory"}:
                resolved.append(
                    {
                        "name": pipe_name,
                        "args": pipe_args,
                        "adapter": None,
                        "pipe_type": pipe_type,
                    }
                )
                continue

            if self._is_builtin_pipe(pipe_name):
                resolved.append(
                    {
                        "name": pipe_name,
                        "args": pipe_args,
                        "adapter": None,
                        "pipe_type": "builtin",
                    }
                )
                continue

            try:
                adapter = self._hub.get_pipe(pipe_name)
            except Exception as exc:
                raise ScenaPipeResolutionError(
                    f"node '{node_id}' pipe '{pipe_name}' resolution failed: {exc}"
                ) from exc

            if not callable(adapter):
                raise ScenaPipeResolutionError(
                    f"node '{node_id}' pipe '{pipe_name}' is not callable"
                )

            resolved.append(
                {
                    "name": pipe_name,
                    "args": pipe_args,
                    "adapter": adapter,
                    "pipe_type": "adapter",
                }
            )

        return resolved

    # ------------------------------------------------------------------
    # W2-M1: managed-path stage target declaration resolution (M1-A/M1-B)
    # ------------------------------------------------------------------

    def _stage_category_registry(self, category: str) -> Any:
        """Return the persona/cluster registry via the persona executor's hub
        (the same coerced-hub route ClusterExecutor uses), or None."""
        hub = getattr(self._persona_executor, "registry_hub", None)
        return getattr(hub, category, None) if hub is not None else None

    def _lookup_declared_payload(self, registry: Any, key: str) -> dict[str, Any] | None:
        if registry is None:
            return None
        get = getattr(registry, "get", None)
        if not callable(get):
            return None
        try:
            payload = get(key)
        except Exception:
            return None
        return payload if isinstance(payload, dict) else None

    def _resolve_stage_target(
        self,
        registry: Any,
        name: str,
        version: str | None,
        *,
        entity: str,
        target_ref: str,
    ) -> tuple[dict[str, Any], str] | None:
        """Resolve a declared target payload and its version.

        Name@Version refs resolve exactly; bare names resolve only when the
        registry holds exactly one declared version (deterministic, no
        invention). Ambiguous (multiple versions) or unresolvable (zero)
        targets raise a typed error carrying the stage target identity.
        """
        if version is not None:
            payload = self._lookup_declared_payload(registry, f"{name}@{version}")
            if payload is None:
                raise self._stage_target_error(
                    entity,
                    f"{entity.capitalize()} declaration '{target_ref}' is not resolvable: "
                    f"no declared payload for '{name}@{version}' in the {entity} registry",
                )
            return payload, version

        listed = registry.list() if callable(getattr(registry, "list", None)) else []
        prefix = f"{name}@"
        matches = sorted(
            key
            for key in listed
            if isinstance(key, str) and key.startswith(prefix) and len(key) > len(prefix)
        )
        if len(matches) > 1:
            raise self._stage_target_error(
                entity,
                f"{entity.capitalize()} declaration '{target_ref}' is ambiguous: "
                f"multiple declared versions registered ({', '.join(matches)}); "
                "reference a specific Name@Version",
            )
        if len(matches) == 1:
            resolved_version = matches[0].split("@", 1)[1]
            payload = self._lookup_declared_payload(registry, matches[0])
            if payload is not None:
                return payload, resolved_version
        raise self._stage_target_error(
            entity,
            f"{entity.capitalize()} declaration '{target_ref}' is not resolvable: "
            f"no declared payload for '{name}' in the {entity} registry",
        )

    @staticmethod
    def _stage_target_error(entity: str, message: str) -> Exception:
        if entity == "cluster":
            return ClusterRoutingError(message)
        return PersonaExecutionError(message)

    def _resolve_stage_persona(self, target_ref: str) -> PersonaIR:
        name, version = (target_ref.split("@", 1) if "@" in target_ref else (target_ref, None))
        if not name:
            raise PersonaExecutionError(f"Persona stage target '{target_ref}' is empty")
        registry = self._stage_category_registry("personas")
        if registry is None:
            # No resolvable registry (e.g. stub executor populations):
            # preserve the pre-W2-M1 fallback IR shape exactly.
            return PersonaIR(
                name=name,
                version=version or "1.0.0",
                cognition={},
                config={},
                profile="major",
            )
        payload, resolved_version = self._resolve_stage_target(
            registry, name, version, entity="persona", target_ref=target_ref
        )
        cognition = _declared_payload_fields(payload, "cognition")
        # W2-M1 M1-A declared precedence (matches assembly carriage):
        # payload top-level binding (`provider`/`model`) fills first, then the
        # payload `config` block fills only what the binding did not declare.
        config: dict = {}
        for field_name in ("provider", "model"):
            if isinstance(payload.get(field_name), str):
                config[field_name] = StringIR(payload[field_name])
        for field_name, value in _declared_payload_fields(payload, "config").items():
            config.setdefault(field_name, value)
        return PersonaIR(
            name=name,
            version=resolved_version,
            cognition=cognition,
            config=config,
            profile="major",
        )

    def _resolve_stage_cluster(self, target_ref: str) -> ClusterIR:
        name, version = (target_ref.split("@", 1) if "@" in target_ref else (target_ref, None))
        if not name:
            raise ClusterRoutingError(f"Cluster stage target '{target_ref}' is empty")
        registry = self._stage_category_registry("clusters")
        if registry is None:
            return ClusterIR(
                name=name,
                version=version or "1.0.0",
                cognition={},
                config={},
                profile="major",
            )
        payload, resolved_version = self._resolve_stage_target(
            registry, name, version, entity="cluster", target_ref=target_ref
        )
        cognition = _declared_payload_fields(payload, "cognition")
        member_ids = payload.get("persona_ids")
        if isinstance(member_ids, list):
            converted_members = _plain_value_to_value_ir(member_ids)
            if converted_members is not None:
                cognition.setdefault("persona_ids", converted_members)
        # W2-M3 M3-B/M3-C: declared top-level cluster metadata keys are
        # carried verbatim under their declared keys; the declared cognition
        # block wins collision, matching the established `persona_ids`
        # precedence. `strategy` carriage precedes the executor's typed
        # unsupported-strategy disposition so the declared value is preserved
        # in the IR even as execution is rejected — metadata realisation and
        # typed disposition are independent acts. Non-convertible values are
        # skipped, never fabricated (W2-M1 converter convention).
        for declared_key in ("weights", "strategy"):
            declared_value = payload.get(declared_key)
            if declared_value is None:
                continue
            converted = _plain_value_to_value_ir(declared_value)
            if converted is not None:
                cognition.setdefault(declared_key, converted)
        config = _declared_payload_fields(payload, "config")
        return ClusterIR(
            name=name,
            version=resolved_version,
            cognition=cognition,
            config=config,
            profile="major",
        )

    def _execute_node(self, *, node: dict[str, Any], state: dict[str, Any], context: ExecutionContext) -> ScenaNodeResult:
        if not isinstance(node, dict):
            raise ScenaExecutionContractError("node descriptor must be a mapping")
        run_id = str(state["run_id"])
        node_id = str(node["id"])
        node_kind = self._canonical_node_kind(str(node["kind"]))
        pre_node_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
        pre_node_snapshot_id = str(pre_node_snapshot.get("snapshot_id", ""))
        self._record_snapshot_ref(state, pre_node_snapshot)

        started_at = datetime.now(timezone.utc).isoformat()
        self._emit_trace(
            state,
            "stage_execution_start",
            "runtime_loop",
            {
                "run_id": run_id,
                "node_id": node_id,
                "node_kind": node_kind,
                "pre_node_snapshot_id": pre_node_snapshot_id,
            },
        )

        target_kind = str(node["kind"])
        target_ref = str(node.get("target_ref") or "")
        diagnostics: list[dict[str, Any]] = []
        provider_provenance: dict[str, Any] = {}
        memory_provenance: dict[str, Any] = {}
        pipe_provenance: list[dict[str, Any]] = []

        input_value = self._resolve_input(node, state)

        output: Any

        if target_kind == "persona":
            # W2-M1 M1-A: resolve the declared persona target through the
            # authorised registry; carry declared cognition/config and the
            # resolved version. Unresolvable targets fail typed (AC-04);
            # without a resolvable registry the pre-W2-M1 fallback shape is
            # preserved (stub-executor populations unaffected).
            persona_ir = self._resolve_stage_persona(target_ref)
            persona_result = self._persona_executor.execute(persona_ir, input_value, context)
            output = persona_result.output
            diagnostics.extend({"code": "persona_log", "message": item} for item in persona_result.logs)
        elif target_kind == "cluster":
            # W2-M1 M1-B: resolve the declared cluster target (including its
            # declared member list) and execute through the real cluster
            # route. Missing/unresolvable declarations fail typed — never
            # disguised as success and never masked by a fake executor.
            cluster_ir = self._resolve_stage_cluster(target_ref)
            cluster_result = self._cluster_executor.execute(cluster_ir, input_value, context)
            output = cluster_result.output
            diagnostics.extend({"code": "cluster_log", "message": item} for item in cluster_result.logs)
        elif target_kind in {"provider", "provider-direct", "tool"}:
            prepared, pre_chain = self._execute_pipe_chain(
                node["resolved_pipes"]["pre_provider"],
                input_value,
                context,
                node,
                state,
                chain_name="pre_provider",
            )
            diagnostics.extend(pre_chain.get("diagnostics", []))
            invoke_result = self._provider_engine.invoke(
                context,
                {
                    "id": node_id,
                    "run_id": run_id,
                    "provider": node.get("provider"),
                    "model": node.get("model"),
                    "retry_fallback_policy": node.get("retry_fallback_policy"),
                    "retry_policy": node.get("retry_policy"),
                    "fallback_policy": node.get("fallback_policy"),
                    "provider_selection_policy": node.get("provider_selection_policy"),
                    "provider_policy": node.get("provider_policy"),
                },
                prepared,
                resolved_target={"provider": node.get("provider"), "model": node.get("model")},
            )
            provider_provenance = dict(getattr(invoke_result, "provider_provenance", {}) or {})
            diagnostics.extend(invoke_result.diagnostics)
            retry_attempts = int(getattr(invoke_result, "retry_attempts", 0) or 0)
            fallback_chain = list(getattr(invoke_result, "fallback_chain", []) or [])
            fallbacks_used = list(getattr(invoke_result, "fallbacks_used", []) or [])
            retry_metadata = dict(getattr(invoke_result, "retry_metadata", {}) or {})
            if retry_attempts or fallbacks_used or fallback_chain:
                diagnostics.append(
                    {
                        "code": "provider_policy_applied",
                        "message": "Provider policy behavior recorded",
                        "retry_attempts": retry_attempts,
                        "retry_metadata": retry_metadata,
                        "fallback_chain": fallback_chain,
                    }
                )
            self._emit_trace(
                state,
                "tool_invocation_provider_call",
                "tool_invoker",
                {
                    "run_id": run_id,
                    "node_id": node_id,
                    "node_kind": node_kind,
                    "provider_name": invoke_result.provider_name,
                    "model_name": invoke_result.model_name,
                    "retry_attempts": int(provider_provenance.get("retry_attempts", retry_attempts)),
                    "fallbacks_used": list(provider_provenance.get("fallbacks_used", fallbacks_used)),
                },
            )
            output, post_chain = self._execute_pipe_chain(
                node["resolved_pipes"]["post_provider"],
                invoke_result.output_text,
                context,
                node,
                state,
                chain_name="post_provider",
            )
            diagnostics.extend(post_chain.get("diagnostics", []))
            pipe_provenance = [pre_chain, post_chain]
        elif target_kind == "memory":
            operation = str(node.get("operation") or "read").strip().lower()
            if operation in {"write", "store"}:
                write_result = self._memory_engine.write_from_node(
                    context,
                    {
                        "id": node_id,
                        "run_id": run_id,
                        "memory_backend": node.get("memory_backend"),
                        "memory_mode": node.get("memory_mode"),
                        "use_legacy_memory_hooks": node.get("use_legacy_memory_hooks", False),
                        "memory_write_policy": node.get("memory_write_policy"),
                        "memory_policy": node.get("memory_policy"),
                    },
                    input_value,
                )
                memory_provenance = dict(getattr(write_result, "memory_provenance", {}) or {})
                if not memory_provenance:
                    memory_provenance = {
                        "memory_backend_id": write_result.backend_name,
                        "operation": "write",
                        "read_count": 0,
                        "write_count": 1,
                        "policy": {},
                    }
                diagnostics.extend(write_result.diagnostics)
                if node.get("memory_write_policy") or node.get("memory_policy"):
                    diagnostics.append(
                        {
                            "code": "memory_policy_applied",
                            "message": "Memory write policy behavior recorded",
                            "policy": dict(write_result.provenance.get("memory_write_policy", {})),
                        }
                    )
                self._emit_trace(
                    state,
                    "memory_write",
                    "memory_adapter",
                    {
                        "run_id": run_id,
                        "node_id": node_id,
                        "node_kind": node_kind,
                        "memory_backend_id": write_result.backend_name,
                        "read_count": int(memory_provenance.get("read_count", 0)),
                        "write_count": int(memory_provenance.get("write_count", 1)),
                    },
                )
                output = write_result.payload
            else:
                read_result = self._memory_engine.read_for_node(
                    context,
                    {
                        "id": node_id,
                        "run_id": run_id,
                        "memory_backend": node.get("memory_backend"),
                        "memory_mode": node.get("memory_mode"),
                        "use_legacy_memory_hooks": node.get("use_legacy_memory_hooks", False),
                        "memory_read_policy": node.get("memory_read_policy"),
                        "memory_policy": node.get("memory_policy"),
                    },
                    input_value,
                )
                memory_provenance = dict(getattr(read_result, "memory_provenance", {}) or {})
                if not memory_provenance:
                    payload_count = len(read_result.payload) if isinstance(read_result.payload, list) else 0
                    memory_provenance = {
                        "memory_backend_id": read_result.backend_name,
                        "operation": "read",
                        "read_count": payload_count,
                        "write_count": 0,
                        "policy": {},
                    }
                diagnostics.extend(read_result.diagnostics)
                if node.get("memory_read_policy") or node.get("memory_policy"):
                    diagnostics.append(
                        {
                            "code": "memory_policy_applied",
                            "message": "Memory read policy behavior recorded",
                            "policy": dict(read_result.provenance.get("memory_read_policy", {})),
                        }
                    )
                self._emit_trace(
                    state,
                    "memory_read",
                    "memory_adapter",
                    {
                        "run_id": run_id,
                        "node_id": node_id,
                        "node_kind": node_kind,
                        "memory_backend_id": read_result.backend_name,
                        "read_count": int(memory_provenance.get("read_count", 0)),
                        "write_count": int(memory_provenance.get("write_count", 0)),
                    },
                )
                output, post_memory_chain = self._execute_pipe_chain(
                    node["resolved_pipes"]["post_memory"],
                    read_result.payload,
                    context,
                    node,
                    state,
                    chain_name="post_memory",
                )
                diagnostics.extend(post_memory_chain.get("diagnostics", []))
                pipe_provenance = [post_memory_chain]
        else:
            raise ScenaNodeKindError(f"unsupported node type '{target_kind}'")

        if target_kind in {"persona", "cluster"}:
            pipe_provenance = []

        binding_meta = self._bind_output(node, output, state, diagnostics, node_kind=node_kind)
        finished_at = datetime.now(timezone.utc).isoformat()

        resolved_target = {
            "persona_id": target_ref if target_kind == "persona" else "",
            "cluster_id": target_ref if target_kind == "cluster" else "",
            "provider_id": str(provider_provenance.get("provider_name") or node.get("provider") or ""),
            "tool_id": target_ref if target_kind in {"tool", "provider-direct"} else "",
        }

        timing = {
            "started_at": started_at,
            "finished_at": finished_at,
            "duration_ms": self._duration_ms(started_at, finished_at),
        }

        provider_details = {
            "provider_name": str(provider_provenance.get("provider_name", "")),
            "model_name": str(provider_provenance.get("model_name", "")),
            "retry_attempts": int(provider_provenance.get("retry_attempts", 0)),
            "fallbacks_used": list(provider_provenance.get("fallbacks_used", [])),
            "latency_ms": int(provider_provenance.get("latency_ms", 0) or 0),
        }
        memory_details = {
            "memory_backend_id": str(memory_provenance.get("memory_backend_id", "")),
            "read_count": int(memory_provenance.get("read_count", 0)),
            "write_count": int(memory_provenance.get("write_count", 0)),
            "latency_ms": int(memory_provenance.get("latency_ms", 0) or 0),
            "policy": dict(memory_provenance.get("policy", {})),
        }
        pipe_details = {
            "pipe_chain": [item.get("chain") for item in pipe_provenance if item.get("chain")],
            "step_outcomes": [
                {
                    "chain": item.get("chain"),
                    "steps": item.get("steps", []),
                    "outcome": item.get("outcome"),
                }
                for item in pipe_provenance
            ],
        }
        binding_details = {
            "output_names": list(binding_meta.get("output_names", [])),
            "final_value_type": str(binding_meta.get("final_value_type", "")),
            "output_name": str(binding_meta.get("output_name", "")),
            "started_at": str(binding_meta.get("started_at", "")),
            "finished_at": str(binding_meta.get("finished_at", "")),
        }
        outcome = {
            "status": "success",
            "error_type": "",
            "error_code": "",
        }

        provenance = {
            "run_id": run_id,
            "node_id": node_id,
            "node_kind": node_kind,
            "resolved_target": resolved_target,
            "timing": timing,
            "provider": provider_details,
            "memory": memory_details,
            "pipes": pipe_details,
            "binding": binding_details,
            "outcome": outcome,
            # Backward-compatible fields used by existing X.11 suites.
            "target": target_kind,
            "started_at": started_at,
            "finished_at": finished_at,
            "provider_id": provider_details["provider_name"],
            "memory_backend_id": memory_details["memory_backend_id"],
            "output_name": binding_details["output_name"],
            "output_names": binding_details["output_names"],
            "output_binding_started_at": binding_details["started_at"],
            "output_binding_finished_at": binding_details["finished_at"],
            "final_value_type": binding_details["final_value_type"],
            "pipe_chain": pipe_details["pipe_chain"],
            "pipe_sequence": [
                {
                    "chain": item.get("chain"),
                    "steps": item.get("steps", []),
                    "outcome": item.get("outcome"),
                    "started_at": item.get("started_at"),
                    "finished_at": item.get("finished_at"),
                }
                for item in pipe_provenance
                if item.get("steps")
            ],
        }

        self._attach_provenance_refs(node_id=node_id, diagnostics=diagnostics)
        post_node_snapshot = self._capture_snapshot(kind="runtime", run_id=run_id)
        post_node_snapshot_id = str(post_node_snapshot.get("snapshot_id", ""))
        self._record_snapshot_ref(state, post_node_snapshot)
        self._emit_trace(
            state,
            "stage_execution_end",
            "runtime_loop",
            {
                "run_id": run_id,
                "node_id": node_id,
                "node_kind": node_kind,
                "status": "success",
                "duration_ms": timing["duration_ms"],
                "post_node_snapshot_id": post_node_snapshot_id,
            },
        )

        provenance["pre_node_snapshot_id"] = pre_node_snapshot_id
        provenance["post_node_snapshot_id"] = post_node_snapshot_id
        provenance["snapshot_refs"] = {
            "pre": pre_node_snapshot_id,
            "post": post_node_snapshot_id,
        }

        return ScenaNodeResult(
            node_id=node_id,
            status="success",
            target=target_kind,
            output=output,
            diagnostics=diagnostics,
            provenance=provenance,
        )

    def _execute_pipe_chain(
        self,
        resolved_pipe_chain: list[dict[str, Any]],
        value: Any,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        state: dict[str, Any],
        *,
        chain_name: str,
    ) -> tuple[Any, dict[str, Any]]:
        node_id = str(node_descriptor.get("id", ""))
        run_id = str(state.get("run_id", ""))
        started_at = datetime.now(timezone.utc).isoformat()
        chain_record: dict[str, Any] = {
            "chain": chain_name,
            "started_at": started_at,
            "finished_at": started_at,
            "outcome": "success",
            "steps": [],
            "diagnostics": [],
        }

        if not resolved_pipe_chain:
            return value, chain_record

        self._emit_trace(
            state,
            "stage_observability_start",
            "runtime_loop",
            {
                "run_id": run_id,
                "node_id": node_id,
                "trace_event": "pipe_chain_start",
                "pipe_name": chain_name,
                "step_index": -1,
            },
        )

        current = value
        for step_index, pipe in enumerate(resolved_pipe_chain):
            pipe_name = str(pipe.get("name", ""))
            try:
                resolved_args = self._resolve_pipe_arguments(
                    pipe.get("args") or {},
                    state,
                )
            except PipeArgumentResolutionError:
                chain_record["outcome"] = "failed"
                chain_record["finished_at"] = datetime.now(timezone.utc).isoformat()
                raise

            self._emit_trace(
                state,
                "stage_execution_start",
                "runtime_loop",
                {
                    "run_id": run_id,
                    "node_id": node_id,
                    "trace_event": "pipe_step",
                    "pipe_name": pipe_name,
                    "step_index": step_index,
                },
            )

            try:
                current = self._execute_single_pipe(
                    pipe=pipe,
                    value=current,
                    context=context,
                    node_descriptor=node_descriptor,
                    state=state,
                    resolved_args=resolved_args,
                )
            except (PipeExecutionError, PipeTypeError, PipeArgumentResolutionError) as exc:
                chain_record["outcome"] = "failed"
                chain_record["diagnostics"].append(
                    {
                        "code": "pipe_step_failed",
                        "message": str(exc),
                        "pipe_name": pipe_name,
                        "step_index": step_index,
                    }
                )
                chain_record["steps"].append(
                    {
                        "pipe_name": pipe_name,
                        "step_index": step_index,
                        "outcome": "failed",
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                    }
                )
                chain_record["finished_at"] = datetime.now(timezone.utc).isoformat()
                self._emit_trace(
                    state,
                    "error_raised",
                    "runtime",
                    {
                        "run_id": run_id,
                        "node_id": node_id,
                        "trace_event": "pipe_step",
                        "pipe_name": pipe_name,
                        "step_index": step_index,
                        "error": str(exc),
                    },
                )
                raise

            chain_record["steps"].append(
                {
                    "pipe_name": pipe_name,
                    "step_index": step_index,
                    "outcome": "success",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
            )
            self._emit_trace(
                state,
                "stage_execution_end",
                "runtime_loop",
                {
                    "run_id": run_id,
                    "node_id": node_id,
                    "trace_event": "pipe_step",
                    "pipe_name": pipe_name,
                    "step_index": step_index,
                },
            )

        chain_record["finished_at"] = datetime.now(timezone.utc).isoformat()
        self._emit_trace(
            state,
            "stage_observability_end",
            "runtime_loop",
            {
                "run_id": run_id,
                "node_id": node_id,
                "trace_event": "pipe_chain_end",
                "pipe_name": chain_name,
                "step_index": len(resolved_pipe_chain) - 1,
            },
        )
        return current, chain_record

    def _execute_single_pipe(
        self,
        *,
        pipe: dict[str, Any],
        value: Any,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        state: dict[str, Any],
        resolved_args: dict[str, Any],
    ) -> Any:
        pipe_name = str(pipe.get("name", ""))
        pipe_type = str(pipe.get("pipe_type", "adapter")).strip().lower()

        if pipe_type == "builtin":
            return self._execute_builtin_pipe(pipe_name, value, resolved_args)
        if pipe_type == "provider":
            prompt_payload = resolved_args.get("prompt", value)
            if isinstance(prompt_payload, (set, bytes, bytearray)):
                raise PipePolicyError("provider-backed pipe prompt payload must be JSON-compatible")
            invoke_result = self._provider_engine.invoke(
                context,
                {
                    "id": str(node_descriptor.get("id", "")),
                    "run_id": str(state.get("run_id", "")),
                    "provider": resolved_args.get("provider") or node_descriptor.get("provider"),
                    "model": resolved_args.get("model") or node_descriptor.get("model"),
                },
                prompt_payload,
                resolved_target={
                    "provider": resolved_args.get("provider") or node_descriptor.get("provider"),
                    "model": resolved_args.get("model") or node_descriptor.get("model"),
                },
            )
            return invoke_result.output_text
        if pipe_type == "memory":
            operation = str(resolved_args.get("operation", "read")).strip().lower()
            if operation in {"write", "store"}:
                value_payload = resolved_args.get("value", value)
                if isinstance(value_payload, (set, bytes, bytearray)):
                    raise PipePolicyError("memory-backed pipe write payload must be JSON-compatible")
                write_result = self._memory_engine.write_from_node(
                    context,
                    {
                        "id": str(node_descriptor.get("id", "")),
                        "run_id": str(state.get("run_id", "")),
                        "memory_backend": resolved_args.get("memory_backend") or node_descriptor.get("memory_backend"),
                    },
                    value_payload,
                )
                return write_result.payload
            query_payload = resolved_args.get("query", value)
            if isinstance(query_payload, (set, bytes, bytearray)):
                raise PipePolicyError("memory-backed pipe read query must be string/list/mapping")
            read_result = self._memory_engine.read_for_node(
                context,
                {
                    "id": str(node_descriptor.get("id", "")),
                    "run_id": str(state.get("run_id", "")),
                    "memory_backend": resolved_args.get("memory_backend") or node_descriptor.get("memory_backend"),
                },
                query_payload,
            )
            return read_result.payload

        adapter = pipe.get("adapter")
        if not callable(adapter):
            raise PipeExecutionError(f"pipe '{pipe_name}' is not executable")

        pipe_context = PipeContext(
            session_id=str(state.get("run_id", "")),
            trace_id=str(node_descriptor.get("id", "")),
            metadata={"pipe": pipe_name, "args": resolved_args},
        )
        try:
            return adapter(value, context=pipe_context, **resolved_args)
        except TypeError:
            try:
                return adapter(value, context=pipe_context)
            except TypeError:
                try:
                    return adapter(value)
                except Exception as exc:
                    raise PipeExecutionError(f"pipe '{pipe_name}' failed: {exc}") from exc
        except Exception as exc:
            raise PipeExecutionError(f"pipe '{pipe_name}' failed: {exc}") from exc

    def _resolve_pipe_arguments(self, args: dict[str, Any], state: dict[str, Any]) -> dict[str, Any]:
        resolved: dict[str, Any] = {}
        for key, value in args.items():
            resolved[key] = self._resolve_pipe_argument_value(value, state)
        return resolved

    def _resolve_pipe_argument_value(self, value: Any, state: dict[str, Any]) -> Any:
        if isinstance(value, dict):
            if "literal" in value:
                return value["literal"]
            if "var" in value:
                var_name = str(value.get("var", "")).strip()
                if var_name not in state["variables"]:
                    raise PipeArgumentResolutionError(f"unknown scena variable '{var_name}'")
                return state["variables"][var_name]
            if "node" in value:
                node_id = str(value.get("node", "")).strip()
                if node_id not in state["node_outputs"]:
                    raise PipeArgumentResolutionError(f"unknown upstream node '{node_id}'")
                return state["node_outputs"][node_id]
            return {k: self._resolve_pipe_argument_value(v, state) for k, v in value.items()}
        if isinstance(value, list):
            return [self._resolve_pipe_argument_value(item, state) for item in value]
        if isinstance(value, str):
            if value.startswith("${var:") and value.endswith("}"):
                var_name = value[6:-1].strip()
                if var_name not in state["variables"]:
                    raise PipeArgumentResolutionError(f"unknown scena variable '{var_name}'")
                return state["variables"][var_name]
            if value.startswith("${node:") and value.endswith("}"):
                node_id = value[7:-1].strip()
                if node_id not in state["node_outputs"]:
                    raise PipeArgumentResolutionError(f"unknown upstream node '{node_id}'")
                return state["node_outputs"][node_id]
            if value.startswith("${pipe:") and value.endswith("}"):
                raise PipeArgumentResolutionError("pipe-to-pipe recursive references are unsupported")
        return value

    def _execute_builtin_pipe(self, pipe_name: str, value: Any, args: dict[str, Any]) -> Any:
        # Scena built-ins are runtime intrinsics for node execution only.
        # They do not participate in Chord interpolation filters or governed Chorais pipe registries.
        if pipe_name == "string.strip":
            if not isinstance(value, str):
                raise PipeTypeError("string.strip requires string input")
            raw_chars = args.get("chars")
            if raw_chars is None:
                return value.strip()
            return value.strip(str(raw_chars))
        if pipe_name == "string.upper":
            if not isinstance(value, str):
                raise PipeTypeError("string.upper requires string input")
            return value.upper()
        if pipe_name == "string.lower":
            if not isinstance(value, str):
                raise PipeTypeError("string.lower requires string input")
            return value.lower()
        if pipe_name == "string.concat":
            suffix = str(args.get("suffix", ""))
            prefix = str(args.get("prefix", ""))
            return f"{prefix}{value}{suffix}"
        if pipe_name == "json.loads":
            if not isinstance(value, str):
                raise PipeTypeError("json.loads requires string input")
            import json

            try:
                return json.loads(value)
            except Exception as exc:
                raise PipeExecutionError(f"json.loads failed: {exc}") from exc
        if pipe_name == "json.dumps":
            import json

            try:
                return json.dumps(value, sort_keys=True)
            except Exception as exc:
                raise PipeExecutionError(f"json.dumps failed: {exc}") from exc
        if pipe_name == "list.first":
            if not isinstance(value, list):
                raise PipeTypeError("list.first requires list input")
            return value[0] if value else None
        if pipe_name == "list.length":
            if not isinstance(value, list):
                raise PipeTypeError("list.length requires list input")
            return len(value)
        if pipe_name == "list.join":
            if not isinstance(value, list):
                raise PipeTypeError("list.join requires list input")
            sep = str(args.get("sep", " "))
            return sep.join(str(item) for item in value)
        if pipe_name == "list.unique":
            if not isinstance(value, list):
                raise PipeTypeError("list.unique requires list input")
            seen: list[Any] = []
            for item in value:
                if item not in seen:
                    seen.append(item)
            return seen
        raise PipeExecutionError(f"unsupported built-in pipe '{pipe_name}'")

    @staticmethod
    def _is_builtin_pipe(pipe_name: str) -> bool:
        # Keep intrinsic namespaced tokens to avoid collisions with interpolation filter names.
        return pipe_name in {
            "string.strip",
            "string.upper",
            "string.lower",
            "string.concat",
            "json.loads",
            "json.dumps",
            "list.first",
            "list.length",
            "list.join",
            "list.unique",
        }

    def _bind_output(
        self,
        node: dict[str, Any],
        value: Any,
        state: dict[str, Any],
        diagnostics: list[dict[str, Any]],
        *,
        node_kind: str,
    ) -> dict[str, Any]:
        node_id = str(node["id"])
        started_at = datetime.now(timezone.utc).isoformat()
        output_name = str(node.get("output_name") or node_id).strip()
        if not output_name:
            raise ScenaOutputBindingError(f"node '{node_id}' produced empty output_name")

        self._emit_trace(
            state,
            "stage_observability_start",
            "runtime_loop",
            {
                "run_id": state["run_id"],
                "node_id": node_id,
                "node_kind": node_kind,
                "output_name": output_name,
                "trace_event": "output_binding_start",
            },
        )

        try:
            self._validate_output_for_binding(node, value)
            binding_entries = self._build_binding_entries(node, value)

            names = list(binding_entries)
            if len(names) != len(set(names)):
                raise ScenaOutputBindingError(
                    f"node '{node_id}' produced ambiguous output names"
                )

            for bind_key in names:
                if bind_key in state["variables"]:
                    raise ScenaOutputBindingError(
                        f"variable '{bind_key}' already bound; silent overwrite is not allowed"
                    )

            state["node_outputs"][node_id] = value
            for bind_key, bound_value in binding_entries.items():
                state["variables"][bind_key] = bound_value
        except (ScenaOutputBindingError, ScenaOutputTypeError) as exc:
            diagnostics.append(
                {
                    "code": "output_binding_failed",
                    "message": str(exc),
                    "output_name": output_name,
                }
            )
            raise

        names = list(binding_entries)

        if any(node.get(key) for key in ("retry_policy", "fallback_policy", "provider_policy", "memory_policy", "memory_write_policy", "memory_read_policy")):
            diagnostics.append(
                {
                    "code": "output_binding_policy_context",
                    "message": "Output binding preserved policy-aware runtime context",
                    "output_name": output_name,
                }
            )
        diagnostics.append(
            {
                "code": "output_binding_applied",
                "message": "Output binding applied",
                "output_name": output_name,
                "output_names": names,
            }
        )

        self._emit_trace(
            state,
            "stage_observability_end",
            "runtime_loop",
            {
                "run_id": state["run_id"],
                "node_id": node_id,
                "node_kind": node_kind,
                "binding": output_name,
                "trace_event": "scena_variable_bound",
            },
        )

        final_value_type = type(value).__name__
        self._emit_trace(
            state,
            "stage_observability_end",
            "runtime_loop",
            {
                "run_id": state["run_id"],
                "node_id": node_id,
                "node_kind": node_kind,
                "output_name": output_name,
                "output_names": names,
                "final_value_type": final_value_type,
                "trace_event": "output_binding_end",
            },
        )

        finished_at = datetime.now(timezone.utc).isoformat()
        return {
            "output_name": output_name,
            "output_names": names,
            "started_at": started_at,
            "finished_at": finished_at,
            "final_value_type": final_value_type,
        }

    def _build_binding_entries(self, node: dict[str, Any], value: Any) -> dict[str, Any]:
        node_id = str(node.get("id", ""))
        output_name = str(node.get("output_name") or node_id)
        raw_keys = node.get("output_keys")
        output_keys: list[str] = []
        if isinstance(raw_keys, list):
            output_keys = [str(item).strip() for item in raw_keys if str(item).strip()]
            if len(output_keys) != len(set(output_keys)):
                raise ScenaOutputBindingError(
                    f"node '{node_id}' produced ambiguous output names"
                )
            if output_keys and "." in output_name:
                raise ScenaOutputBindingError(
                    f"node '{node_id}' output_name '{output_name}' is ambiguous for multi-output binding"
                )

        if output_keys:
            if not isinstance(value, dict):
                raise ScenaOutputTypeError(
                    f"node '{node_id}' declared multiple outputs but value is not an object"
                )
            entries: dict[str, Any] = {}
            for key in output_keys:
                if key not in value:
                    raise ScenaOutputTypeError(
                        f"node '{node_id}' missing declared output key '{key}'"
                    )
                entries[f"{output_name}.{key}"] = value[key]
            return entries

        return {output_name: value}

    def _validate_output_for_binding(self, node: dict[str, Any], value: Any) -> None:
        node_id = str(node.get("id", ""))
        allow_null = bool(node.get("allow_null_output"))
        if value is None and not allow_null:
            raise ScenaOutputTypeError(
                f"node '{node_id}' produced null output but null output is not allowed"
            )

        try:
            json.dumps(value)
        except TypeError as exc:
            raise ScenaOutputTypeError(
                f"node '{node_id}' produced non-JSON-serializable output: {exc}"
            ) from exc

        schema = node.get("output_schema")
        if isinstance(schema, dict) and schema:
            expected = str(schema.get("type", "")).strip().lower()
            if expected and not self._matches_schema_type(expected, value):
                raise ScenaOutputTypeError(
                    f"node '{node_id}' output type mismatch: expected '{expected}', got '{type(value).__name__}'"
                )

    @staticmethod
    def _validate_execution_contract(*, run_id: str, scena_spec: dict[str, Any] | None, initial_context: Any) -> None:
        if not isinstance(run_id, str) or not run_id.strip():
            raise ScenaExecutionContractError("run_id must be a non-empty string")
        if scena_spec is not None and not isinstance(scena_spec, dict):
            raise ScenaExecutionContractError("scena_spec must be a mapping when provided")
        if initial_context is not None and not isinstance(initial_context, (dict, ExecutionContext)):
            raise ScenaExecutionContractError("initial_context must be a mapping or ExecutionContext")
        if isinstance(initial_context, dict):
            raw_variables = initial_context.get("variables", {})
            if raw_variables is not None and not isinstance(raw_variables, dict):
                raise ScenaExecutionContractError("initial_context.variables must be a mapping")

    @staticmethod
    def _matches_schema_type(expected: str, value: Any) -> bool:
        if expected == "string":
            return isinstance(value, str)
        if expected == "number":
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if expected == "integer":
            return isinstance(value, int) and not isinstance(value, bool)
        if expected == "boolean":
            return isinstance(value, bool)
        if expected == "object":
            return isinstance(value, dict)
        if expected == "array":
            return isinstance(value, list)
        if expected == "null":
            return value is None
        return True

    def _emit_trace(
        self,
        state: dict[str, Any],
        event_kind: str,
        source: str,
        metadata: dict[str, Any],
    ) -> None:
        if event_kind not in RUNTIME_TRACE_EVENT_KINDS:
            return
        if source not in RUNTIME_TRACE_EVENT_SOURCES:
            return
        logical_time = int(state["logical_time"])
        event = {
            "event_id": f"{state['run_id']}:{logical_time:08d}:{event_kind}",
            "event_kind": event_kind,
            "source": source,
            "logical_time": logical_time,
            "metadata": dict(metadata),
        }
        state["trace"].append(event)
        state["logical_time"] = logical_time + 1

    @staticmethod
    def _new_provenance_summary(run_id: str, started_at: str) -> dict[str, Any]:
        return {
            "run_id": run_id,
            "status": "running",
            "started_at": started_at,
            "finished_at": "",
            "duration_ms": 0,
            "nodes": {},
            "snapshot_refs": {},
            "counts": {
                "executed": 0,
                "success": 0,
                "failed": 0,
                "blocked": 0,
            },
        }

    def _capture_snapshot(self, *, kind: str, run_id: str | None) -> dict[str, Any]:
        method_name = {
            "runtime": "get_runtime_snapshot",
            "provider": "get_provider_snapshot",
            "memory": "get_memory_snapshot",
            "persona": "get_persona_snapshot",
            "cluster": "get_cluster_snapshot",
            "scena": "get_scena_snapshot",
        }.get(kind)
        if not method_name:
            raise TypedSnapshotIntegrityError(
                f"unsupported snapshot kind '{kind}'",
                details={"snapshot_kind": kind, "run_id": str(run_id or "")},
            )

        snapshot: dict[str, Any]
        method = getattr(self._hub, method_name, None)
        if not callable(method):
            raise TypedSnapshotAuthorityError(
                f"hub does not provide snapshot API '{method_name}'",
                details={"snapshot_kind": kind, "run_id": str(run_id or ""), "method_name": method_name},
            )

        try:
            if kind == "scena":
                snapshot = method(str(run_id or ""))
            else:
                snapshot = method()
        except Exception as exc:
            raise TypedSnapshotAuthorityError(
                f"failed to capture {kind} snapshot via hub authority",
                details={
                    "snapshot_kind": kind,
                    "run_id": str(run_id or ""),
                    "method_name": method_name,
                    "source_error_type": type(exc).__name__,
                },
                underlying=exc,
            ) from exc

        required = ("snapshot_id", "snapshot_kind", "timestamp")
        if not isinstance(snapshot, dict):
            raise TypedSnapshotIntegrityError(
                "hub snapshot payload is malformed",
                details={"snapshot_kind": kind, "run_id": str(run_id or ""), "reason": "not_a_mapping"},
            )
        if any(not str(snapshot.get(key, "")).strip() for key in required):
            raise TypedSnapshotMissingError(
                "hub snapshot payload missing required fields",
                details={
                    "snapshot_kind": kind,
                    "run_id": str(run_id or ""),
                    "missing_fields": [key for key in required if not str(snapshot.get(key, "")).strip()],
                },
            )

        snapshot_id = str(snapshot.get("snapshot_id", "")).strip()
        getter = getattr(self._hub, "get_snapshot", None)
        authoritative = snapshot
        if callable(getter):
            try:
                authoritative = getter(snapshot_id)
            except Exception as exc:
                source_error_type = type(exc).__name__
                if source_error_type == "SnapshotNotFoundError":
                    raise TypedSnapshotMissingError(
                        f"hub snapshot id '{snapshot_id}' was not found",
                        details={"snapshot_kind": kind, "run_id": str(run_id or ""), "snapshot_id": snapshot_id},
                        underlying=exc,
                    ) from exc
                raise TypedSnapshotAuthorityError(
                    f"failed to retrieve hub-authoritative snapshot '{snapshot_id}'",
                    details={
                        "snapshot_kind": kind,
                        "run_id": str(run_id or ""),
                        "snapshot_id": snapshot_id,
                        "source_error_type": source_error_type,
                    },
                    underlying=exc,
                ) from exc

        if not isinstance(authoritative, dict):
            raise TypedSnapshotIntegrityError(
                f"hub snapshot '{snapshot_id}' payload is corrupted",
                details={"snapshot_kind": kind, "run_id": str(run_id or ""), "snapshot_id": snapshot_id},
            )
        if str(authoritative.get("snapshot_id", "")).strip() != snapshot_id:
            raise TypedSnapshotIntegrityError(
                "hub snapshot id mismatch between capture and authoritative retrieval",
                details={
                    "snapshot_kind": kind,
                    "run_id": str(run_id or ""),
                    "expected_snapshot_id": snapshot_id,
                    "actual_snapshot_id": str(authoritative.get("snapshot_id", "")),
                },
            )
        if any(not str(authoritative.get(key, "")).strip() for key in required):
            raise TypedSnapshotMissingError(
                "authoritative hub snapshot missing required fields",
                details={
                    "snapshot_kind": kind,
                    "run_id": str(run_id or ""),
                    "snapshot_id": snapshot_id,
                    "missing_fields": [key for key in required if not str(authoritative.get(key, "")).strip()],
                },
            )

        try:
            json.dumps(authoritative, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise TypedSnapshotIntegrityError(
                "authoritative hub snapshot is not JSON-serializable",
                details={"snapshot_kind": kind, "run_id": str(run_id or ""), "snapshot_id": snapshot_id},
                underlying=exc,
            ) from exc
        return authoritative

    def _record_snapshot_ref(self, state: dict[str, Any], snapshot: dict[str, Any]) -> None:
        snapshot_id = str(snapshot.get("snapshot_id", "")).strip()
        if not snapshot_id:
            raise TypedSnapshotMissingError("snapshot_id is required", details={"snapshot": dict(snapshot)})
        summary = state.get("provenance_summary")
        if not isinstance(summary, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary must be a mapping")
        refs = summary.get("snapshot_refs")
        if not isinstance(refs, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary.snapshot_refs must be a mapping")
        refs[snapshot_id] = {
            "snapshot_id": snapshot_id,
            "snapshot_kind": str(snapshot.get("snapshot_kind", "")),
            "timestamp": str(snapshot.get("timestamp", "")),
            "run_id": str(snapshot.get("run_id", "")),
        }

    def _append_provenance_node(self, state: dict[str, Any], node_provenance: dict[str, Any]) -> None:
        summary = state.get("provenance_summary")
        if not isinstance(summary, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary must be a mapping")
        nodes = summary.get("nodes")
        if not isinstance(nodes, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary.nodes must be a mapping")

        node_id = str(node_provenance.get("node_id", "")).strip()
        if not node_id:
            raise ScenaRuntimeProvenanceError("node provenance missing node_id")

        nodes[node_id] = dict(node_provenance)
        counts = summary.get("counts")
        if not isinstance(counts, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary.counts must be a mapping")

        counts["executed"] = len(nodes)
        outcome = self._as_mapping(node_provenance.get("outcome"))
        status = str(outcome.get("status", "")).strip().lower()
        if status == "success":
            counts["success"] = int(counts.get("success", 0)) + 1
        elif status == "blocked":
            counts["blocked"] = int(counts.get("blocked", 0)) + 1
        else:
            counts["failed"] = int(counts.get("failed", 0)) + 1

    def _finalize_provenance_summary(self, state: dict[str, Any], *, status: str) -> None:
        summary = state.get("provenance_summary")
        if not isinstance(summary, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary must be a mapping")
        finished_at = datetime.now(timezone.utc).isoformat()
        started_at = str(summary.get("started_at", ""))
        summary["status"] = status
        summary["finished_at"] = finished_at
        summary["duration_ms"] = self._duration_ms(started_at, finished_at)

    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        run_id = str(state.get("run_id", "")).strip()
        summary = state.get("provenance_summary")
        if not isinstance(summary, dict):
            raise ScenaRuntimeProvenanceError("provenance_summary must be a mapping")

        nodes = self._as_mapping(summary.get("nodes"))
        node_provenance = {node_id: self._as_mapping(nodes[node_id]) for node_id in sorted(nodes)}

        snapshot_refs = self._as_mapping(summary.get("snapshot_refs"))
        referenced_snapshot_ids: set[str] = set()
        scena_start_id = str(summary.get("scena_start_snapshot_id", "")).strip()
        scena_end_id = str(summary.get("scena_end_snapshot_id", "")).strip()
        if scena_start_id:
            referenced_snapshot_ids.add(scena_start_id)
        if scena_end_id:
            referenced_snapshot_ids.add(scena_end_id)
        for node_payload in node_provenance.values():
            pre_id = str(node_payload.get("pre_node_snapshot_id", "")).strip()
            post_id = str(node_payload.get("post_node_snapshot_id", "")).strip()
            if pre_id:
                referenced_snapshot_ids.add(pre_id)
            if post_id:
                referenced_snapshot_ids.add(post_id)

        snapshot_index = {
            snapshot_id: self._as_mapping(snapshot_refs.get(snapshot_id))
            for snapshot_id in sorted(referenced_snapshot_ids)
            if snapshot_id in snapshot_refs
        }

        trace_events = list(state.get("trace", []))
        runtime_events: dict[str, Any] = {}
        node_events: dict[str, dict[str, Any]] = {}
        for event in trace_events:
            if not isinstance(event, dict):
                continue
            event_kind = str(event.get("event_kind", "")).strip()
            event_id = str(event.get("event_id", "")).strip()
            metadata = self._as_mapping(event.get("metadata"))
            if event_kind == "runtime_start":
                runtime_events["runtime_start"] = {
                    "event_id": event_id,
                    "snapshot_id": str(metadata.get("scena_start_snapshot_id", "")),
                }
            elif event_kind == "runtime_end":
                runtime_events["runtime_end"] = {
                    "event_id": event_id,
                    "snapshot_id": str(metadata.get("scena_end_snapshot_id", "")),
                    "status": str(metadata.get("status", "")),
                }
            elif event_kind in {"stage_execution_start", "stage_execution_end"}:
                node_id = str(metadata.get("node_id", "")).strip()
                if not node_id:
                    continue
                bucket = node_events.setdefault(node_id, {})
                if event_kind == "stage_execution_start":
                    bucket["stage_execution_start"] = {
                        "event_id": event_id,
                        "snapshot_id": str(metadata.get("pre_node_snapshot_id", "")),
                    }
                else:
                    bucket["stage_execution_end"] = {
                        "event_id": event_id,
                        "snapshot_id": str(metadata.get("post_node_snapshot_id", "")),
                        "status": str(metadata.get("status", "")),
                    }

        chain = {
            "run_id": run_id,
            "scena_provenance": {
                "run_id": str(summary.get("run_id", run_id)),
                "status": str(summary.get("status", "")),
                "started_at": str(summary.get("started_at", "")),
                "finished_at": str(summary.get("finished_at", "")),
                "duration_ms": int(summary.get("duration_ms", 0) or 0),
                "counts": self._as_mapping(summary.get("counts")),
                "scena_start_snapshot_id": scena_start_id,
                "scena_end_snapshot_id": scena_end_id,
            },
            "node_provenance": node_provenance,
            "snapshot_index": snapshot_index,
            "event_index": {
                "runtime": runtime_events,
                "nodes": {node_id: node_events[node_id] for node_id in sorted(node_events)},
            },
        }

        try:
            normalized = json.loads(json.dumps(chain, sort_keys=True, separators=(",", ":")))
        except Exception as exc:
            raise ScenaRuntimeProvenanceError("provenance chain is not JSON-serializable") from exc
        return normalized

    def _derive_and_attach_diagnostics(self, state: dict[str, Any], provenance_chain: dict[str, Any]) -> None:
        if not isinstance(provenance_chain, dict):
            raise ScenaRuntimeDiagnosticsError("provenance_chain must be a mapping")

        node_provenance = self._as_mapping(provenance_chain.get("node_provenance"))
        scena_provenance = self._as_mapping(provenance_chain.get("scena_provenance"))
        snapshot_index = self._as_mapping(provenance_chain.get("snapshot_index"))
        if not scena_provenance:
            raise ScenaRuntimeDiagnosticsError("provenance_chain.scena_provenance is required")

        durations = [
            self._node_duration_ms(self._as_mapping(payload), snapshot_index)
            for payload in node_provenance.values()
            if isinstance(payload, dict)
        ]
        p95_duration = self._percentile_threshold(durations, 95)

        pipe_lengths = [
            self._pipe_chain_length(self._as_mapping(payload))
            for payload in node_provenance.values()
            if isinstance(payload, dict)
        ]
        p90_pipe = self._percentile_threshold(pipe_lengths, 90)

        node_diagnostics: dict[str, dict[str, Any]] = {}
        binding_issues: list[dict[str, Any]] = []
        retry_nodes = 0
        fallback_nodes = 0
        memory_policy_nodes = 0

        for node_id in sorted(node_provenance):
            payload = self._as_mapping(node_provenance.get(node_id))
            node_diag = self._build_node_diagnostics(
                node_id=node_id,
                node_provenance=payload,
                snapshot_index=snapshot_index,
                p95_duration=p95_duration,
            )
            node_diagnostics[node_id] = node_diag

            if int(self._as_mapping(node_diag.get("provider")).get("retry_attempts", 0)) > 0:
                retry_nodes += 1
            if self._as_mapping(node_diag.get("provider")).get("fallbacks_used"):
                fallback_nodes += 1
            if self._as_mapping(node_diag.get("memory")).get("read_count", 0) or self._as_mapping(node_diag.get("memory")).get("write_count", 0):
                memory_policy_nodes += 1

            conflicts = list(self._as_mapping(node_diag.get("binding")).get("binding_conflicts", []))
            if conflicts:
                binding_issues.append({"node_id": node_id, "issues": conflicts})

        hotspot_nodes = [
            node_id
            for node_id, node_diag in node_diagnostics.items()
            if int(self._as_mapping(node_diag.get("pipes")).get("pipe_chain_length", 0)) > 3
            or int(self._as_mapping(node_diag.get("pipes")).get("pipe_chain_length", 0)) > p90_pipe
        ]

        status = str(scena_provenance.get("status", "")).strip().lower()
        executed_nodes = len(node_diagnostics)
        failed_nodes = sum(1 for payload in node_diagnostics.values() if str(payload.get("status", "")) == "failed")
        blocked_nodes = sum(1 for payload in node_diagnostics.values() if str(payload.get("status", "")) == "blocked")
        total_nodes = max(executed_nodes, int(self._as_mapping(scena_provenance.get("counts")).get("executed", executed_nodes)))
        total_duration_ms = int(scena_provenance.get("duration_ms", 0) or 0)
        slowest_node_id = ""
        slowest_duration = -1
        for node_id, payload in node_diagnostics.items():
            duration = int(self._as_mapping(payload.get("timing")).get("duration_ms", 0))
            if duration > slowest_duration:
                slowest_duration = duration
                slowest_node_id = node_id

        scena_diagnostics = {
            "total_nodes": int(total_nodes),
            "executed_nodes": int(executed_nodes),
            "failed_nodes": int(failed_nodes),
            "blocked_nodes": int(blocked_nodes),
            "slowest_node_id": slowest_node_id,
            "total_duration_ms": int(total_duration_ms),
            "policy_effects_summary": {
                "retry_nodes": int(retry_nodes),
                "fallback_nodes": int(fallback_nodes),
                "memory_policy_nodes": int(memory_policy_nodes),
                "status": status,
            },
            "pipe_hotspots": sorted(hotspot_nodes),
            "binding_issues": binding_issues,
        }

        node_diagnostics = self._ensure_json_diagnostics(node_diagnostics)
        scena_diagnostics = self._ensure_json_diagnostics(scena_diagnostics)

        provenance_chain["node_diagnostics"] = node_diagnostics
        provenance_chain["diagnostics"] = scena_diagnostics

        node_results = state.get("node_results")
        if not isinstance(node_results, dict):
            raise ScenaRuntimeDiagnosticsError("node_results must be a mapping")
        for node_id, result in node_results.items():
            if node_id not in node_diagnostics:
                continue
            if not isinstance(result, ScenaNodeResult):
                raise ScenaRuntimeDiagnosticsError("node_results entries must be ScenaNodeResult")
            diag_payload = {"code": "node_diagnostics", "node_id": node_id, "payload": node_diagnostics[node_id]}
            result.diagnostics.append(diag_payload)

        diagnostics = state.get("diagnostics")
        if not isinstance(diagnostics, list):
            raise ScenaRuntimeDiagnosticsError("state.diagnostics must be a list")
        diagnostics.append({"code": "scena_diagnostics", "payload": scena_diagnostics, "run_id": state.get("run_id", "")})

        trace = state.get("trace")
        if not isinstance(trace, list):
            raise ScenaRuntimeDiagnosticsError("state.trace must be a list")
        for event in trace:
            if not isinstance(event, dict):
                continue
            metadata = self._as_mapping(event.get("metadata"))
            event_kind = str(event.get("event_kind", ""))
            if event_kind == "stage_execution_end":
                node_id = str(metadata.get("node_id", "")).strip()
                node_diag = self._as_mapping(node_diagnostics.get(node_id))
                if node_diag:
                    metadata["node_diagnostic_flags"] = {
                        "slow": bool(self._as_mapping(node_diag.get("timing")).get("slow_node_flag", False)),
                        "failed": str(node_diag.get("status", "")) == "failed",
                        "blocked": str(node_diag.get("status", "")) == "blocked",
                    }
                    metadata["diagnostic_summary"] = {
                        "duration_ms": int(self._as_mapping(node_diag.get("timing")).get("duration_ms", 0)),
                        "pipe_chain_length": int(self._as_mapping(node_diag.get("pipes")).get("pipe_chain_length", 0)),
                    }
            elif event_kind == "runtime_end":
                metadata["diagnostic_summary"] = {
                    "executed_nodes": int(scena_diagnostics.get("executed_nodes", 0)),
                    "failed_nodes": int(scena_diagnostics.get("failed_nodes", 0)),
                    "blocked_nodes": int(scena_diagnostics.get("blocked_nodes", 0)),
                    "total_duration_ms": int(scena_diagnostics.get("total_duration_ms", 0)),
                }
            event["metadata"] = metadata

    def _build_node_diagnostics(
        self,
        *,
        node_id: str,
        node_provenance: dict[str, Any],
        snapshot_index: dict[str, Any],
        p95_duration: int,
    ) -> dict[str, Any]:
        outcome = self._as_mapping(node_provenance.get("outcome"))
        status = str(outcome.get("status", "failed")).strip().lower() or "failed"
        timing_payload = self._as_mapping(node_provenance.get("timing"))
        duration_ms = self._node_duration_ms(node_provenance, snapshot_index)

        provider = self._as_mapping(node_provenance.get("provider"))
        memory = self._as_mapping(node_provenance.get("memory"))
        pipes = self._as_mapping(node_provenance.get("pipes"))
        binding = self._as_mapping(node_provenance.get("binding"))

        failed_pipe_step = ""
        for step in list(pipes.get("step_outcomes", [])):
            step_map = self._as_mapping(step)
            for step_item in list(step_map.get("steps", [])):
                step_detail = self._as_mapping(step_item)
                if str(step_detail.get("outcome", "")).lower() == "failed":
                    failed_pipe_step = str(step_detail.get("pipe_name", ""))
                    break
            if failed_pipe_step:
                break

        binding_conflicts: list[str] = []
        error_code = str(outcome.get("error_code", "")).strip()
        final_value_type = str(binding.get("final_value_type", "")).strip()
        if error_code == "output_binding_failed":
            binding_conflicts.append("output_binding_failed")
        if error_code == "scena_variable_binding_failed":
            binding_conflicts.append("variable_binding_failed")
        if error_code == "output_binding_failed" and not final_value_type:
            binding_conflicts.append("schema_mismatch")

        node_diag = {
            "status": status,
            "error_type": str(outcome.get("error_type", "")) if status != "success" else "",
            "error_code": error_code if status != "success" else "",
            "timing": {
                "duration_ms": int(duration_ms),
                "slow_node_flag": bool(duration_ms > p95_duration or duration_ms > 500),
            },
            "provider": {
                "retry_attempts": int(provider.get("retry_attempts", 0) or 0),
                "fallbacks_used": list(provider.get("fallbacks_used", [])),
                "provider_latency_ms": int(provider.get("latency_ms", timing_payload.get("duration_ms", 0)) or 0),
            },
            "memory": {
                "read_count": int(memory.get("read_count", 0) or 0),
                "write_count": int(memory.get("write_count", 0) or 0),
                "memory_latency_ms": int(memory.get("latency_ms", 0) or 0),
            },
            "pipes": {
                "pipe_chain_length": int(self._pipe_chain_length(node_provenance)),
                "failed_pipe_step": failed_pipe_step,
            },
            "binding": {
                "output_count": len(list(binding.get("output_names", []))),
                "binding_conflicts": sorted(set(binding_conflicts)),
            },
            "node_id": node_id,
        }
        return node_diag

    def _node_duration_ms(self, node_provenance: dict[str, Any], snapshot_index: dict[str, Any]) -> int:
        timing = self._as_mapping(node_provenance.get("timing"))
        duration_ms = int(timing.get("duration_ms", 0) or 0)
        if duration_ms > 0:
            return duration_ms

        pre_id = str(node_provenance.get("pre_node_snapshot_id", "")).strip()
        post_id = str(node_provenance.get("post_node_snapshot_id", "")).strip()
        pre_meta = self._as_mapping(snapshot_index.get(pre_id))
        post_meta = self._as_mapping(snapshot_index.get(post_id))
        started_at = str(pre_meta.get("timestamp", "")).strip()
        finished_at = str(post_meta.get("timestamp", "")).strip()
        if started_at and finished_at:
            return self._duration_ms(started_at, finished_at)
        return duration_ms

    @staticmethod
    def _percentile_threshold(values: list[int], percentile: int) -> int:
        if not values:
            return 0
        ordered = sorted(int(item) for item in values)
        rank = int(round((percentile / 100.0) * (len(ordered) - 1)))
        rank = max(0, min(rank, len(ordered) - 1))
        return int(ordered[rank])

    def _pipe_chain_length(self, node_provenance: dict[str, Any]) -> int:
        pipes = self._as_mapping(node_provenance.get("pipes"))
        step_outcomes = list(pipes.get("step_outcomes", []))
        if step_outcomes:
            total = 0
            for item in step_outcomes:
                total += len(list(self._as_mapping(item).get("steps", [])))
            return total
        return len(list(pipes.get("pipe_chain", [])))

    def _ensure_json_diagnostics(self, payload: Any) -> Any:
        try:
            return json.loads(json.dumps(payload, sort_keys=True, separators=(",", ":")))
        except Exception as exc:
            raise ScenaRuntimeDiagnosticsError("diagnostics payload is not JSON-serializable") from exc

    def _publish_provenance_chain(self, run_id: str, chain: dict[str, Any]) -> None:
        recorder = getattr(self._hub, "record_scena_provenance_chain", None)
        if not callable(recorder):
            return
        try:
            recorder(run_id, chain)
        except Exception as exc:
            raise ScenaRuntimeProvenanceError(f"failed to publish provenance chain: {exc}") from exc

    def get_scena_provenance_chain(self, run_id: str) -> dict[str, Any]:
        getter = getattr(self._hub, "get_scena_provenance_chain", None)
        if not callable(getter):
            raise ScenaProvenanceNotFoundError(run_id)
        try:
            chain = getter(run_id)
        except Exception as exc:
            if isinstance(exc, KeyError):
                raise ScenaProvenanceNotFoundError(run_id) from exc
            raise
        if not isinstance(chain, dict):
            raise ScenaRuntimeProvenanceError("hub returned malformed provenance chain")
        return chain

    def _build_failed_node_result(self, *, node: dict[str, Any], run_id: str, error: Exception) -> ScenaNodeResult:
        node_id = str(node.get("id", ""))
        node_kind = self._canonical_node_kind(str(node.get("kind", "tool")))
        finished_at = datetime.now(timezone.utc).isoformat()
        started_at = finished_at
        typed_payload = typed_error_payload(
            error,
            default_error_code=self._infer_error_code(error),
            default_error_type=type(error).__name__,
            details={"run_id": run_id, "node_id": node_id, "node_kind": node_kind},
        )
        outcome_status = "blocked" if self._is_governance_blocked_error(error) else "failed"
        error_code = str(typed_payload.get("error_code", "runtime.scena.execution_failed"))
        error_type = str(typed_payload.get("error_type", type(error).__name__))
        provenance = {
            "run_id": run_id,
            "node_id": node_id,
            "node_kind": node_kind,
            "resolved_target": {
                "persona_id": str(node.get("target_ref", "")) if node_kind == "persona" else "",
                "cluster_id": str(node.get("target_ref", "")) if node_kind == "cluster" else "",
                "provider_id": str(node.get("provider", "")),
                "tool_id": str(node.get("target_ref", "")) if node_kind in {"tool", "provider-direct"} else "",
            },
            "timing": {
                "started_at": started_at,
                "finished_at": finished_at,
                "duration_ms": 0,
            },
            "provider": {
                "provider_name": "",
                "model_name": "",
                "retry_attempts": 0,
                "fallbacks_used": [],
                "latency_ms": 0,
            },
            "memory": {
                "memory_backend_id": str(node.get("memory_backend", "")),
                "read_count": 0,
                "write_count": 0,
                "latency_ms": 0,
                "policy": {},
            },
            "pipes": {
                "pipe_chain": [],
                "step_outcomes": [],
            },
            "binding": {
                "output_names": [],
                "final_value_type": "",
                "output_name": "",
                "started_at": "",
                "finished_at": "",
            },
            "outcome": {
                "status": outcome_status,
                "error_type": error_type,
                "error_code": error_code,
            },
            "target": str(node.get("kind", "")),
            "started_at": started_at,
            "finished_at": finished_at,
            "provider_id": "",
            "memory_backend_id": str(node.get("memory_backend", "")),
            "output_name": "",
            "output_names": [],
            "output_binding_started_at": "",
            "output_binding_finished_at": "",
            "final_value_type": "",
            "pipe_chain": [],
            "pipe_sequence": [],
        }

        diagnostics = [
            {
                "code": error_code or "node_execution_failed",
                "message": str(typed_payload.get("message", str(error))),
                "error_code": error_code,
                "error_type": error_type,
                "details": typed_payload.get("details", {}),
                "provenance_ref": {"node_id": node_id},
            }
        ]

        return ScenaNodeResult(
            node_id=node_id,
            status=outcome_status,
            target=str(node.get("kind", "")),
            output=None,
            diagnostics=diagnostics,
            provenance=provenance,
        )

    @staticmethod
    def _attach_provenance_refs(*, node_id: str, diagnostics: list[dict[str, Any]]) -> None:
        for item in diagnostics:
            if not isinstance(item, dict):
                continue
            item.setdefault("provenance_ref", {"node_id": node_id})

    @staticmethod
    def _duration_ms(started_at: str, finished_at: str) -> int:
        try:
            started = datetime.fromisoformat(started_at)
            finished = datetime.fromisoformat(finished_at)
        except Exception:
            return 0
        delta = finished - started
        return max(0, int(delta.total_seconds() * 1000))

    @staticmethod
    def _canonical_node_kind(kind: str) -> str:
        lowered = str(kind).strip().lower()
        if lowered == "memory":
            return "memory-only"
        if lowered in {"provider", "provider-direct", "tool", "persona", "cluster"}:
            return lowered
        return "tool"

    @staticmethod
    def _is_governance_blocked_error(error: Exception) -> bool:
        if isinstance(error, GovernanceBlockedError):
            return True
        if isinstance(error, TypedRuntimeError):
            return error.error_code == "runtime.governance.blocked"
        if isinstance(error, RuntimeRegistryHub.EvaluatorPipelineBlockedError):
            return True
        return str(getattr(error, "error_code", "")).strip().lower() == "runtime.governance.blocked"

    @staticmethod
    def _infer_error_code(error: Exception) -> str:
        if isinstance(error, TypedRuntimeError):
            return str(error.error_code)
        if isinstance(error, RuntimeRegistryHub.EvaluatorPipelineBlockedError):
            return "runtime.governance.blocked"
        mapping = {
            ScenaOutputBindingError: "output_binding_failed",
            ScenaOutputTypeError: "output_binding_failed",
            ScenaVariableBindingError: "scena_variable_binding_failed",
            PipeArgumentResolutionError: "pipe_argument_resolution_failed",
            PipeExecutionError: "pipe_execution_failed",
            PipeTypeError: "pipe_type_failed",
            PipePolicyError: "pipe_policy_failed",
            ScenaNodeKindError: "scena_node_kind_failed",
            ScenaGraphNormalizationError: "scena_graph_normalization_failed",
            ScenaExecutionContractError: "scena_execution_contract_failed",
        }
        for exc_type, code in mapping.items():
            if isinstance(error, exc_type):
                return code
        return "runtime.scena.execution_failed"

    def _typed_error_for_failure(self, *, node: dict[str, Any], error: Exception) -> Exception:
        if isinstance(error, TypedRuntimeError):
            return error

        node_kind = str(node.get("kind", "")).strip().lower()
        details = {
            "node_id": str(node.get("id", "")).strip(),
            "node_kind": node_kind,
            "source_error_type": type(error).__name__,
        }

        if isinstance(error, RuntimeRegistryHub.EvaluatorPipelineBlockedError):
            return GovernanceBlockedError(str(error), details=details, underlying=error)
        if isinstance(error, (ScenaGraphNormalizationError, ScenaExecutionContractError, ScenaNodeKindError, ScenaPipeResolutionError)):
            return TypedScenaNormalizationError(str(error), details=details, underlying=error)
        if isinstance(error, (PipeArgumentResolutionError, PipeExecutionError, PipePolicyError, PipeTypeError)):
            return TypedPipeError(str(error), details=details, underlying=error)
        if node_kind == "memory":
            return TypedMemoryError(str(error), details=details, underlying=error)
        if node_kind == "tool":
            return TypedToolError(str(error), details=details, underlying=error)
        if node_kind in {"provider", "provider-direct"}:
            return TypedProviderError(str(error), details=details, underlying=error)
        return TypedScenaExecutionError(str(error), details=details, underlying=error)

    @staticmethod
    def _as_mapping(value: Any) -> dict[str, Any]:
        return value if isinstance(value, dict) else {}

    def _finalize_lifecycle(self, run_id: str, status: str) -> None:
        if not run_id:
            return
        if status == "success":
            self._transition_lifecycle(run_id, ScenaLifecycleState.GREEN_END)
            return
        self._transition_lifecycle(run_id, ScenaLifecycleState.FAILED)

    def _transition_lifecycle(self, run_id: str, target: ScenaLifecycleState) -> None:
        try:
            registry = self._hub.get_registry("scenas")
        except Exception:
            return
        list_method = getattr(registry, "list", None)
        if callable(list_method):
            try:
                if run_id not in set(str(item) for item in list_method()):
                    return
            except Exception:
                pass
        transition = getattr(registry, "_transition", None)
        if callable(transition):
            try:
                transition(run_id, target)
            except Exception:
                return

    @staticmethod
    def _record_diagnostic(
        state: dict[str, Any],
        code: str,
        message: str,
        *,
        node_id: str,
        typed_error: TypedRuntimeError | None = None,
    ) -> None:
        payload = {
            "code": code,
            "message": message,
            "node_id": node_id,
            "run_id": state["run_id"],
        }
        if typed_error is not None:
            payload["error_code"] = typed_error.error_code
            payload["error_type"] = typed_error.error_type
            if typed_error.details:
                payload["details"] = dict(typed_error.details)
        if node_id:
            payload["provenance_ref"] = {"node_id": node_id}
        state["diagnostics"].append(payload)

    @staticmethod
    def _resolve_target(node: dict[str, Any]) -> tuple[str, str]:
        target = node.get("target")
        if isinstance(target, dict):
            kind = str(target.get("kind") or "").strip().lower()
            ref = str(target.get("ref") or target.get("name") or "")
            if kind:
                return kind, ref

        kind = str(node.get("kind") or "").strip().lower()
        if kind in {"memory-read", "memory-search", "memory-delete", "memory-write"}:
            kind = "memory"
        if not kind:
            if "persona" in node:
                kind = "persona"
            elif "cluster" in node:
                kind = "cluster"
            elif "memory_operation" in node or node.get("operation") in {"read", "write", "store", "retrieve"}:
                kind = "memory"
            else:
                kind = "tool"
        ref = str(node.get(kind) or node.get("name") or "")
        return kind, ref

    def _resolve_input(self, node: dict[str, Any], state: dict[str, Any]) -> Any:
        values: list[Any] = []

        # 1) Explicit upstream references
        upstream_refs = list(node.get("upstream_refs", [])) + list(node.get("explicit_input_refs", []))
        for ref in upstream_refs:
            if ref in state["node_outputs"]:
                values.append(state["node_outputs"][ref])
            elif ref in state["variables"]:
                values.append(state["variables"][ref])
            else:
                raise ScenaVariableBindingError(f"node '{node['id']}' references unknown upstream '{ref}'")

        # 2) Scena variable namespace
        for ref in node.get("variable_refs", []):
            if ref not in state["variables"]:
                raise ScenaVariableBindingError(f"node '{node['id']}' references unknown variable '{ref}'")
            values.append(state["variables"][ref])

        # 3) Initial input context
        initial_input = state.get("initial_input")
        if isinstance(initial_input, dict):
            initial_keys = node.get("initial_keys", [])
            if initial_keys:
                for key in initial_keys:
                    if key in initial_input:
                        values.append(initial_input[key])

        if values:
            return values[0] if len(values) == 1 else values

        if node.get("prompt") is not None:
            return node.get("prompt")
        if node.get("input") is not None:
            return node.get("input")

        if isinstance(initial_input, dict) and initial_input:
            return dict(initial_input)

        return dict(state["variables"])

    @staticmethod
    def _topological_sort(nodes: list[str], adjacency: dict[str, list[str]]) -> list[str]:
        in_degree = {node: 0 for node in nodes}
        for source in nodes:
            for target in adjacency.get(source, []):
                in_degree[target] = in_degree.get(target, 0) + 1

        queue: deque[str] = deque(sorted(node for node in nodes if in_degree[node] == 0))
        order: list[str] = []

        while queue:
            node = queue.popleft()
            order.append(node)
            for target in sorted(adjacency.get(node, [])):
                in_degree[target] -= 1
                if in_degree[target] == 0:
                    inserted = False
                    for idx, queued in enumerate(queue):
                        if target < queued:
                            queue.insert(idx, target)
                            inserted = True
                            break
                    if not inserted:
                        queue.append(target)

        return order

    def _coerce_context(self, initial_context: Any) -> ExecutionContext:
        if isinstance(initial_context, ExecutionContext):
            if initial_context.registry_hub is None:
                initial_context.registry_hub = self._hub
            if initial_context.provider_context is None:
                initial_context.provider_context = ProviderContext(
                    provider_registry=getattr(self._hub, "providers", {}),
                    registry_hub=self._hub,
                )
            return initial_context

        metadata = dict(initial_context.get("metadata", {})) if isinstance(initial_context, dict) else {}
        context = ExecutionContext(
            request_id=str(initial_context.get("request_id") if isinstance(initial_context, dict) else "scena-request"),
            timestamp=datetime.now(timezone.utc),
            persona_id=(initial_context.get("persona_id") if isinstance(initial_context, dict) else None),
            cluster_id=(initial_context.get("cluster_id") if isinstance(initial_context, dict) else None),
            assembly_id=(initial_context.get("assembly_id") if isinstance(initial_context, dict) else None),
            metadata=metadata,
            provider_info={},
            registry=self._hub,
            registry_hub=self._hub,
            provider_context=ProviderContext(
                provider_registry=getattr(self._hub, "providers", {}),
                registry_hub=self._hub,
                # FC-003B G-2: hydrated declarations cross into the execution
                # pipeline through the accepted initial-context structures.
                provider_declarations=normalize_provider_declarations(
                    initial_context.get("provider_declarations")
                    if isinstance(initial_context, dict)
                    else None
                ),
            ),
            memory_context=MemoryContext(
                memory_backend=(initial_context.get("memory_backend") if isinstance(initial_context, dict) else "default"),
                active_backend_name=(initial_context.get("memory_backend") if isinstance(initial_context, dict) else "default"),
                memory_declarations=normalize_memory_declarations(
                    initial_context.get("memory_declarations")
                    if isinstance(initial_context, dict)
                    else None
                ),
            ),
        )
        return context


def execute_scena(
    scena_spec_or_run_id: str | dict[str, Any],
    *,
    hub: RuntimeRegistryHub,
    initial_context: Any | None = None,
) -> ScenaExecutionResult:
    """Stable public wrapper for CLI/LSP scena execution transport surfaces."""
    executor = ScenaExecutor(hub)
    payload = initial_context or {}
    if isinstance(scena_spec_or_run_id, str):
        return executor.execute_run_id(scena_spec_or_run_id, payload)
    if isinstance(scena_spec_or_run_id, dict):
        return executor.execute_spec(scena_spec_or_run_id, payload)
    raise ScenaExecutionContractError("scena_spec_or_run_id must be run_id string or scena spec mapping")


__all__ = [
    "NormalizedGraph",
    "PipeArgumentResolutionError",
    "PipeExecutionError",
    "PipePolicyError",
    "PipeTypeError",
    "ScenaExecutionContractError",
    "ScenaGraphCycleError",
    "ScenaNodeKindError",
    "ScenaOutputBindingError",
    "ScenaOutputTypeError",
    "ScenaExecutionResult",
    "ScenaExecutor",
    "execute_scena",
    "ScenaGraphNormalizationError",
    "ScenaNodeResult",
    "ScenaPipeResolutionError",
    "ScenaProvenanceNotFoundError",
    "ScenaRuntimeDiagnosticsError",
    "ScenaRuntimeProvenanceError",
    "ScenaRuntimeSnapshotError",
    "ScenaVariableBindingError",
]
