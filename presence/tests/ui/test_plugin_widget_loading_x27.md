# Presence Plugin Widget Loading Test Specification (CEIT-2.8.4.6)

## Overview
Tests for dynamic plugin widget loading into existing pages. Validates:
- Widget placement in defined slots
- Dynamic component imports
- RBAC enforcement
- Optional/required widget handling
- Integration with live data
- Performance with multiple widgets

## Test: Render Widgets on Runtime Page

### Setup
1. Navigate to `/runtime` page
2. Widget slots available in layout

### Action
1. Fetch plugin metadata
2. Collect plugins with widgets
3. For each accessible widget:
   - Dynamically import component
   - Render into designated slot

### Expected
- Widgets render after built-in panels
- Each widget in proper container/slot
- Widgets styled consistently with page
- No layout disruption

### Widget Placement
```
Runtime Page
├─ [Built-in Panels]
├─ [Widget from Plugin A]
├─ [Widget from Plugin B]
└─ [Widget from Plugin C]
```

---

## Test: Widget Slots on Different Pages

### Pages Supporting Widgets
1. **Runtime Page** (`/runtime`)
   - Below panels section
2. **Background Page** (`/background`)
   - Below job list
3. **Settings Page** (`/settings`)
   - Below settings form (if exists)

### Action
1. Navigate to each page
2. Render widgets
3. Verify placement

### Expected
- Widgets appear in correct slot for each page
- Layout appropriate to page context
- Widgets don't conflict with page purpose

---

## Test: Widget RBAC Filtering

### Setup
1. 4 widgets exist:
   - Widget A: roles=['viewer']
   - Widget B: roles=['operator']
   - Widget C: roles=['admin']
   - Widget D: roles=['viewer', 'operator']

2. Logged in as operator

### Action
1. Fetch plugin metadata
2. Render accessible widgets

### Expected
- Widgets A, B, D rendered
- Widget C hidden (admin only)
- No errors for hidden widgets

### Role Matrix
```
| Role     | A | B | C | D |
|----------|---|---|---|---|
| viewer   | ✓ | ✗ | ✗ | ✓ |
| operator | ✗ | ✓ | ✗ | ✓ |
| admin    | ✗ | ✗ | ✓ | ✗ |
```

---

## Test: Optional vs Required Widgets

### Setup
1. Widget configuration:
   ```yaml
   ui:
     widgets:
       - id: required_widget
         required: true
       - id: optional_widget
         required: false
   ```

### Action
1. Load page
2. If required widget fails to load: show error, block page
3. If optional widget fails: show warning, continue

### Expected
- Required widget errors prevent page use
- Optional widget errors shown but page works
- User can dismiss optional widget errors

---

## Test: Widget Loading State

### Setup
1. Runtime page with widgets

### Sequence
1. **Initial**: Widget skeleton/placeholder
2. **Fetching**: "Loading widget..."
3. **Rendering**: Widget content visible
4. **Subscribed** (if live): Live indicator shows

### Expected
- Visual progression clear
- No flickering
- Placeholders match widget dimensions

---

## Test: Multiple Widgets Performance

### Setup
1. 10 plugins, each with 1 widget
2. All widgets accessible to user
3. Each widget has live channel subscription

### Action
1. Navigate to page with all widgets
2. Monitor load time and performance

### Expected
- Page load < 2 seconds
- All widgets rendered < 1.5s
- No jank during load
- Scrolling smooth (> 30 FPS)
- Memory usage reasonable

---

## Test: Widget Live Data Integration

### Setup
1. Widget with live channel:
   ```yaml
   live:
     channels:
       - "plugin:my_plugin:widget_data"
   ```

2. Widget component subscribes

### Action
1. Widget renders
2. Event sent to live channel
3. Widget receives and displays

### Expected
- Subscribe succeeds
- Event displays within 100ms (WS) or 2s (polling)
- Widget updates without full page reload
- Live indicator accurate

---

## Test: Widget Error Handling

### Scenarios

1. **Missing Component**: Component file not found
   - Expected: "Widget unavailable" message
   
2. **Import Error**: Component import fails
   - Expected: Error message, retry option
   
3. **Render Error**: Component throws during render
   - Expected: Error boundary catches it, shows error
   
4. **Live Channel Error**: Channel subscription fails
   - Expected: Widget still renders, shows offline indicator

### Verification
- Errors don't break page
- Other widgets unaffected
- User can retry

---

## Test: Widget Component Isolation

### Setup
1. Multiple widgets on same page
2. Each has independent state

