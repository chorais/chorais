"""Security UI Testing Specification (CEIT-2.8.4.7)

Purpose: Comprehensive E2E security behavior testing for Presence UI

## Test Scenarios

### 1. Authentication Security
- Login form CSRF token protection
- Session cookie HttpOnly/Secure flags
- Redirect loops and session fixation prevention
- Logout clears session completely
- Failed login rate limiting UI feedback

### 2. RBAC Authorization UI
- Viewer role sees read-only interface
- Operator role sees operation controls
- Admin role sees full admin panel
- Unauthorized action attempts return 403
- UI dynamically shows/hides based on roles
- Permission denied banner on restricted routes

### 3. XSS Prevention
- Rich text input escapes HTML tags
- Error messages don't render user input
- Plugin content sandboxed in iframes
- No inline script execution in dynamic content
- External scripts blocked by CSP

### 4. CSRF Protection
- Forms include hidden CSRF token
- Token validation fails with stale token
- Token rotates after successful POST
- Cross-site form submission rejected
- CSRF error shown in UI

### 5. Rate Limiting UI
- 429 response shows "Too Many Requests" banner
- Retry-After header respected (timer shown)
- Login form rate limits show countdown
- WebSocket disconnect on rate limit
- User warned before hitting limit

### 6. Security Headers Validation
- HSTS header enforces HTTPS redirect
- X-Frame-Options prevents clickjacking
- CSP blocks unauthorized scripts
- X-Content-Type-Options prevents MIME sniffing
- Referrer-Policy respected in links

### 7. Session Security
- Session fingerprint detects IP/UA change
- Session expires after inactivity
- Sliding window extends session on activity
- Logout immediately invalidates session
- Multiple tabs sync logout

### 8. WebSocket Security
- WebSocket upgrade validated
- /api/runtime/live requires authentication
- WebSocket receives rate limit info
- Disconnect on authorization failure
- Reconnect attempts backoff exponentially

## Expected UI Behaviors

### Success Path
1. User lands on login page
2. Enters credentials
3. Submits form with CSRF token
4. Redirected to dashboard
5. Dashboard respects user role
6. All security headers present
7. Session maintained across tabs
8. Logout clears session completely

### Failure/Attack Paths
1. Stale CSRF token → form rejected, token refreshed
2. IP change → session invalidated, re-login required
3. Rate limit hit → 429 banner with countdown
4. Admin action as viewer → 403 denied banner
5. XSS attempt in input → escaped and displayed safely
6. WebSocket disconnect → automatic reconnect with backoff
7. Session timeout → redirect to login
8. CSRF cross-site attempt → form rejected

## Running Tests

```bash
# All security E2E tests
cd presence && npm test -- security_*.spec.ts

# Individual test
npx playwright test security_rate_limit.spec.ts

# With UI
npx playwright test --ui

# Debug mode
npx playwright test --debug
```

## Validating Test Results

1. All security headers present in responses
2. No XSS vulnerabilities detected by CSP
3. CSRF tokens properly validated
4. Rate limiting enforced at UI level
5. Session security verified
6. Authorization UI correctly shows/hides
7. WebSocket security headers validated
8. Redirect loops prevented

## Dark Tests (Attack Scenarios)

1. Replay attack: Use same CSRF token twice
2. Session hijacking: Change IP in same session
3. XSS injection: HTML in text fields
4. Rate limit bypass: Rapid fire requests
5. CSRF cross-site: Form from different domain
6. Weak TLS: downgrade attempt
7. Cookie theft: Check HttpOnly flag
8. Logout race condition: Logout + simultaneous action

## Integration Points

- Backend: `/auth/login`, `/auth/logout`, `/api/*`
- Proxy: Security headers, rate limiting, TLS
- Frontend: Session storage, error boundaries, RBAC
- WebSocket: `/api/runtime/live` upgrade validation
"""

import sys

if __name__ == "__main__":
    print(__doc__)
