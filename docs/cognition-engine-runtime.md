# Cognition Engine Runtime

The runtime facade provides stable entry points for deterministic cognition execution.

## Entry Points

- CLI package: `python -m cognition.cli --provider local --query "..."`
- Runtime shim: `python -m cognition.engine.runtime --provider local --query "..."`

Both paths route to the same runtime implementation and emit:

- `selected_persona`
- `llm_output`
- `trace_hash`

## Provider Modes

- `local`: deterministic local echo-like provider behavior
- `openai`: OpenAI-compatible HTTP adapter
- `azure`: Azure OpenAI-compatible HTTP adapter

## Runtime Inputs

Runtime execution requires:

- Persona model list
- Cluster model
- ExecutionContext with governance rights and deterministic seed

## Runtime Outputs

Runtime execution returns `CognitionExecutionResult` with:

- `output_payload`
- `output_type`
- `metadata`
- `trace_hash`
- `trace` (events plus canonical hash)
