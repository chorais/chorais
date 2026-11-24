/**
 * Mesh performance dashboard adapter (CEIT-2.8.5.2)
 * TypeScript client for performance metrics API
 */

import { SurfaceHttpError } from '$lib/api/surface';

export interface PerformanceMetric {
  metric_type: 'latency' | 'throughput' | 'validation_time' | 'cache_hit_rate' | 'error_rate';
  node_id: string;
  subsystem: 'routing' | 'schema' | 'certification' | 'fastlane' | 'provenance';
  value: number;
  unit: string;
  timestamp_utc: string;
  sample_count: number;
  min_value?: number;
  max_value?: number;
}

export interface NodePerformanceSummary {
  node_id: string;
  node_name: string;
  routing_latency_avg: number;
  routing_throughput: number;
  schema_validation_time: number;
  certification_validation_time: number;
  fastlane_hit_rate: number;
  provenance_event_time: number;
  error_rate: number;
  last_updated: string;
  sample_count: number;
}

export interface PerformanceDashboard {
  topology_id: string;
  total_nodes: number;
  avg_routing_latency: number;
  avg_schema_validation_time: number;
  avg_certification_validation_time: number;
  avg_fastlane_hit_rate: number;
  avg_provenance_event_time: number;
  avg_error_rate: number;
  node_summaries: NodePerformanceSummary[];
  metrics: PerformanceMetric[];
  timestamp_utc: string;
}

export interface SubsystemInfo {
  subsystems: string[];
  metric_types: string[];
}

/**
 * Evidence-based performance payload (AL4-WP-5) served at
 * `/api/performance/summary` (sutarti/web/performance.py). Every displayed
 * metric derives from recorded runtime evidence; fields without real
 * producers are declared in the `unavailable` register and never invented.
 */
export interface PerformanceExecutions {
  source: string;
  started_total: number | 'unknown';
  by_status: Record<string, number>;
  active: number;
  durations: Record<string, number | string>;
}

export interface PerformanceObservabilityTiming {
  source: string;
  events_total: number;
  first_event_at: string | null;
  last_event_at: string | null;
  events_last_hour: number;
  events_last_hour_derivation: string;
  event_rate_per_minute_over_uptime: number | 'unknown';
  event_rate_derivation: string;
}

export interface PerformanceTraceCorpus {
  available: boolean;
  total_traces: number | 'unknown';
  newest_created_at: string;
  note?: string;
}

export interface UnavailableMetric {
  metric: string;
  reason: string;
}

export interface PerformanceEvidence {
  source: string;
  node_id: string;
  uptime_seconds: number | 'unknown';
  executions: PerformanceExecutions;
  observability_timing: PerformanceObservabilityTiming;
  trace_corpus: PerformanceTraceCorpus;
  registry_convergence_freshness: string;
  unavailable: UnavailableMetric[];
  timestamp: string;
}

/** Render a truthful runtime value; absent values render the literal Unknown. */
export function renderEvidenceValue(value: number | string | null | undefined): string {
  if (value === null || value === undefined || value === 'unknown') {
    return 'Unknown';
  }
  return String(value);
}

/** Format uptime seconds as a human duration; unknown stays truthful. */
export function formatEvidenceUptime(seconds: number | 'unknown'): string {
  if (seconds === 'unknown' || !Number.isFinite(seconds) || seconds < 0) {
    return 'Unknown';
  }
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  if (days > 0) return `${days}d ${hours}h ${minutes}m`;
  if (hours > 0) return `${hours}h ${minutes}m`;
  if (minutes > 0) return `${minutes}m`;
  return `${seconds}s`;
}

/**
 * Performance dashboard API adapter
 */
export class PerformanceAdapter {
  static async getDashboard(): Promise<PerformanceDashboard> {
    const response = await fetch('/api/mesh/performance/dashboard');
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch dashboard: ${response.statusText}`);
    }
    return response.json();
  }

  static async getNodePerformance(nodeId: string): Promise<NodePerformanceSummary> {
    const response = await fetch(`/api/mesh/performance/dashboard/node/${nodeId}`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch node performance: ${response.statusText}`);
    }
    return response.json();
  }

  static async getNodeMetrics(
    nodeId: string,
    options?: {
      subsystem?: string;
      metric_type?: string;
      limit?: number;
    }
  ): Promise<{
    node_id: string;
    total_metrics: number;
    filtered_metrics: number;
    returned: number;
    metrics: PerformanceMetric[];
  }> {
    const params = new URLSearchParams();
    if (options?.subsystem) params.append('subsystem', options.subsystem);
    if (options?.metric_type) params.append('metric_type', options.metric_type);
    if (options?.limit) params.append('limit', options.limit.toString());

    const response = await fetch(
      `/api/mesh/performance/dashboard/node/${nodeId}/metrics?${params.toString()}`
    );
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch node metrics: ${response.statusText}`);
    }
    return response.json();
  }

  static async listSubsystems(): Promise<SubsystemInfo> {
    const response = await fetch('/api/mesh/performance/subsystems');
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch subsystems: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Format latency for display
   */
  static formatLatency(ms: number): string {
    if (ms < 1) {
      return `${(ms * 1000).toFixed(0)}µs`;
    } else if (ms < 1000) {
      return `${ms.toFixed(1)}ms`;
    } else {
      return `${(ms / 1000).toFixed(2)}s`;
    }
  }

  /**
   * Format throughput for display
   */
  static formatThroughput(opsPerSec: number): string {
    if (opsPerSec < 1000) {
      return `${opsPerSec.toFixed(1)} ops/s`;
    } else if (opsPerSec < 1000000) {
      return `${(opsPerSec / 1000).toFixed(1)}K ops/s`;
    } else {
      return `${(opsPerSec / 1000000).toFixed(1)}M ops/s`;
    }
  }

  /**
   * Format percentage for display
   */
  static formatPercentage(value: number): string {
    return `${value.toFixed(1)}%`;
  }

  /**
   * Get performance indicator color
   */
  static getPerformanceColor(
    metricType: 'latency' | 'throughput' | 'cache_hit_rate' | 'error_rate',
    value: number
  ): string {
    switch (metricType) {
      case 'latency':
        if (value < 10) return 'bg-green-100 text-green-800';
        if (value < 50) return 'bg-yellow-100 text-yellow-800';
        return 'bg-red-100 text-red-800';

      case 'throughput':
        if (value > 1000) return 'bg-green-100 text-green-800';
        if (value > 100) return 'bg-yellow-100 text-yellow-800';
        return 'bg-red-100 text-red-800';

      case 'cache_hit_rate':
        if (value > 80) return 'bg-green-100 text-green-800';
        if (value > 50) return 'bg-yellow-100 text-yellow-800';
        return 'bg-red-100 text-red-800';

      case 'error_rate':
        if (value < 1) return 'bg-green-100 text-green-800';
        if (value < 5) return 'bg-yellow-100 text-yellow-800';
        return 'bg-red-100 text-red-800';

      default:
        return 'bg-gray-100 text-gray-800';
    }
  }

  /**
   * Get trend indicator (⬆️ good, ⬇️ bad, etc.)
   */
  static getTrendIndicator(
    metricType: 'latency' | 'throughput' | 'cache_hit_rate' | 'error_rate',
    current: number,
    previous: number
  ): string {
    const diff = current - previous;
    const isGood = (mt: string, d: number) => {
      if (mt === 'throughput' || mt === 'cache_hit_rate') return d > 0;
      return d < 0; // latency and error_rate should decrease
    };

    if (diff === 0) return '→';
    if (isGood(metricType, diff)) return '⬆️';
    return '⬇️';
  }
}
