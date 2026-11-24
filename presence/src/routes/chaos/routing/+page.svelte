<script lang="ts">
  import { onMount } from 'svelte';
  import { ChaosAdapter, ChaosSeverity, ChaosStatus, type ChaosScenario } from '$lib/chaos/adapter';
  import { SurfaceHttpError } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

  let scenarios: ChaosScenario[] = [];
  let loading = true;
  let error: string | null = null;
  // Truthful-unknown (DEMO-AL:1-P6-OPEN-01; P6-AC-1, P6-AC-3): chaos is a
  // DEMO-AL:4 surface — Truthful Unknown only. A 404 renders UNKNOWN.
  let unknownReason: string | null = null;
  let creating = false;
  let createError: string | null = null;
  let routingName = '';
  let selectedEdges: string[] = [];
  let chaosType = 'edge_removal';
  let duration = 60;
  let corruptionRate = 50;

  onMount(async () => {
    try {
      scenarios = await ChaosAdapter.getScenariosByType('routing');
    } catch (err) {
      if (err instanceof SurfaceHttpError && err.status === 404) {
        unknownReason = '/api/mesh/chaos/scenarios is not served by the operator origin';
      } else {
        error = err instanceof Error ? err.message : 'Failed to load routing chaos scenarios';
      }
    } finally {
      loading = false;
    }
  });

  async function createRoutingChaos() {
    if (!routingName || selectedEdges.length === 0) {
      createError = 'Please enter a name and select affected edges';
      return;
    }

    creating = true;
    createError = null;
    try {
      const edges: [string, string][] = selectedEdges.map(e => {
        const [from, to] = e.split('-');
        return [from, to];
      });

      const scenario = await ChaosAdapter.createRoutingChaos(
        routingName,
        edges,
        chaosType,
        corruptionRate,
        duration
      );
      scenarios = [...scenarios, scenario];
      routingName = '';
      selectedEdges = [];
      chaosType = 'edge_removal';
      duration = 60;
      corruptionRate = 50;
    } catch (err) {
      createError = err instanceof Error ? err.message : 'Failed to create routing chaos';
    } finally {
      creating = false;
    }
  }

  async function runScenario(scenario: ChaosScenario) {
    try {
      await ChaosAdapter.runScenario(scenario.scenario_id);
      scenarios = scenarios.map(s =>
        s.scenario_id === scenario.scenario_id
          ? { ...s, status: ChaosStatus.RUNNING }
          : s
      );
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to run scenario';
    }
  }

  function toggleEdge(edge: string) {
    if (selectedEdges.includes(edge)) {
      selectedEdges = selectedEdges.filter(e => e !== edge);
    } else {
      selectedEdges = [...selectedEdges, edge];
    }
  }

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
</script>

