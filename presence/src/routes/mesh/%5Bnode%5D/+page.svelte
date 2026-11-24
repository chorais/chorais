<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';
  import { MeshAdapter, type MeshNode, CertificationStatus } from '$lib/mesh/adapter';
  import { SurfaceHttpError } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

  let node: MeshNode | null = null;
  let loading = true;
  let error: string | null = null;
  // Truthful-unknown (P6, DEMO-AL:1-P6-OPEN-01): mesh is a DEMO-AL:4 surface —
  // a 404 from the operator origin renders UNKNOWN, never synthetic node detail.
  let unknownReason: string | null = null;
  let activeTab: 'routing' | 'certification' | 'fastlane' | 'provenance' | 'capabilities' = 'routing';

  onMount(async () => {
    try {
      const nodeId = $page.params.node;
      node = await MeshAdapter.getNode(nodeId);
    } catch (err) {
      if (err instanceof SurfaceHttpError && err.status === 404) {
        unknownReason = `/api/mesh/nodes/${nodeId} is not served by the operator origin`;
      } else {
        error = err instanceof Error ? err.message : 'Failed to load node';
      }
    } finally {
      loading = false;
    }
  });

  function getHealthColor(health: string): string {
    switch (health) {
      case 'healthy':
        return 'bg-success';
      case 'degraded':
        return 'bg-warning';
      case 'unhealthy':
        return 'bg-error';
      default:
        return 'bg-gray-500';
    }
  }

  function getTrustColor(trust: string): string {
    switch (trust) {
      case 'high':
        return 'bg-success';
      case 'medium':
        return 'bg-info';
      case 'low':
        return 'bg-warning';
      case 'untrusted':
        return 'bg-error';
      default:
        return 'bg-gray-500';
    }
  }

  function getCertStatus(status: string): string {
    return status === CertificationStatus.ACTIVE ? '✅ Active' : `⚠️ ${status}`;
  }
</script>

