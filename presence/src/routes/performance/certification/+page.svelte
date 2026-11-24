<script lang="ts">
	import { onMount } from 'svelte';
	import { SurfaceHttpError } from '$lib/api/surface';
	import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';
	import {
		certificationScore,
		certificationLevel,
		sloCompliance,
		categoryScores,
		refreshDashboard,
		loadProfiles,
		activeProfile,
		availableProfiles,
		changeProfile,
		errorMessage,
		clearError
	} from '$lib/performance/certification_stores';

	let autoRefresh = true;
	let refreshInterval = 5000;
	let refreshTimer: NodeJS.Timeout;
	let selectedNode: string | null = null;
	// Truthful-unknown (P6, DEMO-AL:1-P6-OPEN-01): certification is a DEMO-AL:4
	// surface — a 404 from the operator origin renders UNKNOWN, never an error
	// banner and never fabricated evidence.
	let unknownReason: string | null = null;

	// The stores rethrow 404s (Truthful Unknown); all other failures stay in
	// the stores' errorMessage. Catch the 404 here and render UNKNOWN.
	async function safeRefreshDashboard() {
		try {
			await refreshDashboard(selectedNode ?? undefined);
		} catch (err) {
			if (err instanceof SurfaceHttpError && err.status === 404) {
				unknownReason = '/api/performance/dashboard is not served by the operator origin';
			}
		}
	}

	onMount(async () => {
		// Initial load
		await safeRefreshDashboard();
		if (!unknownReason) {
			try {
				await loadProfiles();
			} catch (err) {
				if (err instanceof SurfaceHttpError && err.status === 404) {
					unknownReason = '/api/performance/profiles is not served by the operator origin';
				}
			}
		}

		// Set up auto-refresh (skip pointless polling once the surface is Unknown)
		if (autoRefresh && !unknownReason) {
			refreshTimer = setInterval(() => {
				if (unknownReason) return;
				safeRefreshDashboard();
			}, refreshInterval);
		}

		return () => {
			if (refreshTimer) clearInterval(refreshTimer);
		};
	});

	function handleAutoRefreshChange() {
		if (autoRefresh && !unknownReason) {
			refreshTimer = setInterval(() => {
				if (unknownReason) return;
				safeRefreshDashboard();
			}, refreshInterval);
		} else if (refreshTimer) {
			clearInterval(refreshTimer);
		}
	}

	function handleRefreshIntervalChange() {
		if (refreshTimer) clearInterval(refreshTimer);
		if (autoRefresh && !unknownReason) {
			refreshTimer = setInterval(() => {
				if (unknownReason) return;
				safeRefreshDashboard();
			}, refreshInterval);
		}
	}

	function handleProfileChange() {
		if ($activeProfile) {
			changeProfile($activeProfile);
		}
	}

	function getScoreColor(score: number): string {
		if (score >= 90) return '#3DD598';
		if (score >= 70) return '#3B82F6';
		if (score >= 50) return '#F5A623';
		return '#FF5B6E';
	}

	function getScoreLabel(score: number): string {
		if (score >= 90) return 'Excellent';
		if (score >= 70) return 'Good';
		if (score >= 50) return 'Fair';
		return 'Poor';
	}
</script>

