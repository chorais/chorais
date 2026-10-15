# Branch 0 - Task 7: Pipe Interpolators (Baseline)

Date: March 28, 2026
Status: Preamble captured, read-only baseline

## Task Purpose
Implement built-in pipe functions for interpolation expressions and provide a registry for custom pipes.

## Current State (Observed)

1. Interpolations are represented in IR as InterpolationIR with:
- reference
- format (string or none)

2. String parsing currently recognizes:
- ${reference}
- ${reference:format}
- {{reference}}

3. There is currently no dedicated pipe model in IR and no pipe evaluator in runtime interpolation paths.

4. Relevant code anchors:
- [chord/ir/types.py](chord/ir/types.py)
- [chord/ir/builder.py](chord/ir/builder.py)
- [chord/ir/validator.py](chord/ir/validator.py)
- [chord/parser/ast.py](chord/parser/ast.py)
- [chorus/execution/hook_manager.py](chorus/execution/hook_manager.py)

## Baseline Design Proposal

### 1. Pipe Expression Model
Extend interpolation representation to support a sequence of pipe invocations while preserving backward compatibility.

Proposed shape at IR layer:
- InterpolationIR.reference remains required
- InterpolationIR.format retained for compatibility
- Add InterpolationIR.pipes as ordered list

Each pipe entry should include:
- name
- optional args list (string literals for initial phase)

Behavior:
- If pipes are present, they are applied left-to-right to the resolved reference value.
- format remains legacy path and should either:
  - map to one built-in pipe alias, or
  - be treated as mutually exclusive with pipes in validator rules.

### 2. Pipe Registry
Add a runtime registry abstraction to resolve and invoke pipes.

Suggested components:
- Pipe callable protocol: function(value, args, context?) -> value
- Built-in pipe registry with deterministic set
- Custom registration API for user/extensions

Suggested location:
- [chorus/execution](chorus/execution) in a new module, for example pipe_registry.py

### 3. Built-In Pipe Set (Task 7 baseline)
Minimum useful built-ins:
- lower
- upper
- trim
- title
- replace(old,new)
- default(value_if_empty)
- join(sep) for list input

Rules:
- deterministic and side-effect free
- strict type errors with clear diagnostics

### 4. Evaluation Path
Initial integration point:
- interpolation string resolution path in runtime value conversion utilities

Near-term requirement:
- end-to-end interpolation expression should resolve, then flow through pipe chain in order.

## Suggested Delivery Workflow

1. IR and parser support
- Extend interpolation parsing to detect pipe syntax in ${... | pipe | pipe(arg)}
- Build InterpolationIR.pipes from parsed expression
- Keep ${reference} and ${reference:format} behavior intact

2. Validation and diagnostics
- Validate unknown/invalid pipe tokens at IR validation stage when possible
- Add clear error codes for malformed pipe specs

3. Runtime registry and built-ins
- Implement PipeRegistry with registration and lookup
- Register built-ins by default
- Enforce strict argument arity/type checks

4. Runtime evaluation integration
- Apply pipe chain during interpolation resolution
- Ensure deterministic ordering and error propagation

5. Tests
- unit tests for parser extraction of pipes
- unit tests for IR validation around pipes
- unit tests for registry and each built-in
- integration tests for interpolation + execution path

## Testing Matrix (Minimum)

1. Parsing and IR
- parses ${node.output | lower}
- parses ${node.output | replace("a","b") | upper}
- preserves legacy ${node.output:format}

2. Runtime behavior
- pipe chain order is left-to-right
- unknown pipe fails with explicit error
- wrong arg count/type fails with explicit error
- custom pipe can be registered and invoked

3. Integration
- interpolation with pipes in node args resolves before backend invocation
- output contract remains unchanged when no pipes are used

## Risks and Mitigations

1. Syntax ambiguity between format and pipes
- Mitigation: explicit precedence and validator rule, document migration path

2. Type coercion surprises
- Mitigation: strict built-in contracts and explicit conversion only in specific pipes

3. Backward compatibility regressions
- Mitigation: legacy interpolation tests remain and are run in full suite

## Draft Ticket Decomposition (for alignment)

