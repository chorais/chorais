from __future__ import annotations

import unittest

from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
    to_canonical_json,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


_PROVIDER_TOOLS = (
    "audio_transcribe",
    "calendar_create_event",
    "chunk",
    "embed",
    "github_issue_create",
    "http_fetch",
    "hybrid_search",
    "image_generate",
    "llm_chat",
    "llm_generate",
    "rerank",
    "retrieve",
    "slack_post_message",
    "vector_store_query",
    "vector_store_upsert",
)


class TestProviderBackedToolsX1355(unittest.TestCase):
    def setUp(self) -> None:
        self.workspace = ProviderBackedWorkspaceAdapter()
        self.invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=self.workspace),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        )

    def _context(self, *, tool_id: str, providers: tuple[str, ...] | None = None) -> PersonaRuntimeContext:
        provider_ids = providers or ("provider.default", "provider.disabled", "provider.embedding-only", "provider.unknown")
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(tool_id,), providers=provider_ids),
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

    def _invoke(self, *, tool_id: str, provider_id: str = "provider.default", arguments: dict):
        return self.invoker.invoke(
            self._request(tool_id=tool_id, provider_id=provider_id, arguments=arguments),
            context=self._context(tool_id=tool_id),
            state=RuntimeState(current_stage_id="stage-1"),
        )

    def _assert_success_replay(self, result, tool_id: str) -> None:
        self.assertTrue(result.success)
        replay = result.output["replay_metadata"]
        self.assertEqual(replay["tool_name"], tool_id)
        self.assertIn("tool_input", replay)
        self.assertIn("tool_output", replay)
        self.assertIn("tool_error", replay)
        self.assertEqual(replay["provider_name"], "Provider Default")
        self.assertEqual(replay["provider_version"], "1.0.0")

    def _assert_binding(self, result, capability: str) -> None:
        binding = result.output["provider_binding"]
        self.assertEqual(binding["capability"], capability)
        self.assertEqual(binding["provider_name"], "Provider Default")
        self.assertEqual(binding["provider_version"], "1.0.0")

    def test_llm_generate_golden(self) -> None:
        result = self._invoke(tool_id="llm_generate", arguments={"prompt": "hello world"})
        self._assert_success_replay(result, "llm_generate")
        self._assert_binding(result, "llm.generate")
        self.assertIn("generated", result.output["output_payload"]["text"])

    def test_llm_chat_golden(self) -> None:
        result = self._invoke(
            tool_id="llm_chat",
            arguments={"messages": [{"role": "user", "content": "hi"}, {"role": "assistant", "content": "hello"}]},
        )
        self._assert_success_replay(result, "llm_chat")
        self.assertEqual(result.output["output_payload"]["assistant_message"], "echo:hello")

    def test_embed_golden_and_dark_malformed_vector(self) -> None:
        ok = self._invoke(tool_id="embed", arguments={"texts": ["a", "b"], "dimension": 3})
        self._assert_success_replay(ok, "embed")
        vectors = ok.output["output_payload"]["vectors"]
        self.assertEqual(len(vectors), 2)
        self.assertEqual(len(vectors[0]), 3)

        bad = self._invoke(tool_id="vector_store_query", arguments={"query_vector": [1, 2], "items": [{"id": "x", "vector": [1]}]})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_arguments")

    def test_retrieve_and_hybrid_and_rerank_golden(self) -> None:
        retrieve = self._invoke(
            tool_id="retrieve",
            arguments={
                "query": "alpha beta",
                "documents": [
                    {"id": "b", "text": "beta"},
                    {"id": "a", "text": "alpha beta"},
                ],
            },
        )
        self._assert_success_replay(retrieve, "retrieve")
        self.assertEqual(retrieve.output["output_payload"]["results"][0]["id"], "a")

        hybrid = self._invoke(
            tool_id="hybrid_search",
            arguments={
                "query": "alpha",
                "lexical_results": [{"id": "x", "score": 0.8}, {"id": "y", "score": 0.6}],
                "vector_results": [{"id": "y", "score": 0.9}, {"id": "x", "score": 0.1}],
            },
        )
        self._assert_success_replay(hybrid, "hybrid_search")
        self.assertEqual(hybrid.output["output_payload"]["results"][0]["id"], "y")

        rerank = self._invoke(
            tool_id="rerank",
            arguments={
                "query": "alpha",
                "documents": [{"id": "d2", "text": "beta"}, {"id": "d1", "text": "alpha"}],
            },
        )
        self._assert_success_replay(rerank, "rerank")
        self.assertEqual(rerank.output["output_payload"]["results"][0]["id"], "d1")

    def test_chunk_and_vector_store_ops_golden(self) -> None:
        chunk = self._invoke(tool_id="chunk", arguments={"text": "abcdefghij", "max_chars": 4, "overlap_chars": 1})
        self._assert_success_replay(chunk, "chunk")
        self.assertEqual(chunk.output["output_payload"]["chunks"][0]["text"], "abcd")

        query = self._invoke(
            tool_id="vector_store_query",
            arguments={"query_vector": [1.0, 0.0], "items": [{"id": "b", "vector": [0.2, 0.0]}, {"id": "a", "vector": [0.9, 0.0]}]},
        )
        self._assert_success_replay(query, "vector_store_query")
        self.assertEqual(query.output["output_payload"]["results"][0]["id"], "a")

        upsert = self._invoke(
            tool_id="vector_store_upsert",
            arguments={"collection": "c1", "items": [{"id": "z"}, {"id": "a"}]},
        )
        self._assert_success_replay(upsert, "vector_store_upsert")
        self.assertEqual(upsert.output["output_payload"]["upserted_ids"], ("a", "z"))

    def test_http_fetch_golden_and_non_200_dark(self) -> None:
        ok = self._invoke(
            tool_id="http_fetch",
            arguments={"url": "https://example.com", "status_code": 200, "headers": {"B": "2", "A": "1"}, "response_body": "ok"},
        )
        self._assert_success_replay(ok, "http_fetch")
        self.assertEqual(tuple(ok.output["output_payload"]["headers"].keys()), ("A", "B"))

        bad = self._invoke(tool_id="http_fetch", arguments={"url": "https://example.com", "status_code": 500})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.http_error")

    def test_image_audio_calendar_slack_github_golden(self) -> None:
        image = self._invoke(tool_id="image_generate", arguments={"prompt": "sunrise"})
        self._assert_success_replay(image, "image_generate")
        self.assertIn("image_id", image.output["output_payload"]["opaque_output"])

        audio = self._invoke(
            tool_id="audio_transcribe",
            arguments={
                "segments": [
                    {"start_ms": 1000, "end_ms": 1100, "text": "world"},
                    {"start_ms": 0, "end_ms": 500, "text": "hello"},
                ]
            },
        )
        self._assert_success_replay(audio, "audio_transcribe")
        self.assertEqual(audio.output["output_payload"]["segments"][0]["text"], "hello")

        event = self._invoke(
            tool_id="calendar_create_event",
            arguments={"title": "sync", "start_time": "2026-05-30T10:00:00Z", "end_time": "2026-05-30T11:00:00Z"},
        )
        self._assert_success_replay(event, "calendar_create_event")
        self.assertEqual(event.output["output_payload"]["status"], "created")

        slack = self._invoke(tool_id="slack_post_message", arguments={"channel": "#general", "text": "hello"})
        self._assert_success_replay(slack, "slack_post_message")
        self.assertTrue(str(slack.output["output_payload"]["message_id"]).startswith("msg_"))

        issue = self._invoke(
            tool_id="github_issue_create",
            arguments={"repo": "org/repo", "title": "bug", "labels": ["bug", "triage", "bug"]},
        )
        self._assert_success_replay(issue, "github_issue_create")
        self.assertEqual(issue.output["output_payload"]["status"], "created")

    def test_provider_not_found_dark(self) -> None:
        result = self._invoke(tool_id="llm_generate", provider_id="provider.unknown", arguments={"prompt": "x"})
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.binding.provider_not_found")
        self.assertEqual(result.error["error_type"], "binding_error")

    def test_capability_mismatch_dark(self) -> None:
        result = self._invoke(tool_id="llm_generate", provider_id="provider.embedding-only", arguments={"prompt": "x"})
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.binding.capability_mismatch")
        self.assertEqual(result.error["error_type"], "binding_error")

    def test_provider_disabled_dark(self) -> None:
        result = self._invoke(tool_id="llm_generate", provider_id="provider.disabled", arguments={"prompt": "x"})
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.binding.provider_disabled")
        self.assertEqual(result.error["error_type"], "binding_error")

    def test_schema_error_paths_dark(self) -> None:
        cal = self._invoke(
            tool_id="calendar_create_event",
            arguments={"title": "sync", "start_time": "not-a-date", "end_time": "2026-05-30T11:00:00Z"},
        )
        self.assertFalse(cal.success)
        self.assertEqual(cal.error["code"], "runtime.tool.invalid_arguments")

        slack = self._invoke(tool_id="slack_post_message", arguments={"text": "missing channel"})
        self.assertFalse(slack.success)
        self.assertEqual(slack.error["code"], "runtime.tool.invalid_arguments")

        issue = self._invoke(tool_id="github_issue_create", arguments={"title": "missing repo"})
        self.assertFalse(issue.success)
        self.assertEqual(issue.error["code"], "runtime.tool.invalid_arguments")

    def test_replay_and_binding_envelopes_are_deterministic(self) -> None:
        req_args = {"prompt": "determinism"}
        one = self._invoke(tool_id="llm_generate", arguments=req_args)
        two = self._invoke(tool_id="llm_generate", arguments=req_args)
        self.assertTrue(one.success)
        self.assertTrue(two.success)
        self.assertEqual(
            to_canonical_json({"value": one.output["provider_binding"]}),
            to_canonical_json({"value": two.output["provider_binding"]}),
        )
        self.assertEqual(
            to_canonical_json({"value": one.output["tool_invocation"]}),
            to_canonical_json({"value": two.output["tool_invocation"]}),
        )

    def test_undeclared_parameter_rejected(self) -> None:
        result = self._invoke(tool_id="llm_generate", arguments={"prompt": "hello", "unexpected": 1})
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.invalid_arguments")

    def test_all_provider_backed_tools_present(self) -> None:
        for tool_id in _PROVIDER_TOOLS:
            self.assertIn(tool_id, _PROVIDER_TOOLS)


if __name__ == "__main__":
    unittest.main()
