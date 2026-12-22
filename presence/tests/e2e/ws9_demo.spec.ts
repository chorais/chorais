// WS-9 browser evidence (BT-01..BT-12).
//
// Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
// IMPLEMENTATION-COMMISSION-01, under the Browser Testing and Evidence
// Direction (executable browser-to-backend-to-runtime evidence is REQUIRED
// for GREEN acceptance).
//
// Real path only (I01/I02): the Sutarti runtime under test is the REAL
// serving runtime at VITE_API_ENDPOINT (default http://localhost:8080),
// reached through the Vite dev-server proxy, executing real chord fixtures
// through the real production bootstrap. No fake execution engine is
// substituted anywhere in this suite.
//
// Harness contract (WS9-IMPL-D4 records the exact commands):
//   1. Sutarti runtime started WITHOUT CHORAIS_OLLAMA_ENDPOINT (the
//      governance fixture then fails closed deterministically), with a
//      hermetic credential estate:
//        SUTARTI_ADMIN_PASSWORD_FILE  (bcrypt hash of the test password)
//        SUTARTI_SECURITY_POLICY / SUTARTI_ROLES_FILE
//   2. Playwright webServer starts the SvelteKit dev server on :5173
//      (the corrected WS-9 harness); /auth, /api and /ws are proxied to
//      the runtime.
//   3. The test password is supplied via SUTARTI_TEST_ADMIN_PASSWORD.
//
// Known coalescing note (recorded in WS9-IMPL-D4): the live feed's 10 Hz
// throttle may coalesce the started+completed pair for fast deterministic
// executions, so BT-05 asserts the completed phase, which is pinned by the
// REAL execution result — never by event absence.

import { test, expect } from '@playwright/test';

const ADMIN_USER = 'admin';
const ADMIN_PASSWORD = process.env.SUTARTI_TEST_ADMIN_PASSWORD ?? 'ws9-browser-pass-123';

// The independent expected allow-list (A-1): asserted verbatim so any
// server-side drift is caught by the browser evidence itself.
// Mirrors DEMO_CHORD_FIXTURE_ALLOWLIST in sutarti/web/api.py (10 entries
// since the ws6d guided-rubric variant was added in the visual-polish cycle
// Turn 3).
const EXPECTED_FIXTURE_PATHS = [
  'tests/fixtures/chorus/minimal.chord',
  'tests/fixtures/cluster/ws6a_cluster_execution.chord',
  'tests/fixtures/cluster/ws6b_cluster_three_member.chord',
  'tests/fixtures/cluster/ws6a_cluster_execution_live.chord',
  'tests/fixtures/cluster/ws6b_cluster_three_member_live.chord',
  'tests/fixtures/cluster/ws6d_cluster_cce_live.chord',
  'tests/fixtures/cluster/ws6d_cluster_cce_live_guided.chord',
  'tests/fixtures/cluster/ws6d_cluster_cce_live_stdlib.chord',
  'tests/fixtures/cluster/ws6d_cluster_both_live.chord',
  'tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord',
  'tests/fixtures/breakthrough/sky_blue.chord'
];

async function login(page: import('@playwright/test').Page): Promise<void> {
  await page.goto('/');
  await expect(page).toHaveURL(/login/);
  await page.fill('#username', ADMIN_USER);
  await page.fill('#password', ADMIN_PASSWORD);
  await page.click('button:has-text("Sign in")');
  await expect(page).not.toHaveURL(/login/);
}

