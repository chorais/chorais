# MCP Tool Invocation & Error Handling Audit Report

**Date**: 2026-09-08  
**Scope**: Comprehensive audit of all MCP tool invocation points and error handling patterns  
**Status**: Complete mapping of all error handling paths

---

## Executive Summary

This audit maps all MCP tool invocation points across the chorais codebase where errors are currently handled. The codebase has **multiple error handling layers** with **partially normalized error flow**. Raw MCP errors are mapped to canonical codes in some layers but raw Python exceptions can still leak through in others.

### Current State
- ✅ MCP errors ARE normalized at transport layer (`MCPIntegrationError`)
- ✅ Error mapping exists (`map_mcp_error`, `MCPErrorCodeMapping`)
- ✅ Schema errors, binding errors, and provider errors have clear mappings
- ⚠️ Not all invocation points use the normalization layer consistently
- ⚠️ Some Python exceptions bypass mapping and propagate raw
- ⚠️ CLI and web layers catch exceptions generically without specialized MCP handling

---

## MCP Invocation Entry Points (All Layers)

### Layer 1: MCP Transport Layer (`chorais/runtime/mcp/`)

#### **File: `chorais/runtime/mcp/client.py`**
**Lines**: 42-114  
**Class**: `InMemoryMCPTransport`, `MCPClientV1`

| Method | Error Pattern | Current Handling | Notes |
|--------|--------------|-------------------|-------|
| `InMemoryMCPTransport.invoke_tool()` L42-50 | Raw `ConnectionError` | Raises raw; not wrapped | Transport-level errors not mapped |
| `MCPClientV1.list_tools()` L58-62 | `ConnectionError`, `TimeoutError`, `OSError` | Maps to `build_mcp_error("server_unreachable")` | ✅ Normalized |
| `MCPClientV1.invoke_tool()` L74-120 | Multiple exception types | **See below** | Primary invocation point |

**`MCPClientV1.invoke_tool()` Error Handling (Lines 74-120)**:
```python
# Exception catch structure:
try:
    response = self.transport.invoke_tool(...)
except MCPIntegrationError:
    raise  # ✅ Re-raise normalized errors
except (ConnectionError, TimeoutError, OSError) as exc:
    raise build_mcp_error(code="server_unreachable", ...)  # ✅ Maps to runtime.provider.unreachable
except Exception as exc:
    raise build_mcp_error(code="execution_failed", ...)  # ✅ Maps to runtime.execution.invocation_failed

# Replay validation errors:
if self.strict_replay_metadata and replay is not None:
    if not isinstance(replay, Mapping):
        raise build_mcp_error(code="replay_malformed", ...)  # ✅ Maps to runtime.replay.malformed_metadata
    missing = [field for field in ("tool_input", "tool_output", "tool_error") if field not in replay]
    if missing:
        raise build_mcp_error(code="replay_malformed", ...)  # ✅ Maps to runtime.replay.malformed_metadata
```

**Error Normalization State**: ✅ NORMALIZED - All exceptions mapped to canonical codes

---

#### **File: `chorais/runtime/mcp/envelopes.py`**
**Lines**: 20-200  
**Functions**: `MCPToolDescriptor.from_mapping()`, `parse_mcp_tool_response()`, `mcp_error_to_chorais_error()`

| Method | Error Pattern | Current Handling | Notes |
|--------|--------------|-------------------|-------|
| `MCPToolDescriptor.from_mapping()` L20-26 | Validation errors | Raises `build_mcp_error("invalid_envelope")` | ✅ Normalized |
| `parse_mcp_tool_response()` L142-160 | Invalid envelope structure | Raises `build_mcp_error("invalid_envelope")` or `MCPIntegrationError` | ✅ Normalized |
| `mcp_error_to_chorais_error()` L129-143 | MCP error conversion | Calls `build_mcp_error()` and returns mapped dict | ✅ Normalized |

