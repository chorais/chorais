/**
 * Presence frontend certification tests (CEIT-2.8.4.9).
 */

import { describe, it, expect, beforeEach } from 'vitest';
import {
  CertificateStatus,
  CertificateScope,
  RuntimeCertificate,
  createRuntimeCertificate,
  isCertificateExpired,
  isCertificateActive,
  serializeCertificate,
  getCurrentCertificate,
  setCurrentCertificate,
  clearCurrentCertificate,
} from '$lib/security/certification';

describe('Presence Frontend Certification', () => {
  beforeEach(() => {
    clearCurrentCertificate();
  });

  describe('Certificate Creation', () => {
    it('should create a runtime certificate', async () => {
      const cert = await createRuntimeCertificate(
        'backend_issuer',
        'user_123',
        CertificateScope.SESSION,
        30
      );

      expect(cert.certificate_id).toBeDefined();
      expect(cert.certificate_issuer).toBe('backend_issuer');
      expect(cert.certificate_subject).toBe('user_123');
      expect(cert.certificate_scope).toBe(CertificateScope.SESSION);
      expect(cert.certificate_status).toBe(CertificateStatus.ISSUED);
    });

    it('should generate unique certificate IDs', async () => {
      const cert1 = await createRuntimeCertificate('issuer', 'subject1');
      const cert2 = await createRuntimeCertificate('issuer', 'subject2');

      expect(cert1.certificate_id).not.toBe(cert2.certificate_id);
    });
  });

  describe('Certificate Expiry', () => {
    it('should detect non-expired certificate', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject', CertificateScope.SESSION, 24);
      expect(isCertificateExpired(cert)).toBe(false);
    });

    it('should include expiry timestamp', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      const expiresDate = new Date(cert.expires_at);
      const now = new Date();
      expect(expiresDate.getTime()).toBeGreaterThan(now.getTime());
    });
  });

  describe('Certificate Status', () => {
    it('should check certificate is active', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      expect(isCertificateActive(cert)).toBe(true);
    });

    it('should have issued status when created', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      expect(cert.certificate_status).toBe(CertificateStatus.ISSUED);
    });
  });

  describe('Certificate Hashing', () => {
    it('should compute deterministic hash', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      expect(cert.deterministic_hash).toBeDefined();
      expect(cert.deterministic_hash.length).toBe(64); // SHA-256 hex
    });

    it('should have valid hex hash', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      const isValidHex = /^[a-f0-9]{64}$/.test(cert.deterministic_hash);
      expect(isValidHex).toBe(true);
    });
  });

  describe('Certificate Serialization', () => {
    it('should serialize to safe object', async () => {
      const cert = await createRuntimeCertificate('backend_issuer', 'user_123');
      const serialized = serializeCertificate(cert);

      expect(serialized.certificate_id).toBe(cert.certificate_id);
      expect(serialized.certificate_issuer).toBe('backend_issuer');
      expect(serialized.is_active).toBe(true);
      expect(serialized.is_expired).toBe(false);
    });

    it('should not expose sensitive fields in serialization', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      const serialized = serializeCertificate(cert);

      // Certificate signature should not be exposed in serialization
      expect('certificate_signature' in serialized).toBe(false);
    });
  });

  describe('Global Certificate Context', () => {
    it('should set and get current certificate', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      setCurrentCertificate(cert);

      const retrieved = getCurrentCertificate();
      expect(retrieved).toBe(cert);
    });

    it('should clear current certificate', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      setCurrentCertificate(cert);
      expect(getCurrentCertificate()).not.toBeNull();

      clearCurrentCertificate();
      expect(getCurrentCertificate()).toBeNull();
    });

    it('should allow null certificate', () => {
      setCurrentCertificate(null);
      expect(getCurrentCertificate()).toBeNull();
    });
  });

  describe('Certificate Scopes', () => {
    it('should support session scope', async () => {
      const cert = await createRuntimeCertificate(
        'issuer',
        'session_123',
        CertificateScope.SESSION,
        24
      );
      expect(cert.certificate_scope).toBe(CertificateScope.SESSION);
    });

    it('should support user scope', async () => {
      const cert = await createRuntimeCertificate(
        'issuer',
        'user_123',
        CertificateScope.USER,
        30
      );
      expect(cert.certificate_scope).toBe(CertificateScope.USER);
    });

    it('should support operation scope', async () => {
      const cert = await createRuntimeCertificate(
        'issuer',
        'op_123',
        CertificateScope.OPERATION,
        1
      );
      expect(cert.certificate_scope).toBe(CertificateScope.OPERATION);
    });

    it('should support global scope', async () => {
      const cert = await createRuntimeCertificate(
        'root_issuer',
        'global_subject',
        CertificateScope.GLOBAL,
        365
      );
      expect(cert.certificate_scope).toBe(CertificateScope.GLOBAL);
    });
  });

  describe('Certificate Chain', () => {
    it('should initialize with empty chain', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      expect(cert.certificate_chain).toEqual([]);
    });

    it('should support certificate chain entries', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');
      expect(Array.isArray(cert.certificate_chain)).toBe(true);
    });
  });

  describe('Certificate Timestamps', () => {
    it('should have ISO format timestamps', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject');

      const isValidISO = (dateStr: string) => {
        const date = new Date(dateStr);
        return !isNaN(date.getTime()) && dateStr.includes('T');
      };

      expect(isValidISO(cert.issued_at)).toBe(true);
      expect(isValidISO(cert.expires_at)).toBe(true);
    });

    it('should have expiry after issued time', async () => {
      const cert = await createRuntimeCertificate('issuer', 'subject', CertificateScope.SESSION, 24);
      const issued = new Date(cert.issued_at);
      const expires = new Date(cert.expires_at);
      expect(expires.getTime()).toBeGreaterThan(issued.getTime());
    });
  });
});
