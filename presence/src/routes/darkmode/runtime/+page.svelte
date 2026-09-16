<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import {
    isDarkMode,
    getChaosColorClass,
    getStatusColorClass,
    getSeverityColorClass,
  } from '$lib/darkmode/stores';

  interface ChaosEvent {
    event_id: string;
    event_type: string;
    scenario_type: string;
    severity: 'info' | 'warn' | 'critical';
    timestamp: string;
    description: string;
    affected_nodes?: string[];
    affected_edges?: number;
    affected_operations?: string[];
    latency_spike_ms?: number;
  }

  interface ChaosScenario {
    scenario_id: string;
    scenario_type: string;
    status: 'running' | 'healing' | 'healed' | 'resolving' | 'resolved';
    start_time: string;
    duration_seconds: number;
    nodes_affected: number;
    edges_affected: number;
    operations_denied: number;
    recovery_time_seconds?: number;
  }

  let chaosEvents: ChaosEvent[] = [];
  let activeScenarios: ChaosScenario[] = [];
  let isDark = $isDarkMode;
  let eventCount = 0;
  let scenarioCount = 0;
  let isConnected = false;
  let connectionStatus = 'Disconnected';

  let ws: WebSocket | null = null;

  onMount(() => {
    connectToWebSocket();
    
    return () => {
      if (ws) {
        ws.close();
      }
    };
  });

  function connectToWebSocket() {
    try {
      const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
      ws = new WebSocket(`${protocol}//${window.location.host}/api/chaos/events`);

      ws.onopen = () => {
        isConnected = true;
        connectionStatus = 'Connected';
      };

      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          
          if (data.type === 'chaos_event') {
            addChaosEvent(data.event);
          } else if (data.type === 'scenario_update') {
            updateScenario(data.scenario);
          }
        } catch (e) {
          console.error('Failed to parse WebSocket message:', e);
        }
      };

      ws.onerror = () => {
        isConnected = false;
        connectionStatus = 'Error';
      };

      ws.onclose = () => {
        isConnected = false;
        connectionStatus = 'Disconnected';
        // Attempt to reconnect after 3 seconds
        setTimeout(connectToWebSocket, 3000);
      };
    } catch (e) {
      console.error('WebSocket connection failed:', e);
      connectionStatus = 'Failed';
    }
  }

  function addChaosEvent(event: ChaosEvent) {
    chaosEvents = [event, ...chaosEvents].slice(0, 50); // Keep last 50 events
    eventCount++;
  }

  function updateScenario(scenario: ChaosScenario) {
    const index = activeScenarios.findIndex(s => s.scenario_id === scenario.scenario_id);
    if (index >= 0) {
      activeScenarios[index] = scenario;
    } else {
      activeScenarios = [...activeScenarios, scenario];
      scenarioCount++;
    }
  }

  function formatTime(isoString: string): string {
    try {
      const date = new Date(isoString);
      return date.toLocaleTimeString();
    } catch {
      return isoString;
    }
  }

  function formatDuration(seconds: number): string {
    if (seconds < 60) return `${seconds}s`;
    if (seconds < 3600) return `${Math.floor(seconds / 60)}m ${seconds % 60}s`;
    return `${Math.floor(seconds / 3600)}h`;
  }

  function getScenarioStatusColor(status: string): string {
    switch (status) {
      case 'running': return 'error';
      case 'healing': return 'warn';
      case 'healed': return 'success';
      case 'resolving': return 'warn';
      case 'resolved': return 'success';
      default: return 'info';
    }
  }
</script>