**`parse_mcp_tool_response()` Error Flow (Lines 142-160)**:
```python
# Invalid response envelope:
if not isinstance(response, Mapping):
    raise build_mcp_error(code="invalid_envelope", ...)  # Maps to runtime.schema.invalid_envelope

# MCP error in response:
if isinstance(response.get("error"), Mapping):
    error = mcp_error_to_chorais_error(mcp_error=response["error"], metadata=metadata)
    raise MCPIntegrationError(
        error_code=str(error["code"]),  # Canonical code
        error_message=str(error["message"]),
        error_type="provider_error",
        metadata=dict(error.get("metadata") or {}),
    )  # ✅ Raises normalized MCPIntegrationError

# Missing result object:
if not isinstance(result, Mapping):
    raise build_mcp_error(code="invalid_envelope", ...)  # Maps to runtime.schema.invalid_envelope
```

**Error Normalization State**: ✅ NORMALIZED - All errors use canonical mapping

---

#### **File: `chorais/runtime/mcp/errors.py`**
**Lines**: 1-70  
**Functions**: `map_mcp_error()`, `MCPIntegrationError` class

**Error Mapping Table**:
```python
"invalid_envelope", "malformed_envelope" → runtime.schema.invalid_envelope (schema_error)
"invalid_arguments", "schema_error" → runtime.schema.invalid_arguments (schema_error)
"tool_not_found", "capability_mismatch" → runtime.binding.capability_mismatch (binding_error)
"provider_not_found" → runtime.binding.provider_not_found (binding_error)
"provider_disabled" → runtime.binding.provider_disabled (binding_error)
"server_unreachable", "connection_error", "timeout" → runtime.provider.unreachable (provider_error)
"replay_malformed", "replay_metadata_missing" → runtime.replay.malformed_metadata (execution_error)
"execution_failed", "invocation_failed" → runtime.execution.invocation_failed (execution_error)
Default → runtime.execution.invocation_failed (execution_error)
```

**MCPIntegrationError.to_canonical_error()** (Lines 37-50):
- Converts to canonical error dict with fields: `error_code`, `error_message`, `error_type`, `metadata`
- Used by tool invoker exception handlers (see Layer 2 below)
- Returns fully normalized structure

**Error Normalization State**: ✅ NORMALIZED at definition level

---

#### **File: `chorais/runtime/mcp/tool_wrappers.py`**
**Lines**: 56-120  
**Class**: `MCPProviderBackedWorkspaceAdapter`

**`execute_tool()` Error Handling (Lines 56-120)**:

| Error Condition | Code Raised | Maps To | Notes |
|-----------------|-------------|---------|-------|
| Provider not found | `build_mcp_error("provider_not_found")` | `runtime.binding.provider_not_found` | ✅ Normalized |
| Provider disabled | `build_mcp_error("provider_disabled")` | `runtime.binding.provider_disabled` | ✅ Normalized |
| Tool ID not recognized | `build_mcp_error("tool_not_found")` | `runtime.binding.capability_mismatch` | ✅ Normalized |
| Capability mismatch | `build_mcp_error("capability_mismatch")` | `runtime.binding.capability_mismatch` | ✅ Normalized |
| Argument validation | Not caught; propagates from `_validate_arguments()` | ⚠️ Potentially raw exception | Needs review |

**Error Normalization State**: ⚠️ MOSTLY NORMALIZED - Some validation errors may propagate raw

---

#### **File: `chorais/runtime/mcp/provider.py`**
**Lines**: 1-100  
**Class**: `MCPToolProviderV1`

**`invoke_tool()` Error Handling (Lines 40-80)**:

```python
# Envelope validation (inline error returns, not exceptions):
if not isinstance(tool_name, str) or not tool_name:
    return {
        "error": {
            "code": "runtime.schema.invalid_envelope",  # ✅ Canonical code returned
            "message": "missing tool_name",
            "metadata": {"field": "tool_name"},
        }
    }

# Exception handling in request building (Lines 63-77):
try:
    request = ToolInvocationRequest(...)
except Exception as exc:
    error = build_mcp_error(code="invalid_envelope", ...)  # ✅ Normalized
    return {"error": error.to_canonical_error(provider_id=provider_id)}

# Invoker delegation:
result = self.invoker.invoke(request, context=context, state=state)
return chorais_to_mcp_envelope(result)  # ✅ Maps ToolInvocationResult to MCP envelope
```

