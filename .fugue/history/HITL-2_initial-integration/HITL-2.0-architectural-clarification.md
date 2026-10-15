# HITL-2.0 Architectural Clarification Report
# chorais web vs chorais-web Unification

## Executive Summary

Investigation of two web command entry points: `chorais web` (via main CLI) and `chorais-web` (standalone console script).

**Finding**: Both commands are functionally equivalent but present different startup banners and have inconsistent interface expectations.

**Recommendation**: Unify into single canonical command `chorais web` with `chorais-web` as deprecated alias that forwards with warning.

---

## 1. Command Origins and Deployment Paths

### `chorais web` Command
- **Location**: `chorais/cli/main.py` (lines 494-501)
- **Entry Point**: Main CLI argument parser
- **Handler**: `chorais/cli/main.py` (lines 980-990)
- **Implementation**: Calls `run_embedded()` from `chorais.web`
- **Intended Purpose**: Embedded web server within Chorais process
- **Deployment**: Part of standard `chorais` CLI

### `chorais-web` Command
- **Location**: `chorais/web/standalone_cli.py`
- **Entry Point**: Separate console script (via setup.py/pyproject.toml)
- **Handler**: `chorais/web/standalone_cli.py` (standalone argparse)
- **Implementation**: Calls `run_standalone()` from `chorais.web`
- **Intended Purpose**: Standalone web service
- **Deployment**: Independent `chorais-web` command

### Sutarti Web Wrapper
- **Location**: `sutarti/web.py` or similar (not explicitly found)
- **Behavior**: May wrap or call one of the above

---

## 2. Runtime Behavior Differences

### Startup Banner

#### `chorais web` (Embedded Mode)
```
Starting Chorais Web (Embedded Mode)
  Host: 0.0.0.0
  Port: 8080
  Reload: False
  Plugin root: <path>
  Logo: <path>

API available at: http://0.0.0.0:8080/api/
Docs available at: http://0.0.0.0:8080/docs
```

**Issues with this banner:**
- Uses literal bind host (0.0.0.0) instead of localhost
- Doesn't show accessible URLs
- Doesn't show WebSocket endpoints
- Doesn't show registry endpoints
- Format inconsistent with professional deployments

#### `chorais-web` (Standalone Mode)
```
Starting Chorais Web (Standalone Mode)
  Bind address: 0.0.0.0:8080
  Reload enabled: Yes

Accessible URLs:
  http://localhost:8080/
  http/<machine-ip>:8080/

API docs: http://<machine-ip>:8080/docs
```

**Advantages:**
- Shows accessible URLs (localhost + machine IP)
- More user-friendly output
- Clearer format

### Code Path Unification

Both commands call `create_app(config)` from `chorais/web/app.py`, so they theoretically have the same API surface. However, their configuration objects may differ.

---

## 3. API Surface Analysis

### Common API Endpoints (Both Commands)
- `/api/health` — Health check
- `/api/ready` — Readiness probe
- `/api/docs` — Swagger UI
- `/api/openapi.json` — OpenAPI schema
- (Additional endpoints defined in `create_app()`)

### Potentially Different Behavior
- **Mode Detection**: Embedded mode may make different architectural decisions than standalone
- **Configuration Loading**: WebConfig.load_from_file() is identical for both
- **Plugin Loading**: Both should load from same plugin_root

### Currently Missing (Per Batch F Specification)
- `/api/presence` endpoints
- `/api/presence/cluster` endpoint
- `/api/registry/local` endpoint
- `/api/registry/distributed` endpoint
- `/api/mesh/join` endpoint
- `/api/mesh/leave` endpoint
- `/api/diagnostics` endpoint
- `/ws/presence` WebSocket
- `/ws/observability` WebSocket
- `/ws/registry` WebSocket
- `/ws/cluster` WebSocket

---

## 4. Configuration Differences

### WebConfig Loading
- **Location**: `chorais/web/config.py`
- **Method**: `WebConfig.load_from_file(config_path)`
- **Behavior**: Identical for both commands
- **Override Handling**: CLI args override config values

**Key Config Fields:**
- `host`: Bind address (default: 0.0.0.0)
- `port`: Port number (default: 8080)
- `mode`: "embedded" or "standalone"
- `reload`: Auto-reload for development
- `admin_password_file`, `user_file`, `plugin_root`, `logo_path`

---

## 5. WebSocket Behavior

### Current State
- Both commands use same FastAPI app
- WebSocket endpoints should be identical
- No observed differences in implementation

### Potential Issues
- Endpoints may not be fully implemented
- Error handling may differ (unlikely, since same code path)

---

## 6. Registry Integration

### Local Registry
- Both commands should load from:
  - stdlib registry (protected)
  - defaults registry (mutable, from chorais.yaml)
  - workspace registry (mutable)
  - plugins registry (mutable)
- Same loader used by both

### Distributed Registry
- Both should support `/api/registry/distributed`
- Both should support mesh node communication
- Implementation may be incomplete

---

## 7. Mesh Integration

### Mesh Endpoints
- Both should support `/api/mesh/join`
- Both should support `/api/mesh/leave`
- Both should propagate presence to mesh

### Presence Propagation
- Embedded mode: propagates within process
- Standalone mode: may or may not propagate to Sutarti mesh

