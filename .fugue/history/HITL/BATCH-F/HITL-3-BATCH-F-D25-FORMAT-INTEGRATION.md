# D-25: CHORAIS_OUTPUT_FORMAT Integration Points

**HITL-3 Batch F Phase 3 — Architectural Analysis**  
**Status:** Format Integration Plan (No Implementation)  
**Date:** 2026-09-08

---

## Executive Summary

`CHORAIS_OUTPUT_FORMAT` environment variable requires integration points across:

- **CLIOutputWrapper** — Format resolution and application
- **Text formatter registry** — Type-specific pretty-printing
- **Each CLI main()** — Format flag parsing and initialization
- **All command handlers** — Format-aware output

Total integration points: **40-50 locations**

---

## Part A: Environment Variable Specification

### Variable Name
`CHORAIS_OUTPUT_FORMAT`

### Valid Values
- `text` — Human-readable pretty-print
- `json` — Canonical JSON (sorted keys)
- `yaml` — YAML format (fallback to JSON)

### Precedence Chain
```
CLI --output flag (highest)
    ↓
CHORAIS_OUTPUT_FORMAT env var
    ↓
CLI default format (lowest)
```

### Per-CLI Defaults

| CLI | Default Format | Rationale |
|-----|-----------------|-----------|
| chorais | text | Human-friendly CLI |
| sutarti | text | Human-friendly CLI |
| chord | text | Human-friendly CLI |
| cognition | json | API-friendly results |

### Case Handling
- Environment variable **case-insensitive**: `text`, `TEXT`, `Text` all valid
- Invalid values → default to `text`

### Precedence Implementation

```python
def _resolve_format(cli_format: Optional[str], default_format: str) -> OutputFormat:
    """Resolve output format with precedence."""
    # 1. CLI flag (highest priority)
    if cli_format:
        try:
            return OutputFormat(cli_format.lower())
        except ValueError:
            pass  # Fall through to env var
    
    # 2. Environment variable
    env_format = os.environ.get("CHORAIS_OUTPUT_FORMAT", "").lower()
    if env_format:
        try:
            return OutputFormat(env_format)
        except ValueError:
            pass  # Fall through to default
    
    # 3. Default (lowest priority)
    return OutputFormat(default_format)
```

---

## Part B: CLIOutputWrapper Integration Points

### File: `chorais/cli/cli_output_wrapper.py`

#### 1. OutputFormat Enum

```python
from enum import Enum

class OutputFormat(str, Enum):
    """Supported output formats."""
    TEXT = "text"
    JSON = "json"
    YAML = "yaml"
    
    def __str__(self) -> str:
        """String representation for env var matching."""
        return self.value
```

**Location:** Top of module

**Complexity:** Trivial (enum definition)

---

#### 2. CLIOutputWrapper.__init__()

**Current:**
```python
def __init__(self, cli_name: str, output_format: Optional[str] = None):
    self.cli_name = cli_name
    self.output_format = self._resolve_format(output_format)
```

**Add format resolution logic:**
```python
def __init__(self, cli_name: str, output_format: Optional[str] = None):
    self.cli_name = cli_name
    self.output_format = self._resolve_format(
        cli_format=output_format,
        default_format=self._get_cli_default(cli_name)
    )

def _get_cli_default(self, cli_name: str) -> str:
    """Get default output format for CLI."""
    # Map CLI names to defaults
    defaults = {
        "chorais": "text",
        "sutarti": "text",
        "chord": "text",
        "cognition": "json"
    }
    return defaults.get(cli_name, "text")

def _resolve_format(
    self,
    cli_format: Optional[str],
    default_format: str
) -> OutputFormat:
    """Resolve format with precedence chain."""
    # 1. CLI flag
    if cli_format:
        try:
            return OutputFormat(cli_format.lower())
        except ValueError:
            logger.warning(f"Invalid format: {cli_format}, using default")
    
    # 2. Environment variable
    env_format = os.environ.get("CHORAIS_OUTPUT_FORMAT", "").lower()
    if env_format:
        try:
            return OutputFormat(env_format)
        except ValueError:
            logger.warning(f"Invalid CHORAIS_OUTPUT_FORMAT: {env_format}, using default")
    
    # 3. Default
    return OutputFormat(default_format)
```

