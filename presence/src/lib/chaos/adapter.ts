/**
 * Chaos adapter for Presence frontend (CEIT-2.8.5.4 Phase 4).
 * Handles chaos scenarios, events, and live updates.
 */

import { apiFetch } from '../api/csrf';
import { SurfaceHttpError } from '../api/surface';

export enum ChaosSeverity {
  INFO = 'info',
  WARN = 'warn',
  CRITICAL = 'critical',
}

export enum ChaosStatus {
  CREATED = 'created',
  RUNNING = 'running',
  COMPLETED = 'completed',
  FAILED = 'failed',
  CANCELLED = 'cancelled',
}

export enum ChaosEventType {
  // Node chaos
  NODE_FAILURE = 'node_failure',
  NODE_RESTART = 'node_restart',
  NODE_PARTITION = 'node_partition',
  NODE_ISOLATION = 'node_isolation',
  NODE_FLAPPING = 'node_flapping',
  NODE_TRUST_COLLAPSE = 'node_trust_collapse',
  NODE_POSTURE_DEGRADE = 'node_posture_degrade',
  
  // Routing chaos
  EDGE_REMOVAL = 'edge_removal',
  EDGE_CORRUPTION = 'edge_corruption',
  ROUTING_PLAN_CORRUPTION = 'routing_plan_corruption',
  ROUTING_GRAPH_MUTATION = 'routing_graph_mutation',
  ROUTING_MISDIRECTION = 'routing_misdirection',
  
  // Provenance chaos
  CHAIN_CORRUPTION = 'chain_corruption',
  CHAIN_REPLAY_FAILURE = 'chain_replay_failure',
  EVENT_STORM = 'event_storm',
  PROVENANCE_POISONING = 'provenance_poisoning',
  
  // Certification chaos
  CERT_REVOCATION_STORM = 'cert_revocation_storm',
  CERT_EXPIRY_CASCADE = 'cert_expiry_cascade',
  CERT_INVALID_SIGNATURE = 'cert_invalid_signature',
  
  // Fastlane chaos
  CACHE_POISONING = 'cache_poisoning',
  CACHE_TTL_COLLAPSE = 'cache_ttl_collapse',
  CACHE_MTIME_CORRUPTION = 'cache_mtime_corruption',
  CACHE_INVALIDATION_STORM = 'cache_invalidation_storm',
}

export interface ChaosScenario {
  scenario_id: string;
  name: string;
  description: string;
  chaos_type: string;
  status: ChaosStatus;
  severity: ChaosSeverity;
  created_at_utc: string;
  started_at_utc?: string;
  completed_at_utc?: string;
  event_count: number;
  affected_nodes: string[];
  affected_subsystems: string[];
}

export interface ChaosEvent {
  event_id: string;
  event_type: ChaosEventType;
  severity: ChaosSeverity;
  timestamp_utc: string;
  affected_nodes: string[];
  affected_subsystems: string[];
  description: string;
  scenario_id: string;
}

export interface ChaosTestResult {
  scenario_id: string;
  name: string;
  duration_seconds: number;
  total_events: number;
  successful_events: number;
  failed_events: number;
  nodes_affected: number;
  edges_affected: number;
  chains_affected: number;
  certs_affected: number;
  subsystem_failure_rates: Record<string, number>;
  success: boolean;
  failure_reason?: string;
  affected_nodes: string[];
  affected_subsystems: string[];
  completed_at_utc: string;
}

export interface ChaosOverview {
  active_scenarios: ChaosScenario[];
  completed_scenarios: ChaosScenario[];
  latest_events: ChaosEvent[];
  stats: {
    total_scenarios: number;
    total_events: number;
    total_nodes_affected: number;
    total_edges_affected: number;
  };
  timestamp_utc: string;
}

export class ChaosAdapter {
  private static readonly API_BASE = '/api/mesh/chaos';

  /**
   * Get overview of all chaos scenarios and events.
   */
  static async getOverview(): Promise<ChaosOverview> {
    const [scenarioResponse, eventResponse, statsResponse] = await Promise.all([
      fetch(`${this.API_BASE}/scenarios`),
      fetch(`${this.API_BASE}/events`),
      fetch(`${this.API_BASE}/stats`),
    ]);

    if (!scenarioResponse.ok) throw new SurfaceHttpError(scenarioResponse.status, 'Failed to fetch chaos scenarios');
    if (!eventResponse.ok) throw new SurfaceHttpError(eventResponse.status, 'Failed to fetch chaos events');
    if (!statsResponse.ok) throw new SurfaceHttpError(statsResponse.status, 'Failed to fetch chaos stats');

    const scenarios = await scenarioResponse.json();
    const events = await eventResponse.json();
    const stats = await statsResponse.json();

    const active_scenarios = scenarios.scenarios.filter(
      (s: ChaosScenario) => s.status === ChaosStatus.RUNNING
    );
    const completed_scenarios = scenarios.scenarios.filter(
      (s: ChaosScenario) => s.status === ChaosStatus.COMPLETED
    );

    return {
      active_scenarios,
      completed_scenarios,
      latest_events: events.events.slice(0, 10),
      stats,
      timestamp_utc: new Date().toISOString(),
    };
  }

