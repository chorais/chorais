<!--
  Stability Envelope Dashboard - Main Page
  
  Displays real-time stability envelope status across all subsystems:
  - Envelope breach status (OK/WARN/ERROR/CRITICAL)
  - Per-subsystem compliance
  - Recent breaches
  - SLO compliance rate
  - Distributed consistency status
-->

<script>
  import { onMount } from 'svelte';
  import { writable } from 'svelte/store';

  let envelopeStatus = writable({
    timestamp: '',
    overall_health: 'OK',
    subsystems: [],
    recent_breaches: [],
    slo_compliance: 0.0,
    distributed_consistent: true,
  });

  let loading = writable(true);
  let error = writable(null);

  onMount(async () => {
    try {
      const response = await fetch('/api/stability/envelope/status');
      const data = await response.json();
      envelopeStatus.set(data);
    } catch (e) {
      error.set(e.message);
    } finally {
      loading.set(false);
    }
  });

  function getSeverityColor(severity) {
    switch (severity) {
      case 'OK':
        return 'green';
      case 'INFO':
        return 'blue';
      case 'WARN':
        return 'yellow';
      case 'ERROR':
        return 'orange';
      case 'CRITICAL':
        return 'red';
      default:
        return 'gray';
    }
  }

  function getHealthIcon(health) {
    switch (health) {
      case 'OK':
        return '✓';
      case 'WARN':
        return '⚠';
      case 'ERROR':
        return '✗';
      case 'CRITICAL':
        return '❌';
      default:
        return '?';
    }
  }
</script>

