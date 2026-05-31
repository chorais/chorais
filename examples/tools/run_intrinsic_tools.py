from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.provider_adapter import DefaultProviderAdapter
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


def build_context(*, tools: tuple[str, ...]) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-intrinsic",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=tools, providers=("intrinsic.local",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-intrinsic",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-intrinsic",
    )


def build_request(*, tool_id: str, arguments: dict[str, object]) -> ToolInvocationRequest:
    return ToolInvocationRequest(
        tool_id=tool_id,
        provider_id="intrinsic.local",
        arguments=arguments,
        stage_id="stage-1",
        invocation_index=0,
        call_kind="tool",
        persona_id="Persona@Examples",
        policies={"stage": {}, "tool": {"allowed": True}},
        redaction_metadata=None,
    )


def print_result(label: str, result) -> None:
    print(f"\n## {label}")
    print(
        to_canonical_json(
            {
                "success": result.success,
                "status": result.status,
                "output": result.output,
                "error": result.error,
            }
        )
    )


def main() -> None:
    workspace = IntrinsicWorkspaceAdapter()
    invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )

    with tempfile.TemporaryDirectory() as tmp_dir:
        root = Path(tmp_dir)
        (root / "b.md").write_text("beta", encoding="utf-8")
        (root / "a.md").write_text("alpha", encoding="utf-8")

        file_search = invoker.invoke(
            build_request(
                tool_id="file_search",
                arguments={
                    "root_path": str(root),
                    "pattern": "*.md",
                    "recursive": True,
                    "pattern_kind": "glob",
                },
            ),
            context=build_context(tools=("file_search", "json_validate", "csv_parse")),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("Intrinsic file_search success", file_search)

        csv_parse = invoker.invoke(
            build_request(
                tool_id="csv_parse",
                arguments={"csv_text": "id,name\n1,A\n2,B\n", "has_header": True},
            ),
            context=build_context(tools=("file_search", "json_validate", "csv_parse")),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("Intrinsic csv_parse success", csv_parse)

        json_validate = invoker.invoke(
            build_request(tool_id="json_validate", arguments={"json_text": '{"ok": true}'}),
            context=build_context(tools=("file_search", "json_validate", "csv_parse")),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("Intrinsic json_validate success", json_validate)

        json_error = invoker.invoke(
            build_request(tool_id="json_validate", arguments={"json_text": '{"ok": }'}),
            context=build_context(tools=("file_search", "json_validate", "csv_parse")),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("Intrinsic dark path invalid_json", json_error)

        print("\n## Replay inspection")
        print(to_canonical_json(json_validate.output["replay_metadata"]))


if __name__ == "__main__":
    main()