<div class="p-6">
  {#if loading}
    <div class="text-center py-8">
      <div class="loading loading-spinner loading-lg"></div>
    </div>
  {:else if unknownReason}
    <SurfaceUnknown
      title="Mesh node"
      reason={unknownReason}
      detail="Mesh capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No node detail is invented here."
    />
  {:else if error}
    <div class="alert alert-error">
      <span>{error}</span>
    </div>
  {:else if node}
    <div class="mb-6">
      <a href="/mesh" class="link link-primary">← Back to Mesh</a>
    </div>

    <div class="card bg-base-100 shadow-xl mb-6">
      <div class="card-body">
        <h1 class="card-title text-4xl">{node.node_name}</h1>
        
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 my-4">
          <div>
            <p class="text-xs text-gray-500">Health</p>
            <div class="badge {getHealthColor(node.node_health)} badge-lg text-white">{node.node_health}</div>
          </div>
          <div>
            <p class="text-xs text-gray-500">Posture</p>
            <div class="badge badge-neutral badge-lg">{MeshAdapter.getPostureIcon(node.node_posture)} {node.node_posture}</div>
          </div>
          <div>
            <p class="text-xs text-gray-500">Trust Rank</p>
            <div class="badge {getTrustColor(node.node_trust_rank)} badge-lg text-white">{node.node_trust_rank}</div>
          </div>
          <div>
            <p class="text-xs text-gray-500">Schema Version</p>
            <div class="badge badge-outline">{node.node_schema_version || 'N/A'}</div>
          </div>
        </div>

        <div class="divider my-0"></div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
          <div>
            <p class="text-xs text-gray-500">Host</p>
            <p class="font-mono">{node.node_host}:{node.node_port}</p>
          </div>
          <div>
            <p class="text-xs text-gray-500">Last Heartbeat</p>
            <p class="font-mono">{new Date(node.last_heartbeat).toLocaleString()}</p>
          </div>
          <div>
            <p class="text-xs text-gray-500">Node ID</p>
            <p class="font-mono text-xs break-all">{node.node_id}</p>
          </div>
        </div>
      </div>
    </div>

    <div class="tabs tabs-boxed mb-4">
      <button
        class="tab {activeTab === 'routing' ? 'tab-active' : ''}"
        on:click={() => activeTab = 'routing'}
      >
        Routing
      </button>
      <button
        class="tab {activeTab === 'certification' ? 'tab-active' : ''}"
        on:click={() => activeTab = 'certification'}
      >
        Certification
      </button>
      <button
        class="tab {activeTab === 'fastlane' ? 'tab-active' : ''}"
        on:click={() => activeTab = 'fastlane'}
      >
        Fastlane
      </button>
      <button
        class="tab {activeTab === 'provenance' ? 'tab-active' : ''}"
        on:click={() => activeTab = 'provenance'}
      >
        Provenance
      </button>
      <button
        class="tab {activeTab === 'capabilities' ? 'tab-active' : ''}"
        on:click={() => activeTab = 'capabilities'}
      >
        Capabilities
      </button>
    </div>

    <div class="card bg-base-100 shadow-md mb-6">
      <div class="card-body">
        {#if activeTab === 'routing'}
          <h2 class="card-title">Routing Information</h2>
          <div class="space-y-4">
            <div>
              <p class="text-sm font-semibold mb-2">Outbound Edges ({node.routing_edges_outbound.length})</p>
              {#if node.routing_edges_outbound.length > 0}
                <div class="overflow-x-auto">
                  <table class="table table-sm">
                    <thead>
                      <tr>
                        <th>Target</th>
                        <th>Type</th>
                        <th>Weight</th>
                      </tr>
                    </thead>
                    <tbody>
                      {#each node.routing_edges_outbound as edge (edge.target_node_id)}
                        <tr class="hover">
                          <td><a href="/mesh/{edge.target_node_id}" class="link link-primary">{edge.target_node_id}</a></td>
                          <td><span class="badge badge-outline">{edge.edge_type}</span></td>
                          <td>{edge.edge_weight.toFixed(2)}</td>
                        </tr>
                      {/each}
                    </tbody>
                  </table>
                </div>
              {:else}
                <p class="text-gray-500">No outbound edges</p>
              {/if}
            </div>

            <div>
              <p class="text-sm font-semibold mb-2">Inbound Edges ({node.routing_edges_inbound.length})</p>
              {#if node.routing_edges_inbound.length > 0}
                <div class="overflow-x-auto">
                  <table class="table table-sm">
                    <thead>
                      <tr>
                        <th>Source</th>
                        <th>Type</th>
                        <th>Weight</th>
                      </tr>
                    </thead>
                    <tbody>
                      {#each node.routing_edges_inbound as edge (edge.source_node_id)}
                        <tr class="hover">
                          <td><a href="/mesh/{edge.source_node_id}" class="link link-primary">{edge.source_node_id}</a></td>
                          <td><span class="badge badge-outline">{edge.edge_type}</span></td>
                          <td>{edge.edge_weight.toFixed(2)}</td>
                        </tr>
                      {/each}
                    </tbody>
                  </table>
                </div>
              {:else}
                <p class="text-gray-500">No inbound edges</p>
              {/if}
            </div>
          </div>

        {:else if activeTab === 'certification'}
          <h2 class="card-title">Certification</h2>
          {#if node.node_certification}
            <div class="space-y-2">
              <p><span class="font-semibold">Status:</span> {getCertStatus(node.node_certification.status)}</p>
              <p><span class="font-semibold">Certificate ID:</span> <span class="font-mono text-sm">{node.node_certification.certificate_id}</span></p>
              <p><span class="font-semibold">Issued By:</span> <span class="font-mono text-sm">{node.node_certification.issuer_id}</span></p>
              <p><span class="font-semibold">Issued At:</span> {new Date(node.node_certification.issued_at).toLocaleString()}</p>
              <p><span class="font-semibold">Expires At:</span> {new Date(node.node_certification.expires_at).toLocaleString()}</p>
              <p><span class="font-semibold">Chain Length:</span> {node.node_certification.chain_length}</p>
              <p><span class="font-semibold">Chain Hash:</span> <span class="font-mono text-xs break-all">{node.node_certification.chain_hash.substring(0, 16)}...</span></p>
            </div>
          {:else}
            <p class="text-gray-500">No certification data available</p>
          {/if}

        {:else if activeTab === 'fastlane'}
          <h2 class="card-title">Fastlane Cache Status</h2>
          {#if node.node_fastlane}
            <div class="grid grid-cols-2 md:grid-cols-3 gap-4">
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Status</p>
                <p class="stat-value text-sm">{node.node_fastlane.cache_status}</p>
              </div>
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Hit Rate</p>
                <p class="stat-value text-sm">{MeshAdapter.formatCacheHitRate(node.node_fastlane.cache_hit_rate)}</p>
              </div>
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Routing Cache</p>
                <p class="stat-value text-sm">{node.node_fastlane.routing_cache_size}</p>
              </div>
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Schema Cache</p>
                <p class="stat-value text-sm">{node.node_fastlane.schema_cache_size}</p>
              </div>
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Envelope Cache</p>
                <p class="stat-value text-sm">{node.node_fastlane.envelope_cache_size}</p>
              </div>
              <div class="stat bg-base-200 rounded p-3">
                <p class="stat-title text-xs">Cert Cache</p>
                <p class="stat-value text-sm">{node.node_fastlane.certification_cache_size}</p>
              </div>
            </div>
          {:else}
            <p class="text-gray-500">No Fastlane cache data available</p>
          {/if}

        {:else if activeTab === 'provenance'}
          <h2 class="card-title">Provenance Chain</h2>
          {#if node.node_provenance}
            <div class="space-y-2">
              <p><span class="font-semibold">Chain ID:</span> <span class="font-mono text-sm">{node.node_provenance.chain_id}</span></p>
              <p><span class="font-semibold">Chain Length:</span> {node.node_provenance.chain_length}</p>
              <p><span class="font-semibold">Entry Types:</span> {node.node_provenance.entry_types.join(', ')}</p>
              <p><span class="font-semibold">Earliest Entry:</span> {node.node_provenance.earliest_entry || 'N/A'}</p>
              <p><span class="font-semibold">Latest Entry:</span> {node.node_provenance.latest_entry || 'N/A'}</p>
              <p><span class="font-semibold">Chain Hash:</span> <span class="font-mono text-xs break-all">{node.node_provenance.chain_hash.substring(0, 16)}...</span></p>
            </div>
          {:else}
            <p class="text-gray-500">No provenance data available</p>
          {/if}

        {:else if activeTab === 'capabilities'}
          <h2 class="card-title">Capabilities ({node.node_capabilities.length})</h2>
          {#if node.node_capabilities.length > 0}
            <div class="overflow-x-auto">
              <table class="table table-sm">
                <thead>
                  <tr>
                    <th>Name</th>
                    <th>Version</th>
                    <th>Provider</th>
                  </tr>
                </thead>
                <tbody>
                  {#each node.node_capabilities as cap (cap.capability_id)}
                    <tr>
                      <td>{cap.capability_name}</td>
                      <td><span class="badge badge-outline">{cap.capability_version}</span></td>
                      <td>{cap.provider_id || '—'}</td>
                    </tr>
                  {/each}
                </tbody>
              </table>
            </div>
          {:else}
            <p class="text-gray-500">No capabilities available</p>
          {/if}
        {/if}
      </div>
    </div>
  {/if}
</div>
