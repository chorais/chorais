<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';

  let certificates: any[] = [];
  let status: any = null;
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    try {
      const response = await fetch(`/api/providers/certification/providers/${$page.params.provider}/status`);
      if (response.ok) status = await response.json();

      const response2 = await fetch(`/api/providers/certification/certificates?provider_id=${$page.params.provider}`);
      if (response2.ok) {
        const data = await response2.json();
        certificates = data.certificates || [];
      }
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load certification data';
    } finally {
      loading = false;
    }
  });
</script>

<div class="p-6">
  <div class="breadcrumbs text-sm mb-4">
    <ul>
      <li><a href="/providers">Providers</a></li>
      <li><a href="/providers/{$page.params.provider}">{$page.params.provider}</a></li>
      <li>Certification</li>
    </ul>
  </div>

  <h1 class="text-3xl font-bold mb-6">🔐 Provider Certification</h1>

  {#if loading}
    <p class="text-gray-600">Loading certification data...</p>
  {:else if error}
    <div class="alert alert-error mb-4">{error}</div>
  {:else}
    {#if status}
      <div class="grid grid-cols-3 gap-4 mb-6">
        <div class="stat bg-blue-50 rounded-lg p-4">
          <p class="text-sm text-gray-600">Overall Status</p>
          <p class="font-bold text-lg">{status.overall_status}</p>
        </div>
        <div class="stat bg-green-50 rounded-lg p-4">
          <p class="text-sm text-gray-600">Trust Level</p>
          <p class="font-bold text-lg">{status.trust_level}</p>
        </div>
        <div class="stat bg-purple-50 rounded-lg p-4">
          <p class="text-sm text-gray-600">Certification Score</p>
          <p class="font-bold text-lg">{status.certification_score.toFixed(1)}%</p>
        </div>
      </div>

      <div class="card bg-base-100 shadow-md mb-6">
        <div class="card-body">
          <h2 class="card-title">Active Certificates ({certificates.length})</h2>
          {#if certificates.length === 0}
            <p class="text-gray-500">No active certificates</p>
          {:else}
            <div class="overflow-x-auto">
              <table class="table table-sm w-full">
                <thead>
                  <tr>
                    <th>Certificate ID</th>
                    <th>Scope</th>
                    <th>Status</th>
                    <th>Issued</th>
                    <th>Expires</th>
                  </tr>
                </thead>
                <tbody>
                  {#each certificates as cert}
                    <tr>
                      <td class="text-xs font-mono">{cert.certificate_id}</td>
                      <td>{cert.certificate_scope}</td>
                      <td><span class="badge">{cert.certificate_status}</span></td>
                      <td>{new Date(cert.issued_at).toLocaleDateString()}</td>
                      <td>{new Date(cert.expires_at).toLocaleDateString()}</td>
                    </tr>
                  {/each}
                </tbody>
              </table>
            </div>
          {/if}
        </div>
      </div>
    {/if}
  {/if}

  <a href="/providers/{$page.params.provider}" class="link link-primary">← Back to Provider</a>
</div>
