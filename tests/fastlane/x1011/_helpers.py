from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from chorais.cli.exec_scena import build_integration_hub
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.scena.registry import ScenaConfig


@dataclass
class _Entry:
    metadata_extensions: dict[str, Any]


class EnvelopeHubProxy:
    def __init__(self, inner: Any, *, blocked: bool = False) -> None:
        self._inner = inner
        self._blocked = blocked
        self.envelope_calls: list[dict[str, Any]] = []

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[Any, Any]:
        self.envelope_calls.append(dict(kwargs))
        if self._blocked:
            raise RuntimeError("governance blocked")
        # WU-6 (R9/T5): the executor's contract envelope builder consumes the
        # hub's declared return contract (EvaluatorResult, EvaluatorPipelineTrace)
        # — delegate to the real hub evaluator instead of fabricating payloads.
        return self._inner.evaluate_scena_execution_envelope(**kwargs)


class CountingProviderEngine:
    def __init__(self) -> None:
        self.calls = 0

    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        self.calls += 1
        provider = str(node_descriptor.get("provider") or "provider.integration")
        model = str(node_descriptor.get("model") or "model.integration")
        return type(
            "ProviderResult",
            (),
            {
                "output_text": str(prompt_payload),
                "provider_name": provider,
                "model_name": model,
                "retry_attempts": 0,
                "fallbacks_used": [],
                "fallback_chain": [],
                "retry_metadata": {},
                "provider_provenance": {"provider_name": provider, "model_name": model},
                "diagnostics": [],
            },
        )()


class SimpleMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor
        payload = [{"text": f"memo:{query_payload}"}]
        return type(
            "MemoryRead",
            (),
            {
                "backend_name": "default",
                "payload": payload,
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "read",
                    "read_count": 1,
                    "write_count": 0,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type(
            "MemoryWrite",
            (),
            {
                "backend_name": "default",
                "payload": {"ok": True},
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()


def build_registered_hub(run_id: str, *, blocked: bool = False) -> EnvelopeHubProxy:
    # WU-6 (R9/T5): registered scena subjects execute through the contract
    # execution envelope builder, whose governance evaluator requires an
    # operational governance contract. The G3-R1 accommodation is hub-level
    # governance defaults — configured here for the fastlane transport hub.
    hub = build_integration_hub(default_governance_schema_version="chorais-governance:1.0.0")
    hub.get_registry("scenas").register(
        run_id,
        ScenaConfig(run_id=run_id, assembly_id="asm.fastlane", parameters_hash="sha256:fastlane", version="1.0.0"),
        metadata_extensions={
            "governance_contract": {},
            "security_contract": {"trust_level": "trusted", "workspace_id": "ws-fastlane"},
            "provenance_contract": {
                "source_type": "workspace",
                "source_id": "workspace:ws-fastlane",
                "workspace_id": "ws-fastlane",
            },
            "federation_contract": {"federation_boundary": "local"},
            "precedence_contract": {"source_type_priority": {"workspace": 0}},
            "scena_lifecycle_contract": {"state": "ACTIVE", "storage_tier": "HOT"},
        },
    )
    return EnvelopeHubProxy(hub, blocked=blocked)


def build_executor(hub: Any, provider: CountingProviderEngine | None = None) -> tuple[ScenaExecutor, CountingProviderEngine]:
    provider_engine = provider or CountingProviderEngine()
    return ScenaExecutor(hub, provider_engine=provider_engine, memory_engine=SimpleMemoryEngine()), provider_engine


def normalized_payload(payload: dict[str, Any]) -> dict[str, Any]:
    def _walk(value: Any) -> Any:
        if isinstance(value, dict):
            return {
                k: _walk(v)
                for k, v in value.items()
                if k not in {"timestamp", "started_at", "finished_at", "latency_ms"}
                and "snapshot" not in k
                and not k.endswith("_at")
                and not k.endswith("_ms")
            }
        if isinstance(value, list):
            return [_walk(item) for item in value]
        return value

    stable = _walk(payload)
    return json.loads(json.dumps(stable, sort_keys=True))
