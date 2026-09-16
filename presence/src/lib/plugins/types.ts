// Plugin type definitions (CEIT-2.8.4.6)

export type PluginRole = 'viewer' | 'operator' | 'admin';

export interface PluginPage {
  id: string;
  title: string;
  component: string; // e.g., "pages/MyPage.svelte"
  route: string;     // e.g., "/plugins/my_plugin"
}

export interface PluginPanel {
  id: string;
  title: string;
  component: string; // e.g., "panels/MyPanel.svelte"
}

export interface PluginWidget {
  id: string;
  title: string;
  component: string; // e.g., "widgets/MyWidget.svelte"
}

export interface PluginUISchema {
  pages: PluginPage[];
  panels: PluginPanel[];
  widgets: PluginWidget[];
}

export interface PluginLiveConfig {
  channels: string[]; // e.g., ["plugin:my_plugin:events"]
}

export interface PluginMetadata {
  name: string;
  version: string;
  description: string;
  roles: PluginRole[];
  ui: PluginUISchema;
  live: PluginLiveConfig;
}
