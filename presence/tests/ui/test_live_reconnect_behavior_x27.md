# Presence WebSocket Reconnection Behavior Test Specification (CEIT-2.8.4.5)

## Overview
Tests for WebSocket disconnection and reconnection behavior. Validates:
- Automatic fallback to polling when WS unavailable
- Exponential backoff reconnection strategy
- Reconnect indicators
- State restoration after reconnection
- Polling reliability during WS downtime

## Test: WS Connection Lost Detection

### Setup
1. Load page with live data
2. WebSocket connected and healthy

### Action
1. Simulate network disconnect (kill WS connection)
2. Observe behavior

### Expected
- Connection status changes: "● Live" → "● Polling" (within 100ms)
- Fallback to polling activates automatically
- No page error or crash
- Data continues updating (via polling)

---

## Test: Polling Fallback Functionality

### Setup
1. WS connection active with live updates
2. Data updating normally

### Action
1. Close WS connection
2. Wait for polling fallback (should be immediate)
3. Monitor data updates

### Expected
- Polling starts automatically
- Update frequency: ~2 second intervals (per polling.py)
- Data still receives latest events
- Status indicator shows "● Polling"
- Visual feedback: minor delay (100-200ms vs 0-10ms for WS)

---

## Test: Exponential Backoff Reconnection

### Setup
1. Page loaded with WS connection
2. Live updates flowing

### Action
1. Server becomes unavailable
2. Monitor WS reconnection attempts
3. Track timing of reconnection attempts

### Expected
- First reconnect: 1 second
- Second reconnect: 2 seconds (2^1)
- Third reconnect: 4 seconds (2^2)
- Fourth reconnect: 8 seconds (2^3)
- Fifth reconnect: 16 seconds (2^4)
- Max delay: 30 seconds (caps exponential growth)
- After successful connection, backoff resets

---

## Test: Failed Reconnection Indicator

### Setup
1. WS disconnected, polling active
2. Attempting to reconnect

### States Displayed
- **Connecting**: "● Connecting..." with attempt count
  - Visual: spinner or animated dots
  - Text: "Reconnecting (attempt 2/5)"
  
- **Polling**: "● Polling"
  - Visual: steady indicator
  
- **Disconnected**: "● Disconnected"
  - Visual: red indicator
  - After max attempts exhausted

### Expected
- Attempt counter visible during reconnect phase
- Indicator color progresses: blue (connecting) → amber (polling) → red (failed)
- Users understand connection state

---

## Test: Successful Reconnection

### Setup
1. WS disconnected, polling active
2. Attempting to reconnect (attempt 2 of 5)

### Action
1. Server comes back online
2. WS connection succeeds
3. Observe state transition

### Expected
- Connection status: "● Polling" → "● Connected (Live)"
- Transition within 100ms of successful connection
- Backoff resets (next disconnect resets to 1s)
- Data updates resume at WebSocket speed (0-10ms)
- No data loss or duplicate events

---

## Test: Polling-to-WS Transition Smoothness

### Setup
1. Polling active with steady updates (2s intervals)
2. WS reconnection succeeds

### Action
1. WS connects successfully
2. Observe switch from polling to WS

### Expected
- Update frequency increases (2s → 100ms)
- No duplicate events
- No missed events during transition
- Smooth visual transition (no flash/flicker)

---

## Test: Data Consistency During Reconnection

### Setup
1. Live events flowing
2. WS connection drops

### Action
1. WS reconnects after 5+ seconds
2. During reconnection, multiple events occur on server
3. Monitor data consistency

### Expected
- Client reconnects
- Receives latest event snapshot
- Historical events not replayed (only latest)
- Event ordering maintained
- No gaps or duplicates

---

## Test: Reconnection with Subscription Revalidation

### Setup
1. Subscribed to `runtime_summary` and `artifacts` channels
2. WS disconnects
3. Polling fallback active

### Action
1. WS reconnects
2. Monitor subscription state

### Expected
- Upon reconnection, subscriptions revalidated
- Both channels resubscribed automatically
- RBAC permissions rechecked
- Client receives events for correct channels only

---

## Test: Unauthorized Reconnection

### Setup
1. Connected as `viewer` to `runtime_summary` (permitted)
2. WS disconnects

