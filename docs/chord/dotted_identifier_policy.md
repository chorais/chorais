# Dotted Identifier Policy

Status: Beta policy for X.14.x.

This policy documents where dotted values are valid and meaningful, and where they are intentionally prohibited.

## Policy Summary
Two namespaces are intentionally distinct:
1. Strict identifier namespace (non-dotted).
2. Semantic namespace (often dotted).

## Allowed dotted domains
- Chord references and reference paths (`foo.bar.baz`).
- Provider capability namespaces (`llm.generate`, `http.fetch`, `vector_store.query`).
- Provider IDs for namespaced providers (for example `mcp.default`).
- Runtime error codes (`runtime.binding.capability_mismatch`, etc.).
- Event route names where each segment is valid (`event.ready`).

## Prohibited dotted domains (current behavior)
- Tool IDs (canonical IDs are underscore-based, for example `llm_generate`).
- Scena declaration names.
- Stage names.
- Scena invocation target names (`tool <Identifier>` grammar slot).
- Scena `run.name` and validator-protected identifier keys.

## Why canonical tool IDs are underscore-based
Tool IDs are canonical dispatch keys used across:
- invoker routing
- provider binding lookup (`capability_for_tool_id`)
- frozen runtime contract tests

Keeping tool IDs underscore-based prevents ambiguity between:
- identifier names
- capability namespace strings

## Capability namespaces are dotted by design
Capability IDs encode semantic classes and subdomains:
- `llm.generate`
- `hybrid.search`
- `audio.transcribe`

This enables stable matching between tool capabilities and provider capability declarations.

## Provider IDs are dotted by design where needed
Provider IDs are treated as strings, with meaningful prefixes in runtime paths:
- `mcp.*` prefix identifies MCP provider lane.

## Error codes are dotted by design
Runtime error taxonomy is frozen as dotted namespaces, for clarity and stable grouping:
- `runtime.binding.*`
- `runtime.schema.*`
- `runtime.tool.*`
- `runtime.execution.*`
- `runtime.provider.*`
- `runtime.replay.*`

## Forward roadmap (X.15)
No dotted tool IDs are introduced in X.14.x.

If X.15 introduces dotted tool IDs, migration should be versioned and explicit:
1. Add grammar/version gate for dotted invocation targets.
2. Preserve underscore canonical IDs for backward compatibility.
3. Introduce deterministic normalization from dotted alias to canonical ID.
4. Keep freeze contract intact or rev with a new frozen manifest version.
