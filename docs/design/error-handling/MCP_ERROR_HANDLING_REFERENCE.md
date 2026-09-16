# MCP Tool Invocation Points - Quick Reference

## Index of All Error Handling Locations

### MCP Core Layer - `chorais/runtime/mcp/`

#### `chorais/runtime/mcp/client.py`
```
Line  11: MCPTransportProtocol (Protocol)
Line  21: InMemoryMCPTransport (dataclass)
Line  38: InMemoryMCPTransport.invoke_tool() - raises ConnectionError (raw, L38, L45)
Line  42: InMemoryMCPTransport.invoke_tool() - raises build_mcp_error (L49)
Line  58: MCPClientV1.list_tools() - catches ConnectionError/TimeoutError/OSError (L61-62)
Line  74: MCPClientV1.invoke_tool() - MAIN ENTRY POINT
  L81-84: try: response = self.transport.invoke_tool(...)
  L85:    except MCPIntegrationError: raise (re-raise normalized)
  L86-87: except ConnectionError|TimeoutError|OSError: build_mcp_error("server_unreachable")
  L88:    except Exception: build_mcp_error("execution_failed")
  L91-99: Strict replay validation with build_mcp_error("replay_malformed")
```

#### `chorais/runtime/mcp/envelopes.py`
```
Line  20: MCPToolDescriptor.from_mapping() - build_mcp_error("invalid_envelope") L23, L25
Line  42: chorais_to_mcp_envelope() - error envelope construction L60-72
Line  95: mcp_to_chorais_success() - error field mapping L96
Line 129: mcp_error_to_chorais_error() - maps MCP error to canonical
  L130:   code = str(mcp_error.get("code") or "execution_failed")
  L132:   mapped = build_mcp_error(code=code, ...)
  L133-139: Returns canonical error dict
Line 142: parse_mcp_tool_response() - CRITICAL ERROR HANDLING
  L144-146: Invalid envelope: build_mcp_error("invalid_envelope")
  L148-154: MCP error response: mcp_error_to_chorais_error() then raise MCPIntegrationError
  L156-158: Missing result: build_mcp_error("invalid_envelope")
```

#### `chorais/runtime/mcp/errors.py`
```
Line   9: map_mcp_error() - maps raw codes to (canonical_code, error_type) tuples
  L10-27: Complete mapping table
Line  30: MCPIntegrationError (dataclass)
  L31-35: Fields: error_code, error_message, error_type, metadata
  L37-50: to_canonical_error() - returns canonical error dict
Line  52: build_mcp_error() - factory creating MCPIntegrationError
```

#### `chorais/runtime/mcp/tool_wrappers.py`
```
Line  23: MCPProviderBackedWorkspaceAdapter (dataclass)
Line  56: execute_tool() - WORKSPACE ADAPTER INVOCATION
  L59:    if config is None: build_mcp_error("provider_not_found")
  L61:    if not config.enabled: build_mcp_error("provider_disabled")
  L63-65: try/except KeyError: build_mcp_error("tool_not_found")
  L71:    if descriptor is None: build_mcp_error("capability_mismatch")
  L73-83: Invokes self.client.invoke_tool() - error handling in MCPClientV1
  L85-95: Calls mcp_to_chorais_success() - success envelope mapping
```

#### `chorais/runtime/mcp/provider.py`
```
Line  15: MCPToolProviderV1 (dataclass) - MCP-FACING PROVIDER
Line  40: invoke_tool() - RECEIVES MCP ENVELOPE
  L44-51: Schema validation (inline error returns, not exceptions)
  L52-60: Schema validation for tool_input
  L63-77: try/except when building ToolInvocationRequest
    L75:  except Exception: build_mcp_error("invalid_envelope")
  L80-81: result = self.invoker.invoke(request, ...)
  L82:    return chorais_to_mcp_envelope(result) - maps to MCP response
```

