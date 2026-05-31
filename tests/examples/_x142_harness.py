from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import chorais.runtime as runtime
import chorais.runtime.entrypoint as entrypoint
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import BooleanIR, ListIR, MapIR, NullIR, NumberIR, ReferenceIR, ScalarIR, ScenaIR, StringIR, ValueIR
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file
from chorais.runtime.mcp import InMemoryMCPTransport, MCPClientV1, MCPProviderBackedWorkspaceAdapter, MCPProviderConfig
from chorais.scena.ast import ScenaAST
from chorais.scena.validation.api import validate_scena


REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "chorais" / "runtime" / "api_freeze_manifest.json"


@dataclass(frozen=True)
class PipelineArtifacts:
    file_ir: Any
    scena_ir: ScenaIR
    effective_ir: Any
    validated_scena: Any


class _ScenaRegistry:
    def __init__(self, choruses: dict[str, Any]) -> None:
        self._choruses = dict(choruses)

    def get_chorus(self, key: str) -> object | None:
        return self._choruses.get(key)

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


class _UnifiedWorkspaceAdapter:
    def __init__(self, *, mcp_mode: str | None = None) -> None:
        self._intrinsic = runtime.IntrinsicWorkspaceAdapter()
        self._provider = runtime.ProviderBackedWorkspaceAdapter()
        self._mcp_workspace = self._build_mcp_workspace(mode=mcp_mode) if mcp_mode is not None else None

    def _build_mcp_workspace(self, *, mode: str | None) -> MCPProviderBackedWorkspaceAdapter:
        transport = InMemoryMCPTransport()

        def _success_handler(request: dict[str, Any]) -> dict[str, Any]:
            prompt = str(request.get("tool_input", {}).get("prompt", ""))
            return {
                "result": {"text": f"mcp:{prompt}"},
                "metadata": {
                    "replay_metadata": {
                        "tool_input": dict(request.get("tool_input", {})),
                        "tool_output": {"text": f"mcp:{prompt}"},
                        "tool_error": None,
                    }
                },
            }

        def _mismatch_handler(_request: dict[str, Any]) -> dict[str, Any]:
            return {
                "result": {"text": "mismatch"},
                "metadata": {
                    "replay_metadata": {
                        "tool_input": {},
                        "tool_output": {"text": "mismatch"},
                        "tool_error": None,
                    }
                },
            }

        transport.register_provider(
            provider_id="mcp.default",
            tools=[{"name": "mcp_llm_generate", "capability": "llm.generate", "required_parameters": ["prompt"]}],
            handler=_success_handler,
        )
        transport.register_provider(
            provider_id="mcp.mismatch",
            tools=[{"name": "mcp_embed", "capability": "embed", "required_parameters": ["texts"]}],
            handler=_mismatch_handler,
        )

        client = MCPClientV1(transport=transport, strict_replay_metadata=True)
        return MCPProviderBackedWorkspaceAdapter(
            client=client,
            providers={
                "mcp.default": MCPProviderConfig(
                    provider_id="mcp.default",
                    provider_name="MCP Default",
                    provider_version="1.0.0",
                ),
                "mcp.mismatch": MCPProviderConfig(
                    provider_id="mcp.mismatch",
                    provider_name="MCP Mismatch",
                    provider_version="1.0.0",
                ),
            },
        )

    def discover_provider(self, provider_id: str, *, context: entrypoint.PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self._intrinsic.discover_provider(provider_id, context=context)
        if provider_id.startswith("mcp.") and self._mcp_workspace is not None:
            return self._mcp_workspace.discover_provider(provider_id, context=context)
        return self._provider.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments: dict[str, Any], context: entrypoint.PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self._intrinsic.execute_tool(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=arguments,
                context=context,
            )
        if provider_id.startswith("mcp.") and self._mcp_workspace is not None:
            return self._mcp_workspace.execute_tool(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=arguments,
                context=context,
            )
        return self._provider.execute_tool(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments=arguments,
            context=context,
        )


def value_ir_to_python(value: ValueIR) -> Any:
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {key: value_ir_to_python(item) for key, item in value.entries.items()}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    return value


def load_pipeline_artifacts(chord_path: Path) -> PipelineArtifacts:
    ast = parse_chord_file(str(chord_path))
    file_ir = IRBuilder().build_file_ir(ast)
    IRValidator().validate_file(file_ir)
    if not file_ir.scenas:
        raise AssertionError("expected at least one scena")

    scena_ir = next(iter(file_ir.scenas.values()))
    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir,
        _ScenaRegistry(choruses=file_ir.choruses),
    )
    semantic_ast = ScenaAST.from_effective_ir(effective_ir)
    validated = validate_scena(semantic_ast)

    return PipelineArtifacts(
        file_ir=file_ir,
        scena_ir=scena_ir,
        effective_ir=effective_ir,
        validated_scena=validated,
    )


def _normalize_tool_id(tool_target: str) -> str:
    return tool_target.replace(".", "_")


def _default_provider_id_for_tool(tool_id: str) -> str:
    if tool_id in {
        "file_read",
        "file_write",
        "file_search",
        "json_validate",
        "csv_parse",
        "pdf_extract",
        "docx_extract",
        "environment_query",
        "process_info",
        "sleep",
        "retry",
        "rate_limit",
        "text_split",
    }:
        return "intrinsic.local"
    return "provider.default"