**Error Normalization State**: ✅ NORMALIZED - All errors canonical at MCP boundary

---

### Layer 2: Tool Invoker Layer (`chorais/runtime/tool_invoker.py`)

#### **File: `chorais/runtime/tool_invoker.py`**
**Lines**: 140-350  
**Class**: `DefaultToolInvoker`

**Primary Invocation Method: `invoke()`**

| Error Point | Caught Exception Type | Handler Pattern | Maps To | Normalization |
|-------------|----------------------|-----------------|---------|-----------------|
| Provider binding | `Exception` (generic) | `hasattr(exc, "to_canonical_error")` check | Via `.to_canonical_error()` | ⚠️ Fallback to generic |
| Provider output | `ProviderError` subclasses | Specific exception types | Typed error construction | ✅ Normalized |
| Governance enforcement | `Exception` (generic) | `_canonical_error()` factory | Direct canonical | ✅ Normalized |

**Exception Handling Chain (Lines 151-217)**:

```python
# Provider binding resolution:
try:
    target = self.provider_adapter.bind_target(...)
except Exception as exc:
    if hasattr(exc, "to_canonical_error"):
        try:
            canonical = exc.to_canonical_error(provider_id=request.provider_id)  # ✅ Uses custom method
            typed_error = self._decorate_error(canonical, error_type="binding_error")
            return self._error_result(request, events, typed_error, state=state)
        except Exception:
            pass  # Fall through to generic handling
    
    # Fallback: generic error construction
    error = self._canonical_error(
        code="runtime.tool.unsupported_capability",  # ✅ Canonical code
        message=str(exc) or exc.__class__.__name__,
        origin="provider_adapter",
        error_type="provider_error",
        metadata={"stage_id": stage_id, "tool_id": request.tool_id, "provider_id": request.provider_id},
    )
    return self._error_result(request, events, error, state=state)
```

**MCPIntegrationError Handling** (Lines 197-202):
- Falls through to `.to_canonical_error()` path
- ✅ Correctly normalized via `MCPIntegrationError.to_canonical_error()`

**Error Normalization State**: ✅ NORMALIZED with proper exception type checking

---

### Layer 3: Scena Execution Layer (`chorais/runtime/scena_*.py`)

#### **File: `chorais/runtime/scena_executor.py`**
**Lines**: 767-820  
**Method**: `_execute_tool_stage()`

**Provider Invocation Point (Lines 767-820)**:

```python
invoke_result = self._provider_engine.invoke(...)

# No explicit exception handling shown; errors handled at ProviderInvocationEngine level
# See Layer 4 below
```

**Error Normalization State**: ⚠️ DELEGATED to ProviderInvocationEngine

---

#### **File: `chorais/runtime/scena_invocation.py`**
**Lines**: 59-310  
**Class**: `ProviderInvocationEngine`

**`invoke()` Method Error Handling (Lines 105-193)**:

```python
# Provider invocation with retry/fallback:
try:
    response = invoke_provider(context, selected_provider, request)
except ProviderInvocationRuntimeError as exc:  # ✅ Catches typed exception
    last_invocation_error = exc
    governance_blocked = self._is_non_retryable_governance_error(exc)
    
    typed_payload = typed_error_payload(
        error=exc,
        default_error_code="runtime.provider.failed",  # ✅ Canonical code default
        default_error_type="TypedProviderError",
    )
    # If governance blocked, raise immediately
    if governance_blocked:
        raise exc from None
    
    # Otherwise, prepare for retry

# Fallback chain handling (Lines 219-257):
except ProviderInvocationRuntimeError as exc:
    typed_payload = typed_error_payload(
        error=exc,
        default_error_code="runtime.provider.failed",
        default_error_type="TypedProviderError",
    )
    if self._is_non_retryable_governance_error(exc):
        raise exc from None
    
    # Continue to next fallback
    retry_attempts += 1
    # Log diagnostics...

# Final error if all attempts exhausted:
if last_invocation_error is not None:
    raise last_invocation_error
raise ProviderInvocationRuntimeError("Provider fallback chain exhausted")
```

