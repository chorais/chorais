/**
 * Dark Mode Theme Manager — CEIT-2.8.9
 * Provides deterministic theme switching, color schemes, and accessibility support.
 */

export type Theme = 'light' | 'dark' | 'auto';
export type ColorMode = 'light' | 'dark';

export interface ThemeConfig {
  name: Theme;
  colorMode: ColorMode;
  accentColor: string;
  contrastLevel: 'normal' | 'high' | 'extra_high';
  reduceMotion: boolean;
  fontSize: 'small' | 'normal' | 'large';
}

export interface ColorPalette {
  background: string;
  foreground: string;
  primary: string;
  secondary: string;
  accent: string;
  success: string;
  warning: string;
  error: string;
  info: string;
  border: string;
  shadow: string;
  
  // Chaos-specific colors
  chaosInfo: string;
  chaosWarn: string;
  chaosCritical: string;
  
  // Severity indicators
  severityLow: string;
  severityMedium: string;
  severityHigh: string;
  severityCritical: string;
}

// Light mode palette — Lattice identity is single-mode dark; both modes
// resolve to the same Lattice palette so Tailwind-classed pages stay coherent.
export const LIGHT_PALETTE: ColorPalette = {
  background: '#061326',
  foreground: '#DCE8F0',
  primary: '#3B82F6',
  secondary: '#8B7DFF',
  accent: '#55D8FF',
  success: '#3DD598',
  warning: '#F5A623',
  error: '#FF5B6E',
  info: '#55D8FF',
  border: 'rgba(85, 216, 255, 0.15)',
  shadow: 'rgba(0, 0, 0, 0.4)',

  chaosInfo: '#55D8FF',
  chaosWarn: '#F5A623',
  chaosCritical: '#FF5B6E',

  severityLow: '#3DD598',
  severityMedium: '#F5A623',
  severityHigh: '#FF5B6E',
  severityCritical: '#FF5B6E',
};

// Dark mode palette
export const DARK_PALETTE: ColorPalette = {
  background: '#061326',
  foreground: '#DCE8F0',
  primary: '#3B82F6',
  secondary: '#8B7DFF',
  accent: '#55D8FF',
  success: '#3DD598',
  warning: '#F5A623',
  error: '#FF5B6E',
  info: '#55D8FF',
  border: 'rgba(85, 216, 255, 0.15)',
  shadow: 'rgba(0, 0, 0, 0.4)',

  chaosInfo: '#55D8FF',
  chaosWarn: '#F5A623',
  chaosCritical: '#FF5B6E',

  severityLow: '#3DD598',
  severityMedium: '#F5A623',
  severityHigh: '#FF5B6E',
  severityCritical: '#FF5B6E',
};

// High contrast dark mode
export const HIGH_CONTRAST_DARK_PALETTE: ColorPalette = {
  background: '#000000',
  foreground: '#ffffff',
  primary: '#4da6ff',
  secondary: '#b399ff',
  accent: '#ff4da6',
  success: '#00ff00',
  warning: '#ffff00',
  error: '#ff0000',
  info: '#00ffff',
  border: '#ffffff',
  shadow: 'rgba(255, 255, 255, 0.2)',
  
  chaosInfo: '#4da6ff',
  chaosWarn: '#ffff00',
  chaosCritical: '#ff0000',
  
  severityLow: '#00ff00',
  severityMedium: '#ffff00',
  severityHigh: '#ff0000',
  severityCritical: '#ff00ff',
};

export class ThemeManager {
  private static readonly STORAGE_KEY = 'chorais_theme_config';
  
  static getSystemColorMode(): ColorMode {
    if (typeof window === 'undefined') {
      return 'light';
    }
    
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  
  static getEffectiveColorMode(config: ThemeConfig): ColorMode {
    if (config.name === 'auto') {
      return this.getSystemColorMode();
    }
    return config.name as ColorMode;
  }
  
  static getPalette(colorMode: ColorMode, contrast: 'normal' | 'high' | 'extra_high'): ColorPalette {
    if (contrast === 'extra_high' && colorMode === 'dark') {
      return HIGH_CONTRAST_DARK_PALETTE;
    }
    
    return colorMode === 'dark' ? DARK_PALETTE : LIGHT_PALETTE;
  }
  
  static saveConfig(config: ThemeConfig): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem(this.STORAGE_KEY, JSON.stringify(config));
    }
  }
  
  static loadConfig(): ThemeConfig {
    if (typeof window === 'undefined') {
      return this.getDefaultConfig();
    }
    
    const stored = localStorage.getItem(this.STORAGE_KEY);
    if (stored) {
      return JSON.parse(stored);
    }
    
    return this.getDefaultConfig();
  }
  
  static getDefaultConfig(): ThemeConfig {
    return {
      name: 'auto',
      colorMode: this.getSystemColorMode(),
      accentColor: '#55D8FF',
      contrastLevel: 'normal',
      reduceMotion: false,
      fontSize: 'normal',
    };
  }
  
  static applyTheme(config: ThemeConfig): void {
    if (typeof document === 'undefined') return;
    
    const colorMode = this.getEffectiveColorMode(config);
    const palette = this.getPalette(colorMode, config.contrastLevel);
    const root = document.documentElement;
    
    // Set CSS custom properties
    root.style.setProperty('--color-bg', palette.background);
    root.style.setProperty('--color-fg', palette.foreground);
    root.style.setProperty('--color-primary', palette.primary);
    root.style.setProperty('--color-secondary', palette.secondary);
    root.style.setProperty('--color-accent', palette.accent);
    root.style.setProperty('--color-success', palette.success);
    root.style.setProperty('--color-warning', palette.warning);
    root.style.setProperty('--color-error', palette.error);
    root.style.setProperty('--color-info', palette.info);
    root.style.setProperty('--color-border', palette.border);
    root.style.setProperty('--color-shadow', palette.shadow);
    root.style.setProperty('--color-chaos-info', palette.chaosInfo);
    root.style.setProperty('--color-chaos-warn', palette.chaosWarn);
    root.style.setProperty('--color-chaos-critical', palette.chaosCritical);
    
    // Set theme class
    root.setAttribute('data-theme', colorMode);
    root.setAttribute('data-contrast', config.contrastLevel);
    root.setAttribute('data-font-size', config.fontSize);
    
    if (config.reduceMotion) {
      root.setAttribute('data-reduce-motion', 'true');
      root.style.setProperty('--motion-duration', '0ms');
    } else {
      root.removeAttribute('data-reduce-motion');
      root.style.setProperty('--motion-duration', '300ms');
    }
    
    // Update HTML class for Tailwind dark mode
    if (colorMode === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }
  
  static toJSON(config: ThemeConfig): string {
    return JSON.stringify(config, null, 2);
  }
}
