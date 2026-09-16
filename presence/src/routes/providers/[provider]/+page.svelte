<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';

  let provider: any = null;
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    try {
      const response = await fetch(`/api/providers/external/providers/${$page.params.provider}/status`);
      if (!response.ok) throw new Error('Failed to load provider');
      provider = await response.json();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load provider';
    } finally {
      loading = false;
    }
  });
</script>

<div class="p-6">
  <div class="breadcrumbs text-sm mb-4">
    <ul>
      <li><a href="/providers">Providers</a></li>
      <li>{$page.params.provider}</li>
    </ul>
  </div>

  {#if loading}
    <div class="text-center py-12">
      <p class="text-gray-600">Loading provider details...</p>
    </div>
  {:else if error}
    <div class="alert alert-error">
      <span>{error}</span>
    </div>
  {:else if provider}
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Provider Info -->
      <div class="lg:col-span-1">
        <div class="card bg-base-100 shadow-md">
          <div class="card-body">
            <h2 class="card-title">{provider.provider_name}</h2>
            <div class="divider my-2"></div>
            <div class="space-y-3">
              <div>
                <p class="text-sm text-gray-500">Provider Type</p>
                <p class="font-semibold">{provider.provider_type}</p>
              </div>
              <div>
                <p class="text-sm text-gray-500">Health Status</p>
                <p class="font-semibold">
                  <span class="badge badge-{provider.health_status === 'healthy' ? 'success' : 'error'}">
                    {provider.health_status}
                  </span>
                </p>
              </div>
              <div>
                <p class="text-sm text-gray-500">Trust Rank</p>
                <p class="font-semibold">{provider.trust_rank}</p>
              </div>
              <div>
                <p class="text-sm text-gray-500">Compliance</p>
                <p class="font-semibold">{provider.compliance_status}</p>
              </div>
              <div>
                <p class="text-sm text-gray-500">Registered</p>
                <p class="font-semibold text-xs">{new Date(provider.registered_at).toLocaleString()}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Navigation Cards -->
      <div class="lg:col-span-2">
        <div class="grid grid-cols-2 gap-4">
          <a href="/providers/{$page.params.provider}/certification" class="card bg-blue-50 shadow-md hover:shadow-lg transition cursor-pointer">
            <div class="card-body">
              <h3 class="text-lg font-bold text-blue-900">🔐 Certification</h3>
              <p class="text-sm text-gray-600">View and manage provider certificates</p>
            </div>
          </a>
          <a href="/providers/{$page.params.provider}/provenance" class="card bg-green-50 shadow-md hover:shadow-lg transition cursor-pointer">
            <div class="card-body">
              <h3 class="text-lg font-bold text-green-900">📜 Provenance</h3>
              <p class="text-sm text-gray-600">View event chain and integrity</p>
            </div>
          </a>
          <a href="/providers/{$page.params.provider}/governance" class="card bg-purple-50 shadow-md hover:shadow-lg transition cursor-pointer">
            <div class="card-body">
              <h3 class="text-lg font-bold text-purple-900">⚖️ Governance</h3>
              <p class="text-sm text-gray-600">View trust rank and compliance</p>
            </div>
          </a>
          <a href="/providers/{$page.params.provider}/runtime" class="card bg-orange-50 shadow-md hover:shadow-lg transition cursor-pointer">
            <div class="card-body">
              <h3 class="text-lg font-bold text-orange-900">⚙️ Runtime</h3>
              <p class="text-sm text-gray-600">View health and performance metrics</p>
            </div>
          </a>
        </div>
      </div>
    </div>
  {/if}

  <div class="mt-6">
    <a href="/providers" class="link link-primary">← Back to Providers</a>
  </div>
</div>