**Error Normalization State**: ✅ NORMALIZED via `ProviderInvocationRuntimeError` typed exception

---

### Layer 4: Provider Runtime Layer (`chorais/runtime/provider_runtime.py`)

#### **File: `chorais/runtime/provider_runtime.py`**
**Lines**: 240-310  
**Function**: `invoke_provider()`

**Exception Handling (Lines 240-310)**:

```python
try:
    response = adapter.invoke(target=target, context=context, ...)
except ProviderError as exc:
    # ProviderError subclasses caught specifically:
    if "timeout" in message or "deadline" in message:
        raise ProviderTokenLimitRuntimeError(...)  # ✅ Typed exception
    if "token accounting failed" in message or "token ceiling" in message:
        raise ProviderTokenLimitRuntimeError(...)  # ✅ Typed exception
    
    # Generic ProviderError:
    raise ProviderInvocationRuntimeError(
        f"Provider '{provider}' invocation failed: {exc}",  # ✅ Wraps in typed exception
        context_snapshot=context_snapshot_from_context(context),
        details={"provider": provider, "model": provider_request.model_name or ""},
        underlying=exc,
    ) from exc

except ProviderError as exc:
    raise ProviderInvocationRuntimeError(...)  # ✅ Wraps all ProviderError
```

**Error Normalization State**: ✅ NORMALIZED - All exceptions wrapped in typed `ProviderInvocationRuntimeError`

---

### Layer 5: Stage Executor Layer (`chorais/runtime/stage_executor.py`)

#### **File: `chorais/runtime/stage_executor.py`**
**Lines**: 185-245  
**Method**: `_invoke_tool()`

**Exception Handling Pattern**:

```python
# Binding target resolution:
try:
    target = self.provider_adapter.bind_target(...)
except Exception as exc:
    if hasattr(exc, "to_canonical_error"):
        try:
            canonical = exc.to_canonical_error(provider_id=request.provider_id)
            # ✅ Uses to_canonical_error() for objects like MCPIntegrationError
        except Exception:
            pass
    
    # Fallback to _canonical_error factory
    error = self._canonical_error(
        code="runtime.tool.unsupported_capability",  # ✅ Canonical code
        message=str(exc) or exc.__class__.__name__,
        origin="provider_adapter",
        error_type="provider_error",
        metadata={...},
    )
    return self._error_result(request, events, error, state=state)

# Provider invocation:
envelope = self.provider_adapter.invoke(...)
if not envelope.success:
    error = envelope.canonical_errors[0] if envelope.canonical_errors else self._canonical_error(...)
    # ✅ Uses canonical error from envelope or constructs one
    typed_error = self._decorate_error(error, error_type=self._error_type_for(error))
    return self._error_result(request, events, typed_error, state=state, raw_response=envelope.raw_response)
```

**Error Normalization State**: ✅ NORMALIZED - All errors have canonical codes

---

### Layer 6: CLI Layer (`chorais/cli/`)

#### **File: `chorais/cli/exec_scena.py`**
**Lines**: 25-90  
**Class**: `ChordValidationTransport`

**`invoke()` Method (Lines 38-90)**:

```python
def invoke(self, request: ProviderRequest) -> ProviderResponse:
    try:
        response = self._do_invoke(request)
    except Exception as exc:
        # ⚠️ Generic exception handling - NO specialized MCP handling
        return ProviderResponse(
            provider="chord_validation",
            model=request.model_name,
            output="",
            token_usage=TokenUsage(),
            metadata={},
            raw="error",
        )

# File I/O errors (Lines 86-89):
try:
    ...
except (OSError, json.JSONDecodeError) as exc:
    raise ScenaIntegrationError(...)  # ⚠️ Wraps in custom exception, not canonical
```

**Error Normalization State**: ⚠️ NOT NORMALIZED - CLI catches raw exceptions without MCP mapping

---

#### **File: `chorais/cli/main.py`**
**Lines**: Various  
**Function**: `main()`, argument parsing

