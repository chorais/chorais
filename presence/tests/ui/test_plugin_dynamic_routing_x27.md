# Presence Plugin Dynamic Routing Test Specification (CEIT-2.8.4.6)

## Overview
Tests for dynamic routing to plugin pages. Validates:
- Route generation from plugin metadata
- Route parameter handling
- RBAC enforcement at route level
- Deterministic routing behavior
- Error handling (missing routes, invalid plugins)
- Browser history integration

## Test: Dynamic Route Registration

### Setup
1. Plugin metadata loaded:
   ```yaml
   ui:
     pages:
       - id: dashboard
         route: /plugins/analytics_plugin
         component: pages/Dashboard.svelte
   ```

### Action
1. Parse plugin metadata
2. Register routes dynamically
3. Navigate to `/plugins/analytics_plugin`

### Expected
- Route registered successfully
- Navigation works
- Component loaded for route
- Route visible in browser address bar

---

## Test: Multiple Routes from Single Plugin

### Setup
1. Plugin with 2 pages and 2 routes:
   ```yaml
   ui:
     pages:
       - id: page1
         route: /plugins/my_plugin/overview
         component: pages/Overview.svelte
       - id: page2
         route: /plugins/my_plugin/details
         component: pages/Details.svelte
   ```

### Action
1. Register both routes
2. Navigate to `/plugins/my_plugin/overview`
3. Then navigate to `/plugins/my_plugin/details`

### Expected
- Both routes work
- Each route loads correct component
- Navigation between routes smooth (< 200ms)
- URL updates correctly

---

## Test: Route RBAC Enforcement

### Setup
1. Plugin with admin-only route:
   ```yaml
   roles: ["admin"]
   ui:
     pages:
       - id: admin_page
         route: /plugins/admin_plugin
   ```

2. Logged in as viewer

### Action
1. Try to navigate to `/plugins/admin_plugin`
2. Route guard checks RBAC

### Expected
- Navigation blocked
- Redirect to `/plugins` with error message
- No component loaded
- Error: "Access denied to plugin"

### Test Matrix
- Viewer → Viewer plugin route: ✓
- Viewer → Admin plugin route: ✗
- Operator → Operator plugin route: ✓
- Operator → Admin plugin route: ✗
- Admin → Any route: ✓

---

## Test: Route Parameter Handling

### Setup
1. Plugin route with parameter:
   ```yaml
   route: /plugins/my_plugin/item/:id
   ```

### Action
1. Navigate to `/plugins/my_plugin/item/123`
2. Component receives ID parameter
3. Component loads item data

### Expected
- Route parameter parsed correctly
- Component receives `:id = 123`
- Component can use parameter
- URL updates when parameter changes

---

## Test: Query String Handling

### Setup
1. Navigate to plugin page with query string:
   `/plugins/analytics_plugin?timeRange=24h&view=detailed`

### Action
1. Component receives query params
2. Component uses them for initialization

### Expected
- Query parameters parsed
- Component can access them
- Parameters affect rendering
- Back button preserves query params

---

## Test: Route Registration Determinism

### Setup
1. Plugin metadata same as previous test
2. Application reloads

### Action
1. Register routes again
2. Navigate to plugin page

### Expected
- Routes identical to previous run
- Navigation works the same way
- No randomness or variation
- Deterministic route IDs

---

## Test: Route Error Handling

### Scenarios

1. **Invalid Route**: `/plugins/nonexistent`
   - Expected: 404 Not Found or redirect to plugins list

2. **Missing Plugin**: Plugin in metadata but files missing
   - Expected: Error page "Plugin not found"

3. **Unauthorized Route**: User doesn't have access
   - Expected: Redirect with "Access denied"

4. **Malformed Route**: Invalid URL pattern
   - Expected: Graceful error, suggestions

---

## Test: Browser History Integration

### Setup
1. Navigate to plugin page A
2. Then to plugin page B
3. Then to plugin page C

### Action
1. Click back button 3 times
2. Check history

### Expected
- Navigate: C → B → A → plugins list
- Forward button works
- URL matches current page
- Component matching current page loads

---

## Test: Route Transitions

### Setup
1. Plugin pages A and B
2. Navigate A → B → A → C

