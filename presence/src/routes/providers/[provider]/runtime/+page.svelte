<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';

  let healthCheck: any = null;
  let provenance: any = null;
  let loading = true;
  let error: string | null = null;

  async function performHealthCheck() {
    try {
      const response = await fetch(`/api/providers/external/providers/${$page.params.provider}/health-check`, {
        method: 'POST',
      });
      if (response.ok) {
        healthCheck = await response.json();
      }
    } catch (err) {
      error = err instanceof Error ? err.message : 'Health check failed';
    }
  }

  onMount(async () => {
    try {
      const response = await fetch(`/api/providers/external/providers/${$page.params.provider}/status`);
      if (response.ok) provenance = await response.json();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load runtime data';
    } finally {
      loading = false;
      performHealthCheck();
    }
  });
</script>

<div class="p-6">
  <h1 class="text-3xl font-bold mb-6">⚙️ Provider Runtime Status</h1>

  {#if loading}
    <p class="text-gray-600">Loading runtime data...</p>
  {:else if error}
    <div class="alert alert-error">{error}</div>
  {:else if provenance}
    <div class="grid grid-cols-4 gap-4 mb-6">
      <div class="stat bg-blue-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Health Status</p>
        <p class="font-bold text-lg">{provenance.health_status}</p>
      </div>
      <div class="stat bg-green-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Trust Rank</p>
        <p class="font-bold text-lg">{provenance.trust_rank}</p>
      </div>
      <div class="stat bg-purple-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Provenance Integrity</p>
        <p class="font-bold text-lg">{provenance.provenance_integrity}</p>
      </div>
      <div class="stat bg-orange-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Schema Version</p>
        <p class="font-bold text-lg">{provenance.schema_version}</p>
      </div>
    </div>

    {#if healthCheck}
      <div class="card bg-base-100 shadow-md mb-6">
        <div class="card-body">
          <h2 class="card-title">Last Health Check</h2>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-gray-600">Status</p>
              <p class="font-bold">{healthCheck.status}</p>
            </div>
            <div>
              <p class="text-sm text-gray-600">Uptime</p>
              <p class="font-bold">{healthCheck.uptime_percent}%</p>
            </div>
          </div>
          <p class="text-xs text-gray-500 mt-4">Checked: {new Date(healthCheck.last_check).toLocaleString()}</p>
        </div>
      </div>
    {/if}

    <div class="card bg-base-100 shadow-md">
      <div class="card-body">
        <h2 class="card-title">Endpoint Information</h2>
        <p class="text-sm text-gray-600">URL: {provenance.endpoint_url}</p>
        <p class="text-sm text-gray-600">Provider Type: {provenance.provider_type}</p>
        <p class="text-xs text-gray-500 mt-4">Registered: {new Date(provenance.registered_at).toLocaleString()}</p>
      </div>
    </div>

    <button on:click={performHealthCheck} class="btn btn-primary mt-4">
      🔄 Run Health Check
    </button>
  {/if}

  <a href="/providers/{$page.params.provider}" class="link link-primary mt-4 block">← Back</a>
</div>
