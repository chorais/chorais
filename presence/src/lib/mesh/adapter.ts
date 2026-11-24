/**
 * Mesh adapter for Presence frontend (CEIT-2.8.5.1).
 * Handles mesh topology, node details, and live updates.
 */

import { apiFetch } from '../api/csrf';
import { SurfaceHttpError } from '$lib/api/surface';

export enum NodeHealth {
  HEALTHY = 'healthy',
  DEGRADED = 'degraded',
  UNHEALTHY = 'unhealthy',
  UNKNOWN = 'unknown',
}

export enum NodePosture {
  PRODUCTION = 'production',
  STAGING = 'staging',
  RESTRICTED = 'restricted',
  AUDIT = 'audit',
  OPEN = 'open',
}

export enum NodeTrustRank {
  UNTRUSTED = 'untrusted',
  LOW = 'low',
  MEDIUM = 'medium',
  HIGH = 'high',
}

export enum CertificationStatus {
  ISSUED = 'issued',
  ACTIVE = 'active',
  REVOKED = 'revoked',
  EXPIRED = 'expired',
  SUSPENDED = 'suspended',
}

export enum FastlaneStatus {
  WARM = 'warm',
  COLD = 'cold',
  DEGRADED = 'degraded',
}

export interface NodeCapability {
  capability_id: string;
  capability_name: string;
  capability_version: string;
  provider_id?: string;
}

export interface RoutingEdge {
  source_node_id: string;
  target_node_id: string;
  edge_weight: number;
  edge_type: string;
  edge_metadata: Record<string, unknown>;
}

export interface CertificationMetadata {
  certificate_id: string;
  issuer_id: string;
  subject_id: string;
  status: CertificationStatus;
  issued_at: string;
  expires_at: string;
  chain_length: number;
  chain_hash: string;
}

export interface FastlaneMetadata {
  cache_status: FastlaneStatus;
  routing_cache_size: number;
  schema_cache_size: number;
  envelope_cache_size: number;
  certification_cache_size: number;
  plugin_metadata_cache_size: number;
  provenance_cache_size: number;
  cache_hit_rate: number;
  last_cache_update: string;
}

export interface ProvenanceSummary {
  chain_id: string;
  chain_length: number;
  earliest_entry?: string;
  latest_entry?: string;
  entry_types: string[];
  chain_hash: string;
}

export interface MeshNode {
  node_id: string;
  node_name: string;
  node_health: NodeHealth;
  node_posture: NodePosture;
  node_trust_rank: NodeTrustRank;
  node_capabilities: NodeCapability[];
  node_schema_version?: string;
  node_certification?: CertificationMetadata;
  node_fastlane?: FastlaneMetadata;
  routing_edges_outbound: RoutingEdge[];
  routing_edges_inbound: RoutingEdge[];
  node_provenance?: ProvenanceSummary;
  node_host: string;
  node_port: number;
  node_labels: Record<string, string>;
  last_heartbeat: string;
  created_at: string;
  updated_at: string;
  deterministic_hash: string;
}

export interface MeshTopology {
  topology_id: string;
  nodes: MeshNode[];
  captured_at: string;
  topology_hash: string;
}

export interface RoutingInfo {
  node_id: string;
  edges_outbound: Array<{
    source: string;
    target: string;
    weight: number;
    type: string;
    metadata: Record<string, unknown>;
  }>;
  edges_inbound: Array<{
    source: string;
    target: string;
    weight: number;
    type: string;
    metadata: Record<string, unknown>;
  }>;
  routing_plans: Array<{
    plan_id: string;
    source: string;
    target: string;
    path: string[];
    rbac_tier: string;
  }>;
}

/**
 * Mesh adapter for frontend operations.
 */
export class MeshAdapter {
  /**
   * Fetch mesh topology from backend.
   */
  static async getTopology(): Promise<MeshTopology> {
    const response = await fetch('/api/mesh/topology');
    if (!response.ok) {
      throw new Error(`Failed to fetch mesh topology: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Fetch specific topology by ID.
   */
  static async getTopologyById(topologyId: string): Promise<MeshTopology> {
    const response = await fetch(`/api/mesh/topology/${topologyId}`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch topology ${topologyId}`);
    }
    return response.json();
  }

