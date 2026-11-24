<script lang="ts">
	import { onMount } from 'svelte';
	import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
	
	interface DriftStat {
		severity: 'critical' | 'error' | 'warning' | 'info';
		count: number;
		percentage: number;
	}
	
	interface DriftDetector {
		name: string;
		subsystem: string;
		status: 'healthy' | 'degraded' | 'failed';
		total_detections: number;
		last_detection: string | null;
		critical_count: number;
	}
	
	interface RecentDrift {
		drift_id: string;
		timestamp: string;
		subsystem: string;
		metric_name: string;
		severity: 'critical' | 'error' | 'warning' | 'info';
		drift_type: string;
		self_healing: boolean;
	}
	
	interface DriftDashboardData {
		report_timestamp: string;
		total_detections: number;
		statistics: {
			by_severity: Record<string, number>;
			self_healing: number;
			requires_governance: number;
		};
		recent_drifts: RecentDrift[];
		critical_drifts: RecentDrift[];
		detector_stats: Record<string, DriftDetector>;
	}
	
	let dashboard: DriftDashboardData | null = null;
	let loading = true;
	let error: string | null = null;
	// Truthful-unknown (DEMO-AL:1-P6-OPEN-01): stability is a DEMO-AL:4 surface —
	// a 404 from the operator origin renders UNKNOWN, never fabricated state.
	let unknownReason: string | null = null;
	
	const severityColors = {
		critical: 'text-red-600 bg-red-50',
		error: 'text-orange-600 bg-orange-50',
		warning: 'text-yellow-600 bg-yellow-50',
		info: 'text-blue-600 bg-blue-50'
	};
	
	const severityBadgeColors = {
		critical: 'bg-red-100 text-red-800',
		error: 'bg-orange-100 text-orange-800',
		warning: 'bg-yellow-100 text-yellow-800',
		info: 'bg-blue-100 text-blue-800'
	};
	
	onMount(async () => {
		try {
			const state: SurfaceState<DriftDashboardData> = await fetchSurfaceState<DriftDashboardData>(
				'/api/stability/drift/dashboard',
				(payload) => payload as DriftDashboardData
			);
			if (state.kind === 'data') {
				dashboard = state.data;
			} else if (state.kind === 'unknown') {
				unknownReason = state.reason;
			} else {
				error = state.reason;
			}
		} catch (e) {
			error = e instanceof Error ? e.message : 'Unknown error';
		} finally {
			loading = false;
		}
	});
	
	function formatTime(timestamp: string): string {
		const date = new Date(timestamp);
		return date.toLocaleTimeString();
	}
	
	function getStatusBadgeColor(status: string): string {
		return status === 'healthy' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800';
	}
</script>

