<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getPlugins } from '$lib/api/plugins';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  import { getAllPanels, getPluginComponent, getPluginChannels, initializeRegistry } from '$lib/plugins/registry';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
  import type { SurfaceState } from '$lib/api/surface';
  import type { RegistryPlugin } from '$lib/api/plugins';
  import type { PluginPanel } from '$lib/plugins/types';
  import type { SvelteComponent } from 'svelte';
  
  export let isLive = false;
  
  // P6 D-2: catalogue entries are Registry State. Runtime state (enabled/
  // disabled, health, dashboard) does not exist on the origin and is never
  // asserted — the catalogue list shows provenance instead.
  let state: SurfaceState<RegistryPlugin[]> = { kind: 'unknown', reason: '' };
  let loading = true;
  let error: string | null = null;
  let pluginPanels: PluginPanel[] = [];
  let loadedPanelComponents: Map<string, SvelteComponent> = new Map();
  
  $: plugins = state.kind === 'data' ? state.data : [];
  $: unknownReason = state.kind === 'unknown' ? state.reason : '';
  
  onMount(async () => {
    try {
      // Initialize plugin registry (catalogue-only on this origin)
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
      
      state = await getPlugins();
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
          const incoming = (event.data?.plugins ?? []) as RegistryPlugin[];
          state = { kind: 'data', data: incoming };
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
  
  <div class="panel-body" class:loading class:error={!!error} class:empty={state.kind === 'data' && plugins.length === 0 && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if state.kind === 'unknown'}
      <SurfaceUnknown title="Plugin catalogue unknown" reason={unknownReason} />
    {:else if plugins.length > 0}
      <ul class="plugin-list">
        {#each plugins as plugin (plugin.key)}
          <li>
            <div class="plugin-info">
              <a class="plugin-name" href={`/plugins/${encodeURIComponent(plugin.name)}`}>{plugin.name}</a>
              <span class="plugin-version">v{plugin.version}</span>
              {#if plugin.governance_posture && plugin.governance_posture !== 'default'}
                <span class="plugin-posture">{plugin.governance_posture}</span>
              {/if}
            </div>
            <!-- Runtime state (enabled/health) is NOT served by the origin:
                 asserted nowhere, fabricated never. -->
            <span class="status-badge disabled">catalogue</span>
          </li>
        {/each}
      </ul>
    {:else}
      <div class="empty">No plugins registered</div>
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
    font-family: $font-family-mono;
    font-size: 0.875rem;
    font-weight: 500;
    color: $color-text;
    text-decoration: none;
    transition: color $duration-fast $ease-out-expo;

    &:hover {
      color: $color-interactive;
      text-shadow: 0 0 10px rgba($color-interactive, 0.4);
    }
  }

  .plugin-version {
    font-family: $font-family-mono;
    font-size: 0.75rem;
    color: $color-text-muted;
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

    &.enabled {
      background-color: rgba($color-success, 0.1);
      color: $color-success;
    }

    &.disabled {
      background-color: rgba($color-text-muted, 0.1);
      color: $color-text-muted;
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
    background: rgba($color-background, 0.5);
    border: 1px solid $color-border;
    border-radius: $radius-xl;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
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
    background: rgba($color-danger, 0.06);
    border: 1px solid rgba($color-danger, 0.4);
    border-radius: $radius-md;
    padding: $spacing-md;
    color: $color-danger;
    margin-bottom: $spacing-lg;
  }
</style>
