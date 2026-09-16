# Cognition Engine Architecture

The cognition engine is a deterministic orchestration pipeline for persona and cluster execution.

## Runtime Layers

1. Input and governance context validation
2. Hook and memory initialization
3. Persona prompt construction and execution simulation
4. Epistemic scoring and weight composition
5. Consensus, metadata propagation, and cluster synthesis
6. Trace finalization and governance output gating

## Core Components

- Orchestrator: `cognition/engine/orchestrator.py`
- Runtime facade: `cognition/engine/runtime.py`
- Prompt builders: `cognition/prompt_builder/persona.py`, `cognition/prompt_builder/cluster.py`
- Trace contracts: `cognition/trace/model.py`, `cognition/trace/engine.py`
- Provider abstraction: `cognition/provider/base.py`

## Observability Tooling

- Trace viewer: `python -m cognition.tools.trace_viewer <trace.json> --pretty`
- Benchmark harness: `python -m cognition.tools.benchmark --runs 5 --pretty`
- Persona dashboard: `python -m cognition.tools.debug_personas --dry-run --pretty`

The tooling is additive and consumes existing runtime artifacts without mutating orchestrator stage contracts.
