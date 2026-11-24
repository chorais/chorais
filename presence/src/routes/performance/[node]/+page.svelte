<script lang="ts">
	import { page } from '$app/stores';
	import { onMount } from 'svelte';
	import type { NodePerformanceSummary, PerformanceMetric } from '$lib/performance/adapter';
	import { PerformanceAdapter } from '$lib/performance/adapter';
	import { SurfaceHttpError } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

	let nodePerformance: NodePerformanceSummary | null = null;
	let metrics: PerformanceMetric[] = [];
	let loading = true;
	let error: string | null = null;
	// Truthful-unknown (P6, DEMO-AL:1-P6-OPEN-01): performance is a DEMO-AL:4
	// surface — a 404 from the operator origin renders UNKNOWN, never an error
	// banner and never fabricated metrics.
	let unknownReason: string | null = null;
	let selectedMetricType: string = 'all';
	let selectedSubsystem: string = 'all';

	const metricTypes = ['all', 'latency', 'throughput', 'validation_time', 'cache_hit_rate', 'error_rate'];
	const subsystems = ['all', 'routing', 'schema', 'certification', 'fastlane', 'provenance'];

	onMount(async () => {
		try {
			const nodeId = $page.params.node;
			nodePerformance = await PerformanceAdapter.getNodePerformance(nodeId);

			// Fetch metrics
			const result = await PerformanceAdapter.getNodeMetrics(nodeId, {
				subsystem: selectedSubsystem === 'all' ? undefined : selectedSubsystem,
				metric_type: selectedMetricType === 'all' ? undefined : selectedMetricType,
				limit: 100,
			});
			metrics = result.metrics;
		} catch (e) {
			if (e instanceof SurfaceHttpError && e.status === 404) {
				unknownReason = `/api/mesh/performance/dashboard/node/${$page.params.node} is not served by the operator origin`;
			} else {
				error = e instanceof Error ? e.message : 'Failed to load data';
			}
		} finally {
			loading = false;
		}
	});

	async function updateFilters() {
		loading = true;
		try {
			const nodeId = $page.params.node;
			const result = await PerformanceAdapter.getNodeMetrics(nodeId, {
				subsystem: selectedSubsystem === 'all' ? undefined : selectedSubsystem,
				metric_type: selectedMetricType === 'all' ? undefined : selectedMetricType,
				limit: 100,
			});
			metrics = result.metrics;
		} catch (e) {
			error = e instanceof Error ? e.message : 'Failed to load metrics';
		} finally {
			loading = false;
		}
	}

	function getMetricColor(metricType: string, value: number): string {
		if (metricType === 'cache_hit_rate' || metricType === 'error_rate') {
			return PerformanceAdapter.getPerformanceColor(
				metricType as 'cache_hit_rate' | 'error_rate',
				value
			);
		}
		return '';
	}
</script>