  /**
   * List all mesh nodes with optional filtering.
   */
  static async listNodes(filters?: {
    health?: string;
    posture?: string;
    trust_rank?: string;
  }): Promise<{ nodes: MeshNode[]; total: number }> {
    const params = new URLSearchParams();
    if (filters?.health) params.append('health', filters.health);
    if (filters?.posture) params.append('posture', filters.posture);
    if (filters?.trust_rank) params.append('trust_rank', filters.trust_rank);

    const query = params.toString() ? `?${params.toString()}` : '';
    const response = await fetch(`/api/mesh/nodes${query}`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch nodes`);
    }
    return response.json();
  }

  /**
   * Fetch single node details.
   */
  static async getNode(nodeId: string): Promise<MeshNode> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Fetch routing information for a node.
   */
  static async getNodeRouting(nodeId: string): Promise<RoutingInfo> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}/routing`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch routing for node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Fetch certification metadata for a node.
   */
  static async getNodeCertification(nodeId: string): Promise<{
    node_id: string;
    certification: CertificationMetadata | null;
  }> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}/certification`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch certification for node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Fetch provenance chain for a node.
   */
  static async getNodeProvenance(nodeId: string): Promise<{
    node_id: string;
    provenance: ProvenanceSummary | null;
  }> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}/provenance`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch provenance for node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Fetch Fastlane cache status for a node.
   */
  static async getNodeFastlane(nodeId: string): Promise<{
    node_id: string;
    fastlane: FastlaneMetadata | null;
  }> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}/fastlane`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch fastlane for node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Fetch capabilities for a node.
   */
  static async getNodeCapabilities(nodeId: string): Promise<{
    node_id: string;
    capabilities: NodeCapability[];
    total: number;
  }> {
    const response = await fetch(`/api/mesh/nodes/${nodeId}/capabilities`);
    if (!response.ok) {
      throw new SurfaceHttpError(response.status, `Failed to fetch capabilities for node ${nodeId}`);
    }
    return response.json();
  }

  /**
   * Update mesh topology (admin only).
   */
  static async updateTopology(topology: MeshTopology): Promise<{
    topology_id: string;
    nodes_updated: number;
    topology_hash: string;
  }> {
    const response = await apiFetch('/api/mesh/topology', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(topology),
    });
    if (!response.ok) {
      throw new Error(`Failed to update topology`);
    }
    return response.json();
  }

  /**
   * Get health badge color for a node.
   */
  static getHealthColor(health: NodeHealth): string {
    switch (health) {
      case NodeHealth.HEALTHY:
        return '#10b981'; // green
      case NodeHealth.DEGRADED:
        return '#f59e0b'; // amber
      case NodeHealth.UNHEALTHY:
        return '#ef4444'; // red
      default:
        return '#6b7280'; // gray
    }
  }

  /**
   * Get trust rank color for a node.
   */
  static getTrustColor(trust: NodeTrustRank): string {
    switch (trust) {
      case NodeTrustRank.HIGH:
        return '#10b981'; // green
      case NodeTrustRank.MEDIUM:
        return '#3b82f6'; // blue
      case NodeTrustRank.LOW:
        return '#f59e0b'; // amber
      case NodeTrustRank.UNTRUSTED:
        return '#ef4444'; // red
      default:
        return '#6b7280'; // gray
    }
  }

  /**
   * Get posture icon for a node.
   */
  static getPostureIcon(posture: NodePosture): string {
    switch (posture) {
      case NodePosture.PRODUCTION:
        return '🏭';
      case NodePosture.STAGING:
        return '🧪';
      case NodePosture.RESTRICTED:
        return '🔒';
      case NodePosture.AUDIT:
        return '📋';
      case NodePosture.OPEN:
        return '🔓';
      default:
        return '?';
    }
  }

  /**
   * Format cache hit rate as percentage.
   */
  static formatCacheHitRate(rate: number): string {
    return `${Math.round(rate * 100)}%`;
  }

  /**
   * Check if certificate is currently valid.
   */
  static isCertificateValid(cert: CertificationMetadata): boolean {
    if (cert.status !== CertificationStatus.ACTIVE) {
      return false;
    }

    const now = new Date().getTime();
    const expiresAt = new Date(cert.expires_at).getTime();
    return now < expiresAt;
  }

  /**
   * Get days until certificate expiry.
   */
  static daysUntilExpiry(expiresAt: string): number {
    const now = new Date();
    const expiry = new Date(expiresAt);
    const diff = expiry.getTime() - now.getTime();
    return Math.ceil(diff / (1000 * 60 * 60 * 24));
  }
}

// Current topology store (for reactive updates)
let currentTopology: MeshTopology | null = null;

export function getCurrentTopology(): MeshTopology | null {
  return currentTopology;
}

export function setCurrentTopology(topology: MeshTopology | null): void {
  currentTopology = topology;
}