### Action
1. Monitor transitions
2. Check timing

### Expected
- Each transition < 200ms
- No flickering
- Smooth animations (if configured)
- Old page component unmounted, new mounted

---

## Test: Nested Plugin Routes

### Setup
1. Plugin with nested routes:
   ```yaml
   routes:
     - /plugins/admin
       - /plugins/admin/users
       - /plugins/admin/settings
   ```

### Action
1. Navigate to `/plugins/admin/users`
2. Then to `/plugins/admin/settings`
3. Then back to `/plugins/admin`

### Expected
- Nested routing works
- Components load for each level
- Back/forward navigate correctly

---

## Test: Dynamic Route Loading with Lazy Components

### Setup
1. Routes registered
2. Components lazy-loaded on navigation

### Action
1. Load page list
2. Click plugin link
3. Component imports and renders

### Expected
- Route available immediately
- Component downloads on demand
- Component loads < 500ms
- Loading indicator shown

---

## Test: Route with State Persistence

### Setup
1. Plugin page with form state
2. Form has unsaved changes
3. User navigates away

### Action
1. Change form value
2. Try to navigate to different route
3. Confirm/cancel navigation

### Expected
- Warning: "Unsaved changes, continue?"
- If continue: state lost
- If cancel: stay on current page
- State preserved on back/forward

---

## Test: Route Metadata in Breadcrumb

### Setup
1. Plugin page with breadcrumb navigation
2. Route metadata includes title

### Action
1. Navigate to plugin page
2. Check breadcrumb

### Expected
- Breadcrumb shows: `Plugins > [Plugin Name] > [Page Name]`
- Each breadcrumb clickable
- Plugin name from metadata
- Page name from metadata

---

## Test: Multiple Plugins Same Route Prefix

### Setup
1. Plugin A: routes under `/plugins/plugin_a/`
2. Plugin B: routes under `/plugins/plugin_b/`

### Action
1. Navigate between plugins
2. Check route resolution

### Expected
- Routes don't conflict
- Each plugin's routes isolated
- Correct plugin component loads

---

## Test: Route Guards for Authentication

### Setup
1. User not authenticated
2. Try to access plugin page

### Action
1. Route check for auth
2. Redirect to login if needed

### Expected
- Unauthenticated users redirected to login
- After login, redirect to original route
- Session persists across navigation

---

## Test: Route Prefetching (Optimization)

### Setup
1. Plugin pages available to user
2. User on one page

### Action
1. Preload nearby plugin routes
2. User navigates to prefetched route

### Expected
- Navigation instant/faster (< 50ms)
- Components already loaded
- No apparent loading delay

---

## Test: Dynamic Route Adding/Removing

### Setup
1. New plugin installed (add route)
2. Plugin uninstalled (remove route)

### Action
1. Install plugin
2. New route available immediately
3. Uninstall plugin
4. Route no longer available

### Expected
- Routes update dynamically
- New routes work immediately
- Removed routes show 404
- No server restart needed (if applicable)

---

## Test: Route Canonical Form

### Setup
1. Multiple ways to access same route:
   - `/plugins/analytics`
   - `/plugins/analytics/`
   - `/plugins/analytics?tab=overview`

### Action
1. Navigate using each form
2. Check final URL

### Expected
- Canonicalized to single form
- Consistent URL for same content
- Search engines see single URL

---

## Test: Route Analytics/Tracking

### Setup
1. Route navigation happens
2. Tracking system active

### Action
1. Navigate to plugin page
2. Check analytics

### Expected
- Route visits tracked
- Plugin name tracked
- User can see analytics
- No performance impact

---

## Assertions Checklist
- [ ] Routes registered from plugin metadata
- [ ] Multiple routes per plugin work
- [ ] Route RBAC enforcement active
- [ ] Route parameters parsed correctly
- [ ] Query strings handled
- [ ] Route registration deterministic
- [ ] Error routes show helpful messages
- [ ] Browser history works (back/forward)
- [ ] Route transitions smooth (< 200ms)
- [ ] Nested routes work
- [ ] Lazy loading works
- [ ] State persistence on navigation
- [ ] Breadcrumbs updated with metadata
- [ ] No route conflicts between plugins
- [ ] Authentication checked
