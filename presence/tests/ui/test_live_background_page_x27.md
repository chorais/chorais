# Presence Background Page Live Data Test Specification (CEIT-2.8.4.5)

## Overview
Tests for background page with live job status updates. Validates:
- Live BackgroundJobsEvent updates
- Job status transitions (running → completed/failed)
- Progress indicators for long-running jobs
- Completion notifications
- Connection status indicator
- Error handling

## Test: Live Job Status Update

### Setup
1. Load `/background` route (authenticated as operator)
2. BackgroundJobsPanel displays initial jobs list
3. WebSocket connection established

### Action
1. Job transitions: `{id: 'job-1', status: 'running'}` → `{status: 'completed'}`
2. Broadcast `BackgroundJobsEvent` with updated status

### Expected
- Job status badge updates: "running" → "completed"
- Badge color changes: amber/orange → green
- Update appears within 100ms
- No page reload

---

## Test: Job Progress Indicator

### Setup
1. Load `/background` route
2. Long-running job in progress

### Action
1. Receive series of `BackgroundJobsEvent`s with increasing `progress` field:
   - progress: 0
   - progress: 25
   - progress: 50
   - progress: 75
   - progress: 100

### Expected
- Progress bar/indicator visible for running jobs
- Progresses smoothly from 0% to 100%
- Final event triggers completion
- Smooth animation between steps (< 100ms per update)

---

## Test: Job Failure Notification

### Setup
1. Load `/background` route
2. Job is running

### Action
1. Job fails: status changes to `failed`
2. Error message included: `error: "Database connection timeout"`

### Expected
- Job status changes to "failed"
- Badge color: red
- Error message displayed in job row or tooltip
- User can view full error (expandable or modal)

---

## Test: Job Completion Event

### Setup
1. Load `/background` route
2. Multiple jobs running

### Action
1. First job completes: `BackgroundJobsEvent` with:
   - `status: 'completed'`
   - `completed_at: '2024-03-27T10:15:30Z'`
2. Notification appears

### Expected
- Completion timestamp displayed
- Job moves to completed section (if UI organizes by status)
- Green badge indicates success
- Optional: toast notification or badge pulse

---

## Test: Connection Status on Background Page

### Setup
1. Load `/background` route

### States
1. **Connected**: WS open, showing "● Live"
   - Green indicator
2. **Polling**: WS closed, showing "● Polling"
   - Amber indicator
3. **Reconnecting**: After disconnect, showing attempt
4. **Disconnected**: No connection, showing "● Disconnected"
   - Red indicator

### Expected
- Status indicator present in page header
- Updates immediately when connection state changes
- Color and text match specification

---

## Test: Running vs Completed Job Organization

### Setup
1. Load `/background` route
2. 3 running, 5 completed jobs

### Expected Display
1. Running section:
   - Shows current jobs only
   - Status badges: "running"
   - Progress visible

2. Completed section:
   - Shows finished jobs
   - Status badges: "completed" or "failed"
   - Completion timestamp visible

### Action
1. Running job completes
2. UI updates

### Expected
- Job moves from running to completed section
- Smooth animation or transition
- Counters update:
  - Running: 3 → 2
  - Completed: 5 → 6

---

## Test: Data Staleness During Background Operations

### Setup
1. Load `/background` route
2. Multiple jobs running

### Action
1. No events for 10+ seconds (simulate pause in operation)
2. Observe

### Expected
- Staleness warning appears: "⚠ Data may be stale"
- Running jobs still show last known status
- Update timestamp visible
- Warning clears when data resumes

---

## Test: Live Update Persistence

### Setup
1. Load `/background` route
2. Job in progress

### Action
1. Job completes: receive completion event
2. Navigate away and return to `/background`

### Expected
- Job shows completed status
- Completion timestamp preserved
- No loss of data between page transitions

---

## Test: Concurrent Job Updates

### Setup
1. Load `/background` route
2. 5 jobs running

### Action
1. Receive burst of 5 job status events:
   - job-1: running → completed
   - job-2: running → failed
   - job-3: running (no change)
   - job-4: running → completed
   - job-5: running (no change)

### Expected
- All jobs update correctly within 100ms
- UI remains responsive
- No missing updates or duplicates
- Proper throttling applied (10 Hz max)

---

## Test: Error in Job Status

### Setup
1. Load `/background` route
2. Jobs displaying

### Action
1. Receive malformed or invalid status event
2. UI attempts to render

### Expected
- Error caught gracefully
- Job displays with last valid state or error indicator
- No console errors or crashes
- Page remains usable

---

## Test: Long Job List Performance

### Setup
1. Load `/background` route
2. Simulate 100+ background jobs

### Action
1. Receive continuous updates to jobs
2. Scroll through list
3. Monitor performance

### Expected
- Page remains responsive (> 30 FPS)
- Updates under 100ms
- Smooth scrolling with virtual scroll (if implemented)
- No memory accumulation

---

## Test: Job Filtering/Sorting with Live Updates

### Setup
1. Load `/background` route
2. Filters: Status, date range available

### Action
1. Apply filter: "Status = completed"
2. Receive live update with new completed job
3. Update filter or change sort

### Expected
- Live updates respect active filters
- New completed job appears in filtered view
- Sorting maintained during updates
- Filter state persists across updates

---

## Test: Notification on Completion

### Setup
1. Load `/background` route
2. Important long-running job in progress

### Action
1. Job completes

### Expected
- Optional: Desktop notification (if browser permission)
- Optional: Toast notification in UI
- Sound alert (opt-in)
- Status badge with animation/pulse

---

## Test: Component Unmount Cleanup

### Setup
1. Load `/background` route
2. Live updates active

### Action
1. Navigate away from `/background`
2. Monitor cleanup

### Expected
- WebSocket unsubscribed from `background_jobs` channel
- Event callbacks removed
- Timers cleared
- No lingering intervals or tasks

---

## Assertions Checklist
- [ ] Live job status updates within 100ms
- [ ] Progress indicator updates smoothly
- [ ] Error messages displayed correctly
- [ ] Completion events trigger status change
- [ ] Connection status visible and accurate
- [ ] Staleness warning after 10s inactivity
- [ ] Completed jobs persist after navigation
- [ ] No data loss on page transitions
- [ ] Concurrent updates handled correctly
- [ ] Performance acceptable (100+ jobs, > 30 FPS)
- [ ] Cleanup on unmount complete
- [ ] Error handling prevents crashes
- [ ] Sorting/filtering work with live updates