- 7.1 Interpolation pipe syntax parsing and IR extension
- 7.2 PipeRegistry core and built-in pipe implementations
- 7.3 Runtime interpolation evaluation with pipe execution
- 7.4 Validation and diagnostics for pipe expressions
- 7.5 End-to-end tests for pipe interpolation in execution flow

---

## Ticket 7.1 - Pipe Function Registry

Status: Completed

### Implemented

1. New runtime registry module:
- [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py)

2. Core API:
- PipeRegistry.register(name, fn)
- PipeRegistry.get(name)
- PipeRegistry.execute(name, value, *args)
- PipeRegistry.names() for deterministic introspection

3. Built-in and custom support:
- Default built-ins seeded at initialization (lower, upper, trim)
- Custom pipes can be registered or replace existing names

4. Deterministic lookup behavior:
- Name normalization: trim + lowercase
- Stable ordering for names() and error payloads

5. Structured unknown-pipe error:
- PipeNotFoundError with fields:
  - pipe_name
  - available_pipes
  - code = "pipe.not_found"

6. Primitive contract enforcement:
- Pipes are executed through primitive input/args/output checks
- Invalid types raise PipeTypeError with structured stage/code

### Package Exports

Added to [chorus/execution/__init__.py](chorus/execution/__init__.py):
- PipeRegistry
- PipeNotFoundError
- PipeTypeError
- PipeFunction
- Primitive

### Tests Added

New test module:
- [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py)

Coverage:
- register/get/execute custom pipe
- built-in plus custom coexistence
- deterministic normalized lookup
- structured error on unknown pipe names

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry tests.unit.test_execution_engine_factory tests.unit.test_mock_execution_engine -v
Output: Ran 20 tests ... OK
```

Execution regression validation (including new 7.1 suite):
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry
Output: Ran 178 tests ... OK
```

---

## Ticket 7.2 - Built-in Pipe Functions

Status: Completed

### Implemented

Extended built-in pipes in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- upper
- lower
- trim
- replace
- json
- indent
- split
- join

### Behavioral Notes

1. Pure and deterministic
- All built-ins are pure functions (no side effects)
- `json` uses canonical output formatting (`sort_keys=True`, compact separators)

2. Type/argument handling
- `join` requires list input
- `indent` requires numeric non-negative width
- `split` rejects empty separator
- `replace` supports optional numeric count argument

3. Registry contract remains unchanged
- Built-ins and custom pipes coexist
- Deterministic lookup and structured unknown-pipe errors remain intact

### Tests Added/Updated

Updated [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py) with built-in coverage:

- `test_upper_pipe`
- `test_lower_pipe`
- `test_trim_pipe`
- `test_replace_pipe`
- `test_json_pipe_is_deterministic`
- `test_indent_pipe`
- `test_split_pipe`
- `test_join_pipe`
- `test_join_pipe_requires_list`

### Validation

Focused test run:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry -v
Output: Ran 13 tests ... OK
```

Execution regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry
Output: Ran 187 tests ... OK
```

---

## Ticket 7.3 - Integration with ValueIR Resolution

Status: Completed

### Implemented

Integrated pipe execution into interpolation resolution in [chord/ir/effective_builder.py](chord/ir/effective_builder.py):

1. Extended interpolation resolution path
- `resolve_value()` now resolves `InterpolatedStringIR` parts through a dedicated interpolation resolver.
- Pipe expressions are parsed and applied left-to-right during resolution.

2. Added pipe-chain parsing and execution helpers
- Supports `name` and `name(arg1,arg2)` pipe forms.
- Handles top-level splitting across nested parentheses and quoted strings.
- Uses runtime `PipeRegistry` for deterministic built-in execution and error handling.

3. Preserved backward compatibility for non-pipe interpolations
- Existing `${ref}` behavior remains unchanged (interpolations continue as `InterpolationIR` with resolved references).
- Full interpolation collapses to `StringIR` only when all parts resolve to concrete strings.

### Acceptance Coverage

Added tests in [tests/unit/test_ir_effective_builder.py](tests/unit/test_ir_effective_builder.py):

