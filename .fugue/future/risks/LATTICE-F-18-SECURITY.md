# LATTICE-F-18-SECURITY — ECOS-F:18 Security-Risk Register

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Register instrument: ADDENDUM 01 — AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01 (ISSUED / BINDING / OPERATIVE under AUTHORITY-ECOS-F-18-F18-5-FINAL-IMPLEMENTATION-RELEASE-01)
Created: 2026-12-24 (F18-5.0, upon issuance)
Last review: 2026-12-24 — F18-5.0 entry (F18-5 milestone return will re-review)

## Register purpose

Durable security-risk index for every outstanding, deferred or carried security
concern identified during ECOS-F:18 (milestones F18-0 through F18-4, extended by
F18-5 execution). This register is a binding F18-5 deliverable. Bidirectional
traceability is mandatory: every carried concern names its destination, and the
destination concern references the originating Risk ID and this register.

Rules of record:

- Unknown destinations are recorded as `DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED` — never invented.
- Where a successor concern has not yet been created, `.fugue/future/unestablished` is an allowed destination; the backlink condition remains OPEN until the reciprocal reference exists.
- No risk may be CLOSED without supporting evidence and Authority acceptance.
- Commission silence does not constitute risk acceptance or waiver.
- Existing programme-level risks are referenced rather than silently duplicated or reclassified.

## Risk index

| Risk ID | Title | Residual severity | Disposition |
|---|---|---|---|
| LATTICE-F18-SEC-001 | TM4-08 — Cross-node principal confusion | MEDIUM | CARRIED |
| LATTICE-F18-SEC-002 | TM4-10 — Partition-induced stale trust | MEDIUM | CARRIED |
| LATTICE-F18-SEC-003 | CI-SEC-01..12 operational adoption prerequisites | LOW | SPECIFICATION-BOUND |
| LATTICE-F18-SEC-004 | Production transport security and external exposure | MEDIUM | DEFERRED |
| LATTICE-F18-SEC-005 | Production node enrolment and attestation | MEDIUM | DEFERRED |
| LATTICE-F18-SEC-006 | Registry anti-entropy and reconciliation scheduling | LOW | DEFERRED |
| LATTICE-F18-SEC-007 | Registry conflict-resolution expansion beyond deterministic quarantine | LOW | DEFERRED |
| LATTICE-F18-SEC-008 | Production registry rate limits and quotas | LOW | DEFERRED |
| LATTICE-F18-SEC-009 | Cross-node provenance enrichment (ADR-0157 PR-4/PR-5 depth) | LOW | CARRIED |
| LATTICE-F18-SEC-010 | Production federation security controls | HIGH (surface not implemented) | NOT IMPLEMENTED / SUCCESSOR-REQUIRED |
| LATTICE-F18-SEC-011 | Registry publisher authenticity not independently established at record level (SHA-256 integrity ≠ authenticity) | MEDIUM | CARRIED |
| LATTICE-F18-SEC-012 | Standing AB-3 exclusion-plane condition (TestAbsenceGoldenEstate) | LOW (non-security-weakening, carried unwaived) | CARRIED / NOT WAIVED |

Severity note: SEC-010 severity reflects the risk class of the unimplemented
production surface (federation exposure), not a defect in the implemented PoC.
No HIGH/CRITICAL residual risk exists on any implemented F18-1..F18-4 surface.

## Detailed records

