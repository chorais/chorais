# Presence Runtime Page Live Data Test Specification (CEIT-2.8.4.5)

## Overview
Tests for runtime page with live WebSocket/polling data integration. Validates:
- Live updates to RuntimeSummaryPanel
- Live updates to ArtifactsPanel
- Connection status indicator
- Data staleness detection
- Error handling and recovery

## Test: Live Summary Updates

### Setup
1. Load `/runtime` route (authenticated as viewer)
2. RuntimeSummaryPanel initial load completes
3. WebSocket connection established

### Action
1. Send `RuntimeSummaryEvent` with `status=degraded`, `uptime=7200`
2. Wait for UI update (< 100ms)

### Expected
- `status` field updates to "degraded"
- `uptime` field updates to "2h 0m"
- No page reload required
- Update timestamp recorded

### Cleanup
Disconnect WebSocket

---

## Test: Live Artifacts Updates

### Setup
1. Load `/runtime` route
2. ArtifactsPanel displays initial artifacts list
3. WebSocket connected

### Action
1. Add new artifact via `ArtifactsEvent`: `{id: 'art-3', name: 'report.pdf', size: 2048000}`
2. Broadcast event

### Expected
- New artifact appears in list (< 200ms)
- Artifact details displayed correctly:
  - Name: "report.pdf"
  - Size: "2.0 MB"
  - Date: ISO format

### Cleanup
Disconnect WebSocket

---

## Test: Live Connection Status Indicator

### Setup
1. Load `/runtime` route
2. Verify initial state

### States to Test
1. **Connected**: WS open, showing "● Live"
   - Color: green (#10b981 or success color)
   - Icon: filled circle

2. **Polling**: WS closed, polling fallback active, showing "● Polling"
   - Color: amber/yellow (#f59e0b or warning color)
   - Icon: filled circle

3. **Connecting**: WS connection in progress, showing "● Connecting..."
   - Color: blue/info color
   - Animated or "..." suffix

4. **Disconnected**: No connection, showing "● Disconnected"
   - Color: red (#ef4444 or error color)
   - Icon: filled circle

### Actions
1. Start with WS connected
2. Close WS connection
3. Verify polling state activates
4. Verify data still updates (via polling)
5. Reconnect WS
6. Verify back to "Live" state

### Expected
- Status indicator updates correctly for each state
- Color and text match specification
- Visual feedback immediate (< 100ms)

---

## Test: Data Staleness Indicator

### Setup
1. Load `/runtime` route with live updates
2. Receive normal updates (< 10s apart)

### Action
1. No new events for 10+ seconds (simulate connection slow)
2. Observe UI

### Expected
- "⚠ Data may be stale" warning appears
- Warning styling: amber/yellow background, warning icon
- Warning only when no updates for 10+ seconds
- Disappears when update received (< 100ms)

### Cleanup
Resume updates, verify warning disappears

---

## Test: Error State Recovery

### Setup
1. Load `/runtime` route
2. Establish live connection
3. Display panel data

### Action
1. Simulate server error: send 500 error response
2. Observe error handling

### Expected
- Error message displayed in panel or toast
- Connection state shows "polling" (fallback active)
- Page remains functional
- Retry mechanism activates (exponential backoff)
- After server recovers, auto-reconnect succeeds

---

## Test: Live Update During Scroll

### Setup
1. Load `/runtime` route with artifacts list
2. Scroll to bottom of list

### Action
1. Receive new artifact event while scrolling
2. Scroll position maintained

### Expected
- New artifact added to list
- Scroll position NOT changed (no jank)
- Page remains smooth during update
- No layout shift above fold

---

## Test: Multiple Concurrent Updates

### Setup
1. Load `/runtime` route
2. Ready to receive burst of events

### Action
1. Receive 10 events in 500ms burst:
   - 5 `RuntimeSummaryEvent`s
   - 5 `ArtifactsEvent`s
2. Observe UI behavior

### Expected
- Only latest event from each type rendered
- No duplicate events in UI
- Updates complete < 1 second total
- No memory leak or hanging
- Throttling prevents event storm (10 Hz max = 100ms between broadcasts)

---

## Test: Component Unmount Cleanup

### Setup
1. Load `/runtime` route
2. Live subscriptions active

### Action
1. Navigate away (e.g., to `/plugins`)
2. Observe cleanup

### Expected
- WebSocket subscription unsubscribed
- Event callbacks removed
- No lingering timers or tasks
- Memory freed properly

---

## Test: Panel Loading State Transitions

### Setup
1. Access `/runtime` as new user

### States
1. Initial: spinner shown while loading
2. On event: data displayed, spinner gone
3. On error: error message, retry option

### Expected
- Smooth transitions between states
- No flash/flicker
- Loading spinner centered in panel
- Error messages helpful and actionable
- Retry button works

---

## Assertions Checklist
- [ ] Live updates appear within 100ms
- [ ] Connection status indicator visible and accurate
- [ ] Staleness warning appears after 10s inactivity
- [ ] Throttling prevents event storms (10 Hz max)
- [ ] Coalescing: only latest event shown
- [ ] Scroll position maintained during updates
- [ ] Cleanup on unmount complete
- [ ] Error recovery automatic
- [ ] No memory leaks after 1000+ events