- `test_resolve_value_applies_single_pipe_in_interpolation`
  - `${"hello" | upper}` resolves to `StringIR("HELLO")`

- `test_resolve_value_applies_chained_pipes_in_interpolation`
  - `${"a,b,c" | split(",") | join("-")}` resolves to `StringIR("a-b-c")`

### Validation

Targeted validation:
```
.venv/bin/python -m unittest tests.unit.test_ir_effective_builder tests.unit.test_pipe_registry
Output: Ran 59 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 233 tests ... OK
```

---

## Ticket 7.4 - Regex Match Pipe

Status: Completed

### Implemented

Added `regex_match` built-in pipe in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Signature: `regex_match(value: str, pattern: str, flags: str = "") -> bool`
- Matching behavior:
  - Partial match via `re.search`
  - Full match supported through anchored patterns (for example `^...$`)
- Flags support:
  - `i` -> `re.IGNORECASE`
  - `m` -> `re.MULTILINE`
  - `s` -> `re.DOTALL`

### Structured Error Handling

Introduced `PipeRegexError` in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Raised for invalid regex patterns (`re.error`)
- Raised for invalid regex flags
- Structured fields:
  - `pipe_name`
  - `pattern`
  - `flags`
  - `details`
  - `code = "pipe.invalid_regex"`

Exported through package API in [chorus/execution/__init__.py](chorus/execution/__init__.py).

### Acceptance Coverage

Added tests in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py):

- `"Hello" | regex_match("^H") -> true`
- `"Hello" | regex_match("h", "i") -> true`
- `"abc" | regex_match("d") -> false`

Also added coverage for:

- Full-match anchored behavior (`^Hello$`)
- Multiline flag (`m`)
- Dotall flag (`s`)
- Structured invalid-regex error assertions

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry
Output: Ran 20 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 240 tests ... OK
```

---

## Ticket 7.5 - Regex Replace Pipe

Status: Completed

### Implemented

Added `regex_replace` built-in pipe in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Signature: `regex_replace(value: str, pattern: str, replacement: str, flags: str = "") -> str`
- Uses Python `re` module internally.
- Deterministic behavior through pure `re.sub` transformation.

### Capture Group Support

Replacement supports both group syntaxes:

- `$1`, `$2` style (converted internally to Python group format)
- `\1`, `\2` style (native Python replacement syntax)

### Flags Support

Reuses the regex flag mapping introduced in 7.4:

- `i` -> `re.IGNORECASE`
- `m` -> `re.MULTILINE`
- `s` -> `re.DOTALL`

### Structured Error Handling

Invalid regex patterns and invalid flags raise structured `PipeRegexError` with:

- `pipe_name`
- `pattern`
- `flags`
- `details`
- `code = "pipe.invalid_regex"`

### Acceptance Coverage

Added tests in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py):

- `"abc123" | regex_replace("[0-9]+", "###") -> "abc###"`
- `"foo_bar" | regex_replace("(foo)_(bar)", "$1-$2") -> "foo-bar"`

Also added:

- Capture groups using `\1-\2`
- Case-insensitive replacement with `i`
- Structured invalid-regex assertions for `regex_replace`

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry
Output: Ran 25 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 245 tests ... OK
```

---

## Ticket 7.6 - Regex Extract Pipe

Status: Completed

### Implemented

Added `regex_extract` built-in pipe in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Signature: `regex_extract(value: str, pattern: str, group: str | int = 0, flags: str = "") -> str | None`
- Uses Python `re` module with first-match extraction via `search`.
- Returns `None` when no match is found (non-error path).

### Group and Flags Support

1. Group index
- Supports integer group indices (`0`, `1`, `2`, ...).
- Numeric strings are normalized to indices.

2. Named groups
- Supports named capture groups (for example `"val"` with `(?P<val>...)`).

3. Flags
- Reuses shared mapping:
  - `i` -> `re.IGNORECASE`
  - `m` -> `re.MULTILINE`
  - `s` -> `re.DOTALL`

### Structured Error Handling

Added `PipeRegexGroupError` in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Raised when requested group index or group name does not exist.
- Raised when group type is invalid.
- Structured fields:
  - `pipe_name`
  - `pattern`
  - `group`
  - `flags`
  - `details`
  - `code = "pipe.invalid_regex_group"`

