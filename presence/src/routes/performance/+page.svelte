<script lang="ts">
	import { onMount } from 'svelte';
	import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
	import {
		formatEvidenceUptime,
		renderEvidenceValue,
		type PerformanceEvidence
	} from '$lib/performance/adapter';

	let evidence: PerformanceEvidence | null = null;
	let loading = true;
	let error: string | null = null;
	// Truthful-unknown (P6; AL4-WP-5): performance derives from recorded
	// runtime evidence — a 404 from the operator origin renders UNKNOWN,
	// never a fabricated metric.
	let unknownReason: string | null = null;

	async function load() {
		loading = true;
		error = null;
		unknownReason = null;
		evidence = null;
		try {
			const state: SurfaceState<PerformanceEvidence> =
				await fetchSurfaceState<PerformanceEvidence>(
					'/api/performance/summary',
					(payload) => payload as PerformanceEvidence
				);
			if (state.kind === 'data') {
				evidence = state.data;
			} else if (state.kind === 'unknown') {
				unknownReason = state.reason;
			} else {
				error = state.reason;
			}
		} catch (e) {
			error = e instanceof Error ? e.message : 'Failed to load performance evidence';
		} finally {
			loading = false;
		}
	}

	onMount(load);

	function formatTimestamp(value: string | null | undefined): string {
		if (!value || value === 'unknown') return 'Unknown';
		const parsed = new Date(value);
		if (Number.isNaN(parsed.getTime())) return value;
		return parsed.toLocaleString();
	}

	function formatRate(rate: number | 'unknown'): string {
		if (rate === 'unknown') return 'Unknown';
		return `${rate}/min`;
	}
</script>

<div class="p-6">
	<h1 class="text-3xl font-bold mb-2">Performance Evidence</h1>
	{#if evidence}
		<p class="text-sm text-gray-500 mb-6">
			Runtime evidence for node {evidence.node_id}
			· source: {evidence.source} · as of {formatTimestamp(evidence.timestamp)}
		</p>
	{:else}
		<p class="text-sm text-gray-500 mb-6">Evidence-based performance from recorded runtime activity.</p>
	{/if}

	{#if loading}
		<div class="text-center py-12">
			<div class="loading loading-spinner loading-lg"></div>
			<p class="mt-2">Loading performance evidence...</p>
		</div>
	{:else if unknownReason}
		<SurfaceUnknown
			title="Performance evidence"
			reason={unknownReason}
			detail="Performance derives from recorded runtime evidence (AL4-WP-5). If the operator origin cannot serve it, no metrics are invented here."
		/>
	{:else if error}
		<div class="alert alert-error mb-6">
			<span>{error}</span>
		</div>
	{:else if evidence}
		<!-- Execution evidence (derived from runtime state, AL4-WP-5) -->
		<div class="stats shadow w-full mb-6">
			<div class="stat">
				<div class="stat-title">Uptime</div>
				<div class="stat-value text-lg">{formatEvidenceUptime(evidence.uptime_seconds)}</div>
			</div>
			<div class="stat">
				<div class="stat-title">Executions Started</div>
				<div class="stat-value text-lg">{renderEvidenceValue(evidence.executions.started_total)}</div>
			</div>
			<div class="stat">
				<div class="stat-title">Executions Active</div>
				<div class="stat-value text-lg">{evidence.executions.active}</div>
			</div>
			<div class="stat">
				<div class="stat-title">Observability Events</div>
				<div class="stat-value text-lg">{evidence.observability_timing.events_total}</div>
			</div>
			<div class="stat">
				<div class="stat-title">Events (Last Hour)</div>
				<div class="stat-value text-lg">{evidence.observability_timing.events_last_hour}</div>
			</div>
			<div class="stat">
				<div class="stat-title">Event Rate over Uptime</div>
				<div class="stat-value text-lg">{formatRate(evidence.observability_timing.event_rate_per_minute_over_uptime)}</div>
			</div>
		</div>

		<div class="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-6">
			<div class="card bg-base-100 shadow-md">
				<div class="card-body">
					<h2 class="card-title text-lg">Execution Status</h2>
					{#if Object.keys(evidence.executions.by_status).length === 0}
						<p class="text-sm text-gray-500">No recorded execution statuses.</p>
					{:else}
						<table class="table table-sm">
							<thead>
								<tr><th>Status</th><th class="text-right">Count</th></tr>
							</thead>
							<tbody>
								{#each Object.entries(evidence.executions.by_status) as [status, count] (status)}
									<tr><td>{status}</td><td class="text-right">{count}</td></tr>
								{/each}
							</tbody>
						</table>
					{/if}
				</div>
			</div>

			<div class="card bg-base-100 shadow-md">
				<div class="card-body">
					<h2 class="card-title text-lg">Observability Timing</h2>
					<div class="text-sm space-y-1">
						<div><span class="text-gray-500">First event:</span> {formatTimestamp(evidence.observability_timing.first_event_at)}</div>
						<div><span class="text-gray-500">Last event:</span> {formatTimestamp(evidence.observability_timing.last_event_at)}</div>
						<div><span class="text-gray-500">Registry convergence freshness:</span> {formatTimestamp(evidence.registry_convergence_freshness)}</div>
					</div>
					<p class="text-xs text-gray-500 mt-2">{evidence.observability_timing.event_rate_derivation}</p>
				</div>
			</div>
		</div>

		<div class="card bg-base-100 shadow-md mb-6">
			<div class="card-body">
				<h2 class="card-title text-lg">Trace Corpus</h2>
				{#if evidence.trace_corpus.available}
					<div class="text-sm">
						<div><span class="text-gray-500">Recorded traces:</span> {evidence.trace_corpus.total_traces}</div>
						<div><span class="text-gray-500">Newest trace created:</span> {formatTimestamp(evidence.trace_corpus.newest_created_at)}</div>
					</div>
				{:else}
					<p class="text-sm text-gray-500">
						Trace corpus not available on this host. {evidence.trace_corpus.note ?? ''}
					</p>
				{/if}
				{#if evidence.trace_corpus.note}
					<p class="text-xs text-gray-500 mt-1">{evidence.trace_corpus.note}</p>
				{/if}
			</div>
		</div>

		<!-- Unavailable-metric register (AL4-WP-5): metrics without real runtime
		     producers are declared here, truthfully, rather than fabricated. -->
		<div class="card bg-base-100 shadow-md mb-6">
			<div class="card-body">
				<h2 class="card-title text-lg">Unavailable Metrics</h2>
				<p class="text-xs text-gray-500">
					Declared rather than invented: these metrics have no real runtime producer, so no value is shown.
				</p>
				{#if evidence.unavailable.length === 0}
					<p class="text-sm text-gray-500">No metrics are declared unavailable.</p>
				{:else}
					<table class="table table-sm">
						<thead>
							<tr><th>Metric</th><th>Reason</th></tr>
						</thead>
						<tbody>
							{#each evidence.unavailable as item (item.metric)}
								<tr>
									<td class="font-mono text-sm">{item.metric}</td>
									<td class="text-sm text-gray-500">{item.reason}</td>
								</tr>
							{/each}
						</tbody>
					</table>
				{/if}
			</div>
		</div>

		<div class="flex gap-2">
			<button class="btn btn-outline btn-sm" on:click={load}>Refresh</button>
		</div>
	{/if}
</div>