**Location:** Constructor and helper methods

**Complexity:** Medium (precedence logic)

---

#### 3. Format Application Methods

**print_success():**
```python
def print_success(
    self,
    data: Dict[str, Any],
    envelope_type: NatosEnvelopeType = NatosEnvelopeType.OUTPUT_JSON,
    execution_id: str = None,
    fragments: Dict[str, NatosFragment] = None,
    file = sys.stdout
) -> str:
    """Output success envelope in selected format."""
    envelope = self._create_envelope(
        data=data,
        envelope_type=envelope_type,
        execution_id=execution_id,
        fragments=fragments
    )
    
    # Format based on output_format
    formatted_output = self._format_envelope(envelope)
    
    print(formatted_output, file=file)
    return formatted_output
```

**print_error():**
```python
def print_error(
    self,
    error_type: str,
    error_message: str,
    error_details: Dict[str, Any] = None,
    execution_id: str = None,
    file = sys.stderr
) -> str:
    """Output error envelope in selected format."""
    envelope = self._create_error_envelope(
        error_type=error_type,
        error_message=error_message,
        error_details=error_details,
        execution_id=execution_id
    )
    
    formatted_output = self._format_envelope(envelope)
    
    print(formatted_output, file=file)
    return formatted_output
```

**print_text():**
```python
def print_text(
    self,
    text: str,
    execution_id: str = None,
    file = sys.stdout
) -> str:
    """Output text wrapped in envelope."""
    envelope = NatosEnvelope(
        envelope_kind=NatosEnvelopeKind.OUTPUT,
        envelope_type=NatosEnvelopeType.OUTPUT_TEXT,
        payload={"text": text},
        execution_id=execution_id
    )
    
    formatted_output = self._format_envelope(envelope)
    
    print(formatted_output, file=file)
    return formatted_output
```

**Complexity:** Medium (applies format selection)

---

#### 4. _format_envelope() Method

**Core formatting dispatcher:**
```python
def _format_envelope(self, envelope: NatosEnvelope) -> str:
    """Format envelope according to output_format."""
    if self.output_format == OutputFormat.JSON:
        return self._to_json(envelope)
    elif self.output_format == OutputFormat.YAML:
        return self._to_yaml(envelope)
    else:  # TEXT (default)
        return self._to_text(envelope)

def _to_json(self, envelope: NatosEnvelope) -> str:
    """Convert envelope to canonical JSON."""
    envelope_dict = envelope.to_dict()
    # Ensure all keys sorted recursively
    return json.dumps(
        self._sort_dict_recursively(envelope_dict),
        sort_keys=True,
        indent=2
    )

def _to_yaml(self, envelope: NatosEnvelope) -> str:
    """Convert envelope to YAML."""
    try:
        import yaml
        envelope_dict = envelope.to_dict()
        return yaml.dump(
            self._sort_dict_recursively(envelope_dict),
            default_flow_style=False,
            sort_keys=True
        )
    except ImportError:
        logger.warning("YAML library not available, falling back to JSON")
        return self._to_json(envelope)

def _to_text(self, envelope: NatosEnvelope) -> str:
    """Convert envelope to human-readable text."""
    # Dispatch to type-specific formatter
    formatter_func = TextFormatterRegistry.get(envelope.envelope_type)
    return formatter_func(envelope)

def _sort_dict_recursively(self, obj: Any) -> Any:
    """Recursively sort all dict keys."""
    if isinstance(obj, dict):
        return {k: self._sort_dict_recursively(obj[k]) for k in sorted(obj.keys())}
    elif isinstance(obj, list):
        return [self._sort_dict_recursively(item) for item in obj]
    else:
        return obj
```

**Complexity:** High (recursive sorting, multiple formats)

---

