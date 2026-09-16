# Presence Backend Integration Guide

## Overview

Chorais Presence (CEIT-2.8.4.4) is a SvelteKit static site that integrates with the FastAPI backend (CEIT-2.8.4.1–3) via HTTP API calls.

## Build Output

### SvelteKit Static Adapter Configuration

File: `presence/svelte.config.js`
```javascript
export default {
  kit: {
    adapter: adapter({
      pages: '../chorais/web/static',
      assets: '../chorais/web/static',
      fallback: 'index.html',
      precompress: false,
      strict: true
    })
  }
};
```

### Build Output Location
```
presence/build/
  ├── index.html              (SPA entry point)
  ├── _app/                   (JavaScript + CSS bundle)
  │   ├── [hash].js           (App bundle)
  │   ├── [hash].css          (Tailwind/SCSS)
  │   └── ...
  └── ...
```

### Destination After Build
```
npm run build
  ↓
Build output copied to: chorais/web/static/
  ├── index.html
  ├── _app/
  └── ...
```

## Backend Integration Points

### File Serving

The FastAPI backend (CEIT-2.8.4.1) serves Presence via static file middleware:

```python
# chorais/web/app.py
from fastapi.staticfiles import StaticFiles

app.mount('/static', StaticFiles(directory='chorais/web/static'), name='static')

@app.get('/')
async def root():
    return FileResponse('chorais/web/static/index.html')

@app.get('/{path:path}')
async def fallback(path: str):
    # SPA fallback: all routes served by index.html
    return FileResponse('chorais/web/static/index.html')
```

### Single-Page App (SPA) Routing

- **Entry Point**: `/` → serves `chorais/web/static/index.html`
- **Routing**: SvelteKit handles all routes client-side
- **Fallback**: All 404s redirect to `index.html` (SPA pattern)

### API Endpoints

Presence makes HTTP calls to backend API:

#### Auth Endpoints
- `POST /auth/login` - Login with email/password
- `POST /auth/logout` - Logout
- `GET /auth/me` - Current user info
- `GET /auth/login/microsoft` - OAuth Microsoft redirect
- `GET /auth/login/google` - OAuth Google redirect
- `GET /auth/callback/microsoft` - OAuth callback
- `GET /auth/callback/google` - OAuth callback

#### Runtime Endpoints (RBAC-protected)
- `GET /api/runtime/summary` - Runtime status (requires: `runtime.read`)
- `GET /api/runtime/artifacts` - Artifacts (requires: `runtime.read`)
- `GET /api/runtime/background` - Background jobs (requires: `background.read`)
- `GET /api/runtime/plugins` - Plugins (requires: `plugins.read`)

### CORS Configuration

By default, SPA running on same origin doesn't need CORS.

**If running on different origin** (e.g., `http://ui.localhost:5173`):
```python
# chorais/web/app.py
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173', 'http://ui.localhost:5173'],
    allow_methods=['GET', 'POST'],
    allow_credentials=True
)
```

### Session Cookies

Auth session uses HttpOnly + Secure + SameSite=Strict cookies:

```
Set-Cookie: session=<token>; HttpOnly; Secure; SameSite=Strict; Path=/; Max-Age=86400
```

Presence automatically includes cookies in all API calls via `credentials: 'include'`.

## Deployment Modes

### Embedded Mode (Production)
```
Browser
  ↓ GET /
Backend (FastAPI)
  ├─ Serves: chorais/web/static/index.html
  └─ Serves: chorais/web/static/* (CSS, JS, etc.)

Browser
  ↓ POST /auth/login
Backend (FastAPI)
  ├─ Validates credentials
  ├─ Sets session cookie
  └─ Returns user info

Browser (with session cookie)
  ↓ GET /api/runtime/summary
Backend (FastAPI)
  ├─ Validates session
  ├─ Checks RBAC
  └─ Returns data
```

### Standalone Mode (Development)
```
Presence SPA
  ↓ npm run dev
SvelteKit Dev Server
  (usually http://localhost:5173)

Presence
  ↓ POST /auth/login
FastAPI Backend
  (usually http://localhost:8000)
  [CORS required]
```

