# D-26: CLI Natos Compliance Roadmap

**HITL-3 Batch F Phase 3 — Architectural Analysis**  
**Status:** Implementation Roadmap (Phase 4 Planning)  
**Date:** 2026-09-08

---

## Executive Summary

Full CLI NatosEnvelope compliance requires 7 sequential phases spanning ~35-40 hours of implementation and testing. This roadmap defines dependencies, sequencing, and success criteria for each phase.

---

## Phase Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ Phase A: Envelope Mapping (2-3 hours)                       │
│  - Add 10 new types to NatosEnvelopeType enum               │
│  - Update NatosEnvelopeKind enum if needed (likely not)     │
│  - Add envelope type documentation                          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase B: Converter Extensions (8-10 hours)                  │
│  - Implement 11 converter methods                           │
│  - Add supporting validation helpers                        │
│  - Add THRESHOLDS constants for Abyss integration           │
│  - Write 40-50 converter tests                              │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase C: Text Formatter Registry (6-8 hours)                │
│  - Create TextFormatterRegistry class                       │
│  - Implement 18 type-specific formatters                    │
│  - Register all formatters                                  │
│  - Write formatter tests                                    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase D: CLI Wrapper Integration (4-6 hours)                │
│  - Enhance CLIOutputWrapper with format resolution          │
│  - Add _to_text(), _to_json(), _to_yaml() methods           │
│  - Integrate TextFormatterRegistry                          │
│  - Add _sort_dict_recursively() for determinism             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase E: Command Handler Integration (10-14 hours)          │
│  - Chorais: Update 16 handlers + main() (6-8h)              │
│  - Sutarti: Update 8 handlers + streaming (3-4h)            │
│  - Chord: Update 5 handlers + Abyss support (3-4h)          │
│  - Cognition: Implement 5 handlers (2-3h)                   │
│  - Add global --output flag to all CLIs                     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase F: Environment Variable Integration (2-3 hours)       │
│  - Document CHORAIS_OUTPUT_FORMAT precedence                │
│  - Verify precedence chain: CLI > env > default             │
│  - Test all 4 CLIs with env variable                        │
│  - Add logging for format resolution                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ Phase G: Compliance Validation (4-6 hours)                  │
│  - Audit all 38 commands for NatosEnvelope compliance       │
│  - Verify determinism constraints                           │
│  - Run full integration test suite                          │
│  - Generate compliance report                               │
│  - Update HITL-3 session log                                │
└─────────────────────────────────────────────────────────────┘
```

---

## Phase A: Envelope Mapping

### Objective
Define and register all 10 new envelope types in NatosEnvelopeType enum

### File: `chorais/natos/envelope_types.py`

**Current NatosEnvelopeType enum:**
```python
class NatosEnvelopeType(str, Enum):
    # Runtime (2 types)
    RUNTIME_SUCCESS = "runtime.success"
    RUNTIME_ERROR = "runtime.error"
    
    # Language (3 types)
    LANGUAGE_EXPLAIN = "language.explain"
    LANGUAGE_TRACE = "language.trace"
    LANGUAGE_IR_DUMP = "language.ir_dump"
    
    # Output (5 current → 15 after Phase A)
    OUTPUT_JSON = "output.json"
    OUTPUT_TEXT = "output.text"
    OUTPUT_PROFILING = "output.profiling"  # NEW
    OUTPUT_GOVERNANCE = "output.governance"  # NEW
    OUTPUT_PRESENCE = "output.presence"  # NEW
    OUTPUT_WORKSPACE = "output.workspace"  # NEW
    OUTPUT_CLUSTER = "output.cluster"  # NEW
    OUTPUT_DETERMINISM_CHECK = "output.determinism_check"  # NEW
    OUTPUT_LINEAGE = "output.lineage"  # NEW
    OUTPUT_TEST_RESULTS = "output.test_results"  # NEW
    OUTPUT_DIAGRAM = "output.diagram"  # NEW
    OUTPUT_RUNTIME_STATUS = "output.runtime_status"  # NEW
    
    # Registry (1 type)
    REGISTRY_INSPECTION = "registry.inspection"
    
    # Message (1 current → 2 after Phase A)
    MESSAGE_COMPLIANCE = "message.compliance"
    MESSAGE_EVENT = "message.event"  # NEW (for streaming)
