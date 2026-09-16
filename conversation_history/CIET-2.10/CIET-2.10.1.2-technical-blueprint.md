# CIET-2.10.1.2 Technical Blueprint — Scena Engine Lock

## 1. Engine Initialization Order

### Deterministic Initialization Sequence

```
1. ScenaLibraryLoader.__init__()
   └─ _bundle_roots = [Path(...), Path(...)]
     └─ store bundle root paths (immutable)

2. ScenaLibraryLoader.load()
   ├─ discover_metadata_files()  [glob + sorted by path]
   │  └─ for root in _bundle_roots:
   │     └─ root.glob("*/library.json")  [unsorted]
   │     └─ sort(discovered, key=lambda p: p.as_posix())  [lexicographic]
   │
   ├─ parse JSON and validate each library
   │  ├─ for each library.json:
   │  │  ├─ json.loads(path.read_text())
   │  │  ├─ ScenaLibraryMetadata.from_dict(payload)  [validation inline]
   │  │  └─ construct ScenaLibraryRecord
   │  │
   │  ├─ index all templates by template_id
   │  │  ├─ for each template in each library:
   │  │  │  ├─ if template_id already exists: raise ScenaLibraryValidationError
   │  │  │  └─ _templates_by_id[template_id] = template_record
   │  │  └─ check global uniqueness (across all libraries)
   │  │
   │  └─ index all macros by macro_id
   │     ├─ for each macro in each library:
   │     │  ├─ if macro_id already exists: raise ScenaLibraryValidationError
   │     │  └─ _macros_by_id[macro_id] = macro_record
   │     └─ check global uniqueness (across all libraries)
   │
   ├─ sort all dictionaries by key
   │  ├─ _libraries_by_id = dict(sorted(records.items(), key=lambda item: item[0]))
   │  ├─ _templates_by_id = dict(sorted(_templates_by_id.items(), key=lambda item: item[0]))
   │  ├─ _macros_by_id = dict(sorted(_macros_by_id.items(), key=lambda item: item[0]))
   │  └─ _library_ids = tuple(_libraries_by_id.keys())
   │  └─ _template_ids = tuple(_templates_by_id.keys())
   │  └─ _macro_ids = tuple(_macros_by_id.keys())
   │
   └─ return (loader is ready for rendering/expansion)

3. Grammar Parser Initialization (Chord Parser)
   ├─ chord/parser/chord_lexer.py
   │  ├─ ANTLRInputStream(chord_source)  [tokenization input]
   │  ├─ ChordLexer(input_stream)  [stateless lexer]
   │  └─ CommonTokenStream(lexer)  [ordered token stream]
   │
   ├─ chord/parser/chord_parser.py
   │  ├─ ChordParser(token_stream)  [stateless parser]
   │  ├─ parser.chordFile()  [entry point, produces parse tree]
   │  └─ parse tree is deterministic (ANTLR PEG parser)
   │
   ├─ AST Builder (chord/parser/ast.py)
   │  ├─ ASTBuilder().visit(parse_tree)  [visitor pattern]
   │  ├─ ordered field access (visitor walks tree in deterministic order)
   │  └─ return Dict[str, Any] (canonical AST)
   │
   └─ Grammar Parser is ready for template parsing

4. PersonaExecutor / RuntimeLoop (if used with templates)
   ├─ requires registry_hub (populated with ScenaLibraryLoader)
   ├─ PersonaExecutor.execute(persona_id, prompt, context)
   │  ├─ template_id = infer_template_from_persona(persona_id)
   │  ├─ template = registry_hub.scena_loader.get_template(template_id)
   │  ├─ parameters = extract_parameters_from_context(context)
   │  └─ rendered = registry_hub.scena_loader.render_template(template_id, parameters)
   │
   └─ RuntimeLoop / DeterministicRuntime uses rendered stage definitions
```

### Why This Order Is Required

**Loader First**: ScenaLibraryLoader must be initialized before grammar parser because library metadata includes template definitions (scena_source) that may be parsed.

**Global Uniqueness Check**: Template/macro IDs must be validated for global uniqueness (across all libraries) before the loader completes. Duplicate detection must be exhaustive.

**Sorted Dictionaries**: All dictionaries must be sorted by key before any get/list operations. Sorting must be applied consistently (same order in every load).

**Grammar Parser Independent**: Grammar parser (Chord) is stateless and can be initialized independently. Used by template rendering and macro expansion, but not required during library load.

**PersonaExecutor Last**: PersonaExecutor depends on ScenaLibraryLoader being fully initialized. It does not call load(); it only queries the loader's public interface (get_template, render_template, etc.).

**No Circular Dependencies**: Each component is independent; no component calls another during initialization. All dependencies flow through registry_hub.

---

## 2. Determinism Guarantees

### Sorted Discovery Mechanisms

**File-System Globbing**:
```python
# ScenaLibraryLoader.discover_metadata_files()
discovered = []
for root in self._bundle_roots:
    for candidate in root.glob("*/library.json"):
        discovered.append(candidate)
# Glob results are unsorted (filesystem-dependent, OS-specific)
return sorted(discovered, key=lambda item: item.as_posix())
```

- Glob is filesystem-dependent (order varies by OS, filesystem type, disk state).
- Explicit `sorted()` with stable key function (path string).
- Result is a list of Path objects in lexicographic order.
- Same bundle roots → Same sorted list (deterministic).

**Dictionary Construction**:
```python
# Intermediate: unordered dict
libraries_dict = {library.library_id: library for library in parsed_libraries}
templates_dict = {}
macros_dict = {}

# Sorting for deterministic ordering
sorted_libraries = dict(sorted(libraries_dict.items(), key=lambda item: item[0]))
sorted_templates = dict(sorted(templates_dict.items(), key=lambda item: item[0]))
sorted_macros = dict(sorted(macros_dict.items(), key=lambda item: item[0]))

# Final immutable tuples
self._library_ids = tuple(sorted_libraries.keys())
self._template_ids = tuple(sorted_templates.keys())
self._macro_ids = tuple(sorted_macros.keys())
```