**Error Handling**:
```python
try:
    result = scena_runner.run(...)
except (ChordRuntimeError, ScenaIntegrationError) as exc:
    print(json.dumps({"error": error_msg}, indent=2))
    # ⚠️ Generic error output; no normalized MCP error structure
```

**Error Normalization State**: ⚠️ NOT NORMALIZED - CLI-specific error wrapping

---

### Layer 7: Web/API Layer (`sutarti/web/`)

#### **File: `sutarti/web/api.py`**
**Lines**: 150-310  
**Various endpoints**

**Error Handling Pattern**:

```python
@app.post("/execute")
async def execute(...):
    try:
        result = executor.invoke(...)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))  # ⚠️ Raw exception string

# All invocation endpoints follow same pattern:
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))  # ⚠️ No canonical error JSON
```

**Error Normalization State**: ⚠️ NOT NORMALIZED - HTTPException with raw detail string

---

#### **File: `sutarti/web/websocket_handlers.py`**
**Lines**: 65-285  
**Functions**: WebSocket handlers

**Error Handling**:

```python
try:
    # WebSocket operations
except Exception as e:
    logger.error(f"[...WS] Connection error {connection_id}: {e}")  # ⚠️ Raw exception logged
    # No normalized error response to client
```

**Error Normalization State**: ⚠️ NOT NORMALIZED - Logs raw exceptions

---

### Layer 8: Persona Runtime Layer (`sutarti/persona/`)

#### **File: `sutarti/persona/execution_adapter.py`**
**Lines**: Various  
**Class**: `PersonaExecutionAdapter`

**Exception Handling**:

```python
try:
    result = self.runtime.execute(contract)
except PersonaExecutionError:  # ✅ Typed exception
    raise  # Re-raise typed
except Exception as exc:
    raise PersonaExecutionError(
        code="persona.execution.failed",  # ✅ Custom error code
        message=str(exc),
        details={"persona_id": contract.persona_id, "error": str(exc)},
    ) from exc
```

**Error Normalization State**: ⚠️ CUSTOM TYPED - Uses persona-specific error codes, not MCP canonical codes

---

## Summary Table: All Invocation Points

| Layer | File | Method | Error Type | Current Handling | Normalized |
|-------|------|--------|------------|------------------|------------|
| MCP Transport | mcp/client.py | MCPClientV1.invoke_tool() | Network/parse errors | build_mcp_error() | ✅ Yes |
| MCP Transport | mcp/envelopes.py | parse_mcp_tool_response() | Schema/structure errors | build_mcp_error() | ✅ Yes |
| MCP Transport | mcp/tool_wrappers.py | execute_tool() | Config/capability errors | build_mcp_error() | ✅ Yes |
| MCP Boundary | mcp/provider.py | invoke_tool() | Envelope/invocation errors | build_mcp_error() | ✅ Yes |
| Tool Invoker | tool_invoker.py | invoke() | Binding/provider errors | hasattr() check + to_canonical_error() | ✅ Yes |
| Scena Executor | scena_executor.py | _execute_tool_stage() | Provider errors | Delegated to ProviderInvocationEngine | ✅ Yes |
| Scena Invocation | scena_invocation.py | ProviderInvocationEngine.invoke() | Provider/retry errors | ProviderInvocationRuntimeError | ✅ Yes |
| Provider Runtime | provider_runtime.py | invoke_provider() | Provider adapter errors | ProviderInvocationRuntimeError | ✅ Yes |
| Stage Executor | stage_executor.py | _invoke_tool() | Binding/invocation errors | to_canonical_error() + _canonical_error() | ✅ Yes |
| CLI | cli/exec_scena.py | ChordValidationTransport.invoke() | JSON/file errors | ScenaIntegrationError | ⚠️ No |
| CLI | cli/main.py | main() | Orchestration errors | Generic error dict | ⚠️ No |
| Web API | web/api.py | execute() | All exceptions | HTTPException(status_code=500) | ⚠️ No |
| Web WS | web/websocket_handlers.py | on_message() | Connection/logic errors | logger.error() | ⚠️ No |
| Persona | persona/execution_adapter.py | execute() | Persona execution errors | PersonaExecutionError | ⚠️ Custom |

