/**
 * Truthful telemetry surface adapter (AL3-WP-3 Stream C).
 *
 * Types mirror the runtime-derived payload served by the operator origin at
 * `/api/telemetry/summary` (sutarti/web/telemetry.py, AL4-WP-1). Every field
 * is a real runtime value or the literal "unknown"; nothing is synthesised
 * here. Values that are absent render as UNKNOWN per the DEMO-AL:1 unknown-
 * state convention.
 */

export type TruthfulValue = number | string | null | undefined;

export interface TelemetryObservability {
  source: string;
  total_events: number;
  by_event_type: Record<string, number>;
  by_level: Record<string, number>;
  by_component: Record<string, number>;
  last_event_at: string;
  live_feed_subscribers: number;
}

export interface TelemetryExecutionState {
  source: string;
  started_total: number | 'unknown';
  active: number | 'unknown';
}

/** Engine telemetry is declared unavailable at the origin; rendered as UNKNOWN. */
export interface EngineTelemetryStatus {
  present_at_origin: boolean;
  state: 'unknown';
  reason: string;
  authority: string;
}

export interface TelemetrySummary {
  source: string;
  node_id: string;
  health_status: string;
  uptime_seconds: number | 'unknown';
  observability: TelemetryObservability;
  executions: TelemetryExecutionState;
  engine_telemetry: EngineTelemetryStatus;
  timestamp: string;
}

/**
 * Render a truthful runtime value for display: null/undefined/'unknown'
 * render as the literal UNKNOWN — never a placeholder or synthetic value.
 */
export function renderValue(value: TruthfulValue): string {
  if (value === null || value === undefined || value === 'unknown') {
    return 'Unknown';
  }
  return String(value);
}

/** Format uptime seconds as a human duration; unknown values stay truthful. */
export function formatUptime(seconds: number | 'unknown'): string {
  if (seconds === 'unknown') return 'Unknown';
  if (!Number.isFinite(seconds) || seconds < 0) return 'Unknown';
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  if (days > 0) return `${days}d ${hours}h ${minutes}m`;
  if (hours > 0) return `${hours}h ${minutes}m`;
  if (minutes > 0) return `${minutes}m`;
  return `${seconds}s`;
}

/** Format an ISO timestamp for display; unknown/absent values stay truthful. */
export function formatTimestamp(value: string | null | undefined): string {
  if (!value || value === 'unknown') return 'Unknown';
  const parsed = new Date(value);
  if (Number.isNaN(parsed.getTime())) return value;
  return parsed.toLocaleString();
}
