# Presence Plugin Page Loading Test Specification (CEIT-2.8.4.6)

## Overview
Tests for dynamic plugin page loading and rendering. Validates:
- Plugin page metadata fetching
- Dynamic Svelte component imports
- Route resolution
- RBAC enforcement
- Loading/error states
- Live channel subscription

## Test: Load Plugin Metadata

### Setup
1. Open Presence application
2. Navigate to Plugins section

### Action
1. Fetch plugin metadata from `GET /api/runtime/plugins`
2. Parse response

### Expected
- Response includes all installed plugins
- Each plugin has: name, version, description, roles, ui, live
- UI section contains pages, panels, widgets
- Live section contains channels list
- Response filters by user's roles (RBAC)

### Verification
```javascript
GET /api/runtime/plugins (user: viewer)
Response:
{
  "plugins": [
    {
      "name": "analytics_plugin",
      "version": "1.0.0",
      "roles": ["viewer", "operator"],
      "ui": {
        "pages": [
          {
            "id": "analytics_dashboard",
            "title": "Analytics Dashboard",
            "component": "pages/AnalyticsDashboard.svelte",
            "route": "/plugins/analytics_plugin"
          }
        ],
        ...
      },
      ...
    }
  ]
}
```

---

## Test: Dynamic Plugin Page Loading

### Setup
1. Plugin metadata fetched
2. User has access to `analytics_plugin`

### Action
1. Click plugin page link or navigate to `/plugins/analytics_plugin`
2. Component dynamically imports using:
   ```typescript
   import(`../../plugins/analytics_plugin/pages/AnalyticsDashboard.svelte`)
   ```
3. Component renders

### Expected
- Component loads within 500ms
- Page title matches plugin metadata
- Component HTML renders
- No console errors
- Proper CSS scoping (no style bleed)

### States
1. **Loading**: Spinner shown, "Loading plugin..."
2. **Loaded**: Component displayed
3. **Error**: Error message + retry button

---

## Test: Plugin Page RBAC Enforcement

### Setup
1. Viewer user logged in
2. Admin-only plugin exists

### Action
1. Try to navigate to admin plugin page: `/plugins/admin_plugin`
2. Observe access check

### Expected
- Navigation redirects to `/plugins` (denied)
- Error message: "Access denied to plugin"
- Page not fetched or rendered

### Roles Tested
- Viewer → Viewer plugins: ✓
- Viewer → Admin plugins: ✗
- Operator → Operator plugins: ✓
- Operator → Admin plugins: ✗
- Admin → Any plugin: ✓

---

## Test: Multiple Plugin Pages

### Setup
1. Plugin with 2 pages defined:
   ```yaml
   ui:
     pages:
       - id: page1
         route: /plugins/my_plugin/page1
       - id: page2
         route: /plugins/my_plugin/page2
   ```

### Action
1. Navigate to `/plugins/my_plugin/page1`
2. Page loads
3. Navigate to `/plugins/my_plugin/page2`
4. Page switches

### Expected
- First page renders
- Switching is smooth (< 200ms)
- Both pages render correctly
- No memory leaks (old page cleaned up)

---

## Test: Plugin Page with Live Events

### Setup
1. Plugin page loaded
2. Live channels defined:
   ```yaml
   live:
     channels:
       - "plugin:my_plugin:events"
   ```

### Action
1. Page renders
2. Subscribe to plugin live channel
3. Receive event from backend
4. Event displayed in page

### Expected
- Subscription succeeds
- Event appears within 100ms (WebSocket) or 2s (polling)
- Page updates without reload
- Live indicator shows "● Live" or "● Polling"

---

## Test: Plugin Page Error Handling

### Scenarios

1. **Missing Component File**
   - Component path doesn't exist
   - Expected: Error state with message
   
2. **Invalid Component**
   - Component not Svelte or malformed
   - Expected: Render error, suggestions to check component

3. **Network Error**
   - Fetch plugin metadata fails
   - Expected: Retry button available

4. **Unauthorized**
   - User role insufficient
   - Expected: "Access denied" message, redirect to plugins list

### Verification
- Error message is descriptive
- User can retry
- Console shows helpful debug info

---

## Test: Plugin Page Loading States

### Expected Sequence
1. **Fetch Metadata**: `GET /api/runtime/plugins`
   - Spinner shown
   
2. **Check RBAC**: Verify user has access
   - If denied: show error
   - If allowed: continue

3. **Import Component**: Dynamic `import()`
   - Spinner continues
   
4. **Render**: Display component
   - Spinner disappears
   - Content visible
   
5. **Subscribe Live**: Connect to live channels
   - Connection indicator appears
   - Starts receiving updates

### Timing
- Metadata fetch: < 500ms
- RBAC check: < 50ms
- Component import: < 200ms
- Component render: < 100ms
- Live subscribe: < 100ms
- **Total**: < 1000ms

---

## Test: Plugin Page Routing Determinism

### Setup
1. Plugin page loaded at `/plugins/my_plugin`
2. Multiple routes to same plugin

### Action
1. Navigate directly: `/plugins/my_plugin`
2. Navigate from plugin list
3. Navigate back (browser back button)
4. Each time, same component loads

### Expected
- Same component every time
- Consistent rendering
- State preserved on back (if applicable)
- No race conditions

---

## Test: Plugin Page Component Props

### Setup
1. Plugin page component expects props:
   ```typescript
   export let pluginName = 'my_plugin';
   export let userId = 'user123';
   ```

### Action
1. Page loads
2. Component receives props
3. Component uses props to customize rendering

### Expected
- Props passed correctly
- Component can access props
- Props can be reactive
- Props update trigger re-render

---

## Test: Plugin Page Navigation Within Plugin

### Setup
1. Plugin with multiple pages
2. Navigation within plugin (not using browser nav)

### Action
1. Page 1 displayed
2. Click link to page 2 (Svelte routing, not full reload)
3. Page 2 displays

### Expected
- Navigation is SPA-style (no full page reload)
- Smooth transition (< 200ms)
- State can be preserved
- URL updates correctly

---

## Test: Plugin Page with External Dependencies

### Setup
1. Plugin page imports external library:
   ```javascript
   import Chart from 'chart.js';
   ```

### Action
1. Page loads
2. External dependency fetched and loaded
3. Component uses dependency

### Expected
- Dependency loads successfully
- Component can use it
- No duplicate loading (proper module deduplication)

---

## Test: Plugin Page Cleanup on Unmount

### Setup
1. Plugin page loaded
2. Subscriptions active to live channels
3. Timers/intervals running

### Action
1. Navigate away from plugin page
2. Monitor cleanup

### Expected
- Live subscriptions unsubscribed
- Timers cleared
- Event listeners removed
- No memory leaks after navigation

---

## Test: Plugin Page with Settings/Configuration

### Setup
1. Plugin page with user-configurable options
2. Settings stored in localStorage

### Action
1. Open page
2. Change setting
3. Reload page
4. Setting persists

### Expected
- Settings saved correctly
- Settings restored on reload
- No default values clobbering user preferences

---

## Assertions Checklist
- [ ] Metadata fetched and parsed correctly
- [ ] RBAC enforced (unauthorized users denied)
- [ ] Component loaded within 500ms
- [ ] Component renders without errors
- [ ] Live channels subscribed automatically
- [ ] Error states displayed helpfully
- [ ] Navigation is deterministic and stable
- [ ] Multiple pages switch smoothly
- [ ] No memory leaks on navigation
- [ ] External dependencies load correctly
- [ ] Component props work as expected
- [ ] Loading indicator shown during fetch
