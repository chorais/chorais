# Test Login Flow (CEIT-2.8.4.4 Spec)

## Login Page Behavior

### Initial Load (Unauthenticated)
- **Path**: `/login`
- **Sidebar**: Hidden
- **Form**: Email + Password fields visible
- **OAuth Buttons**: Microsoft and Google login buttons present
- **Logo**: Renders from `/static/logo.png`

### Basic Auth Flow (Email/Password)

#### Step 1: Fill Form
1. User enters email in "Email" field
2. User enters password in "Password" field
3. User clicks "Login" button

#### Step 2: API Call
- **Method**: `POST /auth/login`
- **Body**: `{ "username": email, "password": password }`
- **Credentials**: `include` (send session cookies)
- **Expected Response**:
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

#### Step 3: State Update
1. `authStore` updated with user info
2. `isAuthenticated` set to `true`
3. Sidebar becomes visible
4. User email displays in header

#### Step 4: Redirect
- **Destination**: `/runtime`
- **No manual intervention**: Automatic redirect via `goto()`

### OAuth Login Flow (Microsoft)

#### Step 1: Click "Login with Microsoft"
1. User clicks "Login with Microsoft" button
2. UI calls `GET /auth/login/microsoft`

#### Step 2: Authorization URL
- **Response**:
  ```json
  {
    "status": "redirect",
    "redirect_url": "https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id=...&state=..."
  }
  ```
- **Redirect**: Browser navigates to Microsoft login

#### Step 3: Microsoft Authenticates
1. User logs into Microsoft account
2. Microsoft redirects to `https://chorais.example.com/auth/callback/microsoft?code=...&state=...`

#### Step 4: Backend Callback Handling
- **Endpoint**: `/auth/callback/microsoft`
- **Backend**:
  1. Validates state token (CSRF protection)
  2. Exchanges code for ID token
  3. Validates ID token issuer/audience/expiry
  4. Looks up user by email in `web_users.yaml`
  5. Creates session with user roles
  6. Redirects to `/runtime`

#### Step 5: Session Established
- User authenticated as returned from identity mapping
- `authStore` populated with email + roles
- Sidebar visible
- Header shows user email

### OAuth Login Flow (Google)

#### Same as Microsoft, but:
- **Button**: "Login with Google"
- **Endpoint**: `GET /auth/login/google`
- **Callback**: `/auth/callback/google`
- **OAuth Provider**: Google (google.com)
- **ID Token Validation**: Google JWKS endpoint

### Error Handling

#### Missing Credentials
- **State**: Form submitted without email or password
- **Response**: `error = "Username and password are required"`
- **Display**: Red error banner above form

#### Invalid Credentials
- **Backend Response**: `401 Unauthorized` with `{ "detail": "Invalid credentials" }`
- **Display**: `error = "Invalid credentials"`
- **Form State**: Cleared (optional), error visible

#### OAuth State Invalid
- **Scenario**: State token expired or missing
- **Backend Response**: `403 Forbidden` with `{ "detail": "Invalid or expired state" }`
- **Redirect**: Back to `/login` (handled by backend redirect)
- **Display**: `oauthError = "Invalid or expired state"`

#### OAuth Identity Unmapped
- **Scenario**: Email from OAuth provider not in `web_users.yaml`
- **Backend Response**: `403 Forbidden` with `{ "detail": "User not found in system" }`
- **Action**: Backend redirects to `/login`

#### Network Error
- **State**: Fetch fails (no backend connectivity)
- **Catch**: `error = "Login failed"` or `oauthError = "...login failed"`
- **Display**: Error message visible, form remains

#### OAuth Disabled
- **Scenario**: `web.oauth.enabled = false` in config
- **Backend Response**: `501 Not Implemented`
- **Display**: `oauthError = "OAuth flow failed: Not Implemented"`
- **Action**: User sees error, form available

## Logout Flow