- Intermediate dicts are unordered (insertion order is arbitrary).
- `sorted()` produces a list of tuples, sorted by key (library_id, template_id, macro_id).
- Reconstruction via `dict(sorted(...))` ensures insertion order matches sorted order.
- Tuples of keys are deterministic: same input → same tuple (always).

### Template Registry Determinism

```python
def get_template(self, template_id: str) -> Template:
    if template_id not in self._templates_by_id:
        raise ScenaLibraryValidationError(f"template not found: {template_id}")
    return self._templates_by_id[template_id]

def list_template_ids(self) -> tuple[str, ...]:
    return self._template_ids  # Immutable, sorted tuple
```

- Template lookup is O(1) dict access (deterministic).
- Template IDs list is immutable tuple (no modification possible).
- Same template_id always returns same Template object (no variance).

### Macro Registry Determinism

```python
def get_macro(self, macro_id: str) -> Macro:
    if macro_id not in self._macros_by_id:
        raise ScenaLibraryValidationError(f"macro not found: {macro_id}")
    return self._macros_by_id[macro_id]

def list_macro_ids(self) -> tuple[str, ...]:
    return self._macro_ids  # Immutable, sorted tuple
```

- Macro lookup is O(1) dict access (deterministic).
- Macro IDs list is immutable tuple (no modification possible).
- Same macro_id always returns same Macro object (no variance).

### Grammar Parsing Determinism (ANTLR)

**Lexer Determinism**:
```python
# chord/parser/chord_lexer.py (generated by ANTLR)
lexer = ChordLexer(ANTLRInputStream(source_code))
# Lexer is stateless (no mutable state except token position)
# Same source → Same token stream (deterministic)
```

- ANTLR lexer is stateless and deterministic.
- Tokenization rules are deterministic (no lookahead randomness).
- Same source code → Same token stream (always).

**Parser Determinism**:
```python
# chord/parser/chord_parser.py (generated by ANTLR)
parser = ChordParser(CommonTokenStream(lexer))
tree = parser.chordFile()  # Entry point
# Parser follows PEG precedence rules (deterministic)
# Same token stream → Same parse tree (deterministic)
```

- ANTLR parser is PEG-based (deterministic, no ambiguity).
- Parser state is deterministic (no randomness in decision-making).
- Same tokens → Same parse tree (always).

**AST Determinism**:
```python
# chord/parser/ast.py
class ASTBuilder(ParseTreeVisitor):
    def visitRule(self, ctx):
        # Visitor visits children in parse tree order (deterministic)
        children = [self.visit(child) for child in ctx.children]
        return {"type": "Rule", "children": children}
```

- Visitor pattern walks parse tree in deterministic order (tree structure is fixed).
- Each node is visited exactly once (no backtracking).
- Result is a canonical AST (same structure for same source).

**Error Listener Determinism**:
```python
class StructuredChordErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        # Error reporting is deterministic
        error = ChordParseError(line=line, column=column, message=msg)
        self.errors.append(error)  # Ordered list (deterministic)
```

- Errors are collected in order (same parse order → same error list).
- Error messages are deterministic (no timestamps or UUIDs).

### Template Rendering Determinism

```python
def render_template(self, template_id: str, parameters: Mapping[str, Any]) -> str:
    template = self.get_template(template_id)  # Deterministic lookup
    
    # Parameter validation
    ensure_deterministic_parameters(parameters)  # No timestamps, UUIDs, randomness
    
    # Sorted parameter substitution (deterministic order)
    scena_source = template.scena_source
    for key in sorted(parameters.keys()):
        value_str = str(parameters[key])  # Deterministic string conversion
        scena_source = scena_source.replace("${" + key + "}", value_str)
    
    # Unresolved placeholder check (deterministic)
    if "${" in scena_source:
        raise ScenaLibraryValidationError(f"unresolved placeholders in {template_id}")
    
    return scena_source
```

- Template lookup is deterministic (O(1), sorted registry).
- Parameters are sorted by key (deterministic substitution order).
- String conversion is deterministic (no format variance).
- Placeholder validation is deterministic (identical check every time).
- Same template + same parameters → Same output (always).

### Macro Expansion Determinism

```python
def expand_macro(self, macro_id: str, parameters: Mapping[str, Any]) -> str:
    macro = self.get_macro(macro_id)  # Deterministic lookup
    
    # Resolve referenced template
    template_id = macro.template_id_ref
    template = self.get_template(template_id)  # Deterministic lookup
    
    # Merge macro parameters with provided parameters
    resolved_params = dict(sorted(
        {**macro.default_parameters, **parameters}.items()
    ))
    
    # Render template with merged parameters (deterministic)
    return self.render_template(template_id, resolved_params)
```

- Macro lookup is deterministic (O(1)).
- Template resolution is deterministic (O(1)).
- Parameter merging with sorting is deterministic (sorted dict).
- Rendering is deterministic (same render logic as template rendering).
- Same macro + same parameters → Same output (always).

---

## 3. Loader Validation Paths

### Scena Library Loader

**Discovery Path**:
```
ensemble/scena_library/bundles/*/library.json
  ├─ core-patterns/library.json
  │  ├─ schema_version: "x10.scena.v1"
  │  ├─ library_id: "core-patterns"
  │  ├─ version: "1.0.0"
  │  ├─ templates: {
  │  │    "single_stage_bootstrap": {...},
  │  │    "two_stage_handoff": {...},
  │  │    ...
  │  │  }
  │  └─ macros: {
  │       "quickstart_bootstrap": {...},
  │       "strict_guard_check": {...},
  │       ...
  │     }
  └─ (additional libraries if any)
```