<div class="envelope-dashboard">
  <header>
    <h1>Stability Envelope Monitor</h1>
    <p class="timestamp">{$envelopeStatus.timestamp}</p>
  </header>

  {#if $loading}
    <div class="loading">Loading envelope status...</div>
  {:else if $error}
    <div class="error">Error: {$error}</div>
  {:else}
    <!-- Overall Health -->
    <section class="health-card">
      <div class="health-indicator {$envelopeStatus.overall_health}">
        <span class="icon">{getHealthIcon($envelopeStatus.overall_health)}</span>
        <span class="status">{$envelopeStatus.overall_health}</span>
      </div>
      
      <div class="metrics">
        <div class="metric">
          <span class="label">SLO Compliance</span>
          <span class="value">{($envelopeStatus.slo_compliance * 100).toFixed(1)}%</span>
        </div>
        <div class="metric">
          <span class="label">Distributed Consistent</span>
          <span class="value">{$envelopeStatus.distributed_consistent ? 'Yes' : 'No'}</span>
        </div>
      </div>
    </section>

    <!-- Subsystems Grid -->
    <section class="subsystems">
      <h2>Subsystem Status</h2>
      <div class="subsystem-grid">
        {#each $envelopeStatus.subsystems as subsystem (subsystem.name)}
          <div class="subsystem-card {subsystem.status}">
            <h3>{subsystem.name}</h3>
            <div class="status-badge">{subsystem.status}</div>
            <div class="metrics-mini">
              <div>Metrics OK: {subsystem.metrics_ok}</div>
              <div>Breaches: {subsystem.metrics_error + subsystem.metrics_critical}</div>
              <div>Latency: {subsystem.avg_latency}ms</div>
            </div>
            <a href="/stability/envelope/{subsystem.name}">View Details →</a>
          </div>
        {/each}
      </div>
    </section>

    <!-- Recent Breaches -->
    {#if $envelopeStatus.recent_breaches.length > 0}
      <section class="recent-breaches">
        <h2>Recent Breaches</h2>
        <div class="breach-list">
          {#each $envelopeStatus.recent_breaches as breach (breach.breach_id)}
            <div class="breach-item {breach.severity}">
              <div class="breach-header">
                <span class="subsystem">{breach.subsystem}</span>
                <span class="metric">{breach.metric_name}</span>
                <span class="severity" style="color: {getSeverityColor(breach.severity)}">
                  {breach.severity}
                </span>
              </div>
              <div class="breach-details">
                <span>Measured: {breach.measured_value}{breach.unit}</span>
                <span>Max: {breach.max_bound}{breach.unit}</span>
                <span class="timestamp">{breach.timestamp}</span>
              </div>
            </div>
          {/each}
        </div>
      </section>
    {/if}
  {/if}
</div>

<style>
  .envelope-dashboard {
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

  .timestamp {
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

  .health-card {
    display: flex;
    gap: 2rem;
    padding: 1.5rem;
    background: var(--bg-secondary, #f9f9f9);
    border-radius: 8px;
    margin-bottom: 2rem;
    border: 2px solid var(--border-color, #ddd);
  }

  .health-indicator {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-width: 100px;
    padding: 1rem;
    border-radius: 8px;
    font-weight: bold;
  }

  .health-indicator.OK {
    background: #e8f5e9;
    color: #2e7d32;
  }

  .health-indicator.WARN {
    background: #fff3e0;
    color: #f57f17;
  }

  .health-indicator.ERROR {
    background: #ffe0b2;
    color: #e65100;
  }

  .health-indicator.CRITICAL {
    background: #ffebee;
    color: #c62828;
  }

  .health-indicator .icon {
    font-size: 2rem;
  }

  .health-indicator .status {
    font-size: 1.2rem;
    margin-top: 0.5rem;
  }

  .metrics {
    display: flex;
    gap: 2rem;
    flex: 1;
  }

  .metric {
    display: flex;
    flex-direction: column;
  }

  .metric .label {
    font-size: 0.9rem;
    color: var(--text-secondary, #666);
    margin-bottom: 0.3rem;
  }

  .metric .value {
    font-size: 1.5rem;
    font-weight: bold;
    color: var(--text-primary, #000);
  }

  .subsystems {
    margin-bottom: 2rem;
  }

  .subsystems h2 {
    margin: 0 0 1rem 0;
    color: var(--text-primary, #000);
  }

  .subsystem-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 1rem;
  }

  .subsystem-card {
    padding: 1.5rem;
    border-radius: 8px;
    border: 1px solid var(--border-color, #ddd);
    background: var(--bg-secondary, #f9f9f9);
    transition: all 0.2s;
  }

  .subsystem-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  }

  .subsystem-card h3 {
    margin: 0 0 1rem 0;
    color: var(--text-primary, #000);
  }

  .subsystem-card.OK {
    border-left: 4px solid #2e7d32;
  }

  .subsystem-card.WARN {
    border-left: 4px solid #f57f17;
  }

  .subsystem-card.ERROR {
    border-left: 4px solid #e65100;
  }

  .subsystem-card.CRITICAL {
    border-left: 4px solid #c62828;
  }

  .status-badge {
    display: inline-block;
    padding: 0.3rem 0.8rem;
    border-radius: 12px;
    font-size: 0.85rem;
    font-weight: bold;
    margin-bottom: 0.8rem;
  }

  .metrics-mini {
    font-size: 0.9rem;
    color: var(--text-secondary, #666);
    margin-bottom: 1rem;
    line-height: 1.6;
  }

  .subsystem-card a {
    color: var(--accent-color, #1976d2);
    text-decoration: none;
    font-size: 0.9rem;
    font-weight: 500;
  }

  .subsystem-card a:hover {
    text-decoration: underline;
  }

  .recent-breaches {
    margin-bottom: 2rem;
  }

  .recent-breaches h2 {
    margin: 0 0 1rem 0;
    color: var(--text-primary, #000);
  }

  .breach-list {
    display: flex;
    flex-direction: column;
    gap: 0.8rem;
  }

  .breach-item {
    padding: 1rem;
    border-radius: 6px;
    border-left: 3px solid;
    background: var(--bg-secondary, #f9f9f9);
  }

  .breach-item.WARN {
    border-left-color: #f57f17;
    background: #fff8e1;
  }

  .breach-item.ERROR {
    border-left-color: #e65100;
    background: #ffe0b2;
  }

  .breach-item.CRITICAL {
    border-left-color: #c62828;
    background: #ffcdd2;
  }

  .breach-header {
    display: flex;
    gap: 1rem;
    margin-bottom: 0.5rem;
    font-weight: 500;
  }

  .breach-header .subsystem {
    color: var(--text-primary, #000);
  }

  .breach-header .metric {
    color: var(--text-secondary, #666);
    font-weight: normal;
  }

  .breach-details {
    display: flex;
    gap: 1.5rem;
    font-size: 0.9rem;
    color: var(--text-secondary, #666);
  }

  .timestamp {
    font-size: 0.8rem;
  }
</style>