## YAML Configuration

### Web Config
```yaml
web:
  enabled: true
  mode: embedded              # or 'standalone'
  port: 8080                  # Backend port
  logo_path: /static/logo.png # Logo path (configurable)
  admin_password_file: ~/.chorais/admin.pass
  user_file: ~/.chorais/web_users.yaml
  oauth:
    enabled: true
    providers:
      microsoft:
        client_id: "..."
        client_secret: "..."
        redirect_uri: "https://chorais.example.com/auth/callback/microsoft"
      google:
        client_id: "..."
        client_secret: "..."
        redirect_uri: "https://chorais.example.com/auth/callback/google"
```

### Logo Integration
- **Default**: `/static/logo.png` (served from `chorais/web/static/logo.png`)
- **Custom**: Set `web.logo_path` to any URL
- **Frontend**: Read from `web.logo_path` config endpoint (future)

## Build & Deploy Pipeline

### Local Development
```bash
# Terminal 1: Backend
cd ~/dev/chorais
python -m chorais.web

# Terminal 2: Frontend
cd ~/dev/chorais/presence
npm run dev

# Visit http://localhost:5173 (SvelteKit dev server)
# Or http://localhost:8000 (embedded via FastAPI)
```

### Production Build
```bash
cd ~/dev/chorais/presence
npm run build

# Outputs to: chorais/web/static/
# Ready to be served by FastAPI backend
```

### Docker Build
```dockerfile
# Multi-stage build

FROM node:20-alpine AS presence-build
WORKDIR /app/presence
COPY presence/package*.json ./
RUN npm ci
COPY presence/src ./src
COPY presence/svelte.config.js .
COPY presence/vite.config.ts .
COPY presence/tailwind.config.cjs .
COPY presence/tsconfig.json .
RUN npm run build

FROM python:3.12-slim
WORKDIR /app
COPY --from=presence-build /app/chorais/web/static ./chorais/web/static
COPY chorais/ ./chorais/
COPY requirements.txt pyproject.toml ./
RUN pip install -e .
CMD python -m chorais.web
```

## URL Routing

### Frontend Routing (SvelteKit)
| Route | Component | Auth Required |
|-------|-----------|----------------|
| `/` | Redirect to `/runtime` if authenticated, else `/login` | No |
| `/login` | Login form + OAuth buttons | No |
| `/runtime` | Dashboard (Runtime Summary + Artifacts) | Yes |
| `/background` | Background Jobs panel | Yes |
| `/plugins` | Plugins list | Yes |
| `/settings` | Settings placeholder | Yes |

### Backend Static Serving
| URL | File | Type |
|-----|------|------|
| `/` | `chorais/web/static/index.html` | HTML |
| `/static/logo.png` | `chorais/web/static/logo.png` | Image |
| `/static/_app/*.js` | `chorais/web/static/_app/*.js` | JavaScript |
| `/static/_app/*.css` | `chorais/web/static/_app/*.css` | CSS |

### Backend API Routes
| URL | Handler | Auth |
|-----|---------|------|
| `POST /auth/login` | `endpoints.login()` | No |
| `POST /auth/logout` | `endpoints.logout()` | Yes (optional) |
| `GET /auth/me` | `endpoints.me()` | Yes |
| `GET /api/runtime/summary` | `runtime.get_summary()` | Yes (runtime.read) |
| `GET /api/runtime/artifacts` | `runtime.get_artifacts()` | Yes (runtime.read) |
| `GET /api/runtime/background` | `runtime.get_background()` | Yes (background.read) |
| `GET /api/runtime/plugins` | `runtime.get_plugins()` | Yes (plugins.read) |

## API Response Formats

### Login Response
```json
{
  "status": "ok",
  "user": {
    "email": "user@example.com",
    "roles": ["operator"]
  },
  "csrf_token": "..."
}
```

