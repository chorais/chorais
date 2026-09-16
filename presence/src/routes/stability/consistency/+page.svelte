<script lang="ts">
	import { onMount } from 'svelte';

	interface PartitionStatus {
		partition_id: string;
		node_count: number;
		consistency_score: float;
		status: 'healthy' | 'degraded' | 'failed';
		last_check: string;
		violations: number;
	}

	interface ConsistencyEvent {
		timestamp: string;
		subsystem: string;
		is_consistent: boolean;
		severity: 'info' | 'warn' | 'error' | 'critical';
		violation_reason: string;
	}

	interface DistributedConsistencyDashboard {
		cluster_status: 'healthy' | 'degraded' | 'critical';
		global_consistency_score: float;
		total_violations: number;
		partitions: PartitionStatus[];
		recent_events: ConsistencyEvent[];
		statistics: {
			by_severity: Record<string, number>;
			by_subsystem: Record<string, number>;
		};
	}

	let dashboard: DistributedConsistencyDashboard | null = null;
	let loading = true;
	let error: string | null = null;

	const statusColors = {
		healthy: 'text-green-600 bg-green-50',
		degraded: 'text-yellow-600 bg-yellow-50',
		failed: 'text-red-600 bg-red-50',
		critical: 'text-red-600 bg-red-50',
	};

	const severityColors = {
		info: 'text-blue-600 bg-blue-50',
		warn: 'text-yellow-600 bg-yellow-50',
		error: 'text-orange-600 bg-orange-50',
		critical: 'text-red-600 bg-red-50',
	};

	const severityIcons = {
		info: 'ℹ️',
		warn: '⚠️',
		error: '❌',
		critical: '🔴',
	};

	async function loadDashboard() {
		try {
			loading = true;
			const response = await fetch('/api/stability/distributed-consistency');
			if (response.ok) {
				dashboard = await response.json();
			} else {
				error = 'Failed to load consistency dashboard';
			}
		} catch (e) {
			error = `Error: ${e}`;
		} finally {
			loading = false;
		}
	}

	onMount(() => {
		loadDashboard();
		const interval = setInterval(loadDashboard, 5000); // Refresh every 5 seconds
		return () => clearInterval(interval);
	});

	function formatTime(iso: string): string {
		const date = new Date(iso);
		return date.toLocaleTimeString();
	}

	function getClusterIcon(status: string): string {
		switch (status) {
			case 'healthy':
				return '✅';
			case 'degraded':
				return '⚠️';
			case 'critical':
				return '❌';
			default:
				return '❓';
		}
	}
</script>