`PipeRegexGroupError` is exported in [chorus/execution/__init__.py](chorus/execution/__init__.py).

### Acceptance Coverage

Added tests in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py):

- `"abc123" | regex_extract("[0-9]+") -> "123"`
- `"foo=bar" | regex_extract("(?P<key>.*)=(?P<val>.*)", "val") -> "bar"`

Also added tests for:

- Group index extraction (`group=2`)
- No-match returns `None`
- Flag support (`i`)
- Missing index and missing named group structured errors

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry
Output: Ran 32 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 252 tests ... OK
```

---

## Ticket 7.7 - Regex Find-All Pipe

Status: Completed

### Implemented

Added `regex_findall` built-in pipe in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py):

- Signature: `regex_findall(value: str, pattern: str, flags: str = "") -> list[str]`
- Uses Python regex `findall` semantics to return all matches.
- Supports flags via existing shared flag mapping (`i`, `m`, `s`).

### Match Shape Behavior

1. No capture groups
- Returns a list of matched strings.

2. Single capture group
- Returns a list of captured strings.

3. Multiple capture groups
- Returns a list of tuples as produced by Python `re.findall`.

4. No matches
- Returns an empty list.

### Primitive Contract Update

To support multi-group tuple outputs from `regex_findall`, primitive checking in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py) now treats tuples as valid primitive containers when all elements are primitive.

### Acceptance Coverage

Added tests in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py):

- `"a1 b2 c3" | regex_findall("[0-9]") -> ["1", "2", "3"]`
- `"x=1 y=2" | regex_findall("([a-z])=([0-9])") -> [("x", "1"), ("y", "2")]`

Also added explicit test that `regex_findall` always returns a list (including no-match case).

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry
Output: Ran 35 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 255 tests ... OK
```

---

## Ticket 7.8 - Regex Flags Normalization Utility

Status: Completed

### Implemented

Added internal utility `parse_regex_flags(flags: str) -> int` in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py).

Behavior:

- Converts shorthand flag strings into Python regex flags.
- Supported mappings:
  - `i` -> `re.IGNORECASE`
  - `m` -> `re.MULTILINE`
  - `s` -> `re.DOTALL`
- Unknown flags raise error (`ValueError`).

### Integration

Refactored `_compile_regex(...)` in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py) to use `parse_regex_flags`.

- Parser errors are wrapped as structured `PipeRegexError` in pipe execution paths.
- Keeps external structured regex-error behavior unchanged for runtime users.

### Acceptance Coverage

Added tests in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py):

- `"i" -> re.IGNORECASE`
- `"im" -> re.IGNORECASE | re.MULTILINE`
- `"x" -> error`

### Validation

Focused validation:
```
.venv/bin/python -m unittest tests.unit.test_pipe_registry
Output: Ran 38 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder
Output: Ran 258 tests ... OK
```

---

## Reconciliation - Baseline Plan vs Delivered 7.1-7.8

Date: March 28, 2026

### 1) Suggested Delivery Workflow Reconciliation

1. IR and parser support
- Planned: dedicated parser/IR pipe model (`InterpolationIR.pipes`) from `${...|...}` syntax.
- Delivered: partial. Pipe-chain parsing is implemented in effective resolution path ([chord/ir/effective_builder.py](chord/ir/effective_builder.py)), not as a first-class IR shape in [chord/ir/types.py](chord/ir/types.py).
- Status: Partially aligned.

2. Validation and diagnostics
- Planned: IR-validator-level malformed/unknown pipe diagnostics.
- Delivered: runtime structured diagnostics for unknown pipe and regex-specific errors in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py). No dedicated IR validator rules for pipe syntax yet.
- Status: Partially aligned.

3. Runtime registry and built-ins
- Planned: deterministic registry + built-ins + custom registration.
- Delivered: fully implemented in [chorus/execution/pipe_registry.py](chorus/execution/pipe_registry.py) and exported via [chorus/execution/__init__.py](chorus/execution/__init__.py).
- Status: Fully aligned.

