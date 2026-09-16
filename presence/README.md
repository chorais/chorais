# Chorais Presence UI (CEIT-2.8.4.4)

Chorais Presence is the visual operator console for Chorais runtime, dashboard system, and plugin interface. It integrates with the backend authentication system (CEIT-2.8.4.1–3) to provide a responsive web UI.

## Project Structure

```
presence/
├── src/
│   ├── app.d.ts              # TypeScript app types
│   ├── routes/
│   │   ├── +layout.svelte    # Root layout (header + sidebar + main)
│   │   ├── +page.svelte      # Root redirects to /runtime if authenticated
│   │   ├── login/
│   │   │   └── +page.svelte  # Login page (email/password + OAuth)
│   │   ├── runtime/
│   │   │   └── +page.svelte  # Dashboard (Runtime Summary + Artifacts)
│   │   ├── background/
│   │   │   └── +page.svelte  # Background Jobs
│   │   ├── plugins/
│   │   │   └── +page.svelte  # Plugins List
│   │   └── settings/
│   │       └── +page.svelte  # Settings (placeholder)
│   ├── lib/
│   │   ├── components/
│   │   │   ├── Header.svelte          # Top navigation bar
│   │   │   ├── Sidebar.svelte         # Left sidebar navigation
│   │   │   ├── RuntimeSummaryPanel.svelte
│   │   │   ├── ArtifactsPanel.svelte
│   │   │   ├── BackgroundJobsPanel.svelte
│   │   │   └── PluginsPanel.svelte
│   │   ├── api/
│   │   │   ├── auth.ts       # Login, logout, OAuth
│   │   │   ├── runtime.ts    # Runtime summary + artifacts
│   │   │   ├── background.ts # Background jobs
│   │   │   └── plugins.ts    # Plugins
│   │   └── stores/
│   │       └── auth.ts       # Auth state store
│   └── styles/
│       ├── main.scss         # Main stylesheet
│       ├── variables.scss    # SCSS variables
│       ├── typography.scss   # Font/heading styles
│       ├── layout.scss       # Grid/flexbox layout
│       └── panels.scss       # Panel component styles
├── static/                   # Static assets (logo, etc.)
├── tests/
│   └── ui/
│       ├── test_layout_structure_x27.md
│       ├── test_login_flow_x27.md
│       └── test_runtime_page_x27.md
├── package.json
├── svelte.config.js
├── vite.config.ts
├── tailwind.config.cjs
└── tsconfig.json
```

## Features

### Authentication
- **Basic Auth**: Email/password login via `/auth/login`
- **OAuth 2.0**: Microsoft 365 and Google provider support
- **State CSRF Protection**: 10-minute token TTL
- **Session Management**: 24-hour default TTL, auto-renewal
- **Role-Based Access**: Admin, operator, viewer roles

### Dashboards
- **Runtime Dashboard** (`/runtime`):
  - Runtime summary (status, uptime, version, mode)
  - Artifacts list (name, size, created date)
  
- **Background Jobs** (`/background`):
  - Job list with status (running, completed, failed)
  - Job timestamps and error messages
  
- **Plugins** (`/plugins`):
  - Plugin list with version and enabled status
  - Placeholder for deep plugin UI (CEIT-2.8.4.6)
  
- **Settings** (`/settings`):
  - Placeholder for future UI settings

### Layout
- **Header**: Logo, user email/roles, logout button
- **Sidebar**: Navigation with active page indicator
- **Responsive**: Desktop-first (2-column to 1-column on mobile)
- **Logo**: Configurable via `web.logo_path` in YAML

### Styling
- **SCSS**: Primary styling language
- **No inline styles**: All CSS in external SCSS files
- **No style blocks**: No `<style>` tags in Svelte components
- **Tailwind**: Optional (configured but not required)
- **Variables**: Centralized colors, spacing, breakpoints

### Error Handling
- **Loading states**: Spinner during API calls
- **Error states**: Red banner with error message
- **Empty states**: Center-aligned message
- **Disabled buttons**: During async operations
- **Form validation**: HTML5 email, required fields

## Development

### Install Dependencies
```bash
cd presence
npm install
```

### Development Server
```bash
npm run dev
```

Runs on `http://localhost:5173` (or next available port).

### Build
```bash
npm run build
```