**Validation Path**:
```
ScenaLibraryLoader.load()
  ├─ discover_metadata_files()
  │  └─ sort by path (lexicographic)
  │
  ├─ for each library.json:
  │  ├─ parse JSON
  │  ├─ ScenaLibraryMetadata.from_dict(payload)
  │  │  ├─ schema_version == "x10.scena.v1" [raises if mismatch]
  │  │  ├─ library_id is non-empty string [raises if empty]
  │  │  ├─ version is non-empty string [raises if empty]
  │  │  ├─ metadata is dict [raises if invalid]
  │  │  └─ return ScenaLibraryMetadata (frozen dataclass)
  │  │
  │  ├─ for each template in library:
  │  │  ├─ template_id is non-empty string [raises if empty]
  │  │  ├─ scena_source is non-empty string [raises if empty]
  │  │  ├─ parameter_schema is dict [raises if invalid]
  │  │  ├─ check template_id uniqueness [raises if duplicate]
  │  │  └─ add to _templates_by_id
  │  │
  │  ├─ for each macro in library:
  │  │  ├─ macro_id is non-empty string [raises if empty]
  │  │  ├─ template_id_ref references existing template [checked at expansion time]
  │  │  ├─ default_parameters is dict [raises if invalid]
  │  │  ├─ check macro_id uniqueness [raises if duplicate]
  │  │  └─ add to _macros_by_id
  │  │
  │  └─ check duplicate library_id [raises if duplicate]
  │
  └─ sort all by ID (deterministic)
```

**Error Modes**:
- `ScenaLibraryValidationError`: schema_version mismatch, empty fields, duplicate IDs, invalid parameter schema, missing template references (expansion time).
- All errors include field name and context for debugging.
- No uncaught exceptions (all errors are caught and wrapped).

**Uniqueness Constraints**:
- `library_id`: Must be unique across all discovered libraries. Duplicate raises error.
- `template_id`: Must be unique across all libraries globally. Duplicate raises error.
- `macro_id`: Must be unique across all libraries globally. Duplicate raises error.
- Templates and macros must not share IDs (separate namespaces, but global check enforced).

**Governance Compatibility**:
- Not currently implemented. Templates do not declare governance requirements (baseline, strict).
- This is deferred to CIET-2.10.x or future tickets.
- Runtime does not enforce governance compatibility for templates (no ECE gate).

---

## 4. Grammar Parsing Determinism

### ANTLR Chord Parser Architecture

**Lexer Configuration** (chord/parser/chord_lexer.g4):
```
// ANTLR lexer rules (generated)
lexer grammar ChordLexer;

CHORD_DEFINE: 'chord' -> mode(CHORD_BODY);
IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*;
// ... more rules
```

- Lexer rules are deterministic (no randomness in token matching).
- ANTLR applies precedence: longer matches first, then rule order.
- Token stream is deterministic for same source.

**Parser Configuration** (chord/parser/chord_parser.g4):
```
// ANTLR parser rules (generated)
parser grammar ChordParser;

chordFile: (chordDefinition)* EOF;
chordDefinition: CHORD_DEFINE IDENTIFIER '{' ... '}';
// ... more rules
```

- Parser uses PEG (Parsing Expression Grammar) semantics (deterministic).
- No ambiguity resolution needed (first match wins).
- Parse tree structure is deterministic for same tokens.

**Lexer Determinism**:
```python
from antlr4 import *
from chord.parser.chord_lexer import ChordLexer

input_stream = InputStream(source_code)
lexer = ChordLexer(input_stream)
token_stream = CommonTokenStream(lexer)

# Same source → Same tokens (deterministic)
tokens = token_stream.getTokens(0, token_stream.size - 1)
```

- `InputStream` is stateless (just wraps source string).
- `ChordLexer` is stateless (no mutable state affecting tokenization).
- Token position is incremented deterministically (sequential).
- `CommonTokenStream` buffers tokens in order.

**Parser Determinism**:
```python
from chord.parser.chord_parser import ChordParser

parser = ChordParser(token_stream)
tree = parser.chordFile()  # Entry point: parse entire file

# Same tokens → Same parse tree (deterministic)
```

- `ChordParser` is stateless (no mutable state affecting parsing).
- Parser follows grammar rules in deterministic order.
- Parse tree nodes are created in deterministic order.
- PEG semantics guarantee no backtracking (first match wins).

**AST Builder Determinism**:
```python
from chord.parser.ast import ASTBuilder

class ASTBuilder(ParseTreeVisitor):
    def visit_chord_definition(self, ctx):
        # Visit children in parse tree order (deterministic)
        name = self.visit(ctx.IDENTIFIER())  # First child
        body = self.visit(ctx.chord_body())  # Second child
        return {"name": name, "body": body}
    
    def visit_children(self, node):
        # Visitor pattern (deterministic tree walk)
        result = []
        for i in range(node.getChildCount()):
            child = node.getChild(i)
            if child is not None:
                result.append(self.visit(child))
        return result
```

- Visitor visits children in parse tree order (tree structure is deterministic).
- Same parse tree → Same AST (visitor is deterministic).
- No backtracking or alternative paths (visitor pattern is linear).

**Error Listener Determinism**:
```python
from antlr4.error.ErrorListener import ErrorListener

class StructuredChordErrorListener(ErrorListener):
    def __init__(self, source):
        self.source = source
        self.errors = []  # Ordered list
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        error = {
            "line": line,
            "column": column,
            "message": msg,
            "symbol": str(offendingSymbol)
        }
        self.errors.append(error)  # Append in order
```

- Errors are collected in order (parsing order is deterministic).
- Error list is ordered (same errors every time).
- Error messages are deterministic (no timestamps or UUIDs).
- Same source with errors → Same error list (always).

