"""WS-1 8c: runtime-fidelity unit tests (DefaultStageExecutor, Locus A).

Covers the EBC-1 runtime obligations implemented in
``chorais/runtime/stage_executor.py``:

  3a/5a  authored invocation arguments reach the tool invoker; the
         binding layer overrides authored arguments per the recorded
         precedence (``{**authored, **resolved}``)
  5a     authored provider-selection fidelity through the recorded
         fallback chain (authored > stage config > context binding >
         default binding > "tool-provider")
  3b     custom-stage loudness: invocation-bearing custom stages fail
         loudly; declarative custom stages succeed
  3b     tool-stage mixed-row loudness (non-tool rows cannot silently
         vanish; unstructured rows are diagnosed)
  4b     authored provider references resolve against the declared
         provider registry (context-builder validation); synthetic
         "default" and intrinsic-prefixed identities are exempt
"""

from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class RecordingToolInvoker:
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []
        self.requests: list[object] = []

    def invoke(self, request, *, context=None, state=None):
        self.calls.append((request.tool_id, dict(request.arguments)))
        self.requests.append(request)
        return ToolInvocationResult(
            tool_id=request.tool_id, status="success", payload={"ok": True}
        )


def _context(provider_bindings: dict[str, str] | None = None) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-1",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("t1",), providers=("openai",), memory_scopes=("session",)
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-1",
        governance_metadata={"max_stages_executed": 10},
        provider_bindings=provider_bindings or {},
    )


def _plan(stage: ExecutableStage) -> ExecutablePlan:
    return ExecutablePlan(
        entry_stage_id=stage.stage_id,
        stages_by_id={stage.stage_id: stage},
        transition_graph={stage.stage_id: ()},
        stage_policies={},
        tool_policies={},
    )


def _run(
    payload: dict, *, stage_kind: str = "tool", provider_bindings: dict[str, str] | None = None
) -> tuple:
    invoker = RecordingToolInvoker()
    executor = DefaultStageExecutor(
        tool_invoker=invoker,
        memory_adapter=None,
        predicate_evaluator=None,
    )
    stage = ExecutableStage(
        stage_id="stage_T", stage_kind=stage_kind, payload=payload
    )
    result = executor.execute(
        _context(provider_bindings),
        _plan(stage),
        RuntimeState(current_stage_id="stage_T"),
        "stage_T",
    )
    return result, invoker


def _error_dicts(result):
    entries = list(result.errors or ())
    dicts = []
    for entry in entries:
        if isinstance(entry, dict):
            dicts.append(entry)
        else:
            dicts.append(
                {
                    "code": getattr(entry, "code", None),
                    "message": getattr(entry, "message", None),
                    "metadata": getattr(entry, "metadata", None),
                }
            )
    return dicts


def _codes(result) -> list[str]:
    return [entry["code"] for entry in _error_dicts(result)]


class TestAuthoredArgumentCarriageX1B(unittest.TestCase):
    """3a/5a: authored invocation arguments are the primary argument source."""

    def test_authored_arguments_reach_invoker_verbatim(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [
                {
                    "kind": "tool",
                    "target": "t1",
                    "arguments": {"q": 1, "prompt": "hi"},
                }
            ],
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.calls, [("t1", {"q": 1, "prompt": "hi"})])

    def test_resolved_bindings_override_authored_arguments(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [
                {
                    "kind": "tool",
                    "target": "t1",
                    "arguments": {"q": 1, "authored_only": "A"},
                }
            ],
            "input_bindings": {
                "q": {"source": "literal", "value": "override"},
                "extra": {"source": "literal", "value": "E"},
            },
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(
            invoker.calls,
            [("t1", {"q": "override", "authored_only": "A", "extra": "E"})],
        )


class TestProviderSelectionFidelityX1B(unittest.TestCase):
    """5a: recorded provider fallback chain, authored selection first."""

    def test_authored_invocation_provider_wins(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [
                {
                    "kind": "tool",
                    "target": "t1",
                    "arguments": {},
                    "provider_id": "vendor-a",
                }
            ],
            "provider_id": "config-p",
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].provider_id, "vendor-a")

    def test_stage_config_provider_used_without_authored(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [{"kind": "tool", "target": "t1", "arguments": {}}],
            "provider_id": "config-p",
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].provider_id, "config-p")

    def test_context_tool_binding_used_without_authored_or_config(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [{"kind": "tool", "target": "t1", "arguments": {}}],
        }
        result, invoker = _run(payload, provider_bindings={"t1": "ctx-p"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].provider_id, "ctx-p")

    def test_context_default_binding_used_before_fallback(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [{"kind": "tool", "target": "t1", "arguments": {}}],
        }
        result, invoker = _run(payload, provider_bindings={"default": "def-p"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].provider_id, "def-p")

    def test_terminal_fallback_is_tool_provider(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [{"kind": "tool", "target": "t1", "arguments": {}}],
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].provider_id, "tool-provider")


class TestCustomStageLoudnessX1B(unittest.TestCase):
    """3b: custom-stage loudness keys on invocation presence."""

    def test_invocation_bearing_custom_stage_fails_loudly(self) -> None:
        payload = {
            "invocations": [{"kind": "tool", "target": "t1", "arguments": {}}]
        }
        result, invoker = _run(payload, stage_kind="custom")
        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.invocations_unexecuted", _codes(result))
        self.assertEqual(invoker.calls, [])

    def test_declarative_custom_stage_succeeds(self) -> None:
        result, invoker = _run({}, stage_kind="custom")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.calls, [])


