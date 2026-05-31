from __future__ import annotations

import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.mcp.client import InMemoryMCPTransport, MCPClientV1
from chorais.runtime.runtime_classes import to_canonical_json


def main() -> None:
    transport = InMemoryMCPTransport()
    transport.register_provider(
        provider_id="mcp.default",
        tools=[{"name": "mcp_llm_generate", "capability": "llm.generate", "required_parameters": ["prompt"]}],
        handler=lambda request: {
            "result": {"text": f"echo:{request['tool_input']['prompt']}"},
            "metadata": {
                "replay_metadata": {
                    "tool_input": request["tool_input"],
                    "tool_output": {"text": f"echo:{request['tool_input']['prompt']}"},
                    "tool_error": None,
                }
            },
        },
    )

    client = MCPClientV1(transport=transport, strict_replay_metadata=True)

    print("## MCP client tools")
    print(
        to_canonical_json(
            [
                {
                    "name": item.name,
                    "capability": item.capability,
                    "required_parameters": item.required_parameters,
                    "optional_parameters": item.optional_parameters,
                    "metadata": item.metadata,
                }
                for item in client.list_tools(provider_id="mcp.default")
            ]
        )
    )

    result, metadata = client.invoke_tool(
        provider_id="mcp.default",
        tool_name="mcp_llm_generate",
        tool_input={"prompt": "hello"},
        capability="llm.generate",
    )
    print("\n## Golden path")
    print(to_canonical_json({"result": result, "metadata": metadata}))

    print("\n## Replay metadata inspection")
    print(to_canonical_json(metadata.get("replay_metadata", {})))

    broken_transport = InMemoryMCPTransport()
    broken_transport.register_provider(
        provider_id="mcp.default",
        tools=[{"name": "mcp_llm_generate", "capability": "llm.generate"}],
        handler=lambda _request: {"metadata": {"replay_metadata": {"tool_input": {"prompt": "x"}}}},
    )
    broken = MCPClientV1(transport=broken_transport, strict_replay_metadata=True)
    try:
        broken.invoke_tool(
            provider_id="mcp.default",
            tool_name="mcp_llm_generate",
            tool_input={"prompt": "x"},
            capability="llm.generate",
        )
    except Exception as exc:
        print("\n## Dark path strict replay")
        print(type(exc).__name__)
        print(str(exc))


if __name__ == "__main__":
    main()