```

**Other changes:**
- No new NatosEnvelopeKind needed (all fit in OUTPUT kind)
- Verify AbyssObjectKind enum (may need DIAGRAM kind)

### Tasks

1. **Add to enum:**
   - 10 new envelope types (output × 10 + message × 1)
   - Verify no conflicts with Phase 1/2 types

2. **Documentation:**
   - Add docstring to each type
   - Example: `OUTPUT_PROFILING = "output.profiling"  # Performance metrics (timing, memory, callstacks)`

3. **Validation:**
   - Ensure all types are strings
   - Ensure no duplicates
   - Verify naming convention (kind.subkind)

### Complexity
**Low** — Enum additions only, no logic changes

### Effort
**2-3 hours** (1h editing + 1h testing + 30m validation)

### Success Criteria
- [ ] 10 new types added to enum
- [ ] All type names follow naming convention
- [ ] No conflicts with existing types
- [ ] Enum serializes/deserializes correctly

---

## Phase B: Converter Extensions

### Objective
Implement 11 converter methods in EnvelopeConverters class

### File: `chorais/natos/envelope_converters.py`

**Converters to implement:**
1. `output_profiling()`
2. `output_governance()`
3. `output_presence()`
4. `output_workspace()`
5. `output_cluster()`
6. `output_determinism_check()`
7. `output_lineage()`
8. `output_test_results()`
9. `output_diagram()`
10. `output_runtime_status()`
11. `message_event()`

**Supporting functions:**
- `_validate_enum_value()` — Validation helper
- `_sort_by_key()` — Sorting helper
- `_store_large_content()` — Abyss integration
- `THRESHOLDS` dict — Large content thresholds

### Tasks

1. **Implement 11 converters** (320 lines)
   - Validation logic
   - Normalization (sorting, UTC conversion)
   - Fragment creation
   - Trace hash computation
   - Abyss integration

2. **Add supporting utilities** (40 lines)
   - Validation helpers
   - Sorting helpers
   - THRESHOLDS constant
   - Large content handler

3. **Write 40-50 tests** (500 lines)
   - Basic payload tests
   - Large content handling tests
   - Determinism tests
   - Invalid input tests

### Complexity
**High** — Complex validation, sorting, and Abyss logic

### Effort
**8-10 hours** (3-4h implementation + 4-5h testing + 1-2h validation)

### Dependencies
- Requires Phase A (envelope types defined)
- Requires FileAbyss or equivalent

### Success Criteria
- [ ] All 11 converters implemented
- [ ] 40-50 tests passing
- [ ] Determinism verified (same input → same trace_hash)
- [ ] Large outputs handled via Abyss
- [ ] No new breaking changes

---

## Phase C: Text Formatter Registry

### Objective
Create TextFormatterRegistry and implement 18 type-specific text formatters

### File: `chorais/cli/text_formatters.py` (NEW)

**Registry:**
```python
class TextFormatterRegistry:
    @classmethod
    def register(envelope_type: str, formatter: Callable) -> None
    
    @classmethod
    def get(envelope_type: NatosEnvelopeType) -> Callable
```

**18 Formatters to implement:**

| Kind | Type | Formatter | LOC |
|------|------|-----------|-----|
| Runtime | success | `format_runtime_success()` | 15 |
| Runtime | error | `format_runtime_error()` | 15 |
| Runtime | replay | `format_runtime_replay()` | 15 |
| Output | json | `format_output_json()` | 10 |
| Output | text | `format_output_text()` | 10 |
| Output | profiling | `format_output_profiling()` | 20 |
| Output | governance | `format_output_governance()` | 15 |
| Output | presence | `format_output_presence()` | 15 |
| Output | workspace | `format_output_workspace()` | 15 |
| Output | cluster | `format_output_cluster()` | 20 |
| Output | determinism_check | `format_output_determinism()` | 15 |
| Output | lineage | `format_output_lineage()` | 15 |
| Output | test_results | `format_output_test_results()` | 20 |
| Output | diagram | `format_output_diagram()` | 15 |
| Output | runtime_status | `format_output_status()` | 15 |
| Language | explain | `format_language_explain()` | 15 |
| Language | trace | `format_language_trace()` | 15 |
| Registry | inspection | `format_registry_inspection()` | 15 |

**Total formatters:** 18 × ~15 LOC = 270 lines

### Tasks

