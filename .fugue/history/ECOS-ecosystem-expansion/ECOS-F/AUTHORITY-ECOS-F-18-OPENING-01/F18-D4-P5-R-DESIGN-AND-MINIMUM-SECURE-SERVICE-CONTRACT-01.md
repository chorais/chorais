# F18-D4 — P5-R Secure Lattice Service Exposure Design and Minimum Secure-Service Contract (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01; implements AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01 (MSS-01..MSS-10)
- **Status:** COMPLETE (design-only). **P5-R implementation remains NOT RELEASED** until this contract receives separate Authority acceptance (MSS-DIRECTION-01 §3; R-18-1).

## 1. P5-D reconciliation (accepted F:17 design → P5-R realisation boundary)

P5-D is design-complete and accepted (SCD-D1..D10): CF-1 Registry Read and CF-2 Diagnostic families designed; wire specification FOUND / NOT_FOUND / AMBIGUOUS / INVALID; trust seams TS-1..4; verdict of record "P5-R READY contract-side" with **seven forward gates** — including replacement of the placeholder RejectAllAuthenticator / DenyAllAuthorizer / empty AuditSink, and transport instantiation authorised at design level.

P5-R design therefore EXTENDS the accepted P5-D contracts rather than replacing them:

| P5-D element | P5-R extension (design) |
|---|---|
| CF-1 Registry Read / CF-2 Diagnostic families | First two supported operation families; further families added only through explicit supported-operation registration (§MSS-05) — never unrestricted SDK exposure |
| Wire spec FOUND/NOT_FOUND/AMBIGUOUS/INVALID | Typed wire responses; extended with typed governance-refusal and authentication-failure responses (§MSS-03/08) |
| Trust seams TS-1..4 | Integration points for the F18-D3 trust fabric: authenticator seam → real authentication; authoriser seam → governance-evaluated authority; audit seam → real audit sink; provenance seam → actor/source attribution |
| Seven P5-D forward gates | Adopted verbatim as the P5-R realisation migration checklist (F18-3 scope) |

## 2. Minimum Secure-Service Contract (MSS-01..MSS-10) — specified design

### MSS-01 — Service and principal identity
Service identity: the running Lattice service is a first-class principal with stable identity, credential material (verifier-only), lifecycle and revocation (F18-D3 §5 Service Trust). Client identity: callers authenticate as declared principals (users, service accounts, or delegated as-user actors per F18-D3 §4). Principal identity schema: principal ID (stable, provenance-safe), principal class (user / service-account / federated), owner (for service accounts), status. Credential ownership: every credential records its owning principal; service-owned and user-owned credentials are distinct classes with distinct authority ceilings (SEC-07). Identity lifecycle: creation, suspension, deactivation, deletion-with-provenance-preservation (F18-D3 §2). Trust boundary: Layer-A admission (ADR-0157 gate) sits in front of every operation; nothing inside the trust boundary trusts anything outside it without evaluation.

### MSS-02 — Authentication
Accepted mechanisms (minimum set): password verification (Argon2id, F18-D3 §3.1) · API key / PAT verifier verification (F18-D3 §3.2) · service-account credential verification. Credential verification: verifier-only, constant-time; expiry and revocation checked at every request (fail closed — SEC-04). Failure handling: typed authentication failure, no silent fallback to anonymous, no elevation (SEC-14); repeated failures trigger lockout policy (F18-D3 §3.1). Authentication assurance: mechanism class recorded per request and surfaced to governance (assurance is evidence, not authority — PB-3).

### MSS-03 — Authorisation
Governance-evaluated permissions only: the authority decision is computed by the governance evaluator over the Authority Store (F18-D3 §2) — roles/permissions from the preserved closed catalogues (Role catalogue, actions A-1..A-14) extended through governed role assignment (FB-GOVERNANCE-ROLE-ASSIGNMENT records), never inferred from knowledge relationships. Resource and operation scopes: every supported operation declares its resource class and scope; token scopes intersect (F18-D3 §3.2). Role and delegation evaluation: F18-D3 §5 delegation-chain validation with authority intersection at decision time. **Default-deny behaviour:** any request without an explicit ALLOW decision is refused. **Refusal precedence:** authentication failure > authorisation refusal > resource failure — refusals never leak evaluation internals (controlled disclosure, §MSS-05).

### MSS-04 — Credential and secret handling
Secret storage: verifiers only in the Identity Store; secrets-management boundary per F18-D3 §3.4. Rotation: bounded overlap for keys/PATs; service identity rotation enforced (SEC-15). Revocation: immediate-or-bounded propagation; cascade through delegation (SEC-09). Disclosure controls: secrets never in logs, errors, provenance, replay or test snapshots (SEC-11; TS-08). Audit: credential lifecycle events (create/use/rotate/revoke/expire) recorded in the audit boundary with attribution.

