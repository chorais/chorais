// Plugin loader for dynamic plugin UI integration with hot-reload and error boundaries (CEIT-2.8.4.7)
// Features:
// - Dynamic component import with error boundaries
// - Plugin metadata caching with TTL
// - Plugin hot-reload detection (dev mode)
// - Fallback UI for missing components
// - Deterministic load order

import type { PluginMetadata, PluginPage, PluginPanel, PluginWidget } from './types';

interface LoaderError {
  pluginName: string;
  error: string;
  timestamp: number;
}

interface CacheEntry {
  metadata: PluginMetadata;
  loadedAt: number;
  ttl: number;
}

interface ComponentCacheEntry {
  component: any;
  loadedAt: number;
  error?: string;
}

class PluginLoader {
  private loadedPlugins: Map<string, PluginMetadata> = new Map();
  private pluginMetadataCache: Map<string, CacheEntry> = new Map();
  private loadedComponents: Map<string, ComponentCacheEntry> = new Map();
  private loadOrder: string[] = []; // Deterministic load order
  private errors: LoaderError[] = [];
  private isLoading = false;
  private hotReloadWatchers: Map<string, () => void> = new Map();

  private readonly METADATA_CACHE_TTL_MS = 3600000; // 1 hour
  private readonly HOT_RELOAD_POLL_MS = 1000;
  private readonly isDev = import.meta.env.DEV;

  /**
   * Load plugin metadata from backend
   */
  async loadPlugins(forceRefresh = false): Promise<PluginMetadata[]> {
    if (this.isLoading && !forceRefresh) {
      console.warn('[PluginLoader] Plugin loading already in progress');
      return Array.from(this.loadedPlugins.values());
    }

    this.isLoading = true;
    this.errors = [];

    try {
      const response = await fetch('/api/runtime/plugins', {
        credentials: 'include',
      });

      if (!response.ok) {
        throw new Error(`Failed to fetch plugins: ${response.statusText} (${response.status})`);
      }

      const data = await response.json();

      if (!data.plugins || !Array.isArray(data.plugins)) {
        throw new Error('Invalid plugin response format');
      }

      // Clear and load in deterministic order
      if (forceRefresh) {
        this.loadedPlugins.clear();
        this.loadedComponents.clear();
        this.loadOrder = [];
      }

      // Sort plugins by name for deterministic order
      const sortedPlugins = data.plugins.sort((a: any, b: any) => 
        a.name.localeCompare(b.name)
      );

      // Load each plugin
      for (const pluginData of sortedPlugins) {
        try {
          // Registry-derived catalogue entries carry no `ui` capability
          // (P6 D-2, DEMO-AL:1-P6-OPEN-01). Register them truthfully as
          // catalogue-only metadata: no component loading, no hot-reload,
          // no validation against the richer UI-plugin schema. Per-plugin
          // detail surfaces render UNKNOWN, never simulated.
          if (!pluginData.ui) {
            this.registerCatalogueOnly(pluginData);
            continue;
          }

          const metadata = this.validatePluginMetadata(pluginData);
          this.loadedPlugins.set(metadata.name, metadata);
          this.pluginMetadataCache.set(metadata.name, {
            metadata,
            loadedAt: Date.now(),
            ttl: this.METADATA_CACHE_TTL_MS,
          });
          this.loadOrder.push(metadata.name);
          
          // Load components with error boundaries
          await this.loadPluginComponentsWithErrorBoundary(metadata);
          
          // Setup hot-reload in dev mode
          if (this.isDev) {
            this.setupHotReloadForPlugin(metadata.name);
          }
        } catch (err) {
          const error = err instanceof Error ? err.message : String(err);
          this.errors.push({
            pluginName: pluginData.name || 'unknown',
            error,
            timestamp: Date.now(),
          });
          console.error(`[PluginLoader] Failed to load plugin ${pluginData.name}:`, error);
        }
      }

      return Array.from(this.loadedPlugins.values());
    } finally {
      this.isLoading = false;
    }
  }

