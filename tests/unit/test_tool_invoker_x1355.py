from __future__ import annotations

from datetime import datetime
from uuid import UUID
import tempfile
import unittest
from pathlib import Path

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class MultiWorkspaceAdapter:
    def __init__(self) -> None:
        self.intrinsic = IntrinsicWorkspaceAdapter()
        self.provider_backed = ProviderBackedWorkspaceAdapter()

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.discover_provider(provider_id, context=context)
        return self.provider_backed.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)
        return self.provider_backed.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class ThrowingWorkspaceAdapter(MultiWorkspaceAdapter):
    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if tool_id == "llm_generate":
            raise RuntimeError("forced execution failure")
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class ReplayMissingWorkspaceAdapter(MultiWorkspaceAdapter):
    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class ReplayMalformedWorkspaceAdapter(MultiWorkspaceAdapter):
    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
                "replay_metadata": {"tool_input": {"prompt": "x"}},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class MalformedProviderOutputWorkspaceAdapter(MultiWorkspaceAdapter):
    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if tool_id == "llm_generate":
            return {"unexpected": True}
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestToolInvokerX1355(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sample = self.root / "sample.txt"
        self.sample.write_text("hello", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _context(self, tools: tuple[str, ...], providers: tuple[str, ...]) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=tools, providers=providers),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _request(self, *, tool_id: str, provider_id: str, arguments: dict) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments=arguments,
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Test",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )

    def _invoker(self, workspace=None, *, enforce_replay: bool = False) -> DefaultToolInvoker:
        ws = workspace or MultiWorkspaceAdapter()
        return DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ws),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=enforce_replay,
        )

    def test_envelope_validation_valid_accepted(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke_envelope(
            {
                "tool_name": "llm_generate",
                "provider_id": "provider.default",
                "tool_input": {"prompt": "hello"},
                "stage_id": "stage-1",
            },
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertTrue(result.success)

    def test_intrinsic_dispatch_file_read_and_metadata_injection(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("file_read",), providers=("intrinsic.local",))
        result = invoker.invoke(
            self._request(tool_id="file_read", provider_id="intrinsic.local", arguments={"path": str(self.sample)}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertTrue(result.success)
        self.assertEqual(result.output["output_payload"]["content"], "hello")
        metadata = result.output["output_metadata"]
        self.assertEqual(metadata["tool_name"], "file_read")
        UUID(metadata["invocation_id"])
        datetime.fromisoformat(str(metadata["invocation_timestamp"]).replace("Z", "+00:00"))

    def test_provider_backed_dispatch_llm_generate_with_provider_metadata(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertTrue(result.success)
        replay = result.output["replay_metadata"]
        self.assertEqual(replay["provider_name"], "Provider Default")
        self.assertEqual(replay["provider_version"], "1.0.0")
        self.assertIn("tool_input", replay)
        self.assertIn("tool_output", replay)
        self.assertIn("tool_error", replay)

    def test_metadata_invocation_id_deterministic_and_timestamp_iso8601(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        request = self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "stable"})
        one = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
        two = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
        self.assertTrue(one.success)
        self.assertTrue(two.success)
        self.assertEqual(one.output["output_metadata"]["invocation_id"], two.output["output_metadata"]["invocation_id"])
        datetime.fromisoformat(str(one.output["output_metadata"]["invocation_timestamp"]).replace("Z", "+00:00"))

    def test_dark_missing_tool_name_schema_error(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke_envelope(
            {
                "provider_id": "provider.default",
                "tool_input": {"prompt": "x"},
            },
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.schema_error")
        self.assertEqual(result.error["error_type"], "schema_error")

    def test_dark_undeclared_parameter_schema_error(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(
                tool_id="llm_generate",
                provider_id="provider.default",
                arguments={"prompt": "x", "undeclared": 1},
            ),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.invalid_arguments")
        self.assertEqual(result.error["error_type"], "schema_error")

    def test_dark_invalid_parameter_type_schema_error(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(
                tool_id="llm_generate",
                provider_id="provider.default",
                arguments={"prompt": "x", "max_tokens": "100"},
            ),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.invalid_arguments")
        self.assertEqual(result.error["error_type"], "schema_error")

    def test_dark_provider_not_found_and_capability_mismatch(self) -> None:
        invoker = self._invoker()
        unknown_context = self._context(tools=("llm_generate",), providers=("provider.unknown",))
        missing = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.unknown", arguments={"prompt": "x"}),
            context=unknown_context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(missing.success)
        self.assertEqual(missing.error["code"], "runtime.binding.provider_not_found")
        self.assertEqual(missing.error["error_type"], "binding_error")

        mismatch_context = self._context(tools=("llm_generate",), providers=("provider.embedding-only",))
        mismatch = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.embedding-only", arguments={"prompt": "x"}),
            context=mismatch_context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(mismatch.success)
        self.assertEqual(mismatch.error["code"], "runtime.binding.capability_mismatch")
        self.assertEqual(mismatch.error["error_type"], "binding_error")

    def test_dark_unknown_tool_governed_error(self) -> None:
        invoker = self._invoker()
        context = self._context(tools=("file_read",), providers=("intrinsic.local",))
        result = invoker.invoke(
            self._request(tool_id="unknown_tool", provider_id="intrinsic.local", arguments={}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.schema_error")

    def test_dark_execution_exception_governed_error(self) -> None:
        invoker = self._invoker(workspace=ThrowingWorkspaceAdapter())
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.invocation_failed")
        self.assertEqual(result.error["error_type"], "execution_error")

    def test_dark_replay_missing_metadata_fails_when_enforced(self) -> None:
        invoker = self._invoker(workspace=ReplayMissingWorkspaceAdapter(), enforce_replay=True)
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.replay_metadata_missing")

    def test_dark_replay_malformed_envelope_schema_error(self) -> None:
        invoker = self._invoker(workspace=ReplayMalformedWorkspaceAdapter(), enforce_replay=True)
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.schema_error")
        self.assertEqual(result.error["error_type"], "schema_error")

    def test_dark_provider_returns_malformed_output_provider_error(self) -> None:
        invoker = self._invoker(workspace=MalformedProviderOutputWorkspaceAdapter())
        context = self._context(tools=("llm_generate",), providers=("provider.default",))
        result = invoker.invoke(
            self._request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.malformed_provider_output")
        self.assertEqual(result.error["error_type"], "provider_error")


if __name__ == "__main__":
    unittest.main()
