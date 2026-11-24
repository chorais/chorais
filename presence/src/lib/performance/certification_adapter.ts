/**
 * Performance Certification Adapter for CEIT-2.8.10
 * 
 * Connects frontend to backend performance certification APIs.
 * Handles data fetching, transformations, and error handling.
 */

import { env } from '$env/dynamic/public';
import { apiFetch } from '../api/csrf';
import { SurfaceHttpError } from '$lib/api/surface';

// Relative base so calls stay same-origin: the Vite dev/preview proxy
// (vite.config.ts) routes /api to the backend via VITE_API_ENDPOINT.
const API_BASE = env.PUBLIC_API_BASE || '';

export interface PerformanceMetric {
	category: string;
	latency: {
		p50: number;
		p90: number;
		p95: number;
		p99: number;
		p999: number;
		min: number;
		max: number;
	};
	throughput: {
		ops_per_sec: number;
		ops_per_min: number;
		ops_per_hour: number;
		sustained_throughput: number;
		burst_throughput: number;
	};
	error_rate_percent: number;
	cache_hit_rate: number;
	measured_at: string;
	node_id?: string;
	provider_id?: string;
	subsystem?: string;
}

export interface CertificationScore {
	certification_level: string;
	overall_score: number;
	routing_score: number;
	schema_validation_score: number;
	certification_validation_score: number;
	provenance_replay_score: number;
	fastlane_cache_score: number;
	provider_runtime_score: number;
	distributed_latency_score: number;
	envelope_processing_score: number;
	governance_enforcement_score: number;
	observability_score: number;
	slo_compliance_percent: number;
	measured_at: string;
}

export interface LoadTestResult {
	test_id: string;
	scenario_id: string;
	duration_seconds: number;
	total_operations: number;
	total_errors: number;
	metrics: Record<string, PerformanceMetric>;
	peak_concurrent_operations: number;
	started_at: string;
}

export interface StressTestResult {
	test_id: string;
	stress_types: string[];
	duration_seconds: number;
	total_operations: number;
	total_errors: number;
	metrics_before: Record<string, PerformanceMetric>;
	metrics_after: Record<string, PerformanceMetric>;
	degradation_percent: Record<string, number>;
	started_at: string;
}

export interface PerformanceDashboard {
	certification: CertificationScore | null;
	metrics: Record<string, PerformanceMetric>;
	timestamp: string;
}

class PerformanceCertificationAdapter {
	/**
	 * Add a performance metric.
	 */
	async addMetric(metric: Partial<PerformanceMetric>): Promise<{ status: string; metric_id: string }> {
		const response = await apiFetch(`${API_BASE}/api/performance/certification/metrics`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(metric),
		});

		if (!response.ok) {
			throw new Error(`Failed to add metric: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get latest performance metrics for a category.
	 */
	async getMetrics(
		category: string,
		nodeId?: string,
		providerId?: string
	): Promise<PerformanceMetric> {
		const params = new URLSearchParams();
		if (nodeId) params.append('node_id', nodeId);
		if (providerId) params.append('provider_id', providerId);

		const response = await fetch(
			`${API_BASE}/api/performance/certification/metrics/${category}?${params}`,
			{
				method: 'GET',
			}
		);

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get metrics: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get historical metrics.
	 */
	async getHistoricalMetrics(
		category: string,
		nodeId?: string,
		providerId?: string,
		limit: number = 100
	): Promise<{ category: string; count: number; metrics: PerformanceMetric[] }> {
		const params = new URLSearchParams();
		if (nodeId) params.append('node_id', nodeId);
		if (providerId) params.append('provider_id', providerId);
		params.append('limit', limit.toString());

		const response = await fetch(
			`${API_BASE}/api/performance/certification/metrics/${category}/history?${params}`,
			{
				method: 'GET',
			}
		);

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get historical metrics: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Certify performance.
	 */
	async certifyPerformance(nodeId?: string): Promise<CertificationScore> {
		const params = nodeId ? `?node_id=${nodeId}` : '';

		const response = await apiFetch(`${API_BASE}/api/performance/certification/certify${params}`, {
			method: 'POST',
		});

		if (!response.ok) {
			throw new Error(`Failed to certify performance: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get certification score.
	 */
	async getCertificationScore(nodeId?: string): Promise<CertificationScore> {
		const params = nodeId ? `?node_id=${nodeId}` : '';

		const response = await fetch(`${API_BASE}/api/performance/certification/score${params}`, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get certification score: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Run load test.
	 */
	async runLoadTest(scenario: {
		scenario_id: string;
		initial_concurrent_operations: number;
		max_concurrent_operations: number;
		ramp_up_seconds: number;
		sustain_seconds: number;
		ramp_down_seconds: number;
		target_operations: string[];
	}): Promise<{ test_id: string; scenario_id: string; status: string }> {
		const response = await apiFetch(`${API_BASE}/api/performance/load/test`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(scenario),
		});

		if (!response.ok) {
			throw new Error(`Failed to run load test: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get load test result.
	 */
	async getLoadTestResult(testId: string): Promise<LoadTestResult> {
		const response = await fetch(`${API_BASE}/api/performance/load/test/${testId}`, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get load test result: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Run stress test.
	 */
	async runStressTest(request: {
		stress_types: string[];
		duration_seconds: number;
	}): Promise<{ test_id: string; stress_types: string[]; status: string }> {
		const response = await apiFetch(`${API_BASE}/api/performance/stress/test`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(request),
		});

		if (!response.ok) {
			throw new Error(`Failed to run stress test: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get stress test result.
	 */
	async getStressTestResult(testId: string): Promise<StressTestResult> {
		const response = await fetch(`${API_BASE}/api/performance/stress/test/${testId}`, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get stress test result: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get performance dashboard.
	 */
	async getDashboard(nodeId?: string): Promise<PerformanceDashboard> {
		const endpoint = nodeId
			? `${API_BASE}/api/performance/dashboard/node/${nodeId}`
			: `${API_BASE}/api/performance/dashboard`;

		const response = await fetch(endpoint, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get dashboard: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * List performance profiles.
	 */
	async listProfiles(): Promise<{ profiles: string[]; active: string }> {
		const response = await fetch(`${API_BASE}/api/performance/profiles`, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to list profiles: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Get performance profile.
	 */
	async getProfile(profileName: string): Promise<any> {
		const response = await fetch(`${API_BASE}/api/performance/profiles/${profileName}`, {
			method: 'GET',
		});

		if (!response.ok) {
			throw new SurfaceHttpError(response.status, `Failed to get profile: ${response.statusText}`);
		}

		return response.json();
	}

	/**
	 * Activate performance profile.
	 */
	async activateProfile(profileName: string): Promise<{ active: string }> {
		const response = await apiFetch(`${API_BASE}/api/performance/profiles/${profileName}/activate`, {
			method: 'PUT',
		});

		if (!response.ok) {
			throw new Error(`Failed to activate profile: ${response.statusText}`);
		}

		return response.json();
	}
}

export const performanceAdapter = new PerformanceCertificationAdapter();
