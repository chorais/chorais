<script lang="ts">
  import { page } from '$app/stores';
  import { getPlugin, getPluginComponent } from '$lib/plugins/registry';
  import { getLiveClient, type LiveEvent, type ConnectionState } from '$lib/api/live';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
  import type { SvelteComponent } from 'svelte';
  
  let pluginName: string = '';
  let pluginComponent: SvelteComponent | null = null;
  let liveStatus: ConnectionState = 'disconnected';
  let isStale = false;
  let staleTimeout: number | null = null;
  let error: string | null = null;
  // Truthful-unknown detail surface (P6-AC-1/P6-AC-3): catalogue-only plugin
  // or plugin absent from the registry catalogue. Not an error — the detail
  // capability is simply not served by the operator origin.
  let unknownReason: string | null = null;
  
  $: if ($page.params.plugin) {
    pluginName = $page.params.plugin;
    loadPlugin();
  }
  
  async function loadPlugin() {
    try {
      error = null;
      unknownReason = null;
      pluginComponent = null;
      
      // Get plugin metadata
      const plugin = getPlugin(pluginName);
      if (!plugin) {
        unknownReason = `${pluginName} is not present in the operator origin's plugin catalogue`;
        return;
      }
      
      // Find matching page for this plugin
      const pages = plugin.ui.pages || [];
      if (pages.length === 0) {
        // Registry-derived catalogue entry: registered, but exposes no UI
        // capability. The detail surface does not exist — none is invented.
        unknownReason = `${pluginName} is catalogue-only (registry-derived, no UI capability served by the operator origin)`;
        return;
      }
      
      // Get first page component (or could route to specific page)
      const pageComponent = getPluginComponent(pluginName, pages[0].id);
      if (!pageComponent) {
        error = `Failed to load plugin component`;
        return;
      }
      
      pluginComponent = pageComponent;
      
      // Subscribe to plugin live channels
      const client = getLiveClient();
      const channels = plugin.live.channels || [];
      
      for (const channel of channels) {
        const handleLiveUpdate = (event: LiveEvent) => {
          // Component will handle updates via event
          console.log(`Plugin ${pluginName} received event:`, event);
        };
        
        await client.subscribe(channel, handleLiveUpdate);
      }
      
      // Subscribe to live status
      const statusSub = client.getStatus().subscribe(status => {
        liveStatus = status.state;
        isStale = false;
        
        if (staleTimeout) clearTimeout(staleTimeout);
        staleTimeout = window.setTimeout(() => {
          isStale = true;
        }, 10000);
      });
      
      // Connect if not already connected
      await client.connect();
      
      return () => {
        statusSub();
        if (staleTimeout) clearTimeout(staleTimeout);
        
        // Unsubscribe from channels
        for (const channel of channels) {
          client.unsubscribe(channel);
        }
      };
    } catch (err) {
      error = err instanceof Error ? err.message : 'Unknown error';
      console.error('Failed to load plugin:', error);
    }
  }
</script>

<div class="plugin-page">
  <div class="plugin-header">
    <h1>Plugin: {pluginName}</h1>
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
  
  {#if unknownReason}
    <SurfaceUnknown
      title="Plugin detail surface"
      reason={unknownReason}
      detail="This plugin is known to the registry but its detail capability is not served by the operator origin. No detail surface exists here — none is invented."
    />
  {:else if error}
    <div class="error-panel">
      <div class="error-icon">⚠️</div>
      <div class="error-message">{error}</div>
    </div>
  {:else if pluginComponent}
    <svelte:component this={pluginComponent} />
  {:else}
    <div class="loading-panel">
      <div class="spinner"></div>
      <p>Loading plugin...</p>
    </div>
  {/if}
</div>

<style lang="scss">
  
  .plugin-page {
    padding: $spacing-lg;
  }
  
  .plugin-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: $spacing-xl;
    flex-wrap: wrap;
    gap: $spacing-md;
    padding-bottom: $spacing-md;
    border-bottom: 1px solid $color-border;
    
    h1 {
      margin: 0;
    }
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
  
  .error-panel {
    display: flex;
    align-items: center;
    gap: $spacing-md;
    padding: $spacing-lg;
    background-color: rgba($color-error, 0.1);
    border: 1px solid rgba($color-error, 0.3);
    border-radius: $radius-md;
    color: $color-error;
  }
  
  .error-icon {
    font-size: 1.5rem;
    flex-shrink: 0;
  }
  
  .error-message {
    margin: 0;
  }
  
  .loading-panel {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: $spacing-md;
    padding: $spacing-xl;
    text-align: center;
  }
  
  .spinner {
    width: 2rem;
    height: 2rem;
    border: 2px solid $color-border;
    border-top-color: $color-primary;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
</style>