4. Runtime evaluation integration
- Planned: apply pipe chain during interpolation resolution.
- Delivered: implemented in [chord/ir/effective_builder.py](chord/ir/effective_builder.py) with left-to-right execution and chain support.
- Status: Fully aligned.

5. Tests
- Planned: parser extraction, IR validation, registry/built-ins, integration.
- Delivered: strong registry/built-ins/regex coverage in [tests/unit/test_pipe_registry.py](tests/unit/test_pipe_registry.py) and interpolation-resolution tests in [tests/unit/test_ir_effective_builder.py](tests/unit/test_ir_effective_builder.py). Dedicated parser extraction and IR validator pipe-rule tests are not yet present.
- Status: Mostly aligned, with parser/validator test gap.

### 2) Testing Matrix Reconciliation

1. Parsing and IR matrix
- `${node.output | lower}` and `${node.output | replace("a","b") | upper}` as parser/IR assertions: not explicitly covered by parser-layer tests.
- Legacy `${node.output:format}` preservation: behavior retained, but pipe-specific parser-layer assertions are not yet formalized.
- Status: Partially satisfied.

2. Runtime behavior matrix
- Left-to-right chain behavior: covered (7.3 acceptance and chained examples).
- Unknown pipe explicit error: covered (`PipeNotFoundError`).
- Wrong arg/type explicit error: covered across built-ins and regex errors.
- Custom pipe registration: covered.
- Status: Fully satisfied.

3. Integration matrix
- Interpolation with pipes resolves in value resolution path: covered in effective-builder tests.
- Output contract unchanged without pipes: covered indirectly by regression suite continuity.
- End-to-end node invocation with pipe-transformed interpolation as explicit dedicated scenario: not yet called out as a dedicated test case.
- Status: Mostly satisfied.

### 3) Risks and Mitigations Reconciliation

1. Syntax ambiguity (format vs pipes)
- Planned mitigation: explicit precedence + validator rule.
- Delivered: precedence behavior exists in effective resolution logic; dedicated validator rule/migration guidance still pending.
- Residual risk: malformed pipe syntax may be caught later than ideal.

2. Type coercion surprises
- Planned mitigation: strict contracts and explicit conversions.
- Delivered: strong structured errors and deterministic behavior, but many pipes intentionally coerce via `str(...)`.
- Residual risk: caller expectations for strict typing may differ for text-oriented pipes.

3. Backward compatibility regressions
- Planned mitigation: keep legacy tests and run full suite.
- Delivered: repeated focused + full regressions across all tickets; no regressions observed.
- Residual risk: low, but parser/validator formalization would further reduce ambiguity.

### 4) Draft Ticket Decomposition Reconciliation

Original draft:
- 7.1 parsing/IR extension
- 7.2 registry + built-ins
- 7.3 runtime integration
- 7.4 validation/diagnostics
- 7.5 end-to-end tests

Delivered sequence:
- 7.1 registry core
- 7.2 built-ins
- 7.3 runtime interpolation integration
- 7.4 regex_match
- 7.5 regex_replace
- 7.6 regex_extract
- 7.7 regex_findall
- 7.8 parse_regex_flags utility

Interpretation:
- The branch delivered deeper runtime capability than originally drafted (expanded regex feature set).
- Parser/IR first-class modeling and validator-stage diagnostics are the primary remaining alignment gaps versus the original workflow narrative.

---

## Follow-On Ticket Set - Gap Closure Plan

Date: March 28, 2026
Scope: Close remaining parser, IR, validator, and explicit end-to-end gaps after 7.1-7.8 runtime delivery.

### 7.9 - First-Class Pipe IR Model

Goal:
- Add explicit pipe structure to interpolation IR so pipe intent is represented before effective resolution.

Business Requirements:
- Pipe expressions should be represented as structured IR, not only inferred from string segments.

Technical Requirements:
- Extend [chord/ir/types.py](chord/ir/types.py):
  - Add `PipeCallIR` with `name: str` and `args: list[ValueIR]` or constrained scalar argument IR.
  - Add `pipes: list[PipeCallIR]` to `InterpolationIR`.
- Preserve compatibility for existing `format` field during migration.

