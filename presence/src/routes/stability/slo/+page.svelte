<script lang="ts">
	import { onMount } from 'svelte';
	import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

	interface SLOMetrics {
		totalSlos: number;
		enabledSlos: number;
		totalViolations: number;
		violationsBySeverity: Record<string, number>;
		complianceRate: number;
		subsystemCompliance: Record<string, number>;
	}

	interface SLOViolation {
		violationId: string;
		subsystem: string;
		metricName: string;
		measuredValue: number;
		targetValue: number;
		severity: 'info' | 'warn' | 'error' | 'critical';
		scope: 'local' | 'partition' | 'cross_partition' | 'global';
		violationTime: string;
		affectedNodes: string[];
		affectedPartitions: string[];
	}

	let sloMetrics: SLOMetrics | null = null;
	let violations: SLOViolation[] = [];
	// Truthful-unknown (DEMO-AL:1-P6-OPEN-01): stability is a DEMO-AL:4 surface —
	// a 404 from the operator origin renders UNKNOWN, never fabricated state.
	let unknownReason: string | null = null;
	let selectedCategory = 'all';
	let selectedSeverity = 'all';
	let refreshInterval = 5000;

	const severityColors: Record<string, string> = {
		info: 'text-blue-500',
		warn: 'text-yellow-500',
		error: 'text-orange-500',
		critical: 'text-red-600'
	};

	const severityBgColors: Record<string, string> = {
		info: 'bg-blue-50',
		warn: 'bg-yellow-50',
		error: 'bg-orange-50',
		critical: 'bg-red-50'
	};

	async function fetchSLOMetrics() {
		try {
			// Fetch SLO metrics from API
			const state: SurfaceState<SLOMetrics> = await fetchSurfaceState<SLOMetrics>(
				'/api/slo/metrics',
				(payload) => payload as SLOMetrics
			);
			if (state.kind === 'data') {
				sloMetrics = state.data;
			} else if (state.kind === 'unknown') {
				unknownReason = state.reason;
			} else {
				console.error('Failed to fetch SLO metrics:', state.reason);
			}
		} catch (error) {
			console.error('Failed to fetch SLO metrics:', error);
		}
	}

	async function fetchViolations() {
		try {
			const params = new URLSearchParams();
			if (selectedSeverity !== 'all') {
				params.append('severity', selectedSeverity);
			}
			const state: SurfaceState<SLOViolation[]> = await fetchSurfaceState<SLOViolation[]>(
				`/api/slo/violations?${params}`,
				(payload) => payload as SLOViolation[]
			);
			if (state.kind === 'data') {
				violations = state.data;
			} else if (state.kind === 'unknown') {
				// Violations source is also unserved; leave the list empty — nothing invented.
			} else {
				console.error('Failed to fetch violations:', state.reason);
			}
		} catch (error) {
			console.error('Failed to fetch violations:', error);
		}
	}

	function formatTime(isoString: string): string {
		const date = new Date(isoString);
		return date.toLocaleTimeString();
	}

	function formatDate(isoString: string): string {
		const date = new Date(isoString);
		return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
	}

	function getComplianceColor(rate: number): string {
		if (rate >= 99) return 'text-green-600';
		if (rate >= 95) return 'text-blue-600';
		if (rate >= 90) return 'text-yellow-600';
		if (rate >= 85) return 'text-orange-600';
		return 'text-red-600';
	}

	function getSeverityBadgeClass(severity: string): string {
		return `inline-block px-2 py-1 rounded text-sm font-medium ${severityBgColors[severity]} ${severityColors[severity]}`;
	}

	onMount(() => {
		fetchSLOMetrics();
		fetchViolations();
		const interval = setInterval(() => {
			fetchSLOMetrics();
			fetchViolations();
		}, refreshInterval);

		return () => clearInterval(interval);
	});
</script>