  /**
   * Register a registry-derived catalogue entry as catalogue-only plugin
   * metadata. The operator origin serves no plugin-UI service, so the
   * registered capability surface is genuinely empty — not a placeholder.
   */
  private registerCatalogueOnly(pluginData: any): PluginMetadata {
    const key = String(pluginData.key ?? pluginData.name ?? '');
    const name = key.includes('@') ? key.slice(0, key.lastIndexOf('@')) : key;
    const version =
      String(pluginData.version ?? '') ||
      (key.includes('@') ? key.slice(key.lastIndexOf('@') + 1) : '');

    const metadata: PluginMetadata = {
      name: name || key,
      version,
      description: '',
      roles: [],
      ui: { pages: [], panels: [], widgets: [] },
      live: { channels: [] },
    };

    this.loadedPlugins.set(metadata.name, metadata);
    this.pluginMetadataCache.set(metadata.name, {
      metadata,
      loadedAt: Date.now(),
      ttl: this.METADATA_CACHE_TTL_MS,
    });
    this.loadOrder.push(metadata.name);
    return metadata;
  }

  /**
   * Load plugin components with error boundaries (no throw)
   */
  private async loadPluginComponentsWithErrorBoundary(metadata: PluginMetadata): Promise<void> {
    const { name, ui } = metadata;

    // Load pages
    for (const page of ui.pages || []) {
      try {
        await this.loadComponent(name, page.id, page.component);
      } catch (err) {
        console.warn(`[PluginLoader] Failed to load page component for ${name}/${page.id}:`, err);
        // Don't throw - provide fallback UI later
      }
    }

    // Load panels
    for (const panel of ui.panels || []) {
      try {
        await this.loadComponent(name, panel.id, panel.component);
      } catch (err) {
        console.warn(`[PluginLoader] Failed to load panel component for ${name}/${panel.id}:`, err);
      }
    }

    // Load widgets
    for (const widget of ui.widgets || []) {
      try {
        await this.loadComponent(name, widget.id, widget.component);
      } catch (err) {
        console.warn(`[PluginLoader] Failed to load widget component for ${name}/${widget.id}:`, err);
      }
    }
  }

  /**
   * Dynamically import a Svelte component with error handling
   */
  private async loadComponent(
    pluginName: string,
    componentId: string,
    componentPath: string
  ): Promise<void> {
    const key = `${pluginName}:${componentId}`;

    // Check cache first
    if (this.loadedComponents.has(key)) {
      const cached = this.loadedComponents.get(key)!;
      if (!cached.error) {
        console.debug(`[PluginLoader] Component cache hit: ${key}`);
        return;
      }
      // In dev mode, retry failed components
      if (!this.isDev) {
        throw new Error(cached.error);
      }
    }

    try {
      console.debug(`[PluginLoader] Loading component: ${key}`);
      
      // Dynamic import with full path
      const module = await import(
        `../../plugins/${pluginName}/${componentPath}`
      );

      if (!module.default) {
        throw new Error(`Component ${componentPath} has no default export`);
      }

      this.loadedComponents.set(key, {
        component: module.default,
        loadedAt: Date.now(),
      });
    } catch (err) {
      const error = err instanceof Error ? err.message : String(err);
      
      // Cache error for fallback rendering
      this.loadedComponents.set(key, {
        component: null,
        loadedAt: Date.now(),
        error: `Failed to load component ${componentPath}: ${error}`,
      });
      
      throw err;
    }
  }

  /**
   * Get component or fallback UI
   */
  getComponent(pluginName: string, componentId: string): any {
    const key = `${pluginName}:${componentId}`;
    const cached = this.loadedComponents.get(key);
    
    if (!cached) {
      return this.getFallbackComponent(pluginName, componentId, 'Component not found in cache');
    }
    
    if (cached.error) {
      return this.getFallbackComponent(pluginName, componentId, cached.error);
    }
    
    return cached.component;
  }

  /**
   * Get fallback component for missing/failed loads
   */
  private getFallbackComponent(pluginName: string, componentId: string, errorMsg: string): any {
    // Return a simple fallback component that shows error UI
    return {
      __fallback: true,
      plugin: pluginName,
      component: componentId,
      error: errorMsg,
    };
  }

