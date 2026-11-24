<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getRuntimeSummary } from '$lib/api/runtime';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  
  export let isLive = false;
  
  interface RuntimeSummary {
    status: string;
    uptime: number;
    version: string;
    mode: string;
  }
  
  let summary: RuntimeSummary | null = null;
  let loading = true;
  let error: string | null = null;
  
  onMount(async () => {
    try {
      summary = await getRuntimeSummary();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load runtime summary';
    } finally {
      loading = false;
    }
    
    // Subscribe to live updates if enabled
    if (isLive) {
      const client = getLiveClient();
      const handleLiveUpdate = (event: LiveEvent) => {
        if (event.type === 'runtime_summary') {
          summary = event.data;
          error = null;
        }
      };
      
      await client.subscribe('runtime_summary', handleLiveUpdate);
      
      return () => {
        client.unsubscribe('runtime_summary', handleLiveUpdate);
      };
    }
  });
  
  function formatUptime(seconds: number): string {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    return `${hours}h ${minutes}m`;
  }
</script>

<div class="panel">
  <div class="panel-header">
    <h2>Runtime Summary</h2>
  </div>
  
  <div class="panel-body" class:loading class:error={!!error} class:empty={!summary && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if summary}
      <div class="summary-grid">
        <div class="summary-item">
          <div class="label">Status</div>
          <div class="value">{summary.status}</div>
        </div>
        <div class="summary-item">
          <div class="label">Uptime</div>
          <div class="value">{formatUptime(summary.uptime)}</div>
        </div>
        <div class="summary-item">
          <div class="label">Version</div>
          <div class="value">{summary.version}</div>
        </div>
        <div class="summary-item">
          <div class="label">Mode</div>
          <div class="value">{summary.mode}</div>
        </div>
      </div>
    {:else}
      <div class="empty">No runtime data available</div>
    {/if}
  </div>
</div>

<style lang="scss">
  
  .panel {
    background: $color-surface;
    backdrop-filter: blur(20px);
    border: 1px solid $color-border;
    border-radius: $radius-xl;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
  }

  .panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: $spacing-md;
    padding-bottom: $spacing-md;
    border-bottom: 1px solid $color-border;

    h2 {
      margin: 0;
    }
  }

  .panel-body {
    &.loading {
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 200px;
    }

    &.error {
      border: 1px solid rgba($color-danger, 0.4);
      background: rgba($color-danger, 0.06);
      padding: $spacing-md;
      border-radius: $radius-md;
      color: $color-danger;
    }

    &.empty {
      text-align: center;
      padding: $spacing-2xl $spacing-lg;
      color: $color-text-muted;
    }
  }

  .spinner {
    width: 32px;
    height: 32px;
    border: 2px solid $color-border;
    border-top-color: $color-interactive;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }

  .summary-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: $spacing-lg;
  }

  .summary-item {
    background: rgba($color-background, 0.5);
    border: 1px solid $color-border;
    border-radius: $radius-md;
    padding: $spacing-md;
    text-align: center;

    .label {
      font-family: $font-family-mono;
      font-size: 0.6875rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: $color-text-muted;
      margin-bottom: $spacing-xs;
    }

    .value {
      font-size: 1.125rem;
      font-weight: 600;
      color: $color-text;
    }
  }

  .error-message {
    padding: $spacing-md;
  }
</style>