**Grammar Determinism Guarantee**:
```python
def parse_chord_source(source_code: str) -> Dict[str, Any]:
    # Deterministic parsing pipeline
    input_stream = InputStream(source_code)
    lexer = ChordLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    
    parser = ChordParser(token_stream)
    listener = StructuredChordErrorListener(source_code)
    parser.removeErrorListeners()
    parser.addErrorListener(listener)
    
    tree = parser.chordFile()  # Parse deterministically
    
    if listener.errors:
        raise ChordParseError(errors=listener.errors)
    
    ast = ASTBuilder().visit(tree)
    return ast
```

- Same source code → Same AST (or same errors) (deterministic).
- Parser output is canonical (no alternatives or variance).
- Error messages are deterministic (useful for testing).

---

## 5. Template Rendering Determinism

### Parameter Schema Validation

```python
def validate_parameter_schema(template: Template, parameters: Mapping[str, Any]) -> None:
    schema = template.parameter_schema  # Dict[param_name, param_type_spec]
    
    for param_name, param_spec in sorted(schema.items()):
        # Check required parameters
        if param_spec.get("required", False) and param_name not in parameters:
            raise ScenaLibraryValidationError(f"required parameter missing: {param_name}")
        
        # Check parameter type (if provided)
        if param_name in parameters:
            param_value = parameters[param_name]
            expected_type = param_spec.get("type", "string")
            if not isinstance(param_value, _python_type_for_spec(expected_type)):
                raise ScenaLibraryValidationError(
                    f"parameter type mismatch: {param_name} "
                    f"expected {expected_type} got {type(param_value).__name__}"
                )
```

- Schema validation is deterministic (same order via sorted()).
- Type checking is deterministic (isinstance is deterministic).
- Error messages include parameter name and type (no variance).

### Sorted Parameter Substitution

```python
def render_template(template_id: str, parameters: Mapping[str, Any]) -> str:
    template = self.get_template(template_id)
    
    # Validate parameters
    validate_parameter_schema(template, parameters)
    
    # Sorted substitution (deterministic order)
    scena_source = template.scena_source
    for param_name in sorted(parameters.keys()):
        param_value = parameters[param_name]
        value_str = str(param_value)  # Deterministic string conversion
        placeholder = "${" + param_name + "}"
        scena_source = scena_source.replace(placeholder, value_str)
    
    return scena_source
```

- Parameters are sorted by key (deterministic iteration order).
- String conversion via `str()` is deterministic (no format options).
- `str.replace()` is deterministic (replaces all occurrences).
- Same template + same parameters → Same output (deterministic).

### Placeholder Resolution Rules

**Placeholder Format**: `${parameter_name}`
- Must be valid Python identifier (alphanumeric + underscore).
- Substitution is literal string replacement.
- No escaping mechanism (cannot embed literal "${").

**Placeholder Validation**:
```python
def check_unresolved_placeholders(rendered: str) -> None:
    if "${" in rendered:
        # Extract remaining placeholders for debugging
        import re
        remaining = re.findall(r'\$\{([^}]*)\}', rendered)
        raise ScenaLibraryValidationError(
            f"unresolved placeholders: {remaining}"
        )
```

- Unresolved placeholders raise error (no silent fallback).
- Error message includes list of unresolved placeholders.
- Deterministic error (same template + same parameters → same error).

**Error Modes for Template Rendering**:
1. `ScenaLibraryValidationError` (missing required parameter)
2. `ScenaLibraryValidationError` (parameter type mismatch)
3. `ScenaLibraryValidationError` (unresolved placeholders)
4. All errors are deterministic (same inputs → same error).

### String Conversion Determinism

```python
def _to_string(value: Any) -> str:
    if isinstance(value, str):
        return value
    elif isinstance(value, (int, float, bool)):
        return str(value)  # Deterministic conversion
    elif isinstance(value, dict):
        # Deterministic JSON serialization (sorted keys)
        return json.dumps(value, sort_keys=True, separators=(",", ":"))
    elif isinstance(value, (list, tuple)):
        return json.dumps(list(value), separators=(",", ":"))
    else:
        raise ScenaLibraryValidationError(f"unsupported parameter type: {type(value).__name__}")
```

- Primitive types: deterministic string conversion.
- Dict/list: deterministic JSON serialization (sorted keys, no spaces).
- Unsupported types: raise error (no fallback).
- Same value type → Same string (always).

---

## 6. Macro Expansion Determinism

### Template Lookup Determinism

```python
def get_template(self, template_id: str) -> Template:
    if template_id not in self._templates_by_id:
        raise ScenaLibraryValidationError(f"template not found: {template_id}")
    return self._templates_by_id[template_id]  # O(1) dict lookup
```

- Template lookup is O(1) (deterministic performance and behavior).
- Missing template raises error (no fallback or default).
- Same template_id always returns same Template object.

### Parameter Propagation Determinism

```python
def expand_macro(self, macro_id: str, parameters: Mapping[str, Any]) -> str:
    macro = self.get_macro(macro_id)
    
    # Merge default parameters with provided parameters
    # (provided parameters override defaults)
    merged_params = {**macro.default_parameters, **parameters}
    
    # Sort merged parameters (deterministic order)
    resolved_params = dict(sorted(merged_params.items()))
    
    # Render template with merged parameters
    return self.render_template(macro.template_id_ref, resolved_params)
```

- Macro lookup is O(1) (deterministic).
- Parameter merging is deterministic (dict merge, then sort).
- Sorted parameters ensure deterministic rendering.
- Same macro + same parameters → Same output (deterministic).

### Expansion Ordering Determinism

```python
def expand_macro_sequence(self, macro_sequence: list[tuple[str, Mapping[str, Any]]]) -> str:
    results = []
    for macro_id, parameters in macro_sequence:
        result = self.expand_macro(macro_id, parameters)
        results.append(result)
    
    # Concatenate results in order
    return "\n".join(results)
```

