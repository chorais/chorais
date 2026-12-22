import { defineConfig, devices } from '@playwright/test';

/**
 * Playwright configuration for Chorais Web Interface E2E tests
 */
export default defineConfig({
  testDir: '.',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  
  use: {
    baseURL: 'http://localhost:5173',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },

  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
    },
  ],

  // WS-9 (AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-TESTING-AND-EVIDENCE-
  // DIRECTION-01 B2): the previous command ('npm run build && node build')
  // built the adapter-static site (written to ../chorais/web/static) and
  // then ran a non-existent 'node build' entry — it never served the
  // baseURL port. The corrected harness serves the SvelteKit dev server on
  // the configured baseURL; the Vite proxy forwards /auth, /api and /ws to
  // the Sutarti runtime at VITE_API_ENDPOINT (default
  // http://localhost:8080), which the WS-9 harness starts separately
  // WITHOUT CHORAIS_OLLAMA_ENDPOINT for deterministic fail-closed refusal.
  webServer: {
    command: 'npm run dev -- --port 5173 --strictPort',
    url: 'http://localhost:5173',
    reuseExistingServer: !process.env.CI,
    timeout: 120 * 1000,
  },
});