def execute_scena_via_frozen_entrypoint(scena_ir: ScenaIR, *, mcp_mode: str | None = None) -> dict[str, Any]:
    workspace = _UnifiedWorkspaceAdapter(mcp_mode=mcp_mode)
    invoker = entrypoint.DefaultToolInvoker(
        provider_adapter=entrypoint.DefaultProviderAdapter(workspace_adapter=workspace),
        governance_enforcer=runtime.DefaultToolGovernanceEnforcer(),
        enforce_tool_replay_metadata=True,
    )

    discovered_tools: set[str] = set()
    discovered_providers: set[str] = set()
    for stage in scena_ir.stages.values():
        for invocation in stage.invocations:
            tool_id = _normalize_tool_id(invocation.target)
            discovered_tools.add(tool_id)
            arg_values = {key: value_ir_to_python(value) for key, value in invocation.arguments.items()}
            discovered_providers.add(str(arg_values.get("provider_id") or _default_provider_id_for_tool(tool_id)))

    context = entrypoint.PersonaRuntimeContext(
        persona_id="persona.x142",
        correlation_id="corr.x142",
        governance_profile_id="gov.x142",
        capability_profile=runtime.CapabilityProfile(
            tools=tuple(sorted(discovered_tools)),
            providers=tuple(sorted(discovered_providers)),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed.x142",
        runtime_clock=runtime.RuntimeClock(logical_time=0),
        trace_id="trace.x142",
    )

    current_stage_id = scena_ir.entry_stage
    state = runtime.RuntimeState(current_stage_id=current_stage_id or "")
    trace: list[dict[str, Any]] = []
    replay_entries: list[dict[str, Any]] = []
    visited = 0

    while current_stage_id is not None and visited < 40:
        visited += 1
        stage = scena_ir.stages[current_stage_id]
        stage_failed = False

        for index, invocation in enumerate(stage.invocations):
            tool_id = _normalize_tool_id(invocation.target)
            arguments = {key: value_ir_to_python(value) for key, value in invocation.arguments.items()}
            provider_id = str(arguments.pop("provider_id", _default_provider_id_for_tool(tool_id)))

            envelope = {
                "tool_name": tool_id,
                "provider_id": provider_id,
                "tool_input": arguments,
                "stage_id": stage.id,
                "invocation_index": index,
                "persona_id": context.persona_id,
                "policies": {"stage": {}, "tool": {"allowed": True}},
            }

            result = invoker.invoke_envelope(envelope, context=context, state=state)
            record: dict[str, Any] = {
                "stage_id": stage.id,
                "tool_name": tool_id,
                "invocation_index": index,
                "provider_id": provider_id,
                "status": result.status,
            }
            if result.success:
                payload = runtime.to_canonical_dict({"value": dict(result.output)})["value"]
                record.update(payload)
                replay_entries.append({
                    "stage_id": stage.id,
                    "tool_name": tool_id,
                    "invocation_index": index,
                    **payload,
                })
            else:
                record["error"] = dict(result.error or {})
                if result.error is not None:
                    replay_entries.append(
                        {
                            "stage_id": stage.id,
                            "tool_name": tool_id,
                            "invocation_index": index,
                            "execution_status": "error",
                            "replay_metadata": {
                                "tool_name": tool_id,
                                "provider_name": None,
                                "provider_version": None,
                                "tool_input": arguments,
                                "tool_output": None,
                                "tool_error": dict(result.error),
                            },
                            "replay_sealing_contract": {
                                "tool_name": tool_id,
                                "provider_name": None,
                                "provider_version": None,
                                "tool_input": arguments,
                                "tool_output": None,
                                "tool_error": dict(result.error),
                            },
                            "output_metadata": {
                                "tool_name": tool_id,
                                "tool_version": "1.0",
                                "invocation_id": f"error:{stage.id}:{index}:{tool_id}",
                                "invocation_timestamp": "deterministic",
                                "input_schema_version": "1.0",
                                "output_schema_version": "1.0",
                                "execution_status": "error",
                                "replay_metadata_version": "1.0",
                            },
                        }
                    )
                stage_failed = True

            trace.append(record)
            if stage_failed:
                break

        next_stage = None
        if stage_failed:
            for transition in stage.transitions:
                if transition.kind == "on_error":
                    next_stage = transition.target_stage
                    break
        else:
            for transition in stage.transitions:
                if transition.kind in {"goto", "when"}:
                    next_stage = transition.target_stage
                    break

        current_stage_id = next_stage
        state.current_stage_id = current_stage_id or state.current_stage_id

    replay_entries_sorted = sorted(
        replay_entries,
        key=lambda item: (int(item.get("invocation_index", 0)), str(item.get("stage_id", "")), str(item.get("tool_name", ""))),
    )

    return {
        "trace": trace,
        "replay_entries": replay_entries_sorted,
        "visited_stage_count": visited,
    }


def assert_replay_shapes_and_metadata(payload: dict[str, Any]) -> None:
    replay_entries = payload["replay_entries"]
    if not replay_entries:
        raise AssertionError("expected replay entries")

    for entry in replay_entries:
        if "replay_metadata" not in entry:
            raise AssertionError("missing replay_metadata")
        replay_metadata = entry["replay_metadata"]
        for field in ("tool_input", "tool_output", "tool_error"):
            if field not in replay_metadata:
                raise AssertionError(f"missing replay field {field}")

        if entry.get("execution_status") == "success":
            if entry.get("replay_metadata") != entry.get("replay_sealing_contract"):
                raise AssertionError("replay sealing contract mismatch")
            output_metadata = entry.get("output_metadata", {})
            for field in (
                "tool_name",
                "tool_version",
                "invocation_id",
                "invocation_timestamp",
                "execution_status",
            ):
                if field not in output_metadata:
                    raise AssertionError(f"missing output metadata field {field}")


def assert_no_freeze_manifest_drift() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if list(runtime.__all__) != list(manifest["frozen_symbols"]):
        raise AssertionError("runtime __all__ drifted from freeze manifest")
    if list(entrypoint.__all__) != list(manifest["entrypoint_symbols"]):
        raise AssertionError("entrypoint __all__ drifted from freeze manifest")
