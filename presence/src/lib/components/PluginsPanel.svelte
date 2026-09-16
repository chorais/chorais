<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getPlugins } from '$lib/api/plugins';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  import { getAllPanels, getPluginComponent, getPluginChannels, initializeRegistry } from '$lib/plugins/registry';
  import type { PluginPanel } from '$lib/plugins/types';
  import type { SvelteComponent } from 'svelte';
  
  export let isLive = false;
  
  interface Plugin {
    id: string;
    name: string;
    version: string;
    enabled: boolean;
    dashboard_url?: string;
  }
  
  let plugins: Plugin[] = [];
  let loading = true;
  let error: string | null = null;
  let pluginPanels: PluginPanel[] = [];
  let loadedPanelComponents: Map<string, SvelteComponent> = new Map();
  
  onMount(async () => {
    try {
      // Initialize plugin registry
      await initializeRegistry();
      
      // Load plugin panels
      pluginPanels = getAllPanels();
      
      // Load panel components
      for (const panel of pluginPanels) {
        const pluginName = panel.id.split(':')[0] || '';
        const component = getPluginComponent(pluginName, panel.id);
        if (component) {
          loadedPanelComponents.set(panel.id, component);
        }
      }
      
      plugins = await getPlugins();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load plugins';
    } finally {
      loading = false;
    }
    
    // Subscribe to live updates if enabled
    if (isLive) {
      const client = getLiveClient();
      const handleLiveUpdate = (event: LiveEvent) => {
        if (event.type === 'plugins') {
          plugins = event.data.plugins || [];
          error = null;
        }
      };
      
      await client.subscribe('plugins', handleLiveUpdate);
      
      return () => {
        client.unsubscribe('plugins', handleLiveUpdate);
      };
    }
  });
</script>

<div class="panel">
  <div class="panel-header">
    <h2>Plugins</h2>
  </div>
  
  <div class="panel-body" class:loading class:error={!!error} class:empty={plugins.length === 0 && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if plugins.length > 0}
      <ul class="plugin-list">
        {#each plugins as plugin}
          <li>
            <div class="plugin-info">
              <span class="plugin-name">{plugin.name}</span>
              <span class="plugin-version">v{plugin.version}</span>
            </div>
            <span class="status-badge" class:enabled={plugin.enabled} class:disabled={!plugin.enabled}>
              {plugin.enabled ? 'Enabled' : 'Disabled'}
            </span>
          </li>
        {/each}
      </ul>
    {:else}
      <div class="empty">No plugins available</div>
    {/if}
  </div>
</div>

<!-- Plugin-defined panels -->
{#if pluginPanels.length > 0}
  <div class="plugin-panels-section">
    <h3>Plugin Panels</h3>
    {#each pluginPanels as panel (panel.id)}
      {#if loadedPanelComponents.has(panel.id)}
        <div class="plugin-panel-container">
          <div class="plugin-panel-header">
            <h4>{panel.title}</h4>
          </div>
          <svelte:component this={loadedPanelComponents.get(panel.id)} />
        </div>
      {:else}
        <div class="plugin-panel-error">
          Failed to load panel: {panel.title}
        </div>
      {/if}
    {/each}
  </div>
{/if}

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
  
  .plugin-list {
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
  
  .plugin-info {
    display: flex;
    flex-direction: column;
    gap: $spacing-xs;
    flex: 1;
  }
  
  .plugin-name {
    font-weight: 500;
    color: $color-text;
  }
  
  .plugin-version {
    font-size: 0.875rem;
    color: $color-text-muted;
  }
  
  .status-badge {
    display: inline-block;
    padding: $spacing-xs $spacing-sm;
    border-radius: $radius-sm;
    font-size: 0.875rem;
    font-weight: 500;
    margin-left: $spacing-md;
    
    &.enabled {
      background-color: rgba(16, 185, 129, 0.1);
      color: #10b981;
    }
    
    &.disabled {
      background-color: rgba(107, 114, 128, 0.1);
      color: #6b7280;
    }
  }
  
  .plugin-panels-section {
    margin-top: $spacing-xl;
    
    h3 {
      margin: 0 0 $spacing-lg 0;
      color: $color-text;
      font-size: 1.125rem;
    }
  }
  
  .plugin-panel-container {
    background-color: $color-white;
    border: 1px solid $color-border;
    border-radius: $radius-md;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
    box-shadow: $shadow-sm;
  }
  
  .plugin-panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: $spacing-md;
    padding-bottom: $spacing-md;
    border-bottom: 1px solid $color-border;
    
    h4 {
      margin: 0;
      color: $color-text;
    }
  }
  
  .plugin-panel-error {
    background-color: rgba(239, 68, 68, 0.1);
    border: 1px solid rgba(239, 68, 68, 0.3);
    border-radius: $radius-md;
    padding: $spacing-md;
    color: #ef4444;
    margin-bottom: $spacing-lg;
  }
</style>
