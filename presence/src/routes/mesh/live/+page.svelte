<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getMeshLiveTelemetryClient, type TelemetryEvent } from '$lib/live/mesh_ws';
  import type { SubscriptionRequest } from '$lib/live/mesh_ws';

  let client = getMeshLiveTelemetryClient();
  let isConnected = false;
  let isReconnecting = false;
  let events: TelemetryEvent[] = [];

  let selectedNodeFilter = '';
  let selectedSubsystemFilter = '';
  let selectedSeverityFilter = 'info';

  const subsystems = [
    'health',
    'governance',
    'security',
    'routing',
    'certification',
    'fastlane',
    'provenance',
    'performance',
  ];

  const severities = ['info', 'warning', 'critical'];

  onMount(async () => {
    // Subscribe to connection status
    client.getConnectedStore().subscribe((value) => {
      isConnected = value;
    });

    client.getReconnectingStore().subscribe((value) => {
      isReconnecting = value;
    });

    // Subscribe to events
    client.getEventsStore().subscribe((value) => {
      events = value;
    });

    // Connect
    try {
      await client.connect();

      // Subscribe to all telemetry
      const req: SubscriptionRequest = {
        action: 'subscribe',
        subscription_id: 'live_dashboard_1',
        subscription_type: 'all_events',
      };
      client.subscribe(req);
    } catch (e) {
      console.error('Failed to connect:', e);
    }
  });

  onDestroy(() => {
    client.disconnect();
  });

  function getSeverityClass(severity: string): string {
    switch (severity) {
      case 'critical':
        return 'text-error';
      case 'warning':
        return 'text-warning';
      default:
        return 'text-info';
    }
  }

  function getSeverityBadgeClass(severity: string): string {
    switch (severity) {
      case 'critical':
        return 'badge-error';
      case 'warning':
        return 'badge-warning';
      default:
        return 'badge-info';
    }
  }

  function formatTimestamp(ts: string): string {
    const date = new Date(ts);
    return date.toLocaleTimeString();
  }

  function formatDuration(ms: number): string {
    if (ms < 1000) return `${ms.toFixed(1)}ms`;
    if (ms < 60000) return `${(ms / 1000).toFixed(1)}s`;
    return `${(ms / 60000).toFixed(1)}m`;
  }

  function getEventDescription(event: TelemetryEvent): string {
    const type = event.event_type;

    if (type === 'node_health_changed') {
      return `Health: ${event.old_health} → ${event.new_health}`;
    } else if (type === 'node_posture_changed') {
      return `Posture: ${event.old_posture} → ${event.new_posture}`;
    } else if (type === 'node_trust_rank_changed') {
      return `Trust: ${event.old_rank} → ${event.new_rank}`;
    } else if (type === 'node_latency_sample') {
      return `Latency: ${event.latency_ms.toFixed(1)}ms`;
    } else if (type === 'node_throughput_sample') {
      return `Throughput: ${event.throughput_ops.toFixed(0)} ops/s`;
    } else if (type === 'node_error_rate_changed') {
      return `Error Rate: ${(event.new_error_rate * 100).toFixed(2)}%`;
    } else if (type === 'routing_plan_generated') {
      return `Routing Plan: ${event.plan_size}B in ${event.generation_time_ms.toFixed(1)}ms`;
    } else if (type === 'routing_latency_spike') {
      return `Latency Spike: ${event.spike_ms.toFixed(1)}ms (${event.spike_ratio.toFixed(1)}x)`;
    } else if (type === 'fastlane_envelope_serialized') {
      return `Envelope: ${event.envelope_size_bytes}B in ${event.serialization_time_us.toFixed(1)}µs`;
    } else if (type === 'provenance_event_generated') {
      return `Provenance: ${event.event_count} events @ ${event.generation_rate_eps.toFixed(0)} eps`;
    } else if (type === 'fastlane_cert_validation') {
      return `Cert Validation: ${event.is_valid ? '✓' : '✗'} (${event.validation_time_ms.toFixed(1)}ms)`;
    } else {
      return type;
    }
  }

  function applyFilters() {
    return events.filter((event) => {
      if (selectedNodeFilter && event.node_id !== selectedNodeFilter) {
        return false;
      }
      if (selectedSubsystemFilter && event.subsystem !== selectedSubsystemFilter) {
        return false;
      }
      const severityOrder = { info: 0, warning: 1, critical: 2 };
      if (
        severityOrder[event.severity as keyof typeof severityOrder] <
        severityOrder[selectedSeverityFilter as keyof typeof severityOrder]
      ) {
        return false;
      }
      return true;
    });
  }

  function clearEvents() {
    client.clearEvents();
    events = [];
  }

  function resubscribe() {
    const req: SubscriptionRequest = {
      action: 'subscribe',
      subscription_id: 'live_dashboard_1',
      subscription_type: 'all_events',
    };
    client.subscribe(req);
  }

  $: filteredEvents = applyFilters();