## Part C: Text Formatter Registry Integration

### File: `chorais/cli/cli_output_wrapper.py` (Text Formatters)

#### 1. TextFormatterRegistry Class

```python
class TextFormatterRegistry:
    """Registry of text formatters for envelope types."""
    
    _formatters: Dict[str, Callable[[NatosEnvelope], str]] = {}
    
    @classmethod
    def register(cls, envelope_type: str, formatter: Callable):
        """Register formatter for envelope type."""
        cls._formatters[envelope_type] = formatter
    
    @classmethod
    def get(cls, envelope_type: NatosEnvelopeType) -> Callable:
        """Get formatter for envelope type."""
        formatter = cls._formatters.get(
            envelope_type.value,
            cls._default_formatter
        )
        return formatter
    
    @staticmethod
    def _default_formatter(envelope: NatosEnvelope) -> str:
        """Default formatter: JSON pretty-print."""
        return json.dumps(envelope.to_dict(), indent=2, sort_keys=True)
```

**Location:** Text formatter module section

**Complexity:** Low (registry pattern)

---

#### 2. Type-Specific Formatters (18 total)

**Each formatter must:**
1. Extract relevant fields from envelope
2. Pretty-print in human-readable format
3. Include metadata
4. Handle large outputs gracefully

**Formatter registrations:**

```python
# Register all formatters
TextFormatterRegistry.register("runtime.success", format_runtime_success)
TextFormatterRegistry.register("runtime.error", format_runtime_error)
TextFormatterRegistry.register("runtime.replay", format_runtime_replay)
TextFormatterRegistry.register("output.json", format_output_json)
TextFormatterRegistry.register("output.text", format_output_text)
TextFormatterRegistry.register("output.profiling", format_output_profiling)
TextFormatterRegistry.register("output.governance", format_output_governance)
TextFormatterRegistry.register("output.presence", format_output_presence)
TextFormatterRegistry.register("output.workspace", format_output_workspace)
TextFormatterRegistry.register("output.cluster", format_output_cluster)
TextFormatterRegistry.register("output.determinism_check", format_output_determinism)
TextFormatterRegistry.register("output.lineage", format_output_lineage)
TextFormatterRegistry.register("output.test_results", format_output_test_results)
TextFormatterRegistry.register("output.diagram", format_output_diagram)
TextFormatterRegistry.register("output.runtime_status", format_output_status)
TextFormatterRegistry.register("language.explain", format_language_explain)
TextFormatterRegistry.register("language.trace", format_language_trace)
TextFormatterRegistry.register("language.ir_dump", format_language_ir_dump)
TextFormatterRegistry.register("registry.inspection", format_registry_inspection)
```

---

#### 3. Example Formatter Implementations

**Format 1: Runtime Success**
```python
def format_runtime_success(envelope: NatosEnvelope) -> str:
    """Format runtime.success envelope."""
    payload = envelope.payload
    lines = [
        f"✓ Execution Successful",
        f"ID: {envelope.id[:8]}...",
        f"Time: {envelope.created_at.isoformat()}",
    ]
    
    if payload.get('execution_time_ms'):
        lines.append(f"Duration: {payload['execution_time_ms']}ms")
    
    if payload.get('result'):
        lines.append("")
        lines.append("Result:")
        result_str = json.dumps(payload['result'], indent=2)
        for line in result_str.split('\n'):
            lines.append(f"  {line}")
    
    return "\n".join(lines)
```

**Format 2: Output Profiling**
```python
def format_output_profiling(envelope: NatosEnvelope) -> str:
    """Format output.profiling envelope."""
    payload = envelope.payload
    lines = [
        "📊 Performance Profile",
        f"Total Time: {payload['total_time_ms']}ms",
        f"Iterations: {payload['iterations']}",
        "",
        "Timing Breakdown:",
    ]
    
    for phase, time in sorted(payload['timing_breakdown'].items()):
        percent = (time / payload['total_time_ms']) * 100
        lines.append(f"  {phase:15} {time:8.1f}ms ({percent:5.1f}%)")
    
    lines.extend([
        "",
        f"Memory Peak: {payload['memory_peak_bytes'] / (1024*1024):.1f}MB",
        f"Memory Avg:  {payload['memory_avg_bytes'] / (1024*1024):.1f}MB",
    ])
    
    return "\n".join(lines)
```