- Macros are expanded in order (deterministic).
- Each expansion is deterministic (same parameters → same output).
- Concatenation is deterministic (same order of results).
- Same macro sequence + same parameters → Same output (deterministic).

### Error Modes for Macro Expansion

1. `ScenaLibraryValidationError` (macro_id not found)
2. `ScenaLibraryValidationError` (template_id_ref not found)
3. `ScenaLibraryValidationError` (parameter validation fails)
4. `ScenaLibraryValidationError` (unresolved placeholders in template)
5. All errors are deterministic (same macro + parameters → same error).

**Error Handling Pattern**:
```python
def expand_macro(self, macro_id: str, parameters: Mapping[str, Any]) -> str:
    try:
        macro = self.get_macro(macro_id)  # May raise
        template = self.get_template(macro.template_id_ref)  # May raise
        merged_params = {**macro.default_parameters, **parameters}
        resolved_params = dict(sorted(merged_params.items()))
        return self.render_template(macro.template_id_ref, resolved_params)  # May raise
    except ScenaLibraryValidationError:
        # Re-raise with additional context
        raise ScenaLibraryValidationError(
            f"macro expansion failed: {macro_id} - {str(e)}"
        )
```

- All errors are caught and wrapped (no uncaught exceptions).
- Error messages include macro_id and context (deterministic debugging).

---

## 7. Expected Artefacts for CIET-2.10.1.2

### 7.1 Scena Engine Lock Manifest

**File**: `conversation_history/CIET-2.10/manifests/scena-engine-lock-manifest.md`

**Purpose**: Final aggregation of all validation results. Lock declaration for Scena Engine.

**Contents**:
```markdown
# Scena Engine Lock Manifest

## Metadata
- Engine: ScenaLibraryLoader (ensemble/scena_library/loader.py)
- Schema Version: x10.scena.v1
- Lock Timestamp: 2026-08-21 UTC
- Lock Status: LOCKED

## Canonical Output
- library_ids: ("core-patterns", ...)
- template_ids: ("single_stage_bootstrap", "two_stage_handoff", ...)
- macro_ids: ("quickstart_bootstrap", "strict_guard_check", ...)
- Total Libraries: N
- Total Templates: M
- Total Macros: K

## Metadata Path Summary
- core-patterns/library.json: ensemble/scena_library/bundles/core-patterns/library.json
- (other libraries)

## Template Matrix
| Template ID | Library | Parameters | Scena Source | Status |
|---|---|---|---|---|
| single_stage_bootstrap | core-patterns | [...] | [...] | ✓ PASS |
| (other templates) |

## Macro Matrix
| Macro ID | Library | Template Ref | Default Params | Status |
|---|---|---|---|---|
| quickstart_bootstrap | core-patterns | single_stage_bootstrap | [...] | ✓ PASS |
| (other macros) |

## Determinism Test Results
- Loader Determinism: PASS (3/3 loads)
- Template Registry Determinism: PASS (identical across loads)
- Macro Registry Determinism: PASS (identical across loads)
- Grammar Parsing Determinism: PASS (same source → same AST)
- Template Rendering Determinism: PASS (same template + params → same output)
- Macro Expansion Determinism: PASS (same macro + params → same output)

## Canonical Hash Summary
| Component | Hash |
|---|---|
| library_ids | [sha256] |
| template_ids | [sha256] |
| macro_ids | [sha256] |
| all templates | [sha256] |
| all macros | [sha256] |
| single_stage_bootstrap rendering | [sha256] |
| quickstart_bootstrap expansion | [sha256] |

## Lock Declaration
- Status: LOCKED as of 2026-08-21
- No schema changes permitted until 2026-09-15
- No bundle root changes permitted until 2026-09-15
- Canonical hashes locked for regression detection
```

### 7.2 Scena Discovery Report

**File**: `conversation_history/CIET-2.10/manifests/scena-discovery-report.md`

**Purpose**: Document CIET-2.10.1.2.a results (discovery, paths, determinism).

**Contents**:
- Discovered library bundles (library_id, path, schema version)
- Canonical library_ids (sorted order)
- Discovery paths (lexicographic order)
- Template/macro discovered counts
- Determinism test results (3+ loads)

### 7.3 Scena Schema Validation Report

**File**: `conversation_history/CIET-2.10/manifests/scena-schema-validation-report.md`

**Purpose**: Document CIET-2.10.1.2.b results (schema validation).

**Contents**:
- Schema specification (x10.scena.v1)
- TEST 1-6: Schema version, required fields, capabilities, templates, macros, sorting
- Test matrices (pass/fail results)
- Determinism analysis (schema validation is deterministic)
- Validation summary (100% pass rate expected)

### 7.4 Scena Determinism Report

**File**: `conversation_history/CIET-2.10/manifests/scena-determinism-report.md`

**Purpose**: Document CIET-2.10.1.2.d results (determinism validation).

**Contents**:
- Loader Determinism (3+ cold starts)
- Template Registry Determinism (3+ loads)
- Macro Registry Determinism (3+ loads)
- Grammar Parsing Determinism (same source → same AST)
- Template Rendering Determinism (same template + params → same output)
- Macro Expansion Determinism (same macro + params → same output)
- Canonical hash summary (all 8+ hashes)
- Determinism guarantee summary

---

## 8. Edge Cases

### Edge Case 1: Duplicate Template ID

**Scenario**: Two libraries declare the same template_id.

