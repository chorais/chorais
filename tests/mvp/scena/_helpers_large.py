from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chorais.runtime.errors import TypedMemoryError, TypedPipeError, TypedProviderError, TypedToolError
from chorais.scena.registry import ScenaConfig


@dataclass
class _Entry:
    metadata_extensions: dict[str, Any]


class DeterministicStressHub:
    def __init__(self, run_id: str, *, blocked: bool = False) -> None:
        self._run_id = run_id
        self._blocked = blocked
        self._counter = 0
        self._snapshots: dict[str, dict[str, Any]] = {}
        self.providers = {"provider.alpha": object(), "provider.beta": object()}
        self._entry = _Entry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1233"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

    def _snapshot(self, kind: str) -> dict[str, Any]:
        self._counter += 1
        snap = {
            "snapshot_id": f"snapshot:{kind}:{self._counter:08d}",
            "snapshot_kind": kind,
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority", "kind": kind, "seq": self._counter},
        }
        self._snapshots[snap["snapshot_id"]] = dict(snap)
        return dict(snap)

    def get_runtime_snapshot(self) -> dict[str, Any]:
        return self._snapshot("runtime")

    def get_provider_snapshot(self) -> dict[str, Any]:
        return self._snapshot("provider")

    def get_memory_snapshot(self) -> dict[str, Any]:
        return self._snapshot("memory")

    def get_persona_snapshot(self) -> dict[str, Any]:
        return self._snapshot("persona")

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return self._snapshot("cluster")

    def get_scena_snapshot(self, run_id: str) -> dict[str, Any]:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._snapshot("scena")

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        return dict(self._snapshots[snapshot_id])

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x1233", parameters_hash="sha256:x1233")

    def get_registry(self, category: str) -> Any:
        if category != "scenas":
            raise KeyError(category)
        return self

    def get_entry(self, run_id: str) -> _Entry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        if self._blocked:
            raise RuntimeError("envelope blocked")
        return ({"allowed": True}, {"trace": []})


class DeterministicProviderEngine:
    def __init__(self, *, failure_nodes: set[str] | None = None, retry_exhausted_nodes: set[str] | None = None) -> None:
        self.failure_nodes = set(failure_nodes or set())
        self.retry_exhausted_nodes = set(retry_exhausted_nodes or set())

    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        node_id = str(node_descriptor.get("id", ""))
        if node_id in self.retry_exhausted_nodes:
            raise TypedProviderError(
                f"provider retry exhausted at {node_id}",
                details={"node_id": node_id, "retry_exhausted": True, "max_attempts": 3},
            )
        if node_id in self.failure_nodes:
            raise TypedProviderError(f"provider failure at {node_id}", details={"node_id": node_id})
        payload = str(prompt_payload)
        return type(
            "ProviderResult",
            (),
            {
                "output_text": payload,
                "provider_name": str(node_descriptor.get("provider") or "provider.alpha"),
                "model_name": str(node_descriptor.get("model") or "model.alpha"),
                "retry_attempts": 0,
                "fallbacks_used": [],
                "fallback_chain": [],
                "retry_metadata": {},
                "provider_provenance": {
                    "provider_name": str(node_descriptor.get("provider") or "provider.alpha"),
                    "model_name": str(node_descriptor.get("model") or "model.alpha"),
                    "retry_attempts": 0,
                    "fallbacks_used": [],
                },
                "diagnostics": [],
            },
        )()