  /**
   * Validate plugin metadata schema
   */
  private validatePluginMetadata(data: any): PluginMetadata {
    // Required fields
    const required = ['name', 'version', 'description', 'roles', 'ui'];
    for (const field of required) {
      if (!(field in data)) {
        throw new Error(`Missing required field: ${field}`);
      }
    }

    // Validate roles
    const validRoles = new Set(['viewer', 'operator', 'admin']);
    if (!Array.isArray(data.roles)) {
      throw new Error("'roles' must be an array");
    }
    for (const role of data.roles) {
      if (!validRoles.has(role)) {
        throw new Error(`Invalid role: ${role}`);
      }
    }

    // Validate UI schema
    if (typeof data.ui !== 'object') {
      throw new Error("'ui' must be an object");
    }

    // Live is optional but validate if present
    if (data.live && typeof data.live !== 'object') {
      throw new Error("'live' must be an object");
    }
    if (data.live && !Array.isArray(data.live.channels)) {
      throw new Error("'live.channels' must be an array");
    }

    return data as PluginMetadata;
  }

  /**
   * Setup hot-reload watcher for plugin (dev mode only)
   */
  private setupHotReloadForPlugin(pluginName: string): void {
    if (!this.isDev) return;

    // Clear any existing watcher
    const existingWatcher = this.hotReloadWatchers.get(pluginName);
    if (existingWatcher) {
      existingWatcher();
    }

    // Poll for metadata changes
    const interval = setInterval(async () => {
      try {
        const response = await fetch(`/api/runtime/plugins/${pluginName}`, {
          credentials: 'include',
        });

        if (response.ok) {
          const remote = await response.json();
          const local = this.loadedPlugins.get(pluginName);
          
          // Detect version or checksum changes (simple change detection)
          if (local && local.version !== remote.version) {
            console.info(`[PluginLoader] Plugin ${pluginName} updated, reloading...`);
            
            // Clear cache for this plugin
            this.clearPluginCache(pluginName);
            
            // Reload just this plugin
            await this.loadPlugins(true);
          }
        }
      } catch (err) {
        // Silently ignore polling errors
      }
    }, this.HOT_RELOAD_POLL_MS);

    // Store cleanup function
    this.hotReloadWatchers.set(pluginName, () => clearInterval(interval));
  }

  /**
   * Clear cache for specific plugin
   */
  private clearPluginCache(pluginName: string): void {
    this.loadedPlugins.delete(pluginName);
    this.pluginMetadataCache.delete(pluginName);
    
    // Clear components for this plugin
    const keysToDelete = Array.from(this.loadedComponents.keys())
      .filter(key => key.startsWith(`${pluginName}:`));
    
    for (const key of keysToDelete) {
      this.loadedComponents.delete(key);
    }

    // Stop hot-reload watcher
    const watcher = this.hotReloadWatchers.get(pluginName);
    if (watcher) {
      watcher();
      this.hotReloadWatchers.delete(pluginName);
    }
  }

  /**
   * Get loaded plugin metadata
   */
  getPluginMetadata(pluginName: string): PluginMetadata | undefined {
    return this.loadedPlugins.get(pluginName);
  }

  /**
   * Get all loaded plugins in deterministic order
   */
  getAllPlugins(): PluginMetadata[] {
    // Return in load order (deterministic)
    return this.loadOrder
      .map(name => this.loadedPlugins.get(name))
      .filter((p): p is PluginMetadata => !!p);
  }

  /**
   * Get load order (deterministic)
   */
  getLoadOrder(): string[] {
    return [...this.loadOrder];
  }

  /**
   * Get all errors from loading
   */
  getErrors(): LoaderError[] {
    return [...this.errors];
  }

  /**
   * Reload plugins (hot reload support)
   */
  async reload(): Promise<PluginMetadata[]> {
    console.info('[PluginLoader] Reloading all plugins...');
    
    // Stop all hot-reload watchers
    for (const [, watcher] of this.hotReloadWatchers) {
      watcher();
    }
    this.hotReloadWatchers.clear();

    // Clear all caches
    this.loadedPlugins.clear();
    this.pluginMetadataCache.clear();
    this.loadedComponents.clear();
    this.loadOrder = [];
    this.errors = [];

    return this.loadPlugins(true);
  }

  /**
   * Get cache statistics (for debugging)
   */
  getCacheStats() {
    return {
      plugins: this.loadedPlugins.size,
      components: this.loadedComponents.size,
      errors: this.errors.length,
      hotReloadWatchers: this.hotReloadWatchers.size,
      isDev: this.isDev,
    };
  }
}

// Global singleton
let loader: PluginLoader | null = null;

export function getPluginLoader(): PluginLoader {
  if (!loader) {
    loader = new PluginLoader();
  }
  return loader;
}

export function resetPluginLoader(): void {
  loader = null;
}
