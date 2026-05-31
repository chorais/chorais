# Bootstrap Governance Notes

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## X.13 Canonical Tranche Map (Dependency-Aligned)

- X.13.3: Pipes Pack v1
- X.13.4: Pipe Chains + Pipe Optimizer Pack v1
- X.13.5: Tools Pack v1 (includes RAG tools)
- X.13.6: MCP Integration v1
- X.13.N: Optional packs (v2/extensions) without reordering core sequence

## Dependency Rationale

- Chains depend on pipes.
- Optimizers depend on chains.
- Tools depend on pipes + chains.
- MCP depends on tools.

## Governance Rule for Future Tranches

- Governance and roadmap references must preserve this numbering.
- Chains are part of the pipe capability lane and are not a separate major lane.
- RAG tools belong under Tools Pack v1.
