<script lang="ts">
	import { onMount } from 'svelte';
	import type { PerformanceDashboard } from '$lib/performance/adapter';
	import { PerformanceAdapter } from '$lib/performance/adapter';
	import { SurfaceHttpError } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

	let dashboard: PerformanceDashboard | null = null;
	let loading = true;
	let error: string | null = null;
	// Truthful-unknown (P6, DEMO-AL:1-P6-OPEN-01): performance is a DEMO-AL:4
	// surface — a 404 from the operator origin renders UNKNOWN, never an error
	// banner and never fabricated metrics.
	let unknownReason: string | null = null;

	onMount(async () => {
		try {
			dashboard = await PerformanceAdapter.getDashboard();
		} catch (e) {
			if (e instanceof SurfaceHttpError && e.status === 404) {
				unknownReason = '/api/mesh/performance/dashboard is not served by the operator origin';
			} else {
				error = e instanceof Error ? e.message : 'Failed to load dashboard';
			}
		} finally {
			loading = false;
		}
	});

	function refreshDashboard() {
		loading = true;
		error = null;
		onMount(async () => {
			try {
				dashboard = await PerformanceAdapter.getDashboard();
			} catch (e) {
				if (e instanceof SurfaceHttpError && e.status === 404) {
					unknownReason = '/api/mesh/performance/dashboard is not served by the operator origin';
				} else {
					error = e instanceof Error ? e.message : 'Failed to load dashboard';
				}
			} finally {
				loading = false;
			}
		});
	}
</script>

<div class="p-6 bg-white rounded-lg shadow-md">
	<div class="mb-6">
		<h1 class="text-3xl font-bold text-gray-900">Mesh Performance Dashboard</h1>
		<p class="text-sm text-gray-500 mt-1">
			{#if dashboard}
				Updated: {new Date(dashboard.timestamp_utc).toLocaleString()}
			{/if}
		</p>
	</div>

	{#if loading}
		<div class="text-center py-12">
			<div class="inline-block animate-spin">⏳</div>
			<p class="mt-2 text-gray-600">Loading performance data...</p>
		</div>
	{:else if unknownReason}
		<SurfaceUnknown
			title="Performance dashboard"
			reason={unknownReason}
			detail="Performance capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No metrics are invented here."
		/>
	{:else if error}
		<div class="bg-red-50 border border-red-200 rounded-lg p-4">
			<p class="text-red-800">Error: {error}</p>
			<button
				class="mt-2 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
				on:click={refreshDashboard}
			>
				Retry
			</button>
		</div>
	{:else if dashboard}
		<!-- Summary Statistics -->
		<div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4 mb-6">
			<div class="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Total Nodes</div>
				<div class="text-2xl font-bold text-blue-900">{dashboard.total_nodes}</div>
			</div>

			<div class="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Avg Routing Latency</div>
				<div class="text-lg font-bold text-purple-900">
					{PerformanceAdapter.formatLatency(dashboard.avg_routing_latency)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-green-50 to-green-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Cache Hit Rate</div>
				<div class="text-lg font-bold text-green-900">
					{PerformanceAdapter.formatPercentage(dashboard.avg_fastlane_hit_rate)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-orange-50 to-orange-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Schema Validation</div>
				<div class="text-lg font-bold text-orange-900">
					{PerformanceAdapter.formatLatency(dashboard.avg_schema_validation_time)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-indigo-50 to-indigo-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Cert Validation</div>
				<div class="text-lg font-bold text-indigo-900">
					{PerformanceAdapter.formatLatency(dashboard.avg_certification_validation_time)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-red-50 to-red-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Error Rate</div>
				<div class="text-lg font-bold text-red-900">
					{PerformanceAdapter.formatPercentage(dashboard.avg_error_rate)}
				</div>
			</div>
		</div>

		<!-- Node Performance Summary -->
		<div class="mb-6">
			<h2 class="text-xl font-semibold text-gray-900 mb-4">Node Performance Summary</h2>
			<div class="overflow-x-auto">
				<table class="w-full border-collapse">
					<thead>
						<tr class="bg-gray-50 border-b border-gray-200">
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Node</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Routing Latency</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Throughput</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Cache Hit Rate</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Schema Validation</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Error Rate</th>
							<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Samples</th>
						</tr>
					</thead>
					<tbody>
						{#each dashboard.node_summaries as node}
							<tr class="border-b border-gray-200 hover:bg-gray-50">
								<td class="px-4 py-3 text-sm font-medium text-gray-900">
									<a href="/performance/node/{node.node_id}" class="text-blue-600 hover:underline">
										{node.node_name}
									</a>
								</td>
								<td
									class={`px-4 py-3 text-sm font-mono rounded ${PerformanceAdapter.getPerformanceColor('latency', node.routing_latency_avg)}`}
								>
									{PerformanceAdapter.formatLatency(node.routing_latency_avg)}
								</td>
								<td class="px-4 py-3 text-sm font-mono">
									{PerformanceAdapter.formatThroughput(node.routing_throughput)}
								</td>
								<td
									class={`px-4 py-3 text-sm font-mono rounded ${PerformanceAdapter.getPerformanceColor('cache_hit_rate', node.fastlane_hit_rate)}`}
								>
									{PerformanceAdapter.formatPercentage(node.fastlane_hit_rate)}
								</td>
								<td class="px-4 py-3 text-sm font-mono">
									{PerformanceAdapter.formatLatency(node.schema_validation_time)}
								</td>
								<td
									class={`px-4 py-3 text-sm font-mono rounded ${PerformanceAdapter.getPerformanceColor('error_rate', node.error_rate)}`}
								>
									{PerformanceAdapter.formatPercentage(node.error_rate)}
								</td>
								<td class="px-4 py-3 text-sm text-gray-600">{node.sample_count}</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		</div>

		<!-- Refresh Button -->
		<div class="flex gap-2">
			<button
				class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
				on:click={refreshDashboard}
			>
				🔄 Refresh
			</button>
		</div>
	{/if}
</div>