</script>

<div class="container mx-auto p-4">
  <h1 class="text-3xl font-bold mb-4">Live Mesh Telemetry</h1>

  <!-- Status Cards -->
  <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
    <div class="card bg-base-100 shadow-md">
      <div class="card-body">
        <h2 class="card-title">Connection Status</h2>
        <div class="flex items-center gap-2">
          <div class={`badge ${isConnected ? 'badge-success' : 'badge-error'}`}>
            {isConnected ? 'Connected' : 'Disconnected'}
          </div>
          {#if isReconnecting}
            <div class="badge badge-warning">Reconnecting...</div>
          {/if}
        </div>
      </div>
    </div>

    <div class="card bg-base-100 shadow-md">
      <div class="card-body">
        <h2 class="card-title">Events</h2>
        <p>{filteredEvents.length} / {events.length} events</p>
      </div>
    </div>
  </div>

  <!-- Filters -->
  <div class="card bg-base-100 shadow-md mb-4">
    <div class="card-body">
      <h2 class="card-title mb-4">Filters</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div>
          <label for="node-filter" class="label">
            <span class="label-text">Node</span>
          </label>
          <input
            id="node-filter"
            type="text"
            placeholder="Filter by node ID"
            class="input input-bordered w-full"
            bind:value={selectedNodeFilter}
          />
        </div>

        <div>
          <label for="subsystem-filter" class="label">
            <span class="label-text">Subsystem</span>
          </label>
          <select id="subsystem-filter" class="select select-bordered w-full" bind:value={selectedSubsystemFilter}>
            <option value="">All Subsystems</option>
            {#each subsystems as sub}
              <option value={sub}>{sub}</option>
            {/each}
          </select>
        </div>

        <div>
          <label for="severity-filter" class="label">
            <span class="label-text">Min Severity</span>
          </label>
          <select id="severity-filter" class="select select-bordered w-full" bind:value={selectedSeverityFilter}>
            {#each severities as sev}
              <option value={sev}>{sev}</option>
            {/each}
          </select>
        </div>
      </div>
    </div>
  </div>

  <!-- Action Buttons -->
  <div class="flex gap-2 mb-4">
    <button class="btn btn-sm btn-primary" on:click={resubscribe}>Resubscribe</button>
    <button class="btn btn-sm btn-warning" on:click={clearEvents}>Clear Events</button>
  </div>

  <!-- Events List -->
  <div class="card bg-base-100 shadow-md">
    <div class="card-body">
      <h2 class="card-title mb-4">Live Events</h2>
      {#if filteredEvents.length === 0}
        <p class="text-center text-gray-500">No events yet...</p>
      {:else}
        <div class="overflow-x-auto">
          <table class="table table-sm">
            <thead>
              <tr>
                <th>Time</th>
                <th>Node</th>
                <th>Subsystem</th>
                <th>Severity</th>
                <th>Event</th>
                <th>Description</th>
              </tr>
            </thead>
            <tbody>
              {#each filteredEvents as event (event.event_id)}
                <tr class="hover">
                  <td class="text-xs">{formatTimestamp(event.timestamp_utc)}</td>
                  <td>
                    <a href="/mesh/{event.node_id}" class="link link-primary text-sm">
                      {event.node_id}
                    </a>
                  </td>
                  <td class="text-sm">{event.subsystem}</td>
                  <td>
                    <div class={`badge ${getSeverityBadgeClass(event.severity)}`}>
                      {event.severity}
                    </div>
                  </td>
                  <td class="text-xs">{event.event_type}</td>
                  <td class={`text-sm ${getSeverityClass(event.severity)}`}>
                    {getEventDescription(event)}
                  </td>
                </tr>
              {/each}
            </tbody>
          </table>
        </div>
      {/if}
    </div>
  </div>
</div>

<style>
  :global(body) {
  }
</style>