1. **Create TextFormatterRegistry class** (20 lines)
   - `_formatters` dict
   - `register()` method
   - `get()` method with default

2. **Implement 18 formatters** (270 lines)
   - Each formatter: extract fields, format output, handle edge cases
   - Support for progress bars, tables, trees
   - Graceful handling of large outputs

3. **Register all formatters** (20 lines)
   - Module-level registration calls

4. **Write 20-30 formatter tests** (300 lines)
   - Basic formatting tests
   - Edge case tests (empty results, large outputs)
   - Table/tree rendering tests

### Complexity
**High** — 18 distinct format implementations, each with unique logic

### Effort
**6-8 hours** (3-4h implementation + 2-3h testing + 1h validation)

### Dependencies
- Requires Phase A (envelope types)
- No dependency on Phase B (independent)

### Success Criteria
- [ ] All 18 formatters implemented
- [ ] TextFormatterRegistry dispatch works
- [ ] Text output is human-readable
- [ ] Tests passing (20-30 tests)
- [ ] Large outputs handled gracefully

---

## Phase D: CLI Wrapper Enhancement

### Objective
Enhance CLIOutputWrapper to support text formatting, YAML, and format resolution

### File: `chorais/cli/cli_output_wrapper.py`

**Existing components (Phase 2):**
- OutputFormat enum
- CLIOutputWrapper class
- output_success(), output_error(), output_text() methods

**Enhancements needed:**

1. **Add format resolution method** (25 lines)
   ```python
   def _resolve_format(cli_format, default_format) -> OutputFormat
       # Precedence: CLI > env > default
   ```

2. **Add format output methods** (50 lines)
   ```python
   def _to_json(envelope) -> str
   def _to_yaml(envelope) -> str
   def _to_text(envelope) -> str
   def _format_envelope(envelope) -> str
   ```

3. **Add sorting helper** (15 lines)
   ```python
   def _sort_dict_recursively(obj) -> Any
   ```

4. **Integrate TextFormatterRegistry** (10 lines)
   - Import registry
   - Call registry in `_to_text()`

### Tasks

1. **Add format resolution** (25 lines)
   - Constructor enhancement for precedence
   - Get CLI defaults
   - Env var fallback
   - Validation

2. **Add output formatters** (60 lines)
   - `_to_json()` with sorted keys
   - `_to_yaml()` with fallback
   - `_to_text()` with registry dispatch
   - `_format_envelope()` dispatcher

3. **Add dict sorting helper** (15 lines)
   - Recursive key sorting
   - Preserve determinism

4. **Write 15-20 wrapper tests** (200 lines)
   - Format resolution precedence
   - JSON sorting
   - YAML generation
   - Text formatting dispatch

### Complexity
**High** — Complex precedence logic, dict sorting, multiple formats

### Effort
**4-6 hours** (2-3h implementation + 1-2h testing + 1h validation)

### Dependencies
- Requires Phase A (envelope types)
- Requires Phase C (TextFormatterRegistry)

### Success Criteria
- [ ] Format resolution precedence works correctly
- [ ] JSON keys sorted alphabetically
- [ ] YAML generation works (with JSON fallback)
- [ ] Text formatters dispatched correctly
- [ ] Determinism maintained
- [ ] 15-20 tests passing

---

## Phase E: Command Handler Integration

### Objective
Update all 38 command handlers across 4 CLIs to use CLIOutputWrapper

### Breakdown

#### E.1: Chorais CLI (6-8 hours)

**Files to modify:**
- `chorais/cli/main.py`

**Changes:**
1. Add --output flag to parser (10 lines)
2. Initialize wrapper in main() (5 lines)
3. Update 16 handlers (160 lines)
   - handle_run
   - handle_exec_scena
   - handle_debug
   - handle_trace
   - handle_profile
   - handle_registry
   - handle_governance
   - handle_presence
   - handle_workspace_list
   - handle_workspace_validate
   - handle_workspace_overlays
   - handle_replay
   - handle_determinism
   - handle_lineage
   - handle_cognition_run
   - error handlers
4. Add global exception handler (20 lines)

**Pattern:**
```python
def handle_command(args):
    wrapper = get_cli_output()
    try:
        result = execute_command(args)
        wrapper.print_success(
            data=result,
            envelope_type=NatosEnvelopeType.OUTPUT_TYPE,
            execution_id=...
        )
        return 0
    except Exception as e:
        wrapper.print_error(...)
        return 1
```

