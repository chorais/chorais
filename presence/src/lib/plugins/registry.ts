// Plugin registry store (CEIT-2.8.4.6)
// Reactive store for managing loaded plugins

import { writable, derived, type Readable, type Writable } from 'svelte/store';
import { getPluginLoader } from './loader';
import type { PluginMetadata, PluginPage, PluginPanel, PluginWidget } from './types';

export interface PluginRegistryState {
  plugins: PluginMetadata[];
  isLoading: boolean;
  error: string | null;
  errors: Array<{ pluginName: string; error: string }>;
}

// Internal state store
const registryState: Writable<PluginRegistryState> = writable({
  plugins: [],
  isLoading: false,
  error: null,
  errors: [],
});

// Derived stores
export const plugins: Readable<PluginMetadata[]> = derived(
  registryState,
  ($state) => $state.plugins
);

export const isLoading: Readable<boolean> = derived(
  registryState,
  ($state) => $state.isLoading
);

export const registryError: Readable<string | null> = derived(
  registryState,
  ($state) => $state.error
);

export const loadErrors: Readable<Array<{ pluginName: string; error: string }>> =
  derived(registryState, ($state) => $state.errors);

/**
 * Initialize the plugin registry (load all plugins)
 */
export async function initializeRegistry(): Promise<void> {
  registryState.update((state) => ({
    ...state,
    isLoading: true,
    error: null,
  }));

  try {
    const loader = getPluginLoader();
    const loadedPlugins = await loader.loadPlugins();
    const errors = loader.getErrors();

    registryState.update((state) => ({
      ...state,
      plugins: loadedPlugins,
      isLoading: false,
      errors,
      error: errors.length > 0 ? `Failed to load ${errors.length} plugin(s)` : null,
    }));
  } catch (err) {
    const error = err instanceof Error ? err.message : String(err);
    registryState.update((state) => ({
      ...state,
      isLoading: false,
      error,
    }));
  }
}

/**
 * Get plugin by name
 */
export function getPlugin(pluginName: string): PluginMetadata | undefined {
  const loader = getPluginLoader();
  return loader.getPluginMetadata(pluginName);
}

/**
 * Get all pages from all plugins
 */
export function getAllPages(): PluginPage[] {
  const loader = getPluginLoader();
  const pages: PluginPage[] = [];

  for (const plugin of loader.getAllPlugins()) {
    pages.push(...(plugin.ui.pages || []));
  }

  return pages;
}

/**
 * Get all panels from all plugins
 */
export function getAllPanels(): PluginPanel[] {
  const loader = getPluginLoader();
  const panels: PluginPanel[] = [];

  for (const plugin of loader.getAllPlugins()) {
    panels.push(...(plugin.ui.panels || []));
  }

  return panels;
}

/**
 * Get all widgets from all plugins
 */
export function getAllWidgets(): PluginWidget[] {
  const loader = getPluginLoader();
  const widgets: PluginWidget[] = [];

  for (const plugin of loader.getAllPlugins()) {
    widgets.push(...(plugin.ui.widgets || []));
  }

  return widgets;
}

/**
 * Get pages for a specific plugin
 */
export function getPluginPages(pluginName: string): PluginPage[] {
  const plugin = getPlugin(pluginName);
  return plugin?.ui.pages || [];
}

/**
 * Get panels for a specific plugin
 */
export function getPluginPanels(pluginName: string): PluginPanel[] {
  const plugin = getPlugin(pluginName);
  return plugin?.ui.panels || [];
}

/**
 * Get widgets for a specific plugin
 */
export function getPluginWidgets(pluginName: string): PluginWidget[] {
  const plugin = getPlugin(pluginName);
  return plugin?.ui.widgets || [];
}

/**
 * Get a component for a plugin
 */
export function getPluginComponent(pluginName: string, componentId: string): any {
  const loader = getPluginLoader();
  return loader.getComponent(pluginName, componentId);
}

/**
 * Get live channels for a plugin
 */
export function getPluginChannels(pluginName: string): string[] {
  const plugin = getPlugin(pluginName);
  return plugin?.live.channels || [];
}

/**
 * Reload all plugins (hot reload support)
 */
export async function reloadRegistry(): Promise<void> {
  const loader = getPluginLoader();
  
  registryState.update((state) => ({
    ...state,
    isLoading: true,
  }));

  try {
    const loadedPlugins = await loader.reload();
    const errors = loader.getErrors();

    registryState.update((state) => ({
      ...state,
      plugins: loadedPlugins,
      isLoading: false,
      errors,
      error: errors.length > 0 ? `Failed to load ${errors.length} plugin(s)` : null,
    }));
  } catch (err) {
    const error = err instanceof Error ? err.message : String(err);
    registryState.update((state) => ({
      ...state,
      isLoading: false,
      error,
    }));
  }
}
