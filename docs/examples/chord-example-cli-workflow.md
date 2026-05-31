# Example: CLI Workflow

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/cli/cli_pipeline_walkthrough/source.chord`

This example demonstrates deterministic CLI extension behavior for:
- `fmt`
- `lint`
- `explain`
- `inspect`
- `graph`

Expected ecosystem checks:
- command output is stable for repeated invocations on equivalent source
- output structures remain canonical JSON or deterministic text graph

See also:
- [CLI Extensions (X.10.4)](../chord-cli-extensions.md)
