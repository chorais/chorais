<script lang="ts">
  import { onMount } from 'svelte';
  import { MeshAdapter, NodeHealth, NodePosture, NodeTrustRank, type MeshNode, type MeshTopology } from '$lib/mesh/adapter';
  import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

  let topology: MeshTopology | null = null;
  let nodes: MeshNode[] = [];
  let loading = true;
  let error: string | null = null;
  // Truthful-unknown exemplar (P6 D-4, DEMO-AL:1-P6-OPEN-01): mesh is a
  // DEMO-AL:4 surface — Truthful Unknown only. A 404 from the operator
  // origin renders UNKNOWN, never synthetic topology.
  let unknownReason: string | null = null;

  onMount(async () => {
    try {
      const state: SurfaceState<MeshTopology> = await fetchSurfaceState<MeshTopology>(
        '/api/mesh/topology',
        (payload) => payload as MeshTopology
      );
      if (state.kind === 'data') {
        topology = state.data;
        nodes = topology?.nodes || [];
      } else if (state.kind === 'unknown') {
        unknownReason = state.reason;
      } else {
        error = state.reason;
      }
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load topology';
    } finally {
      loading = false;
    }
  });
  let selectedHealth: string | null = null;
  let selectedPosture: string | null = null;
  let selectedTrust: string | null = null;

  function filterNodes() {
    if (!topology) return [];
    
    return topology.nodes.filter(node => {
      if (selectedHealth && node.node_health !== selectedHealth) return false;
      if (selectedPosture && node.node_posture !== selectedPosture) return false;
      if (selectedTrust && node.node_trust_rank !== selectedTrust) return false;
      return true;
    });
  }

  function getHealthBadgeClass(health: NodeHealth): string {
    switch (health) {
      case NodeHealth.HEALTHY:
        return 'badge-success';
      case NodeHealth.DEGRADED:
        return 'badge-warning';
      case NodeHealth.UNHEALTHY:
        return 'badge-error';
      default:
        return 'badge-ghost';
    }
  }

  function getTrustBadgeClass(trust: NodeTrustRank): string {
    switch (trust) {
      case NodeTrustRank.HIGH:
        return 'badge-success';
      case NodeTrustRank.MEDIUM:
        return 'badge-info';
      case NodeTrustRank.LOW:
        return 'badge-warning';
      case NodeTrustRank.UNTRUSTED:
        return 'badge-error';
      default:
        return 'badge-ghost';
    }
  }

  const filteredNodes = filterNodes();
</script>

<div class="p-6">
  <h1 class="text-4xl font-bold mb-6">Mesh Overview</h1>

  {#if loading}
    <div class="text-center py-8">
      <div class="loading loading-spinner loading-lg"></div>
      <p class="mt-4">Loading mesh topology...</p>
    </div>
  {:else if unknownReason}
    <SurfaceUnknown
      title="Mesh topology"
      reason={unknownReason}
      detail="Topology is derived from runtime state (AL4-WP-4, authority: SutartiRuntime). If the operator origin cannot serve it, no topology is invented here."
    />
  {:else if error}
    <div class="alert alert-error mb-6">
      <span>{error}</span>
    </div>
  {:else if topology}
    <div class="mb-6">
      <div class="stats shadow w-full">
        <div class="stat">
          <div class="stat-title">Total Nodes</div>
          <div class="stat-value">{topology.nodes.length}</div>
        </div>
        <div class="stat">
          <div class="stat-title">Healthy</div>
          <div class="stat-value text-success">
            {topology.nodes.filter(n => n.node_health === NodeHealth.HEALTHY).length}
          </div>
        </div>
        <div class="stat">
          <div class="stat-title">Degraded</div>
          <div class="stat-value text-warning">
            {topology.nodes.filter(n => n.node_health === NodeHealth.DEGRADED).length}
          </div>
        </div>
        <div class="stat">
          <div class="stat-title">Unhealthy</div>
          <div class="stat-value text-error">
            {topology.nodes.filter(n => n.node_health === NodeHealth.UNHEALTHY).length}
          </div>
        </div>
        <div class="stat">
          <!-- AL4-WP-4: unknown-health nodes are real nodes whose health is
               not observable; they are counted so health stats reconcile
               with the total rather than silently disappearing. -->
          <div class="stat-title">Unknown</div>
          <div class="stat-value text-neutral">
            {topology.nodes.filter(n => n.node_health === NodeHealth.UNKNOWN).length}
          </div>
        </div>
      </div>
    </div>

    <div class="mb-6 flex gap-4 flex-wrap">
      <div class="form-control">
        <label class="label">
          <span class="label-text">Filter by Health</span>
        </label>
        <select class="select select-bordered w-48" bind:value={selectedHealth}>
          <option value={null}>All</option>
          {#each Object.values(NodeHealth) as health}
            <option value={health}>{health}</option>
          {/each}
        </select>
      </div>

      <div class="form-control">
        <label class="label">
          <span class="label-text">Filter by Posture</span>
        </label>
        <select class="select select-bordered w-48" bind:value={selectedPosture}>
          <option value={null}>All</option>
          {#each Object.values(NodePosture) as posture}
            <option value={posture}>{posture}</option>
          {/each}
        </select>
      </div>

      <div class="form-control">
        <label class="label">
          <span class="label-text">Filter by Trust</span>
        </label>
        <select class="select select-bordered w-48" bind:value={selectedTrust}>
          <option value={null}>All</option>
          {#each Object.values(NodeTrustRank) as trust}
            <option value={trust}>{trust}</option>
          {/each}
        </select>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {#each filteredNodes as node (node.node_id)}
        <a href="/mesh/{node.node_id}" class="card card-compact bg-base-100 shadow-md hover:shadow-lg transition-shadow cursor-pointer">
          <div class="card-body">
            <h3 class="card-title text-lg">{node.node_name}</h3>
            
            <div class="space-y-2">
              <div class="flex gap-2">
                <span class="badge {getHealthBadgeClass(node.node_health)}">{node.node_health}</span>
                <span class="badge badge-neutral">{MeshAdapter.getPostureIcon(node.node_posture)} {node.node_posture}</span>
              </div>

              <div class="flex gap-2">
                <span class="badge {getTrustBadgeClass(node.node_trust_rank)}">{node.node_trust_rank}</span>
                {#if node.node_certification}
                  <span class="badge badge-accent">🔐 Certified</span>
                {/if}
              </div>

              {#if node.node_fastlane}
                <div class="text-xs">
                  <p class="text-gray-500">Cache: {MeshAdapter.formatCacheHitRate(node.node_fastlane.cache_hit_rate)}</p>
                </div>
              {/if}

              <p class="text-xs text-gray-500 mt-2">ID: {node.node_id.substring(0, 8)}...</p>
            </div>
          </div>
        </a>
      {/each}
    </div>

    {#if filteredNodes.length === 0}
      <div class="alert alert-info">
        <span>No nodes match the selected filters</span>
      </div>
    {/if}
  {/if}
</div>

<style>
  :global(body) {
  }
</style>