Acceptance Criteria:
- `${node.output | lower}` yields `InterpolationIR.pipes=[PipeCallIR(name="lower", args=[])]`.
- `${node.output | replace("a","b") | upper}` yields two ordered pipe calls.
- Existing `${node.output:json}` still parses and validates without behavior change.

Suggested Tests:
- Add parser-to-IR assertions in [tests/unit/test_ir_builder.py](tests/unit/test_ir_builder.py).

### 7.10 - Parser Extraction for Pipe Syntax

Goal:
- Parse pipe chains and pipe arguments explicitly at build stage.

Business Requirements:
- Pipe syntax should be extracted deterministically from interpolation expressions, including quoted args.

Technical Requirements:
- Update parsing/build logic in [chord/ir/builder.py](chord/ir/builder.py) to populate `InterpolationIR.pipes`.
- Define precedence rules for `format` vs `pipes` and apply consistently.

Acceptance Criteria:
- Parser handles:
  - `${ref | lower}`
  - `${ref | replace("a", "b") | upper}`
  - `${ref:json}` (legacy)
- Quoted delimiters and commas in args are parsed correctly.

Suggested Tests:
- Add parser-focused pipe extraction cases in [tests/unit/test_ir_builder.py](tests/unit/test_ir_builder.py).

### 7.11 - IR Validator Rules for Pipe Expressions

Goal:
- Catch malformed pipe shapes early at IR validation time.

Business Requirements:
- Invalid pipe syntax and invalid pipe metadata should fail with explicit diagnostics.

Technical Requirements:
- Extend [chord/ir/validator.py](chord/ir/validator.py) with rules for:
  - pipe name non-empty and identifier-safe
  - argument type constraints (if initial phase limits to scalar literals)
  - format/pipes conflict policy (mutual exclusion or explicit precedence)
- Add dedicated validator error codes/messages for pipe violations.

Acceptance Criteria:
- Invalid pipe name is rejected with explicit path and message.
- Invalid arg shape is rejected with explicit path and message.
- Format-plus-pipes conflict is validated according to declared policy.

Suggested Tests:
- Add validator cases in [tests/unit/test_ir_validator.py](tests/unit/test_ir_validator.py).

### 7.12 - Effective Resolver Uses Structured Pipe IR

Goal:
- Remove string-reparse dependency in effective resolver and consume structured `InterpolationIR.pipes`.

Business Requirements:
- Runtime behavior must remain unchanged while implementation source-of-truth moves to IR model.

Technical Requirements:
- Refactor [chord/ir/effective_builder.py](chord/ir/effective_builder.py):
  - Use `InterpolationIR.pipes` directly for chain execution.
  - Keep fallback support for legacy interpolation forms during transition.

Acceptance Criteria:
- Existing 7.3-7.8 runtime behavior remains green.
- No regression in non-pipe interpolation behavior.

Suggested Tests:
- Extend [tests/unit/test_ir_effective_builder.py](tests/unit/test_ir_effective_builder.py) to assert structured-IR-driven execution path.

### 7.13 - Explicit End-to-End Pipe Interpolation Scenarios

Goal:
- Add dedicated end-to-end tests where pipe-transformed interpolation values reach node execution.

Business Requirements:
- Ensure pipeline outputs flow into backend invocation and final output contracts in real execution paths.

Technical Requirements:
- Add scenarios in [tests/unit/test_end_to_end_execution.py](tests/unit/test_end_to_end_execution.py) and/or [tests/unit/test_node_executor.py](tests/unit/test_node_executor.py):
  - node args interpolation with chained pipes
  - regex pipe usage in interpolated values
  - no-pipe legacy interpolation side-by-side

Acceptance Criteria:
- Pipe-transformed values are observable in backend/mock invocation payloads.
- Output contract remains unchanged when no pipes are used.

---

## Recommended Delivery Order

1. 7.9 - First-class IR shape
2. 7.10 - Parser extraction
3. 7.11 - Validator diagnostics
4. 7.12 - Resolver migration to structured IR
5. 7.13 - End-to-end explicit scenarios

Rationale:
- This order minimizes migration risk by establishing representation first, then validation, then execution-path refactor, then contract-level e2e confirmation.

---

