<script lang="ts">
  import { onMount } from 'svelte';
  import { ChaosAdapter, ChaosSeverity, ChaosStatus, type ChaosScenario, type ChaosOverview } from '$lib/chaos/adapter';
  import { SurfaceHttpError } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

  let overview: ChaosOverview | null = null;
  let loading = true;
  let error: string | null = null;
  // Truthful-unknown (DEMO-AL:1-P6-OPEN-01; P6-AC-1, P6-AC-3): chaos is a
  // DEMO-AL:4 surface — Truthful Unknown only. A 404 from the operator
  // origin renders UNKNOWN, never synthetic scenarios or stats.
  let unknownReason: string | null = null;
  let selectedSeverity: ChaosSeverity | null = null;

  onMount(async () => {
    try {
      overview = await ChaosAdapter.getOverview();
    } catch (err) {
      if (err instanceof SurfaceHttpError && err.status === 404) {
        unknownReason = '/api/mesh/chaos endpoints are not served by the operator origin';
      } else {
        error = err instanceof Error ? err.message : 'Failed to load chaos overview';
      }
    } finally {
      loading = false;
    }
  });

  function getSeverityBadgeClass(severity: ChaosSeverity): string {
    switch (severity) {
      case ChaosSeverity.INFO:
        return 'badge-info';
      case ChaosSeverity.WARN:
        return 'badge-warning';
      case ChaosSeverity.CRITICAL:
        return 'badge-error';
      default:
        return 'badge-ghost';
    }
  }

  function getStatusBadgeClass(status: ChaosStatus): string {
    switch (status) {
      case ChaosStatus.CREATED:
        return 'badge-ghost';
      case ChaosStatus.RUNNING:
        return 'badge-warning animate-pulse';
      case ChaosStatus.COMPLETED:
        return 'badge-success';
      case ChaosStatus.FAILED:
        return 'badge-error';
      case ChaosStatus.CANCELLED:
        return 'badge-ghost';
      default:
        return 'badge-ghost';
    }
  }

  async function refreshOverview() {
    loading = true;
    error = null;
    unknownReason = null;
    try {
      overview = await ChaosAdapter.getOverview();
    } catch (err) {
      if (err instanceof SurfaceHttpError && err.status === 404) {
        unknownReason = '/api/mesh/chaos endpoints are not served by the operator origin';
      } else {
        error = err instanceof Error ? err.message : 'Failed to load chaos overview';
      }
    } finally {
      loading = false;
    }
  }

  function filterScenarios(scenarios: ChaosScenario[]): ChaosScenario[] {
    if (!selectedSeverity) return scenarios;
    return scenarios.filter(s => s.severity === selectedSeverity);
  }
</script>

