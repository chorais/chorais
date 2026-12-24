# ADDENDUM RECORDED VERBATIM — 01

- **Instrument:** AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01
- **Parent:** AUTHORITY-ECOS-F-18-OPENING-01 — **Status:** ISSUED / BINDING ADDENDUM
- **Recorded as delivered by the Authority** (figurativelycthulhu) in the ECOS-F:18 Consolidated Authority Issuance Package (Instrument 2 of 5), 2026-12-24.
- **Receipt determination:** VERBATIM COPY / NO EDITORIAL CHANGE / NO PARAPHRASE.

---

INSTRUMENT 2
AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01
Status: ISSUED / BINDING ADDENDUM
Disposition: REQUIRE SECURITY-FIRST ARCHITECTURE AND DESIGN / IMPLEMENTATION RESERVED

1. Storage separation

F:18 shall establish logically separate:

Identity Store: Users, service accounts, credential verifiers, identity-provider references and account status.
Authority Store: Roles, permissions, grants, delegation and revocation.
Knowledge Store: Lattice knowledge, relationships, Engrams and provenance.

Credential material must never enter knowledge records or Engrams.

Role assignments must not be inferred from knowledge relationships.

Historical provenance may reference stable principal identifiers without exposing credentials.

2. Password lifecycle

The design shall specify:

Argon2id or an equivalently justified modern password-hashing algorithm.
Unique cryptographically random salts.
Versioned work factors and migration.
Password creation and change.
Reset and recovery.
Compromise response.
Account lockout and abuse protection.
Session invalidation.
Risk-based expiry.
Safe legacy-hash migration.

Passwords must never be stored reversibly or logged.

3. API keys and PATs

The design shall require:

Cryptographically secure generation.
Verifier-only storage.
Reveal-once secrets.
Explicit scopes.
Governed expiry.
Rotation with bounded overlap.
Revocation.
Audit attribution.
No secret disclosure through errors, logs, provenance or replay.

A PAT is a scoped credential, not unrestricted authority.

4. Service accounts

Service accounts shall be first-class principals with:

Stable identity.
Accountable owner.
Purpose.
Explicit permissions.
Credential lifecycle.
Suspension and revocation.
Audit attribution.

Prefer workload identity or short-lived credentials where feasible.

5. Direct and delegated execution

Distinguish:

Execute as service: The service acts under its own authority.

Execute on behalf of user: A service acts under validated, scoped user delegation.

A service-owned API key must not permit arbitrary user impersonation.

Effective authority must be constrained by the user, service, delegation, token scope and resource policy.

6. Chorais as-user contract

The design shall identify:

Calling client.
Credential identity.
Credential owner.
Acting principal.
Direct or delegated mode.
Requested capability.
Effective permissions.
Governance decision.
Attribution and audit record.

F:18 establishes the security contract.

Broader Chorais/Python consumption remains separately governed.

7. Security acceptance specification

The future implementation test matrix must include:

Test	Requirement
SEC-01	Approved salted password hashing
SEC-02	Identical passwords produce distinct hashes
SEC-03	Reset invalidates credentials/sessions as policy requires
SEC-04	Expired/revoked PATs fail closed
SEC-05	API-key rotation enforces authorised overlap
SEC-06	Service accounts cannot exceed assigned permissions
SEC-07	Service keys cannot impersonate arbitrary users
SEC-08	Valid delegated as-user execution succeeds
SEC-09	Revoked delegation prevents execution
SEC-10	User/service attribution remains distinct
SEC-11	Secrets never enter knowledge, logs or replay
SEC-12	Knowledge provenance references identities safely
SEC-13	Cross-tenant/system confusion fails closed
SEC-14	Authentication failure cannot bypass admission
SEC-15	Service identity rotation/revocation enforced
SEC-16	Identity/authority/knowledge storage separation verified

These are future implementation acceptance tests, not opening-phase tests.

---

*End of Instrument 2 verbatim recording.*
