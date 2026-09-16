# Chorais SDK — Developer Experience & Integration Layer

**Phase 6: Developer Experience & SDK Layer**

The Chorais SDK provides first-class developer experience for working with envelopes, Abyss object resolution, and deterministic formatting. This SDK lifts envelope handling from CLI-only to a reusable, testable layer.

---

## Overview

The SDK provides:

1. **Typed Envelope Models** — Strongly-typed classes for every envelope type
2. **Abyss Resolution** — Helpers for resolving and verifying distributed objects
3. **Determinism Validation** — Validators for checking deterministic properties
4. **Reusable Formatters** — Deterministic formatters (lifted from CLI)
5. **Fixture Library** — Canonical JSON fixtures for testing
6. **Golden Files** — Text and JSON reference outputs for validation
7. **Test Harness** — Comprehensive golden file test suite

---

## Quick Start

### Hydrating Envelopes

```python
from chorais.sdk.hydration import EnvelopeHydrator

# From JSON string
json_str = '{"envelope_kind": "output", "envelope_type": "output.profiling", ...}'
envelope = EnvelopeHydrator.hydrate_from_json(json_str)

# From dict
data = json.load(f)
envelope = EnvelopeHydrator.hydrate_from_dict(data)

# With Abyss resolution
envelope_with_refs = EnvelopeHydrator.hydrate_with_abyss(envelope, virtual_abyss)

# Validate determinism
is_valid = EnvelopeHydrator.validate_envelope(envelope)
```

### Resolving Abyss References

```python
from chorais.sdk.abyss_resolver import AbyssResolver
from chorais.natos.abyss import AbyssRef

resolver = AbyssResolver(virtual_abyss)

# Resolve single reference
ref = AbyssRef(execution_id="exec_001", object_id="obj_001")
obj = resolver.resolve_ref(ref)

# Resolve all references in envelope
resolved_envelope = resolver.resolve_all_refs(envelope_dict)

# Verify integrity and governance
if resolver.verify_integrity(obj) and resolver.enforce_governance(obj):
    print("Object is valid and authorized")
```

### Validating Determinism

```python
from chorais.sdk.determinism import DeterminismValidator

# Check specific properties
DeterminismValidator.validate_trace_hash(envelope_dict)
DeterminismValidator.validate_sorted_keys(envelope_dict)
DeterminismValidator.validate_abyss_refs(envelope_dict)
DeterminismValidator.validate_deterministic_identity(envelope_dict)

# Run all validation checks
results = DeterminismValidator.validate_all(envelope_dict)
print(DeterminismValidator.get_validation_report(envelope_dict))

# Strict validation (all checks must pass)
is_deterministic = DeterminismValidator.validate_all_strict(envelope_dict)
```

### Formatting Envelopes

```python
from chorais.sdk.formatters import SDKFormatterRegistry, format_with_sdk

# Using global registry
text = format_with_sdk("output.profiling", profiling_data)

# Using registry instance
registry = SDKFormatterRegistry()
formatter = registry.get_formatter("output.profiling")
text = formatter.format(profiling_data)

# List available formatters
formatters = registry.list_formatters()
for fmt in formatters:
    print(fmt)
```

### Working with Typed Envelopes

```python
from chorais.sdk.envelopes import ProfilingOutput, GovernanceOutput

# Create from NatosEnvelope
profiling = ProfilingOutput.from_envelope(natos_envelope)

# Validate structure
if profiling.validate():
    # Access as typed object
    timing = profiling.payload.get("timing")
    
    # Convert to canonical JSON (sorted keys)
    data_dict = profiling.to_dict()
    
    # Format as text
    text = profiling.to_text()

# Resolve Abyss references
profiling.resolve_abyss(virtual_abyss)
```

---

## Envelope Types

### Output Envelopes

| Type | Class | Purpose |
|------|-------|---------|
| `output.profiling` | `ProfilingOutput` | Performance metrics (timing, memory) |
| `output.governance` | `GovernanceOutput` | Policy and access control |
| `output.presence` | `PresenceOutput` | Mesh node presence discovery |
| `output.workspace` | `WorkspaceOutput` | Workspace manifest and assets |
| `output.cluster` | `ClusterOutput` | Cluster topology and status |
| `output.determinism_check` | `DeterminismCheckOutput` | Determinism verification results |
| `output.lineage` | `LineageOutput` | Execution dependency graph |
| `output.test_results` | `TestResultsOutput` | Test suite results |
| `output.diagram` | `DiagramOutput` | Visual diagrams (Mermaid, SVG) |
| `output.runtime_status` | `RuntimeStatusOutput` | Runtime metrics and status |
| `message.event` | `MessageEventOutput` | Streaming message events |