#### `chorais/runtime/mcp/unified_error_mapping.py`
```
Line  20: ErrorSeverity, ErrorType type hints
Line  45: MCPErrorCodeMapping (class)
  L48-76: MAPPINGS dict - complete error code table
  L79-82: map_error_code() - normalization function
Line  86: UnifiedMCPError (frozen dataclass)
  L103-121: Fields including trace_hash for determinism
  L123-143: to_json() method for serialization
```

---

### Tool Invoker Layer - `chorais/runtime/`

#### `chorais/runtime/tool_invoker.py`
```
Line  35: ToolInvokerProtocol (Protocol)
Line  56: DefaultToolInvoker (dataclass)
Line 140: invoke() - MAIN ENTRY POINT FOR TOOLS
  L151-162: try/except when resolving capabilities
  L185-217: try/except when binding target
    L197-202: Check hasattr(exc, "to_canonical_error")
    L199:     canonical = exc.to_canonical_error(provider_id=...)
    L205-209: Fallback: _canonical_error("runtime.tool.unsupported_capability", ...)
  L229-242: Provider invocation result error handling
  L245-277: Output validation and error handling
  L280-304: Replay metadata validation with specific errors
```

---

### Scena Execution Layer - `chorais/runtime/`

#### `chorais/runtime/scena_executor.py`
```
Line  34: ScenaGraphNormalizationError, ScenaGraphCycleError, etc. - custom exceptions
Line 767: _execute_provider_node() 
  L767-820: invoke_result = self._provider_engine.invoke(...)
    Returns ProviderInvocationResult with error handling via ProviderInvocationEngine
```

#### `chorais/runtime/scena_invocation.py`
```
Line  21: ProviderInvocationEngine (class)
Line  59: invoke() - SCENA PROVIDER INVOCATION ENGINE
  L105-193: Main invocation loop with retry/fallback
    L109:   response = invoke_provider(context, selected_provider, request)
    L145-146: except ProviderInvocationRuntimeError as exc
    L147:   governance_blocked = self._is_non_retryable_governance_error(exc)
    L148-156: typed_error_payload() extracts/normalizes error
  L219-257: Fallback chain with exception handling
  L308-310: Final error if all attempts exhausted
```

---

### Provider Runtime Layer - `chorais/runtime/`

#### `chorais/runtime/provider_runtime.py`
```
Line 240: invoke_provider() - PROVIDER ADAPTER INVOCATION
  L280-310: try/except with multiple ProviderError types
    L284-287: Token limit errors: raise ProviderTokenLimitRuntimeError
    L292:     Generic: raise ProviderInvocationRuntimeError
    L305-310: catch ProviderError: raise ProviderInvocationRuntimeError
```

---

### Stage Executor Layer - `chorais/runtime/`

#### `chorais/runtime/stage_executor.py`
```
Line  41: StageExecutor (dataclass)
Line 189: _invoke_tool() - STAGE-LEVEL TOOL INVOCATION
  L195-217: try/except when binding target
    L204-209: Check hasattr(exc, "to_canonical_error")
    L210-216: Fallback: _canonical_error()
  L228-242: Provider invocation error handling
    L230-231: envelope.success check
    L233-238: Error response with canonical error
  L245-304: _validate_provider_output() - output validation errors
```

---

### CLI Layer - `chorais/cli/`

#### `chorais/cli/exec_scena.py`
```
Line  25: ScenaIntegrationError (custom exception)
Line  38: ChordValidationTransport.invoke() - ⚠️ GENERIC EXCEPTION HANDLING
  L86-89: try/except: raises ScenaIntegrationError (not normalized)
```

#### `chorais/cli/main.py`
```
Line  15: Imports ChordRuntimeError, ScenaIntegrationError
Line  Various: Try/except blocks catching and converting to error dicts
  ⚠️ No MCP error normalization in CLI handlers
```

---

### Web/API Layer - `sutarti/web/`

#### `sutarti/web/api.py`
```
Line  21: from fastapi import HTTPException
Line  Various: All endpoints follow pattern:
  try:
      result = executor.invoke(...)
      return result
  except Exception as e:
      raise HTTPException(status_code=500, detail=str(e))
  
  ⚠️ NO CANONICAL ERROR NORMALIZATION
  ⚠️ ALL ERRORS RETURN HTTP 500
```

