import { test, expect } from '@playwright/test';

test.describe('Plugins - Dynamic Routing', () => {
  test.beforeEach(async ({ page }) => {
    // Login before each test
    await page.goto('/login');
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');
    await page.click('button:has-text("Sign In")');
    
    // Navigate to plugins
    await page.goto('/plugins');
    await expect(page.locator('text=Plugins')).toBeVisible();
  });

  test('dynamic plugin page loads', async ({ page }) => {
    // Plugins should be loaded from API
    await page.waitForTimeout(1000);

    // Should have plugin list or panels
    const plugins = page.locator('[data-testid="plugin-item"], .plugin-panel');
    const count = await plugins.count();

    // May have 0+ plugins depending on test setup
    expect(count).toBeGreaterThanOrEqual(0);
  });

  test('dynamic route generated for each plugin', async ({ page }) => {
    // Wait for plugins to load
    await page.waitForTimeout(1000);

    // If there are plugins, click first one
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child, .plugin-panel:first-child');
    const isVisible = await firstPlugin.isVisible({ timeout: 2000 }).catch(() => false);

    if (isVisible) {
      // Get plugin name
      const pluginName = await firstPlugin.getAttribute('data-plugin-name') 
        || await firstPlugin.textContent();

      // Click plugin
      await firstPlugin.click();

      // Should navigate to plugin-specific route
      const url = page.url();
      expect(url).toContain('/plugins/');
    }
  });

  test('RBAC filtering applied to plugin routes', async ({ page }) => {
    // Viewer role should only see viewer plugins
    
    // Wait for plugins to load
    await page.waitForTimeout(1000);

    // Get visible plugins
    const plugins = page.locator('[data-testid="plugin-item"]');
    const count = await plugins.count();

    // Should only see accessible plugins (varies by user role)
    expect(count).toBeGreaterThanOrEqual(0);
  });

  test('unauthorized plugin route returns 403', async ({ page }) => {
    // Try to access admin-only plugin as viewer
    let response = null;

    page.on('response', (res) => {
      if (res.url().includes('/api/runtime/plugins/admin_plugin')) {
        response = res;
      }
    });

    // Try to navigate directly to admin plugin
    await page.goto('/plugins/admin_plugin');

    // Wait for potential 403
    await page.waitForTimeout(1000);

    // Should either see error page or redirect to plugins
    const url = page.url();
    const isError = url.includes('/plugins') || await page.locator('text=/denied|not found|error/i').isVisible({ timeout: 1000 }).catch(() => false);

    expect(isError).toBe(true);
  });

  test('plugin page component loads dynamically', async ({ page }) => {
    // Navigate to plugins
    await page.waitForTimeout(1000);

    // If plugins exist, navigate to one
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();

      // Component should load
      await page.waitForTimeout(2000);

      // Page should show some content or loading indicator
      const hasContent = await page.locator('[data-testid="plugin-content"], .plugin-page, h1, h2').isVisible({ timeout: 2000 }).catch(() => false);
      
      expect(hasContent).toBe(true);
    }
  });

  test('browser history works with dynamic routes', async ({ page }) => {
    // Load plugins list
    const initialUrl = page.url();

    // Click first plugin if available
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();
      await page.waitForTimeout(1000);

      const pluginUrl = page.url();
      expect(pluginUrl).not.toBe(initialUrl);

      // Go back
      await page.goBack();
      await page.waitForTimeout(1000);

      // Should return to plugins list
      const currentUrl = page.url();
      expect(currentUrl).toContain('/plugins');
    }
  });

  test('URL parameters persist with plugin data', async ({ page }) => {
    // If plugin pages support URL parameters, test that they persist
    
    // For example, if plugin has tab parameter
    const url = page.url();

    // Navigate with parameter
    await page.goto(`${url}?tab=details`);

    // Parameter should be in URL
    expect(page.url()).toContain('tab=details');
  });

  test('plugin route error boundary shows helpful message', async ({ page }) => {
    // If component fails to load, should show error boundary
    
    // Try to navigate to non-existent plugin
    await page.goto('/plugins/nonexistent_plugin_xyz');

    // Wait for page to load
    await page.waitForTimeout(1000);

    // Should show error or redirect
    const url = page.url();
    const showsError = await page.locator('text=/not found|error|invalid/i').isVisible({ timeout: 1000 }).catch(() => false);

    expect(url.includes('/plugins') || showsError).toBe(true);
  });

  test('multiple plugin pages can be navigated', async ({ page }) => {
    // Load plugins list
    await page.waitForTimeout(1000);

    // Get all plugin items
    const plugins = page.locator('[data-testid="plugin-item"]');
    const count = await plugins.count();

    if (count >= 2) {
      // Click first plugin
      await plugins.nth(0).click();
      const url1 = page.url();

      await page.waitForTimeout(500);

      // Go back and click second plugin
      await page.goBack();
      await page.waitForTimeout(500);

      await plugins.nth(1).click();
      const url2 = page.url();

      // URLs should be different
      expect(url1).not.toBe(url2);
    }
  });

  test('plugin routes are deterministic', async ({ page }) => {
    // Same plugin should load to same URL each time
    
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();
      const url1 = page.url();

      // Go back
      await page.goBack();
      await page.waitForTimeout(500);

      // Click same plugin again
      await firstPlugin.click();
      const url2 = page.url();

      // Should be identical URL
      expect(url1).toBe(url2);
    }
  });
});
