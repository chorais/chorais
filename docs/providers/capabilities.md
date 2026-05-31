# Capability Namespaces

Capabilities use dotted semantic namespaces.

Examples:
- `llm.generate`
- `llm.chat`
- `hybrid.search`
- `http.fetch`
- `vector_store.query`
- `calendar.create_event`

Why dotted capabilities:
- encode semantic classes and sub-capabilities
- decouple runtime dispatch key (`tool_id`) from capability semantics
- support stable provider capability matching

Relationship to tool IDs:
- Tool IDs are canonical underscore identifiers.
- Capabilities are canonical semantic namespace strings.
- Mapping is explicit and deterministic via `capability_for_tool_id(...)`.

Provider declarations:
- Provider registry entries advertise capability tuples.
- Binding v1 validates capability membership before invocation.