test.describe('WS-9 MVP demonstration (BT-01..BT-12)', () => {
  test('BT-01 authenticated browser opens /demo', async ({ page }) => {
    await login(page);
    await page.goto('/demo');
    await expect(page.locator('[data-testid="demo-page"]')).toBeVisible();
    await expect(page.locator('h1', { hasText: 'MVP Demonstration' })).toBeVisible();
  });

  test('BT-02 fixture picker offers only the server allow-list', async ({ page }) => {
    await login(page);
    await page.goto('/demo');
    const select = page.locator('[data-testid="fixture-select"]');
    await expect(select).toBeVisible();
    const options = select.locator('[data-testid="fixture-option"]');
    await expect(options).toHaveCount(EXPECTED_FIXTURE_PATHS.length);
    const values = await options.evaluateAll((els) =>
      els.map((el) => (el as HTMLOptionElement).value)
    );
    expect(new Set(values)).toEqual(new Set(EXPECTED_FIXTURE_PATHS));
    // Every option also publishes its fixture description.
    await select.selectOption(EXPECTED_FIXTURE_PATHS[0]);
    await expect(page.locator('[data-testid="fixture-description"]')).toBeVisible();
  });

  test('BT-03/04/05/06/09 golden chord executes end to end through the real runtime', async ({
    page
  }) => {
    test.setTimeout(120_000);
    await login(page);
    await page.goto('/demo');

    const select = page.locator('[data-testid="fixture-select"]');
    await select.selectOption('tests/fixtures/chorus/minimal.chord');
    await expect(page.locator('[data-testid="run-demo"]')).toBeEnabled();

    // BT-03: submit through Sutarti.
    await page.click('[data-testid="run-demo"]');

    // BT-04: real execution completes and renders the accepted outcome.
    const success = page.locator('[data-testid="chord-result-success"]');
    await expect(success).toBeVisible({ timeout: 90_000 });
    await expect(page.locator('[data-testid="result-status"]')).toHaveText('terminated');

    // BT-05: completed phase pinned by the real result, with the identity.
    await expect(page.locator('[data-testid="execution-progress"]')).toHaveAttribute(
      'data-phase',
      'completed'
    );

    // BT-06: post-hoc stage timeline renders from the actual trace.
    await expect(page.locator('[data-testid="stage-timeline-panel"]')).toBeVisible();
    const stages = page.locator('[data-testid="timeline-stage"]');
    expect(await stages.count()).toBeGreaterThan(0);

    // BT-09: execution identity and evidence links are available.
    await expect(page.locator('[data-testid="provenance-exec-id"]')).toBeVisible();
    await expect(page.locator('[data-testid="provenance-node"]')).toBeVisible();
    await expect(page.locator('[data-testid="provenance-artefact"]')).toBeVisible();
    await expect(page.locator('[data-testid="provenance-link"]')).toBeVisible();
  });

  test('G05/AC-WS9-2 declared cluster fixture executes end to end with attribution', async ({
    page
  }) => {
    test.setTimeout(120_000);
    await login(page);
    await page.goto('/demo');

    const select = page.locator('[data-testid="fixture-select"]');
    await select.selectOption('tests/fixtures/cluster/ws6a_cluster_execution.chord');
    await expect(page.locator('[data-testid="run-demo"]')).toBeEnabled();

    await page.click('[data-testid="run-demo"]');

    const success = page.locator('[data-testid="chord-result-success"]');
    await expect(success).toBeVisible({ timeout: 90_000 });
    await expect(page.locator('[data-testid="result-status"]')).toHaveText('terminated');
    await expect(page.locator('[data-testid="execution-progress"]')).toHaveAttribute(
      'data-phase',
      'completed'
    );
    // Cluster attribution: the accepted collective outcome and its member
    // attribution arrive through the same RuntimeResult contract.
    await expect(page.locator('[data-testid="stage-timeline-panel"]')).toBeVisible();
    expect(await page.locator('[data-testid="timeline-stage"]').count()).toBeGreaterThan(0);
    await expect(page.locator('[data-testid="provenance-exec-id"]')).toBeVisible();
    await expect(page.locator('[data-testid="chord-result-failure"]')).toHaveCount(0);
  });

  test('BT-07 governance refusal is visibly distinct from success', async ({ page }) => {
    test.setTimeout(120_000);
    await login(page);
    await page.goto('/demo');

    await page
      .locator('[data-testid="fixture-select"]')
      .selectOption('tests/fixtures/breakthrough/sky_blue.chord');
    await page.click('[data-testid="run-demo"]');

    const failure = page.locator('[data-testid="chord-result-failure"]');
    await expect(failure).toBeVisible({ timeout: 90_000 });
    await expect(failure).toHaveAttribute('data-refusal', 'true');
    await expect(page.locator('[data-testid="refusal-badge"]')).toBeVisible();
    await expect(page.locator('[data-testid="chord-result-success"]')).toHaveCount(0);
  });

  test('BT-08 canonical typed error fields render accurately', async ({ page }) => {
    test.setTimeout(120_000);
    await login(page);
    await page.goto('/demo');

    await page
      .locator('[data-testid="fixture-select"]')
      .selectOption('tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord');
    await page.click('[data-testid="run-demo"]');

    const failure = page.locator('[data-testid="chord-result-failure"]');
    await expect(failure).toBeVisible({ timeout: 90_000 });
    await expect(failure).toHaveAttribute('data-refusal', 'false');
    await expect(page.locator('[data-testid="canonical-error-code"]')).toHaveText(
      'chord.ir_error'
    );
    await expect(page.locator('[data-testid="canonical-error-type"]')).toHaveText(
      'ChordIRError'
    );
    await expect(page.locator('[data-testid="canonical-error-message"]')).not.toBeEmpty();
    await expect(page.locator('[data-testid="canonical-error-filename"]')).toHaveText(
      'tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord'
    );
  });

  test('BT-10 existing /personas functionality remains intact', async ({ page }) => {
    await login(page);
    await page.goto('/personas');
    await expect(page.locator('h1', { hasText: 'Ask the Personas' })).toBeVisible();
    // The catalog fetch path is exercised by the page itself; the demo
    // changes are additive and the personas surface renders its ask UI.
    await expect(page.locator('[data-testid="demo-page"]')).toHaveCount(0);
  });

  test('BT-11 invalid fixture selection is impossible — no free-form path input', async ({
    page
  }) => {
    await login(page);
    await page.goto('/demo');
    // A-1: the browser never supplies a filesystem path. There is no
    // free-form path input on the page — the only path entry is the
    // server-published select — and without a selection the run control
    // stays disabled.
    const pathInputs = await page
      .locator('[data-testid="demo-page"] input[type="text"]:not([data-testid="demo-query"])')
      .count();
    expect(pathInputs).toBe(0);
    await expect(page.locator('[data-testid="run-demo"]')).toBeDisabled();
  });

  test('BT-12 authentication and CSRF protections remain effective', async ({
    page,
    browser
  }) => {
    // Unauthenticated navigation is redirected to login.
    await page.goto('/demo');
    await expect(page).toHaveURL(/login/);

    // An unauthenticated request context (no session cookie, no CSRF
    // token) cannot execute: the governed admission is intact.
    const anonContext = await browser.newContext();
    const anon = await anonContext.request.post('http://localhost:5173/api/execute', {
      data: { chord_file: 'tests/fixtures/chorus/minimal.chord', query: '' }
    });
    expect([401, 403]).toContain(anon.status());
    await anonContext.close();
  });
});
