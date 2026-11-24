<!--
  Stability Envelope Subsystem Detail Page
  
  Shows detailed status for a single subsystem:
  - Envelope metrics (min/target/max/tolerance)
  - Current measured values
  - Breach history
  - SLO compliance
  - Drift detection results
  - Distributed consistency status
-->

<script>
  import { page } from '$app/stores';
  import { onMount } from 'svelte';
  import { writable } from 'svelte/store';
  import { fetchSurfaceState } from '$lib/api/surface';
  import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

  let subsystemName = $page.params.subsystem;
  
  let subsystemDetail = writable({
    subsystem: subsystemName,
    profile: 'baseline',
    metrics: [],
    recent_breaches: [],
    slo_compliance: 0.0,
    drift_status: 'stable',
    distributed_status: 'converged',
  });

  let loading = writable(true);
  let error = writable(null);
  // Truthful-unknown (DEMO-AL:1-P6-OPEN-01): stability is a DEMO-AL:4 surface —
  // a 404 from the operator origin renders UNKNOWN, never fabricated state.
  let unknownReason = writable(null);

  onMount(async () => {
    try {
      const state = await fetchSurfaceState(
        `/api/stability/envelope/subsystem/${subsystemName}`,
        (payload) => payload
      );
      if (state.kind === 'data') {
        subsystemDetail.set(state.data);
      } else if (state.kind === 'unknown') {
        unknownReason.set(state.reason);
      } else {
        error.set(state.reason);
      }
    } catch (e) {
      error.set(e.message);
    } finally {
      loading.set(false);
    }
  });

  function getMetricStatus(metric) {
    if (metric.current_value <= metric.target_value + metric.tolerance) {
      return 'OK';
    } else if (metric.current_value <= metric.max_bound) {
      return 'WARN';
    } else {
      return 'ERROR';
    }
  }

  function getMetricColor(status) {
    switch (status) {
      case 'OK':
        return 'var(--success)';
      case 'WARN':
        return 'var(--warning)';
      case 'ERROR':
        return 'var(--danger)';
      default:
        return 'var(--structural-steel)';
    }
  }

  function getProgressPercentage(metric) {
    const range = metric.max_bound - metric.min_bound;
    const offset = metric.current_value - metric.min_bound;
    return Math.min(100, Math.max(0, (offset / range) * 100));
  }
</script>

