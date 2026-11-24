/**
 * Performance Certification Stores for CEIT-2.8.10
 * 
 * Svelte stores for reactive state management of performance certification data.
 */

import { writable, derived } from 'svelte/store';
import { performanceAdapter, type CertificationScore, type PerformanceMetric, type PerformanceDashboard } from './certification_adapter';
import { SurfaceHttpError } from '$lib/api/surface';

/**
 * Store for certification score.
 */
export const certificationScore = writable<CertificationScore | null>(null);

/**
 * Store for performance metrics by category.
 */
export const performanceMetrics = writable<Record<string, PerformanceMetric>>({});

/**
 * Store for historical metrics.
 */
export const historicalMetrics = writable<Record<string, PerformanceMetric[]>>({});

/**
 * Store for dashboard data.
 */
export const dashboard = writable<PerformanceDashboard | null>(null);

/**
 * Store for active performance profile.
 */
export const activeProfile = writable<string>('baseline');

/**
 * Store for available performance profiles.
 */
export const availableProfiles = writable<string[]>([]);

/**
 * Store for load test status.
 */
export const loadTestStatus = writable<{ testId: string; status: string; progress: number } | null>(null);

/**
 * Store for stress test status.
 */
export const stressTestStatus = writable<{ testId: string; status: string; progress: number } | null>(null);

/**
 * Store for error messages.
 */
export const errorMessage = writable<string | null>(null);

/**
 * Derived store: certification level as human-readable string.
 */
export const certificationLevel = derived(certificationScore, ($score) => {
	if (!$score) return 'Unknown';
	return $score.certification_level.replace(/_/g, ' ').toUpperCase();
});

/**
 * Derived store: SLO compliance status.
 */
export const sloCompliance = derived(certificationScore, ($score) => {
	if (!$score) return 0;
	return $score.slo_compliance_percent;
});

/**
 * Derived store: Category scores summary.
 */
export const categoryScores = derived(certificationScore, ($score) => {
	if (!$score) return {};
	return {
		routing: $score.routing_score,
		schema_validation: $score.schema_validation_score,
		certification_validation: $score.certification_validation_score,
		provenance_replay: $score.provenance_replay_score,
		fastlane_cache: $score.fastlane_cache_score,
		provider_runtime: $score.provider_runtime_score,
		distributed_latency: $score.distributed_latency_score,
		envelope_processing: $score.envelope_processing_score,
		governance_enforcement: $score.governance_enforcement_score,
		observability: $score.observability_score,
	};
});

/**
 * Derived store: Latency percentiles summary.
 */
export const latencyPercentiles = derived(performanceMetrics, ($metrics) => {
	const routing = $metrics['routing']?.latency;
	if (!routing) return null;
	return {
		p50: routing.p50.toFixed(2),
		p90: routing.p90.toFixed(2),
		p95: routing.p95.toFixed(2),
		p99: routing.p99.toFixed(2),
	};
});

/**
 * Derived store: Throughput summary.
 */
export const throughputSummary = derived(performanceMetrics, ($metrics) => {
	const routing = $metrics['routing']?.throughput;
	if (!routing) return null;
	return {
		ops_per_sec: routing.ops_per_sec.toFixed(2),
		ops_per_min: routing.ops_per_min.toFixed(0),
		sustained: routing.sustained_throughput.toFixed(2),
	};
});

/**
 * Refresh certification score.
 */
export async function refreshCertificationScore(nodeId?: string): Promise<void> {
	try {
		const score = await performanceAdapter.getCertificationScore(nodeId);
		certificationScore.set(score);
		errorMessage.set(null);
	} catch (error) {
		errorMessage.set(`Failed to refresh certification score: ${error}`);
	}
}

/**
 * Refresh all dashboard data.
 */
export async function refreshDashboard(nodeId?: string): Promise<void> {
	try {
		const data = await performanceAdapter.getDashboard(nodeId);
		dashboard.set(data);
		certificationScore.set(data.certification);
		performanceMetrics.set(data.metrics);
		errorMessage.set(null);
	} catch (error) {
		// Truthful Unknown (DEMO-AL:1-P6-OPEN-01): a 404 means the capability
		// is not served by the operator origin — let the page render UNKNOWN
		// via <SurfaceUnknown> instead of an error banner.
		if (error instanceof SurfaceHttpError && error.status === 404) {
			throw error;
		}
		errorMessage.set(`Failed to refresh dashboard: ${error}`);
	}
}

/**
 * Load performance profiles.
 */
export async function loadProfiles(): Promise<void> {
	try {
		const { profiles, active } = await performanceAdapter.listProfiles();
		availableProfiles.set(profiles);
		activeProfile.set(active);
		errorMessage.set(null);
	} catch (error) {
		if (error instanceof SurfaceHttpError && error.status === 404) {
			throw error;
		}
		errorMessage.set(`Failed to load profiles: ${error}`);
	}
}

/**
 * Change active performance profile.
 */
export async function changeProfile(profileName: string): Promise<void> {
	try {
		await performanceAdapter.activateProfile(profileName);
		activeProfile.set(profileName);
		errorMessage.set(null);
	} catch (error) {
		errorMessage.set(`Failed to change profile: ${error}`);
	}
}

/**
 * Start load test.
 */
export async function startLoadTest(scenario: {
	scenario_id: string;
	initial_concurrent_operations: number;
	max_concurrent_operations: number;
	ramp_up_seconds: number;
	sustain_seconds: number;
	ramp_down_seconds: number;
	target_operations: string[];
}): Promise<string> {
	try {
		const result = await performanceAdapter.runLoadTest(scenario);
		loadTestStatus.set({ testId: result.test_id, status: result.status, progress: 0 });
		errorMessage.set(null);
		return result.test_id;
	} catch (error) {
		errorMessage.set(`Failed to start load test: ${error}`);
		throw error;
	}
}

/**
 * Poll load test progress.
 */
export async function pollLoadTestResult(testId: string): Promise<void> {
	try {
		// Poll every 2 seconds for 60 seconds
		for (let i = 0; i < 30; i++) {
			const result = await performanceAdapter.getLoadTestResult(testId);
			loadTestStatus.set({
				testId,
				status: 'completed',
				progress: 100,
			});
			errorMessage.set(null);
			return;
		}
	} catch (error) {
		errorMessage.set(`Failed to poll load test: ${error}`);
	}
}

/**
 * Start stress test.
 */
export async function startStressTest(request: {
	stress_types: string[];
	duration_seconds: number;
}): Promise<string> {
	try {
		const result = await performanceAdapter.runStressTest(request);
		stressTestStatus.set({ testId: result.test_id, status: result.status, progress: 0 });
		errorMessage.set(null);
		return result.test_id;
	} catch (error) {
		errorMessage.set(`Failed to start stress test: ${error}`);
		throw error;
	}
}

/**
 * Poll stress test progress.
 */
export async function pollStressTestResult(testId: string): Promise<void> {
	try {
		// Poll every 2 seconds for 60 seconds
		for (let i = 0; i < 30; i++) {
			const result = await performanceAdapter.getStressTestResult(testId);
			stressTestStatus.set({
				testId,
				status: 'completed',
				progress: 100,
			});
			errorMessage.set(null);
			return;
		}
	} catch (error) {
		errorMessage.set(`Failed to poll stress test: ${error}`);
	}
}

/**
 * Clear error message.
 */
export function clearError(): void {
	errorMessage.set(null);
}
