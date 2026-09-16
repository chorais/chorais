# D-24: Required CLI Integration Points

**HITL-3 Batch F Phase 3 — Architectural Analysis**  
**Status:** CLI Integration Plan (No Implementation)  
**Date:** 2026-09-08

---

## Executive Summary

Full CLI NatosEnvelope compliance requires integrating CLIOutputWrapper and new envelope types into 4 CLI modules. This document specifies every integration point with exact file locations, function signatures, and expected outputs.

---

## Part A: Chorais CLI Integration Points

### File: `chorais/cli/main.py`

**Current State:**
- Entry point: `main(argv=None) -> int`
- Argument parser: `_build_parser() -> argparse.ArgumentParser`
- Command handlers: `handle_run()`, `handle_registry()`, etc.
- Output: Plain print() statements

**Required Modifications:**

#### 1. Import Section (Top of file)

**Add imports:**
```python
from chorais.cli.cli_output_wrapper import (
    CLIOutputWrapper,
    OutputFormat,
    initialize_cli_output,
    get_cli_output,
)
from chorais.natos import NatosEnvelopeType, NatosFragment

# For new envelope types
from chorais.envelope_converters import EnvelopeConverters
```

**Complexity:** Trivial (imports only)

---

#### 2. Command Line Arguments (`_build_parser()`)

**Current structure:**
```python
def _build_parser():
    parser = argparse.ArgumentParser(...)
    subparsers = parser.add_subparsers(dest='command')
    # ... subcommand registration
    return parser
```

**Modifications Required:**

Add global `--output` flag to main parser:

```python
def _build_parser():
    parser = argparse.ArgumentParser(...)
    
    # ADD THIS BLOCK:
    parser.add_argument(
        '--output',
        choices=['text', 'json', 'yaml'],
        default=None,
        help=(
            'Output format (text/json/yaml). '
            'Precedence: --output flag > CHORAIS_OUTPUT_FORMAT env > default (text). '
            'Default: text'
        )
    )
    
    subparsers = parser.add_subparsers(dest='command')
    # ... rest of implementation
    return parser
```

**Complexity:** Low (single flag addition)

**Location:** Before subparser creation

---

#### 3. Main Function (`main()`)

**Current structure:**
```python
def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    if args.command == 'run':
        return handle_run(args)
    elif args.command == 'registry':
        return handle_registry(args)
    # ... other commands
```

**Modifications Required:**

Initialize CLIOutputWrapper at start:

```python
def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # ADD THIS BLOCK (after arg parsing, before command routing):
    output_wrapper = initialize_cli_output(
        cli_name="chorais",
        output_format=getattr(args, 'output', None)  # From --output flag
    )
    
    # Command routing (unchanged structure, but handlers updated below):
    if args.command == 'run':
        return handle_run(args)
    elif args.command == 'registry':
        return handle_registry(args)
    # ... other commands
```

**Complexity:** Low (initialization block)

**Location:** Immediately after `parser.parse_args()`

---

#### 4. Command Handlers (All)

**Pattern for each handler:**

**Before (current):**
```python
def handle_run(args):
    try:
        result = execute_chord_file(args.path)
        print(json.dumps(result))  # Raw output
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
```

**After (with wrapper):**
```python
def handle_run(args):
    wrapper = get_cli_output()  # Get initialized wrapper
    try:
        result = execute_chord_file(args.path)
        wrapper.print_success(
            data=result,
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            execution_id=result.get('execution_id', f'chorais-run-{id(result):x}')
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e),
            error_details={"path": args.path}
        )
        return 1
```

**Handlers to Update (16 total):**

