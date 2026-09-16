# Presence Plugin Live Integration Test Specification (CEIT-2.8.4.6)

## Overview
Tests for plugin integration with live data system (CEIT-2.8.4.5). Validates:
- Plugin channel subscription
- Live event handling in components
- Throttling and coalescing
- Polling fallback
- Connection state management
- Performance with multiple channels

## Test: Plugin Channel Subscription

### Setup
1. Plugin with live channel:
   ```yaml
   live:
     channels:
       - "plugin:my_plugin:events"
   ```

2. Plugin page/panel loaded
3. Live client initialized

### Action
1. Component mounts
2. Subscribe to `plugin:my_plugin:events`
3. Backend sends event

### Expected
- Subscription succeeds
- Event received within 100ms (WebSocket)
- Component receives event via callback
- Component updates correctly

### Event Flow
```
Backend → Live Channel → Component Callback → Update UI
```

---

## Test: Multiple Plugin Channels

### Setup
1. Plugin with 3 channels:
   ```yaml
   live:
     channels:
       - "plugin:my_plugin:events"
       - "plugin:my_plugin:status"
       - "plugin:my_plugin:metrics"
   ```

2. Component subscribes to all 3

### Action
1. Subscribe to all 3 channels
2. Events sent to each channel
3. Component receives and displays

### Expected
- All 3 subscriptions succeed
- Events distinguish by channel
- Component handles each correctly
- No crosstalk between channels

---

## Test: WebSocket Connection for Plugin Events

### Setup
1. WebSocket enabled
2. Plugin component with live subscription

### Action
1. Component mounts
2. Subscribe to plugin channel
3. Live client uses WebSocket
4. Event sent

### Expected
- WebSocket connection successful
- Event delivered within 100ms
- Connection stays open for duration
- Heartbeat maintains connection (30s interval)

### Connection Timeline
```
0ms:     Component mounts, subscribe()
100ms:   WebSocket ready
120ms:   Event from backend
220ms:   Event in component
```

---

## Test: Polling Fallback for Plugin Events

### Setup
1. WebSocket unavailable (proxy blocks, Fargate ALB, etc.)
2. Plugin component with live subscription

### Action
1. Component mounts
2. Subscribe to plugin channel
3. Live client detects WS unavailable
4. Falls back to polling
5. Event sent

### Expected
- WebSocket fails gracefully
- Polling starts automatically
- Event delivered within 2s (polling interval)
- Component unaware of transport (abstraction)

### Fallback Timeline
```
0ms:     Component mounts, subscribe()
100ms:   WebSocket attempt fails
110ms:   Polling fallback activated
2110ms:  Polling retrieves event
2111ms:  Component notified
```

---

## Test: Throttling Applied to Plugin Channels

### Setup
1. Plugin channel with high-frequency events
2. 100+ events/second sent to channel
3. Live manager has throttle interval = 0.1s (10 Hz)

### Action
1. Component subscribes
2. Event storm (1000 events/sec)
3. Monitor component updates

### Expected
- Component updates max 10 times/sec
- Coalescing: latest event wins
- No UI thrashing
- Smooth visual response

### Throttling Math
```
Events arriving: 1000/s
Throttle interval: 0.1s (10 Hz)
Output: max 10 events/s (every 100ms one update)
Efficiency: 100 updates to 10 (90% reduction)
```

---

## Test: Event Coalescing

### Setup
1. 50 events arrive within 100ms window
2. Window boundary at 100ms
3. Component listening

### Action
1. Events arrive in burst
2. Throttle period elapses
3. Component receives update

### Expected
- Only latest event sent to component
- Previous 49 events discarded
- No information loss (latest has all recent data)
- Component sees most current state

---

## Test: Plugin Heartbeat Detection

### Setup
1. Plugin component connected
2. Live client sending heartbeats every 30s
3. No events flowing

### Action
1. Subscribe to channel
2. Wait 30s (heartbeat interval)
3. Monitor connection

### Expected
- Heartbeat sent at 30s mark
- Connection stays alive
- Component stays subscribed
- No timeout (heartbeat prevents disconnect)

### Timeline
```
0s:   Subscribe
30s:  Heartbeat sent
60s:  Heartbeat sent again
90s:  Heartbeat sent again
(no timeout if events flowing)
```

---

## Test: Plugin Connection Timeout (90s)

### Setup
1. Plugin component connected
2. No events or heartbeats received for 90s
3. Network issue detected

### Action
1. Subscribe
2. No heartbeat for 90s
3. Live client detects timeout
4. Component notified

### Expected
- Connection detected as stale
- Component receives `disconnected` state
- Live indicator shows `● Disconnected`
- Component can show "Connection lost" message

---

## Test: Auto-Reconnection After Disconnect

### Setup
1. Plugin component with live subscription
2. WebSocket connection drops

### Action
1. Connection alive
2. Network interruption (simulated)
3. Live client detects drop
4. Exponential backoff retry

### Reconnection Backoff
```
Attempt 1: Retry after 1s
Attempt 2: Retry after 2s
Attempt 3: Retry after 4s
Attempt 4: Retry after 8s
Attempt 5: Retry after 16s
Attempt 6: Retry after 30s (max)
Success: Resubscribe to channels
```

### Expected
- First reconnect attempt within 1s
- Backoff grows exponentially (1, 2, 4, 8, 16, 30)
- Eventually reconnects
- Component resubscribed automatically

---

## Test: Polling Fallback Timer

