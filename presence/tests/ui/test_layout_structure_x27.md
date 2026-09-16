# Test Layout Structure (CEIT-2.8.4.4 Spec)

## Expected DOM Structure

### Root Layout
```
#app
  ├─ <header>
  │  ├─ .logo-section
  │  │  ├─ <img src="/logo.png" alt="Chorais" class="logo" />
  │  │  └─ <h1>Chorais</h1>
  │  └─ .user-section
  │     ├─ .user-email (current user email)
  │     ├─ .user-roles (comma-separated roles)
  │     └─ <button class="logout-btn">Logout</button>
  │
  ├─ <nav> (sidebar, hidden on /login)
  │  └─ <ul>
  │     ├─ <li><a href="/runtime">Dashboard</a></li>
  │     ├─ <li><a href="/background">Background Jobs</a></li>
  │     ├─ <li><a href="/plugins">Plugins</a></li>
  │     └─ <li><a href="/settings">Settings</a></li>
  │
  └─ <main>
     └─ [page content]
```

### Login Page
```
<div class="login-container">
  <div class="login-card">
    <div class="login-header">
      <img src="/logo.png" alt="Chorais" class="login-logo" />
      <h1>Chorais</h1>
    </div>
    <form class="login-form">
      <div class="form-group">
        <label for="username">Email</label>
        <input id="username" type="email" />
      </div>
      <div class="form-group">
        <label for="password">Password</label>
        <input id="password" type="password" />
      </div>
      <button type="submit">Login</button>
    </form>
    <div class="oauth-divider">or</div>
    <div class="oauth-buttons">
      <button class="oauth-button microsoft">Login with Microsoft</button>
      <button class="oauth-button google">Login with Google</button>
    </div>
  </div>
</div>
```

## Layout Specifications

### Header
- **Height**: 60px minimum
- **Position**: Top of viewport (sticky)
- **Content**: Logo (left), User info + Logout button (right)
- **Background**: White with border-bottom
- **Responsive**: Full width on all screen sizes

### Sidebar
- **Width**: 200-250px (desktop), full width on mobile
- **Position**: Left side, fixed or sticky
- **Background**: Dark (primary-light color)
- **Navigation**: 4 items (Dashboard, Background Jobs, Plugins, Settings)
- **Active State**: Left border + highlight on current page
- **Responsive**: Horizontal on mobile, vertical on desktop

### Main Content
- **Padding**: 1.5rem on all sides
- **Background**: Light gray (background color)
- **Responsive**: Full width minus sidebar on desktop, full width on mobile

### Logo Integration
- **Default Path**: `/static/logo.png`
- **Fallback**: Rendered as `<img>` with alt text "Chorais"
- **Size**: 40px height in header, 60px height in login
- **Configurable**: Via `web.logo_path` in YAML config

## Navigation Flow

```
/login
  ├─ No sidebar visible
  ├─ Login form with email/password
  ├─ OAuth buttons (Microsoft, Google)
  └─ Success → redirect to /runtime

/runtime (authenticated)
  ├─ Sidebar visible
  ├─ Header with logout
  ├─ Dashboard content
  └─ [panels: RuntimeSummary, Artifacts]

/background (authenticated)
  ├─ Sidebar visible
  ├─ Background Jobs content
  └─ [panel: BackgroundJobs]

/plugins (authenticated)
  ├─ Sidebar visible
  ├─ Plugins content
  └─ [panel: Plugins]

/settings (authenticated)
  ├─ Sidebar visible
  ├─ Settings content
  └─ [placeholder for future]

/logout
  └─ redirect to /login
```

## Responsive Breakpoints

| Breakpoint | Width | Layout |
|-----------|-------|--------|
| Mobile    | < 640px | Single column, sidebar horizontal |
| Tablet    | 640-1024px | Sidebar toggleable, content full |
| Desktop   | > 1024px | Two-column (sidebar + content) |

## CSS Architecture

- **No inline styles** in components
- **All styles in SCSS files**:
  - `main.scss` (imports all others)
  - `variables.scss` (colors, spacing, breakpoints)
  - `typography.scss` (fonts, headings)
  - `layout.scss` (grid, flexbox)
  - `panels.scss` (panel styles)
- **Tailwind**: Optional, can be configured but not required
- **CSS-in-JS**: None (pure SCSS)

## Assertions

1. ✅ Header renders at top of every page
2. ✅ Sidebar hidden on /login, visible elsewhere
3. ✅ Logo loads from `/static/logo.png`
4. ✅ User email and roles display in header
5. ✅ Logout button clears session and redirects to /login
6. ✅ Navigation items active state reflects current page
7. ✅ Layout responsive at 640px, 1024px breakpoints
8. ✅ No CSS bleeding between pages
9. ✅ All SCSS properly scoped to components
10. ✅ Build output correctly placed in `chorais/web/static/`
