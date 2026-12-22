<script lang="ts">
  // WS-9 (AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
  // IMPLEMENTATION-COMMISSION-01): the additive MVP demonstration route
  // (ratified Option B). Path: Presence /demo -> Sutarti API -> Chorais
  // Core -> Sutarti -> Presence. Reuses the existing apiFetch (auth +
  // CSRF), the existing /api/execute admission, the existing live
  // 'executions' channel and the existing DPI provenance endpoint.
  //
  // No second execution engine, no invented evidence, no simulated
  // capabilities (I01-I04). Failures are rendered as failures (AP-1).
  import { onMount } from 'svelte';
  import FixturePicker from '$lib/components/demo/FixturePicker.svelte';
  import ExecutionProgress from '$lib/components/demo/ExecutionProgress.svelte';
  import ChordResultPanel from '$lib/components/demo/ChordResultPanel.svelte';
  import ProvenancePanel from '$lib/components/demo/ProvenancePanel.svelte';
  import {
    listDemoChordFixtures,
    executeChordFixture,
    type DemoFixture,
    type ChordExecutionResult
  } from '$lib/api/demo';

  let fixtures: DemoFixture[] = [];
  let fixturesError: string | null = null;
  let selectedPath: string | null = null;
  let query = '';
  let running = false;
  let execId: string | null = null;
  let result: ChordExecutionResult | null = null;
  let submitError: string | null = null;

  $: selectedFixture = fixtures.find((f) => f.path === selectedPath) ?? null;

  onMount(async () => {
    try {
      fixtures = await listDemoChordFixtures();
    } catch (err) {
      fixturesError = err instanceof Error ? err.message : 'Failed to load demo fixtures';
    }
  });

  async function runDemo(): Promise<void> {
    if (!selectedFixture || running) return;
    running = true;
    execId = null;
    result = null;
    submitError = null;

    try {
      const executionResult = await executeChordFixture(selectedFixture.path, query.trim());
      execId = executionResult.exec_id;
      result = executionResult;
    } catch (err) {
      submitError = err instanceof Error ? err.message : 'Execution failed';
    } finally {
      running = false;
    }
  }
</script>

<div class="demo-page" data-testid="demo-page">
  <div class="page-header">
    <h1>MVP Demonstration</h1>
    <p>
      End-to-end Chorais MVP execution: a server-published chord fixture is
      submitted through the Sutarti API to the real Chorais runtime, and the
      accepted outcome — or its canonical failure — is presented truthfully.
    </p>
  </div>

  <div class="panel">
    <div class="panel-header">
      <h2>Execution input</h2>
    </div>
    <div class="panel-body">
      {#if fixturesError}
        <p class="load-error" data-testid="fixtures-error">{fixturesError}</p>
      {/if}
      <FixturePicker bind:fixtures bind:selectedPath disabled={running} />
      <label class="query-label" for="demo-query">Query (optional)</label>
      <input
        id="demo-query"
        type="text"
        data-testid="demo-query"
        bind:value={query}
        placeholder="Optional query passed to the chord execution"
        disabled={running}
      />
      <button
        class="run-button"
        data-testid="run-demo"
        on:click={runDemo}
        disabled={running || !selectedFixture}
      >
        {running ? 'Executing…' : 'Execute demonstration'}
      </button>
    </div>
  </div>

  <ExecutionProgress {running} {execId} finalStatus={result?.status ?? null} />

  {#if submitError}
    <div class="panel outcome-panel failure" data-testid="submit-error">
      <div class="panel-header"><h3>Execution request failed</h3></div>
      <div class="panel-body">
        <p class="error-string">{submitError}</p>
      </div>
    </div>
  {/if}

  {#if result}
    <ChordResultPanel {result} />
    <ProvenancePanel {result} />
  {/if}
</div>

<style>
  .demo-page {
    padding: 1.5rem 2rem;
    max-width: 960px;
  }

  .page-header {
    margin-bottom: 1.5rem;
  }

  .page-header p {
    color: var(--chorais-muted, #8fa7c4);
    max-width: 60ch;
  }

  .load-error {
    color: var(--danger, #ff5b6e);
  }

  .query-label {
    display: block;
    margin: 1rem 0 0.35rem;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-cyan, #55d8ff);
  }

  input {
    width: 100%;
    box-sizing: border-box;
    background: rgba(6, 19, 38, 0.6);
    border: 1px solid rgba(85, 216, 255, 0.25);
    border-radius: 6px;
    color: inherit;
    padding: 0.6rem 0.8rem;
    font: inherit;
  }

  input:focus {
    outline: none;
    border-color: rgba(85, 216, 255, 0.6);
  }

  .run-button {
    margin-top: 1rem;
    background: rgba(85, 216, 255, 0.12);
    border: 1px solid rgba(85, 216, 255, 0.45);
    border-radius: 6px;
    color: inherit;
    padding: 0.6rem 1.2rem;
    font: inherit;
    cursor: pointer;
    transition: background 0.2s ease;
  }

  .run-button:hover:not(:disabled) {
    background: rgba(85, 216, 255, 0.22);
  }

  .run-button:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }

  .outcome-panel.failure {
    border-color: rgba(255, 91, 110, 0.45);
  }

  .error-string {
    color: var(--danger, #ff5b6e);
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.9rem;
    word-break: break-word;
    margin: 0;
  }
</style>
