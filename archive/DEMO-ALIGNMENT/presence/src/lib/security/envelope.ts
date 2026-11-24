/**
 * Unified Runtime Security Envelope for Presence (CEIT-2.8.4.8)
 *
 * TypeScript implementation mirroring backend envelope.py
 * Provides deterministic, auditable security context for all Presence requests/responses.
 */

import { v4 as uuid } from 'uuid';
import crypto from 'crypto';

// ============================================================================
// Enums
// ============================================================================

export enum RateLimitTier {
  IP = 'ip',
  SESSION = 'session',
  USER = 'user',
  PLUGIN = 'plugin',
  WEBSOCKET = 'websocket',
  DISTRIBUTED = 'distributed',
}

export enum TrustRank {
  UNTRUSTED = 'untrusted',
  PROVISIONAL = 'provisional',
  TRUSTED = 'trusted',
  VERIFIED = 'verified',
}

export enum PostureState {
  SECURE = 'secure',
  DEGRADED = 'degraded',
  COMPROMISED = 'compromised',
}

export enum GovernanceDecision {
  APPROVED = 'approved',
  CONDITIONAL = 'conditional',
  DENIED = 'denied',
  PENDING = 'pending',
}

// ============================================================================
// Request Envelope
// ============================================================================

export interface SecurityEnvelopeRequest {
  // Identity & Session
  request_id: string;
  session_id: string | null;
  user_id: string | null;
  caller_roles: string[];

  // CSRF & Token
  csrf_token: string | null;
  csrf_validated: boolean;

  // Rate Limiting
  rate_limit_tier: RateLimitTier;
  rate_limit_remaining: number;
  rate_limit_reset_at: number;

  // Trust & Posture
  trust_rank: TrustRank;
  posture: PostureState;
  ip_address: string | null;
  user_agent: string | null;
  fingerprint: string | null;

  // Governance & Compliance
  governance_decisions: Record<string, GovernanceDecision>;
  governance_context: Record<string, any>;
  compliance_tags: string[];

  // Provenance & Audit
  provenance_chain_id: string | null;
  audit_log_id: string | null;
  operation_id: string;
  parent_operation_id: string | null;

  // Metadata
  timestamp_utc: string;
  schema_version: string;
  deterministic_hash: string;
}

export interface SecurityEnvelopeResponse {
  // Correlation
  request_id: string;
  response_id: string;

  // Security Context
  session_id: string | null;
  user_id: string | null;
  operation_id: string | null;

  // Results & Status
  status: 'success' | 'partial' | 'failed' | 'degraded';
  success: boolean;
  error_code: string | null;
  error_message: string | null;
  execution_time_ms: number;

  // RBAC & Governance
  caller_roles: string[];
  governance_decisions: Record<string, string>;
  enforcement_points: string[];

  // Provenance & Audit
  provenance_id: string | null;
  audit_log_id: string | null;
  audit_entries: number;

  // Data Integrity
  result_hash: string | null;
  deterministic_hash: string;

  // Metadata
  timestamp_utc: string;
  schema_version: string;
}

// ============================================================================
// Envelope Utilities
// ============================================================================

/**
 * Sort object keys recursively for deterministic JSON
 */
function sortObject(obj: any): any {
  if (Array.isArray(obj)) {
    return obj.map(sortObject);
  }
  if (obj !== null && typeof obj === 'object') {
    const sorted: any = {};
    Object.keys(obj)
      .sort()
      .forEach(key => {
        sorted[key] = sortObject(obj[key]);
      });
    return sorted;
  }
  return obj;
}

/**
 * Convert envelope to deterministic JSON string
 */
export function envelopeToJson(
  envelope: SecurityEnvelopeRequest | SecurityEnvelopeResponse,
  includeHash: boolean = true
): string {
  const sorted = sortObject(envelope);
  if (!includeHash) {
    delete sorted.deterministic_hash;
  }
  return JSON.stringify(sorted);
}

