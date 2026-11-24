<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getBackgroundJobs } from '$lib/api/background';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
  import type { SurfaceState } from '$lib/api/surface';
  
  export let isLive = false;
  
  interface BackgroundJob {
    id: string;
    name: string;
    status: 'running' | 'completed' | 'failed';
    started_at: string;
    completed_at?: string;
    error?: string;
  }
  
  // P6 D-1: the origin serves no background-job state. A 404 resolves to
  // 'unknown' — rendered as UNKNOWN, never as a placeholder job list.
  let state: SurfaceState<BackgroundJob[]> = { kind: 'unknown', reason: '' };
  let loading = true;
  let error: string | null = null;
  
  $: jobs = state.kind === 'data' ? state.data : [];
  $: unknownReason = state.kind === 'unknown' ? state.reason : '';
  
  onMount(async () => {
    state = await getBackgroundJobs();
    loading = false;
    if (state.kind === 'error') {
      error = state.reason;
    }
    
    // Subscribe to live updates if enabled
    if (isLive) {
      const client = getLiveClient();
      const handleLiveUpdate = (event: LiveEvent) => {
        if (event.type === 'background_jobs') {
          jobs = event.data.jobs || [];
          error = null;
        }
      };
      
      await client.subscribe('background_jobs', handleLiveUpdate);
      
      return () => {
        client.unsubscribe('background_jobs', handleLiveUpdate);
      };
    }
  });
  
  function formatDate(dateStr: string): string {
    return new Date(dateStr).toLocaleString();
  }
</script>

<div class="panel">
  <div class="panel-header">
    <h2>Background Jobs</h2>
  </div>
  
  <div class="panel-body" class:loading class:error={!!error} class:empty={state.kind === 'data' && jobs.length === 0 && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if state.kind === 'unknown'}
      <SurfaceUnknown title="Background job state unknown" reason={unknownReason} />
    {:else if jobs.length > 0}
      <ul class="job-list">
        {#each jobs as job}
          <li>
            <div class="job-info">
              <span class="job-name">{job.name}</span>
              <span class="job-date">{formatDate(job.started_at)}</span>
              {#if job.error}
                <span class="job-error">{job.error}</span>
              {/if}
            </div>
            <span class="status-badge" class:running={job.status === 'running'} class:completed={job.status === 'completed'} class:failed={job.status === 'failed'}>
              {job.status}
            </span>
          </li>
        {/each}
      </ul>
    {:else}
      <div class="empty">No background jobs</div>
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
      background: rgba($color-danger, 0.06);
      border: 1px solid rgba($color-danger, 0.4);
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
  
  .job-list {
    list-style: none;
    margin: 0;
    padding: 0;
  }
  
  li {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: $spacing-md;
    border-bottom: 1px solid $color-border;
    
    &:last-child {
      border-bottom: none;
    }
  }
  
  .job-info {
    display: flex;
    flex-direction: column;
    gap: $spacing-xs;
    flex: 1;
  }
  
  .job-name {
    font-family: $font-family-mono;
    font-size: 0.875rem;
    font-weight: 500;
    color: $color-text;
  }

  .job-date {
    font-family: $font-family-mono;
    font-size: 0.6875rem;
    color: $color-text-muted;
  }

  .job-error {
    font-size: 0.8125rem;
    color: $color-danger;
  }

  .status-badge {
    display: inline-block;
    padding: 0.125rem $spacing-sm;
    border-radius: 999px;
    font-family: $font-family-mono;
    font-size: 0.6875rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 500;
    margin-left: $spacing-md;

    &.running {
      background-color: rgba($color-interactive, 0.08);
      color: $color-interactive;
    }

    &.completed {
      background-color: rgba($color-success, 0.1);
      color: $color-success;
    }

    &.failed {
      background-color: rgba($color-danger, 0.1);
      color: $color-danger;
    }
  }
</style>