class DeterministicMemoryEngine:
    def __init__(self, *, write_failure_nodes: set[str] | None = None, read_failure_nodes: set[str] | None = None) -> None:
        self.write_failure_nodes = set(write_failure_nodes or set())
        self.read_failure_nodes = set(read_failure_nodes or set())

    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context
        node_id = str(node_descriptor.get("id", ""))
        if node_id in self.read_failure_nodes:
            raise TypedMemoryError(f"memory read failure at {node_id}", details={"node_id": node_id, "operation": "read"})
        payload = [{"text": f"memo:{query_payload}"}]
        return type(
            "MemoryRead",
            (),
            {
                "backend_name": str(node_descriptor.get("memory_backend") or "default"),
                "payload": payload,
                "memory_provenance": {
                    "memory_backend_id": str(node_descriptor.get("memory_backend") or "default"),
                    "operation": "read",
                    "read_count": len(payload),
                    "write_count": 0,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context
        node_id = str(node_descriptor.get("id", ""))
        if node_id in self.write_failure_nodes:
            raise TypedMemoryError(f"memory write failure at {node_id}", details={"node_id": node_id, "operation": "write"})
        return type(
            "MemoryWrite",
            (),
            {
                "backend_name": str(node_descriptor.get("memory_backend") or "default"),
                "payload": {"stored": str(value_payload)},
                "memory_provenance": {
                    "memory_backend_id": str(node_descriptor.get("memory_backend") or "default"),
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()


class DeterministicPipeValue:
    def __init__(self, value: str, *, fail_as_pipe: bool = False) -> None:
        self.value = value
        self.fail_as_pipe = fail_as_pipe

    def __str__(self) -> str:
        if self.fail_as_pipe:
            raise TypedPipeError("pipe rendering failure", details={"mode": "__str__"})
        return self.value


class DeterministicToolValue:
    def __init__(self, value: str, *, fail_as_tool: bool = False) -> None:
        self.value = value
        self.fail_as_tool = fail_as_tool

    def __str__(self) -> str:
        if self.fail_as_tool:
            raise TypedToolError("tool rendering failure", details={"mode": "__str__"})
        return self.value


class StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


def build_large_success_spec(*, run_id: str, node_count: int = 60) -> dict[str, Any]:
    if node_count < 50 or node_count > 100:
        raise ValueError("node_count must be between 50 and 100")
    steps: list[dict[str, Any]] = []
    for idx in range(node_count):
        node_id = f"n{idx:03d}"
        depends_on = [] if idx == 0 else [f"n{idx - 1:03d}"]
        if idx % 4 == 0:
            steps.append(
                {
                    "id": node_id,
                    "kind": "provider",
                    "depends_on": depends_on,
                    "provider": "provider.alpha",
                    "model": "model.alpha",
                    "prompt": f"provider:{idx}",
                    "output_name": f"out_{idx}",
                }
            )
        elif idx % 4 == 1:
            steps.append(
                {
                    "id": node_id,
                    "kind": "memory",
                    "depends_on": depends_on,
                    "operation": "write",
                    "memory_backend": "default",
                    "output_name": f"out_{idx}",
                }
            )
        elif idx % 4 == 2:
            steps.append(
                {
                    "id": node_id,
                    "kind": "provider",
                    "depends_on": depends_on,
                    "provider": "provider.beta",
                    "model": "model.beta",
                    "prompt": DeterministicPipeValue(f"pipe-like:{idx}"),
                    "output_name": f"out_{idx}",
                }
            )
        else:
            steps.append(
                {
                    "id": node_id,
                    "kind": "tool",
                    "depends_on": depends_on,
                    "prompt": DeterministicToolValue(f"tool-like:{idx}"),
                    "output_name": f"out_{idx}",
                }
            )
    return {"run_id": run_id, "steps": steps}


def build_failure_cascade_spec(*, run_id: str) -> dict[str, Any]:
    return {
        "run_id": run_id,
        "steps": [
            {"id": "n1", "kind": "provider", "provider": "provider.alpha", "model": "model.alpha", "prompt": "seed", "output_name": "o1"},
            {"id": "n2", "kind": "provider", "depends_on": ["n1"], "provider": "provider.alpha", "model": "model.alpha", "prompt": "ok", "output_name": "o2"},
            {"id": "n3", "kind": "provider", "depends_on": ["n2"], "provider": "provider.alpha", "model": "model.alpha", "prompt": "retry", "output_name": "o3"},
            {"id": "n4", "kind": "memory", "depends_on": ["n3"], "operation": "write", "memory_backend": "default", "output_name": "o4"},
            {"id": "n5", "kind": "provider", "depends_on": ["n4"], "provider": "provider.alpha", "model": "model.alpha", "prompt": "never", "output_name": "o5"},
            {"id": "n6", "kind": "provider", "depends_on": ["n2"], "provider": "provider.beta", "model": "model.beta", "prompt": DeterministicPipeValue("pipe-fail", fail_as_pipe=True), "output_name": "o6"},
            {"id": "n7", "kind": "tool", "depends_on": ["n2"], "prompt": DeterministicToolValue("tool-fail", fail_as_tool=True), "output_name": "o7"},
            {"id": "n8", "kind": "provider", "depends_on": ["n1"], "provider": "provider.alpha", "model": "model.alpha", "prompt": "tail", "output_name": "o8"},
        ],
    }
