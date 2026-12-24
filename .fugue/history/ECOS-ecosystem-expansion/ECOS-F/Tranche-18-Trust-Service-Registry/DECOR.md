# Tranche-18-Trust-Service-Registry — DECOR (Design, Extensions, Constraints, Opportunities, Risks)

- **Tranche:** ECOS-F:18 — Trust, Secure Service Exposure & Distributed Registry Foundations
- **Governance core:** ECOS programme DECOR discipline (fugue-governance); staging mirror at `.fugue/state/ecos/tranche-decor.md`
- **Rulings of record for F:18 opening + F18-0 design release:**

## R-18-1 — Security-first sequencing is the governing constraint of F:18

**Ruling:** No Lattice network service exposure (P5-R) may proceed before the minimum secure-service contract (MSS-01..MSS-10, AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01) is specified in F18-0 design and receives separate Authority acceptance. P5-R implementation remains NOT RELEASED until that acceptance. WS-I must consume accepted WS-S identity and trust contracts, never invent separate security or transport systems.
**Source:** OPENING-01 §3.2/§4 + MSS-DIRECTION-01 §3 + scope review §5. **Status:** BINDING.

## R-18-2 — No test-mode authority bypass; fail-closed testing doctrine

**Ruling:** Test compatibility must never be achieved by weakening production security: no hard-coded reusable credentials, no global environment variable that disables authorisation, no silent fallback from authenticated to anonymous execution, no test-only facilities activatable in production. The test framework must fail closed when isolation or identity provisioning fails. This continues the established Lattice doctrine (no test-mode/bypass flags exist in the codebase; fail-closed is the standing rule).
**Source:** CLI-SEC-ASSESSMENT-01 §4; Lattice inspection (frozen-kernel config screening refuses bypass-shaped keys — `internal/platform/config.go`). **Status:** BINDING.

## R-18-3 — ADR-faithful Distributed Registry; no competing architecture

**Ruling:** WS-I shall implement the accepted Distributed Registry ADR architecture (ADR-0151..0159, all Accepted, plus CONV-01..05 and foundational ADR-0100/0101/0103/0104) — registry taxonomy, families, canonical identity, naming, versioning, resolution semantics, cross-registry references, provenance, governance and trust. No simplified node-discovery registry may replace it. Where an accepted ADR leaves implementation choices unresolved, those choices shall be identified in F18-0 (WSI-D1..D7 matrix) and explicitly dispositioned before implementation.
**Source:** REGISTRY-ADDENDUM-01 §1 + scope review §2. **Status:** BINDING.

## R-18-4 — Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.

**Ruling:** Authentication mechanisms may establish or attest identity; they must never independently grant authority. This preserves the accepted WS-B-3 contracts (M-B3-1..6 PASS — foundation-only, no authentication by design), the Declared Identity model (`internal/identity/declared.go` — identity by declaration, no issuance authority), PB-3 (authentication-is-not-identity) and the Layer-A admission gate (`internal/authoritytrust/gate.go`, ADR-0157). Governance refusal remains authoritative under all failure modes (MSS-08: no blind retries).
**Source:** OPENING-01 §3.1 + SECURITY-ADDENDUM-01; existing accepted contracts preserved (F18-SEC-OPEN-09). **Status:** BINDING.

## R-18-5 — Storage separation of identity, authority and knowledge

**Ruling:** F:18 establishes logically separate Identity Store, Authority Store and Knowledge Store. Credential material never enters knowledge records or Engrams; role assignments are never inferred from knowledge relationships; provenance references stable principal identifiers without exposing credentials; identity deletion must not silently destroy historical provenance. PB-2 (secrets-never-create-trust) remains in force.
**Source:** SECURITY-ADDENDUM-01 §1. **Status:** BINDING (design acceptance F18-SEC-OPEN-01; implementation acceptance SEC-16).

## R-18-6 — Direct vs delegated execution; no implicit impersonation

**Ruling:** Service accounts are first-class principals. Possession of an API key does not authorise impersonation: a user-owned PAT supports execution as its owning user within scope; a service-owned key must not confer authority to act as an arbitrary user; acting on behalf of another user requires separately validated delegation. Effective authority is the intersection of user authority, service authority, delegation scope, token scope and resource policy. Execution records preserve authenticated service identity, delegating user, effective acting principal, credential identifier, delegation scope and governance decision.
**Source:** SECURITY-ADDENDUM-01 §5–6; SEC-07/SEC-08/SEC-09. **Status:** BINDING.

