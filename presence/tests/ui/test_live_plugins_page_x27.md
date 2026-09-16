# Presence Plugins Page Live Data Test Specification (CEIT-2.8.4.5)

## Overview
Tests for plugins page with live plugin status updates. Validates:
- Live PluginEvent updates
- Plugin enable/disable state changes
- Plugin status badges
- Enabled/disabled counts
- Connection status indicator
- Dynamic plugin list changes

## Test: Live Plugin Enable/Disable

### Setup
1. Load `/plugins` route (authenticated as admin)
2. PluginsPanel displays initial plugins list
3. WebSocket connection established

### Action
1. Plugin state transition: `{id: 'plugin-analytics', enabled: true}` → `{enabled: false}`
2. Broadcast `PluginEvent` with updated state

### Expected
- Plugin badge updates: "Enabled" → "Disabled"
- Badge color changes: green → gray
- Update appears within 100ms
- No page reload required

---

## Test: Plugin Enable State Visual

### Setup
1. Load `/plugins` route

### Enabled Plugin Display
- Badge color: green
- Badge text: "Enabled"
- Icon: checkmark or enabled symbol
- Visual distinction from disabled

### Disabled Plugin Display
- Badge color: gray
- Badge text: "Disabled"
- Icon: x or disabled symbol
- Opacity reduced or grayed out

### Action
1. Receive enable/disable events
2. Verify visual changes

### Expected
- Clear visual distinction between states
- Changes within 100ms
- Accessible to color-blind users (use icon + text)

---

## Test: Plugin Count Updates

### Setup
1. Load `/plugins` route
2. Display shows counts: "5 enabled / 8 total"

### Action
1. Disable a plugin: 1 enabled → 0, then enable another: 1 → 2
2. Broadcast `PluginEvent` with:
   - `enabled_count: 2`
   - `total_count: 8`

### Expected
- Counts update: "5 enabled" → "2 enabled"
- Summary shows correct state
- Changes within 100ms

---

## Test: New Plugin Added

### Setup
1. Load `/plugins` route
2. Initial plugin count: 8

### Action
1. New plugin installed
2. Receive `PluginEvent` with:
   - `plugins: [...current, {id: 'plugin-new', name: 'New Plugin', enabled: false}]`
   - `total_count: 9`

### Expected
- New plugin appears in list
- Disabled state shown (default for new)
- Count updates: 8 → 9
- No duplicate entries
- Appears within 200ms

---

## Test: Plugin Removal

### Setup
1. Load `/plugins` route
2. Plugin list showing

### Action
1. Plugin uninstalled
2. Receive `PluginEvent` without that plugin in list
3. Total count decreased

### Expected
- Plugin removed from UI
- No "ghost" entry remaining
- Count accurate
- Other plugins unaffected

---

## Test: Connection Status on Plugins Page

### Setup
1. Load `/plugins` route

### States
1. **Connected**: "● Live" (green)
2. **Polling**: "● Polling" (amber)
3. **Disconnected**: "● Disconnected" (red)

### Expected
- Status indicator visible in page header
- Updates with connection state changes
- Color/text match specification

---

## Test: Bulk Plugin State Update

### Setup
1. Load `/plugins` route
2. 10 plugins displayed

### Action
1. Configuration change disables 5 plugins simultaneously
2. Receive single `PluginEvent`:
   - `plugins: [all 10 with states updated]`
   - `enabled_count: 5`

### Expected
- All 5 plugins show disabled state
- Counts accurate
- Updates complete within 100ms
- No flicker or multiple re-renders
- Smooth animation (if applicable)

---

## Test: Plugin Dashboard Link

### Setup
1. Load `/plugins` route
2. Plugin with `dashboard_url` displayed

### Plugin Item Contains
- Plugin name
- Version
- Enabled/Disabled badge
- (Optional) Dashboard link

### Action
1. Click dashboard link
2. Receive update while dashboard is open

### Expected
- Link opens in new tab or modal
- Plugin continues updating
- No loss of dashboard access
- Back button returns to plugin list

---

## Test: Plugin Search/Filter with Live Updates

### Setup
1. Load `/plugins` route
2. Search/filter available (if implemented)

### Action
1. Filter: name contains "analytics"
2. Show only matching plugins
3. Receive update to a filtered-out plugin

### Expected
- Filtered list shows only matches
- Live updates respect filter
- If plugin name changes and matches filter, appears
- If plugin is disabled but showing, update respected

---

## Test: Data Staleness Indicator

### Setup
1. Load `/plugins` route with live updates

### Action
1. No new events for 10+ seconds

### Expected
- Staleness warning appears: "⚠ Data may be stale"
- Plugin states show last known values
- Warning clears when update received

---

## Test: Error Handling During Plugin Update

### Setup
1. Load `/plugins` route
2. Plugin list displayed

### Action
1. Receive invalid plugin data:
   - Missing required fields
   - Invalid enabled state
   - Corrupted JSON

### Expected
- Plugin displays with fallback values or error indicator
- Other plugins unaffected
- No console errors or page crash
- Error logged for debugging

---

## Test: Concurrent Plugin Updates

### Setup
1. Load `/plugins` route
2. 3 plugins

### Action
1. Burst of 3 updates received simultaneously (within 50ms):
   - Plugin-1 enable
   - Plugin-2 disable
   - Plugin-3 version update

### Expected
- All changes applied correctly
- Updates complete within 100ms
- Throttling prevents storm (10 Hz max)
- No missing or duplicate updates

---

## Test: Plugin Performance with Many Plugins

### Setup
1. Load `/plugins` route
2. Simulate 100+ plugins

### Action
1. Receive continuous updates
2. Scroll through list
3. Monitor performance

### Expected
- Page remains responsive (> 30 FPS)
- Updates under 100ms
- Smooth scrolling
- Memory usage stable
- No lag or stuttering

---

## Test: Component Unmount Cleanup

### Setup
1. Load `/plugins` route
2. Live subscriptions active

### Action
1. Navigate away from `/plugins`
2. Monitor cleanup

### Expected
- WebSocket unsubscribed from `plugins` channel
- Event callbacks removed
- Timers cleared
- No memory leaks

---

## Test: Plugin State Persistence

### Setup
1. Load `/plugins` route
2. Plugins displaying with states

### Action
1. Plugin enable/disable event received
2. Navigate away from `/plugins`
3. Return to `/plugins`

### Expected
- Plugin shows updated state (persisted on backend)
- No state reset or loss
- Matches last received event

---

## Test: Sorting/Ordering with Live Updates

### Setup
1. Load `/plugins` route
2. Sorted by name or enabled status

### Action
1. Receive plugin enable/disable event
2. Sort order changes if sorting by status

### Expected
- Plugin re-ordered correctly in list
- Smooth re-organization animation
- Sorting criterion respected
- No jank or flicker

---

## Assertions Checklist
- [ ] Live plugin state updates within 100ms
- [ ] Enabled/disabled badges display correctly
- [ ] Counts update accurately
- [ ] New plugins appear in list
- [ ] Removed plugins disappear
- [ ] Connection status visible
- [ ] Staleness warning after 10s inactivity
- [ ] Bulk updates handled correctly
- [ ] Filter/search work with live updates
- [ ] Performance acceptable (100+ plugins, > 30 FPS)
- [ ] Error handling prevents crashes
- [ ] State persists across navigation
- [ ] Cleanup on unmount complete
- [ ] Sorting respects plugin state changes