| Handler | Envelope Type | Converter | Location |
|---------|---------------|-----------|----------|
| `handle_run` | output.json | EnvelopeConverters.runtime_success | Main execution |
| `handle_exec_scena` | output.json | EnvelopeConverters.runtime_success | Scena execution |
| `handle_debug` | output.json | EnvelopeConverters.output_json | Debug UI |
| `handle_trace` | language.trace | EnvelopeConverters.language_trace | Trace inspection |
| `handle_profile` | output.profiling | EnvelopeConverters.output_profiling | Performance data |
| `handle_registry` | registry.inspection | EnvelopeConverters (registry) | Registry list |
| `handle_governance` | output.governance | EnvelopeConverters.output_governance | Governance policies |
| `handle_presence` | output.presence | EnvelopeConverters.output_presence | Mesh presence |
| `handle_workspace_list` | output.workspace | EnvelopeConverters.output_workspace | Workspace info |
| `handle_workspace_validate` | output.workspace | EnvelopeConverters.output_workspace | Validation results |
| `handle_workspace_overlays` | output.workspace | EnvelopeConverters.output_workspace | Overlay info |
| `handle_replay` | runtime.replay | EnvelopeConverters.runtime_replay | Replay verification |
| `handle_determinism` | output.determinism_check | EnvelopeConverters.output_determinism_check | Determinism check |
| `handle_lineage` | output.lineage | EnvelopeConverters.output_lineage | Lineage graph |
| `handle_cognition_run` | output.json | EnvelopeConverters.output_json | Cognition result |
| Error paths | runtime.error | EnvelopeConverters.runtime_error | All handlers |

**Complexity:** High (14 handlers × 10 lines each = 140 lines)

**Pattern for all handlers:**
1. Get wrapper: `wrapper = get_cli_output()`
2. Try-except block wrapping
3. Success: `wrapper.print_success(data=..., envelope_type=..., execution_id=...)`
4. Error: `wrapper.print_error(error_type=..., error_message=..., error_details=...)`

---

#### 5. Error Handling (Global)

**Add exception handler wrapper:**

```python
def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    output_wrapper = initialize_cli_output(
        cli_name="chorais",
        output_format=getattr(args, 'output', None)
    )
    
    try:
        if args.command == 'run':
            return handle_run(args)
        # ... other commands
        else:
            output_wrapper.print_error(
                error_type="UnknownCommand",
                error_message=f"Unknown command: {args.command}",
            )
            return 1
    except KeyboardInterrupt:
        output_wrapper.print_error(
            error_type="InterruptedError",
            error_message="Interrupted by user",
        )
        return 130
    except Exception as e:
        output_wrapper.print_error(
            error_type="InternalError",
            error_message="Unexpected error",
            error_details={"exception": str(e)}
        )
        return 1
```

**Complexity:** Medium (error handling)

---

### Chorais CLI Summary

| Component | Modifications | Complexity | LOC |
|-----------|----------------|-----------|-----|
| Imports | Add CLIOutputWrapper imports | Low | 5 |
| Arguments | Add --output flag | Low | 10 |
| main() | Initialize wrapper | Low | 5 |
| Handlers | Update all 16 handlers | High | 140 |
| Error handling | Add global exception handler | Medium | 20 |
| **Total Chorais** | **5 areas** | **High** | **180** |

---

## Part B: Sutarti CLI Integration Points

### File: `sutarti/cli/main.py`

**Current State:**
- Entry point: `main(argv=None) -> int`
- Already has `--output` flag support (needs alignment)
- Command handlers: `start()`, `stop()`, `exec()`, etc.

**Required Modifications:**

#### 1. Align Existing --output Flag

**Current (likely):**
```python
parser.add_argument(
    '--output',
    choices=['text', 'json'],  # Might not have 'yaml'
    # ...
)
```

**Required change:**
```python
parser.add_argument(
    '--output',
    choices=['text', 'json', 'yaml'],  # Add 'yaml'
    default=None,
    help='Output format (text/json/yaml). Respects CHORAIS_OUTPUT_FORMAT env.'
)
```

**Complexity:** Low (flag update)

---

#### 2. Import CLIOutputWrapper

**Same imports as Chorais:**
```python
from chorais.cli.cli_output_wrapper import (
    CLIOutputWrapper,
    initialize_cli_output,
    get_cli_output,
)
```

**Complexity:** Low

---

#### 3. Initialize Wrapper in main()

**Same pattern as Chorais:**
```python
def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    output_wrapper = initialize_cli_output(
        cli_name="sutarti",
        output_format=getattr(args, 'output', None)
    )
    # ... rest
```