Build output:
- **Location**: `../chorais/web/static/`
- **Contents**: SvelteKit static site (HTML, CSS, JS)
- **Adapter**: `@sveltejs/adapter-static`

### Configuration

#### Backend Integration
The build outputs to `chorais/web/static/`, which the FastAPI backend serves:
- `GET /` → `static/index.html`
- `GET /static/*` → `static/[file]`

#### Logo Path
Configurable in `chorais/config.yaml`:
```yaml
web:
  logo_path: /static/logo.png  # or URL to external logo
```

## Build Output

The SvelteKit build produces:
- **index.html**: Single-page app entry point
- **_app/**: JavaScript bundle
- **_app/**: CSS bundle
- **fonts/**: Web fonts (if used)

## API Contracts

### Authentication
- `POST /auth/login` - Basic auth login
- `POST /auth/logout` - Logout (clears session)
- `GET /auth/me` - Get current user
- `GET /auth/login/microsoft` - OAuth Microsoft login
- `GET /auth/login/google` - OAuth Google login
- `GET /auth/callback/microsoft` - OAuth Microsoft callback
- `GET /auth/callback/google` - OAuth Google callback

### Runtime
- `GET /api/runtime/summary` - Runtime status
- `GET /api/runtime/artifacts` - Artifacts list
- `GET /api/runtime/background` - Background jobs
- `GET /api/runtime/operator` - Operator stats (reserved)
- `GET /api/runtime/plugins` - Plugins list

## Type Safety

- **TypeScript**: 100% type-safe
- **SvelteKit**: Full TypeScript support
- **API Clients**: Typed requests/responses
- **Components**: Typed props and events
- **Strict Mode**: `"strict": true` in tsconfig.json

## Testing Strategy

### Phase 1 (Current - CEIT-2.8.4.4)
- **Type**: Spec documents (Markdown)
- **Coverage**: DOM structure, API contracts, error states
- **Tool**: Manual verification against specs

### Phase 2 (CEIT-2.8.4.5)
- **Type**: E2E tests (Playwright)
- **Coverage**: Full user flows, WebSocket integration
- **Tool**: Playwright browser automation

### Phase 3 (CEIT-2.8.4.6)
- **Type**: Integration tests
- **Coverage**: Plugin loading, dynamic UI rendering
- **Tool**: Playwright + mock plugins

## Build Integration

### Local Development
```bash
# Terminal 1: Backend
cd ~/dev/chorais
python -m chorais.web

# Terminal 2: Frontend
cd ~/dev/chorais/presence
npm run dev
```

### Production Build
```bash
cd ~/dev/chorais/presence
npm run build
```

This produces static files in `chorais/web/static/`, which FastAPI serves automatically.

### Docker Deployment
```dockerfile
# Build presence
WORKDIR /app/presence
RUN npm install && npm run build

# Backend serves static files
WORKDIR /app
CMD python -m chorais.web
```

## Limitations (Phase 1)

- **HTTP only**: No WebSocket polling yet (CEIT-2.8.4.5)
- **Static plugins**: No hot-reload (CEIT-2.8.4.6)
- **No persistence**: UI state not saved
- **No real-time**: Manual refresh required
- **Basic styling**: Functional, not production-polished

## Next Steps

### CEIT-2.8.4.5: WebSocket + Polling
- Auto-refresh dashboards
- Real-time job status updates
- Live artifact streaming

### CEIT-2.8.4.6: Plugin UI Integration
- Plugin-provided Svelte components
- Dynamic dashboard insertion
- Hot-reload capability

### CEIT-2.8.4.7: Playwright Tests
- Full E2E test coverage
- Browser automation
- CI/CD integration

## Rules Compliance

✅ **RULE 1**: SvelteKit project structure created  
✅ **RULE 2**: Build output → `chorais/web/static/`  
✅ **RULE 3**: Header with logo + Sidebar + Responsive layout  
✅ **RULE 4**: Auth UI with Basic + OAuth (Microsoft, Google)  
✅ **RULE 5**: Runtime, Background, Plugins dashboards  
✅ **RULE 6**: Phase 1 dynamic (HTTP only)  
✅ **RULE 7**: Backend static serving (unchanged)  
✅ **RULE 8**: Spec-style tests (3 markdown docs)  
✅ **RULE 9**: No deep plugin logic yet  

## License

Part of Chorais system. See main LICENSE file.