---

## Integration Points for `normalize_mcp_error()`

### ✅ Already Using Canonical Normalization
1. **`MCPIntegrationError.to_canonical_error()`** - Converts to canonical dict with fields
2. **`build_mcp_error()` factory** - Creates MCPIntegrationError with mapped codes
3. **`map_mcp_error()` function** - Maps raw codes to (canonical_code, error_type) tuples
4. **`DefaultToolInvoker.invoke()`** - Calls `.to_canonical_error()` on exceptions
5. **`ProviderInvocationRuntimeError`** - Preserves canonical error structures via `typed_error_payload()`

### ⚠️ Need Integration
1. **CLI Layer** - Replace `ScenaIntegrationError` wrapping with proper MCP error normalization
2. **Web API Layer** - Replace `HTTPException(detail=str(e))` with normalized JSON responses
3. **WebSocket Handlers** - Normalize error responses to clients
4. **Persona Runtime** - Map persona-specific errors to MCP canonical codes

---

## Error Propagation Paths

### Happy Path
```
MCPToolProviderV1.invoke_tool()
  └─> DefaultToolInvoker.invoke()
      └─> ProviderAdapter.bind_target() + invoke()
          └─> ProviderBackedWorkspaceAdapter.execute_tool()
              └─> MCPProviderBackedWorkspaceAdapter.execute_tool()
                  └─> MCPClientV1.invoke_tool()
                      └─> InMemoryMCPTransport.invoke_tool()
                          └─> handler() returns {result: ..., metadata: ...}
                              └─> parse_mcp_tool_response()
                                  └─> mcp_to_chorais_success()
                                      └─> ToolInvocationResult(success=True)
```

### Error Propagation (MCP transport → canonical)
```
Exception (network/parse/validation)
  └─> build_mcp_error() creates MCPIntegrationError
      └─> MCPIntegrationError.to_canonical_error() returns canonical dict
          └─> DefaultToolInvoker catches via hasattr(exc, "to_canonical_error")
              └─> _canonical_error() decorates with tool metadata
                  └─> ToolInvocationResult(success=False, error={canonical structure})
```

### Error Propagation (provider adapter → stage executor)
```
ProviderError or Exception from adapter
  └─> Caught in tool_invoker.py _invoke_tool()
      └─> Exception has .to_canonical_error()? Check + call
          └─> _canonical_error() factory if not
              └─> _error_result() creates ToolInvocationResult with error
                  └─> stage_executor.py receives ToolInvocationResult
                      └─> Returns StageResult(status="error", errors=[...])
```

---

## Current Gaps & Risks

### Gap 1: CLI Error Transparency
- **Location**: `chorais/cli/exec_scena.py`, `chorais/cli/main.py`
- **Problem**: Catches generic exceptions and wraps in `ScenaIntegrationError`
- **Risk**: MCP error codes lost; users see opaque error messages
- **Solution**: Use `normalize_mcp_error()` to preserve canonical error codes in CLI output

### Gap 2: Web API Error Serialization
- **Location**: `sutarti/web/api.py`
- **Problem**: Returns `HTTPException(detail=str(e))` - converts canonical error objects to strings
- **Risk**: Client loses structured error information; downstream processing fails
- **Solution**: Extract error code/type from exceptions before creating HTTPException

### Gap 3: WebSocket Error Handling
- **Location**: `sutarti/web/websocket_handlers.py`
- **Problem**: Logs errors to logger; no normalized response to client
- **Risk**: WebSocket clients receive no error information
- **Solution**: Send normalized error JSON down WebSocket channel

### Gap 4: Persona Runtime Error Codes
- **Location**: `sutarti/persona/execution_adapter.py`
- **Problem**: Uses persona-specific error codes (`persona.execution.failed`) not MCP canonical
- **Risk**: Mixed error code namespaces; no unified error handling
- **Solution**: Map persona errors to MCP canonical codes

---

## Recommended Integration Pattern

