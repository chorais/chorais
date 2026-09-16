# Test Runtime Page (CEIT-2.8.4.4 Spec)

## Runtime Page Overview

### Path
- **Route**: `/runtime`
- **Requires Authentication**: Yes
- **Redirect If Unauthenticated**: `/login`

### Layout
```
+------------------+
| Header (logo, user, logout)
+-----+--------- -----------+
|     |  Dashboard          |
| Nav |  ┌─────────────────┐|
|     |  │ Runtime Summary │|
|     |  │ - Status        │|
|     |  │ - Uptime        │|
|     |  │ - Version       │|
|     |  │ - Mode          │|
|     |  └─────────────────┘|
|     |  ┌─────────────────┐|
|     |  │ Artifacts       │|
|     |  │ - name          │|
|     |  │ - size          │|
|     |  │ - created_at    │|
|     |  └─────────────────┘|
+-----+---------------------+
```

### Initial Load
1. **Header**: User email + logout button
2. **Sidebar**: Active link on "Dashboard"
3. **Main Content**: Title "Dashboard"
4. **Panels**: 2 panels start loading

## API Calls

### RuntimeSummaryPanel

#### Endpoint
- **Path**: `/api/runtime/summary`
- **Method**: `GET`
- **Auth**: Required (session cookie)
- **Credentials**: `include`

#### Expected Response (200 OK)
```json
{
  "status": "running",
  "uptime": 3600,
  "version": "2.8.4",
  "mode": "embedded"
}
```

#### Implementation Location
- **Module**: `src/lib/api/runtime.ts` → `getRuntimeSummary()`
- **Component**: `src/lib/components/RuntimeSummaryPanel.svelte`
- **Store**: None (component state)

### ArtifactsPanel

#### Endpoint
- **Path**: `/api/runtime/artifacts`
- **Method**: `GET`
- **Auth**: Required (session cookie)
- **Credentials**: `include`

#### Expected Response (200 OK)
```json
[
  {
    "id": "artifact-1",
    "name": "model-v1.0",
    "created_at": "2026-07-15T10:00:00Z",
    "size": 1024000
  },
  {
    "id": "artifact-2",
    "name": "config-v1.1",
    "created_at": "2026-07-15T10:15:00Z",
    "size": 2048000
  }
]
```

#### Implementation Location
- **Module**: `src/lib/api/runtime.ts` → `getArtifacts()`
- **Component**: `src/lib/components/ArtifactsPanel.svelte`
- **Store**: None (component state)

## Component Behavior

### RuntimeSummaryPanel

#### States

##### Loading
- **Trigger**: Component mounted, API call in progress
- **Display**: Spinner (rotating circle)
- **Content**: Hidden
- **Duration**: < 5 seconds (typical)

##### Success
- **Trigger**: API returns 200 OK
- **Display**: Grid of 4 items (Status, Uptime, Version, Mode)
- **Items**: Centered boxes with label + value
- **Value Formatting**:
  - Status: As-is (e.g., "running")
  - Uptime: Converted to human format (e.g., "1h 0m" from 3600 seconds)
  - Version: As-is (e.g., "2.8.4")
  - Mode: As-is (e.g., "embedded")

##### Error
- **Trigger**: API returns non-200 status or network error
- **Display**: Red error banner
- **Message**: `error instanceof Error ? error.message : "Failed to load runtime summary"`
- **Content**: Not displayed

##### Empty
- **Trigger**: Data loaded but no summary available
- **Display**: Center-aligned text "No runtime data available"
- **Unlikely**: This endpoint typically always returns data

#### Styling
- **Panel**: White background, border, shadow
- **Header**: "Runtime Summary" title
- **Grid**: Auto-fit columns (min 150px), gap 1.5rem
- **Summary Items**: Flex column, centered, small text for labels

### ArtifactsPanel

#### States

##### Loading
- **Trigger**: Component mounted, API call in progress
- **Display**: Spinner
- **Content**: Hidden

##### Success
- **Trigger**: API returns 200 OK
- **Display**: List of artifacts
- **List Format**:
  ```
  - artifact name | size in human format | formatted date
  - artifact name | size in human format | formatted date
  - ...
  ```
