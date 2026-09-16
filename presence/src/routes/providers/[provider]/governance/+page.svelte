<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';

  let governance: any = null;
  let audits: any[] = [];
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    try {
      const response = await fetch(`/api/providers/governance/providers/${$page.params.provider}/status`);
      if (response.ok) governance = await response.json();

      const response2 = await fetch(`/api/providers/governance/providers/${$page.params.provider}/audit-history`);
      if (response2.ok) {
        const data = await response2.json();
        audits = data.audits || [];
      }
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load governance data';
    } finally {
      loading = false;
    }
  });
</script>

<div class="p-6">
  <h1 class="text-3xl font-bold mb-6">⚖️ Provider Governance</h1>

  {#if loading}
    <p class="text-gray-600">Loading governance data...</p>
  {:else if error}
    <div class="alert alert-error">{error}</div>
  {:else if governance}
    <div class="grid grid-cols-3 gap-4 mb-6">
      <div class="stat bg-blue-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Trust Rank</p>
        <p class="font-bold text-lg">{governance.trust_rank}</p>
      </div>
      <div class="stat bg-green-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Posture</p>
        <p class="font-bold text-lg">{governance.posture}</p>
      </div>
      <div class="stat bg-purple-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Compliance</p>
        <p class="font-bold text-lg">{governance.compliance_status}</p>
      </div>
    </div>

    <div class="card bg-base-100 shadow-md mb-6">
      <div class="card-body">
        <h2 class="card-title">Compliance Score: {governance.compliance_score.toFixed(1)}%</h2>
        <p class="text-sm text-gray-600">Total Violations: {governance.total_violations}</p>
      </div>
    </div>

    <div class="card bg-base-100 shadow-md">
      <div class="card-body">
        <h2 class="card-title">Recent Audits</h2>
        {#if audits.length === 0}
          <p class="text-gray-500">No audit history</p>
        {:else}
          <div class="space-y-3">
            {#each audits as audit}
              <div class="border-l-4 border-blue-400 pl-4 py-2">
                <p class="font-semibold">{new Date(audit.audit_date).toLocaleDateString()}</p>
                <p class="text-sm text-gray-600">Score: {audit.compliance_score}% | Status: {audit.status}</p>
              </div>
            {/each}
          </div>
        {/if}
      </div>
    </div>
  {/if}

  <a href="/providers/{$page.params.provider}" class="link link-primary mt-4">← Back</a>
</div>