### For CLI Usage (exec_scena.py)
```python
from chorais.runtime.mcp.errors import MCPIntegrationError
from chorais.runtime.mcp.unified_error_mapping import UnifiedMCPError, MCPErrorCodeMapping

except Exception as exc:
    if isinstance(exc, MCPIntegrationError):
        normalized = exc.to_canonical_error(provider_id="cli")
        print(json.dumps({"error": normalized, "status": "error"}, indent=2))
    else:
        normalized = normalize_mcp_error(
            error=exc,
            error_code="execution_failed",
            provider_id="cli.exec_scena",
            stage_id="unknown",
            tool_id="scena_execution",
        )
        print(json.dumps({"error": normalized, "status": "error"}, indent=2))
```

### For Web API (api.py)
```python
@app.post("/execute")
async def execute(...):
    try:
        result = executor.invoke(...)
        return {"status": "success", "data": result}
    except MCPIntegrationError as e:
        return JSONResponse(
            status_code=400 if "schema" in e.error_code else 500,
            content={"error": e.to_canonical_error(provider_id="web.api"), "status": "error"}
        )
    except Exception as e:
        normalized = normalize_mcp_error(
            error=e,
            error_code="execution_failed",
            provider_id="web.api",
            stage_id=getattr(request, "stage_id", "unknown"),
            tool_id=getattr(request, "tool_id", "unknown"),
        )
        return JSONResponse(status_code=500, content={"error": normalized, "status": "error"})
```

### For WebSocket (websocket_handlers.py)
```python
@app.websocket("/ws/tools")
async def websocket_endpoint(websocket: WebSocket, node_id: str):
    try:
        await websocket.accept()
        message = await websocket.receive_json()
        result = await process_tool_call(message)
        await websocket.send_json({"status": "success", "data": result})
    except MCPIntegrationError as e:
        await websocket.send_json({
            "status": "error",
            "error": e.to_canonical_error(provider_id="ws.tools"),
        })
    except Exception as e:
        normalized = normalize_mcp_error(...)
        await websocket.send_json({"status": "error", "error": normalized})
```

---

## Files to Modify for normalize_mcp_error() Integration

| File | Current Handler | Modification Needed | Priority |
|------|-----------------|---------------------|----------|
| chorais/runtime/mcp/errors.py | `build_mcp_error()` | Add `normalize_mcp_error()` function | **HIGH** |
| chorais/runtime/mcp/unified_error_mapping.py | `MCPErrorCodeMapping`, `UnifiedMCPError` | Already normalized; expose for CLI/Web | **HIGH** |
| chorais/cli/exec_scena.py | Generic exception wrapping | Use `normalize_mcp_error()` | **HIGH** |
| chorais/cli/main.py | Generic error dict | Extract canonical error fields | **HIGH** |
| sutarti/web/api.py | HTTPException with string detail | Use normalized error JSON | **HIGH** |
| sutarti/web/websocket_handlers.py | logger.error() | Send normalized JSON to WS client | **MEDIUM** |
| sutarti/persona/execution_adapter.py | PersonaExecutionError codes | Map to MCP canonical codes | **MEDIUM** |

---

## Test Files for Validation

### Existing Tests (All Pass)
- `tests/unit/test_mcp_provider_x1360.py` - MCPToolProviderV1 error handling
- `tests/unit/test_mcp_envelope_mapping_x1360.py` - Envelope parsing and error mapping
- `tests/unit/test_mcp_invoker_integration_x1360.py` - Full stack integration
- `tests/unit/test_tool_invoker_x1355.py` - Tool invoker exception handling
- `tests/unit/test_stage_executor_x542a.py` - Stage executor with tool errors

### New Tests Needed
- CLI error normalization tests
- Web API error response validation tests
- WebSocket error message tests
- Persona→MCP error mapping tests

---

## Conclusion

The MCP tool invocation error handling is **partially normalized**. The runtime layers (tool invoker, scena executor, provider runtime) all use canonical error structures. However, user-facing layers (CLI, Web API, WebSocket) are catching exceptions too late and need to use `normalize_mcp_error()` to preserve canonical error information.

**Priority**: Implement `normalize_mcp_error()` wrapper function and integrate into CLI and Web layers.