**Detection Time**: Load time (during library.json parsing).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"duplicate template_id: {template_id} "
    f"found in {library_id_1} and {library_id_2}"
)
```

**Mitigation**: Global uniqueness check enforced at load time. Loader does not complete until all duplicates are resolved.

### Edge Case 2: Duplicate Macro ID

**Scenario**: Two libraries declare the same macro_id.

**Detection Time**: Load time (during library.json parsing).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"duplicate macro_id: {macro_id} "
    f"found in {library_id_1} and {library_id_2}"
)
```

**Mitigation**: Global uniqueness check enforced at load time. Loader does not complete until all duplicates are resolved.

### Edge Case 3: Missing scena_source

**Scenario**: Template definition has empty or missing scena_source field.

**Detection Time**: Load time (during schema validation).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"empty scena_source in template {template_id}"
)
```

**Mitigation**: Required field validation in ScenaLibraryMetadata.from_dict().

### Edge Case 4: Invalid Parameter Schema

**Scenario**: Template parameter_schema is not a dict or contains invalid type specs.

**Detection Time**: Load time (during schema validation).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"invalid parameter_schema in template {template_id}: "
    f"{type(parameter_schema).__name__}"
)
```

**Mitigation**: Type validation in ScenaLibraryMetadata.from_dict().

### Edge Case 5: Unresolved Placeholders

**Scenario**: Template rendering completes with unresolved placeholders remaining.

**Detection Time**: Runtime (during render_template call).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"unresolved placeholders in {template_id}: {remaining_placeholders}"
)
```

**Mitigation**: Post-rendering validation. Unresolved placeholders are detected and reported with placeholder list.

### Edge Case 6: Invalid Macro Reference

**Scenario**: Macro references a template_id that does not exist.

**Detection Time**: Expansion time (during expand_macro call).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"template not found: {template_id_ref} "
    f"(referenced by macro {macro_id})"
)
```

**Mitigation**: Template lookup failure is caught and wrapped with macro context.

### Edge Case 7: Grammar Parse Failure

**Scenario**: Scena source code has syntax errors (malformed chord syntax).

**Detection Time**: Runtime (during grammar parsing).

**Error**:
```python
raise ChordParseError(
    line=line,
    column=column,
    message=parse_error_message,
    errors=[...]
)
```

**Mitigation**: ANTLR parser error listener captures all parse errors. Deterministic error list returned.

### Edge Case 8: Circular Macro References

**Scenario**: Macro A references macro B which references macro A (not supported currently).

**Detection Time**: Future (when macro-to-macro invocation is implemented).

**Mitigation**: Not currently applicable. Future macro composition feature must implement cycle detection algorithm.

### Edge Case 9: Parameter Type Mismatch

**Scenario**: Macro invocation provides parameter with wrong type (e.g., string instead of int).

