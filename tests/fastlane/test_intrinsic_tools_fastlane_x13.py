from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from chorais.runtime import (
    CapabilityProfile,
    DefaultProviderAdapter,
    DefaultToolGovernanceEnforcer,
    DefaultToolInvoker,
    IntrinsicWorkspaceAdapter,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
)


class TestIntrinsicToolsFastlaneX13(unittest.TestCase):
    def setUp(self) -> None:
        self.workspace = IntrinsicWorkspaceAdapter()
        self.invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=self.workspace),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )

    def _context(self, tools: tuple[str, ...]) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Fastlane",
            correlation_id="corr-fastlane-intrinsic",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=tools, providers=("intrinsic.local",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fastlane",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fastlane",
        )

    def _invoke(self, *, tool_id: str, arguments: dict, tools: tuple[str, ...]) -> tuple[object, RuntimeState]:
        state = RuntimeState(current_stage_id="stage-1")
        request = ToolInvocationRequest(
            tool_id=tool_id,
            provider_id="intrinsic.local",
            arguments=arguments,
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Fastlane",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )
        result = self.invoker.invoke(request, context=self._context(tools), state=state)
        return result, state

    def test_file_read_and_json_validate_and_csv_parse(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sample = root / "a.txt"
            sample.write_text("hello", encoding="utf-8")

            read_result, _ = self._invoke(
                tool_id="file_read",
                arguments={"path": str(sample)},
                tools=("file_read",),
            )
            self.assertTrue(read_result.success)
            self.assertEqual(read_result.output["output_payload"]["content"], "hello")

            json_result, _ = self._invoke(
                tool_id="json_validate",
                arguments={"json_text": '{"ok": true}'},
                tools=("json_validate",),
            )
            self.assertTrue(json_result.success)
            self.assertEqual(json_result.output["output_payload"]["valid"], True)

            csv_result, _ = self._invoke(
                tool_id="csv_parse",
                arguments={"csv_text": "a,b\n1,2"},
                tools=("csv_parse",),
            )
            self.assertTrue(csv_result.success)
            self.assertEqual(csv_result.output["output_payload"]["rows"][0]["a"], "1")

    def test_file_search_ordering_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "b.txt").write_text("b", encoding="utf-8")
            (root / "a.txt").write_text("a", encoding="utf-8")

            one, _ = self._invoke(
                tool_id="file_search",
                arguments={"root_path": str(root), "pattern": "*.txt", "recursive": True, "pattern_kind": "glob"},
                tools=("file_search",),
            )
            two, _ = self._invoke(
                tool_id="file_search",
                arguments={"root_path": str(root), "pattern": "*.txt", "recursive": True, "pattern_kind": "glob"},
                tools=("file_search",),
            )
            self.assertTrue(one.success)
            self.assertEqual(one.output["output_payload"]["matches"], two.output["output_payload"]["matches"])
            self.assertEqual(one.output["output_payload"]["matches"], ("a.txt", "b.txt"))

    def test_text_split_and_intrinsic_embed_rejected_with_deterministic_error_envelope(self) -> None:
        result_a, state_a = self._invoke(tool_id="text_split", arguments={"text": "abc"}, tools=("text_split",))
        result_b, state_b = self._invoke(tool_id="embed", arguments={"texts": ["a"]}, tools=("embed",))
        self.assertFalse(result_a.success)
        self.assertFalse(result_b.success)
        self.assertEqual(result_a.error["code"], "runtime.tool.unsupported_capability")
        self.assertEqual(result_a.error["error_type"], "provider_error")
        self.assertEqual(result_b.error["code"], "runtime.tool.unsupported_capability")
        self.assertEqual(result_b.error["error_type"], "provider_error")
        self.assertTrue(len(result_a.events) >= 2)
        self.assertTrue(state_a.logical_time > 0)
        self.assertTrue(state_b.logical_time > 0)


if __name__ == "__main__":
    unittest.main()