- **Size Formatting**: "1.0 MB", "2.0 MB", "1.0 GB", etc.
- **Date Formatting**: Local datetime (e.g., "7/15/2026, 10:00:00 AM")

##### Error
- **Trigger**: API returns non-200 or network error
- **Display**: Red error banner
- **Message**: `error instanceof Error ? error.message : "Failed to load artifacts"`

##### Empty
- **Trigger**: API returns empty array `[]`
- **Display**: Center-aligned text "No artifacts available"

#### Styling
- **Panel**: White background, border, shadow
- **Header**: "Artifacts" title
- **List**: Vertical stack, items have padding + border-bottom
- **Size**: Muted gray text, smaller font

## Panel Structure

### Common Panel Pattern
```html
<div class="panel">
  <div class="panel-header">
    <h2>Panel Title</h2>
  </div>
  
  <div class="panel-body" [states]>
    [content or loading/error/empty states]
  </div>
</div>
```

### Panel CSS Classes
- `.panel`: Container
- `.panel-header`: Title section
- `.panel-body`: Content section
- `.panel-body.loading`: Active during fetch
- `.panel-body.error`: Active when error occurs
- `.panel-body.empty`: Active when no data

## Error Handling

### Network Error (e.g., backend down)
- **API Call**: `fetch()` rejects
- **Catch Block**: `catch (err)`
- **State**: `error = err.message`
- **Display**: Red error banner
- **User Action**: Can refresh page to retry

### API Error Response (e.g., 401, 403, 500)
- **API Call**: `fetch()` succeeds but `!response.ok`
- **Catch Block**: `throw new Error(...)`
- **State**: `error` set
- **Display**: Red error banner

### 401 Unauthorized (Session Expired)
- **Scenario**: Session cookie invalid or expired
- **Response**: 401 with error
- **Frontend**: Can redirect to `/login` (Phase 2 feature)
- **Phase 1**: Display error to user

### 403 Forbidden (Permission Denied)
- **Scenario**: User lacks `runtime.read` role
- **Response**: 403 with error
- **Display**: "Insufficient permissions" error

## Loading States

### Initial Load
- User visits `/runtime`
- Both panels show spinner immediately
- No content visible yet

### After 5 Seconds
- If either panel still loading: consider timeout
- Display timeout error to user

### Successful Load
- Spinners removed
- Content displayed immediately
- No transition animation (instant swap)

## Layout Responsiveness

### Desktop (> 1024px)
- Sidebar: Left (200px fixed)
- Main: Right, full remaining width
- Panels: Side-by-side if space allows
- Actual: Stack vertically (simpler)

### Tablet (640-1024px)
- Sidebar: Horizontal above main
- Panels: Full width, stack vertically

### Mobile (< 640px)
- Sidebar: Horizontal top nav
- Panels: Full width, stack vertically

## Data Types

### RuntimeSummary
```typescript
interface RuntimeSummary {
  status: string;      // e.g., "running"
  uptime: number;      // seconds
  version: string;     // e.g., "2.8.4"
  mode: string;        // e.g., "embedded"
}
```

### Artifact
```typescript
interface Artifact {
  id: string;          // unique identifier
  name: string;        // display name
  created_at: string;  // ISO 8601 datetime
  size: number;        // bytes
}
```

## Assertions

1. ✅ `/runtime` requires authentication
2. ✅ RuntimeSummaryPanel calls `/api/runtime/summary`
3. ✅ ArtifactsPanel calls `/api/runtime/artifacts`
4. ✅ Both panels show spinner while loading
5. ✅ Both panels show error banner on failure
6. ✅ Both panels show empty message if no data
7. ✅ Runtime summary displays 4 items (Status, Uptime, Version, Mode)
8. ✅ Uptime formatted as human-readable (e.g., "1h 0m")
9. ✅ Artifact list displays name, size, created date
10. ✅ Artifact size formatted with units (B, KB, MB, GB)
11. ✅ Artifact date formatted as local time
12. ✅ Panel headers visible and styled correctly
13. ✅ All API calls use credentials: 'include'
14. ✅ Error messages displayed to user
15. ✅ Layout responsive across breakpoints
16. ✅ No inline styles in components
17. ✅ All styling via SCSS