<div class="performance-certification">
	<div class="header">
		<h1>Performance Certification</h1>
		<div class="header-controls">
			<label>
				<input type="checkbox" bind:checked={autoRefresh} on:change={handleAutoRefreshChange} />
				Auto Refresh
			</label>
			<select bind:value={refreshInterval} on:change={handleRefreshIntervalChange} disabled={!autoRefresh}>
				<option value={1000}>1s</option>
				<option value={5000}>5s</option>
				<option value={10000}>10s</option>
				<option value={30000}>30s</option>
			</select>
			<button on:click={safeRefreshDashboard}>Refresh Now</button>
		</div>
	</div>

	{#if unknownReason}
		<SurfaceUnknown
			title="Performance certification"
			reason={unknownReason}
			detail="Certification views must derive exclusively from recorded evidence and governed determinations (CAND-0146-D1 D6). No evidence source is served by the operator origin, so this surface renders Unknown."
		/>
	{:else}
	{#if $errorMessage}
		<div class="error-banner">
			<div class="error-text">{$errorMessage}</div>
			<button class="close-btn" on:click={clearError}>×</button>
		</div>
	{/if}

	<div class="profile-selector">
		<label>Active Profile:</label>
		<select bind:value={$activeProfile} on:change={handleProfileChange}>
			{#each $availableProfiles as profile}
				<option value={profile}>{profile}</option>
			{/each}
		</select>
	</div>

	{#if $certificationScore}
		<div class="certification-overview">
			<div class="overall-score">
				<div class="score-circle" style="--score-color: {getScoreColor($certificationScore.overall_score)}">
					<div class="score-value">{$certificationScore.overall_score.toFixed(1)}</div>
					<div class="score-label">Overall Score</div>
				</div>
				<div class="score-details">
					<div class="detail-row">
						<span>Certification Level:</span>
						<strong>{$certificationLevel}</strong>
					</div>
					<div class="detail-row">
						<span>SLO Compliance:</span>
						<strong>{$sloCompliance.toFixed(1)}%</strong>
					</div>
					<div class="detail-row">
						<span>Last Updated:</span>
						<strong>{new Date($certificationScore.measured_at).toLocaleTimeString()}</strong>
					</div>
				</div>
			</div>

			<div class="category-scores">
				<h2>Category Performance</h2>
				<div class="scores-grid">
					{#each Object.entries($categoryScores) as [category, score]}
						<div class="score-card">
							<div class="category-name">{category.replace(/_/g, ' ')}</div>
							<div class="score-bar">
								<div
									class="score-fill"
									style="width: {score}%; background-color: {getScoreColor(score)}"
								/>
							</div>
							<div class="score-text">
								<span class="score-number">{score.toFixed(1)}</span>
								<span class="score-label">{getScoreLabel(score)}</span>
							</div>
						</div>
					{/each}
				</div>
			</div>

			<div class="certification-status">
				<h2>Certification Status</h2>
				<table>
					<tr>
						<td>Certification Level</td>
						<td><strong>{$certificationLevel}</strong></td>
					</tr>
					<tr>
						<td>SLO Compliance</td>
						<td><strong>{$sloCompliance.toFixed(1)}%</strong></td>
					</tr>
					<tr>
						<td>Overall Score</td>
						<td><strong>{$certificationScore.overall_score.toFixed(2)}</strong></td>
					</tr>
					<tr>
						<td>Routing Performance</td>
						<td>{$certificationScore.routing_score.toFixed(1)}</td>
					</tr>
					<tr>
						<td>Cache Performance</td>
						<td>{$certificationScore.fastlane_cache_score.toFixed(1)}</td>
					</tr>
					<tr>
						<td>Distributed Latency</td>
						<td>{$certificationScore.distributed_latency_score.toFixed(1)}</td>
					</tr>
				</table>
			</div>
		</div>
	{:else}
		<div class="loading">Loading certification data...</div>
	{/if}
	{/if}
</div>

<style>
	.performance-certification {
		padding: 2rem;
	}

	.header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 2rem;
		border-bottom: 2px solid rgba(85, 216, 255, 0.15);
		padding-bottom: 1rem;
	}

	.header h1 {
		margin: 0;
		font-size: 2rem;
		color: var(--lattice-silver);
	}

	.header-controls {
		display: flex;
		gap: 1rem;
		align-items: center;
	}

	.header-controls label {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		cursor: pointer;
	}

	.header-controls input[type='checkbox'] {
		cursor: pointer;
	}

	.header-controls select {
		padding: 0.5rem;
		border: 1px solid rgba(85, 216, 255, 0.15);
		border-radius: 0.375rem;
	}

	.header-controls button {
		padding: 0.5rem 1rem;
		background-color: var(--lattice-blue);
		color: var(--lattice-silver);
		border: none;
		border-radius: 0.375rem;
		cursor: pointer;
	}

	.header-controls button:hover {
		background-color: var(--lattice-blue);
	}

	.error-banner {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 1rem;
		background-color: rgba(255, 91, 110, 0.08);
		border: 1px solid rgba(255, 91, 110, 0.4);
		border-radius: 0.375rem;
		margin-bottom: 1rem;
		color: var(--danger);
	}

	.close-btn {
		background: none;
		border: none;
		font-size: 1.5rem;
		cursor: pointer;
		color: var(--danger);
	}

	.profile-selector {
		margin-bottom: 1.5rem;
		display: flex;
		align-items: center;
		gap: 1rem;
	}

	.profile-selector select {
		padding: 0.5rem;
		border: 1px solid rgba(85, 216, 255, 0.15);
		border-radius: 0.375rem;
	}

	.certification-overview {
		display: grid;
		gap: 2rem;
	}

	.overall-score {
		display: flex;
		gap: 2rem;
		padding: 2rem;
		background-color: rgba(15, 39, 71, 0.65);
		border-radius: 0.5rem;
		border: 1px solid rgba(85, 216, 255, 0.15);
	}

	.score-circle {
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		width: 150px;
		height: 150px;
		border-radius: 50%;
		background: linear-gradient(135deg, var(--score-color) 0%, rgba(255, 255, 255, 0.1) 100%);
		color: var(--lattice-silver);
	}

	.score-value {
		font-size: 2.5rem;
		font-weight: bold;
	}

	.score-label {
		font-size: 0.875rem;
		opacity: 0.9;
	}

	.score-details {
		flex: 1;
		display: flex;
		flex-direction: column;
		gap: 1rem;
	}

	.detail-row {
		display: flex;
		justify-content: space-between;
		padding: 0.5rem 0;
	}

	.category-scores {
		padding: 2rem;
		background-color: rgba(15, 39, 71, 0.65);
		border-radius: 0.5rem;
		border: 1px solid rgba(85, 216, 255, 0.15);
	}

	.category-scores h2 {
		margin-top: 0;
		margin-bottom: 1.5rem;
		color: var(--lattice-silver);
	}

	.scores-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
		gap: 1rem;
	}

	.score-card {
		padding: 1rem;
		background-color: rgba(6, 19, 38, 0.5);
		border: 1px solid rgba(85, 216, 255, 0.15);
		border-radius: 0.375rem;
	}

	.category-name {
		font-weight: 600;
		margin-bottom: 0.5rem;
		color: var(--lattice-silver);
		text-transform: capitalize;
	}

	.score-bar {
		width: 100%;
		height: 8px;
		background-color: rgba(85, 216, 255, 0.15);
		border-radius: 4px;
		overflow: hidden;
		margin-bottom: 0.5rem;
	}

	.score-fill {
		height: 100%;
		transition: width 0.3s ease;
	}

	.score-text {
		display: flex;
		justify-content: space-between;
		font-size: 0.875rem;
		color: var(--structural-steel);
	}

	.score-number {
		font-weight: 600;
		color: var(--lattice-silver);
	}

	.certification-status {
		padding: 2rem;
		background-color: rgba(15, 39, 71, 0.65);
		border-radius: 0.5rem;
		border: 1px solid rgba(85, 216, 255, 0.15);
	}

	.certification-status h2 {
		margin-top: 0;
		margin-bottom: 1rem;
		color: var(--lattice-silver);
	}

	table {
		width: 100%;
		border-collapse: collapse;
	}

	table tr {
		border-bottom: 1px solid rgba(85, 216, 255, 0.15);
	}

	table td {
		padding: 0.75rem 0;
		color: var(--lattice-silver);
	}

	table tr:last-child {
		border-bottom: none;
	}

	.loading {
		text-align: center;
		padding: 2rem;
		color: var(--structural-steel);
	}
</style>