**Complexity:** Low

---

#### 4. Update 8 Handlers

| Handler | Envelope Type | Location |
|---------|---------------|----------|
| `handle_start` | runtime.success / runtime.error | Server start |
| `handle_stop` | (no output) | Control only |
| `handle_exec` | runtime.success / runtime.error | Remote execution |
| `handle_registry` | registry.inspection | Registry ops |
| `handle_cluster` | output.cluster | Cluster info |
| `handle_observe` | message.event (streaming) | Event stream |
| `handle_health` | runtime.success / runtime.error | Health check |
| `handle_status` | output.runtime_status | Runtime status |

**All use same pattern:** `wrapper.print_success()` / `wrapper.print_error()`

**Complexity:** High (8 handlers × 10 lines = 80 lines)

---

#### 5. Streaming Support for observe

**Special case: JSON-Lines output**

```python
def handle_observe(args):
    wrapper = get_cli_output()
    try:
        events = observe_events(filter=args.filter)
        
        for i, event in enumerate(events):
            # Create individual event envelope
            event_envelope = EnvelopeConverters.message_event(
                execution_id="sutarti-observe-001",
                event_type=event['type'],
                event_data=event,
                sequence_number=i,
                timestamp=event.get('timestamp')
            )
            
            # Output as JSON-Lines (one envelope per line)
            print(json.dumps(event_envelope.to_dict(), sort_keys=True))
        
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e)
        )
        return 1
```

**Complexity:** High (streaming pattern)

---

### Sutarti CLI Summary

| Component | Modifications | Complexity | LOC |
|-----------|----------------|-----------|-----|
| Arguments | Align --output flag | Low | 5 |
| Imports | Add CLIOutputWrapper | Low | 5 |
| main() | Initialize wrapper | Low | 5 |
| Handlers | Update 8 handlers | High | 80 |
| Streaming | JSON-Lines for observe | High | 20 |
| **Total Sutarti** | **5 areas** | **High** | **115** |

---

## Part C: Chord CLI Integration Points

### File: `chord/cli.py`

**Current State:**
- Entry point: `main()` or CLI command
- Already has `--output` flag (needs alignment)
- Commands: run, test, visualise, explain, inspect

**Required Modifications:**

#### 1. Align --output Flag

**Same as Sutarti — add 'yaml' if not present**

**Complexity:** Low

---

#### 2. Import CLIOutputWrapper

**Same imports pattern**

**Complexity:** Low

---

#### 3. Initialize Wrapper

**Same pattern**

**Complexity:** Low

---

#### 4. Update 5 Handlers

| Handler | Envelope Type | Special Notes |
|---------|---------------|---------------|
| `cmd_run` | runtime.success / runtime.error | Standard |
| `cmd_test` | output.test_results | New type |
| `cmd_visualise` | output.diagram | Large output handling |
| `cmd_explain` | language.explain | Standard |
| `cmd_inspect` | language.ir_dump | Large IR output |

**Complexity:** High (5 handlers with special cases)

---

#### 5. Diagram Large Output Handling

**Special case: visualise can produce large Mermaid/SVG**

```python
def cmd_visualise(args):
    wrapper = get_cli_output()
    try:
        diagram_content = generate_diagram(args.path, type=args.type)
        
        # Use Abyss for large diagrams
        abyss = FileAbyss()  # Or get from context
        
        envelope = EnvelopeConverters.output_diagram(
            execution_id=f"chord-visualise-{args.path}",
            diagram_type=args.type,
            format=args.format or "mermaid",
            content=diagram_content,
            abyss=abyss
        )
        
        wrapper.print_success(
            data=envelope.payload,
            envelope_type=NatosEnvelopeType.OUTPUT_DIAGRAM,
            execution_id=envelope.id
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e)
        )
        return 1
```

**Complexity:** High (Abyss integration)

---

#### 6. IR Large Output Handling

**Special case: inspect effective-ir can produce large IR**

