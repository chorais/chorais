import { test, expect } from '@playwright/test';

test.describe('Authentication - Login', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    // Ensure on login page
    await expect(page).toHaveURL(/login/);
  });

  test('successful login with valid credentials', async ({ page }) => {
    // Fill login form
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');

    // Submit form
    await page.click('button:has-text("Sign In")');

    // Should redirect to runtime page
    await expect(page).toHaveURL(/runtime/);

    // Should see main content
    await expect(page.locator('text=Runtime Summary')).toBeVisible();
  });

  test('failed login with invalid password', async ({ page }) => {
    // Fill login form with wrong password
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'wrongpassword');

    // Submit form
    await page.click('button:has-text("Sign In")');

    // Should stay on login page
    await expect(page).toHaveURL(/login/);

    // Should show error message
    await expect(page.locator('text=Invalid credentials')).toBeVisible();
  });

  test('failed login with nonexistent user', async ({ page }) => {
    // Fill login form with nonexistent user
    await page.fill('input[name="username"]', 'nonexistent@chorais.dev');
    await page.fill('input[name="password"]', 'somepassword');

    // Submit form
    await page.click('button:has-text("Sign In")');

    // Should stay on login page
    await expect(page).toHaveURL(/login/);

    // Should show error message
    await expect(page.locator('text=Invalid credentials')).toBeVisible();
  });

  test('logout redirects to login page', async ({ page }) => {
    // Login first
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');
    await page.click('button:has-text("Sign In")');
    await expect(page).toHaveURL(/runtime/);

    // Click logout
    await page.click('button[aria-label="Logout"]');

    // Should redirect to login
    await expect(page).toHaveURL(/login/);
  });

  test('session persists across page navigation', async ({ page, context }) => {
    // Login
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');
    await page.click('button:has-text("Sign In")');
    await expect(page).toHaveURL(/runtime/);

    // Navigate to different page
    await page.click('text=Background');
    await expect(page).toHaveURL(/background/);

    // Should still be logged in
    await expect(page.locator('[aria-label="Logout"]')).toBeVisible();

    // Navigate back to runtime
    await page.click('text=Runtime');
    await expect(page).toHaveURL(/runtime/);

    // Should still be logged in
    await expect(page.locator('[aria-label="Logout"]')).toBeVisible();
  });

  test('session cookie present after login', async ({ page }) => {
    // Login
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');
    await page.click('button:has-text("Sign In")');
    await expect(page).toHaveURL(/runtime/);

    // Get cookies
    const cookies = await page.context().cookies();

    // Should have session cookie
    const sessionCookie = cookies.find(c => c.name === 'session');
    expect(sessionCookie).toBeDefined();
    expect(sessionCookie.secure).toBe(true); // HTTPS only
    expect(sessionCookie.httpOnly).toBe(true); // No JavaScript access
  });

  test('login form validates empty fields', async ({ page }) => {
    // Try to submit with empty fields
    await page.click('button:has-text("Sign In")');

    // Should show validation errors
    await expect(page.locator('text=Username required')).toBeVisible();
    await expect(page.locator('text=Password required')).toBeVisible();
  });

  test('rate limit after multiple failed attempts', async ({ page }) => {
    // Attempt login multiple times with wrong password
    for (let i = 0; i < 10; i++) {
      await page.fill('input[name="username"]', 'testuser@chorais.dev');
      await page.fill('input[name="password"]', 'wrongpassword');
      await page.click('button:has-text("Sign In")');
    }

    // Should see rate limit message
    await expect(page.locator('text=Too many attempts')).toBeVisible({ timeout: 5000 });

    // Should show retry countdown
    await expect(page.locator(/Try again in \d+ seconds/)).toBeVisible();
  });
});