## Ticket 7.9 - First-Class Pipe IR Model

Status: Completed

### Implemented

1. New IR type added in [chord/ir/types.py](chord/ir/types.py)
- `PipeCallIR` with:
  - `name: str`
  - `args: list[str]` (raw argument expressions for this phase)

2. InterpolationIR extended in [chord/ir/types.py](chord/ir/types.py)
- Added `pipes: list[PipeCallIR]` with default empty list.
- Kept `format: str | None` for backward compatibility.

3. Effective resolver compatibility wiring in [chord/ir/effective_builder.py](chord/ir/effective_builder.py)
- Resolver now preserves `pipes` when returning unresolved interpolation references.
- Resolver can consume first-class `InterpolationIR.pipes` when present before falling back to legacy expression parsing.

4. Validator structural checks in [chord/ir/validator.py](chord/ir/validator.py)
- Added shape validation for `InterpolationIR.pipes`.
- Added type checks for `PipeCallIR.name` and `PipeCallIR.args` entries.

### Tests Added/Updated

1. [tests/unit/test_ir_builder.py](tests/unit/test_ir_builder.py)
- Assert interpolation defaults include `pipes=[]` for existing interpolation forms.
- Added explicit `InterpolationIR` construction test with `PipeCallIR` entries.

2. [tests/unit/test_ir_validator.py](tests/unit/test_ir_validator.py)
- Added invalid-pipe-entry validation case.
- Added invalid-pipe-arg-type validation case.

### Validation

Targeted validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_pipe_registry
Output: Ran 160 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 334 tests ... OK
```

### Notes

- This ticket introduces first-class IR representation and structural validation only.
- Full parser extraction into `InterpolationIR.pipes` remains the next step (Ticket 7.10).

---

## Ticket 7.10 - Parser Extraction for Pipe Syntax

Status: Completed

### Steering Constraint Applied

- Implemented with zero EBNF/grammar changes.
- No parser grammar recompilation required.
- Pipe parsing is handled inside IR string interpolation processing in [chord/ir/builder.py](chord/ir/builder.py).

### Implemented

1. Parser-side pipe extraction in [chord/ir/builder.py](chord/ir/builder.py)
- Added interpolation content parsing that splits top-level `|` segments.
- Builds `InterpolationIR.pipes` as ordered `PipeCallIR` entries.
- Parses `name` and `name(arg1,arg2)` forms while preserving raw arg expressions.

2. Legacy behavior preserved
- `${ref:format}` continues to populate `InterpolationIR.format`.
- Pipe syntax takes precedence only when top-level `|` is present.
- Existing interpolation forms `${ref}` and `{{ref}}` remain supported.

### Acceptance Coverage

Added parser-focused tests in [tests/unit/test_ir_builder.py](tests/unit/test_ir_builder.py):

- `${node.output | lower}` -> one `PipeCallIR(name="lower", args=[])`
- `${node.output | replace("a","b") | upper}` -> ordered pipe list with args
- `${node.output:json}` still uses legacy `format` with `pipes=[]`

### Validation

Focused validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_validator \
  tests.unit.test_pipe_registry
Output: Ran 163 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 337 tests ... OK
```

---

## Ticket 7.11 - Validator Diagnostics and Format/Pipes Policy

Status: Completed

### Policy Adopted

Explicit precedence/conflict policy for interpolation transformation syntax:

1. If both `format` and `pipes` are present on the same interpolation -> validation error.
2. `format` remains supported as a one-shot interpolation shorthand for quick transformation.
3. `pipes` remain the composable chain syntax.

### Implemented

Added policy enforcement in [chord/ir/validator.py](chord/ir/validator.py):

- New validation issue code:
  - `value.interpolation_format_pipe_conflict`
- New rule:
  - when `InterpolationIR.format` is non-empty and `InterpolationIR.pipes` is non-empty, emit explicit conflict issue.

This catches ambiguity at validation time before effective resolution/runtime execution.

### Tests Added/Updated

Updated [tests/unit/test_ir_validator.py](tests/unit/test_ir_validator.py) with policy tests:

- format-only interpolation is allowed
- pipes-only interpolation is allowed
- format + pipes together is rejected with `value.interpolation_format_pipe_conflict`