### Formatter Types

| Type | Purpose |
|------|---------|
| `runtime.success` | Successful execution |
| `runtime.error` | Execution error |
| `runtime.replay` | Replay execution |
| `output.json` | JSON output |
| `output.text` | Text output |
| `output.profiling` | Profiling format |
| `output.governance` | Governance format |
| `output.presence` | Presence format |
| `output.workspace` | Workspace format |
| `output.cluster` | Cluster format |
| `output.determinism_check` | Determinism format |
| `output.lineage` | Lineage format |
| `output.test_results` | Test results format |
| `output.diagram` | Diagram format |
| `output.runtime_status` | Runtime status format |
| `language.explain` | Language explain |
| `language.trace` | Language trace |
| `language.ir_dump` | IR dump |
| `registry.inspection` | Registry inspection |
| `message.event` | Message event |

---

## Fixtures and Golden Files

The SDK includes:

- **11 Fixture JSON Files** (`fixtures/*.json`)
  - Canonical JSON with deterministic AbyssRef placeholders
  - Include fragments, trace_hash, and ISO8601 timestamps
  - Ready for testing and validation

- **11 Golden Text Files** (`golden/*.txt`)
  - Formatted output using SDK formatters
  - Deterministically generated reference outputs

- **11 Golden Canonical JSON Files** (`golden/*.canonical.json`)
  - Canonical JSON form with sorted keys
  - Reference for determinism validation

### Using Fixtures

```python
import json
from pathlib import Path

fixture_dir = Path("chorais/sdk/fixtures")
with open(fixture_dir / "profiling.json") as f:
    profiling_data = json.load(f)

# Hydrate and test
envelope = EnvelopeHydrator.hydrate_from_dict(profiling_data)
assert envelope.validate()
```

---

## Determinism Guarantees

### Identity Generation

All envelopes maintain deterministic identity:

```
id = hash(canonical_json)  # Deterministic envelope ID
trace_hash = hash(execution_trace)  # Deterministic trace
created_at = ISO8601(timestamp)  # No randomness
```

### Canonical Form

All dict keys are sorted:

```python
canonical = json.dumps(envelope_dict, sort_keys=True)
```

### Resolution Determinism

All Abyss resolution is deterministic:

```
Same AbyssRef + Same mesh state → Identical resolution path
No timestamps in algorithm
No randomness in node ordering
No versioning conflicts (immutable objects)
```

---

## API Reference

### EnvelopeHydrator

```python
class EnvelopeHydrator:
    @staticmethod
    def hydrate_from_json(json_str: str) -> Optional[TypedEnvelope]
    
    @staticmethod
    def hydrate_from_dict(data: Dict[str, Any]) -> Optional[TypedEnvelope]
    
    @staticmethod
    def hydrate_with_abyss(envelope, virtual_abyss) -> TypedEnvelope
    
    @staticmethod
    def validate_envelope(envelope) -> bool
    
    @staticmethod
    def get_typed_class(envelope_type) -> Optional[Type[TypedEnvelope]]
    
    @staticmethod
    def register_envelope_type(envelope_type, typed_class)
    
    @staticmethod
    def list_envelope_types() -> list
```

### AbyssResolver

```python
class AbyssResolver:
    def __init__(self, virtual_abyss)
    
    def resolve_ref(self, ref: AbyssRef) -> Optional[AbyssObject]
    
    def resolve_all_refs(self, envelope: Dict) -> Dict
    
    def verify_integrity(self, obj: AbyssObject) -> bool
    
    def enforce_governance(self, obj: AbyssObject) -> bool
    
    def get_cache_stats(self) -> Dict[str, Any]
    
    def clear_cache(self) -> None
```

### DeterminismValidator