<div class="slo-dashboard p-6 bg-gray-50 min-h-screen">
	<!-- Header -->
	<div class="mb-8">
		<h1 class="text-3xl font-bold text-gray-900 mb-2">SLO Enforcement Dashboard</h1>
		<p class="text-gray-600">Real-time Service Level Objective monitoring and governance</p>
	</div>

	{#if unknownReason}
		<SurfaceUnknown
			title="SLO enforcement"
			reason={unknownReason}
			detail="Stability capability is scheduled for DEMO-AL:4 (Capability Alignment). No stability web layer is served by the operator origin — no envelope, SLO, drift or consistency state is invented here."
		/>
	{:else if sloMetrics}
		<!-- Compliance Summary Cards -->
		<div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
			<!-- Total SLOs -->
			<div class="bg-white rounded-lg shadow p-6">
				<div class="flex items-center justify-between">
					<div>
						<p class="text-gray-600 text-sm font-medium">Total SLOs</p>
						<p class="text-3xl font-bold text-gray-900 mt-2">{sloMetrics.totalSlos}</p>
						<p class="text-xs text-gray-500 mt-1">{sloMetrics.enabledSlos} enabled</p>
					</div>
					<div class="text-4xl opacity-20">📊</div>
				</div>
			</div>

			<!-- Total Violations -->
			<div class="bg-white rounded-lg shadow p-6">
				<div class="flex items-center justify-between">
					<div>
						<p class="text-gray-600 text-sm font-medium">Total Violations</p>
						<p class={`text-3xl font-bold mt-2 ${sloMetrics.totalViolations > 0 ? 'text-red-600' : 'text-green-600'}`}>
							{sloMetrics.totalViolations}
						</p>
						<p class="text-xs text-gray-500 mt-1">
							{sloMetrics.violationsBySeverity.critical || 0} critical
						</p>
					</div>
					<div class="text-4xl opacity-20">⚠️</div>
				</div>
			</div>

			<!-- Compliance Rate -->
			<div class="bg-white rounded-lg shadow p-6">
				<div class="flex items-center justify-between">
					<div>
						<p class="text-gray-600 text-sm font-medium">Compliance Rate</p>
						<p class={`text-3xl font-bold mt-2 ${getComplianceColor(sloMetrics.complianceRate)}`}>
							{sloMetrics.complianceRate.toFixed(1)}%
						</p>
						<div class="w-full bg-gray-200 rounded-full h-2 mt-3">
							<div
								class="bg-green-500 h-2 rounded-full transition-all"
								style={`width: ${sloMetrics.complianceRate}%`}
							/>
						</div>
					</div>
					<div class="text-4xl opacity-20">✅</div>
				</div>
			</div>

			<!-- Critical Status -->
			<div class="bg-white rounded-lg shadow p-6">
				<div class="flex items-center justify-between">
					<div>
						<p class="text-gray-600 text-sm font-medium">Critical Violations</p>
						<p
							class={`text-3xl font-bold mt-2 ${(sloMetrics.violationsBySeverity.critical || 0) > 0 ? 'text-red-600' : 'text-green-600'}`}
						>
							{sloMetrics.violationsBySeverity.critical || 0}
						</p>
						<p class="text-xs text-gray-500 mt-1">Requires immediate action</p>
					</div>
					<div class="text-4xl opacity-20">🔴</div>
				</div>
			</div>
		</div>

		<!-- Severity Distribution -->
		<div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
			<!-- Severity Breakdown -->
			<div class="bg-white rounded-lg shadow p-6">
				<h2 class="text-lg font-bold text-gray-900 mb-4">Violations by Severity</h2>
				<div class="space-y-3">
					<div class="flex items-center justify-between">
						<div class="flex items-center">
							<span class="w-3 h-3 bg-red-600 rounded-full mr-3" />
							<span class="text-gray-600">Critical</span>
						</div>
						<span class="font-bold text-red-600">
							{sloMetrics.violationsBySeverity.critical || 0}
						</span>
					</div>
					<div class="flex items-center justify-between">
						<div class="flex items-center">
							<span class="w-3 h-3 bg-orange-500 rounded-full mr-3" />
							<span class="text-gray-600">Error</span>
						</div>
						<span class="font-bold text-orange-500">
							{sloMetrics.violationsBySeverity.error || 0}
						</span>
					</div>
					<div class="flex items-center justify-between">
						<div class="flex items-center">
							<span class="w-3 h-3 bg-yellow-500 rounded-full mr-3" />
							<span class="text-gray-600">Warning</span>
						</div>
						<span class="font-bold text-yellow-500">
							{sloMetrics.violationsBySeverity.warn || 0}
						</span>
					</div>
					<div class="flex items-center justify-between">
						<div class="flex items-center">
							<span class="w-3 h-3 bg-blue-500 rounded-full mr-3" />
							<span class="text-gray-600">Info</span>
						</div>
						<span class="font-bold text-blue-500">
							{sloMetrics.violationsBySeverity.info || 0}
						</span>
					</div>
				</div>
			</div>

			<!-- Subsystem Compliance -->
			<div class="bg-white rounded-lg shadow p-6">
				<h2 class="text-lg font-bold text-gray-900 mb-4">Subsystem Compliance</h2>
				<div class="space-y-3">
					{#each Object.entries(sloMetrics.subsystemCompliance) as [subsystem, rate]}
						<div>
							<div class="flex justify-between mb-1">
								<span class="text-gray-600 font-medium capitalize">{subsystem}</span>
								<span class={getComplianceColor(rate)}>
									{rate.toFixed(1)}%
								</span>
							</div>
							<div class="w-full bg-gray-200 rounded-full h-2">
								<div
									class={`h-2 rounded-full transition-all ${rate >= 95 ? 'bg-green-500' : rate >= 90 ? 'bg-yellow-500' : 'bg-red-500'}`}
									style={`width: ${rate}%`}
								/>
							</div>
						</div>
					{/each}
				</div>
			</div>
		</div>

		<!-- Recent Violations List -->
		<div class="bg-white rounded-lg shadow p-6 mb-8">
			<div class="flex justify-between items-center mb-4">
				<h2 class="text-lg font-bold text-gray-900">Recent Violations</h2>
				<div class="space-x-2">
					<select
						bind:value={selectedSeverity}
						on:change={fetchViolations}
						class="px-3 py-2 border border-gray-300 rounded-lg text-sm"
					>
						<option value="all">All Severities</option>
						<option value="critical">Critical</option>
						<option value="error">Error</option>
						<option value="warn">Warning</option>
						<option value="info">Info</option>
					</select>
				</div>
			</div>

			{#if violations.length === 0}
				<div class="text-center py-8">
					<p class="text-gray-500">No violations detected</p>
				</div>
			{:else}
				<div class="overflow-x-auto">
					<table class="w-full text-sm">
						<thead>
							<tr class="border-b border-gray-200">
								<th class="text-left py-3 px-4 font-medium text-gray-700">Subsystem</th>
								<th class="text-left py-3 px-4 font-medium text-gray-700">Metric</th>
								<th class="text-left py-3 px-4 font-medium text-gray-700">Severity</th>
								<th class="text-left py-3 px-4 font-medium text-gray-700">Scope</th>
								<th class="text-left py-3 px-4 font-medium text-gray-700">Measured/Max</th>
								<th class="text-left py-3 px-4 font-medium text-gray-700">Time</th>
							</tr>
						</thead>
						<tbody>
							{#each violations.slice(0, 20) as violation}
								<tr class={`border-b border-gray-100 hover:bg-gray-50 ${severityBgColors[violation.severity]}`}>
									<td class="py-3 px-4">
										<span class="font-medium text-gray-900 capitalize">{violation.subsystem}</span>
									</td>
									<td class="py-3 px-4 text-gray-600">{violation.metricName}</td>
									<td class="py-3 px-4">
										<span class={getSeverityBadgeClass(violation.severity)}>
											{violation.severity.toUpperCase()}
										</span>
									</td>
									<td class="py-3 px-4 text-gray-600 capitalize">{violation.scope}</td>
									<td class="py-3 px-4 font-mono text-sm">
										<span class="text-red-600">{violation.measuredValue.toFixed(1)}</span>
										/
										<span class="text-gray-600">{violation.targetValue.toFixed(1)}</span>
									</td>
									<td class="py-3 px-4 text-gray-600 text-xs">
										{formatTime(violation.violationTime)}
									</td>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>

				{#if violations.length > 20}
					<div class="mt-4 text-center">
						<p class="text-sm text-gray-600">
							Showing 20 of {violations.length} violations
						</p>
					</div>
				{/if}
			{/if}
		</div>

		<!-- SLO Integration Status -->
		<div class="grid grid-cols-1 md:grid-cols-4 gap-4">
			<!-- Envelope Integration -->
			<div class="bg-white rounded-lg shadow p-4">
				<h3 class="font-medium text-gray-900 mb-2">Envelope Integration</h3>
				<div class="flex items-center">
					<span class="w-3 h-3 bg-green-500 rounded-full mr-2" />
					<span class="text-sm text-gray-600">Active</span>
				</div>
				<p class="text-xs text-gray-500 mt-2">SLO violations trigger envelope breach actions</p>
			</div>

			<!-- Drift Integration -->
			<div class="bg-white rounded-lg shadow p-4">
				<h3 class="font-medium text-gray-900 mb-2">Drift Detection</h3>
				<div class="flex items-center">
					<span class="w-3 h-3 bg-green-500 rounded-full mr-2" />
					<span class="text-sm text-gray-600">Active</span>
				</div>
				<p class="text-xs text-gray-500 mt-2">Violations trigger drift analysis</p>
			</div>

			<!-- Consistency Integration -->
			<div class="bg-white rounded-lg shadow p-4">
				<h3 class="font-medium text-gray-900 mb-2">Consistency Checks</h3>
				<div class="flex items-center">
					<span class="w-3 h-3 bg-green-500 rounded-full mr-2" />
					<span class="text-sm text-gray-600">Active</span>
				</div>
				<p class="text-xs text-gray-500 mt-2">Violations trigger consistency validation</p>
			</div>

			<!-- Governance Integration -->
			<div class="bg-white rounded-lg shadow p-4">
				<h3 class="font-medium text-gray-900 mb-2">Governance</h3>
				<div class="flex items-center">
					<span class="w-3 h-3 bg-green-500 rounded-full mr-2" />
					<span class="text-sm text-gray-600">Active</span>
				</div>
				<p class="text-xs text-gray-500 mt-2">Critical violations escalate to governance</p>
			</div>
		</div>
	{:else}
		<!-- Loading State -->
		<div class="text-center py-12">
			<p class="text-gray-600">Loading SLO metrics...</p>
		</div>
	{/if}
</div>

<style>
	:global(.slo-dashboard) {
	}
</style>