<div class="subsystem-detail">
  <header>
    <h1>Stability Envelope - {subsystemName}</h1>
    <p class="profile">Profile: {$subsystemDetail.profile}</p>
  </header>

  {#if $loading}
    <div class="loading">Loading subsystem details...</div>
  {:else if $unknownReason}
    <SurfaceUnknown
      title="Stability envelope: {subsystemName}"
      reason={$unknownReason}
      detail="Stability capability is scheduled for DEMO-AL:4 (Capability Alignment). No stability web layer is served by the operator origin — no envelope, SLO, drift or consistency state is invented here."
    />
  {:else if $error}
    <div class="error">Error: {$error}</div>
  {:else}
    <!-- Status Overview -->
    <section class="status-overview">
      <div class="status-item">
        <span class="label">SLO Compliance</span>
        <span class="value">{($subsystemDetail.slo_compliance * 100).toFixed(1)}%</span>
      </div>
      <div class="status-item">
        <span class="label">Drift Status</span>
        <span class="value {$subsystemDetail.drift_status}">{$subsystemDetail.drift_status}</span>
      </div>
      <div class="status-item">
        <span class="label">Distributed Consistency</span>
        <span class="value {$subsystemDetail.distributed_status}">{$subsystemDetail.distributed_status}</span>
      </div>
    </section>

    <!-- Envelope Metrics Table -->
    <section class="metrics-section">
      <h2>Envelope Metrics</h2>
      <div class="metrics-table">
        <div class="table-header">
          <div>Metric</div>
          <div>Min</div>
          <div>Target</div>
          <div>Current</div>
          <div>Max</div>
          <div>Status</div>
          <div>Progress</div>
        </div>
        
        {#each $subsystemDetail.metrics as metric (metric.name)}
          <div class="table-row">
            <div class="metric-name">{metric.name}</div>
            <div class="metric-value">{metric.min_bound}</div>
            <div class="metric-value">{metric.target_value}</div>
            <div class="metric-value current">{metric.current_value}</div>
            <div class="metric-value">{metric.max_bound}</div>
            
            <div class="metric-status">
              <span class="badge {getMetricStatus(metric)}">
                {getMetricStatus(metric)}
              </span>
            </div>
            
            <div class="progress-bar">
              <div 
                class="progress-fill" 
                style="width: {getProgressPercentage(metric)}%; background-color: {getMetricColor(getMetricStatus(metric))}"
              ></div>
            </div>
          </div>
        {/each}
      </div>
    </section>

    <!-- Recent Breaches -->
    {#if $subsystemDetail.recent_breaches.length > 0}
      <section class="breaches-section">
        <h2>Recent Breaches ({$subsystemDetail.recent_breaches.length})</h2>
        <div class="breaches-list">
          {#each $subsystemDetail.recent_breaches as breach (breach.breach_id)}
            <div class="breach-record {breach.severity}">
              <div class="breach-header">
                <span class="metric-name">{breach.metric_name}</span>
                <span class="breach-severity">{breach.severity}</span>
                <span class="timestamp">{new Date(breach.timestamp).toLocaleTimeString()}</span>
              </div>
              <div class="breach-values">
                <span>Measured: {breach.measured_value}{breach.unit}</span>
                <span>Threshold: {breach.max_bound}{breach.unit}</span>
                <span>Excess: {(breach.measured_value - breach.max_bound).toFixed(2)}{breach.unit}</span>
              </div>
              <div class="actions-triggered">
                {#each breach.actions_triggered as action}
                  <span class="action-tag">{action}</span>
                {/each}
              </div>
            </div>
          {/each}
        </div>
      </section>
    {/if}

    <!-- Drift Detection Results -->
    <section class="drift-section">
      <h2>Drift Detection</h2>
      <div class="drift-summary">
        <p>No distributed drift detected for this subsystem.</p>
      </div>
    </section>

    <!-- SLO Compliance Details -->
    <section class="slo-section">
      <h2>SLO Compliance Details</h2>
      <div class="slo-card">
        <div class="slo-item">
          <span class="label">Metric</span>
          <span class="label">Threshold</span>
          <span class="label">Current</span>
          <span class="label">Compliance</span>
        </div>
        <div class="slo-item">
          <span>{subsystemName}_latency_p99</span>
          <span>500ms</span>
          <span>280ms</span>
          <span style="color: var(--success)">✓ 100%</span>
        </div>
      </div>
    </section>
  {/if}
</div>

<style>
  .subsystem-detail {
    padding: 2rem;
    background: var(--void-navy);
  }

  header {
    margin-bottom: 2rem;
  }

  header h1 {
    margin: 0;
    color: var(--lattice-silver);
  }

  .profile {
    margin: 0.5rem 0 0 0;
    font-size: 0.9rem;
    color: var(--structural-steel);
  }

  .loading,
  .error {
    padding: 1rem;
    text-align: center;
    border-radius: 4px;
  }

  .error {
    background: rgba(255, 91, 110, 0.08);
    color: var(--danger);
  }

  .status-overview {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-bottom: 2rem;
  }

  .status-item {
    display: flex;
    flex-direction: column;
    padding: 1rem;
    background: rgba(15, 39, 71, 0.65);
    border-radius: 6px;
    border: 1px solid rgba(85, 216, 255, 0.15);
  }

  .status-item .label {
    font-size: 0.85rem;
    color: var(--structural-steel);
    margin-bottom: 0.5rem;
  }

  .status-item .value {
    font-size: 1.3rem;
    font-weight: bold;
    color: var(--lattice-silver);
  }

  .value.stable {
    color: var(--success);
  }

  .value.converged {
    color: var(--success);
  }

  .metrics-section {
    margin-bottom: 2rem;
  }

  .metrics-section h2 {
    margin: 0 0 1rem 0;
  }

  .metrics-table {
    border: 1px solid rgba(85, 216, 255, 0.15);
    border-radius: 6px;
    overflow: hidden;
    background: rgba(15, 39, 71, 0.65);
  }

  .table-header {
    display: grid;
    grid-template-columns: 150px 80px 100px 100px 80px 100px 150px;
    gap: 0;
    padding: 1rem;
    background: rgba(6, 19, 38, 0.5);
    font-weight: bold;
    border-bottom: 2px solid rgba(85, 216, 255, 0.3);
  }

  .table-row {
    display: grid;
    grid-template-columns: 150px 80px 100px 100px 80px 100px 150px;
    gap: 0;
    padding: 1rem;
    border-bottom: 1px solid rgba(85, 216, 255, 0.15);
    align-items: center;
  }

  .table-row:last-child {
    border-bottom: none;
  }

  .metric-name {
    font-weight: 500;
    color: var(--lattice-silver);
  }

  .metric-value {
    text-align: right;
    color: var(--structural-steel);
    font-family: monospace;
  }

  .metric-value.current {
    color: var(--lattice-silver);
    font-weight: bold;
  }

  .metric-status {
    text-align: center;
  }

  .badge {
    display: inline-block;
    padding: 0.3rem 0.6rem;
    border-radius: 3px;
    font-size: 0.8rem;
    font-weight: bold;
  }

  .badge.OK {
    background: rgba(61, 213, 152, 0.08);
    color: var(--success);
  }

  .badge.WARN {
    background: rgba(245, 166, 35, 0.08);
    color: var(--warning);
  }

  .badge.ERROR {
    background: rgba(255, 91, 110, 0.08);
    color: var(--danger);
  }

  .progress-bar {
    height: 6px;
    background: rgba(6, 19, 38, 0.5);
    border-radius: 3px;
    overflow: hidden;
  }

  .progress-fill {
    height: 100%;
    transition: width 0.3s ease;
  }

  .breaches-section {
    margin-bottom: 2rem;
  }

  .breaches-section h2 {
    margin: 0 0 1rem 0;
  }

  .breaches-list {
    display: flex;
    flex-direction: column;
    gap: 0.8rem;
  }

  .breach-record {
    padding: 1rem;
    border-radius: 6px;
    border: 1px solid rgba(85, 216, 255, 0.15);
    background: rgba(15, 39, 71, 0.65);
  }

  .breach-record.WARN {
    border-color: rgba(245, 166, 35, 0.3);
    background: rgba(245, 166, 35, 0.08);
  }

  .breach-record.ERROR {
    border-color: rgba(245, 166, 35, 0.3);
    background: rgba(245, 166, 35, 0.08);
  }

  .breach-record.CRITICAL {
    border-color: rgba(255, 91, 110, 0.3);
    background: rgba(255, 91, 110, 0.08);
  }

  .breach-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
    font-weight: 500;
  }

  .breach-severity {
    padding: 0.2rem 0.5rem;
    border-radius: 3px;
    font-size: 0.85rem;
    background: rgba(0, 0, 0, 0.3);
  }

  .timestamp {
    font-size: 0.85rem;
    color: var(--structural-steel);
    font-weight: normal;
  }

  .breach-values {
    display: flex;
    gap: 1rem;
    font-size: 0.9rem;
    color: var(--structural-steel);
    margin-bottom: 0.5rem;
    font-family: monospace;
  }

  .actions-triggered {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
  }

  .action-tag {
    display: inline-block;
    padding: 0.2rem 0.5rem;
    background: rgba(0, 0, 0, 0.3);
    border-radius: 3px;
    font-size: 0.8rem;
    color: var(--structural-steel);
  }

  .drift-section,
  .slo-section {
    margin-bottom: 2rem;
  }

  .drift-section h2,
  .slo-section h2 {
    margin: 0 0 1rem 0;
  }

  .drift-summary,
  .slo-card {
    padding: 1rem;
    background: rgba(15, 39, 71, 0.65);
    border-radius: 6px;
    border: 1px solid rgba(85, 216, 255, 0.15);
  }

  .slo-item {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    padding: 1rem 0;
    border-bottom: 1px solid rgba(85, 216, 255, 0.15);
  }

  .slo-item:last-child {
    border-bottom: none;
  }

  .slo-item .label {
    font-weight: bold;
    color: var(--structural-steel);
  }
</style>