<div class="p-8 bg-gray-50 min-h-screen">
	<!-- Header -->
	<div class="mb-8">
		<h1 class="text-4xl font-bold text-gray-900 mb-2">Drift Detection Dashboard</h1>
		<p class="text-gray-600">Mesh-wide drift detection and monitoring</p>
	</div>

	{#if loading}
		<div class="flex items-center justify-center py-12">
			<div class="text-gray-500">Loading drift detection data...</div>
		</div>
	{:else if unknownReason}
		<SurfaceUnknown
			title="Drift detection"
			reason={unknownReason}
			detail="Stability capability is scheduled for DEMO-AL:4 (Capability Alignment). No stability web layer is served by the operator origin — no envelope, SLO, drift or consistency state is invented here."
		/>
	{:else if error}
		<div class="bg-red-50 border border-red-200 rounded-lg p-4 text-red-800">
			<p class="font-semibold">Error</p>
			<p class="text-sm">{error}</p>
		</div>
	{:else if dashboard}
		<!-- Overall Statistics -->
		<div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
			<!-- Total Detections -->
			<div class="bg-white rounded-lg shadow-md p-6">
				<div class="text-gray-600 text-sm font-semibold mb-2">Total Detections</div>
				<div class="text-4xl font-bold text-gray-900">{dashboard.total_detections}</div>
				<div class="text-gray-500 text-xs mt-2">Last updated: {formatTime(dashboard.report_timestamp)}</div>
			</div>

			<!-- Critical -->
			<div class="bg-white rounded-lg shadow-md p-6 border-l-4 border-red-600">
				<div class="text-gray-600 text-sm font-semibold mb-2">Critical</div>
				<div class="text-4xl font-bold text-red-600">
					{dashboard.statistics.by_severity?.critical || 0}
				</div>
				<div class="text-red-600 text-xs mt-2">Requires immediate action</div>
			</div>

			<!-- Error -->
			<div class="bg-white rounded-lg shadow-md p-6 border-l-4 border-orange-600">
				<div class="text-gray-600 text-sm font-semibold mb-2">Error</div>
				<div class="text-4xl font-bold text-orange-600">
					{dashboard.statistics.by_severity?.error || 0}
				</div>
				<div class="text-orange-600 text-xs mt-2">SLO violations</div>
			</div>

			<!-- Self-Healing -->
			<div class="bg-white rounded-lg shadow-md p-6 border-l-4 border-green-600">
				<div class="text-gray-600 text-sm font-semibold mb-2">Self-Healing</div>
				<div class="text-4xl font-bold text-green-600">
					{dashboard.statistics.self_healing}
				</div>
				<div class="text-green-600 text-xs mt-2">Auto-recovered drifts</div>
			</div>
		</div>

		<!-- Detector Health -->
		<div class="bg-white rounded-lg shadow-md p-6 mb-8">
			<h2 class="text-xl font-bold text-gray-900 mb-6">Detector Health</h2>
			<div class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-7 gap-4">
				{#each Object.entries(dashboard.detector_stats) as [name, detector]}
					<div class="border rounded-lg p-4 hover:shadow-md transition-shadow">
						<div class="flex items-center justify-between mb-2">
							<span class="text-sm font-semibold text-gray-900">{detector.subsystem}</span>
							<span class={`inline-block px-2 py-1 rounded text-xs font-semibold ${getStatusBadgeColor(detector.status)}`}>
								{detector.status}
							</span>
						</div>
						<div class="text-2xl font-bold text-gray-900 mb-2">{detector.total_detections}</div>
						<div class="text-xs text-gray-600">
							<div>Critical: {detector.critical_count}</div>
							{#if detector.last_detection}
								<div class="text-gray-500 mt-1">{formatTime(detector.last_detection)}</div>
							{/if}
						</div>
					</div>
				{/each}
			</div>
		</div>

		<!-- Critical Drifts -->
		{#if dashboard.critical_drifts.length > 0}
			<div class="bg-white rounded-lg shadow-md p-6 mb-8 border-l-4 border-red-600">
				<h2 class="text-xl font-bold text-gray-900 mb-6">⚠️ Critical Drifts</h2>
				<div class="space-y-4">
					{#each dashboard.critical_drifts.slice(0, 5) as drift}
						<div class="flex items-start justify-between p-4 bg-red-50 rounded-lg border border-red-200">
							<div class="flex-1">
								<div class="flex items-center gap-2 mb-2">
									<span class="text-sm font-bold text-red-800">{drift.subsystem}</span>
									<span class="text-xs text-red-700">{drift.drift_type}</span>
									{#if drift.self_healing}
										<span class="inline-block px-2 py-0.5 rounded text-xs font-semibold bg-green-100 text-green-800">
											Self-Healing
										</span>
									{/if}
								</div>
								<div class="text-gray-700 text-sm mb-1">{drift.metric_name}</div>
								<div class="text-gray-500 text-xs">{formatTime(drift.timestamp)}</div>
							</div>
							<span class={`inline-block px-3 py-1 rounded-full text-sm font-semibold ${severityBadgeColors[drift.severity]}`}>
								{drift.severity}
							</span>
						</div>
					{/each}
				</div>
			</div>
		{/if}

		<!-- Recent Drifts -->
		<div class="bg-white rounded-lg shadow-md p-6">
			<h2 class="text-xl font-bold text-gray-900 mb-6">Recent Drift Events</h2>
			<div class="overflow-x-auto">
				<table class="w-full">
					<thead>
						<tr class="border-b border-gray-200">
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Subsystem</th>
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Metric</th>
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Type</th>
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Severity</th>
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Status</th>
							<th class="text-left px-4 py-3 text-sm font-semibold text-gray-900">Time</th>
						</tr>
					</thead>
					<tbody>
						{#each dashboard.recent_drifts.slice(0, 10) as drift}
							<tr class="border-b border-gray-200 hover:bg-gray-50">
								<td class="px-4 py-3 text-sm text-gray-900 font-semibold">{drift.subsystem}</td>
								<td class="px-4 py-3 text-sm text-gray-700">{drift.metric_name}</td>
								<td class="px-4 py-3 text-sm text-gray-700">{drift.drift_type}</td>
								<td class="px-4 py-3 text-sm">
									<span class={`inline-block px-2 py-1 rounded text-xs font-semibold ${severityBadgeColors[drift.severity]}`}>
										{drift.severity}
									</span>
								</td>
								<td class="px-4 py-3 text-sm">
									{#if drift.self_healing}
										<span class="inline-block px-2 py-1 rounded text-xs font-semibold bg-green-100 text-green-800">
											Self-Healing
										</span>
									{:else}
										<span class="inline-block px-2 py-1 rounded text-xs font-semibold bg-gray-100 text-gray-800">
											Monitoring
										</span>
									{/if}
								</td>
								<td class="px-4 py-3 text-sm text-gray-500">{formatTime(drift.timestamp)}</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		</div>
	{/if}
</div>

<style>
	:global(body) {
		background-color: var(--void-navy);
	}
</style>
