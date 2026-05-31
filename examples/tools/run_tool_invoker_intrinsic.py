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
    to_canonical_json,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-invoker-intrinsic",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=("file_read",), providers=("intrinsic.local",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-invoker-intrinsic",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-invoker-intrinsic",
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
    context = build_context()

    with tempfile.TemporaryDirectory() as tmp_dir:
        target = Path(tmp_dir) / "sample.txt"
        target.write_text("hello", encoding="utf-8")

        success = invoker.invoke_envelope(
            {
                "tool_name": "file_read",
                "provider_id": "intrinsic.local",
                "tool_input": {"path": str(target), "mode": "text", "encoding": "utf-8"},
                "stage_id": "stage-1",
            },
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("ToolInvoker intrinsic invoke_envelope success", success)

        invalid_envelope = invoker.invoke_envelope(
            {"provider_id": "intrinsic.local", "tool_input": {"path": str(target)}},
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        print_result("ToolInvoker intrinsic dark path invalid envelope", invalid_envelope)

        print("\n## Replay inspection")
        print(to_canonical_json(success.output["replay_metadata"]))


if __name__ == "__main__":
    main()