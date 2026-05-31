# Full Dotted-Identifier Audit Report

## 1. Executive Summary
This audit evaluates dotted identifier semantics across the full codebase, including grammar, parser, IR, EffectiveIR, runtime provider/MCP surfaces, registries, metadata, error contracts, and docs/examples/tests.

Decision summary:
- Support: Dotted paths in reference semantics and dotted capability/error namespaces are already first-class and meaningful.
- Normalize: Identifier domains currently mixed between strict identifier rules and opaque string fields; this should be documented as intentional domain-specific behavior.
- Prohibit (current behavior): Dotted values in strict identifier slots (tool/stage names, run names, many map keys) are rejected by grammar and/or IR validation.

High-confidence conclusion:
- The codebase already uses two distinct namespaces:
1. Structural identifier namespace (non-dotted): strict identifier tokens.
2. Semantic namespace (often dotted): references, capabilities, provider IDs, error codes.

## 2. Scope and Method
Audit method:
- Read grammar and spec source.
- Read parser lowering points.
- Read IR validation and EffectiveIR reference resolution.
- Read runtime provider-binding/MCP/tool invocation surfaces.
- Read freeze manifest and freeze tests.
- Read representative examples and test fixtures.
- Run repository scans for dotted patterns, including standard library sweep.

Coverage includes:
- Chord grammar.
- scena syntax.
- persona/cluster/assembly/chorus configuration paths.
- provider binding v1.
- capability declarations.
- scena IR and EffectiveIR.
- scena/runtime registries.
- tool IDs and MCP tool descriptors.
- metadata fields and canonical error codes.
- examples/docs/tests.

## 3. Canonical Definitions of Dotted vs Non-Dotted
Evidence:
- chord/grammar/Chord.g4:1045
  Snippet: IDENTIFIER : [a-zA-Z_] [a-zA-Z0-9_-]* ;
  Judgment: Rejected for dots (dot excluded at lexer level).
- chord/grammar/Chord.g4:950
  Snippet: reference : mapKey (DOT mapKey)* ;
  Judgment: Allowed for dotted references.
- spec/chord.ebnf:16
  Snippet: Identifier ::= Letter { Letter | Digit | "_" | "-" } ;
  Judgment: Rejected for dots.
- spec/chord.ebnf:45
  Snippet: Reference ::= ReferencePart { "." ReferencePart } ;
  Judgment: Allowed for dotted references.

Interpretation:
- Dot is not part of Identifier, but dot-chained paths are an explicit Reference construct.

## 4. Chord Grammar and Scena Syntax Findings
Evidence:
- chord/grammar/Chord.g4:419
  Snippet: scenaInvocationStmt : (TOOL | MEMORY) IDENTIFIER scenaInvocationArgs? ;
  Allowed/Rejected: Rejected for dotted tool target names.
  Meaningful/Ignored: Dot is syntactically invalid here, so no semantic interpretation occurs.
  IR/EffectiveIR failure: Parse-time rejection before IR.
  Freeze impact: None directly, but relaxing this affects tool-id compatibility assumptions.

- spec/chord.ebnf:401
  Snippet: ScenaInvocationStmt ::= ("tool" | "memory") _ Identifier _ [ ScenaInvocationArgs ] ;
  Allowed/Rejected: Rejected for dotted target names at spec-level.

- spec/chord.ebnf:422
  Snippet: ScenaResourceCategoryName ::= ReferencePart { _ "." _ ReferencePart } ;
  Allowed/Rejected: Allowed in resource category naming (spec).
  Meaningful/Ignored: Meaningful in namespaced category syntax.

## 5. Parser and AST Lowering Findings
Evidence:
- chord/parser/ast.py:1186
  Snippet: target = ctx.IDENTIFIER().getText()
  Allowed/Rejected: Rejected for dotted invocation targets (grammar hands only IDENTIFIER).
  Meaningful/Ignored: N/A in this slot.

