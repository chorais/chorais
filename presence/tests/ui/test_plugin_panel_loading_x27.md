# Presence Plugin Panel Loading Test Specification (CEIT-2.8.4.6)

## Overview
Tests for dynamic plugin panel rendering within the main Presence pages. Validates:
- Panel metadata fetching
- Dynamic component loading into containers
- Panel RBAC enforcement
- Live channel integration
- Loading/error states within panel

## Test: Render Plugin Panels in PluginsPanel

### Setup
1. Navigate to `/plugins` route
2. PluginsPanel component active

### Action
1. Fetch plugin metadata
2. For each plugin with panels:
   - Create panel container
   - Dynamically import panel component
   - Render into container

### Expected
- All accessible plugin panels render
- Panels appear below built-in plugins panel
- Each panel in its own styled container
- No overlapping or layout issues

### Panel Structure
```
Built-in Plugins Panel
├─ [Plugin1 - Panel1]
├─ [Plugin2 - Panel1]
└─ [Plugin3 - Panel2]
```

---

## Test: Plugin Panel RBAC Filtering

### Setup
1. 3 plugins exist with panels:
   - Plugin A: roles=['viewer']
   - Plugin B: roles=['operator']
   - Plugin C: roles=['admin']

2. Logged in as viewer

### Action
1. Fetch plugin metadata
2. Render accessible panels

### Expected
- Only Plugin A panel rendered
- Plugin B and C panels hidden
- No errors for hidden panels
- Rendering only what user can access

### Testing Each Role
- **Viewer**: See plugin-A panels
- **Operator**: See plugin-A, plugin-B panels
- **Admin**: See all panels

---

## Test: Panel Loading State

### Setup
1. PluginsPanel component mounted
2. Panel components loading

### Sequence
1. **Initial**: Loading spinner/skeleton
2. **Fetching Metadata**: "Loading plugins..."
3. **Importing Components**: Panel containers ready
4. **Rendering**: Panels displayed
5. **Subscribed**: Live indicators show

### Expected
- Clear visual progression
- No blank flashes
- Loading indicator appropriate to state

---

## Test: Panel Error Handling

### Scenarios

1. **Missing Component File**
   - Component not found
   - Expected: "Plugin panel unavailable" message
   
2. **Component Import Error**
   - Malformed Svelte component
   - Expected: Error boundary catches error, shows message

3. **Render Error in Component**
   - Component throws error during render
   - Expected: Error shown, other panels unaffected

### Verification
- Error scoped to single panel
- Other panels render normally
- User can retry or continue

---

## Test: Multiple Panels from Single Plugin

### Setup
1. Plugin with 2 panels:
   ```yaml
   ui:
     panels:
       - id: panel1
         component: panels/Panel1.svelte
       - id: panel2
         component: panels/Panel2.svelte
   ```

### Action
1. Both panels loaded
2. Both rendered in PluginsPanel

### Expected
- Both panels visible
- Each in separate container
- Independent styling
- Independent error handling (if one errors, other still works)

---

## Test: Panel Live Event Integration

### Setup
1. Plugin panel with live channel:
   ```yaml
   live:
     channels:
       - "plugin:my_plugin:panel_events"
   ```

2. Panel component subscribes to channel

### Action
1. Panel renders
2. Backend sends event to channel
3. Panel receives and displays update

### Expected
- Event appears in panel within 100ms (WS) or 2s (polling)
- Panel updates without full re-render
- Live indicator shows connection state
- Event data correctly displayed

---

## Test: Panel Performance with Many Plugins

### Setup
1. 50+ plugins with panels
2. User has access to all

### Action
1. Navigate to `/plugins`
2. Render all accessible panels
3. Monitor performance

### Expected
- Initial page load < 2 seconds
- Panels render efficiently (virtual scroll if needed)
- No lag or jank
- Scrolling smooth (> 30 FPS)
- Memory usage reasonable (no accumulation)

---

## Test: Panel Responsive Layout

### Setup
1. Multiple plugin panels visible
2. Window resized

### Breakpoints Tested
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (< 768px)

