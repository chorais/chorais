<script lang="ts">
  import { onMount } from 'svelte';
  import { 
    themeConfig, 
    colorMode, 
    isDarkMode,
    setTheme, 
    setContrastLevel, 
    setFontSize, 
    setReduceMotion,
    setAccentColor 
  } from '$lib/darkmode/stores';
  import { ThemeManager } from '$lib/darkmode/theme';

  let currentConfig = $themeConfig;
  let currentMode = $colorMode;
  let isDark = $isDarkMode;

  onMount(() => {
    // Apply theme on mount
    ThemeManager.applyTheme(currentConfig);
  });

  const handleThemeChange = (e: Event) => {
    const target = e.target as HTMLSelectElement;
    setTheme(target.value as any);
  };

  const handleContrastChange = (e: Event) => {
    const target = e.target as HTMLSelectElement;
    setContrastLevel(target.value as any);
  };

  const handleFontSizeChange = (e: Event) => {
    const target = e.target as HTMLSelectElement;
    setFontSize(target.value as any);
  };

  const handleMotionChange = (e: Event) => {
    const target = e.target as HTMLInputElement;
    setReduceMotion(target.checked);
  };

  const handleAccentColorChange = (e: Event) => {
    const target = e.target as HTMLInputElement;
    setAccentColor(target.value);
  };
</script>