### LATTICE-F18-SEC-001 — TM4-08 Cross-node principal confusion

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-001 |
| Title | TM4-08: Cross-node principal confusion — node-qualification of principal identity not fully formalised |
| Origin | F18-4 commission Instrument 5 TM4-08; D1 threat model (MEDIUM residual); F18-4 review adjudication (MEDIUM / CARRIED); recorded additively in `F18-4-D7-ADDENDUM-TM4-08-TM4-10-RESIDUAL-RISK-RECONCILIATION-01.md`; F18-5 AC-23 / CK-46 / RISK5-01..03 reassessment obligations |
| Affected surface | `internal/mesh` peer identity and receiving-node principal resolution; cross-node credential-owner binding |
| Security consequence | A same-named principal on two nodes, or a remote principal assertion, could be confused with a local principal, enabling cross-node identity substitution |
| Current mitigation | Independently identified nodes with isolated identity roots and distinct credentials; receiving-node governance decisive; remote assertions never override local governance; F18-5 mandated cross-node same-name collision and credential-owner binding evidence |
| Residual severity | MEDIUM |
| Current disposition | CARRIED |
| Authority decision | MEDIUM / CARRIED (F18-4 review §4; unchanged by F18-5 issuance §4) |
| Required corrective action | Formalise node-qualified principal identity; executed cross-node same-name collision, credential-owner binding and receiving-node principal resolution evidence; reassess residual severity with new evidence |
| Destination | ED-29 — Registry Family Federation Model (`.fugue/future/ED-29-registry-family-federation-model.md`), the related registry/Mesh distributed-concern surface |
| Forward reference | ED-29 cross-reference note (added 2026-12-24) — pending formal successor scheduling |
| Back-reference | ADDED — ED-29 cross-reference note cites LATTICE-F18-SEC-001 and this register (2026-12-24) |
| Closure evidence | None — OPEN / CARRIED; F18-5 RISK5-01..03 execution feeds reassessment |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-002 — TM4-10 Partition-induced stale trust

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-002 |
| Title | TM4-10: Partition-induced stale trust — inherent distributed revocation lag |
| Origin | F18-4 commission Instrument 5 TM4-10; D1 threat model (MEDIUM residual); F18-4 review adjudication (MEDIUM / CARRIED); F18-5 AC-24 / CK-47 / RISK5-04..05 / MR5-07..10 reassessment obligations |
| Affected surface | `internal/mesh` peer trust evaluation during and after network partition; revocation propagation |
| Security consequence | A node may operate on stale trust for a peer whose credentials or trust relationship were revoked during a partition, until reconnection and reevaluation |
| Current mitigation | Availability may decrease during partition but security guarantees must not; recovery reauthenticates peers and reevaluates trust; revocations preserved through recovery; anti-rollback prevents stale-record resurrection; F18-5 mandates revocation-during-partition and behaviour-before/after-reconnection evidence |
| Residual severity | MEDIUM |
| Current disposition | CARRIED |
| Authority decision | MEDIUM / CARRIED (F18-4 review §4; unchanged by F18-5 issuance §4) |
| Required corrective action | Bound and document revocation-lag exposure; executed revocation-during-partition and recovery reevaluation evidence; reassess residual severity with new evidence |
| Destination | ED-29 — Registry Family Federation Model (`.fugue/future/ED-29-registry-family-federation-model.md`) |
| Forward reference | ED-29 cross-reference note (added 2026-12-24) — pending formal successor scheduling |
| Back-reference | ADDED — ED-29 cross-reference note cites LATTICE-F18-SEC-002 and this register (2026-12-24) |
| Closure evidence | None — OPEN / CARRIED; F18-5 MR5/RISK5 execution feeds reassessment |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-003 — CI-SEC-01..12 operational adoption prerequisites

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-003 |
| Title | CI-SEC-01..12: operational CI-platform security controls remain specification-bound |
| Origin | CLI/CI-1 and CLI/CI-2 acceptance records; F18-3 review §3 (acceptance does not certify operational CI-platform controls); F18-4 commission predecessor table |
| Affected surface | CI platform integration controls (specification-bound prerequisites to future CI adoption) |
| Security consequence | Until operationally adopted, the security properties the CI controls specify are not enforced by an actual CI platform |
| Current mitigation | Controls fully specified; local equivalents (profile isolation, per-path staging, no-push discipline) enforced in the implemented lane; F18-4 review acceptance explicitly scoped to implemented surfaces |
| Residual severity | LOW |
| Current disposition | SPECIFICATION-BOUND |
| Authority decision | SPECIFICATION-BOUND / NOT OPERATIONALLY CERTIFIED (F18-5 issuance §4 binding) |
| Required corrective action | Operational CI adoption with the specified controls implemented and evidenced in a real platform |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — no CI-platform successor concern is established; candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — SPECIFICATION-BOUND |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-004 — Production transport security and external exposure

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-004 |
| Title | Production transport security and external exposure deferred (loopback-only boundary) |
| Origin | F18-3 commission loopback-only binding; F18-4 commission §9 transport restrictions; F18-4 review §2.B (loopback-only service unchanged); R-CLI1-4 reassessment of record (external/transport exposure reserved to successors) |
| Affected surface | F18-3 service endpoint; `internal/mesh` transport adapter; any future external-network exposure |
| Security consequence | If the loopback-only boundary were bypassed without production transport security (TLS/mTLS), service and Mesh traffic would be exposed to network-level attackers |
| Current mitigation | Loopback-only binding enforced and tested on the accepted F18-3 surface; separate explicitly scoped local Mesh transport adapter; no public-network deployment authorised; PoC scope explicitly excludes production TLS/mTLS |
| Residual severity | MEDIUM |
| Current disposition | DEFERRED |
| Authority decision | Production federation and external exposure NOT AUTHORISED (F18-4 review final disposition; F18-5 issuance unchanged) |
| Required corrective action | Production TLS/mTLS transport design and implementation under a successor commission; external-exposure threat model |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — production federation successor is not chartered (ECOS-G NOT OPENED); candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — DEFERRED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-005 — Production node enrolment and attestation

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-005 |
| Title | Production node enrolment and attestation deferred (explicit test-harness enrolment only) |
| Origin | F18-4 commission F18-4-D (explicit node enrolment in isolated local test infrastructure); F18-4 review §3 observations O-5; F18-5 exclusion ledger (production node-enrolment protocols excluded) |
| Affected surface | `internal/mesh` enrolment (test-only, explicit, locally governed); no production enrolment protocol exists |
| Security consequence | A production deployment without attested enrolment could admit unverified nodes into trust relationships |
| Current mitigation | Enrolment explicit and governed in the PoC; unknown/revoked/expired peers refused and tested; production enrolment protocols excluded from PoC scope and recorded in the exclusion ledger |
| Residual severity | MEDIUM |
| Current disposition | DEFERRED |
| Authority decision | Production readiness NOT certified; successor-required (F18-5 exclusion ledger) |
| Required corrective action | Production-grade node-enrolment protocol and attestation manifests under a successor commission |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — DEFERRED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-006 — Registry anti-entropy and reconciliation scheduling

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-006 |
| Title | Registry anti-entropy and reconciliation scheduling deferred (explicit synchronisation initiation only) |
| Origin | F18-4 commission F18-4-C (explicit synchronisation initiation); F18-5 exclusion ledger (automated anti-entropy scheduling excluded) |
| Affected surface | `internal/distregistry` synchronisation (bounded, explicitly initiated) |
| Security consequence | Without scheduled reconciliation, stale or revoked records may persist on nodes until the next explicit exchange — extending revocation-lag windows |
| Current mitigation | Explicit authenticated synchronisation with integrity verification, version-aware updates, revocation propagation and anti-rollback; anti-entropy automation excluded and recorded |
| Residual severity | LOW |
| Current disposition | DEFERRED |
| Authority decision | Deferred with successor scheduling required (F18-5 exclusion ledger) |
| Required corrective action | Anti-entropy/reconciliation scheduling design that preserves revocation precedence and anti-rollback guarantees |
| Destination | ED-29 — Registry Family Federation Model (`.fugue/future/ED-29-registry-family-federation-model.md`) — Registry Lifecycle Model scope |
| Forward reference | ED-29 cross-reference note (added 2026-12-24) — pending formal successor scheduling |
| Back-reference | ADDED — ED-29 cross-reference note cites LATTICE-F18-SEC-006 and this register (2026-12-24) |
| Closure evidence | None — DEFERRED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-007 — Registry conflict-resolution expansion

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-007 |
| Title | Registry conflict-resolution expansion deferred (deterministic quarantine only; no merge algorithms) |
| Origin | F18-4 commission F18-4-C conflict rule and anti-rollback rule; F18-5 exclusion ledger (advanced conflict-merge algorithms excluded) |
| Affected surface | `internal/distregistry` conflict detection and quarantine |
| Security consequence | Unreconciled competing records remain excluded from active resolution; an expanded resolver introduced carelessly could resurrect revoked records or violate anti-rollback |
| Current mitigation | Deterministic conflict disposition; conflicting records quarantined with preserved conflict evidence; last-write-wins prohibited as an implicit authority rule; terminal revocation protection |
| Residual severity | LOW |
| Current disposition | DEFERRED |
| Authority decision | Deferred with successor scheduling required (F18-5 exclusion ledger) |
| Required corrective action | Expanded conflict-merge design that demonstrably preserves anti-rollback and terminal-revocation guarantees |
| Destination | ED-29 — Registry Family Federation Model (`.fugue/future/ED-29-registry-family-federation-model.md`) |
| Forward reference | ED-29 cross-reference note (added 2026-12-24) — pending formal successor scheduling |
| Back-reference | ADDED — ED-29 cross-reference note cites LATTICE-F18-SEC-007 and this register (2026-12-24) |
| Closure evidence | None — DEFERRED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-008 — Production registry rate limits and quotas

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-008 |
| Title | Production registry rate limits and quotas deferred (bounded PoC resource controls only) |
| Origin | F18-4 commission F18-4-C / SEC4-05 (resource limits prevent unbounded exchange, PoC class); F18-5 exclusion ledger (production registry quotas and rate limiting excluded; TM4-15 resource exhaustion) |
| Affected surface | `internal/distregistry` / `internal/mesh` exchange bounds |
| Security consequence | Unbounded exchange in a production deployment would enable resource-exhaustion denial of service |
| Current mitigation | PoC-class bounds executed (SEC4-05); production quotas excluded and recorded |
| Residual severity | LOW |
| Current disposition | DEFERRED |
| Authority decision | Deferred with successor scheduling required (F18-5 exclusion ledger) |
| Required corrective action | Production quota/rate-limit design and enforcement under a successor commission |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — DEFERRED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-009 — Cross-node provenance enrichment

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-009 |
| Title | Cross-node provenance enrichment carried (ADR-0157 PR-4 execution evidence / PR-5 delegation attribution depth) |
| Origin | F18-4 review §3 observation O-2 (provenance distributed between registry records and execution-boundary evidence; deeper provenance enrichment carried); F18-5 AC-22 / CK-45 / PS5-09 reconciliation obligations |
| Affected surface | Distributed attribution and audit evidence across service and Mesh boundaries |
| Security consequence | Gaps in provenance depth could limit forensic reconstruction of cross-node operations |
| Current mitigation | Complete execution attribution and secret-free audit evidence accepted at F18-3/F18-4; provenance explicitly distinguishes not-applicable from missing; F18-5 records any reconstruction gap without manufacturing provenance |
| Residual severity | LOW |
| Current disposition | CARRIED |
| Authority decision | Carried per F18-4 review O-2; F18-5 reconciliation mandatory |
| Required corrective action | Deeper provenance enrichment aligned with ADR-0157 PR-1..PR-6 where evidence supports it |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — CARRIED; F18-5 PS5-09 execution feeds reconciliation |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-010 — Production federation security controls

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-010 |
| Title | Production federation security controls NOT IMPLEMENTED / SUCCESSOR-REQUIRED |
| Origin | F18-4 review §8 (F18-5 must not silently expand into production federation, public-network deployment, OAuth/OIDC infrastructure); F18-5 exclusion ledger §16 (production TLS/mTLS, federation infrastructure, OAuth/OIDC provider integration, production secret management, availability/DR guarantees, performance SLOs) |
| Affected surface | Entire production federation surface (not implemented) |
| Security consequence | Any production deployment attempted before these controls exist would lack transport authentication, federation infrastructure, managed identity providers and secret management |
| Current mitigation | The implemented system is explicitly scoped to isolated local PoC infrastructure; loopback-only; no public-network deployment authorised; exclusion ledger forbids describing any excluded capability as production-ready |
| Residual severity | HIGH (risk class of the unimplemented production surface) — no HIGH/CRITICAL residual risk exists on implemented surfaces |
| Current disposition | NOT IMPLEMENTED / SUCCESSOR-REQUIRED |
| Authority decision | Production federation and external exposure NOT AUTHORISED (F18-4 review; F18-5 issuance unchanged; ECOS-G NOT OPENED / NOT CHARTERED) |
| Required corrective action | Successor programme commission covering transport security, federation infrastructure, identity-provider integration and secret management before any production deployment |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — successor programme (candidate ECOS-G) NOT CHARTERED; candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a successor programme is chartered |
| Closure evidence | None — NOT IMPLEMENTED |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-011 — Publisher authenticity not established at record level

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-011 |
| Title | Registry record authenticity depends on surrounding transport-level controls; records are not independently cryptographically signed (SHA-256 integrity ≠ publisher authenticity) |
| Origin | F18-4 review §5 (SHA-256 digest provides integrity only; no production authenticity guarantee inferred from the digest alone); F18-5 mandatory security-negative condition (valid digest with unauthorised publisher still refused — RI5-03 / TM5-07) |
| Affected surface | `internal/distregistry` record integrity; `internal/mesh` authenticated exchange |
| Security consequence | Outside the authenticated transport, a structurally valid, correctly digested record could not be attributed to a verified publisher by the record alone |
| Current mitigation | Surrounding authenticated transport, peer identity binding, trust evaluation and governance controls (accepted at F18-4); F18-5 must execute the negative test proving integrity is never confused with authenticity |
| Residual severity | MEDIUM |
| Current disposition | CARRIED |
| Authority decision | Acceptable for the isolated PoC; F18-5 must explicitly test the distinction; no production authenticity guarantee inferred from the digest alone (F18-4 review §5) |
| Required corrective action | Record-level publisher cryptographic signing (or equivalent) in a production successor, with the integrity/authenticity distinction preserved |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — candidate holding area `.fugue/future/unestablished` |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24) — pending backlink |
| Back-reference | PENDING — reciprocal reference recorded in the unestablished holding area (2026-12-24); condition remains OPEN until a formal successor concern exists |
| Closure evidence | None — CARRIED; F18-5 RI5-03/TM5-07 execution feeds reassessment |
| Last review | 2026-12-24 — F18-5.0 |

