"""Deterministic subsystem mocks for X.4.9 full-pipeline tests."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Callable, Mapping

from tests.fixtures.canonical_mocks import (
    CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS_OUTPUT,
    CUSTOM_PREPROCESS_OUTPUT,
    FAILURE_REASONS,
)
from tests.fixtures.canonical_errors import clone_error


def _metadata_volume_enabled(signal_or_text: Any, context: Any | None = None) -> bool:
    metadata = getattr(signal_or_text, "metadata", None)
    if isinstance(metadata, Mapping) and metadata.get("metadata_volume") is True:
        return True

    if context is not None:
        context_metadata = getattr(context, "metadata", None)
        if isinstance(context_metadata, Mapping):
            if context_metadata.get("metadata_volume") is True:
                return True
            orchestrator_meta = context_metadata.get("orchestrator", {})
            if isinstance(orchestrator_meta, Mapping) and orchestrator_meta.get("metadata_volume") is True:
                return True
    return False


def build_large_metadata_blob(namespace: str, *, call_index: int) -> dict[str, Any]:
    """Return a deterministic high-volume metadata structure for stress tests."""
    extra = {
        f"field_{index:03d}": f"{namespace}_value_{call_index:03d}_{index:03d}"
        for index in range(1, 241)
    }
    matrix = [
        {
            "bucket": bucket,
            "values": [f"{namespace}:{call_index}:{bucket}:{slot}" for slot in range(5)],
        }
        for bucket in range(6)
    ]
    return {
        "call_index": call_index,
        "timestamp": "2026-01-01T00:00:00+00:00",
        "details": {
            "tokens_used": 42 + call_index,
            "latency_ms": 5 + call_index,
            "debug": {
                "trace": [f"{namespace}_step_{step:02d}" for step in range(1, 13)],
                "hash": f"hash_{namespace}_{call_index:03d}",
                "counters": {f"counter_{idx:02d}": call_index + idx for idx in range(10)},
            },
        },
        "arrays": {
            "samples": [f"{namespace}_sample_{idx:03d}" for idx in range(20)],
            "matrix": matrix,
        },
        "extra": extra,
    }


@dataclass
class FailureConfig:
    """Controls deterministic failure injection per subsystem."""

    failures: dict[str, str] = field(default_factory=dict)

    def should_fail(self, key: str) -> bool:
        return key in self.failures

    def message_for(self, key: str) -> str:
        return self.failures.get(key, FAILURE_REASONS.get(key, f"{key} failed"))


@dataclass
class ViolationConfig:
    """Controls deterministic violation injection (non-exception failures) per subsystem."""

    violations: dict[str, bool] = field(default_factory=dict)

    def should_violate(self, key: str) -> bool:
        return self.violations.get(key, False)


class _BaseMock:
    def __init__(
        self,
        calls: list[str],
        failures: FailureConfig,
        namespace: str,
        violations: ViolationConfig | None = None,
    ) -> None:
        self.calls = calls
        self.failures = failures
        self.violations = violations or ViolationConfig()
        self.namespace = namespace

    def _record(self, context: Any, call_name: str, **metadata: Any) -> dict[str, Any]:
        self.calls.append(call_name)
        namespace = context.metadata.setdefault(self.namespace, {})
        namespace["call_count"] = namespace.get("call_count", 0) + 1
        if _metadata_volume_enabled(context, context) and "volume" not in metadata:
            metadata["volume"] = build_large_metadata_blob(
                self.namespace,
                call_index=namespace["call_count"],
            )
        namespace.update(metadata)
        return namespace

    def _volume_metadata(self, signal_or_text: Any, context: Any) -> dict[str, Any]:
        if not _metadata_volume_enabled(signal_or_text, context):
            return {}
        call_index = context.metadata.setdefault(self.namespace, {}).get("call_count", 0) + 1
        return {"volume": build_large_metadata_blob(self.namespace, call_index=call_index)}

    def _maybe_fail(self, key: str) -> None:
        if self.failures.should_fail(key):
            raise clone_error("custom" if key.startswith("custom:") else key)


class DeterministicIngressMock(_BaseMock):
    def route(self, context: Any, text: str) -> Any:
        self._maybe_fail("ingress")
        self._record(
            context,
            "ingress",
            ingress_version="1.0",
            received=True,
            routed_text=f"{text}|ingress",
            owner="ingress",
            **self._volume_metadata(SimpleNamespace(metadata=getattr(context, "metadata", {})), context),
        )
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class DeterministicSafetyMock(_BaseMock):
    def evaluate(self, context: Any, text: str) -> Any:
        self._maybe_fail("safety")

        volume = self._volume_metadata(SimpleNamespace(metadata=getattr(context, "metadata", {})), context)

        # Check if a safety violation should occur
        if self.violations.should_violate("safety"):
            self._record(
                context,
                "safety",
                safety_checks=["check1", "check2"],
                risk_score=100,
                reason="forbidden_content",
                evaluated_text=text,
                owner="safety",
                is_safe=False,
                **volume,
            )
            return SimpleNamespace(is_safe=False, violations=("forbidden_content",), reason="safety_violation")

        self._record(
            context,
            "safety",
            safety_checks=["check1", "check2"],
            risk_score=0,
            evaluated_text=text,
            owner="safety",
            **volume,
        )
        return SimpleNamespace(is_safe=True, violations=tuple(), reason="ok")


class DeterministicGovernorMock(_BaseMock):
    def check_and_gate(self, context: Any, usage: Any) -> Any:
        self._maybe_fail("governor")
        provider_name = getattr(usage, "provider_name", "mock-provider")
        total_tokens = getattr(usage, "total_tokens", None)
        volume = self._volume_metadata(SimpleNamespace(metadata=getattr(context, "metadata", {})), context)
        if self.violations.should_violate("governor"):
            self._record(
                context,
                "governor",
                token_usage=42,
                quota_remaining=0,
                provider_name=provider_name,
                owner="governor",
                is_allowed=False,
                reason="token_limit_exceeded",
                total_tokens=total_tokens,
                policy="strict",
                **volume,
            )
            return SimpleNamespace(is_allowed=False, reason="token_limit_exceeded")
        self._record(
            context,
            "governor",
            token_usage=42,
            quota_remaining=1000,
            provider_name=provider_name,
            owner="governor",
            is_allowed=True,
            reason="ok",
            total_tokens=total_tokens,
            policy="strict",
            **volume,
        )
        return SimpleNamespace(is_allowed=True, reason="ok")


class DeterministicProviderMock(_BaseMock):
    def invoke(self, context: Any, text: str) -> Any:
        volume = self._volume_metadata(SimpleNamespace(metadata=getattr(context, "metadata", {})), context)
        if self.failures.should_fail("provider"):
            self._record(
                context,
                "provider",
                model="mock-model",
                latency_ms=5,
                input_text=text,
                owner="provider",
                reason=self.failures.message_for("provider"),
                failed=True,
                **volume,
            )
            raise clone_error("provider")
        output = f"provider:{text}"
        self._record(
            context,
            "provider",
            model="mock-model",
            latency_ms=5,
            input_text=text,
            final_output=output,
            owner="provider",
            **volume,
        )
        return SimpleNamespace(provider_name="mock-provider", output_text=output)


class DeterministicMemoryMock(_BaseMock):
    def execute(self, context: Any, payload: Any) -> Any:
        volume = self._volume_metadata(SimpleNamespace(metadata=getattr(context, "metadata", {})), context)
        next_write_count = context.metadata.get("memory", {}).get("call_count", 0) + 1
        if self.failures.should_fail("memory"):
            query = payload.get("query", "") if isinstance(payload, dict) else str(payload)
            reason = self.failures.message_for("memory")
            self._record(
                context,
                "memory",
                memory_write_count=next_write_count,
                query=query,
                owner="memory",
                reason=reason,
                failed=True,
                source="memory_error",
                **volume,
            )
            provider_meta = context.metadata.setdefault("provider", {})
            if isinstance(provider_meta, dict):
                provider_meta["final_output"] = "memory_error_fallback"
            raise clone_error("memory")
        query = payload.get("query", "") if isinstance(payload, dict) else str(payload)
        output = f"memory:{query}"
        metadata: dict[str, Any] = {
            "memory_write_count": next_write_count,
            "query": query,
            "output": output,
            "owner": "memory",
        }
        if isinstance(payload, dict):
            if isinstance(payload.get("source"), str):
                metadata["source"] = payload["source"]
            if isinstance(payload.get("reason"), str):
                metadata["reason"] = payload["reason"]
        metadata.update(volume)
        self._record(context, "memory", **metadata)
        return SimpleNamespace(text=output)


def build_custom_stage_handlers(
    calls: list[str],
    failures: FailureConfig | None = None,
) -> dict[str, Callable[[Any, Any, Any], Any]]:
    """Return deterministic custom-stage handlers with optional failure hooks."""

    failures = failures or FailureConfig()

    def _record_custom_namespace(
        context: Any,
        namespace: str,
        *,
        stage_type: str,
        input_text: str,
        output: str,
        extra: dict[str, Any] | None = None,
    ) -> None:
        target = context.metadata.setdefault(namespace, {})
        target["call_count"] = target.get("call_count", 0) + 1
        target["custom_stage"] = namespace.split(":", 1)[-1]
        target["stage_type"] = stage_type
        target["input_text"] = input_text
        target["output"] = output
        target["timestamp"] = getattr(getattr(context, "timestamp", None), "isoformat", lambda: "")()
        if extra:
            target.update(extra)

    def analytics_handler(context: Any, stage: Any, signal: Any) -> dict[str, Any]:
        key = f"custom:{getattr(stage, 'stage_type', 'custom:analytics')}"
        if failures.should_fail(key):
            raise RuntimeError(failures.message_for(key))
        calls.append("custom:analytics")
        custom_meta = context.metadata.setdefault("custom_stages", {})
        output = str(CUSTOM_ANALYTICS_OUTPUT["output"])
        custom_meta[stage.name] = {
            "stage_type": stage.stage_type,
            "input_text": signal.text,
            "output": output,
        }
        _record_custom_namespace(
            context,
            "custom:analytics",
            stage_type=stage.stage_type,
            input_text=signal.text,
            output=output,
        )
        context.metadata["analytics_result"] = output
        return {
            "is_success": True,
            "stage": stage.name,
            "stage_type": stage.stage_type,
            "analytics": output,
        }

    def preprocess_handler(context: Any, stage: Any, signal: Any) -> dict[str, Any]:
        key = f"custom:{getattr(stage, 'stage_type', 'custom:preprocess')}"
        if failures.should_fail(key):
            raise RuntimeError(failures.message_for(key))
        calls.append("custom:preprocess")
        output = str(CUSTOM_PREPROCESS_OUTPUT["output"])
        custom_meta = context.metadata.setdefault("custom_stages", {})
        custom_meta[stage.name] = {
            "stage_type": stage.stage_type,
            "input_text": signal.text,
            "output": output,
        }
        _record_custom_namespace(
            context,
            "custom:preprocess",
            stage_type=stage.stage_type,
            input_text=signal.text,
            output=output,
        )
        context.metadata["preprocess_output"] = output
        return {
            "is_success": True,
            "stage": stage.name,
            "stage_type": stage.stage_type,
            "preprocess": output,
        }

    def postprocess_handler(context: Any, stage: Any, signal: Any) -> dict[str, Any]:
        key = f"custom:{getattr(stage, 'stage_type', 'custom:postprocess')}"
        if failures.should_fail(key):
            raise RuntimeError(failures.message_for(key))
        calls.append("custom:postprocess")
        output = str(CUSTOM_POSTPROCESS_OUTPUT["output"])
        custom_meta = context.metadata.setdefault("custom_stages", {})
        custom_meta[stage.name] = {
            "stage_type": stage.stage_type,
            "input_text": signal.text,
            "output": output,
        }
        _record_custom_namespace(
            context,
            "custom:postprocess",
            stage_type=stage.stage_type,
            input_text=signal.text,
            output=output,
        )
        context.metadata["postprocess_output"] = output
        provider_meta = context.metadata.setdefault("provider", {})
        if isinstance(provider_meta, dict):
            provider_meta["final_output"] = output
        return {
            "is_success": True,
            "stage": stage.name,
            "stage_type": stage.stage_type,
            "postprocess": output,
        }

    def transition_hint_handler(context: Any, stage: Any, signal: Any) -> dict[str, Any]:
        key = f"custom:{getattr(stage, 'stage_type', 'custom:transition_hint')}"
        if failures.should_fail(key):
            raise RuntimeError(failures.message_for(key))
        calls.append("custom:transition_hint")
        custom_meta = context.metadata.setdefault("custom_stages", {})
        hint = {
            "persona": "Persona@B",
            "cluster": "Cluster@B",
            "source": "custom_stage",
        }
        custom_meta[stage.name] = {
            "stage_type": stage.stage_type,
            "input_text": signal.text,
            "transition_hint": hint,
            "output": "transition_hint_ok",
        }
        context.metadata["transition_hints"] = hint
        return {
            "is_success": True,
            "stage": stage.name,
            "stage_type": stage.stage_type,
            "transition_hint": hint,
        }

    return {
        "custom:preprocess": preprocess_handler,
        "custom:analytics": analytics_handler,
        "custom:postprocess": postprocess_handler,
        "custom:transition_hint": transition_hint_handler,
    }


def build_subsystem_mocks(
    *,
    calls: list[str] | None = None,
    failures: FailureConfig | None = None,
    violations: ViolationConfig | None = None,
) -> dict[str, Any]:
    """Build deterministic subsystem mocks for orchestrator integration runs."""

    calls = calls if calls is not None else []
    failures = failures or FailureConfig()
    violations = violations or ViolationConfig()
    return {
        "calls": calls,
        "ingress": DeterministicIngressMock(calls, failures, "ingress", violations),
        "safety": DeterministicSafetyMock(calls, failures, "safety", violations),
        "governor": DeterministicGovernorMock(calls, failures, "governor", violations),
        "provider": DeterministicProviderMock(calls, failures, "provider", violations),
        "memory": DeterministicMemoryMock(calls, failures, "memory", violations),
        "custom_stage_handlers": build_custom_stage_handlers(calls, failures),
    }
