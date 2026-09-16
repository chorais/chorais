"""Plugin Hot-Reload Testing Specification (CEIT-2.8.4.7)

Purpose: Verify plugin hot-reload mechanism with deterministic caching and TTL

## Hot-Reload Mechanism

### Plugin Metadata Scanning
1. Backend scans `chorais/web/plugins/` directory
2. Detects plugin manifest files (schema.json, metadata.json)
3. Calculates mtime (modification time) for each file
4. Caches metadata with TTL (default 5 minutes)
5. Frontend fetches metadata with If-None-Match headers
6. Server validates cache freshness using mtime

### Deterministic Caching
- Metadata always returned in same order (sorted by plugin name)
- ETag generated from manifest hash (deterministic JSON)
- Cache TTL prevents excessive rescans
- Frontend caches locally with versioning

### Frontend Hot-Reload
- Registry.ts subscribes to metadata updates
- Loader.ts detects mtime changes
- Updates plugin registry on interval (default 10s)
- Shows loading state during update
- Reloads only changed plugins

## Test Scenarios

### 1. Initial Plugin Load
- Frontend requests `/api/runtime/plugins`
- Backend returns list with metadata
- Frontend caches locally
- UI renders all available plugins
- No duplicate loading

### 2. Plugin Addition
- New plugin added to `chorais/web/plugins/new_plugin/`
- mtime changes on manifest file
- Next metadata poll detects change
- New plugin appears in registry
- UI reflects change without full page reload

### 3. Plugin Update
- Existing plugin manifest modified
- mtime updates for that plugin
- Backend detects change on next scan
- Frontend receives updated metadata
- UI updates plugin definition
- Old version unloaded if in use

### 4. Plugin Removal
- Plugin directory deleted
- mtime detection shows missing plugin
- Backend removes from metadata
- Frontend unloads plugin from registry
- UI shows "unavailable" for dependent components

### 5. TTL Cache Behavior
- First request at T=0: Full scan, cache set to T+300s
- Request at T=10s: Cached response (no rescan)
- Request at T=310s: TTL expired, rescan performed
- mtime unchanged: Cache refreshed, ETag same
- mtime changed: New metadata returned, ETag differs

### 6. Deterministic Ordering
- Multiple plugins retrieved consistently
- Plugins sorted by name in responses
- Order preserved across cache cycles
- UI rendering order stable

### 7. Error Handling
- Invalid manifest file skipped with warning
- Plugin load error doesn't break registry
- Partial registry returned if some plugins fail
- UI shows error banner for failed plugins
- Retry mechanism triggers on next poll

### 8. Concurrent Updates
- Multiple plugin changes at once
- All changes detected in single scan
- Frontend receives consolidated update
- UI updates atomically
- No flickering or partial states

## Expected Behaviors

### Success Path
1. Plugin metadata cached with TTL
2. Frontend polls at regular interval (10s)
3. No changes detected → 304 Not Modified
4. New plugin added
5. Next poll detects mtime change
6. Frontend receives full updated list
7. UI renders new plugin without reload

### Performance
- Cold cache scan: <100ms for 20 plugins
- Hot cache hit: <5ms response
- Frontend caching: No re-renders on same metadata
- mtime check: <1ms per plugin

### Failure Paths
1. Plugin manifest invalid JSON → logged, skipped
2. Metadata scan timeout → cached result used
3. Frontend cache corrupted → re-fetch from backend
4. Plugin load fails → shown as unavailable
5. TTL expired but no changes → 304 response

## Running Tests

```bash
# All plugin tests
cd presence && npm test -- plugins_*.spec.ts

# Hot-reload specific
npx playwright test plugins_live.spec.ts

# Watch mode
npx playwright test --watch

# Debug specific test
npx playwright test plugins_live.spec.ts:20 --debug
```

## Validating Test Results

1. Metadata responds with correct Content-Type
2. ETag header present and consistent
3. Cache-Control headers indicate TTL
4. mtime-based invalidation works
5. Plugin list ordered consistently
6. Failed plugins don't break registry
7. Frontend caches locally
8. UI updates smoothly without reload

## Dark Tests (Edge Cases)

1. Plugin manifest corrupted
2. Very large plugin list (1000+)
3. Rapid plugin add/remove cycle
4. Concurrent requests for same plugin
5. Network failure during metadata fetch
6. TTL cache expired mid-transaction
7. Plugin name conflicts
8. Circular plugin dependencies

## Integration Points

- Backend: `GET /api/runtime/plugins`, mtime detection
- Frontend: Registry.ts, loader.ts, +page.svelte
- Storage: LocalStorage for metadata cache
- Timing: TTL (5min), poll interval (10s)
- Determinism: Sorted JSON, consistent ETag

## Performance Targets

- Metadata response: <50ms (cached) / <200ms (fresh scan)
- Frontend poll overhead: <5ms (no changes)
- Plugin load: <500ms per plugin
- UI render: <100ms update
- Memory: <5MB for 100+ plugins
"""

import sys

if __name__ == "__main__":
    print(__doc__)