- chord/parser/ast.py:1552
  Snippet: def visitReference(...): return '.'.join(...)
  Allowed/Rejected: Allowed for dotted references.
  Meaningful/Ignored: Meaningful; parser normalizes dotted path string.

- chord/parser/ast.py:1549
  Snippet: visitName -> IDENTIFIER
  Allowed/Rejected: Rejected for dotted declaration names (persona/cluster/chorus/scena/etc names).

## 6. IR Validation Findings (Scena IR and Related Config)
Evidence:
- chord/ir/validator.py:104
  Snippet: _IDENTIFIER_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
  Allowed/Rejected: Rejected for dots in identifier-validated slots.

- chord/ir/validator.py:1875
  Snippet: scena.run.name must be a valid identifier
  Allowed/Rejected: Dotted run names rejected.
  Meaningful/Ignored: Not interpreted as path; treated invalid.
  IR/EffectiveIR failure: IR validation issue scena.run.invalid_name.
  Freeze impact: None directly (runtime freeze is separate), but behavior change would alter existing validation contract.

- chord/ir/validator.py:1824
  Snippet: Registry entry keys must be valid identifiers
  Allowed/Rejected: Dotted scena registry keys rejected.
  IR/EffectiveIR failure: scena.registry.invalid_key.

- chord/ir/validator.py:1254
  Snippet: Keys must be valid identifiers
  Allowed/Rejected: Dotted keys rejected in scalar/config mappings validated through identifier guard.

## 7. Dotted Identifier Support Matrix
Domain matrix:

| Domain | Status | Semantic Meaning | Failure Mode if Invalid | X.14.1 Freeze Impact |
|---|---|---|---|---|
| Grammar Identifier token | Prohibited | None | Parse rejection | None |
| Grammar Reference | Supported | Path segments | Invalid path downstream | None |
| scena invocation target | Prohibited | None | Parse rejection | Indirect (tool ID expectations) |
| persona/cluster/assembly/chorus/scena names | Prohibited | None | Parse/IR validation | None |
| provider binding capability | Supported | Capability namespace | runtime.binding.* errors | Frozen error namespace depends on dotted codes |
| provider IDs | Supported (string; mcp.* special case) | Routing hints and provider selection | unknown/disabled/mismatch errors | Indirect via behavior, not symbol freeze |
| scena IR run name | Prohibited | None | scena.run.invalid_name | None |
| scena registry keys | Prohibited | None | scena.registry.invalid_key | None |
| EffectiveIR reference paths | Supported | Inputs/nodes/aliases/static value traversal | UnknownReference/InvalidReferencePath/ReferenceToNonValue | None |
| Runtime registry names | Allowed (opaque string) | Mostly identity keying, not dotted parsing | Not-found semantics | None |
| Tool IDs (runtime canonical) | Underscore canonical set | Tool dispatch key | Unknown tool / missing capability mapping | Freeze tests assume current canonical IDs |
| MCP tool descriptor name | Allowed (non-empty string) | Transport descriptor | invalid_envelope if empty | Envelope fields frozen, name format not frozen |
| Metadata fields (field names) | Frozen set | Contract shape | schema/replay errors | Directly frozen |
| Error codes | Dotted canonical | Error taxonomy by prefix/domain | Mapping to canonical runtime errors | Directly frozen |
| Examples/docs/tests | Mixed but consistent | Demonstrate intended namespaces | Test failures if changed | Freeze tests constrain envelope/code sets |

## 8. EffectiveIR and Reference Resolution Semantics
Evidence:
- chord/ir/effective_builder.py:1628
  Snippet: parts = [segment.strip() for segment in expression.split(".") if segment.strip()]
  Allowed/Rejected: Dotted references allowed and parsed by segment.
  Meaningful/Ignored: Meaningful; produces ReferenceIR.path list.

- chord/ir/effective_builder.py:1460
  Snippet: InvalidReferencePathError("ReferenceIR.path must be a non-empty list[str]")
  Failure semantics: malformed/empty path errors.