### LATTICE-F18-SEC-012 — Standing AB-3 exclusion-plane condition

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-012 |
| Title | Standing AB-3 exclusion-plane condition (TestAbsenceGoldenEstate sole standing regression failure) |
| Origin | Standing carried condition across F18-3/F18-4 baselines (1,922 and 1,988 top-level regressions); F18-4 review §6; ADDENDUM 01 §5 cross-reference requirement |
| Affected surface | Exclusion-plane test estate (`TestAbsenceGoldenEstate`) |
| Security consequence | The standing failure is attributed to the AB-3 exclusion-plane condition and does not weaken security-negative coverage; it is cross-referenced here because its exclusion-plane implications touch security-acceptance completeness |
| Current mitigation | Fully attributed, standing, and unwaived across every baseline of record; F18-5 must compare its final regression against the F18-4 baseline (1,988 top = 1,984/1/3 + 1,657 subtests) and preserve the attribution |
| Residual severity | LOW (non-security-weakening, carried unwaived) |
| Current disposition | CARRIED / NOT WAIVED |
| Authority decision | CARRIED / NOT WAIVED (unchanged by F18-4 acceptance and F18-5 issuance §4); disposition not altered by this cross-reference |
| Required corrective action | Governed by the standing AB-3 condition's own disposition — no security-side change authorised by this register |
| Destination | DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — the standing AB-3 condition's existing programme disposition governs; no security successor established |
| Forward reference | Standing programme state (AB-3 attribution carried in ECOS-F:18 tranche records) |
| Back-reference | N/A — cross-reference only; the existing AB-3 disposition is unchanged and not duplicated or reclassified |
| Closure evidence | None — CARRIED / NOT WAIVED |
| Last review | 2026-12-24 — F18-5.0 |

## Reconciliation status summary (F18-5.0 entry)

- Risks registered: 12 (minimum inventory per ADDENDUM 01 §5 plus two evidence-derived concerns SEC-011 and SEC-012).
- Bidirectional references COMPLETE: SEC-001, SEC-002, SEC-006, SEC-007 (ED-29 cross-reference note added 2026-12-24).
- Bidirectional references PENDING formal successor: SEC-003, SEC-004, SEC-005, SEC-008, SEC-009, SEC-010, SEC-011 — reciprocal notes recorded in `.fugue/future/unestablished/future-concerns.md` (allowed destination per ADDENDUM 01 §3); conditions remain OPEN until formal successor concerns exist.
- Cross-reference only: SEC-012 (existing AB-3 disposition governs, unchanged).
- No risk CLOSED. No risk silently waived or omitted. Destinations not invented.

*End of register.*
