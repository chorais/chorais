<script lang="ts">
  import { onMount } from 'svelte';
  
  interface Provider {
    provider_id: string;
    provider_name: string;
    provider_type: string;
    health_status: string;
    registered_at: string;
    trust_rank: string;
    compliance_status: string;
  }

  let providers: Provider[] = [];
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    try {
      const response = await fetch('/api/providers/external/providers');
      const data = await response.json();
      providers = data.providers || [];
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load providers';
    } finally {
      loading = false;
    }
  });

  function getTrustBadgeClass(trustRank: string): string {
    switch (trustRank) {
      case 'critical':
        return 'badge-error';
      case 'high':
        return 'badge-success';
      case 'medium':
        return 'badge-warning';
      case 'low':
        return 'badge-info';
      default:
        return 'badge-ghost';
    }
  }

  function getHealthBadgeClass(status: string): string {
    switch (status) {
      case 'healthy':
        return 'badge-success';
      case 'degraded':
        return 'badge-warning';
      case 'unhealthy':
        return 'badge-error';
      default:
        return 'badge-ghost';
    }
  }
</script>

<div class="p-6 bg-white rounded-lg shadow-md">
  <h1 class="text-4xl font-bold text-gray-900 mb-2">🔌 External Providers</h1>
  <p class="text-gray-600 mb-6">Manage external runtime providers, certification, and governance</p>

  <!-- Statistics -->
  <div class="grid grid-cols-4 gap-4 mb-8">
    <div class="stat bg-blue-50 rounded-lg p-4">
      <div class="stat-title text-sm text-gray-600">Total Providers</div>
      <div class="stat-value text-2xl font-bold text-blue-600">{providers.length}</div>
    </div>
    <div class="stat bg-green-50 rounded-lg p-4">
      <div class="stat-title text-sm text-gray-600">Healthy</div>
      <div class="stat-value text-2xl font-bold text-green-600">{providers.filter(p => p.health_status === 'healthy').length}</div>
    </div>
    <div class="stat bg-yellow-50 rounded-lg p-4">
      <div class="stat-title text-sm text-gray-600">Trusted</div>
      <div class="stat-value text-2xl font-bold text-yellow-600">{providers.filter(p => p.trust_rank === 'high' || p.trust_rank === 'critical').length}</div>
    </div>
    <div class="stat bg-purple-50 rounded-lg p-4">
      <div class="stat-title text-sm text-gray-600">Compliant</div>
      <div class="stat-value text-2xl font-bold text-purple-600">{providers.filter(p => p.compliance_status === 'compliant').length}</div>
    </div>
  </div>

  <!-- Providers List -->
  <div class="overflow-x-auto">
    <table class="table table-zebra w-full">
      <thead>
        <tr class="bg-gray-100">
          <th class="text-left">Provider Name</th>
          <th class="text-left">Type</th>
          <th class="text-left">Health</th>
          <th class="text-left">Trust Rank</th>
          <th class="text-left">Compliance</th>
          <th class="text-left">Actions</th>
        </tr>
      </thead>
      <tbody>
        {#if loading}
          <tr>
            <td colspan="6" class="text-center py-4 text-gray-500">Loading providers...</td>
          </tr>
        {:else if providers.length === 0}
          <tr>
            <td colspan="6" class="text-center py-4 text-gray-500">No external providers registered</td>
          </tr>
        {:else}
          {#each providers as provider}
            <tr>
              <td class="font-bold">{provider.provider_name}</td>
              <td>{provider.provider_type}</td>
              <td>
                <span class="badge {getHealthBadgeClass(provider.health_status)}">
                  {provider.health_status}
                </span>
              </td>
              <td>
                <span class="badge {getTrustBadgeClass(provider.trust_rank)}">
                  {provider.trust_rank}
                </span>
              </td>
              <td>{provider.compliance_status}</td>
              <td>
                <div class="flex gap-2">
                  <a href="/providers/{provider.provider_id}" class="btn btn-sm btn-ghost">
                    View
                  </a>
                  <a href="/providers/{provider.provider_id}/certification" class="btn btn-sm btn-ghost">
                    Cert
                  </a>
                </div>
              </td>
            </tr>
          {/each}
        {/if}
      </tbody>
    </table>
  </div>

  {#if error}
    <div class="alert alert-error mt-4">
      <span>{error}</span>
    </div>
  {/if}
</div>