### Runtime Summary
```json
{
  "status": "running",
  "uptime": 3600,
  "version": "2.8.4",
  "mode": "embedded"
}
```

### Artifacts List
```json
[
  {
    "id": "artifact-1",
    "name": "model-v1.0",
    "created_at": "2026-07-15T10:00:00Z",
    "size": 1024000
  }
]
```

### Background Jobs
```json
[
  {
    "id": "job-1",
    "name": "Training",
    "status": "running",
    "started_at": "2026-07-15T10:00:00Z",
    "completed_at": null
  }
]
```

### Plugins
```json
[
  {
    "id": "plugin-1",
    "name": "Advanced Analytics",
    "version": "1.0.0",
    "enabled": true
  }
]
```

## Error Handling

### 401 Unauthorized
**Cause**: Session cookie invalid or expired  
**Frontend**: Redirect to `/login`  
**Response**:
```json
{ "detail": "Unauthorized" }
```

### 403 Forbidden
**Cause**: Insufficient permissions or invalid state  
**Frontend**: Display error message  
**Response**:
```json
{ "detail": "Forbidden" }
```

### 404 Not Found
**Cause**: API endpoint doesn't exist  
**Frontend**: Display error  
**Response**:
```json
{ "detail": "Not Found" }
```

### 501 Not Implemented
**Cause**: OAuth disabled in config  
**Frontend**: Display error message  
**Response**:
```json
{ "detail": "OAuth not enabled" }
```

## Security Considerations

### CSRF Protection
- ✅ OAuth state tokens (10-minute TTL)
- ✅ Double-submit cookie pattern
- ✅ SameSite=Strict on session cookies

### Session Security
- ✅ HttpOnly cookies (no JavaScript access)
- ✅ Secure flag on HTTPS
- ✅ 24-hour TTL with auto-renewal
- ✅ Automatic cleanup of expired sessions

### API Security
- ✅ Role-based access control (RBAC)
- ✅ Email-based identity mapping
- ✅ ID token validation
- ✅ State token validation

### Frontend Security
- ✅ SPA served over HTTPS
- ✅ CSP headers recommended
- ✅ No sensitive data in localStorage
- ✅ Type-safe TypeScript

## Testing

### Unit Tests
```bash
cd presence
npm test  # (future: vitest)
```

### Spec Tests
```bash
# Read Markdown specs:
# tests/ui/test_layout_structure_x27.md
# tests/ui/test_login_flow_x27.md
# tests/ui/test_runtime_page_x27.md
```

### E2E Tests (CEIT-2.8.4.7)
```bash
# Playwright tests (future)
npx playwright test
```

### Manual Testing
1. Start backend: `python -m chorais.web`
2. Build presence: `cd presence && npm run build`
3. Visit: `http://localhost:8000`
4. Test login, navigation, API calls

## Troubleshooting

### API Calls Failing (404)
- Check backend is running: `curl http://localhost:8000/auth/me`
- Check build output in `chorais/web/static/`
- Verify API endpoints exist in backend

### Session Not Persisting
- Check session cookie: Developer Tools → Application → Cookies
- Verify `HttpOnly` flag set
- Check backend session store is working

### CORS Errors
- Backend and frontend on different origins?
- Add CORS middleware to FastAPI (see above)
- Check `allow_credentials: true`

### Build Output Missing
- Ensure: `npm run build` completed successfully
- Check: `chorais/web/static/` exists with files
- Verify: `svelte.config.js` adapter paths are correct

### Logo Not Loading
- Check: `/static/logo.png` exists in `chorais/web/static/`
- Or configure `web.logo_path` in YAML
- Verify browser cache cleared

## Future Enhancements

### CEIT-2.8.4.5: WebSocket Integration
- Real-time dashboard updates
- Live job status streaming
- Artifact download progress

### CEIT-2.8.4.6: Plugin UI
- Plugin-provided Svelte components
- Dynamic dashboard insertion
- Plugin configuration UI

### CEIT-2.8.4.7: E2E Tests
- Playwright test suite
- CI/CD integration
- Coverage reporting