#### `sutarti/web/websocket_handlers.py`
```
Line  69: logger.error(f"[PresenceWS] Failed to establish connection {connection_id}")
Line  150: logger.error(f"[ObservabilityWS] Connection error {connection_id}: {e}")
  
  ⚠️ EXCEPTIONS ONLY LOGGED; NO CLIENT ERROR RESPONSE
```

---

### Persona Runtime Layer - `sutarti/persona/`

#### `sutarti/persona/execution_adapter.py`
```
Line  142-161: try/except with PersonaExecutionError
    L143:   except PersonaExecutionError: raise
    L154-161: except Exception: raise PersonaExecutionError (custom codes)
  
  ⚠️ USES PERSONA-SPECIFIC ERROR CODES, NOT MCP CANONICAL
```

---

## Error Code Mapping Reference

### Schema Errors (schema_error)
- `runtime.schema.invalid_envelope` ← invalid_envelope, malformed_envelope
- `runtime.schema.invalid_arguments` ← invalid_arguments, schema_error

### Binding Errors (binding_error)
- `runtime.binding.capability_mismatch` ← tool_not_found, capability_mismatch
- `runtime.binding.provider_not_found` ← provider_not_found
- `runtime.binding.provider_disabled` ← provider_disabled

### Provider Errors (provider_error)
- `runtime.provider.unreachable` ← server_unreachable, connection_error, timeout

### Execution Errors (execution_error)
- `runtime.replay.malformed_metadata` ← replay_malformed, replay_metadata_missing
- `runtime.execution.invocation_failed` ← execution_failed, invocation_failed (DEFAULT)

---

## Exception Classes That Implement to_canonical_error()

1. **MCPIntegrationError** (chorais/runtime/mcp/errors.py)
   - Called by: DefaultToolInvoker, StageExecutor
   - Returns: Canonical error dict with provider_id

2. **ProviderBackedToolError** (chorais/runtime/provider_backed_tools.py)
   - Has to_canonical_error() method
   - Used in provider-backed execution path

3. **IntrinsicToolError** (chorais/runtime/intrinsic_tools.py)
   - Has to_canonical_error() method
   - Used in intrinsic tool execution path

---

## Integration Checklist for normalize_mcp_error()

- [ ] Create `normalize_mcp_error()` function in `chorais/runtime/mcp/errors.py`
- [ ] Integrate into `chorais/cli/exec_scena.py` error handlers
- [ ] Integrate into `chorais/cli/main.py` error handlers  
- [ ] Integrate into `sutarti/web/api.py` endpoint error handlers
- [ ] Integrate into `sutarti/web/websocket_handlers.py` error handlers
- [ ] Document integration pattern in docstring
- [ ] Add unit tests for CLI layer error normalization
- [ ] Add integration tests for Web API error responses
- [ ] Add WebSocket error response tests
- [ ] Map persona error codes to MCP canonical codes

---

## Files NOT Requiring Changes (Already Normalized)

✅ chorais/runtime/mcp/client.py
✅ chorais/runtime/mcp/envelopes.py
✅ chorais/runtime/mcp/errors.py
✅ chorais/runtime/mcp/tool_wrappers.py
✅ chorais/runtime/mcp/provider.py
✅ chorais/runtime/mcp/unified_error_mapping.py
✅ chorais/runtime/tool_invoker.py
✅ chorais/runtime/stage_executor.py
✅ chorais/runtime/scena_executor.py
✅ chorais/runtime/scena_invocation.py
✅ chorais/runtime/provider_runtime.py

---

## Files REQUIRING Changes (Not Normalized)

⚠️ chorais/cli/exec_scena.py - Use normalize_mcp_error() in exception handlers
⚠️ chorais/cli/main.py - Preserve canonical error fields in output
⚠️ sutarti/web/api.py - Serialize canonical errors to JSON response
⚠️ sutarti/web/websocket_handlers.py - Send normalized errors to WebSocket clients
⚠️ sutarti/persona/execution_adapter.py - Map persona errors to MCP codes
