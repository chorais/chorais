<script lang="ts">
  import { page } from '$app/stores';
  import { onMount } from 'svelte';

  let summary: any = null;
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    try {
      const response = await fetch(`/api/providers/provenance/providers/${$page.params.provider}/summary`);
      if (response.ok) summary = await response.json();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load provenance data';
    } finally {
      loading = false;
    }
  });
</script>

<div class="p-6">
  <h1 class="text-3xl font-bold mb-6">📜 Provider Provenance</h1>

  {#if loading}
    <p class="text-gray-600">Loading provenance data...</p>
  {:else if error}
    <div class="alert alert-error">{error}</div>
  {:else if summary}
    <div class="grid grid-cols-4 gap-4 mb-6">
      <div class="stat bg-blue-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Total Events</p>
        <p class="font-bold text-2xl">{summary.total_events}</p>
      </div>
      <div class="stat bg-green-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Chain Length</p>
        <p class="font-bold text-2xl">{summary.chain_length}</p>
      </div>
      <div class="stat bg-purple-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Integrity Score</p>
        <p class="font-bold text-2xl">{summary.integrity_score.toFixed(1)}%</p>
      </div>
      <div class="stat bg-orange-50 rounded-lg p-4">
        <p class="text-sm text-gray-600">Chain Status</p>
        <p class="font-bold text-lg">{summary.chain_integrity}</p>
      </div>
    </div>

    <div class="card bg-base-100 shadow-md">
      <div class="card-body">
        <h2 class="card-title">Chain Health</h2>
        <div class="grid grid-cols-2 gap-6">
          <div>
            <p class="text-sm text-gray-600">Verified Events</p>
            <p class="font-bold text-2xl">{summary.verified_events_count}</p>
          </div>
          <div>
            <p class="text-sm text-gray-600">Unverified Events</p>
            <p class="font-bold text-2xl">{summary.unverified_events_count}</p>
          </div>
        </div>
        <p class="text-xs text-gray-500 mt-4">Last Event: {new Date(summary.last_event_timestamp).toLocaleString()}</p>
      </div>
    </div>
  {/if}

  <a href="/providers/{$page.params.provider}" class="link link-primary mt-4">← Back</a>
</div>