<div class="min-h-screen bg-white dark:bg-slate-900 text-slate-900 dark:text-slate-100 transition-colors">
  <div class="max-w-4xl mx-auto p-6">
    <div class="mb-8">
      <h1 class="text-4xl font-bold mb-2">🌓 Dark Mode Runtime</h1>
      <p class="text-lg text-slate-600 dark:text-slate-400">
        Customize theme, contrast, accessibility, and performance settings
      </p>
    </div>

    <!-- Statistics -->
    <div class="grid grid-cols-4 gap-4 mb-8">
      <div class="bg-blue-50 dark:bg-blue-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Current Mode</p>
        <p class="text-2xl font-bold text-blue-600 dark:text-blue-400">{currentMode}</p>
      </div>
      <div class="bg-purple-50 dark:bg-purple-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Contrast Level</p>
        <p class="text-2xl font-bold text-purple-600 dark:text-purple-400">{currentConfig.contrastLevel}</p>
      </div>
      <div class="bg-green-50 dark:bg-green-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Font Size</p>
        <p class="text-2xl font-bold text-green-600 dark:text-green-400">{currentConfig.fontSize}</p>
      </div>
      <div class="bg-amber-50 dark:bg-amber-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Reduce Motion</p>
        <p class="text-2xl font-bold text-amber-600 dark:text-amber-400">
          {currentConfig.reduceMotion ? 'ON' : 'OFF'}
        </p>
      </div>
    </div>

    <!-- Settings Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Theme Selection -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
        <h2 class="text-xl font-bold mb-4">🎨 Theme</h2>
        <div class="space-y-3">
          <label class="flex items-center space-x-3 cursor-pointer">
            <input 
              type="radio" 
              name="theme" 
              value="light"
              checked={currentConfig.name === 'light'}
              on:change={handleThemeChange}
              class="w-4 h-4"
            />
            <span>Light Mode</span>
          </label>
          <label class="flex items-center space-x-3 cursor-pointer">
            <input 
              type="radio" 
              name="theme" 
              value="dark"
              checked={currentConfig.name === 'dark'}
              on:change={handleThemeChange}
              class="w-4 h-4"
            />
            <span>Dark Mode</span>
          </label>
          <label class="flex items-center space-x-3 cursor-pointer">
            <input 
              type="radio" 
              name="theme" 
              value="auto"
              checked={currentConfig.name === 'auto'}
              on:change={handleThemeChange}
              class="w-4 h-4"
            />
            <span>Auto (System)</span>
          </label>
        </div>
      </div>

      <!-- Contrast Level -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
        <h2 class="text-xl font-bold mb-4">📊 Contrast Level</h2>
        <select 
          value={currentConfig.contrastLevel}
          on:change={handleContrastChange}
          class="w-full px-3 py-2 border border-slate-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-700"
        >
          <option value="normal">Normal</option>
          <option value="high">High Contrast</option>
          <option value="extra_high">Extra High (Accessibility)</option>
        </select>
        <p class="text-sm text-slate-600 dark:text-slate-400 mt-2">
          Improves visibility for low-vision users
        </p>
      </div>

      <!-- Font Size -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
        <h2 class="text-xl font-bold mb-4">🔤 Font Size</h2>
        <select 
          value={currentConfig.fontSize}
          on:change={handleFontSizeChange}
          class="w-full px-3 py-2 border border-slate-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-700"
        >
          <option value="small">Small</option>
          <option value="normal">Normal</option>
          <option value="large">Large</option>
        </select>
        <p class="text-sm text-slate-600 dark:text-slate-400 mt-2">
          Adjust UI font size for readability
        </p>
      </div>

      <!-- Reduce Motion -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
        <h2 class="text-xl font-bold mb-4">⏸️ Reduce Motion</h2>
        <label class="flex items-center space-x-3 cursor-pointer">
          <input 
            type="checkbox" 
            checked={currentConfig.reduceMotion}
            on:change={handleMotionChange}
            class="w-4 h-4"
          />
          <span>Disable animations</span>
        </label>
        <p class="text-sm text-slate-600 dark:text-slate-400 mt-2">
          Reduces motion for users sensitive to animations
        </p>
      </div>

      <!-- Accent Color -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
        <h2 class="text-xl font-bold mb-4">🎯 Accent Color</h2>
        <div class="flex items-center space-x-3">
          <input 
            type="color" 
            value={currentConfig.accentColor}
            on:change={handleAccentColorChange}
            class="w-12 h-12 rounded-lg border-2 border-slate-300 dark:border-slate-600 cursor-pointer"
          />
          <span class="font-mono text-sm">{currentConfig.accentColor}</span>
        </div>
        <p class="text-sm text-slate-600 dark:text-slate-400 mt-2">
          Choose primary UI accent color
        </p>
      </div>

      <!-- Chaos Color Preview -->
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md lg:col-span-2">
        <h2 class="text-xl font-bold mb-4">🔥 Chaos Severity Colors</h2>
        <div class="grid grid-cols-3 gap-4">
          <div class="p-3 rounded-lg bg-cyan-100 dark:bg-cyan-900 text-cyan-900 dark:text-cyan-100">
            <p class="font-bold">INFO</p>
            <p class="text-sm">Non-critical chaos</p>
          </div>
          <div class="p-3 rounded-lg bg-amber-100 dark:bg-amber-900 text-amber-900 dark:text-amber-100">
            <p class="font-bold">WARN</p>
            <p class="text-sm">Moderate impact</p>
          </div>
          <div class="p-3 rounded-lg bg-red-100 dark:bg-red-900 text-red-900 dark:text-red-100">
            <p class="font-bold">CRITICAL</p>
            <p class="text-sm">Severe impact</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Preview Section -->
    <div class="mt-8 bg-slate-50 dark:bg-slate-800 rounded-lg p-6 shadow-md">
      <h2 class="text-xl font-bold mb-4">📺 Live Preview</h2>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div class="p-4 bg-blue-50 dark:bg-blue-900 rounded-lg text-center">
          <div class="text-2xl font-bold text-blue-600 dark:text-blue-400">Primary</div>
        </div>
        <div class="p-4 bg-green-50 dark:bg-green-900 rounded-lg text-center">
          <div class="text-2xl font-bold text-green-600 dark:text-green-400">Success</div>
        </div>
        <div class="p-4 bg-amber-50 dark:bg-amber-900 rounded-lg text-center">
          <div class="text-2xl font-bold text-amber-600 dark:text-amber-400">Warning</div>
        </div>
        <div class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-center">
          <div class="text-2xl font-bold text-red-600 dark:text-red-400">Error</div>
        </div>
      </div>
    </div>

    <!-- Navigation -->
    <div class="mt-8 flex gap-4">
      <a href="/darkmode/settings" class="btn btn-primary">
        ⚙️ Advanced Settings
      </a>
      <a href="/darkmode/runtime" class="btn btn-secondary">
        🎮 Runtime Chaos View
      </a>
      <a href="/" class="btn btn-ghost">
        ← Back to Home
      </a>
    </div>
  </div>
</div>

<style>
  :global([data-reduce-motion="true"] *) {
    animation: none !important;
    transition: none !important;
  }

  :global([data-font-size="small"]) {
    font-size: 0.875rem;
  }

  :global([data-font-size="large"]) {
    font-size: 1.125rem;
  }
</style>
