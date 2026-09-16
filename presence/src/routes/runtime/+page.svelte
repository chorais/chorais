<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getLiveClient, type LiveEvent, type ConnectionState } from '$lib/api/live';
  import RuntimeSummaryPanel from '$lib/components/RuntimeSummaryPanel.svelte';
  import ArtifactsPanel from '$lib/components/ArtifactsPanel.svelte';
  
  let liveStatus: ConnectionState = 'disconnected';
  let isStale = false;
  let staleTimeout: number | null = null;
  
  onMount(async () => {
    const client = getLiveClient();
    
    // Subscribe to status
    const statusSub = client.getStatus().subscribe(status => {
      liveStatus = status.state;
      isStale = false;
      
      if (staleTimeout) clearTimeout(staleTimeout);
      // Mark as stale if no update for 10 seconds
      staleTimeout = window.setTimeout(() => {
        isStale = true;
      }, 10000);
    });
    
    // Connect to live feed
    await client.connect();
    
    return () => {
      statusSub();
      if (staleTimeout) clearTimeout(staleTimeout);
    };
  });
  
  onDestroy(() => {
    if (staleTimeout) clearTimeout(staleTimeout);
  });
</script>

<div class="runtime-page">
  <div class="page-header">
    <h1>Dashboard</h1>
    <div class="connection-status">
      {#if liveStatus === 'connected'}
        <span class="status-indicator connected">● Live</span>
      {:else if liveStatus === 'polling'}
        <span class="status-indicator polling">● Polling</span>
      {:else if liveStatus === 'connecting'}
        <span class="status-indicator connecting">● Connecting...</span>
      {:else}
        <span class="status-indicator disconnected">● Disconnected</span>
      {/if}
      {#if isStale}
        <span class="stale-indicator">⚠ Data may be stale</span>
      {/if}
    </div>
  </div>
  
  <RuntimeSummaryPanel isLive={true} />
  <ArtifactsPanel isLive={true} />
</div>

<style lang="scss">
  
  .runtime-page {
    h1 {
      margin: 0 0 $spacing-md 0;
    }
  }
  
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: $spacing-xl;
    flex-wrap: wrap;
    gap: $spacing-md;
  }
  
  .connection-status {
    display: flex;
    align-items: center;
    gap: $spacing-md;
    font-size: 0.875rem;
  }
  
  .status-indicator {
    display: inline-flex;
    align-items: center;
    gap: $spacing-xs;
    padding: $spacing-xs $spacing-md;
    border-radius: $radius-md;
    font-weight: 500;
    
    &.connected {
      color: $color-success;
      background-color: rgba($color-success, 0.1);
    }
    
    &.polling {
      color: $color-warning;
      background-color: rgba($color-warning, 0.1);
    }
    
    &.connecting {
      color: $color-info;
      background-color: rgba($color-info, 0.1);
    }
    
    &.disconnected {
      color: $color-error;
      background-color: rgba($color-error, 0.1);
    }
  }
  
  .stale-indicator {
    display: inline-block;
    padding: $spacing-xs $spacing-md;
    background-color: rgba($color-warning, 0.1);
    color: $color-warning;
    border-radius: $radius-md;
    font-size: 0.875rem;
    font-weight: 500;
  }
</style>