## R-18-7 — P5-D/P5-R boundary preserved through design-only release

**Ruling:** P5-D is design-complete and accepted (SCD-D1..D10; CF-1 Registry Read + CF-2 Diagnostic families; wire spec FOUND/NOT_FOUND/AMBIGUOUS/INVALID; trust seams TS-1..4; seven forward gates including replacement of RejectAllAuthenticator/DenyAllAuthorizer/empty AuditSink). P5-R remains GOVERNANCE-GATED and unimplemented. F18-0 design may build on P5-D contracts but realisation is gated on the minimum secure-service contract (R-18-1). The seven P5-D forward gates remain the migration path.
**Source:** F:17 accepted P5-D evidence; OPENING-01 §3.2. **Status:** BINDING.

## R-18-8 — Design-only release; phase gates are independent

**Ruling:** F18-0 is the only released phase. F18-1..F18-5 each require a separate Authority release; no automatic progression is authorised. GREEN on the 26 opening gates does not authorise implementation. Identified future implementation gaps are acceptable when design and destination are complete.
**Source:** OPENING-01 §4 + CHECKLIST-01 recording format. **Status:** BINDING.

## R-18-9 — Mandatory carry-forward and non-retirement rule

**Ruling:** Every inherited concern (WS-S/WS-I ratified charters, P5-D/P5-R boundary, ISR-1..5, CF-PFR-1, DR-1..10, DP-6/DP-10, DP-4, X-5/X-6/G1, CF-WSG-4/5, F:17 preservation baseline, thirteen standing pauses) must appear in the F:18 inheritance register (F18-D7) with source, status, F:18 destination, dependency and required acceptance evidence. No concern may be silently retired or activated; ownership is never invented (OWNER DESIGNATION PENDING where unknown).
**Source:** OPENING-01 §5 + package receipt instructions. **Status:** BINDING.

## R-18-10 — ECOS-G and wider programme boundaries preserved

**Ruling:** F:18 does not authorise ECOS-G opening/implementation, Chorais/Python registry implementation, Chorais-to-Lattice consumer implementation, ECOS-H transport expansion, ECOS-I Chorais-side identity/trust implementation, ECOS-J plugin formalisation, RC Mesh standardisation, new Chord grammar, unrelated Presence/Sutarti development, redesign of accepted Lattice knowledge models, or new Engram semantics. F:18 establishes the interoperable registry foundation and language-neutral contracts; ECOS-G demonstrates cross-application use. WS-I remit of record: "WS-I establishes the first proven integration model. Chorais validates. RC standardises."
**Source:** OPENING-01 §6 + REGISTRY-ADDENDUM-01 §3 + Tranche-17 §51–54 WS-I charter. **Status:** BINDING.

## Routed-items table (opening)

| Item | Status at opening | Destination |
|---|---|---|
| WS-S F:15 remit (Service/System Trust, identity, authn/authz, delegation, attestation, federation, secrets) | PRESERVED / F:18 WS-S design released | WS-S, F18-1/F18-2 |
| WS-I ratified charter (Distributed Registry, PoC Mesh, Cross-System Call Semantics) | PRESERVED / F:18 WS-I design released | WS-I, F18-4 |
| P5-D accepted design | PRESERVED as F:17 foundation | P5-R realisation path (gated, R-18-7) |
| P5-R | GOVERNANCE-GATED / NOT IMPLEMENTED | MSS contract → separate Authority acceptance → F18-3 |
| ISR-1..5 | PRESERVED | Mapped to WS-S requirements (F18-D7) |
| CF-PFR-1 | PRESERVED | Mapped to WS-S and Pathfinder dependencies (F18-D7) |
| DR-1..10 | PRESERVED | Mapped to WS-I (F18-D7) |
| DP-6 / DP-10 | PRESERVED | Documentation / security-federation successor obligations (F18-D7) |
| DP-4 | PRESERVED / FUTURE DOCUMENTATION OBLIGATION | Future doc concern (F18-D7) |
| X-5 / X-6 / G1 | PRESERVED / RESERVED DECOR | Future governing cycles (F18-D7) |
| CF-WSG-4 / CF-WSG-5 | PRESERVED / STANDING | F18-D7 |
| Thirteen standing pauses | UNLIFTED / BINDING | No lift authorised |
| ECOS-G / ECOS-H / ECOS-I / ECOS-J / RC | NOT OPENED / boundaries preserved | R-18-10 |
| MVP successors (R-33/R-34, WS-8/WS-10) | PRESERVED WITHOUT ACTIVATION | F18-D7 |