<div class="p-6 bg-white rounded-lg shadow-md">
	<!-- Header -->
	<div class="mb-6">
		<div class="flex items-center gap-2 mb-4">
			<a href="/performance" class="text-blue-600 hover:underline">Performance</a>
			<span class="text-gray-400">/</span>
			<span class="text-gray-900 font-semibold">{nodePerformance?.node_name}</span>
		</div>
		<h1 class="text-3xl font-bold text-gray-900">Node Performance Analysis</h1>
		<p class="text-sm text-gray-500 mt-1">
			{#if nodePerformance}
				Updated: {new Date(nodePerformance.last_updated).toLocaleString()}
				<br />
				Samples: {nodePerformance.sample_count}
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
			title="Node performance"
			reason={unknownReason}
			detail="Performance capability is scheduled for DEMO-AL:4 (Capability Alignment) and is not served by the operator origin. No metrics are invented here."
		/>
	{:else if error}
		<div class="bg-red-50 border border-red-200 rounded-lg p-4">
			<p class="text-red-800">Error: {error}</p>
		</div>
	{:else if nodePerformance}
		<!-- Performance Summary Cards -->
		<div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3 mb-6">
			<div class="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Routing Latency</div>
				<div
					class={`text-lg font-bold rounded ${PerformanceAdapter.getPerformanceColor('latency', nodePerformance.routing_latency_avg)}`}
				>
					{PerformanceAdapter.formatLatency(nodePerformance.routing_latency_avg)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-green-50 to-green-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Throughput</div>
				<div class="text-lg font-bold text-green-900">
					{PerformanceAdapter.formatThroughput(nodePerformance.routing_throughput)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Cache Hit Rate</div>
				<div
					class={`text-lg font-bold rounded ${PerformanceAdapter.getPerformanceColor('cache_hit_rate', nodePerformance.fastlane_hit_rate)}`}
				>
					{PerformanceAdapter.formatPercentage(nodePerformance.fastlane_hit_rate)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-orange-50 to-orange-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Schema Validation</div>
				<div class="text-lg font-bold text-orange-900">
					{PerformanceAdapter.formatLatency(nodePerformance.schema_validation_time)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-indigo-50 to-indigo-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Cert Validation</div>
				<div class="text-lg font-bold text-indigo-900">
					{PerformanceAdapter.formatLatency(nodePerformance.certification_validation_time)}
				</div>
			</div>

			<div class="bg-gradient-to-br from-red-50 to-red-100 rounded-lg p-4">
				<div class="text-xs text-gray-600 uppercase">Error Rate</div>
				<div
					class={`text-lg font-bold rounded ${PerformanceAdapter.getPerformanceColor('error_rate', nodePerformance.error_rate)}`}
				>
					{PerformanceAdapter.formatPercentage(nodePerformance.error_rate)}
				</div>
			</div>
		</div>

		<!-- Filters -->
		<div class="mb-6 p-4 bg-gray-50 rounded-lg">
			<h3 class="text-sm font-semibold text-gray-900 mb-3">Filters</h3>
			<div class="grid grid-cols-2 md:grid-cols-4 gap-4">
				<div>
					<label class="block text-xs text-gray-600 mb-2">Metric Type</label>
					<select
						bind:value={selectedMetricType}
						on:change={updateFilters}
						class="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
					>
						{#each metricTypes as type}
							<option value={type}>{type}</option>
						{/each}
					</select>
				</div>

				<div>
					<label class="block text-xs text-gray-600 mb-2">Subsystem</label>
					<select
						bind:value={selectedSubsystem}
						on:change={updateFilters}
						class="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
					>
						{#each subsystems as subsystem}
							<option value={subsystem}>{subsystem}</option>
						{/each}
					</select>
				</div>
			</div>
		</div>

		<!-- Metrics Table -->
		<div class="mb-6">
			<h2 class="text-xl font-semibold text-gray-900 mb-4">Performance Metrics</h2>
			{#if metrics.length === 0}
				<div class="bg-gray-50 rounded-lg p-8 text-center">
					<p class="text-gray-600">No metrics available</p>
				</div>
			{:else}
				<div class="overflow-x-auto">
					<table class="w-full border-collapse">
						<thead>
							<tr class="bg-gray-50 border-b border-gray-200">
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Timestamp</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Subsystem</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Metric Type</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Value</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Min</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Max</th>
								<th class="px-4 py-3 text-left text-sm font-semibold text-gray-700">Samples</th>
							</tr>
						</thead>
						<tbody>
							{#each metrics as metric}
								<tr class="border-b border-gray-200 hover:bg-gray-50">
									<td class="px-4 py-3 text-sm text-gray-600">
										{new Date(metric.timestamp_utc).toLocaleTimeString()}
									</td>
									<td class="px-4 py-3 text-sm font-medium text-gray-900">{metric.subsystem}</td>
									<td class="px-4 py-3 text-sm text-gray-600">{metric.metric_type}</td>
									<td
										class={`px-4 py-3 text-sm font-mono rounded ${
											metric.metric_type === 'cache_hit_rate' || metric.metric_type === 'error_rate'
												? getMetricColor(metric.metric_type, metric.value)
												: ''
										}`}
									>
										{#if metric.metric_type === 'latency' || metric.metric_type === 'validation_time'}
											{PerformanceAdapter.formatLatency(metric.value)}
										{:else if metric.metric_type === 'throughput'}
											{PerformanceAdapter.formatThroughput(metric.value)}
										{:else if metric.metric_type === 'cache_hit_rate' || metric.metric_type === 'error_rate'}
											{PerformanceAdapter.formatPercentage(metric.value)}
										{:else}
											{metric.value} {metric.unit}
										{/if}
									</td>
									<td class="px-4 py-3 text-sm text-gray-600">
										{#if metric.min_value !== undefined}
											{#if metric.metric_type === 'latency' || metric.metric_type === 'validation_time'}
												{PerformanceAdapter.formatLatency(metric.min_value)}
											{:else if metric.metric_type === 'throughput'}
												{PerformanceAdapter.formatThroughput(metric.min_value)}
											{:else if metric.metric_type === 'cache_hit_rate' || metric.metric_type === 'error_rate'}
												{PerformanceAdapter.formatPercentage(metric.min_value)}
											{:else}
												{metric.min_value}
											{/if}
										{:else}
											—
										{/if}
									</td>
									<td class="px-4 py-3 text-sm text-gray-600">
										{#if metric.max_value !== undefined}
											{#if metric.metric_type === 'latency' || metric.metric_type === 'validation_time'}
												{PerformanceAdapter.formatLatency(metric.max_value)}
											{:else if metric.metric_type === 'throughput'}
												{PerformanceAdapter.formatThroughput(metric.max_value)}
											{:else if metric.metric_type === 'cache_hit_rate' || metric.metric_type === 'error_rate'}
												{PerformanceAdapter.formatPercentage(metric.max_value)}
											{:else}
												{metric.max_value}
											{/if}
										{:else}
											—
										{/if}
									</td>
									<td class="px-4 py-3 text-sm text-gray-600">{metric.sample_count}</td>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>
			{/if}
		</div>
	{/if}
</div>