### Step 1: Click Logout
- **Location**: Header (visible when authenticated)
- **Button**: "Logout"

### Step 2: API Call
- **Method**: `POST /auth/logout`
- **Credentials**: `include`
- **Expected Response**: `200 OK`

### Step 3: State Clear
1. `authStore` reset to initial state
2. `isAuthenticated = false`
3. `user = null`

### Step 4: Redirect
- **Destination**: `/login`
- **Automatic**: Via `goto('/login')`

### Step 5: Session Destroyed
- **Backend**: Session cookie cleared
- **Frontend**: Local auth state cleared
- **Sidebar**: Hidden
- **Header**: Shows "Not authenticated"

## Post-Login Behavior

### Initial Visit to `/runtime`
1. Header visible with user email + roles
2. Sidebar visible with navigation (Dashboard, Background Jobs, Plugins, Settings)
3. Current page (/runtime) active in sidebar
4. Dashboard panels load:
   - RuntimeSummaryPanel: Calls `/api/runtime/summary`
   - ArtifactsPanel: Calls `/api/runtime/artifacts`
5. Loading state visible (spinner) during fetch

### Protected Routes
- **Test**: Unauthenticated user visits `/runtime`
- **Expected**: Redirect to `/login` (via `checkAuth()` on mount)

### Session Expiry
- **Scenario**: Session cookie expires while on `/runtime`
- **Trigger**: API call returns `401 Unauthorized`
- **Action**: Frontend redirects to `/login` (optional for Phase 1)

## Form Validation

### Email Field
- **Type**: `email`
- **Validation**: HTML5 email format
- **Placeholder**: `user@example.com`
- **Disabled During Submit**: Yes (prevent double-submit)

### Password Field
- **Type**: `password`
- **Validation**: Required (non-empty)
- **Masked**: Yes (dots/asterisks)
- **Disabled During Submit**: Yes

### Submit Button
- **State During Submit**: Disabled, text changes to "Logging in..."
- **State After Success**: Re-enabled
- **State After Error**: Re-enabled (form intact)
- **Keyboard**: Enter key submits form

## OAuth Button Behavior

### Microsoft Button
- **Class**: `.oauth-button.microsoft`
- **Icon**: Microsoft logo
- **Click Handler**: `handleOAuthLogin('microsoft')`
- **Disabled During Flow**: Yes
- **Text**: "Login with Microsoft"

### Google Button
- **Class**: `.oauth-button.google`
- **Icon**: Google logo
- **Click Handler**: `handleOAuthLogin('google')`
- **Disabled During Flow**: Yes
- **Text**: "Login with Google"

## Styling

### Color Scheme
- **Primary**: Dark blue (0f172a)
- **Background**: Light gray (f8fafc)
- **Error**: Red (ef4444)
- **Border**: Light border (e2e8f0)

### Layout
- **Max Width**: 400px (login card)
- **Padding**: Generous spacing (2rem around card)
- **Background**: Gradient (purple/blue)
- **Shadow**: Large shadow on card

### Form Styling
- **Group Margin**: 1.5rem
- **Input Padding**: 1rem
- **Border Radius**: 0.5rem
- **Focus**: Blue outline + shadow

## Assertions

1. ✅ `/login` renders without sidebar
2. ✅ Email field accepts valid email addresses
3. ✅ Password field masks input
4. ✅ Login button disabled during submission
5. ✅ Error message displays on failed login
6. ✅ OAuth buttons redirect to provider login
7. ✅ Microsoft button targets `GET /auth/login/microsoft`
8. ✅ Google button targets `GET /auth/login/google`
9. ✅ Successful login redirects to `/runtime`
10. ✅ Logout button calls `POST /auth/logout`
11. ✅ Logout clears session and redirects to `/login`
12. ✅ Unauthenticated access to `/runtime` redirects to `/login`
13. ✅ OAuth error messages display to user
14. ✅ Form validation prevents empty submission
15. ✅ Enter key submits form