**Complexity:** High (16 handlers to update)

**Effort:** 6-8 hours (2h planning + 3-4h implementation + 1-2h testing)

#### E.2: Sutarti CLI (3-4 hours)

**Files to modify:**
- `sutarti/cli/main.py`

**Changes:**
1. Align --output flag (5 lines)
2. Initialize wrapper (5 lines)
3. Update 8 handlers (80 lines)
4. Special streaming for observe (20 lines)

**Complexity:** Medium (streaming adds complexity)

**Effort:** 3-4 hours (1h planning + 1.5h implementation + 1h testing)

#### E.3: Chord CLI (3-4 hours)

**Files to modify:**
- `chord/cli.py`

**Changes:**
1. Align --output flag (5 lines)
2. Initialize wrapper (5 lines)
3. Update 5 handlers (50 lines)
4. Abyss integration for visualise (25 lines)
5. Abyss integration for inspect (25 lines)

**Complexity:** High (Abyss integration)

**Effort:** 3-4 hours (1h planning + 2h implementation + 1h testing)

#### E.4: Cognition CLI (2-3 hours)

**Files to modify:**
- `chorais/cli/cognition_integration.py`

**Changes:**
1. Add converter imports (5 lines)
2. Implement 5 handlers from stubs (100 lines)
3. Verify envelope types (5 lines)

**Complexity:** Medium (replacing stubs)

**Effort:** 2-3 hours (30m planning + 1.5h implementation + 30m testing)

### Phase E Total

**Total effort:** 10-14 hours
**Total code changes:** 525 lines
**Success criteria:**
- [ ] All 38 commands emit NatosEnvelope
- [ ] 38 commands tested (text/json/yaml)
- [ ] Zero breaking changes
- [ ] All handlers use CLIOutputWrapper

---

## Phase F: Environment Variable Integration

### Objective
Verify CHORAIS_OUTPUT_FORMAT precedence and integration across all CLIs

### Tasks

1. **Verify precedence chain** (1 hour)
   - Test: CLI flag > env var > default
   - Test: Invalid env var falls back to default
   - Test: Case-insensitive env var
   - Document precedence in README

2. **Test all CLIs with env variable** (1.5 hours)
   - chorais CLI: test with CHORAIS_OUTPUT_FORMAT=json
   - sutarti CLI: test with CHORAIS_OUTPUT_FORMAT=yaml
   - chord CLI: test with CHORAIS_OUTPUT_FORMAT=text
   - cognition CLI: verify defaults

3. **Add logging for debugging** (30 minutes)
   - Log when env var is used
   - Log when format is invalid
   - Log final resolved format

### Complexity
**Low** — Mainly testing and documentation

### Effort
**2-3 hours** (30m per task)

### Success Criteria
- [ ] Precedence chain works as specified
- [ ] Env var overrides defaults
- [ ] CLI flag overrides env var
- [ ] Case-insensitive handling
- [ ] Logging helps users debug format issues

---

## Phase G: Compliance Validation

### Objective
Comprehensive audit and testing to ensure 100% CLI NatosEnvelope compliance

### Tasks

1. **Compliance audit** (2-3 hours)
   - Review all 38 commands
   - Verify each command emits correct envelope type
   - Verify Abyss integration for large outputs
   - Verify determinism constraints

2. **Full test suite** (1-2 hours)
   - Run all Phase B tests (converters)
   - Run all Phase C tests (formatters)
   - Run all Phase D tests (wrapper)
   - Run all Phase E tests (handlers)
   - Combined integration tests

3. **Determinism validation** (1-2 hours)
   - Run each converter 10× with same input
   - Verify trace_hash identical
   - Verify JSON keys sorted
   - Verify Abyss refs deterministic

4. **Performance profiling** (30 minutes)
   - Profile wrapper overhead
   - Profile formatter overhead
   - Ensure <5ms additional latency per command

5. **Generate compliance report** (30 minutes)
   - Update HITL-3-BATCH-F-SESSION-LOG.md
   - Document all 38 commands ✓
   - List envelope types used
   - Summary of converters implemented
   - Summary of formatters implemented

### Complexity
**High** — Comprehensive validation across all components

### Effort
**4-6 hours** (2-3h audit + 1h tests + 1-2h validation + 30m report)