<div class="p-6 bg-white rounded-lg shadow-md">
  <div class="mb-6 flex justify-between items-start">
    <div>
      <h1 class="text-3xl font-bold text-gray-900">Mesh Chaos Overview</h1>
      <p class="text-sm text-gray-500 mt-1">
        {#if overview}
          Updated: {new Date(overview.timestamp_utc).toLocaleString()}
        {/if}
      </p>
    </div>
    <button
      class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      on:click={refreshOverview}
      disabled={loading}
    >
      {loading ? '🔄 Refreshing...' : '🔄 Refresh'}
    </button>
  </div>

  {#if loading}
    <div class="text-center py-12">
      <div class="inline-block animate-spin">⏳</div>
      <p class="mt-2 text-gray-600">Loading chaos overview...</p>
    </div>
  {:else if unknownReason}
    <SurfaceUnknown
      title="Chaos overview"
      reason={unknownReason}
      detail="Chaos capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No scenarios, results or statistics are invented here."
    />
  {:else if error}
    <div class="bg-red-50 border border-red-200 rounded-lg p-4">
      <p class="text-red-800">Error: {error}</p>
      <button
        class="mt-2 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
        on:click={refreshOverview}
      >
        Retry
      </button>
    </div>
  {:else if overview}
    <!-- Statistics -->
    <div class="grid grid-cols-4 gap-4 mb-8">
      <div class="bg-blue-50 border border-blue-200 rounded-lg p-4">
        <p class="text-sm text-blue-600 font-medium">Total Scenarios</p>
        <p class="text-3xl font-bold text-blue-900 mt-1">{overview.stats.total_scenarios}</p>
      </div>
      <div class="bg-purple-50 border border-purple-200 rounded-lg p-4">
        <p class="text-sm text-purple-600 font-medium">Chaos Events</p>
        <p class="text-3xl font-bold text-purple-900 mt-1">{overview.stats.total_events}</p>
      </div>
      <div class="bg-orange-50 border border-orange-200 rounded-lg p-4">
        <p class="text-sm text-orange-600 font-medium">Nodes Affected</p>
        <p class="text-3xl font-bold text-orange-900 mt-1">{overview.stats.total_nodes_affected}</p>
      </div>
      <div class="bg-red-50 border border-red-200 rounded-lg p-4">
        <p class="text-sm text-red-600 font-medium">Edges Affected</p>
        <p class="text-3xl font-bold text-red-900 mt-1">{overview.stats.total_edges_affected}</p>
      </div>
    </div>

    <!-- Active Scenarios -->
    <div class="mb-8">
      <h2 class="text-xl font-bold text-gray-900 mb-4">Active Scenarios ({overview.active_scenarios.length})</h2>
      {#if overview.active_scenarios.length === 0}
        <div class="bg-gray-50 border border-gray-200 rounded-lg p-4 text-center text-gray-600">
          No active chaos scenarios
        </div>
      {:else}
        <div class="space-y-2">
          {#each overview.active_scenarios as scenario}
            <div class="border border-gray-200 rounded-lg p-4 bg-yellow-50">
              <div class="flex justify-between items-start">
                <div>
                  <h3 class="font-bold text-gray-900">{scenario.name}</h3>
                  <p class="text-sm text-gray-600 mt-1">{scenario.description}</p>
                  <div class="flex gap-2 mt-2">
                    <span class="badge {getSeverityBadgeClass(scenario.severity)}">{scenario.severity}</span>
                    <span class="badge {getStatusBadgeClass(scenario.status)}">{scenario.status}</span>
                    {#each scenario.affected_subsystems as subsystem}
                      <span class="badge badge-outline text-xs">{subsystem}</span>
                    {/each}
                  </div>
                </div>
                <div class="text-right">
                  <p class="text-sm text-gray-600">Events: {scenario.event_count}</p>
                  <p class="text-sm text-gray-600">Nodes: {scenario.affected_nodes.length}</p>
                </div>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- Completed Scenarios -->
    <div class="mb-8">
      <h2 class="text-xl font-bold text-gray-900 mb-4">Completed Scenarios ({overview.completed_scenarios.length})</h2>
      {#if overview.completed_scenarios.length === 0}
        <div class="bg-gray-50 border border-gray-200 rounded-lg p-4 text-center text-gray-600">
          No completed chaos scenarios
        </div>
      {:else}
        <div class="space-y-2 max-h-96 overflow-y-auto">
          {#each overview.completed_scenarios as scenario}
            <div class="border border-gray-200 rounded-lg p-3 bg-green-50">
              <div class="flex justify-between items-start">
                <div>
                  <h3 class="font-bold text-gray-900 text-sm">{scenario.name}</h3>
                  <div class="flex gap-2 mt-1">
                    <span class="badge {getSeverityBadgeClass(scenario.severity)} badge-sm">{scenario.severity}</span>
                    <span class="badge badge-success badge-sm">{scenario.status}</span>
                  </div>
                </div>
                <p class="text-xs text-gray-600">
                  {new Date(scenario.completed_at_utc || '').toLocaleString()}
                </p>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- Latest Events Timeline -->
    <div>
      <h2 class="text-xl font-bold text-gray-900 mb-4">Latest Chaos Events ({overview.latest_events.length})</h2>
      {#if overview.latest_events.length === 0}
        <div class="bg-gray-50 border border-gray-200 rounded-lg p-4 text-center text-gray-600">
          No chaos events
        </div>
      {:else}
        <div class="space-y-2 max-h-96 overflow-y-auto">
          {#each overview.latest_events as event}
            <div class="border-l-4 border-{getSeverityBadgeClass(event.severity).split('-')[1]} bg-gray-50 rounded-lg p-3">
              <div class="flex justify-between items-start">
                <div>
                  <p class="font-bold text-gray-900 text-sm">{event.event_type}</p>
                  <p class="text-xs text-gray-600 mt-1">{event.description}</p>
                  <div class="flex gap-2 mt-2">
                    <span class="badge {getSeverityBadgeClass(event.severity)} badge-sm">{event.severity}</span>
                    {#each event.affected_subsystems as subsystem}
                      <span class="badge badge-outline badge-sm">{subsystem}</span>
                    {/each}
                  </div>
                </div>
                <p class="text-xs text-gray-600 whitespace-nowrap">
                  {new Date(event.timestamp_utc).toLocaleTimeString()}
                </p>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- Navigation Links -->
    <div class="mt-8 border-t border-gray-200 pt-6">
      <h2 class="text-lg font-bold text-gray-900 mb-4">Chaos Types</h2>
      <div class="grid grid-cols-2 gap-4">
        <a href="/chaos/node" class="block p-4 border border-blue-200 rounded-lg hover:bg-blue-50 transition">
          <p class="font-bold text-blue-900">🔴 Node Chaos</p>
          <p class="text-sm text-blue-700">Node failures, restarts, partitions</p>
        </a>
        <a href="/chaos/routing" class="block p-4 border border-purple-200 rounded-lg hover:bg-purple-50 transition">
          <p class="font-bold text-purple-900">🔗 Routing Chaos</p>
          <p class="text-sm text-purple-700">Edge removal, corruption, delays</p>
        </a>
        <a href="/chaos/provenance" class="block p-4 border border-orange-200 rounded-lg hover:bg-orange-50 transition">
          <p class="font-bold text-orange-900">📜 Provenance Chaos</p>
          <p class="text-sm text-orange-700">Chain corruption, event storms</p>
        </a>
        <a href="/chaos/certification" class="block p-4 border border-red-200 rounded-lg hover:bg-red-50 transition">
          <p class="font-bold text-red-900">🔐 Certification Chaos</p>
          <p class="text-sm text-red-700">Revocation storms, expiry cascades</p>
        </a>
        <a href="/chaos/fastlane" class="block p-4 border border-green-200 rounded-lg hover:bg-green-50 transition">
          <p class="font-bold text-green-900">⚡ Fastlane Chaos</p>
          <p class="text-sm text-green-700">Cache poisoning, TTL collapse</p>
        </a>
      </div>
    </div>
  {/if}
</div>

<style>
  :global(.badge-warning.animate-pulse) {
    animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
  }

  @keyframes pulse {
    0%, 100% {
      opacity: 1;
    }
    50% {
      opacity: 0.5;
    }
  }
</style>