<div class="p-6 bg-white rounded-lg shadow-md">
  <h1 class="text-3xl font-bold text-gray-900 mb-6">🔗 Routing Chaos</h1>

  <!-- Create Routing Chaos Form -->
  <div class="bg-purple-50 border border-purple-200 rounded-lg p-6 mb-8">
    <h2 class="text-xl font-bold text-purple-900 mb-4">Create Routing Chaos Scenario</h2>

    {#if createError}
      <div class="bg-red-50 border border-red-200 rounded-lg p-3 mb-4">
        <p class="text-red-800 text-sm">{createError}</p>
      </div>
    {/if}

    <div class="grid grid-cols-2 gap-4 mb-4">
      <input
        type="text"
        placeholder="Scenario name"
        bind:value={routingName}
        class="input input-bordered input-sm"
      />
      <select bind:value={chaosType} class="select select-bordered select-sm">
        <option value="edge_removal">🔗 Edge Removal</option>
        <option value="corruption">⚠️ Edge Corruption</option>
        <option value="plan_corruption">📊 Plan Corruption</option>
        <option value="graph_mutation">🔄 Graph Mutation</option>
        <option value="misdirection">❌ Misdirection</option>
      </select>
    </div>

    <div class="grid grid-cols-2 gap-4 mb-4">
      <div>
        <label class="text-sm font-medium text-gray-700">Duration (seconds)</label>
        <input
          type="number"
          min="1"
          bind:value={duration}
          class="input input-bordered input-sm w-full"
        />
      </div>
      <div>
        <label class="text-sm font-medium text-gray-700">Corruption Rate (%)</label>
        <input
          type="number"
          min="0"
          max="100"
          bind:value={corruptionRate}
          class="input input-bordered input-sm w-full"
        />
      </div>
    </div>

    <div class="mb-4">
      <label class="text-sm font-medium text-gray-700 mb-2 block">Affected Edges</label>
      <div class="grid grid-cols-2 gap-2">
        <button
          type="button"
          class="btn btn-sm {selectedEdges.includes('node_0-node_1') ? 'btn-primary' : 'btn-outline'}"
          on:click={() => toggleEdge('node_0-node_1')}
        >
          node_0→node_1
        </button>
        <button
          type="button"
          class="btn btn-sm {selectedEdges.includes('node_1-node_2') ? 'btn-primary' : 'btn-outline'}"
          on:click={() => toggleEdge('node_1-node_2')}
        >
          node_1→node_2
        </button>
        <button
          type="button"
          class="btn btn-sm {selectedEdges.includes('node_2-node_3') ? 'btn-primary' : 'btn-outline'}"
          on:click={() => toggleEdge('node_2-node_3')}
        >
          node_2→node_3
        </button>
        <button
          type="button"
          class="btn btn-sm {selectedEdges.includes('node_3-node_0') ? 'btn-primary' : 'btn-outline'}"
          on:click={() => toggleEdge('node_3-node_0')}
        >
          node_3→node_0
        </button>
      </div>
    </div>

    <button
      class="btn btn-primary w-full"
      on:click={createRoutingChaos}
      disabled={creating || !routingName || selectedEdges.length === 0}
    >
      {creating ? '⏳ Creating...' : '✨ Create Scenario'}
    </button>
  </div>

  <!-- Scenarios List -->
  <div>
    <h2 class="text-xl font-bold text-gray-900 mb-4">Routing Chaos Scenarios ({scenarios.length})</h2>

    {#if loading}
      <div class="text-center py-12">
        <p class="text-gray-600">Loading routing chaos scenarios...</p>
      </div>
    {:else if unknownReason}
      <SurfaceUnknown
        title="Routing chaos scenarios"
        reason={unknownReason}
        detail="Chaos capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No scenarios, results or statistics are invented here."
      />
    {:else if scenarios.length === 0}
      <div class="bg-gray-50 border border-gray-200 rounded-lg p-4 text-center text-gray-600">
        No routing chaos scenarios yet
      </div>
    {:else}
      <div class="space-y-3">
        {#each scenarios as scenario}
          <div class="border border-gray-200 rounded-lg p-4 bg-purple-50">
            <div class="flex justify-between items-start">
              <div>
                <h3 class="font-bold text-gray-900">{scenario.name}</h3>
                <p class="text-sm text-gray-600 mt-1">{scenario.description}</p>
                <div class="flex gap-2 mt-2">
                  <span class="badge {getSeverityBadgeClass(scenario.severity)}">{scenario.severity}</span>
                  <span class="badge badge-outline">{scenario.status}</span>
                  <span class="badge badge-outline text-xs">{scenario.event_count} events</span>
                </div>
              </div>
              <div class="text-right">
                <p class="text-sm text-gray-600">Edges affected</p>
                {#if scenario.status === ChaosStatus.CREATED}
                  <button
                    class="btn btn-sm btn-warning mt-2"
                    on:click={() => runScenario(scenario)}
                  >
                    ▶ Run
                  </button>
                {/if}
              </div>
            </div>
          </div>
        {/each}
      </div>
    {/if}
  </div>

  <div class="mt-6">
    <a href="/chaos" class="link link-primary">← Back to Chaos Overview</a>
  </div>
</div>
