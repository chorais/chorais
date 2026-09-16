<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getArtifacts } from '$lib/api/runtime';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  
  export let isLive = false;
  
  interface Artifact {
    id: string;
    name: string;
    created_at: string;
    size: number;
  }
  
  let artifacts: Artifact[] = [];
  let loading = true;
  let error: string | null = null;
  
  onMount(async () => {
    try {
      artifacts = await getArtifacts();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load artifacts';
    } finally {
      loading = false;
    }
    
    // Subscribe to live updates if enabled
    if (isLive) {
      const client = getLiveClient();
      const handleLiveUpdate = (event: LiveEvent) => {
        if (event.type === 'artifacts') {
          artifacts = event.data.artifacts || [];
          error = null;
        }
      };
      
      await client.subscribe('artifacts', handleLiveUpdate);
      
      return () => {
        client.unsubscribe('artifacts', handleLiveUpdate);
      };
    }
  });
  
  function formatSize(bytes: number): string {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;
    
    while (size >= 1024 && unitIndex < units.length - 1) {
      size /= 1024;
      unitIndex++;
    }
    
    return `${size.toFixed(1)} ${units[unitIndex]}`;
  }
  
  function formatDate(dateStr: string): string {
    return new Date(dateStr).toLocaleString();
  }
</script>

<div class="panel">
  <div class="panel-header">
    <h2>Artifacts</h2>
  </div>
  
  <div class="panel-body" class:loading class:error={!!error} class:empty={artifacts.length === 0 && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if artifacts.length > 0}
      <ul class="artifact-list">
        {#each artifacts as artifact}
          <li>
            <div class="artifact-info">
              <span class="artifact-name">{artifact.name}</span>
              <span class="artifact-size">{formatSize(artifact.size)}</span>
              <span class="artifact-date">{formatDate(artifact.created_at)}</span>
            </div>
          </li>
        {/each}
      </ul>
    {:else}
      <div class="empty">No artifacts available</div>
    {/if}
  </div>
</div>

<style lang="scss">
  
  .panel {
    background-color: $color-white;
    border: 1px solid $color-border;
    border-radius: $radius-md;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
    box-shadow: $shadow-sm;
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
      background-color: rgba(239, 68, 68, 0.05);
      border-left: 4px solid #ef4444;
      padding: $spacing-md;
      border-radius: $radius-md;
      color: #ef4444;
    }
    
    &.empty {
      text-align: center;
      padding: $spacing-2xl $spacing-lg;
      color: $color-text-muted;
    }
  }
  
  .spinner {
    width: 40px;
    height: 40px;
    border: 4px solid $color-border;
    border-top-color: $color-primary;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  .artifact-list {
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
  
  .artifact-info {
    display: flex;
    flex-direction: column;
    gap: $spacing-xs;
    width: 100%;
  }
  
  .artifact-name {
    font-weight: 500;
    color: $color-text;
  }
  
  .artifact-size {
    font-size: 0.875rem;
    color: $color-text-muted;
  }
  
  .artifact-date {
    font-size: 0.75rem;
    color: #a1a5ab;
  }
</style>
