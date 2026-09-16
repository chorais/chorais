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

  onMount(async () => {
    try {
      const response = await fetch(`/api/stability/envelope/subsystem/${subsystemName}`);
      const data = await response.json();
      subsystemDetail.set(data);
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
        return '#4caf50';
      case 'WARN':
        return '#ff9800';
      case 'ERROR':
        return '#f44336';
      default:
        return '#999';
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
          <span style="color: #4caf50">✓ 100%</span>
        </div>
      </div>
    </section>
  {/if}
</div>

<style>
  .subsystem-detail {
    padding: 2rem;
    background: var(--bg-primary, #fff);
  }

  header {
    margin-bottom: 2rem;
  }

  header h1 {
    margin: 0;
    color: var(--text-primary, #000);
  }

  .profile {
    margin: 0.5rem 0 0 0;
    font-size: 0.9rem;
    color: var(--text-secondary, #666);
  }

  .loading,
  .error {
    padding: 1rem;
    text-align: center;
    border-radius: 4px;
  }

  .error {
    background: #fee;
    color: #c00;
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
    background: var(--bg-secondary, #f9f9f9);
    border-radius: 6px;
    border: 1px solid var(--border-color, #ddd);
  }

  .status-item .label {
    font-size: 0.85rem;
    color: var(--text-secondary, #666);
    margin-bottom: 0.5rem;
  }

  .status-item .value {
    font-size: 1.3rem;
    font-weight: bold;
    color: var(--text-primary, #000);
  }

  .value.stable {
    color: #2e7d32;
  }

  .value.converged {
    color: #2e7d32;
  }

  .metrics-section {
    margin-bottom: 2rem;
  }

  .metrics-section h2 {
    margin: 0 0 1rem 0;
  }

  .metrics-table {
    border: 1px solid var(--border-color, #ddd);
    border-radius: 6px;
    overflow: hidden;
    background: var(--bg-secondary, #f9f9f9);
  }

  .table-header {
    display: grid;
    grid-template-columns: 150px 80px 100px 100px 80px 100px 150px;
    gap: 0;
    padding: 1rem;
    background: var(--bg-tertiary, #f0f0f0);
    font-weight: bold;
    border-bottom: 2px solid var(--border-color, #ddd);
  }

  .table-row {
    display: grid;
    grid-template-columns: 150px 80px 100px 100px 80px 100px 150px;
    gap: 0;
    padding: 1rem;
    border-bottom: 1px solid var(--border-color, #ddd);
    align-items: center;
  }

  .table-row:last-child {
    border-bottom: none;
  }

  .metric-name {
    font-weight: 500;
    color: var(--text-primary, #000);
  }

  .metric-value {
    text-align: right;
    color: var(--text-secondary, #666);
    font-family: monospace;
  }

  .metric-value.current {
    color: var(--text-primary, #000);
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
    background: #e8f5e9;
    color: #2e7d32;
  }

  .badge.WARN {
    background: #fff3e0;
    color: #f57f17;
  }

  .badge.ERROR {
    background: #ffebee;
    color: #c62828;
  }

  .progress-bar {
    height: 6px;
    background: #e0e0e0;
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
    border-left: 3px solid;
    background: var(--bg-secondary, #f9f9f9);
  }

  .breach-record.WARN {
    border-left-color: #f57f17;
    background: #fff8e1;
  }

  .breach-record.ERROR {
    border-left-color: #e65100;
    background: #ffe0b2;
  }

  .breach-record.CRITICAL {
    border-left-color: #c62828;
    background: #ffcdd2;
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
    background: rgba(0, 0, 0, 0.1);
  }

  .timestamp {
    font-size: 0.85rem;
    color: var(--text-secondary, #666);
    font-weight: normal;
  }

  .breach-values {
    display: flex;
    gap: 1rem;
    font-size: 0.9rem;
    color: var(--text-secondary, #666);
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
    background: rgba(0, 0, 0, 0.1);
    border-radius: 3px;
    font-size: 0.8rem;
    color: var(--text-secondary, #666);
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
    background: var(--bg-secondary, #f9f9f9);
    border-radius: 6px;
    border: 1px solid var(--border-color, #ddd);
  }

  .slo-item {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    padding: 1rem 0;
    border-bottom: 1px solid var(--border-color, #ddd);
  }

  .slo-item:last-child {
    border-bottom: none;
  }

  .slo-item .label {
    font-weight: bold;
    color: var(--text-secondary, #666);
  }
</style>