### Success Criteria
- [ ] 100% command compliance verified
- [ ] All 45+ tests passing
- [ ] Determinism validated
- [ ] <10ms additional latency per command
- [ ] Compliance report generated
- [ ] HITL-3 session log updated
- [ ] Ready for production deployment

---

## Execution Timeline

### Week 1
- **Phase A** (2-3 hours) — Mon
- **Phase B** (8-10 hours) — Tue-Wed
- **Phase C** (6-8 hours) — Wed-Thu

### Week 2
- **Phase D** (4-6 hours) — Mon
- **Phase E** (10-14 hours) — Tue-Thu
- **Phase F** (2-3 hours) — Thu

### Week 3
- **Phase G** (4-6 hours) — Mon-Tue

**Total:** 35-40 hours over 2.5 weeks

---

## Risk Assessment

### High Risk
- **Phase B (Converters)** — Complex validation logic, easy to introduce bugs
  - Mitigation: Comprehensive test suite, code review
  
- **Phase E (Handlers)** — 38 commands to update, easy to miss some
  - Mitigation: Script to verify all commands updated, automated audit

### Medium Risk
- **Phase C (Formatters)** — 18 formatters, consistency issues possible
  - Mitigation: Template-based formatter pattern, registry validation

- **Phase G (Validation)** — Determinism may fail for edge cases
  - Mitigation: Extensive testing, round-trip verification

### Low Risk
- **Phase A (Mapping)** — Simple enum additions
  - Mitigation: None needed
  
- **Phase D (Wrapper)** — Building on solid Phase 2 foundation
  - Mitigation: Test-driven development

---

## Dependencies & Sequencing

```
Phase A (Mapping)
    ↓
Phase B (Converters) ← can start independently
Phase C (Formatters) ← can start independently
    ↓
Phase D (Wrapper) ← depends on A, B, C
    ↓
Phase E (Handlers) ← depends on A, D
    ↓
Phase F (Env Var) ← depends on E
    ↓
Phase G (Validation) ← depends on all
```

**Critical path:** A → D → E → F → G (must execute in order)

**Parallelizable:** B and C can run in parallel with later phases

---

## Success Metrics

### Code Quality
- [ ] All code follows Chorais style guide
- [ ] All tests passing (100+ tests total)
- [ ] Code coverage >90%
- [ ] No new linting errors

### Functionality
- [ ] All 38 commands emit NatosEnvelope
- [ ] All text formatters produce human-readable output
- [ ] All JSON output has sorted keys
- [ ] YAML output works with fallback

### Performance
- [ ] Wrapper overhead <5ms per command
- [ ] Formatter overhead <10ms per command
- [ ] No regression in existing CLI performance

### Determinism
- [ ] Same input → same trace_hash (100% of time)
- [ ] Abyss refs deterministic
- [ ] JSON keys always sorted
- [ ] Timestamps fixed at envelope creation

### Compliance
- [ ] 100% of 38 commands compliant
- [ ] Zero breaking changes
- [ ] Full backward compatibility
- [ ] Production ready

---

## Post-Implementation

### Deliverables
1. **Code changes** — 1000+ lines across 5 files
2. **Tests** — 100+ new tests
3. **Documentation** — Phase G compliance report
4. **Session log update** — HITL-3-BATCH-F-SESSION-LOG.md

### Maintenance
- Monitor wrapper performance in production
- Fix any determinism issues that emerge
- Add formatters for new envelope types in future

### Next Steps (Phase 5)
- Abyss large-object storage integration testing
- Cross-CLI streaming performance testing
- Production deployment and monitoring
- User acceptance testing

---

## Summary

**HITL-3 Batch F Phase 4 Implementation Roadmap:**

| Phase | Objective | Effort | Risk |
|-------|-----------|--------|------|
| A | Add 10 envelope types | 2-3h | Low |
| B | Implement 11 converters | 8-10h | High |
| C | Implement 18 formatters | 6-8h | Medium |
| D | Enhance CLI wrapper | 4-6h | Medium |
| E | Update 38 handlers | 10-14h | High |
| F | Env var integration | 2-3h | Low |
| G | Compliance validation | 4-6h | High |
| **Total** | **Full CLI compliance** | **35-40h** | **Managed** |

**Timeline:** 2.5 weeks (2-3 hours/day)

**Go-Live:** Week 3, Monday

---

**End of D-26: CLI Natos Compliance Roadmap**