<div class="consistency-dashboard">
	<div class="header">
		<h1>Distributed Consistency Dashboard</h1>
		<button on:click={loadDashboard} class="refresh-btn">↻ Refresh</button>
	</div>

	{#if loading}
		<div class="loading">Loading consistency data...</div>
	{:else if error}
		<div class="error">{error}</div>
	{:else if dashboard}
		<!-- Overall Status Card -->
		<div class="status-card">
			<div class="status-indicator {statusColors[dashboard.cluster_status]}">
				<div class="icon">{getClusterIcon(dashboard.cluster_status)}</div>
				<div class="details">
					<div class="title">Cluster Consistency</div>
					<div class="value">{(dashboard.global_consistency_score * 100).toFixed(1)}%</div>
					<div class="status">{dashboard.cluster_status.toUpperCase()}</div>
				</div>
			</div>

			<div class="stats">
				<div class="stat">
					<div class="label">Total Violations</div>
					<div class="value">{dashboard.total_violations}</div>
				</div>
				<div class="stat">
					<div class="label">Partitions</div>
					<div class="value">{dashboard.partitions.length}</div>
				</div>
			</div>
		</div>

		<!-- Severity Distribution -->
		<div class="severity-grid">
			<div class="severity-card info">
				<div class="label">Info</div>
				<div class="count">{dashboard.statistics.by_severity.info || 0}</div>
			</div>
			<div class="severity-card warn">
				<div class="label">Warnings</div>
				<div class="count">{dashboard.statistics.by_severity.warn || 0}</div>
			</div>
			<div class="severity-card error">
				<div class="label">Errors</div>
				<div class="count">{dashboard.statistics.by_severity.error || 0}</div>
			</div>
			<div class="severity-card critical">
				<div class="label">Critical</div>
				<div class="count">{dashboard.statistics.by_severity.critical || 0}</div>
			</div>
		</div>

		<!-- Partition Status Grid -->
		<div class="partitions-section">
			<h2>Partition Status</h2>
			<div class="partitions-grid">
				{#each dashboard.partitions as partition}
					<div class="partition-card {statusColors[partition.status]}">
						<div class="partition-header">
							<div class="partition-name">{partition.partition_id}</div>
							<div class="partition-status">{partition.status.toUpperCase()}</div>
						</div>
						<div class="partition-body">
							<div class="stat">
								<span class="label">Nodes:</span>
								<span class="value">{partition.node_count}</span>
							</div>
							<div class="stat">
								<span class="label">Score:</span>
								<span class="value">{(partition.consistency_score * 100).toFixed(1)}%</span>
							</div>
							<div class="stat">
								<span class="label">Violations:</span>
								<span class="value">{partition.violations}</span>
							</div>
							<div class="stat">
								<span class="label">Last Check:</span>
								<span class="value">{formatTime(partition.last_check)}</span>
							</div>
						</div>
					</div>
				{/each}
			</div>
		</div>

		<!-- Recent Events -->
		<div class="events-section">
			<h2>Recent Consistency Events</h2>
			<div class="events-list">
				{#each dashboard.recent_events.slice(0, 20) as event}
					<div class="event-item {severityColors[event.severity]}">
						<div class="event-header">
							<span class="icon">{severityIcons[event.severity]}</span>
							<span class="subsystem">{event.subsystem}</span>
							<span class="timestamp">{formatTime(event.timestamp)}</span>
						</div>
						<div class="event-body">
							<div class="status-badge">
								{event.is_consistent ? '✅ Consistent' : '❌ Inconsistent'}
							</div>
							{#if event.violation_reason}
								<div class="violation-reason">{event.violation_reason}</div>
							{/if}
						</div>
					</div>
				{/each}
			</div>
		</div>

		<!-- Subsystem Summary -->
		<div class="subsystem-summary">
			<h2>Subsystem Summary</h2>
			<div class="subsystem-grid">
				{#each Object.entries(dashboard.statistics.by_subsystem) as [subsystem, violations]}
					<div class="subsystem-card">
						<div class="subsystem-name">{subsystem}</div>
						<div class="violation-count">{violations}</div>
						<div class="subsystem-label">Violations</div>
					</div>
				{/each}
			</div>
		</div>
	{/if}
</div>

<style>
	.consistency-dashboard {
		padding: 20px;
		font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu,
			Cantarell, sans-serif;
		max-width: 1400px;
		margin: 0 auto;
	}

	.header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 20px;
		border-bottom: 2px solid #e0e0e0;
		padding-bottom: 10px;
	}

	.header h1 {
		margin: 0;
		color: #333;
		font-size: 28px;
	}

	.refresh-btn {
		padding: 8px 16px;
		background: #0066cc;
		color: white;
		border: none;
		border-radius: 4px;
		cursor: pointer;
		font-weight: 500;
	}

	.refresh-btn:hover {
		background: #0052a3;
	}

	.loading,
	.error {
		padding: 20px;
		border-radius: 8px;
		text-align: center;
		font-size: 16px;
	}

	.loading {
		background: #f0f0f0;
		color: #666;
	}

	.error {
		background: #fee;
		color: #c00;
	}

	.status-card {
		background: white;
		border-radius: 8px;
		padding: 20px;
		margin-bottom: 20px;
		box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 20px;
		align-items: center;
	}

	.status-indicator {
		border-radius: 8px;
		padding: 20px;
		display: flex;
		align-items: center;
		gap: 15px;
	}

	.status-indicator .icon {
		font-size: 40px;
	}

	.status-indicator .details {
		flex: 1;
	}

	.status-indicator .title {
		font-size: 14px;
		font-weight: 500;
		margin-bottom: 5px;
	}

	.status-indicator .value {
		font-size: 28px;
		font-weight: bold;
		margin-bottom: 5px;
	}

	.status-indicator .status {
		font-size: 12px;
		font-weight: 600;
	}

	.stats {
		display: grid;
		grid-template-columns: repeat(2, 1fr);
		gap: 15px;
	}

	.stat {
		text-align: center;
		padding: 15px;
		background: #f9f9f9;
		border-radius: 6px;
	}

	.stat .label {
		font-size: 12px;
		color: #666;
		margin-bottom: 8px;
		display: block;
	}

	.stat .value {
		font-size: 24px;
		font-weight: bold;
		color: #333;
	}

	.severity-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
		gap: 15px;
		margin-bottom: 20px;
	}

	.severity-card {
		border-radius: 8px;
		padding: 20px;
		text-align: center;
		color: white;
	}

	.severity-card.info {
		background: #0066cc;
	}

	.severity-card.warn {
		background: #ff9900;
	}

	.severity-card.error {
		background: #ff6600;
	}

	.severity-card.critical {
		background: #cc0000;
	}

	.severity-card .label {
		font-size: 12px;
		margin-bottom: 8px;
		opacity: 0.9;
	}

	.severity-card .count {
		font-size: 32px;
		font-weight: bold;
	}

	.partitions-section,
	.events-section,
	.subsystem-summary {
		margin-bottom: 30px;
	}

	.partitions-section h2,
	.events-section h2,
	.subsystem-summary h2 {
		margin: 0 0 15px 0;
		color: #333;
		font-size: 18px;
		border-bottom: 2px solid #e0e0e0;
		padding-bottom: 10px;
	}

	.partitions-grid {
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
		gap: 15px;
	}

	.partition-card {
		border-radius: 8px;
		padding: 15px;
		border-left: 4px solid currentColor;
	}

	.partition-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 12px;
		font-weight: 600;
		font-size: 14px;
	}

	.partition-body .stat {
		display: flex;
		justify-content: space-between;
		padding: 8px 0;
		font-size: 13px;
		border-bottom: 1px solid rgba(0, 0, 0, 0.05);
	}

	.partition-body .stat:last-child {
		border-bottom: none;
	}

	.events-list {
		display: grid;
		gap: 10px;
	}

	.event-item {
		border-radius: 6px;
		padding: 12px;
		border-left: 4px solid currentColor;
	}

	.event-header {
		display: flex;
		gap: 10px;
		align-items: center;
		font-weight: 600;
		font-size: 14px;
		margin-bottom: 8px;
	}

	.event-header .icon {
		font-size: 16px;
	}

	.event-header .timestamp {
		margin-left: auto;
		font-size: 12px;
		opacity: 0.8;
		font-weight: normal;
	}

	.event-body {
		font-size: 13px;
	}

	.status-badge {
		display: inline-block;
		padding: 4px 8px;
		background: rgba(0, 0, 0, 0.1);
		border-radius: 3px;
		font-weight: 600;
		margin-bottom: 8px;
	}

	.violation-reason {
		margin-top: 6px;
		font-style: italic;
		opacity: 0.9;
	}

	.subsystem-grid {
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
		gap: 12px;
	}

	.subsystem-card {
		background: white;
		border-radius: 8px;
		padding: 15px;
		text-align: center;
		border: 1px solid #e0e0e0;
	}

	.subsystem-name {
		font-weight: 600;
		font-size: 14px;
		margin-bottom: 10px;
		color: #333;
		text-transform: capitalize;
	}

	.violation-count {
		font-size: 28px;
		font-weight: bold;
		color: #0066cc;
		margin-bottom: 5px;
	}

	.subsystem-label {
		font-size: 12px;
		color: #666;
	}
</style>