### Validation

Focused validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_ir_validator \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_pipe_registry
Output: Ran 166 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 340 tests ... OK
```

---

## Ticket 7.12 - Effective Resolver Uses Structured Pipe IR

Status: Completed

### Implemented

Refactored interpolation extraction/resolution in [chord/ir/effective_builder.py](chord/ir/effective_builder.py):

1. Structured pipe model is now primary
- When `InterpolationIR.pipes` is present, resolver consumes those pipe calls directly.
- Resolver no longer synthesizes/backs-fills `format` from structured pipes.

2. Compatibility fallback retained
- Legacy fallback parsing paths are still available for older representations.
- Supports transition without behavior breakage.

### Format Shorthand Compatibility (Explicit Requirement)

Confirmed that one-shot `format` shorthand remains functional and preserved:

- `x:json` style still works (for example `${inputs.data:json}`)
- `mydata:yaml` style remains representationally valid and is preserved when unresolved

This aligns with policy from 7.11:
- `format` = one-shot shorthand
- `pipes` = composable chain syntax
- both together = validation error

### Tests Added/Updated

Updated [tests/unit/test_ir_effective_builder.py](tests/unit/test_ir_effective_builder.py):

- `test_resolve_value_format_shorthand_still_applies`
  - verifies format shorthand applies (`json`) when value is statically resolvable

- `test_resolve_value_format_shorthand_is_preserved_when_not_static`
  - verifies shorthand like `yaml` is preserved on unresolved interpolation

- `test_resolve_value_structured_pipes_do_not_set_format_on_unresolved`
  - verifies structured pipe path does not set `format`, preventing format/pipes conflict shape

### Validation

Focused validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator \
  tests.unit.test_pipe_registry
Output: Ran 169 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 343 tests ... OK
```

---

## Ticket 7.13 - Explicit End-to-End Pipe Interpolation Scenarios

Status: Completed

### Implemented

Added explicit end-to-end coverage to verify interpolation transformations flow into backend invocation payloads.

1. Runtime ValueIR conversion in [chorus/execution/node_executor.py](chorus/execution/node_executor.py)
- Replaced stub ValueIR conversion with concrete handling for:
  - StringIR / NumberIR / BooleanIR / NullIR
  - ListIR / MapIR
  - ReferenceIR path resolution against execution context (node outputs and memory)
  - InterpolatedStringIR interpolation rendering
  - One-shot `format` shorthand execution
  - Structured `pipes` chain execution using `PipeRegistry`

2. End-to-end interpolation payload assertions in [tests/unit/test_end_to_end_execution.py](tests/unit/test_end_to_end_execution.py)
- Added test verifying chained interpolation transform reaches backend args:
  - source emits `hello`
  - target arg uses interpolation with `upper`
  - backend receives `HELLO`

- Added test verifying format shorthand reaches backend args:
  - source emits map payload
  - target arg uses `${source.echo:json}`-style one-shot shorthand via `format="json"`
  - backend receives canonical json string

- Included explicit output-contract assertions in the new format-shorthand e2e scenario.

### Acceptance Alignment

This closes the integration gap from reconciliation:
- interpolation with pipes in node args resolves before backend invocation
- output contract remains unchanged when no pipes are used

### Validation

Focused validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_node_executor \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 192 tests ... OK
```

Execution + IR regression validation:
```
.venv/bin/python -m unittest \
  tests.unit.test_end_to_end_execution \
  tests.unit.test_execution_engine_factory \
  tests.unit.test_provider_registry \
  tests.unit.test_sync_execution_engine \
  tests.unit.test_node_executor \
  tests.unit.test_trace_context \
  tests.unit.test_execution_logging \
  tests.unit.test_signal_manager \
  tests.unit.test_hook_manager \
  tests.unit.test_memory_store \
  tests.unit.test_error_router \
  tests.unit.test_mock_execution_engine \
  tests.unit.test_pipe_registry \
  tests.unit.test_ir_effective_builder \
  tests.unit.test_ir_builder \
  tests.unit.test_ir_validator
Output: Ran 345 tests ... OK
```