**Format 3: Test Results**
```python
def format_output_test_results(envelope: NatosEnvelope) -> str:
    """Format output.test_results envelope."""
    payload = envelope.payload
    lines = [
        "🧪 Test Results",
        f"Suite: {payload['test_suite']}",
        "",
        f"Total:   {payload['total']}",
        f"Passed:  {payload['passed']:3} {'✓' * int(payload['passed']/5)}",
        f"Failed:  {payload['failed']:3} {'✗' * int(payload['failed']/5)}",
        f"Skipped: {payload['skipped']:3}",
    ]
    
    if payload.get('coverage'):
        lines.extend([
            "",
            "Coverage:",
            f"  Line:   {payload['coverage'].get('line_coverage_percent', 0):.1f}%",
            f"  Branch: {payload['coverage'].get('branch_coverage_percent', 0):.1f}%",
        ])
    
    return "\n".join(lines)
```

**Format 4: Cluster Status**
```python
def format_output_cluster(envelope: NatosEnvelope) -> str:
    """Format output.cluster envelope."""
    payload = envelope.payload
    lines = [
        f"🖥️  Cluster: {payload['cluster_id']}",
        "",
        "Nodes:",
    ]
    
    for node in payload.get('nodes', []):
        status_icon = '✓' if node['status'] == 'healthy' else '✗'
        lines.append(
            f"  {status_icon} {node['node_id']:15} "
            f"CPU: {node.get('cpu_percent', 0):5.1f}% "
            f"MEM: {node.get('memory_percent', 0):5.1f}%"
        )
    
    return "\n".join(lines)
```

**Complexity:** High (18 formatters × 20 lines average = 360 lines)

---

## Part D: CLI Integration Points

### Chorais CLI (`chorais/cli/main.py`)

#### 1. Argument Parser

```python
def _build_parser():
    parser = argparse.ArgumentParser(
        description='Chorais CLI - Chord runtime execution'
    )
    
    # Global --output flag
    parser.add_argument(
        '--output',
        choices=['text', 'json', 'yaml'],
        default=None,
        metavar='FORMAT',
        help=(
            'Output format (text/json/yaml). '
            'Precedence: --output > CHORAIS_OUTPUT_FORMAT env > default (text). '
            'Example: chorais run program.chord --output json'
        )
    )
    
    # ... rest of parser
    return parser
```

**Complexity:** Low

---

#### 2. Main Function

```python
def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # Initialize output wrapper with CLI default
    output_wrapper = initialize_cli_output(
        cli_name="chorais",
        output_format=getattr(args, 'output', None)  # CLI flag passed here
    )
    # Wrapper will apply precedence internally
```

**Complexity:** Low

---

#### 3. Handler Usage Example