```python
def cmd_inspect(args):
    wrapper = get_cli_output()
    try:
        if args.artifact == 'ir':
            ir_content = extract_ir(args.path)
        elif args.artifact == 'effective-ir':
            ir_content = extract_effective_ir(args.path)
        
        # Use converter for large IR
        abyss = FileAbyss()
        # Note: May need to extend EnvelopeConverters with output_ir()
        # For now, use output_json wrapper:
        
        wrapper.print_success(
            data={
                "ir": ir_content if len(str(ir_content)) < 1_000_000 else None,
                "ir_ref": f"abyss://ir-{hash(ir_content)}"
            },
            envelope_type=NatosEnvelopeType.LANGUAGE_IR_DUMP,
            execution_id=f"chord-inspect-{args.artifact}"
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e)
        )
        return 1
```

**Complexity:** High (Abyss integration + large payload)

---

### Chord CLI Summary

| Component | Modifications | Complexity | LOC |
|-----------|----------------|-----------|-----|
| Arguments | Align --output flag | Low | 5 |
| Imports | Add CLIOutputWrapper | Low | 5 |
| main() | Initialize wrapper | Low | 5 |
| Handlers | Update 5 handlers | High | 60 |
| Diagram output | Abyss integration | High | 25 |
| IR output | Abyss integration | High | 25 |
| **Total Chord** | **6 areas** | **High** | **125** |

---

## Part D: Cognition CLI Integration Points

### File: `chorais/cli/cognition_integration.py` (NEW)

**Currently created in Phase 2 with stubs**

**Required Modifications:**

#### 1. Envelope Converter Imports

```python
from chorais.envelope_converters import EnvelopeConverters
from chorais.natos import NatosEnvelopeType, NatosFragment
```

**Complexity:** Low

---

#### 2. Update 5 Command Handlers

Replace stub implementations with real converter calls:

**Before (stub):**
```python
def handle_cognition_run(args, wrapper):
    result = {
        "query": args.query,
        "status": "executed",
        "result": "Cognition query execution placeholder"
    }
    wrapper.print_success(data=result)
    return 0
```

**After (real implementation):**
```python
def handle_cognition_run(args, wrapper):
    try:
        # Get Cognition runtime
        runtime = _get_cognition_runtime()
        
        # Execute query
        result = runtime.execute(
            query=args.query,
            personas=args.persona or ["analyst@1.0"],
            provider=args.provider
        )
        
        # Create envelope
        wrapper.print_success(
            data=result['response'],
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            execution_id=result.get('execution_id')
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e),
            error_details={"query": args.query}
        )
        return 1
```

**Complexity:** Medium (5 handlers)

---

#### 3. Envelope Type Mapping

**Ensure each command uses correct envelope type:**

| Command | Envelope Type |
|---------|---------------|
| run | output.json |
| explain | language.explain |
| inspect | registry.inspection |
| trace | language.trace |
| replay | runtime.replay |

**Complexity:** Low (documentation/verification)

---

### Cognition CLI Summary

| Component | Modifications | Complexity | LOC |
|-----------|----------------|-----------|-----|
| Imports | Add converter imports | Low | 5 |
| run handler | Real implementation | Medium | 20 |
| explain handler | Real implementation | Medium | 20 |
| inspect handler | Real implementation | Medium | 20 |
| trace handler | Real implementation | Medium | 20 |
| replay handler | Real implementation | Medium | 20 |
| **Total Cognition** | **6 areas** | **Medium** | **105** |

---

## Part E: Common Integration Patterns

### Pattern 1: Success Handler

```python
def handle_command(args):
    wrapper = get_cli_output()
    try:
        result = execute_command(args)
        wrapper.print_success(
            data=result,
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,  # Or appropriate type
            execution_id=result.get('execution_id')
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e),
            error_details={"args": str(args)}
        )
        return 1
```

---

### Pattern 2: Large Output with Abyss