**Detection Time**: Expansion time (during parameter validation).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"parameter type mismatch: {param_name} "
    f"expected {expected_type} got {actual_type}"
)
```

**Mitigation**: Parameter type validation in render_template.

### Edge Case 10: Missing Required Parameter

**Scenario**: Template rendering is called without providing a required parameter.

**Detection Time**: Expansion time (during parameter validation).

**Error**:
```python
raise ScenaLibraryValidationError(
    f"required parameter missing: {param_name} "
    f"in template {template_id}"
)
```

**Mitigation**: Schema validation checks for required parameters before rendering.

---

## 9. Risk Analysis

### Technical Risks

**Risk 1: String Replacement Collision** (MEDIUM)

- **Description**: Parameter value contains the literal "${" string. Rendering produces incorrect output.
- **Example**: Parameter `name = "prefix${suffix}"` → Template "${name}" → Output "prefix${suffix}" (correct, but confusing).
- **Impact**: Template output may be unexpected if parameter values contain placeholder delimiters.
- **Mitigation**: No escaping mechanism implemented. Template authors must avoid parameter values with "${".
- **Detection**: Manual code review of template examples. Test templates with suspicious parameter values.
- **Severity**: MEDIUM (unlikely but impactful if occurs).

**Risk 2: Large Template Rendering Performance** (LOW)

- **Description**: String.replace() is O(n*m) where n=template size, m=parameters. Large templates with many parameters may be slow.
- **Example**: Template 100KB with 1000 parameters → 100M string operations.
- **Impact**: Rendering latency increases with template complexity. May violate SLO if templates grow.
- **Mitigation**: CIET-2.10.1.2.d includes performance tests. Baseline established.
- **Detection**: Monitor rendering latency in CIET-2.10.2 audit trail.
- **Severity**: LOW (templates unlikely to be that large, but plan for optimization).

**Risk 3: Grammar Parsing Complexity** (LOW)

- **Description**: ANTLR parser may have performance degradation on deeply nested or malformed grammar input.
- **Example**: Grammar with 10,000 nested brackets → Parser enters pathological state.
- **Impact**: Parsing latency increases unexpectedly for edge case inputs.
- **Mitigation**: ANTLR is battle-tested (used in major projects). Performance degradation unlikely.
- **Detection**: Grammar stress tests in CIET-2.10.1.2.c.
- **Severity**: LOW (ANTLR is robust).

### Determinism Risks

**Risk 4: Dictionary Insertion Order Dependency** (VERY LOW)

- **Description**: Python 3.7+ guarantees dict insertion order. Older Python versions do not. Code assumes insertion order.
- **Example**: Python 3.6 on some systems may randomize dict order → Persona IDs tuple differs.
- **Impact**: Determinism guarantees only valid on Python 3.7+. Older versions produce different output.
- **Mitigation**: Project requires Python 3.9+ (CIET-2.10.1 technical blueprint specifies 3.9+).
- **Detection**: Python version check at import time.
- **Severity**: VERY LOW (project enforces Python 3.9+).

**Risk 5: JSON Serialization Non-Determinism** (VERY LOW)

- **Description**: JSON encoder may produce different output if floating-point numbers are involved.
- **Example**: `json.dumps({"a": 0.1 + 0.2})` → "0.30000000000000004" (varies by Python version/implementation).
- **Impact**: Canonical hashes differ if floating-point numbers are in parameters.
- **Mitigation**: Use `json.dumps(..., sort_keys=True, separators=(",", ":"))` for canonical encoding. Avoid floats in canonical payloads.
- **Detection**: Restrict parameters to int/string/bool (no floats in test cases).
- **Severity**: VERY LOW (templates unlikely to use floats, but test to verify).

**Risk 6: Lexicographic Sorting Locale Dependency** (LOW)

- **Description**: Python `sorted()` uses locale-dependent string comparison by default. Different locales may produce different sort orders.
- **Example**: Locale EN vs FR → Accented characters sorted differently.
- **Impact**: Persona IDs tuple differs by locale → Determinism not guaranteed across locales.
- **Mitigation**: Use `sorted(..., key=lambda x: x)` which sorts by string value (locale-independent in ASCII range). Non-ASCII personas may be affected.
- **Detection**: Test with non-ASCII persona_ids in CIET-2.10.1.2.a.
- **Severity**: LOW (persona_ids use ASCII alphanumerics only, so risk is minimal).

### Integration Risks

**Risk 7: Dependency on PersonaBundleLoader** (MEDIUM)

- **Description**: Scena Engine does not depend on Persona Engine, but runtime execution may reference personas in templates.
- **Example**: Template condition "${if_analyst_persona:value1}${if_operator_persona:value2}" requires persona awareness.
- **Impact**: Templates cannot validate persona compatibility at load time. Errors discovered at runtime.
- **Mitigation**: Current schema does not support conditional expressions. Future capability.
- **Detection**: Not applicable for CIET-2.10.1.2.
- **Severity**: MEDIUM (deferred to post-2025).

**Risk 8: Dependency on ProviderBundleLoader** (MEDIUM)

- **Description**: Scena templates may reference provider capabilities, but no validation enforced.
- **Example**: Template stage requires "streaming" provider, but provider not available.
- **Impact**: Templates cannot validate provider compatibility at load time. Errors discovered at runtime.
- **Mitigation**: Current schema does not support provider requirements. Future capability.
- **Detection**: Not applicable for CIET-2.10.1.2.
- **Severity**: MEDIUM (deferred to post-2025).

**Risk 9: Cross-Engine Versioning Mismatch** (MEDIUM)

- **Description**: Scena schema x10.scena.v1 is locked until 2026-09-15. Persona/Provider schemas may evolve on different timeline.
- **Example**: Persona schema upgrades to x10.persona.v2 while Scena remains x10.scena.v1. Cross-engine compatibility breaks.
- **Impact**: Runtime behavior differs if engines have mismatched schema versions.
- **Mitigation**: All CIET-2.10.1.x tickets locked together (same expiration date 2026-09-15).
- **Detection**: Version compatibility matrix in CIET-2.10.2.
- **Severity**: MEDIUM (mitigated by coordinated lock expiration).

### Risk Mitigation Strategy

**Testing**:
- CIET-2.10.1.2.a: Discovery determinism tests (3+ loads)
- CIET-2.10.1.2.b: Schema validation tests (100% pass rate expected)
- CIET-2.10.1.2.c: Grammar parsing + rendering determinism tests
- CIET-2.10.1.2.d: Edge case and error handling tests
- CIET-2.10.2: Determinism audit trail (verify all canonical hashes)

**Documentation**:
- Technical blueprint (this document) explains design and rationale
- Session log (CIET-2.10.1.2-session-log.md) documents execution
- Manifest (scena-engine-lock-manifest.md) seals lock status

**Monitoring**:
- CIET-2.10.2 re-runs determinism tests (hash regression detection)
- CIET-2.10.5 validates multi-instance consistency

---

## 10. Architectural Commentary

### What Is Strong

**1. Deterministic Foundation**
- Explicit sorted() calls ensure deterministic ordering (no implicit dependency on dict insertion order before 3.7).
- Immutable tuple returns (persona_ids, template_ids, macro_ids) are hashable and comparable.
- All errors are typed (ScenaLibraryValidationError) and include context.
- **Strength**: Core determinism guarantee is solid and well-implemented.

**2. Clear Separation of Concerns**
- Discovery phase (globbing) is separate from parsing phase.
- Parsing phase is separate from validation phase.
- Validation phase is separate from sorting phase.
- **Strength**: Each phase is independently testable and can be reasoned about.

**3. Exhaustive Uniqueness Checking**
- Template IDs are checked for uniqueness across all libraries (not just within library).
- Macro IDs are checked for uniqueness across all libraries.
- Duplicate detection is performed at load time (fail-fast).
- **Strength**: No silent duplicates; errors are detected early.

**4. Deterministic Rendering**
- Parameter substitution uses sorted() for deterministic order.
- String conversion is deterministic (no format options).
- Placeholder validation is exhaustive (no silent fallback).
- **Strength**: Same template + same parameters → same output (guaranteed).

**5. ANTLR Integration**
- ANTLR lexer/parser are stateless (no mutable state affecting determinism).
- PEG parsing semantics are deterministic (no ambiguity).
- AST visitor pattern walks tree in deterministic order.
- **Strength**: Grammar parsing is reliable and deterministic.

### What Is Fragile

**1. String Replacement Mechanism**
- Using string.replace() for parameter substitution is fragile if parameter values contain "${".
- No escaping mechanism to handle special characters in parameter values.
- **Fragility**: Template authors must carefully choose parameter names and values.
- **Recommendation**: Implement escaped placeholder format (e.g., "$${" for literal "${") in post-2025.

**2. No Macro Composition**
- Macros cannot reference other macros (feature not implemented).
- Circular macro references cannot be detected because references don't exist.
- **Fragility**: Complex workflows must be manually composed at runtime (no library-level composition).
- **Recommendation**: Implement macro-to-macro invocation with cycle detection in post-2025.

**3. No Governance Compatibility**
- Templates do not declare governance requirements (baseline vs strict).
- Runtime cannot validate template compatibility with governance mode at load time.
- **Fragility**: Governance compliance violations discovered late (at runtime).
- **Recommendation**: Add governance_compatibility field to template schema in CIET-2.10.x.

**4. Limited Parameter Types**
- Only string, int, float, bool, dict, list are supported.
- Custom objects cannot be passed as parameters.
- **Fragility**: Complex data structures require JSON serialization (no type safety).
- **Recommendation**: Plan custom parameter type support for post-2025.

**5. No Parameter Schema Versioning**
- Parameter schema is defined inline in template.parameter_schema (no version field).
- Schema changes require manual template updates (no automated migration).
- **Fragility**: Parameter schema evolution is manual and error-prone.
- **Recommendation**: Add parameter_schema_version field to enable future schema migration.

### What Should Be Improved

**1. Performance Optimization**
- String.replace() is O(n*m) (template size × parameter count).
- For large templates with many parameters, rendering may be slow.
- **Improvement**: Implement compiled string templates (regex or custom tokenizer) for O(n) rendering.
- **Timeline**: Post-2025 (only if performance testing shows bottleneck).

**2. Error Messages**
- Error messages are descriptive but could be improved with suggestions.
- Example: "unresolved placeholders: ['param1', 'param2']" could suggest "did you mean 'parameter1'?"
- **Improvement**: Add fuzzy matching for placeholder names (suggest corrections).
- **Timeline**: Post-2025 (nice-to-have).

**3. Template Composition**
- No library-level composition of templates or macros.
- Complex workflows require runtime composition (no library-level abstraction).
- **Improvement**: Implement template inheritance (base templates + overrides).
- **Timeline**: CIET-2.10.x or post-2025.

**4. Determinism Auditing**
- No automated audit trail for determinism violations.
- Manual hash comparison required to detect regressions.
- **Improvement**: Implement determinism audit service that automatically compares canonical hashes.
- **Timeline**: CIET-2.10.2 (part of audit trail work).

**5. Cross-Engine Validation**
- No validation of template references to personas or providers.
- Templates can reference non-existent personas/providers (discovered at runtime).
- **Improvement**: Add cross-engine validation in loader (check persona/provider compatibility).
- **Timeline**: CIET-2.10.x or post-2025.

### What Should Be Deferred

**1. Macro Composition** (post-2025)
- Complex feature requiring cycle detection algorithm.
- Low priority (current templates rarely need macro-to-macro references).
- **Deferral Reason**: CIET-2.10.1.2 focuses on determinism validation, not feature expansion.

**2. Parameter Schema Versioning** (post-2025)
- Requires migration framework for parameter schema updates.
- Low priority (schema unlikely to change frequently).
- **Deferral Reason**: Current schema is locked until 2026-09-15 (no changes needed).

**3. Governance Template Validation** (CIET-2.10.x+)
- Requires templates to declare governance envelopes (baseline, strict).
- Medium priority (compliance requirement).
- **Deferral Reason**: CIET-2.10.1.2 focuses on Scena determinism, not governance integration.
- **Follow-up Ticket**: CIET-2.10.x governance validation work.

**4. Multi-Instance Template Consistency** (CIET-2.10.5)
- Verify all instances produce identical template outputs (cross-instance validation).
- Low priority (depends on CIET-2.10.1.2 completion).
- **Deferral Reason**: CIET-2.10.1.2 focuses on single-instance determinism.

**5. Template Performance Optimization** (post-2025)
- Implement compiled string templates for O(n) rendering.
- Low priority (unlikely to be performance bottleneck for current templates).
- **Deferral Reason**: Wait for performance testing results (CIET-2.10.1.2.d) before optimizing.

### Summary

**Strengths**:
- Determinism is well-implemented (sorted discovery, immutable returns, exhaustive validation).
- Architecture is clear and testable (separated concerns, linear flow).
- Error handling is robust (typed exceptions, early fail-fast).
- ANTLR integration is reliable (stateless lexer/parser, deterministic AST).

**Fragilities**:
- String replacement mechanism lacks escaping (parameter value collision risk).
- No macro composition (limited workflow abstraction).
- No governance compatibility (compliance gap).
- Limited parameter types (type safety gap).

**Improvements**:
- Performance optimization (compile templates for large templates).
- Error messages (suggest corrections for typos).
- Template composition (inheritance, abstraction).
- Determinism auditing (automated hash comparison).
- Cross-engine validation (persona/provider references).

**Deferrals**:
- All improvements deferred to post-2025 (out of CIET-2.10.1.2 scope).
- Focus CIET-2.10.1.2 on determinism validation, not feature expansion.
- Lock Scena Engine as-is (frozen until 2026-09-15).

---

## Architectural Note

The Scena Engine is a solid foundation for deterministic template rendering and macro expansion. The core design is sound: immutable templates, sorted registries, deterministic rendering logic. The main limitation is the lack of higher-level composition (macro-to-macro invocation), which forces runtime composition of complex workflows.

For CIET-2.10.1.2, the focus is correctly on determinism validation (CIET-2.10.1.2.a-d) and lock declaration (e-task). Feature expansion should be deferred to post-2025 or separate tickets.

The lock will ensure that all instances of Chorais in the wild produce identical template renderings and macro expansions, which is critical for distributed registry synchronization and multi-instance consistency validation (CIET-2.10.5).

---

## Document Metadata

- **Document Type**: Technical Blueprint
- **Document Version**: 1.0
- **Release Tranche**: CIET-2.10.x (Alpha Foundations Cooldown)
- **Release Target**: Chorais RC-Journey-1.0.0
- **Sealed**: 2026-08-21