```python
class DeterminismValidator:
    @staticmethod
    def validate_trace_hash(envelope: Dict) -> bool
    
    @staticmethod
    def validate_sorted_keys(envelope: Dict) -> bool
    
    @staticmethod
    def validate_fragment_order(envelope: Dict) -> bool
    
    @staticmethod
    def validate_abyss_refs(envelope: Dict) -> bool
    
    @staticmethod
    def validate_deterministic_identity(envelope: Dict) -> bool
    
    @staticmethod
    def validate_all(envelope: Dict) -> Dict[str, bool]
    
    @staticmethod
    def validate_all_strict(envelope: Dict) -> bool
    
    @staticmethod
    def get_validation_report(envelope: Dict) -> str
```

### SDKFormatterRegistry

```python
class SDKFormatterRegistry:
    def __init__(self)
    
    def get_formatter(self, formatter_type: str) -> Optional[SDKFormatter]
    
    def format(self, formatter_type: str, data: Dict) -> str
    
    def list_formatters(self) -> list

# Global functions
def get_sdk_formatter(formatter_type: str) -> Optional[SDKFormatter]
def format_with_sdk(formatter_type: str, data: Dict) -> str
```

### TypedEnvelope

```python
class TypedEnvelope(ABC):
    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> TypedEnvelope
    
    def validate(self) -> bool
    
    def resolve_abyss(self, virtual_abyss) -> None
    
    def to_dict(self) -> Dict[str, Any]
    
    def to_text(self) -> str
```

---

## Testing

Run golden file tests:

```bash
cd /home/calum/dev/chorais
python -m pytest tests/sdk/test_golden_files.py -v

# Run only determinism tests
python -m pytest tests/sdk/test_golden_files.py::TestDeterminismProperties -v

# Run integration tests
python -m pytest tests/sdk/test_golden_files.py::TestIntegration -v -m slow
```

---

## Best Practices

### 1. Always Validate Before Use

```python
envelope = EnvelopeHydrator.hydrate_from_dict(data)
if not envelope.validate():
    raise ValueError("Envelope failed validation")
```

### 2. Use Canonical JSON for Comparisons

```python
canonical1 = json.dumps(env1.to_dict(), sort_keys=True)
canonical2 = json.dumps(env2.to_dict(), sort_keys=True)
assert canonical1 == canonical2  # Deterministic comparison
```

### 3. Resolve Abyss References Explicitly

```python
resolver = AbyssResolver(virtual_abyss)
envelope_dict = json.load(f)
resolved = resolver.resolve_all_refs(envelope_dict)
```

### 4. Check Governance Before Access

```python
if not resolver.enforce_governance(obj):
    raise PermissionError("Access denied by governance")
```

### 5. Verify Integrity After Resolution

```python
if not resolver.verify_integrity(obj):
    raise RuntimeError("Object integrity check failed")
```

---

## Envelope Evolution

To add new envelope types:

```python
# 1. Create typed class
@dataclass
class CustomOutput(TypedEnvelope):
    @classmethod
    def from_envelope(cls, envelope: NatosEnvelope) -> "CustomOutput":
        return cls(envelope)
    
    def validate(self) -> bool:
        # Custom validation
        return True
    
    def resolve_abyss(self, virtual_abyss) -> None:
        # Custom resolution
        pass

# 2. Register in hydrator
EnvelopeHydrator.register_envelope_type(
    "output.custom",
    CustomOutput
)

# 3. Add formatter
@dataclass
class CustomFormatter(SDKFormatter):
    def format(self, data: Dict) -> str:
        # Custom formatting
        return json.dumps(data, indent=2, sort_keys=True)
```

---

## Performance Considerations

- **Formatting**: O(n) where n = dict size, deterministic
- **Validation**: O(n) for all checks, no external I/O
- **Abyss Resolution**: O(nodes) mesh search, cached results
- **Hydration**: O(1) per envelope, no disk I/O

---

## Production Readiness

✅ Phase 6 SDK is production-ready:
- All 11 envelope types implemented
- All 20 formatter types implemented
- Comprehensive golden file tests (11+ fixtures)
- Full determinism validation
- Abyss integration with governance
- Zero external dependencies (besides Phase 5B infrastructure)
- 100% backward compatible with Phase 5

---

## Next Steps (Phase 7)

Phase 7 will implement:
- CLI handler integration using SDK
- Advanced caching strategies
- Mesh topology management
- Performance optimization
- Observability enhancements
