/**
 * Runtime certification for Presence frontend (CEIT-2.8.4.9).
 * TypeScript mirror of backend certification envelope.
 */

import { randomUUID } from 'crypto';

export enum CertificateStatus {
  ISSUED = 'issued',
  ACTIVE = 'active',
  SUSPENDED = 'suspended',
  REVOKED = 'revoked',
  EXPIRED = 'expired',
}

export enum CertificateScope {
  SESSION = 'session',
  USER = 'user',
  OPERATION = 'operation',
  PLUGIN = 'plugin',
  GLOBAL = 'global',
}

export interface CertificateChainEntry {
  certificate_id: string;
  issuer_id: string;
  timestamp_utc: string;
  signature: string;
}

export interface RuntimeCertificate {
  certificate_id: string;
  certificate_version: string;
  certificate_issuer: string;
  certificate_subject: string;
  certificate_scope: CertificateScope;
  certificate_status: CertificateStatus;
  certificate_signature: string;
  certificate_chain: CertificateChainEntry[];
  issued_at: string;
  expires_at: string;
  deterministic_hash: string;
}

/**
 * Sort object keys recursively for deterministic JSON.
 */
export function sortObject(obj: any): any {
  if (obj === null || typeof obj !== 'object') {
    return obj;
  }

  if (Array.isArray(obj)) {
    return obj.map(sortObject);
  }

  const sorted: any = {};
  Object.keys(obj)
    .sort()
    .forEach((key) => {
      sorted[key] = sortObject(obj[key]);
    });

  return sorted;
}

/**
 * Convert certificate to deterministic JSON string.
 */
export function certificateToJson(cert: Partial<RuntimeCertificate>): string {
  const sorted = sortObject(cert);
  return JSON.stringify(sorted, null, 0);
}

/**
 * Compute SHA-256 hash of certificate.
 */
export async function computeCertificateHash(cert: Partial<RuntimeCertificate>): Promise<string> {
  const json = certificateToJson(cert);
  const encoder = new TextEncoder();
  const data = encoder.encode(json);
  const hashBuffer = await crypto.subtle.digest('SHA-256', data);
  const hashArray = Array.from(new Uint8Array(hashBuffer));
  return hashArray.map((b) => b.toString(16).padStart(2, '0')).join('');
}

/**
 * Create runtime certificate.
 */
export async function createRuntimeCertificate(
  issuer_id: string,
  subject_id: string,
  scope: CertificateScope = CertificateScope.SESSION,
  validity_days: number = 30
): Promise<RuntimeCertificate> {
  const now = new Date();
  const expires = new Date(now.getTime() + validity_days * 24 * 60 * 60 * 1000);

  const cert: Partial<RuntimeCertificate> = {
    certificate_id: randomUUID(),
    certificate_version: '1.0.0',
    certificate_issuer: issuer_id,
    certificate_subject: subject_id,
    certificate_scope: scope,
    certificate_status: CertificateStatus.ISSUED,
    certificate_signature: `sig_${randomUUID()}`,
    certificate_chain: [],
    issued_at: now.toISOString(),
    expires_at: expires.toISOString(),
  };

  const hash = await computeCertificateHash(cert);

  return {
    ...cert,
    deterministic_hash: hash,
  } as RuntimeCertificate;
}

/**
 * Validate certificate is not expired.
 */
export function isCertificateExpired(cert: RuntimeCertificate): boolean {
  return new Date() > new Date(cert.expires_at);
}

/**
 * Validate certificate status is active.
 */
export function isCertificateActive(cert: RuntimeCertificate): boolean {
  return (
    cert.certificate_status === CertificateStatus.ACTIVE &&
    !isCertificateExpired(cert)
  );
}

/**
 * Add entry to certificate chain.
 */
export function appendToCertificateChain(
  cert: RuntimeCertificate,
  entry: CertificateChainEntry
): RuntimeCertificate {
  return {
    ...cert,
    certificate_chain: [...cert.certificate_chain, entry],
  };
}

/**
 * Verify certificate signature (simplified for frontend).
 * Backend performs actual crypto verification.
 */
export function verifyCertificateSignature(cert: RuntimeCertificate): boolean {
  // Frontend cannot verify actual crypto signatures
  // Just validate structure
  return cert.certificate_signature && cert.certificate_signature.length > 0;
}

/**
 * Serialize certificate to plain object (safe - no sensitive fields).
 */
export function serializeCertificate(cert: RuntimeCertificate): Record<string, any> {
  return {
    certificate_id: cert.certificate_id,
    certificate_version: cert.certificate_version,
    certificate_issuer: cert.certificate_issuer,
    certificate_subject: cert.certificate_subject,
    certificate_scope: cert.certificate_scope,
    certificate_status: cert.certificate_status,
    issued_at: cert.issued_at,
    expires_at: cert.expires_at,
    deterministic_hash: cert.deterministic_hash,
    is_active: isCertificateActive(cert),
    is_expired: isCertificateExpired(cert),
  };
}

/**
 * Global certificate context.
 */
let currentCertificate: RuntimeCertificate | null = null;

export function getCurrentCertificate(): RuntimeCertificate | null {
  return currentCertificate;
}

export function setCurrentCertificate(cert: RuntimeCertificate | null): void {
  currentCertificate = cert;
}

export function clearCurrentCertificate(): void {
  currentCertificate = null;
}
