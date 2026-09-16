/**
 * Dark Mode Stores — CEIT-2.8.9
 * Svelte stores for reactive theme state management.
 */

import { writable, derived, type Readable } from 'svelte/store';
import { ThemeManager, type ThemeConfig, type ColorMode, type ColorPalette } from './theme';

// Writable config store
export const themeConfig = writable<ThemeConfig>(ThemeManager.loadConfig());

// Derived color mode store (computed from config)
export const colorMode: Readable<ColorMode> = derived(
  themeConfig,
  ($config) => ThemeManager.getEffectiveColorMode($config)
);

// Derived palette store
export const colorPalette: Readable<ColorPalette> = derived(
  themeConfig,
  ($config) => {
    const mode = ThemeManager.getEffectiveColorMode($config);
    return ThemeManager.getPalette(mode, $config.contrastLevel);
  }
);

// Helper stores for common theme values
export const isDarkMode: Readable<boolean> = derived(
  colorMode,
  ($mode) => $mode === 'dark'
);

export const contrastLevel = writable<'normal' | 'high' | 'extra_high'>('normal');
export const fontSize = writable<'small' | 'normal' | 'large'>('normal');
export const reduceMotion = writable<boolean>(false);

// Subscribe to changes and apply theme
themeConfig.subscribe((config) => {
  ThemeManager.applyTheme(config);
  ThemeManager.saveConfig(config);
});

// CSS class helpers for conditional styling
export function getChaosColorClass(severity: 'info' | 'warn' | 'critical', isDark: boolean): string {
  const severityMap = {
    info: isDark ? 'text-blue-400 bg-blue-900' : 'text-blue-600 bg-blue-100',
    warn: isDark ? 'text-yellow-400 bg-yellow-900' : 'text-yellow-600 bg-yellow-100',
    critical: isDark ? 'text-red-400 bg-red-900' : 'text-red-600 bg-red-100',
  };
  return severityMap[severity];
}

export function getStatusColorClass(status: string, isDark: boolean): string {
  const statusMap: Record<string, string> = {
    // Chaos statuses
    created: isDark ? 'badge-ghost' : 'badge-outline',
    running: isDark ? 'badge-primary' : 'badge-primary',
    completed: isDark ? 'badge-success' : 'badge-success',
    failed: isDark ? 'badge-error' : 'badge-error',
    cancelled: isDark ? 'badge-warning' : 'badge-warning',
    
    // Health statuses
    healthy: isDark ? 'badge-success' : 'badge-success',
    degraded: isDark ? 'badge-warning' : 'badge-warning',
    unhealthy: isDark ? 'badge-error' : 'badge-error',
    
    // Partition statuses
    active: isDark ? 'badge-error' : 'badge-error',
    healing: isDark ? 'badge-warning' : 'badge-warning',
    healed: isDark ? 'badge-success' : 'badge-success',
    
    // Denial statuses
    creating: isDark ? 'badge-ghost' : 'badge-outline',
    resolving: isDark ? 'badge-warning' : 'badge-warning',
    resolved: isDark ? 'badge-success' : 'badge-success',
  };
  
  return statusMap[status] || (isDark ? 'badge-ghost' : 'badge-outline');
}

export function getSeverityColorClass(severity: 'info' | 'warn' | 'critical', isDark: boolean): string {
  const severityMap = {
    info: isDark ? 'text-cyan-400 bg-cyan-900' : 'text-cyan-600 bg-cyan-100',
    warn: isDark ? 'text-amber-400 bg-amber-900' : 'text-amber-600 bg-amber-100',
    critical: isDark ? 'text-red-400 bg-red-900' : 'text-red-600 bg-red-100',
  };
  return severityMap[severity];
}

// Functions to update theme
export function setTheme(theme: 'light' | 'dark' | 'auto'): void {
  themeConfig.update((config) => ({
    ...config,
    name: theme,
    colorMode: theme === 'auto' ? ThemeManager.getSystemColorMode() : (theme as any),
  }));
}

export function setContrastLevel(level: 'normal' | 'high' | 'extra_high'): void {
  contrastLevel.set(level);
  themeConfig.update((config) => ({
    ...config,
    contrastLevel: level,
  }));
}

export function setFontSize(size: 'small' | 'normal' | 'large'): void {
  fontSize.set(size);
  themeConfig.update((config) => ({
    ...config,
    fontSize: size,
  }));
}

export function setReduceMotion(reduce: boolean): void {
  reduceMotion.set(reduce);
  themeConfig.update((config) => ({
    ...config,
    reduceMotion: reduce,
  }));
}

export function setAccentColor(color: string): void {
  themeConfig.update((config) => ({
    ...config,
    accentColor: color,
  }));
}

// Export current values for non-reactive contexts
export function getThemeConfig(): ThemeConfig {
  let config: ThemeConfig;
  themeConfig.subscribe((c) => {
    config = c;
  })();
  return config!;
}

export function getColorPalette(): ColorPalette {
  let palette: ColorPalette;
  colorPalette.subscribe((p) => {
    palette = p;
  })();
  return palette!;
}

export function getIsDarkMode(): boolean {
  let isDark: boolean;
  isDarkMode.subscribe((d) => {
    isDark = d;
  })();
  return isDark!;
}