### MSS-05 — Request and response security
Supported operations: an explicit, versioned operation registry (P5-D CF-1/CF-2 + governed additions) — **the service exposes only explicitly supported operations; no unrestricted exposure of internal SDK operations** (OPENING-01 §3.2). Input validation: every request validated against its operation schema before governance evaluation. Versioning: §MSS-09. Error disclosure: typed errors only (FOUND/NOT_FOUND/AMBIGUOUS/INVALID from P5-D, extended with AUTHENTICATION-FAILURE, AUTHORISATION-REFUSED (governance refusal), RATE-LIMITED, UNAVAILABLE); no internal detail leakage. Transport security: TLS required for network listeners; loopback/inline transports (if any) must be explicitly classified and governed — transport instantiation remains a P5-D forward gate for F18-3. Resource limits: per-request deadlines, body/size limits, concurrency caps, cancellation propagated — a request that exceeds limits fails typed, never silently.

### MSS-06 — Provenance and audit
Every governed operation records: authenticated principal · acting principal (direct or delegated) · service identity · credential/token identifier · governance decision (ALLOW/REFUSE + evaluated scopes) · source attribution (knowledge-source IDs) · outcome. Records live in the audit boundary (never knowledge storage — SEC-11/12); retention boundaries: audit records retained per policy; provenance references in knowledge records are stable principal IDs only; identity deletion never destroys historical provenance.

### MSS-07 — Delegation
Direct vs delegated execution per F18-D3 §4 (two-mode model). Delegation scope: explicit, enumerated capabilities; never implied by key ownership. Chain validation: grantor current authority → grant validity (scope, expiry) → grantee eligibility → token scope → resource policy, evaluated at decision time. Expiry and revocation: cascade (SEC-09); no validity via family membership. Authority intersection: effective authority = user authority ∩ service authority ∩ delegation scope ∩ token scope ∩ resource policy (SEC-06/07/13).

### MSS-08 — Failure and recovery
Authentication failure: typed, fail closed, admission gate intact. Authorisation refusal: typed governance refusal with attribution (an explicit refusal is a successful governance outcome, not an error condition). Credential revocation: fail closed mid-session where policy requires. Service interruption: typed UNAVAILABLE; in-flight governed operations either complete with provenance or fail typed — no partial silent writes. Uncertain external outcomes: **no blind retries**; uncertain outcomes surface as typed failure with the uncertainty attributed. Recovery: service restart re-establishes identity/trust state from the stores; no in-memory authority grants survive restart; health/readiness endpoints expose recovery state (readiness requires trust fabric initialised, not merely process-up).

### MSS-09 — Compatibility
API versions: explicit version negotiation from first release (the existing codebase has no version constant — this contract introduces the versioning requirement; implementation selects the mechanism in F18-3). Credential compatibility: credential schema versioned; legacy-hash migration per F18-D3 §3.1. Client/server negotiation: version exchange at connection; unsupported-version = typed failure, never silent downgrade. Deprecation policy: operations/versions deprecated by explicit governed declaration with sunset windows; migration requirements recorded per deprecation.

### MSS-10 — Acceptance evidence
Mandatory test classes (specified now, realised in F18-3/F18-5): **golden** (valid authn + authorised operation succeeds with provenance) · **dark** (invalid/expired/revoked credentials fail closed; missing authn fails closed; insufficient permission → governance refusal; delegation escalation attempts refused; secret-disclosure checks across logs/errors/replay) · **integration** (real client against real service: authn → authorisation → permitted retrieval → provenance → refusal path → revocation mid-flow) · **regression** (P5-D wire contracts FOUND/NOT_FOUND/AMBIGUOUS/INVALID preserved; CLI exit-code/typed-error contracts preserved per CLI-SEC-D5) · **service restart/recovery** (post-restart behaviour per §MSS-08). Real client/service integration is mandatory — the flagship F18-X scenario (F18-D6) must use the real service and real security evaluator, never a fake.

## 3. MSS acceptance-rule readiness assessment (MSS-DIRECTION-01 §3)

| Rule | Status |
|---|---|
| All MSS-01..MSS-10 specified | MET — §2 |
| Identity/authentication/authorisation boundaries coherent | MET — F18-D3 §2–§5 + §2 above |
| Governance refusal remains authoritative | MET — MSS-03 default-deny + refusal precedence; SEC-05/TS-05 |
| No credential material can enter knowledge storage | MET — F18-D3 §2 storage separation + SEC-11/12 |
| Revocation and expiry semantics explicit | MET — MSS-04/07 + F18-D3 §3.2/§5 |
| Contract compatible with WS-S and WS-I | MET — trust seams TS-1..4 carry WS-S contracts; WS-I consumes service identity/trust (F18-D5 §5) |
| Required tests specified | MET — MSS-10 + SEC-01..16 + TS-01..16 + F18-D6 matrix |
| No protected-surface change assumed | MET — design-only; F18-3 realisation requires its own release and respects protected surfaces/pauses |

## 4. Verdict

The minimum secure-service contract is **SPECIFIED AND RETURNED FOR SEPARATE AUTHORITY ACCEPTANCE**. Per MSS-DIRECTION-01 §3, P5-R implementation remains NOT RELEASED until that acceptance occurs; the P5-R design above is the realisation plan contingent on it. No transport instantiation, server code, CLI change or security-policy change was made or is authorised by this deliverable.
