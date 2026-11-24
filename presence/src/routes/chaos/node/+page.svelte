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
  let nodeName = '';
  let selectedNodes: string[] = [];
  let chaosType = 'failure';
  let duration = 60;
  let failureRate = 100;

  onMount(async () => {
    try {
      scenarios = await ChaosAdapter.getScenariosByType('node');
    } catch (err) {
      if (err instanceof SurfaceHttpError && err.status === 404) {
        unknownReason = '/api/mesh/chaos/scenarios is not served by the operator origin';
      } else {
        error = err instanceof Error ? err.message : 'Failed to load node chaos scenarios';
      }
    } finally {
      loading = false;
    }
  });

  async function createNodeChaos() {
    if (!nodeName || selectedNodes.length === 0) {
      createError = 'Please enter a name and select affected nodes';
      return;
    }

    creating = true;
    createError = null;
    try {
      const scenario = await ChaosAdapter.createNodeChaos(
        nodeName,
        selectedNodes,
        chaosType,
        duration,
        failureRate
      );
      scenarios = [...scenarios, scenario];
      nodeName = '';
      selectedNodes = [];
      chaosType = 'failure';
      duration = 60;
      failureRate = 100;
    } catch (err) {
      createError = err instanceof Error ? err.message : 'Failed to create node chaos';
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

  function toggleNode(node: string) {
    if (selectedNodes.includes(node)) {
      selectedNodes = selectedNodes.filter(n => n !== node);
    } else {
      selectedNodes = [...selectedNodes, node];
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
  <h1 class="text-3xl font-bold text-gray-900 mb-6">🔴 Node Chaos</h1>

  <!-- Create Node Chaos Form -->
  <div class="bg-blue-50 border border-blue-200 rounded-lg p-6 mb-8">
    <h2 class="text-xl font-bold text-blue-900 mb-4">Create Node Chaos Scenario</h2>

    {#if createError}
      <div class="bg-red-50 border border-red-200 rounded-lg p-3 mb-4">
        <p class="text-red-800 text-sm">{createError}</p>
      </div>
    {/if}

    <div class="grid grid-cols-2 gap-4 mb-4">
      <input
        type="text"
        placeholder="Scenario name"
        bind:value={nodeName}
        class="input input-bordered input-sm"
      />
      <select bind:value={chaosType} class="select select-bordered select-sm">
        <option value="failure">🔴 Node Failure</option>
        <option value="restart">🔄 Node Restart</option>
        <option value="partition">🪓 Node Partition</option>
        <option value="isolation">🔒 Node Isolation</option>
        <option value="flapping">⚡ Node Flapping</option>
        <option value="trust_collapse">💔 Trust Collapse</option>
        <option value="posture_degrade">📉 Posture Degrade</option>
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
        <label class="text-sm font-medium text-gray-700">Failure Rate (%)</label>
        <input
          type="number"
          min="0"
          max="100"
          bind:value={failureRate}
          class="input input-bordered input-sm w-full"
        />
      </div>
    </div>

    <div class="mb-4">
      <label class="text-sm font-medium text-gray-700 mb-2 block">Affected Nodes</label>
      <div class="grid grid-cols-4 gap-2">
        {#each Array.from({ length: 8 }, (_, i) => `node_${i}`) as node}
          <button
            type="button"
            class="btn btn-sm {selectedNodes.includes(node) ? 'btn-primary' : 'btn-outline'}"
            on:click={() => toggleNode(node)}
          >
            {node}
          </button>
        {/each}
      </div>
    </div>

    <button
      class="btn btn-primary w-full"
      on:click={createNodeChaos}
      disabled={creating || !nodeName || selectedNodes.length === 0}
    >
      {creating ? '⏳ Creating...' : '✨ Create Scenario'}
    </button>
  </div>

  <!-- Scenarios List -->
  <div>
    <h2 class="text-xl font-bold text-gray-900 mb-4">Node Chaos Scenarios ({scenarios.length})</h2>

    {#if loading}
      <div class="text-center py-12">
        <p class="text-gray-600">Loading node chaos scenarios...</p>
      </div>
    {:else if unknownReason}
      <SurfaceUnknown
        title="Node chaos scenarios"
        reason={unknownReason}
        detail="Chaos capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No scenarios, results or statistics are invented here."
      />
    {:else if scenarios.length === 0}
      <div class="bg-gray-50 border border-gray-200 rounded-lg p-4 text-center text-gray-600">
        No node chaos scenarios yet
      </div>
    {:else}
      <div class="space-y-3">
        {#each scenarios as scenario}
          <div class="border border-gray-200 rounded-lg p-4 bg-red-50">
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
                <p class="text-sm text-gray-600">{scenario.affected_nodes.length} nodes affected</p>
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