  /**
   * Get all scenarios for a specific chaos type.
   */
  static async getScenariosByType(chaosType: string): Promise<ChaosScenario[]> {
    const response = await fetch(`${this.API_BASE}/scenarios`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Failed to fetch chaos scenarios');
    const data = await response.json();
    
    return data.scenarios.filter((s: ChaosScenario) => 
      s.chaos_type === chaosType || 
      s.affected_subsystems.some((sub: string) => 
        chaosType.toLowerCase().includes(sub)
      )
    );
  }

  /**
   * Get scenario details.
   */
  static async getScenario(scenarioId: string): Promise<ChaosScenario> {
    const response = await fetch(`${this.API_BASE}/scenarios/${scenarioId}`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Scenario not found');
    return response.json();
  }

  /**
   * Get scenario result.
   */
  static async getResult(scenarioId: string): Promise<ChaosTestResult> {
    const response = await fetch(`${this.API_BASE}/results/${scenarioId}`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Result not found');
    return response.json();
  }

  /**
   * Create a node chaos scenario.
   */
  static async createNodeChaos(
    name: string,
    affectedNodes: string[],
    chaosType: string = 'failure',
    durationSeconds: number = 60,
    failureRatePercent: number = 100
  ): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/node`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name,
        description: `Node chaos: ${chaosType}`,
        chaos_type: chaosType,
        affected_nodes: affectedNodes,
        duration_seconds: durationSeconds,
        failure_rate_percent: failureRatePercent,
      }),
    });
    if (!response.ok) throw new Error('Failed to create node chaos');
    return response.json();
  }

  /**
   * Create a routing chaos scenario.
   */
  static async createRoutingChaos(
    name: string,
    affectedEdges: [string, string][],
    chaosType: string = 'edge_removal',
    corruptionRatePercent: number = 50,
    durationSeconds: number = 60
  ): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/routing`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name,
        description: `Routing chaos: ${chaosType}`,
        chaos_type: chaosType,
        affected_edges: affectedEdges,
        corruption_rate_percent: corruptionRatePercent,
        duration_seconds: durationSeconds,
      }),
    });
    if (!response.ok) throw new Error('Failed to create routing chaos');
    return response.json();
  }

  /**
   * Create a provenance chaos scenario.
   */
  static async createProvenanceChaos(
    name: string,
    affectedChains: string[],
    chaosType: string = 'chain_corruption',
    corruptionRatePercent: number = 50,
    durationSeconds: number = 60
  ): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/provenance`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name,
        description: `Provenance chaos: ${chaosType}`,
        chaos_type: chaosType,
        affected_chains: affectedChains,
        corruption_rate_percent: corruptionRatePercent,
        event_storm_rate_eps: 1000.0,
        duration_seconds: durationSeconds,
      }),
    });
    if (!response.ok) throw new Error('Failed to create provenance chaos');
    return response.json();
  }

  /**
   * Create a certification chaos scenario.
   */
  static async createCertificationChaos(
    name: string,
    affectedNodes: string[],
    chaosType: string = 'revocation_storm',
    revocationRatePercent: number = 100,
    durationSeconds: number = 60
  ): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/certification`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name,
        description: `Certification chaos: ${chaosType}`,
        chaos_type: chaosType,
        affected_nodes: affectedNodes,
        revocation_rate_percent: revocationRatePercent,
        duration_seconds: durationSeconds,
      }),
    });
    if (!response.ok) throw new Error('Failed to create certification chaos');
    return response.json();
  }

  /**
   * Create a fastlane chaos scenario.
   */
  static async createFastlaneChaos(
    name: string,
    affectedNodes: string[],
    chaosType: string = 'cache_poisoning',
    poisonRatePercent: number = 50,
    durationSeconds: number = 60
  ): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/fastlane`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name,
        description: `Fastlane chaos: ${chaosType}`,
        chaos_type: chaosType,
        poison_rate_percent: poisonRatePercent,
        affected_nodes: affectedNodes,
        duration_seconds: durationSeconds,
      }),
    });
    if (!response.ok) throw new Error('Failed to create fastlane chaos');
    return response.json();
  }

  /**
   * Run a chaos scenario.
   */
  static async runScenario(scenarioId: string): Promise<ChaosScenario> {
    const response = await apiFetch(`${this.API_BASE}/scenarios/${scenarioId}/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
    });
    if (!response.ok) throw new Error('Failed to run scenario');
    return response.json();
  }

  /**
   * Get all scenarios.
   */
  static async getAllScenarios(): Promise<ChaosScenario[]> {
    const response = await fetch(`${this.API_BASE}/scenarios`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Failed to fetch chaos scenarios');
    const data = await response.json();
    return data.scenarios;
  }

  /**
   * Get all results.
   */
  static async getAllResults(): Promise<ChaosTestResult[]> {
    const response = await fetch(`${this.API_BASE}/results`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Failed to fetch chaos results');
    const data = await response.json();
    return data.results;
  }

  /**
   * Get chaos statistics.
   */
  static async getStats() {
    const response = await fetch(`${this.API_BASE}/stats`);
    if (!response.ok) throw new SurfaceHttpError(response.status, 'Failed to fetch chaos stats');
    return response.json();
  }

  /**
   * Delete all scenarios.
   */
  static async deleteAllScenarios(): Promise<void> {
    await apiFetch(`${this.API_BASE}/scenarios`, { method: 'DELETE' });
  }

  /**
   * Reset chaos store.
   */
  static async reset(): Promise<void> {
    await apiFetch(`${this.API_BASE}/reset`, { method: 'DELETE' });
  }
}