/**
 * Compute SHA-256 hash of envelope
 */
export function computeEnvelopeHash(
  envelope: SecurityEnvelopeRequest | SecurityEnvelopeResponse
): string {
  const json = envelopeToJson(envelope, false);
  return crypto.createHash('sha256').update(json).digest('hex');
}

/**
 * Validate envelope integrity hash
 */
export function validateEnvelopeHash(
  envelope: SecurityEnvelopeRequest | SecurityEnvelopeResponse
): boolean {
  const computed = computeEnvelopeHash(envelope);
  return computed === envelope.deterministic_hash;
}

// ============================================================================
// Factory Functions
// ============================================================================

/**
 * Create request envelope
 */
export function createRequestEnvelope(
  overrides?: Partial<SecurityEnvelopeRequest>
): SecurityEnvelopeRequest {
  const envelope: SecurityEnvelopeRequest = {
    request_id: uuid(),
    session_id: null,
    user_id: null,
    caller_roles: [],
    csrf_token: null,
    csrf_validated: false,
    rate_limit_tier: RateLimitTier.IP,
    rate_limit_remaining: 0,
    rate_limit_reset_at: 0,
    trust_rank: TrustRank.UNTRUSTED,
    posture: PostureState.DEGRADED,
    ip_address: null,
    user_agent: null,
    fingerprint: null,
    governance_decisions: {},
    governance_context: {},
    compliance_tags: [],
    provenance_chain_id: null,
    audit_log_id: null,
    operation_id: uuid(),
    parent_operation_id: null,
    timestamp_utc: new Date().toISOString(),
    schema_version: '1.0.0',
    deterministic_hash: '',
    ...overrides,
  };

  // Compute hash
  envelope.deterministic_hash = computeEnvelopeHash(envelope);
  return envelope;
}

/**
 * Create response envelope
 */
export function createResponseEnvelope(
  requestId: string,
  overrides?: Partial<SecurityEnvelopeResponse>
): SecurityEnvelopeResponse {
  const envelope: SecurityEnvelopeResponse = {
    request_id: requestId,
    response_id: uuid(),
    session_id: null,
    user_id: null,
    operation_id: null,
    status: 'success',
    success: true,
    error_code: null,
    error_message: null,
    execution_time_ms: 0,
    caller_roles: [],
    governance_decisions: {},
    enforcement_points: [],
    provenance_id: null,
    audit_log_id: null,
    audit_entries: 0,
    result_hash: null,
    timestamp_utc: new Date().toISOString(),
    schema_version: '1.0.0',
    deterministic_hash: '',
    ...overrides,
  };

  // Compute hash
  envelope.deterministic_hash = computeEnvelopeHash(envelope);
  return envelope;
}

// ============================================================================
// Role & Permission Helpers
// ============================================================================

export function hasRole(envelope: SecurityEnvelopeRequest, role: string): boolean {
  return envelope.caller_roles.includes(role);
}

export function hasPermission(
  envelope: SecurityEnvelopeRequest,
  permission: string,
  minRole: string = 'operator'
): boolean {
  const roleHierarchy: Record<string, number> = {
    viewer: 0,
    operator: 1,
    admin: 2,
  };

  const minLevel = roleHierarchy[minRole] ?? 0;

  for (const role of envelope.caller_roles) {
    const level = roleHierarchy[role] ?? 0;
    if (level >= minLevel) {
      return true;
    }
  }

  return false;
}

// ============================================================================
// Global Context (for SvelteKit)
// ============================================================================

let currentEnvelope: SecurityEnvelopeRequest | null = null;

export function getCurrentEnvelope(): SecurityEnvelopeRequest | null {
  return currentEnvelope;
}

export function setCurrentEnvelope(envelope: SecurityEnvelopeRequest): void {
  currentEnvelope = envelope;
}

export function clearCurrentEnvelope(): void {
  currentEnvelope = null;
}

export function resetEnvelopeContext(): void {
  currentEnvelope = null;
}
