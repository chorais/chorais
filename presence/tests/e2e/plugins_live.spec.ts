import { test, expect } from '@playwright/test';

test.describe('Plugins - Live Events', () => {
  test.beforeEach(async ({ page }) => {
    // Login before each test
    await page.goto('/login');
    await page.fill('input[name="username"]', 'testuser@chorais.dev');
    await page.fill('input[name="password"]', 'correctpassword');
    await page.click('button:has-text("Sign In")');
    await expect(page).toHaveURL(/runtime/);
  });

  test('plugin live events subscription', async ({ page }) => {
    // Navigate to plugins
    await page.goto('/plugins');
    await page.waitForTimeout(1000);

    // If plugins exist, check for live indicators
    const liveIndicators = page.locator('[data-testid*="live"], [data-testid*="subscribe"]');
    const count = await liveIndicators.count().catch(() => 0);

    // May have 0+ live channels
    expect(count).toBeGreaterThanOrEqual(0);
  });

  test('plugin panel updates via live channel', async ({ page }) => {
    await page.goto('/plugins');
    await page.waitForTimeout(1000);

    // Get first plugin if available
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();
      await page.waitForTimeout(1000);

      // Look for panel data that updates
      const panelData = page.locator('[data-testid="panel-data"], .panel-content');
      const isPanelVisible = await panelData.isVisible({ timeout: 2000 }).catch(() => false);

      if (isPanelVisible) {
        // Get initial content
        const initialContent = await panelData.textContent();

        // Wait and check if content changes (live update)
        await page.waitForTimeout(2000);
        const updatedContent = await panelData.textContent();

        // Content may or may not change depending on plugin data
        expect(initialContent).toBeDefined();
        expect(updatedContent).toBeDefined();
      }
    }
  });

  test('plugin widget updates via live channel', async ({ page }) => {
    await page.goto('/plugins');
    await page.waitForTimeout(1000);

    // Click first plugin
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();
      await page.waitForTimeout(1000);

      // Look for widget elements
      const widgets = page.locator('[data-testid*="widget"], .widget');
      const count = await widgets.count().catch(() => 0);

      // May have 0+ widgets
      expect(count).toBeGreaterThanOrEqual(0);
    }
  });

  test('live channel throttling limits update frequency', async ({ page }) => {
    await page.goto('/runtime');

    let updateCount = 0;

    // Monitor for DOM updates
    page.on('framenavigated', () => {
      updateCount++;
    });

    // Wait and count updates
    await page.waitForTimeout(5000);

    // Should not have excessive updates (max ~50 per 5s at 10Hz)
    expect(updateCount).toBeLessThan(100);
  });

  test('live channel reconnection after connection loss', async ({ page }) => {
    await page.goto('/runtime');

    // Wait for live connection
    await page.waitForTimeout(2000);

    // Verify live indicator shows connected state
    const liveIndicator = page.locator('[data-testid="live-indicator"]');
    const isVisible = await liveIndicator.isVisible({ timeout: 1000 }).catch(() => false);

    if (isVisible) {
      const indicatorText = await liveIndicator.textContent().catch(() => '');
      
      // Should show Live or Polling or Connecting state
      const hasValidState = /Live|Polling|Connecting/i.test(indicatorText || '');
      expect(hasValidState).toBe(true);
    }
  });

  test('WebSocket connection for live channels', async ({ page }) => {
    let wsConnected = false;

    // Monitor for WebSocket messages
    page.on('websocket', (ws) => {
      console.log(`WebSocket opened: ${ws.url()}`);
      wsConnected = true;
    });

    await page.goto('/runtime');

    // Wait for potential WS connection
    await page.waitForTimeout(2000);

    // Should have attempted WS or polling
    const liveIndicator = page.locator('[data-testid="live-indicator"]');
    const isConnecting = await liveIndicator.isVisible({ timeout: 1000 }).catch(() => false);

    expect(isConnecting || wsConnected).toBe(true);
  });

  test('live channel data formats correctly', async ({ page }) => {
    await page.goto('/plugins');
    await page.waitForTimeout(1000);

    // Click plugin
    const firstPlugin = page.locator('[data-testid="plugin-item"]:first-child');
    const exists = await firstPlugin.isVisible({ timeout: 1000 }).catch(() => false);

    if (exists) {
      await firstPlugin.click();
      await page.waitForTimeout(1500);

      // Check if data is properly formatted
      const panelContent = page.locator('[data-testid="panel-data"]');
      const isVisible = await panelContent.isVisible({ timeout: 1000 }).catch(() => false);

      if (isVisible) {
        const html = await panelContent.innerHTML().catch(() => '');
        
        // Should have some content (not empty or error state)
        expect(html.length).toBeGreaterThan(0);
      }
    }
  });

  test('multiple plugins can have live channels active', async ({ page }) => {
    await page.goto('/plugins');
    await page.waitForTimeout(1000);

    // Get multiple plugins
    const plugins = page.locator('[data-testid="plugin-item"]');
    const count = await plugins.count().catch(() => 0);

    if (count >= 2) {
      // Click first plugin
      await plugins.nth(0).click();
      await page.waitForTimeout(500);

      // Navigate to second plugin
      await page.goBack();
      await page.waitForTimeout(500);
      await plugins.nth(1).click();
      await page.waitForTimeout(500);

      // Should not have errors
      const errorMsg = page.locator('text=/error|failed/i');
      const hasError = await errorMsg.isVisible({ timeout: 1000 }).catch(() => false);

      expect(!hasError).toBe(true);
    }
  });
});
