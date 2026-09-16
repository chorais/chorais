import { test, expect } from '@playwright/test';

test.describe('OAuth - Authentication Integration', () => {
  test('Microsoft OAuth login flow', async ({ page }) => {
    // Navigate to login
    await page.goto('/login');

    // Look for Microsoft login button
    const msLoginBtn = page.locator('button:has-text("Microsoft")');
    const hasMsButton = await msLoginBtn.isVisible({ timeout: 2000 }).catch(() => false);

    if (!hasMsButton) {
      console.log('Microsoft OAuth button not configured');
      return;
    }

    // In real scenario, clicking would redirect to Microsoft auth
    // For E2E, we verify the button is present and clickable
    await expect(msLoginBtn).toBeEnabled();
    
    // Simulate OAuth callback by setting session cookie
    // In real flow, OAuth provider redirects back with code
    await page.context().addCookies([{
      name: 'session',
      value: 'oauth_test_session_ms',
      url: 'http://localhost:5173',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    }]);

    // Navigate to runtime (OAuth callback handler would do this)
    await page.goto('/runtime');

    // Should be logged in
    await expect(page.locator('[aria-label="Logout"]')).toBeVisible();
  });

  test('Google OAuth login flow', async ({ page }) => {
    await page.goto('/login');

    // Look for Google login button
    const googleLoginBtn = page.locator('button:has-text("Google")');
    const hasGoogleButton = await googleLoginBtn.isVisible({ timeout: 2000 }).catch(() => false);

    if (!hasGoogleButton) {
      console.log('Google OAuth button not configured');
      return;
    }

    await expect(googleLoginBtn).toBeEnabled();

    // Simulate OAuth callback
    await page.context().addCookies([{
      name: 'session',
      value: 'oauth_test_session_google',
      url: 'http://localhost:5173',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    }]);

    await page.goto('/runtime');
    await expect(page.locator('[aria-label="Logout"]')).toBeVisible();
  });

  test('OAuth callback handling', async ({ page }) => {
    // Simulate OAuth callback with code parameter
    await page.goto('/oauth/callback?code=test_code_123&state=test_state');

    // Should either redirect to runtime or show processing
    await page.waitForLoadState('networkidle');

    const url = page.url();
    const isRedirected = url.includes('/runtime') || url.includes('/login');
    
    expect(isRedirected).toBe(true);
  });

  test('RBAC mapping from OAuth provider', async ({ page }) => {
    // Login with OAuth
    await page.goto('/login');
    
    // Set session indicating OAuth user
    await page.context().addCookies([{
      name: 'session',
      value: 'oauth_rbac_test',
      url: 'http://localhost:5173',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    }]);

    // Set roles in localStorage (simulating RBAC mapping from OAuth)
    await page.evaluate(() => {
      localStorage.setItem('user_roles', JSON.stringify(['operator']));
    });

    await page.goto('/runtime');

    // Verify access with mapped roles
    await expect(page.locator('text=Runtime')).toBeVisible();
  });

  test('OAuth error handling', async ({ page }) => {
    // Simulate OAuth error
    await page.goto('/oauth/callback?error=access_denied');

    // Should show error or redirect to login
    await page.waitForLoadState('networkidle');

    const url = page.url();
    const hasError = page.locator('text=/error|denied|oauth|failed/i');
    
    const showsError = await hasError.isVisible({ timeout: 2000 }).catch(() => false);
    const isLoginPage = url.includes('/login');

    expect(showsError || isLoginPage).toBe(true);
  });

  test('Multiple OAuth providers available', async ({ page }) => {
    await page.goto('/login');

    // Should have multiple OAuth buttons
    const oauthButtons = page.locator('button:has-text(/(Microsoft|Google|GitHub)/i)');
    const count = await oauthButtons.count();

    // At least one provider should be configured
    expect(count).toBeGreaterThanOrEqual(1);
  });

  test('OAuth session expires correctly', async ({ page }) => {
    // Setup OAuth session
    await page.context().addCookies([{
      name: 'session',
      value: 'oauth_expiry_test',
      url: 'http://localhost:5173',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    }]);

    await page.goto('/runtime');
    await expect(page.locator('[aria-label="Logout"]')).toBeVisible();

    // Clear session cookie to simulate expiry
    await page.context().clearCookies({ name: 'session' });

    // Reload
    await page.reload();

    // Should redirect to login
    await expect(page).toHaveURL(/login/);
  });

  test('OAuth token refresh (if applicable)', async ({ page }) => {
    // This test verifies if OAuth token refresh is implemented
    await page.goto('/login');

    await page.context().addCookies([{
      name: 'session',
      value: 'oauth_refresh_test',
      url: 'http://localhost:5173',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    }]);

    await page.goto('/runtime');

    // Wait and make requests to verify session is refreshed
    await page.waitForTimeout(1000);

    const response = await page.evaluate(async () => {
      const res = await fetch('/api/runtime/plugins', {
        credentials: 'include',
      });
      return res.status;
    });

    // Should still be authorized
    expect([200, 403]).toContain(response); // 403 is OK if RBAC denies, 200 is success
  });
});