```python
def handle_large_command(args):
    wrapper = get_cli_output()
    abyss = FileAbyss()
    try:
        large_content = generate_large_content(args)
        
        envelope = EnvelopeConverters.output_type(
            execution_id="cmd-id",
            content=large_content,
            abyss=abyss
        )
        
        wrapper.print_success(
            data=envelope.payload,
            envelope_type=envelope.envelope_type,
            execution_id=envelope.id,
            abyss_ref=envelope.abyss_ref
        )
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

---

### Pattern 3: Streaming Output

```python
def handle_streaming_command(args):
    wrapper = get_cli_output()
    try:
        for i, event in enumerate(stream_events(args)):
            envelope = EnvelopeConverters.message_event(
                execution_id="stream-id",
                event_type=event['type'],
                event_data=event,
                sequence_number=i
            )
            # Output as JSON-Lines
            print(json.dumps(envelope.to_dict(), sort_keys=True))
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

---

## Part F: Integration Checklist

### Pre-Implementation

- [ ] Review existing CLI code for each tool
- [ ] Identify all print() statements to replace
- [ ] Map existing output to envelope types
- [ ] Identify large output paths (need Abyss)
- [ ] Identify streaming commands
- [ ] Plan Abyss instance availability

### Implementation (Per CLI)

**Chorais:**
- [ ] Add imports
- [ ] Add --output flag
- [ ] Initialize wrapper in main()
- [ ] Update 16 handlers
- [ ] Add error handler
- [ ] Test 16 commands

**Sutarti:**
- [ ] Align --output flag
- [ ] Add imports
- [ ] Initialize wrapper
- [ ] Update 8 handlers
- [ ] Special handle observe streaming
- [ ] Test 8 commands

**Chord:**
- [ ] Align --output flag
- [ ] Add imports
- [ ] Initialize wrapper
- [ ] Update 5 handlers
- [ ] Abyss integration for visualise
- [ ] Abyss integration for inspect
- [ ] Test 5 commands

**Cognition:**
- [ ] Add converter imports
- [ ] Implement 5 handlers (replace stubs)
- [ ] Verify envelope types
- [ ] Test 5 commands

### Post-Implementation

- [ ] Run full test suite
- [ ] Run audit harness
- [ ] Verify 100% NatosEnvelope compliance
- [ ] Performance profiling
- [ ] Large output handling verification

---

## Integration Impact Assessment

### Code Changes Required

| CLI | Handlers | New Code | Modified Code | Total LOC |
|-----|----------|----------|---------------|-----------|
| Chorais | 16 | 20 | 160 | 180 |
| Sutarti | 8 | 15 | 100 | 115 |
| Chord | 5 | 15 | 110 | 125 |
| Cognition | 5 | 15 | 90 | 105 |
| **Total** | **34** | **65** | **460** | **525** |

### Estimated Effort

- **Chorais CLI:** 6-8 hours (16 handlers, no special cases)
- **Sutarti CLI:** 4-6 hours (8 handlers, streaming)
- **Chord CLI:** 6-8 hours (5 handlers, Abyss integration)
- **Cognition CLI:** 3-4 hours (5 handlers, mostly replacing stubs)

**Total:** 20-26 hours implementation

### Testing Effort

- Unit tests: 40-50 tests (1 per command type)
- Integration tests: 10-15 tests (format combinations)
- Compliance audit: 2-3 hours

**Total:** 15-20 hours testing

---

## Risk Mitigation

### Risks

1. **Breaking existing CLI contracts** → Mitigated: Envelope wrapping is additive, raw data still in payload
2. **Large output handling** → Mitigated: Abyss integration tested separately
3. **Streaming output performance** → Mitigated: JSON-Lines format is minimal overhead
4. **Environment variable conflicts** → Mitigated: CHORAIS_OUTPUT_FORMAT is new

### Rollback Strategy

- Keep CLIOutputWrapper in separate module
- All handlers wrapped in try-catch
- Graceful fallback to text output if wrapper fails
- Version bump after integration

---

## Summary

Full CLI NatosEnvelope integration requires:

1. **525 lines of new/modified code**
2. **35-45 hours total effort** (implementation + testing)
3. **No breaking changes** (additive wrappers)
4. **4 CLI modules** modified
5. **34 command handlers** updated
6. **100% determinism** maintained

**Ready for Phase 4 implementation planning.**

---

**End of D-24: Required CLI Integration Points**