### Expected
- Panels adapt to viewport
- Layout doesn't break
- Scrolling works properly
- Content readable at all sizes

---

## Test: Panel Component Isolation

### Setup
1. 3 plugin panels rendered side-by-side
2. Each has independent state

### Action
1. Panel A: enter value in form field
2. Panel B: click button
3. Panel C: scroll

### Expected
- Panel A value persists
- Panel B action doesn't affect A or C
- Panel C scroll doesn't affect A or B
- No cross-panel interference

---

## Test: Panel CSS Scoping

### Setup
1. Plugin panel with custom styles
2. Button styling in panel CSS

### Action
1. Render panel
2. Check button styling

### Expected
- Panel CSS scoped to panel container
- Doesn't affect other page elements
- Doesn't affect other panels
- Built-in styles not overridden

---

## Test: Panel Live Channel Subscription

### Setup
1. Panel loaded
2. Live channel defined: `plugin:my_plugin:events`

### Action
1. Panel subscribes to channel
2. User navigates away from panels page
3. User returns to panels page

### Expected
- Subscribe succeeds on initial load
- Unsubscribe on page leave
- Resubscribe on page return
- No duplicate subscriptions
- Proper cleanup

---

## Test: Panel Error Recovery

### Setup
1. Panel rendering
2. Live channel sends malformed event

### Action
1. Event received
2. Panel attempts to render

### Expected
- Error caught gracefully
- Panel shows error message or fallback
- Other panels unaffected
- User can retry or refresh

---

## Test: Panel with Async Data Loading

### Setup
1. Panel component with async data fetch
2. Component shows loading while fetching

### Action
1. Panel mounts
2. Fetch async data from `/api/plugin/<name>/data`
3. Data received
4. Panel renders with data

### Expected
- Loading spinner shown while fetching
- Data displayed once loaded
- If error: error message shown
- Can retry

---

## Test: Panel Ordering

### Setup
1. 3 plugins with panels
2. Plugin metadata returned in order: A, B, C

### Action
1. Render panels
2. Check order

### Expected
- Panels appear in same order as metadata
- Ordering is deterministic
- Refreshing keeps same order

---

## Test: Panel Visibility Toggle

### Setup
1. Multiple panels visible
2. Panel has minimize/collapse option (if implemented)

### Action
1. Click collapse on Panel A
2. Panel A minimizes
3. Other panels visible

### Expected
- Panel A collapses smoothly
- State persisted (on page refresh, stays collapsed)
- Other panels unaffected

---

## Test: Panel Custom Toolbar

### Setup
1. Plugin panel with custom toolbar buttons
2. Panel configuration menu

### Action
1. Click toolbar button
2. Action executed

### Expected
- Button clickable
- Action works as expected
- Menu options functional

---

## Test: Panel Data Refresh

### Setup
1. Panel displaying data
2. Refresh button available (manual or auto)

### Action
1. Data changes on backend
2. Refresh triggered
3. Panel updates

### Expected
- Fresh data fetched
- Panel re-renders
- Old data cleared before new data loaded
- Loading state shown during refresh

---

## Test: Panel Memory Management

### Setup
1. Open panels page
2. Panels fully loaded and subscribed

### Action
1. Navigate away
2. Return to panels
3. Repeat 10 times
4. Monitor memory

### Expected
- Memory stable after each cycle
- No growth over time
- Subscriptions properly cleaned up
- No memory leaks

---

## Assertions Checklist
- [ ] All accessible panels render correctly
- [ ] RBAC filtering works (unauthorized panels hidden)
- [ ] Loading states displayed appropriately
- [ ] Error handling per-panel doesn't break others
- [ ] Multiple panels from same plugin work
- [ ] Live channels subscribed and receiving events
- [ ] Performance acceptable (2s load, > 30 FPS scroll)
- [ ] Responsive layout works at all breakpoints
- [ ] Panel isolation (no cross-panel interference)
- [ ] CSS properly scoped
- [ ] Async data loading works
- [ ] Error recovery available
- [ ] Memory properly managed on cleanup