```python
def handle_profile(args):
    wrapper = get_cli_output()  # Get wrapper with resolved format
    try:
        profile_data = profile_execution(args.path)
        
        # Call prints in resolved format
        wrapper.print_success(
            data=profile_data,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            execution_id=f"profile-{args.path}"
        )
        # CLIOutputWrapper._format_envelope() applies the format here
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

**How it works:**
1. `wrapper = get_cli_output()` → Retrieves singleton with resolved format
2. `wrapper.print_success(...)` → Calls `_format_envelope(envelope)`
3. `_format_envelope()` checks `self.output_format` and calls appropriate formatter
4. For `text`: dispatches to `TextFormatterRegistry.get(envelope_type)`
5. For `json`: returns canonical JSON
6. For `yaml`: returns YAML or JSON fallback

**Complexity:** Zero for handlers (wrapper handles formatting)

---

### Sutarti CLI (`sutarti/cli/main.py`)

#### Integration Points (Same as Chorais)

1. **Align --output flag** — Add 'yaml' if missing
2. **Wrapper initialization** — Same `initialize_cli_output()` call
3. **Handler usage** — Same pattern

**Special case: observe streaming**

```python
def handle_observe(args):
    wrapper = get_cli_output()
    try:
        for i, event in enumerate(observe_events(args.filter)):
            # For streaming, output one envelope per line (JSON-Lines format)
            event_envelope = EnvelopeConverters.message_event(
                execution_id="observe-001",
                event_type=event['type'],
                event_data=event,
                sequence_number=i
            )
            
            # Always use JSON-Lines format for streaming
            if wrapper.output_format == OutputFormat.JSON:
                print(json.dumps(event_envelope.to_dict(), sort_keys=True))
            elif wrapper.output_format == OutputFormat.YAML:
                print(json.dumps(event_envelope.to_dict(), sort_keys=True))  # YAML unsupported for streaming
            else:  # TEXT
                print(json.dumps(event_envelope.to_dict(), sort_keys=True))  # One envelope per line
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

**Complexity:** Low (streaming inherently JSON-Lines)

---

### Chord CLI (`chord/cli.py`)

#### Integration Points

1. **Align --output flag**
2. **Wrapper initialization**
3. **Handler usage**

**Special case: visualise**

```python
def cmd_visualise(args):
    wrapper = get_cli_output()
    try:
        diagram = generate_diagram(args.path, type=args.type)
        
        # Special handling: visualise can output Mermaid or SVG
        # For text format: output Mermaid source
        # For JSON/YAML: output reference if large
        
        wrapper.print_success(
            data={
                "diagram": diagram if len(diagram) < 1000 else None,
                "diagram_ref": "abyss://..." if len(diagram) >= 1000 else None
            },
            envelope_type=NatosEnvelopeType.OUTPUT_DIAGRAM,
            execution_id=f"visualise-{args.path}"
        )
        # Format applied by wrapper:
        # - text: pretty Mermaid
        # - json: canonical JSON with references
        # - yaml: same as JSON
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

**Complexity:** Low (wrapper handles format)

---

### Cognition CLI (`chorais/cli/cognition_integration.py`)

#### Integration Points

1. **Envelope type mapping** — Ensure correct type per command
2. **Format-aware output** — Use wrapper for all outputs

```python
def handle_cognition_run(args, wrapper):
    try:
        result = runtime.execute(query=args.query)
        
        # Always use wrapper for format-aware output
        wrapper.print_success(
            data=result['response'],
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            execution_id=result.get('execution_id')
        )
        # Format applied by wrapper (text/json/yaml)
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

**Complexity:** Low

---

## Part E: Format Behavior Examples

### Example 1: chorais run program.chord

#### Text Output (Default)
```bash
$ chorais run program.chord
✓ Execution Successful
ID: exec1234...
Time: 2026-09-08T14:00:00Z
Duration: 1234ms

Result:
  {
    "status": "ok",
    "output": "Hello, World!"
  }
```

#### JSON Output
```bash
$ chorais run program.chord --output json
{
  "created_at": "2026-09-08T14:00:00Z",
  "envelope_kind": "runtime",
  "envelope_type": "runtime.success",
  "id": "env-12345",
  "natos_version": "1.0.0",
  "payload": {
    "execution_time_ms": 1234,
    "result": {
      "output": "Hello, World!",
      "status": "ok"
    }
  },
  "trace_hash": "abc123def456..."
}
```

#### YAML Output
```bash
$ CHORAIS_OUTPUT_FORMAT=yaml chorais run program.chord
created_at: '2026-09-08T14:00:00Z'
envelope_kind: runtime
envelope_type: runtime.success
id: env-12345
natos_version: '1.0.0'
payload:
  execution_time_ms: 1234
  result:
    output: Hello, World!
    status: ok
trace_hash: abc123def456...
```

---

### Example 2: Environment Variable Precedence