- chord/ir/effective_builder.py:1469,1490,1503
  Snippet: Unknown reference root/segment errors.
  Meaningful/Ignored: Meaningful dotted paths with strict root and segment semantics.
  IR/EffectiveIR failure: UnknownReferenceResolutionError, ReferenceToNonValueError.

## 9. Provider Binding v1 and Capability Declarations
Evidence:
- chorais/runtime/provider_binding_v1.py:8
  Snippet: _TOOL_CAPABILITY_IDS maps llm_generate -> llm.generate, etc.
  Allowed/Rejected: Dotted capabilities explicitly supported and canonical.
  Meaningful/Ignored: Meaningful; used to bind tools to providers.

- chorais/runtime/provider_binding_v1.py:203
  Snippet: capability_for_tool_id(tool_id)
  Allowed/Rejected: Tool IDs must match canonical underscore keys.
  Failure mode: KeyError for unknown tool_id.

- chorais/runtime/provider_binding_v1.py:210
  Snippet: is_mcp_provider_id(provider_id) -> provider_id.startswith("mcp.")
  Allowed/Rejected: Dotted provider ID prefixes are semantically meaningful.

- chorais/runtime/provider_backed_tools.py:11
  Snippet: llm_generate capability llm.generate; http_fetch capability http.fetch; etc.
  Meaningful/Ignored: Dotted capability namespaces are first-class runtime contract.

## 10. Tool IDs, MCP Tool IDs, and Invocation Surfaces
Evidence:
- chorais/runtime/intrinsic_tools.py:19
  Snippet: _INTRINSIC_TOOL_IDS = ("file_search", ...)
  Judgment: Canonical intrinsic IDs are underscore-based.

- chorais/runtime/provider_backed_tools.py:11
  Snippet: provider-backed tool IDs are underscore keys.
  Judgment: Canonical runtime tool IDs are underscore-based.

- chorais/runtime/runtime_classes.py:503
  Snippet: tool_id must be non-empty
  Judgment: No dot-format restriction at dataclass level; format semantics enforced elsewhere.

- chorais/runtime/mcp/envelopes.py:20
  Snippet: MCPToolDescriptor name/capability must be non-empty strings.
  Judgment: MCP names/capabilities are format-flexible (dot not required or prohibited).

- chorais/runtime/tool_invoker.py:667
  Snippet: intrinsic routing by provider_id.startswith("intrinsic")
  Interpretation: Provider ID prefixes are semantically interpreted; tool IDs are mapped through capability_for_tool_id for provider-backed validation.

## 11. Scena Registry and Runtime Registry Findings
Evidence:
- chord/ir/validator.py:1824
  Snippet: scena registry entry keys must be valid identifiers.
  Judgment: Dotted keys rejected in scena registry overlay IR validation.

- chorais/scena/registry.py:76
  Snippet: ScenaConfig fields run_id/assembly_id are plain str without dot regex.
  Judgment: Runtime HOT registry layer treats IDs as opaque strings.
  Meaningful/Ignored: Mostly ignored as format; identity keying only.

- chorais/registry/base_registry.py:53
  Snippet: register(name: str, ...)
  Judgment: Runtime category registries do not impose identifier regex at this layer.
  Meaningful/Ignored: Dots allowed as opaque names unless callers constrain upstream.

## 12. Metadata Fields and Error Codes
Evidence:
- chorais/runtime/api_freeze_manifest.json:145
  Snippet: frozen_metadata_fields output_metadata/replay_metadata/canonical_error.
  Judgment: Field names are frozen; not dotted identifier domains.

- chorais/runtime/api_freeze_manifest.json:84
  Snippet: frozen_error_codes list with runtime.binding.*, runtime.tool.*, etc.
  Judgment: Dotted error codes are canonical and frozen.
  Meaningful/Ignored: Highly meaningful (taxonomy + error_type derivation paths).

- chorais/runtime/mcp/errors.py:9
  Snippet: map_mcp_error maps MCP codes to dotted runtime.* codes.
  Failure semantics: Unknown MCP code defaults to runtime.execution.invocation_failed.