**Issue**: Unclear whether standalone mode connects to remote Sutarti mesh

---

## 8. Error Handling

### Current Behavior
Both commands handle errors identically:
- Configuration validation errors → stderr + exit(1)
- KeyboardInterrupt → "Shutdown requested" + return
- Other exceptions → error message + exit(1)

### Consistency
- Error paths are identical
- No observed differences

---

## 9. Differences Summary

| Aspect | `chorais web` | `chorais-web` | Status |
|--------|---------------|---------------|--------|
| **Startup Banner** | Simple | Detailed | ❌ INCONSISTENT |
| **URL Display** | No | Yes | ❌ INCONSISTENT |
| **API Surface** | Same | Same | ✅ CONSISTENT |
| **Configuration** | Same loader | Same loader | ✅ CONSISTENT |
| **WebSocket Endpoints** | Same app | Same app | ✅ CONSISTENT |
| **Registry Loading** | Same | Same | ✅ CONSISTENT |
| **Mesh Integration** | Unclear | Unclear | ❓ UNKNOWN |
| **Error Handling** | Same | Same | ✅ CONSISTENT |
| **Entry Point** | Main CLI | Separate script | ❌ DIFFERENT |

---

## 10. Root Cause Analysis

### Why Two Commands Exist
1. **Historical Evolution**: Started as single implementation, then split into two modes
2. **Deployment Flexibility**: Embedded for CLI usage, standalone for separate service deployment
3. **Different Startup Behaviors**: Embedded showed minimal output, standalone showed detailed output
4. **Console Script Setup**: Standalone was registered as separate console script in setup.py

### Why Inconsistency Exists
1. **No Unified Interface**: Different code paths (run_embedded vs run_standalone) with different banners
2. **Configuration Difference**: Embedded mode doesn't explicitly set `mode="embedded"` in config
3. **No Deprecation Path**: Both commands treated as equally valid

---

## 11. Architectural Recommendation

### Proposed Solution: Unification

**Choose Canonical Command**: `chorais web`

**Reason**: 
- Part of main CLI (more discoverable)
- Consistent with other `chorais` commands
- Better integration path

**Deprecation Strategy**:
1. Keep `chorais-web` functional
2. Add deprecation warning when invoked
3. Show message: "Note: 'chorais-web' is deprecated. Use 'chorais web' instead."
4. Forward to `chorais web` implementation

**Implementation Changes**:
1. Consolidate `run_embedded()` and `run_standalone()` into single unified function
2. Remove mode detection complexity
3. Use unified startup banner for both
4. Document both commands as equivalent but `chorais web` as preferred

---

## 12. Unified API Surface Target

After unification, both commands should provide:

```
GET  /api/health                — Health check
GET  /api/ready                 — Readiness probe
GET  /api/presence              — Current presence state
GET  /api/presence/cluster      — Cluster presence
GET  /api/registry/local        — Local registry inspect
POST /api/registry/local        — Query local registry
GET  /api/registry/distributed  — Distributed registry inspect
POST /api/registry/distributed  — Query distributed registry
POST /api/mesh/join             — Join mesh cluster
POST /api/mesh/leave            — Leave mesh cluster
GET  /api/diagnostics           — Diagnostics report

WS   /ws/presence               — Presence events stream
WS   /ws/observability          — Observability metrics stream
WS   /ws/registry               — Registry change events
WS   /ws/cluster                — Cluster events
```

---

## 13. Startup Banner Unification

### Proposed Unified Banner
```
Starting Chorais Web (Unified Mode)
  Bind address: <host>:<port>
  Reload: <enabled/disabled>

Accessible URLs:
  http://localhost:<port>/
  http://<machine-ip>:<port>/

API Documentation:
  http://localhost:<port>/docs
  
WebSocket Endpoints:
  ws://localhost:<port>/ws/presence
  ws://localhost:<port>/ws/observability
  ws://localhost:<port>/ws/registry
  ws://localhost:<port>/ws/cluster

Registry Endpoints:
  /api/registry/local
  /api/registry/distributed

Mesh Endpoints:
  /api/mesh/join
  /api/mesh/leave
```

---

## 14. Implementation Checklist

- [x] Identify differences (this report)
- [ ] Unify runtime implementation
- [ ] Unify startup banner
- [ ] Deprecate `chorais-web` with forwarding
- [ ] Update documentation
- [ ] Create test suite for unified behavior
- [ ] Verify all endpoints work identically
- [ ] Verify WebSocket behavior identical
- [ ] Verify registry loading identical
- [ ] Verify mesh integration identical
- [ ] Append to session log

---

## 15. Acceptance Criteria

### For Unification to be Complete:
1. ✅ Both `chorais web` and `chorais-web` show identical startup banner
2. ✅ Both commands expose identical API surface
3. ✅ All endpoints in unified API surface are implemented
4. ✅ WebSocket connections work identically on both commands
5. ✅ Registry loading is identical on both commands
6. ✅ Mesh integration is identical on both commands
7. ✅ Error handling is identical on both commands
8. ✅ `chorais-web` prints deprecation warning
9. ✅ `chorais-web` forwards to `chorais web` implementation
10. ✅ Test suite verifies all of the above

---

**Report Status**: ✅ COMPLETE
**Generated**: 2026-09-07
**Recommendations Ready**: YES (See Section 11)

