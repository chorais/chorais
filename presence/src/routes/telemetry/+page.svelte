<script lang="ts">
  import { onMount } from 'svelte';
  import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
  import {
    formatTimestamp,
    formatUptime,
    renderValue,
    type TelemetrySummary
  } from '$lib/telemetry/adapter';

  let summary: TelemetrySummary | null = null;
  let loading = true;
  let error: string | null = null;
  // Truthful-unknown convention (P6; AL4-WP-1): telemetry derives from real
  // runtime state — a 404 from the operator origin renders UNKNOWN, never a
  // fabricated metric.
  let unknownReason: string | null = null;

  onMount(async () => {
    try {
      const state: SurfaceState<TelemetrySummary> = await fetchSurfaceState<TelemetrySummary>(
        '/api/telemetry/summary',
        (payload) => payload as TelemetrySummary
      );
      if (state.kind === 'data') {
        summary = state.data;
      } else if (state.kind === 'unknown') {
        unknownReason = state.reason;
      } else {
        error = state.reason;
      }
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load telemetry summary';
    } finally {
      loading = false;
    }
  });
</script>

<div class="p-6">
  <h1 class="text-4xl font-bold mb-2">Telemetry</h1>
  {#if summary}
    <p class="text-sm text-gray-500 mb-6">
      Runtime-derived evidence for node {summary.node_id}
      · source: {summary.source} · as of {formatTimestamp(summary.timestamp)}
    </p>
  {:else}
    <p class="text-sm text-gray-500 mb-6">Runtime-derived telemetry evidence.</p>
  {/if}

  {#if loading}
    <div class="text-center py-8">
      <div class="loading loading-spinner loading-lg"></div>
      <p class="mt-4">Loading telemetry summary...</p>
    </div>
  {:else if unknownReason}
    <SurfaceUnknown
      title="Telemetry summary"
      reason={unknownReason}
      detail="Telemetry is derived from real runtime state (AL4-WP-1). If the operator origin cannot serve it, no metrics are invented here."
    />
  {:else if error}
    <div class="alert alert-error mb-6">
      <span>{error}</span>
    </div>
  {:else if summary}
    <div class="stats shadow w-full mb-6">
      <div class="stat">
        <div class="stat-title">Health</div>
        <div class="stat-value text-lg">{renderValue(summary.health_status)}</div>
      </div>
      <div class="stat">
        <div class="stat-title">Uptime</div>
        <div class="stat-value text-lg">{formatUptime(summary.uptime_seconds)}</div>
      </div>
      <div class="stat">
        <div class="stat-title">Observability Events</div>
        <div class="stat-value text-lg">{summary.observability.total_events}</div>
      </div>
      <div class="stat">
        <div class="stat-title">Executions Started</div>
        <div class="stat-value text-lg">{renderValue(summary.executions.started_total)}</div>
      </div>
      <div class="stat">
        <div class="stat-title">Executions Active</div>
        <div class="stat-value text-lg">{renderValue(summary.executions.active)}</div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 mb-6">
      <div class="card bg-base-100 shadow-md">
        <div class="card-body">
          <h2 class="card-title text-lg">Events by Type</h2>
          {#if Object.keys(summary.observability.by_event_type).length === 0}
            <p class="text-sm text-gray-500">No events recorded.</p>
          {:else}
            <table class="table table-sm">
              <thead>
                <tr><th>Event Type</th><th class="text-right">Count</th></tr>
              </thead>
              <tbody>
                {#each Object.entries(summary.observability.by_event_type) as [type, count] (type)}
                  <tr><td>{type}</td><td class="text-right">{count}</td></tr>
                {/each}
              </tbody>
            </table>
          {/if}
        </div>
      </div>

      <div class="card bg-base-100 shadow-md">
        <div class="card-body">
          <h2 class="card-title text-lg">Events by Level</h2>
          {#if Object.keys(summary.observability.by_level).length === 0}
            <p class="text-sm text-gray-500">No events recorded.</p>
          {:else}
            <table class="table table-sm">
              <thead>
                <tr><th>Level</th><th class="text-right">Count</th></tr>
              </thead>
              <tbody>
                {#each Object.entries(summary.observability.by_level) as [level, count] (level)}
                  <tr><td>{level}</td><td class="text-right">{count}</td></tr>
                {/each}
              </tbody>
            </table>
          {/if}
        </div>
      </div>

      <div class="card bg-base-100 shadow-md">
        <div class="card-body">
          <h2 class="card-title text-lg">Events by Component</h2>
          {#if Object.keys(summary.observability.by_component).length === 0}
            <p class="text-sm text-gray-500">No events recorded.</p>
          {:else}
            <table class="table table-sm">
              <thead>
                <tr><th>Component</th><th class="text-right">Count</th></tr>
              </thead>
              <tbody>
                {#each Object.entries(summary.observability.by_component) as [component, count] (component)}
                  <tr><td>{component}</td><td class="text-right">{count}</td></tr>
                {/each}
              </tbody>
            </table>
          {/if}
        </div>
      </div>
    </div>

    <div class="card bg-base-100 shadow-md mb-6">
      <div class="card-body">
        <h2 class="card-title text-lg">Observability Feed</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-sm">
          <div><span class="text-gray-500">Last event at:</span> {formatTimestamp(summary.observability.last_event_at)}</div>
          <div><span class="text-gray-500">Live feed subscribers:</span> {summary.observability.live_feed_subscribers}</div>
        </div>
      </div>
    </div>

    {#if summary.engine_telemetry && summary.engine_telemetry.present_at_origin === false}
      <!-- Engine telemetry is declared unavailable at the origin (AL4-WP-1).
           Rendered as truthful UNKNOWN with its recorded reason — not an
           error, and never substituted with synthetic metrics. -->
      <SurfaceUnknown
        title="Engine telemetry"
        reason={summary.engine_telemetry.reason}
        detail={summary.engine_telemetry.authority}
      />
    {/if}
  {/if}
</div>