## 13. Persona/Cluster/Assembly/Chorus Config Domain Findings
Evidence:
- chord/grammar/Chord.g4:941-946
  Snippet: nameWithVersion -> name @ version; name -> IDENTIFIER
  Judgment: Dotted names for persona/cluster/assembly/chorus/scena declaration IDs are rejected.

- chord/validation/minor_validator.py:427
  Snippet: interpolation reference must fullmatch [A-Za-z_][A-Za-z0-9_]* over joined path
  Judgment: In minor profile assembly validation, dotted interpolation references are rejected.
  IR/EffectiveIR failure: minor.advanced.interpolation_reference.

- chord/ir/normalizer.py:114
  Snippet: event route names split('.') and each segment validated as identifier.
  Judgment: Dotted event route names are supported when each segment is valid.
  Meaningful/Ignored: Meaningful domain-specific dotted namespace.

## 14. Examples, Docs, and Tests Evidence
Evidence:
- examples/chord/provider.chord:31,63
  Snippet: capability_primary: "llm.generate"; metadata capability_model includes dotted capability names.
  Judgment: Dotted capabilities are expected and documented by examples.

- examples/chord/mcp.chord:31,37
  Snippet: provider_id "mcp.default" and capability_primary "llm.generate".
  Judgment: Dotted provider IDs and capabilities are normative in MCP example path.

- tests/unit/test_ir_builder.py:255
  Snippet: test_parse_dotted_reference expects ["foo","bar","baz"].
  Judgment: Dotted references are intentionally supported in IR builder.

- tests/unit/test_provider_binding_v1_x1355.py:25,29,34
  Snippet: capability "llm.generate" through bind_provider and envelope.
  Judgment: Dotted capability contracts are test-enforced.

- tests/unit/test_runtime_api_freeze_x141.py:193-221
  Snippet: frozen contract tests exercise llm.generate and runtime.* dotted error namespace.
  Judgment: Current dotted capability and error taxonomy behavior is part of freeze-protected expectations.

Additional scan result:
- Command: rg dotted-token pattern in standard_library/**/*.chord produced no matches.
  Judgment: standard library Chord sources currently avoid dotted identifier usage patterns.

## 15. Freeze-Impact Analysis (X.14.1)
Direct freeze-protected surfaces:
- Dotted runtime error code namespace in manifest is frozen.
- Envelope field names and metadata field names are frozen.
- Exported symbols include capability_for_tool_id, is_mcp_provider_id, and MCP mapping utilities.

What can change safely:
- Internal acceptance policy for dotted identifiers in non-frozen compiler/validator domains can change, if no frozen runtime API contracts are altered.

What is high risk:
- Changing canonical runtime tool-id scheme away from current underscore set may cascade into provider-binding lookup behavior and freeze test assumptions.
- Changing error code namespace format from dotted runtime.* would violate freeze manifest and tests.
- Altering envelope/metadata field shape to encode dotted semantics differently would violate frozen field contracts.

## 16. Post-Beta Roadmap Notes
Recommendation:
- Support dotted values where they already carry namespace semantics (references, capabilities, provider IDs, event routes, error codes).
- Prohibit dotted values in strict identifier slots unless a deliberate language-versioning change is approved.
- Normalize by documenting explicit domain policy: identifier slots vs namespace/string slots.

Required changes (analysis-only, no edits made):
1. Add a language-contract note/ADR that enumerates allowed dotted domains and prohibited domains.
2. Add negative parser/validator tests for dotted scena invocation target and dotted run name to make current behavior explicit.
3. Add explicit positive tests for dotted event-route names and reference path resolution edge cases.
4. If future support for dotted tool invocation IDs is desired, introduce an opt-in versioned grammar/IR flag and preserve backward-compatible underscore canonical IDs in runtime bindings.

Final judgment:
- Current system is coherent but not uniformly documented. Dotted semantics are intentionally first-class in namespace-oriented domains and intentionally rejected in strict identifier domains. The safest path is documentation + targeted tests, not broad normalization of all identifier fields.