### Action
1. Admin removes viewer's `runtime.read` permission
2. WS attempts reconnect

### Expected
- Reconnection succeeds
- `runtime_summary` subscription REJECTED (permission denied)
- Error message: "Unauthorized subscription to runtime_summary"
- Polling fallback for other permitted channels
- Admin can revoke access mid-session

---

## Test: Proxy/ALB Connection Rejection

### Setup
1. Deployment behind AWS ALB or reverse proxy
2. ALB disconnects long-lived WebSocket connections (per policy)

### Scenario
- Initial WS connection succeeds
- ALB terminates after 60 seconds (example timeout)

### Action
1. Monitor connection
2. Wait for ALB to close connection

### Expected
- Connection closed by proxy
- Client detects disconnect
- Automatic fallback to polling
- Polling works through ALB without issue
- User unaware of underlying proxy
- Reconnection attempts
- On ALB rule change, WS resumes

---

## Test: Heartbeat Timeout Detection

### Setup
1. WS connected
2. Heartbeat mechanism active (30s interval)

### Action
1. Network becomes unstable (no data for 90+ seconds)
2. Heartbeat timeout triggers

### Expected
- After 90s without any data (including heartbeat)
- Connection is closed client-side
- Reconnection cycle begins
- Status: "● Disconnected" → "● Connecting..." → "● Polling"

---

## Test: Rapid Connect/Disconnect Cycles

### Setup
1. WS connected
2. Simulating flaky network

### Action
1. Connect → Disconnect → Connect (repeated 5+ times in 30 seconds)
2. Monitor reconnection behavior

### Expected
- Exponential backoff applies correctly
- Max backoff prevents spam (caps at 30s)
- Client remains responsive
- No memory accumulation
- Error recovery occurs smoothly

---

## Test: Reconnection During Page Visibility Change

### Setup
1. Page with live data open
2. WS connected

### Action
1. User minimizes browser tab/window
2. Page becomes hidden
3. Network disconnect occurs
4. User returns to tab

### Expected
- Page detects visibility change
- Can pause polling/WS while hidden (optimization)
- Resume upon returning
- Missed updates caught on reconnection
- Latest data shown when page visible

---

## Test: Maximum Reconnection Attempts

### Setup
1. WS disconnected, polling active
2. Reconnection attempts exhausted (attempt 5+)

### Action
1. Server remains unavailable
2. Monitor after max attempts

### Expected
- Attempt counter stops at "Reconnecting (attempt 5/5)"
- Next attempt waits full 30s backoff
- Can still poll for updates
- Manual reconnect button available (optional)
- Status shows "● Disconnected" with "Retrying..." or manual option

---

## Test: Reconnection State Restoration

### Setup
1. On `/runtime` page with panels displaying data
2. WS disconnects for 5+ seconds
3. Data is stale (showing "⚠ Data may be stale")

### Action
1. WS reconnects
2. Fresh events received
3. UI updates

### Expected
- Staleness warning clears immediately
- Data updates to latest
- UI refreshes smoothly (no jank)
- Loading state not re-triggered
- Seamless transition

---

## Test: Multiple Simultaneous Reconnections

### Setup
1. Multiple browser tabs open with live pages
2. WS connections in both tabs

### Action
1. Network disconnect (affects both tabs)
2. Monitor reconnection in both tabs

### Expected
- Each tab handles reconnection independently
- Polling fallback activates in both
- Reconnections staggered (different backoff timings)
- No interference between tabs
- Both resume data flow correctly

---

## Assertions Checklist
- [ ] WS disconnection detected within 100ms
- [ ] Polling fallback activates automatically
- [ ] Connection status updates correctly
- [ ] Exponential backoff: 1s → 2s → 4s → 8s → 16s → 30s max
- [ ] Reconnection succeeds within backoff window
- [ ] Data continues via polling during WS downtime
- [ ] Smooth transition from polling back to WS
- [ ] No data loss or duplicates during transition
- [ ] Subscriptions revalidated on reconnection
- [ ] RBAC permissions rechecked
- [ ] Heartbeat timeout detected (90s)
- [ ] Max reconnection attempts enforced
- [ ] State restored after reconnection
- [ ] No memory leaks after multiple cycles
- [ ] Page remains responsive throughout