```bash
# Scenario 1: Default (text)
$ chorais run program.chord
(outputs text)

# Scenario 2: Environment override
$ CHORAIS_OUTPUT_FORMAT=json chorais run program.chord
(outputs JSON)

# Scenario 3: CLI flag wins
$ CHORAIS_OUTPUT_FORMAT=text chorais run program.chord --output json
(outputs JSON, not text)

# Scenario 4: Invalid format falls back
$ CHORAIS_OUTPUT_FORMAT=invalid chorais run program.chord
(outputs text, default)
```

---

## Part F: Implementation Checklist

### CLIOutputWrapper

- [ ] Add OutputFormat enum
- [ ] Add `_get_cli_default()` method
- [ ] Add `_resolve_format()` with precedence logic
- [ ] Update `_format_envelope()` dispatcher
- [ ] Add `_to_json()` with recursive key sorting
- [ ] Add `_to_yaml()` with fallback
- [ ] Add `_to_text()` with formatter registry dispatch
- [ ] Add `_sort_dict_recursively()` helper

**Total:** 8 methods, ~150 lines

---

### Text Formatter Registry

- [ ] Create TextFormatterRegistry class
- [ ] Add `register()` classmethod
- [ ] Add `get()` classmethod with default
- [ ] Create 18 type-specific formatters
- [ ] Register all formatters

**Total:** 18 formatters, ~360 lines

---

### Chorais CLI

- [ ] Update `_build_parser()` with --output flag
- [ ] Update `main()` to initialize wrapper
- [ ] Verify all handlers use wrapper
- [ ] Test with text format
- [ ] Test with --output json
- [ ] Test with CHORAIS_OUTPUT_FORMAT env

**Total:** 5 changes, minimal effort

---

### Sutarti CLI

- [ ] Align --output flag (add yaml)
- [ ] Initialize wrapper in main()
- [ ] Update handlers
- [ ] Special handle observe streaming
- [ ] Test all formats

**Total:** 5 changes, medium effort

---

### Chord CLI

- [ ] Align --output flag
- [ ] Initialize wrapper
- [ ] Update handlers
- [ ] Test with diagrams/IR
- [ ] Test all formats

**Total:** 5 changes, medium effort

---

### Cognition CLI

- [ ] Verify envelope types mapped
- [ ] Ensure all handlers use wrapper
- [ ] Test with all formats

**Total:** 3 changes, low effort

---

## Integration Testing

### Test Scenarios (Per CLI)

```python
class TestCLIOutputFormats:
    def test_default_format_is_text(self): ...
    def test_json_format_sorted_keys(self): ...
    def test_yaml_format_fallback(self): ...
    def test_env_var_precedence(self): ...
    def test_cli_flag_precedence(self): ...
    def test_invalid_format_fallback(self): ...
    def test_all_commands_text_format(self): ...
    def test_all_commands_json_format(self): ...
    def test_formatter_registry_dispatch(self): ...
```

**Estimated tests:** 40-50 across all CLIs

---

## Summary

### CHORAIS_OUTPUT_FORMAT Integration

| Component | Integration Points | Complexity | LOC |
|-----------|-------------------|-----------|-----|
| CLIOutputWrapper | 8 methods | High | 150 |
| Text formatters | 18 types | High | 360 |
| Chorais CLI | 5 points | Low | 20 |
| Sutarti CLI | 5 points | Medium | 30 |
| Chord CLI | 5 points | Medium | 30 |
| Cognition CLI | 3 points | Low | 10 |
| Tests | 40-50 cases | Medium | 400 |
| **Total** | **45-50** | **High** | **1,000** |

### Validation Checklist

✅ Precedence chain: CLI > env > default  
✅ Case-insensitive environment variable  
✅ Graceful fallback on invalid values  
✅ Per-CLI defaults documented  
✅ Streaming JSON-Lines support  
✅ Abyss reference handling  
✅ Determinism maintained across formats  
✅ No breaking changes  

---

**End of D-25: CHORAIS_OUTPUT_FORMAT Integration Points**
