/**
 * Presence API client - REST endpoints for presence data
 */

export interface NodePresenceData {
  node_id: string;
  node_health: 'healthy' | 'degraded' | 'unhealthy';
  node_runtime_state: string;
  node_registry_state: Record<string, any>;
  node_observability_state: Record<string, any>;
  last_heartbeat: string;
  timestamp: string;
}

export interface ClusterPresenceData {
  mesh_id: string;
  cluster_size: number;
  nodes: NodePresenceData[];
  timestamp: string;
}

export interface PresenceHealthData {
  total_nodes: number;
  healthy_nodes: number;
  degraded_nodes: number;
  unhealthy_nodes: number;
  avg_response_time_ms: number;
  last_update: string;
}

export interface PresenceObservabilityData {
  total_events: number;
  events_per_second: number;
  error_rate: number;
  average_latency_ms: number;
  last_update: string;
}

const API_BASE = '/api';

/**
 * Get all node presence data
 */
export async function getNodePresence(baseUrl: string = ''): Promise<Record<string, NodePresenceData>> {
  const url = `${baseUrl}${API_BASE}/presence/nodes`;
  const response = await fetch(url, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to fetch node presence: ${response.status}`);
  }
  return response.json();
}

/**
 * Get specific node presence data
 */
export async function getNodePresenceById(nodeId: string, baseUrl: string = ''): Promise<NodePresenceData> {
  const url = `${baseUrl}${API_BASE}/presence/nodes/${encodeURIComponent(nodeId)}`;
  const response = await fetch(url, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to fetch node presence: ${response.status}`);
  }
  return response.json();
}

/**
 * Get cluster presence data
 */
export async function getClusterPresence(baseUrl: string = ''): Promise<ClusterPresenceData> {
  const url = `${baseUrl}${API_BASE}/presence/cluster`;
  const response = await fetch(url, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to fetch cluster presence: ${response.status}`);
  }
  return response.json();
}

/**
 * Get presence health summary
 */
export async function getPresenceHealth(baseUrl: string = ''): Promise<PresenceHealthData> {
  const url = `${baseUrl}${API_BASE}/presence/health`;
  const response = await fetch(url, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to fetch presence health: ${response.status}`);
  }
  return response.json();
}

/**
 * Get presence observability summary
 */
export async function getPresenceObservability(baseUrl: string = ''): Promise<PresenceObservabilityData> {
  const url = `${baseUrl}${API_BASE}/presence/observability`;
  const response = await fetch(url, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to fetch presence observability: ${response.status}`);
  }
  return response.json();
}
