# X.13 Capability Lane Numbering Policy

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Status: Authoritative Governance Note
Scope: Roadmap, tranche maps, governance references, and planning artifacts

## Canonical X.13 Structure

- X.13.3: Pipes Pack v1
- X.13.4: Pipe Chains + Pipe Optimizer Pack v1
- X.13.5: Tools Pack v1
- X.13.6: MCP Integration v1
- X.13.N: Optional Packs (Provider/Memory/Pipes/Chains/Optimizer v2, tool extensions)

## Scope Semantics

X.13.3 includes:
- Core pipes
- Pipe adapters
- Pipe execution engine
- Replay sealing integration
- Fastlane + unit tests

X.13.4 includes:
- Linear chains
- Conditional chains
- Branching chains
- Chain execution engine
- Hop-trace replay sealing
- Pipe optimizer v1 (fusion, dead-hop elimination, deterministic shortcuts)
- Fastlane + unit tests

X.13.5 includes:
- scena_executor
- tool_invoker
- tool metadata schema
- tool execution contract
- tool golden/dark tests
- E2E scena tests
- RAG tools (retrieve, embed, chunk, hybrid_search, rerank, vector_store_query, vector_store_upsert)

X.13.6 includes:
- MCP client
- MCP provider
- MCP tool wrappers
- mcp/* runtime
- MCP golden/dark tests

## Dependency Rationale

- Chains depend on pipes.
- Optimizers depend on chains.
- Tools depend on pipes + chains.
- MCP depends on tools.

## Governance Rule for Future References

- Tranche references in governance and roadmap documents must preserve this numbering.
- Chains are not a separate major capability lane; they remain inside the pipe capability lane.
- RAG tools are part of Tools Pack v1.