### Action
1. Widget A: Enter form value
2. Widget B: Click button
3. Widget C: Trigger event

### Expected
- Widget A value persists
- Widget B action isolated
- Widget C event doesn't affect others
- No cross-widget state sharing

---

## Test: Widget CSS & Styling

### Setup
1. Widget with custom styles
2. Page with built-in styles

### Action
1. Widget renders
2. Check styling

### Expected
- Widget CSS scoped to widget
- Doesn't override page styles
- Doesn't affect other widgets
- Responsive (adapts to container)

---

## Test: Widget Responsive Container

### Setup
1. Widget in flexbox/grid container
2. Window resized

### Action
1. Resize browser
2. Check widget reflow

### Expected
- Widget adapts to container width
- Content readable at all sizes
- No overflow or cutoff
- Mobile-friendly (stacks on small screens)

---

## Test: Widget Data Fetching

### Setup
1. Widget component with async data fetch
2. Shows loading during fetch

### Action
1. Component mounts
2. Fetches `/api/plugin/<name>/widget/data`
3. Data received
4. Widget renders

### Expected
- Loading spinner shown
- Data displayed once loaded
- Error handling for fetch failures
- Retry available

---

## Test: Widget Reload on Page Navigation

### Setup
1. Widget loaded on `/runtime`
2. Navigate to `/background`
3. Navigate back to `/runtime`

### Action
1. Monitor widget on each visit

### Expected
- Widget unsubscribed when leaving page
- Widget resubscribed when returning
- No duplicate subscriptions
- State fresh (not cached)

---

## Test: Widget Configuration/Settings

### Setup
1. Widget with user-configurable options
2. Settings stored in localStorage

### Action
1. Change widget settings
2. Refresh page
3. Settings persisted

### Expected
- Settings saved correctly
- Restored on reload
- Each user has own settings
- Can reset to defaults

---

## Test: Widget Ordering

### Setup
1. 3 plugins with widgets in order: A, B, C
2. Fetched in same order

### Action
1. Render widgets
2. Check order on page

### Expected
- Widgets appear in order: A, B, C
- Deterministic (refresh keeps order)
- No random shuffling

---

## Test: Widget with Embedded Forms

### Setup
1. Widget contains form (input, textarea, etc.)
2. Form has submit button

### Action
1. Fill out form
2. Click submit
3. Widget sends data to `/api/plugin/<name>/widget/submit`

### Expected
- Form data sent correctly
- Response handled
- Success/error message shown
- Form can be reused

---

## Test: Widget Live Channel Cleanup

### Setup
1. Widget subscribed to plugin live channel
2. Page with multiple widgets

### Action
1. Navigate away from page
2. Monitor subscriptions

### Expected
- All widget channels unsubscribed
- Event callbacks removed
- Timers cleared
- No dangling connections

---

## Test: Widget Hidden/Shown Based on User Preference

### Setup
1. Multiple widgets on page
2. User preference: hide widget B

### Action
1. Load page with preference
2. Widget B hidden
3. Other widgets visible

### Expected
- User preference respected
- Hidden widgets not loaded (optimization)
- Can toggle visibility
- Preference persists

---

## Test: Widget Performance Benchmark

### Setup
1. Create 20 widgets with heavy rendering
2. Each has live subscriptions
3. Monitor metrics

### Action
1. Navigate to page with all widgets
2. Measure:
   - Time to first render
   - Time to interactive
   - Memory usage
   - CPU usage
   - FPS during scroll

### Expected
- Load time: < 3s
- Memory: < 50MB increase
- CPU: < 30% average
- FPS: > 30 during scroll

---

## Test: Widget with Notifications

### Setup
1. Widget emits notifications (e.g., new data arrived)
2. Toast or badge shown

### Action
1. Event received
2. Notification triggered

### Expected
- Notification appears
- Notification dismissible
- Multiple notifications stacked
- Auto-dismiss after timeout (if configured)

---

## Assertions Checklist
- [ ] Widgets render in correct page slots
- [ ] RBAC filtering prevents unauthorized access
- [ ] Optional widgets don't block page on error
- [ ] Required widgets prevent page use if broken
- [ ] Live channels subscribed and receiving data
- [ ] Widget updates within performance budget
- [ ] Multiple widgets don't interfere with each other
- [ ] CSS properly scoped to widgets
- [ ] Responsive layout works
- [ ] Async data loading works
- [ ] Error recovery available
- [ ] Memory properly managed on cleanup
- [ ] Performance acceptable with 20+ widgets