class TestToolStageMixedRowLoudnessX1B(unittest.TestCase):
    """3b companion: non-tool and unstructured rows cannot silently vanish."""

    def test_non_tool_only_rows_with_tool_ids_fail_loudly(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [{"kind": "persona", "target": "Persona@X"}],
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.invocations_unexecuted", _codes(result))
        self.assertEqual(invoker.calls, [])
        entry = _error_dicts(result)[0]
        self.assertIn("persona", entry["message"])

    def test_non_tool_only_rows_without_tool_ids_fail_loudly(self) -> None:
        payload = {"invocations": [{"kind": "cluster", "target": "Cluster@X"}]}
        result, invoker = _run(payload)
        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.invocations_unexecuted", _codes(result))
        self.assertEqual(invoker.calls, [])

    def test_tool_rows_still_execute_through_recording_invoker(self) -> None:
        payload = {
            "tool_ids": ("t1",),
            "invocations": [
                {"kind": "tool", "target": "t1", "arguments": {"q": 1}}
            ],
        }
        result, invoker = _run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.calls, [("t1", {"q": 1})])

    def test_tool_ids_only_pre_carriage_contract_still_executes(self) -> None:
        result, invoker = _run({"tool_ids": ("t1",)})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.calls, [("t1", {})])

    def test_unstructured_invocation_row_is_diagnosed(self) -> None:
        payload = {"tool_ids": ("t1",), "invocations": ["not-a-mapping"]}
        result, invoker = _run(payload)
        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.invocations_unexecuted", _codes(result))
        entry = _error_dicts(result)[0]
        metadata = entry["metadata"] or {}
        self.assertIn("unstructured", metadata.get("invocation_kinds", []))
        self.assertEqual(invoker.calls, [])


# ---------------------------------------------------------------------------
# 4b: authored provider-reference validation (context_builder.py).
#
# Validation fires only when the scena declares a providers registry;
# bootstrapped scenas without one are exempt (recorded scope limitation).
# Resolvable identities are registry keys, inner registry-entry
# provider_id declarations, and intrinsic-prefixed adapter ids; the
# synthetic stage-level "default" written when nothing was authored is
# exempt.
# ---------------------------------------------------------------------------

_X1B_TEMPLATE_HEADER = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Probe@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Probe@1.0
  }
}
"""


def _providers_composition(providers_block: str, tool_line: str) -> str:
    return (
        _X1B_TEMPLATE_HEADER
        + "scena > Probe@1.0.0 {\n"
        + providers_block
        + "\n"
        + "  stage Generate: tool {\n"
        + f"    {tool_line}\n"
        + "    goto End\n"
        + "  }\n"
        + "\n"
        + "  stage End {}\n"
        + "\n"
        + "  run {\n    chorus: Suite@1.0\n  }\n"
        + "}\n"
    )


class TestProviderReferenceValidationX1B(unittest.TestCase):
    """4b: authored provider selection must resolve or fail loudly."""

    def test_unknown_invocation_provider_fails_loudly_with_filename(self) -> None:
        source = _providers_composition(
            '  providers {\n    vendor-a: { endpoint: "https://vendor-a.example" }\n  }\n',
            "tool LlmGenerate(provider_id: \"vendor-x\", prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_unknown.chord")
        with self.assertRaises(ChordIRError) as caught:
            build_runtime_context(canonical, filename="4b_unknown.chord")
        message = str(caught.exception)
        self.assertIn("missing provider: 'vendor-x'", message)
        self.assertIn("not declared in the provider registry", message)
        self.assertIn('"4b_unknown.chord"', message)

    def test_registry_key_provider_resolves(self) -> None:
        source = _providers_composition(
            '  providers {\n    vendor-a: { endpoint: "https://vendor-a.example" }\n  }\n',
            "tool LlmGenerate(provider_id: \"vendor-a\", prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_key.chord")
        context = build_runtime_context(canonical, filename="4b_key.chord")
        self.assertEqual(
            dict(context.provider_registry),
            {"vendor-a": {"endpoint": "https://vendor-a.example"}},
        )

    def test_inner_entry_provider_id_declaration_resolves(self) -> None:
        source = _providers_composition(
            "  providers {\n"
            '    vendor-a: { provider_id: "runtime-a" }\n'
            "  }\n",
            "tool LlmGenerate(provider_id: \"runtime-a\", prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_inner.chord")
        context = build_runtime_context(canonical, filename="4b_inner.chord")
        self.assertEqual(
            dict(context.provider_registry),
            {"vendor-a": {"provider_id": "runtime-a"}},
        )

    def test_synthetic_default_is_exempt(self) -> None:
        source = _providers_composition(
            '  providers {\n    vendor-a: { endpoint: "https://vendor-a.example" }\n  }\n',
            "tool LlmGenerate(prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_default.chord")
        build_runtime_context(canonical, filename="4b_default.chord")

    def test_intrinsic_prefixed_provider_is_exempt(self) -> None:
        source = _providers_composition(
            '  providers {\n    vendor-a: { endpoint: "https://vendor-a.example" }\n  }\n',
            "tool LlmGenerate(provider_id: \"intrinsic-probe\", prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_intrinsic.chord")
        build_runtime_context(canonical, filename="4b_intrinsic.chord")

    def test_undeclared_registry_skips_validation(self) -> None:
        source = _providers_composition(
            "",
            "tool LlmGenerate(provider_id: \"vendor-unknown\", prompt: \"hello\")",
        )
        canonical = chord_to_scena(source, filename="4b_unvalidated.chord")
        build_runtime_context(canonical, filename="4b_unvalidated.chord")


if __name__ == "__main__":
    unittest.main()