### Setup
1. Polling mode active
2. Polling interval = 2s

### Action
1. Component subscribes
2. Polling starts
3. Events requested every 2s

### Expected
- Requests every 2s (±10%)
- No jitter (consistent timing)
- Low overhead (no excessive polling)

---

## Test: Event Deserialization

### Setup
1. Plugin event with structured data:
   ```json
   {
     "type": "PluginEvent",
     "plugin_name": "my_plugin",
     "data": {"status": "active", "count": 42}
   }
   ```

### Action
1. Event received from backend
2. Deserialized to object
3. Component uses data

### Expected
- JSON parsed correctly
- Data types preserved
- Component can access properties
- No serialization errors

---

## Test: Component Subscription Lifecycle

### Setup
1. Component with plugin live subscription

### Lifecycle Events
1. **Mount**: Subscribe to channel
2. **Event**: Update on new data
3. **Navigation**: Unsubscribe
4. **Remount**: Resubscribe

### Action
1. Navigate to page → Component mounts → Subscribe
2. Receive events → Update UI
3. Navigate away → Component unmounts → Unsubscribe
4. Navigate back → Component mounts again → Resubscribe

### Expected
- Subscribe on mount
- Unsubscribe on unmount
- No duplicate subscriptions
- No memory leaks
- Clean lifecycle

---

## Test: Live Status Indicator

### Setup
1. Component with live subscription
2. Live status indicator displayed

### States
1. **Connecting**: Attempting initial connection
2. **Connected**: WebSocket active, updates live
3. **Polling**: Using polling fallback
4. **Disconnected**: No connection, no events

### Action
1. Navigate to plugin page
2. Monitor indicator state

### Expected
- Indicator shows correct state
- States transition smoothly
- Indicator accessible (not hidden)
- Color/icon clear (● Live, ● Polling, ● Connecting, ● Disconnected)

---

## Test: Staleness Detection

### Setup
1. Component showing live data
2. No events for 10 seconds
3. Staleness threshold = 10s

### Action
1. Events flowing
2. Events stop
3. After 10s no activity

### Expected
- "Data may be stale" warning appears
- Component not broken, just marked stale
- When events resume, warning clears
- Prevents user from thinking data is current

---

## Test: Plugin Channel with RBAC

### Setup
1. Plugin channel: `plugin:restricted:events`
2. Plugin restricted to admin role
3. Logged in as viewer

### Action
1. Try to subscribe to channel
2. Backend checks RBAC

### Expected
- Subscription rejected
- Error: "Access denied to channel"
- Component can't access data
- User sees "Permission denied"

### Test Matrix
- Viewer → Viewer plugin channel: ✓
- Viewer → Admin plugin channel: ✗
- Operator → Operator plugin channel: ✓
- Operator → Admin plugin channel: ✗
- Admin → Any plugin channel: ✓

---

## Test: High-Frequency Updates

### Setup
1. Plugin sends 100 updates/sec
2. Throttle = 10 Hz (100ms interval)
3. Component renders UI based on data

### Action
1. Subscribe to channel
2. Event storm
3. Monitor component

### Expected
- Component updates max 10 times/sec
- CPU usage reasonable (not maxed)
- Memory stable (no accumulation)
- UI responsive (not frozen)

---

## Test: Multiple Components Subscribing Same Channel

### Setup
1. Component A subscribes to `plugin:test:events`
2. Component B subscribes to same channel

### Action
1. Both subscribe
2. Event sent
3. Both receive

### Expected
- Both subscriptions work
- Event delivered to both
- No interference between subscriptions
- Each component updates independently

---

## Test: Event Ordering

### Setup
1. 10 sequential events sent
2. Each event has ID: 1, 2, 3, ..., 10

### Action
1. Events arrive
2. Component receives them

### Expected
- Events received in order (1, 2, 3, ..., 10)
- No reordering due to throttling
- Latest event ID visible after throttle window
- State consistent (no gaps)

---

## Test: Connection State in Component

### Setup
1. Component has access to connection state
2. State is reactive (Svelte store)

### Action
1. Component checks `$liveStatus`
2. Connection state changes
3. Component re-renders

### Expected
- Component can read state: `$liveStatus.state` (connected/polling/disconnected)
- State changes trigger re-render
- Component can show appropriate UI per state

---

## Test: Unsubscribe Cleanup

### Setup
1. Component subscribed to channel
2. Component unmounts or unsubscribes

### Action
1. Component calls `unsubscribe('plugin:test:events')`
2. Backend cleanup occurs

### Expected
- Subscription removed
- Event callbacks stop firing
- No further updates to component
- Memory freed on backend
- Clean disconnect

---

## Assertions Checklist
- [ ] Plugin channels subscribed successfully
- [ ] WebSocket delivers events within 100ms
- [ ] Polling fallback delivers events within 2s
- [ ] Throttling enforces 10 Hz maximum
- [ ] Event coalescing keeps latest only
- [ ] Heartbeat keeps connection alive every 30s
- [ ] Connection timeout after 90s no activity
- [ ] Auto-reconnect with exponential backoff
- [ ] Event deserialization works
- [ ] Component lifecycle (sub/unsub) correct
- [ ] Live indicator shows correct state
- [ ] Staleness warning appears after 10s
- [ ] RBAC enforced on channels
- [ ] High-frequency updates throttled
- [ ] Multiple components can subscribe same channel
- [ ] Event ordering preserved
- [ ] Connection state reactive
