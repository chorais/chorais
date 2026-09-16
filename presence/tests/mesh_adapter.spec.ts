/**
 * Mesh adapter tests for Presence frontend (CEIT-2.8.5.1).
 */

import { describe, it, expect, beforeEach, vi } from 'vitest';
import {
  MeshAdapter,
  NodeHealth,
  NodePosture,
  NodeTrustRank,
  FastlaneStatus,
  CertificationStatus,
  type MeshNode,
  type MeshTopology,
} from '../src/lib/mesh/adapter';

describe('MeshAdapter', () => {
  beforeEach(() => {
    // Mock fetch for tests
    global.fetch = vi.fn();
  });

  describe('getHealthColor', () => {
    it('should return green for healthy nodes', () => {
      const color = MeshAdapter.getHealthColor(NodeHealth.HEALTHY);
      expect(color).toBe('#10b981');
    });

    it('should return amber for degraded nodes', () => {
      const color = MeshAdapter.getHealthColor(NodeHealth.DEGRADED);
      expect(color).toBe('#f59e0b');
    });

    it('should return red for unhealthy nodes', () => {
      const color = MeshAdapter.getHealthColor(NodeHealth.UNHEALTHY);
      expect(color).toBe('#ef4444');
    });

    it('should return gray for unknown health', () => {
      const color = MeshAdapter.getHealthColor(NodeHealth.UNKNOWN);
      expect(color).toBe('#6b7280');
    });
  });

  describe('getTrustColor', () => {
    it('should return green for high trust', () => {
      const color = MeshAdapter.getTrustColor(NodeTrustRank.HIGH);
      expect(color).toBe('#10b981');
    });

    it('should return blue for medium trust', () => {
      const color = MeshAdapter.getTrustColor(NodeTrustRank.MEDIUM);
      expect(color).toBe('#3b82f6');
    });

    it('should return amber for low trust', () => {
      const color = MeshAdapter.getTrustColor(NodeTrustRank.LOW);
      expect(color).toBe('#f59e0b');
    });

    it('should return red for untrusted', () => {
      const color = MeshAdapter.getTrustColor(NodeTrustRank.UNTRUSTED);
      expect(color).toBe('#ef4444');
    });
  });

  describe('getPostureIcon', () => {
    it('should return factory emoji for production', () => {
      const icon = MeshAdapter.getPostureIcon(NodePosture.PRODUCTION);
      expect(icon).toBe('🏭');
    });

    it('should return test emoji for staging', () => {
      const icon = MeshAdapter.getPostureIcon(NodePosture.STAGING);
      expect(icon).toBe('🧪');
    });

    it('should return lock emoji for restricted', () => {
      const icon = MeshAdapter.getPostureIcon(NodePosture.RESTRICTED);
      expect(icon).toBe('🔒');
    });

    it('should return clipboard emoji for audit', () => {
      const icon = MeshAdapter.getPostureIcon(NodePosture.AUDIT);
      expect(icon).toBe('📋');
    });

    it('should return unlock emoji for open', () => {
      const icon = MeshAdapter.getPostureIcon(NodePosture.OPEN);
      expect(icon).toBe('🔓');
    });
  });

  describe('formatCacheHitRate', () => {
    it('should format 0.85 as 85%', () => {
      const formatted = MeshAdapter.formatCacheHitRate(0.85);
      expect(formatted).toBe('85%');
    });

    it('should format 0.0 as 0%', () => {
      const formatted = MeshAdapter.formatCacheHitRate(0.0);
      expect(formatted).toBe('0%');
    });

    it('should format 1.0 as 100%', () => {
      const formatted = MeshAdapter.formatCacheHitRate(1.0);
      expect(formatted).toBe('100%');
    });

    it('should round to nearest percent', () => {
      const formatted = MeshAdapter.formatCacheHitRate(0.854);
      expect(formatted).toBe('85%');
    });
  });

  describe('isCertificateValid', () => {
    it('should return true for active certificate with future expiry', () => {
      const futureDate = new Date();
      futureDate.setDate(futureDate.getDate() + 1);

      const cert = {
        certificate_id: 'cert_1',
        issuer_id: 'issuer_1',
        subject_id: 'node_1',
        status: CertificationStatus.ACTIVE,
        issued_at: new Date().toISOString(),
        expires_at: futureDate.toISOString(),
        chain_length: 1,
        chain_hash: 'hash_1',
      };

      expect(MeshAdapter.isCertificateValid(cert)).toBe(true);
    });

    it('should return false for expired certificate', () => {
      const pastDate = new Date();
      pastDate.setDate(pastDate.getDate() - 1);

      const cert = {
        certificate_id: 'cert_1',
        issuer_id: 'issuer_1',
        subject_id: 'node_1',
        status: CertificationStatus.ACTIVE,
        issued_at: new Date().toISOString(),
        expires_at: pastDate.toISOString(),
        chain_length: 1,
        chain_hash: 'hash_1',
      };

      expect(MeshAdapter.isCertificateValid(cert)).toBe(false);
    });

    it('should return false for non-active certificate', () => {
      const futureDate = new Date();
      futureDate.setDate(futureDate.getDate() + 1);

      const cert = {
        certificate_id: 'cert_1',
        issuer_id: 'issuer_1',
        subject_id: 'node_1',
        status: CertificationStatus.REVOKED,
        issued_at: new Date().toISOString(),
        expires_at: futureDate.toISOString(),
        chain_length: 1,
        chain_hash: 'hash_1',
      };

      expect(MeshAdapter.isCertificateValid(cert)).toBe(false);
    });
  });

  describe('daysUntilExpiry', () => {
    it('should return correct days until expiry', () => {
      const futureDate = new Date();
      futureDate.setDate(futureDate.getDate() + 7);

      const days = MeshAdapter.daysUntilExpiry(futureDate.toISOString());
      expect(days).toBe(7);
    });

    it('should return 0 for same-day expiry', () => {
      const today = new Date();
      today.setHours(23, 59, 59);

      const days = MeshAdapter.daysUntilExpiry(today.toISOString());
      expect(days).toBeGreaterThanOrEqual(0);
    });

    it('should return negative for past date', () => {
      const pastDate = new Date();
      pastDate.setDate(pastDate.getDate() - 7);

      const days = MeshAdapter.daysUntilExpiry(pastDate.toISOString());
      expect(days).toBeLessThan(0);
    });
  });

  describe('Enum values', () => {
    it('should have all NodeHealth values', () => {
      expect(NodeHealth.HEALTHY).toBe('healthy');
      expect(NodeHealth.DEGRADED).toBe('degraded');
      expect(NodeHealth.UNHEALTHY).toBe('unhealthy');
      expect(NodeHealth.UNKNOWN).toBe('unknown');
    });

    it('should have all NodeTrustRank values', () => {
      expect(NodeTrustRank.HIGH).toBe('high');
      expect(NodeTrustRank.MEDIUM).toBe('medium');
      expect(NodeTrustRank.LOW).toBe('low');
      expect(NodeTrustRank.UNTRUSTED).toBe('untrusted');
    });

    it('should have all NodePosture values', () => {
      expect(NodePosture.PRODUCTION).toBe('production');
      expect(NodePosture.STAGING).toBe('staging');
      expect(NodePosture.RESTRICTED).toBe('restricted');
      expect(NodePosture.AUDIT).toBe('audit');
      expect(NodePosture.OPEN).toBe('open');
    });

    it('should have all CertificationStatus values', () => {
      expect(CertificationStatus.ACTIVE).toBe('active');
      expect(CertificationStatus.ISSUED).toBe('issued');
      expect(CertificationStatus.REVOKED).toBe('revoked');
      expect(CertificationStatus.EXPIRED).toBe('expired');
      expect(CertificationStatus.SUSPENDED).toBe('suspended');
    });

    it('should have all FastlaneStatus values', () => {
      expect(FastlaneStatus.WARM).toBe('warm');
      expect(FastlaneStatus.COLD).toBe('cold');
      expect(FastlaneStatus.DEGRADED).toBe('degraded');
    });
  });
});