<div class="min-h-screen bg-white dark:bg-slate-900 text-slate-900 dark:text-slate-100 transition-colors">
  <div class="max-w-7xl mx-auto p-6">
    <div class="mb-8">
      <h1 class="text-4xl font-bold mb-2">⚡ Runtime Chaos View</h1>
      <p class="text-lg text-slate-600 dark:text-slate-400">
        Real-time chaos events and active scenarios with dark mode support
      </p>
    </div>

    <!-- Connection Status & Statistics -->
    <div class="grid grid-cols-1 md:grid-cols-5 gap-4 mb-8">
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Connection Status</p>
        <p class="text-lg font-bold">
          <span class={`inline-block w-2 h-2 rounded-full mr-2 ${isConnected ? 'bg-green-500' : 'bg-red-500'}`}></span>
          {connectionStatus}
        </p>
      </div>
      <div class="bg-blue-50 dark:bg-blue-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Active Scenarios</p>
        <p class="text-2xl font-bold text-blue-600 dark:text-blue-400">{activeScenarios.length}</p>
      </div>
      <div class="bg-amber-50 dark:bg-amber-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Chaos Events</p>
        <p class="text-2xl font-bold text-amber-600 dark:text-amber-400">{eventCount}</p>
      </div>
      <div class="bg-purple-50 dark:bg-purple-900 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Scenarios Created</p>
        <p class="text-2xl font-bold text-purple-600 dark:text-purple-400">{scenarioCount}</p>
      </div>
      <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-4">
        <p class="text-sm text-slate-600 dark:text-slate-300">Dark Mode</p>
        <p class="text-lg font-bold">{isDark ? '🌙' : '☀️'}</p>
      </div>
    </div>

    <!-- Active Scenarios Section -->
    <div class="mb-8">
      <h2 class="text-2xl font-bold mb-4">🎯 Active Scenarios</h2>
      {#if activeScenarios.length === 0}
        <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 text-center text-slate-500 dark:text-slate-400">
          No active scenarios
        </div>
      {:else}
        <div class="grid gap-4">
          {#each activeScenarios as scenario (scenario.scenario_id)}
            <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-4 border-l-4 {
              scenario.status === 'running' ? 'border-red-500' :
              scenario.status === 'healing' || scenario.status === 'resolving' ? 'border-amber-500' :
              'border-green-500'
            }">
              <div class="flex justify-between items-start mb-2">
                <div>
                  <p class="font-bold text-lg">{scenario.scenario_type}</p>
                  <p class="text-sm text-slate-600 dark:text-slate-400">{scenario.scenario_id}</p>
                </div>
                <span class={`px-3 py-1 rounded-full text-sm font-bold ${
                  scenario.status === 'running' ? 'bg-red-100 dark:bg-red-900 text-red-900 dark:text-red-100' :
                  scenario.status === 'healing' || scenario.status === 'resolving' ? 'bg-amber-100 dark:bg-amber-900 text-amber-900 dark:text-amber-100' :
                  'bg-green-100 dark:bg-green-900 text-green-900 dark:text-green-100'
                }`}>
                  {scenario.status}
                </span>
              </div>

              <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm mb-2">
                <div>
                  <p class="text-slate-600 dark:text-slate-400">Start</p>
                  <p class="font-mono">{formatTime(scenario.start_time)}</p>
                </div>
                <div>
                  <p class="text-slate-600 dark:text-slate-400">Duration</p>
                  <p class="font-mono">{formatDuration(scenario.duration_seconds)}</p>
                </div>
                <div>
                  <p class="text-slate-600 dark:text-slate-400">Nodes Affected</p>
                  <p class="font-bold text-red-600 dark:text-red-400">{scenario.nodes_affected}</p>
                </div>
                <div>
                  <p class="text-slate-600 dark:text-slate-400">Edges Affected</p>
                  <p class="font-bold text-amber-600 dark:text-amber-400">{scenario.edges_affected}</p>
                </div>
              </div>

              <div class="text-xs text-slate-600 dark:text-slate-400">
                Operations Denied: {scenario.operations_denied}
                {#if scenario.recovery_time_seconds !== undefined}
                  | Recovery Time: {formatDuration(scenario.recovery_time_seconds)}
                {/if}
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- Chaos Events Section -->
    <div>
      <h2 class="text-2xl font-bold mb-4">📋 Recent Chaos Events</h2>
      {#if chaosEvents.length === 0}
        <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-6 text-center text-slate-500 dark:text-slate-400">
          No events yet. Connect to WebSocket to see live chaos events.
        </div>
      {:else}
        <div class="space-y-2">
          {#each chaosEvents as event (event.event_id)}
            <div class="bg-slate-50 dark:bg-slate-800 rounded-lg p-3 flex items-start space-x-3 hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors">
              <div class={`flex-shrink-0 w-2 h-2 rounded-full mt-1.5 ${
                event.severity === 'info' ? 'bg-blue-500' :
                event.severity === 'warn' ? 'bg-amber-500' :
                'bg-red-500'
              }`}></div>
              
              <div class="flex-1 min-w-0">
                <div class="flex justify-between items-start mb-1">
                  <div>
                    <p class="font-bold text-sm">{event.event_type}</p>
                    <p class="text-xs text-slate-600 dark:text-slate-400">{event.scenario_type}</p>
                  </div>
                  <p class="text-xs text-slate-500 dark:text-slate-400 whitespace-nowrap ml-2">
                    {formatTime(event.timestamp)}
                  </p>
                </div>

                <p class="text-sm text-slate-700 dark:text-slate-300 mb-2">{event.description}</p>

                <div class="text-xs text-slate-600 dark:text-slate-400 space-y-1">
                  {#if event.affected_nodes && event.affected_nodes.length > 0}
                    <p>📍 Nodes: {event.affected_nodes.join(', ')}</p>
                  {/if}
                  {#if event.affected_edges !== undefined}
                    <p>🔗 Edges: {event.affected_edges}</p>
                  {/if}
                  {#if event.latency_spike_ms !== undefined}
                    <p>⏱️ Latency Spike: {event.latency_spike_ms}ms</p>
                  {/if}
                  {#if event.affected_operations && event.affected_operations.length > 0}
                    <p>🚫 Operations: {event.affected_operations.join(', ')}</p>
                  {/if}
                </div>
              </div>

              <div class="flex-shrink-0">
                <span class={`px-2 py-1 rounded text-xs font-bold ${
                  event.severity === 'info' ? 'bg-blue-100 dark:bg-blue-900 text-blue-900 dark:text-blue-100' :
                  event.severity === 'warn' ? 'bg-amber-100 dark:bg-amber-900 text-amber-900 dark:text-amber-100' :
                  'bg-red-100 dark:bg-red-900 text-red-900 dark:text-red-100'
                }`}>
                  {event.severity.toUpperCase()}
                </span>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- Navigation -->
    <div class="mt-8 flex gap-4">
      <a href="/darkmode" class="btn btn-primary">🌓 Theme Settings</a>
      <a href="/" class="btn btn-ghost">← Back to Home</a>
    </div>
  </div>
</div>

<style>
  :global(.btn) {
  }

  :global(.btn-primary) {
  }

  :global(.btn-secondary) {
  }

  :global(.btn-ghost) {
  }
</style>
