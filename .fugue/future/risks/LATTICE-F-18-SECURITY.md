# LATTICE-F-18-SECURITY — ECOS-F:18 Security-Risk Register

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Register instrument: ADDENDUM 01 — AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01 (ISSUED / BINDING / OPERATIVE under AUTHORITY-ECOS-F-18-F18-5-FINAL-IMPLEMENTATION-RELEASE-01)
Created: 2026-12-24 (F18-5.0, upon issuance)
Last review: 2026-12-24 — F18-5 final acceptance and ECOS-F:18 closure (AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01: SEC-013 → CLOSED / MITIGATED / AUTHORITY ACCEPTED; seven MEDIUM risk references confirmed CARRIED / NOT WAIVED; register remains binding for successor governance)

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
| LATTICE-F18-SEC-013 | Registry duplicate same-revision republication not idempotent under the process clock (F18-5 material conflict) | LOW (availability/correctness; zero security impact) | MITIGATED / PENDING AUTHORITY ACCEPTANCE |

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
| Closure evidence | None — OPEN / CARRIED; F18-5 RISK5-01..03 executed (same-name principals distinct, no remote principal substitution, credential-owner binding) but the full §F18-5-F reassessment was NOT completed at the material-conflict STOP; executed evidence does not justify a severity reduction |
| Last review | 2026-12-24 — F18-5 material-conflict STOP (disposition unchanged MEDIUM / CARRIED) |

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
| Closure evidence | None — OPEN / CARRIED; F18-5 MR5-07..10 / RISK5-04..05 executed (revocation during partition survives recovery, trust expiry enforced, recovery reauthenticates and reevaluates) but the full §F18-5-F reassessment was NOT completed at the material-conflict STOP; residual revocation-lag exposure unchanged |
| Last review | 2026-12-24 — F18-5 material-conflict STOP (disposition unchanged MEDIUM / CARRIED) |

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
| Closure evidence | None — CARRIED; F18-5 PS5-09 executed and recorded the concrete gaps PR-1 (no request-correlation identifier), PR-2 (refused admissions carry no principal identifiers) and PR-5 (GovernanceGrantsUsed not in the durable mesh audit schema) as t.Logf observations — never manufactured (see the F18-5 material-conflict STOP return §3) |
| Last review | 2026-12-24 — F18-5 material-conflict STOP (disposition unchanged CARRIED) |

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
| Closure evidence | None — CARRIED; F18-5 RI5-03/TM5-07 EXECUTED: a structurally valid, correctly digested record from an unauthorised publisher is refused (mandatory security-negative condition satisfied); the distinction integrity ≠ authenticity is demonstrated on the implemented surface |
| Last review | 2026-12-24 — F18-5 material-conflict STOP (disposition unchanged MEDIUM / CARRIED) |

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

### LATTICE-F18-SEC-013 — Registry duplicate same-revision republication not idempotent under the process clock

| Field | Value |
|---|---|
| Risk ID | LATTICE-F18-SEC-013 |
| Title | F18-5 material conflict: duplicate same-revision republication through the node boundary is not idempotent under the process clock — the publisher's own live record quarantines itself as ResolutionConflicting |
| Origin | F18-5 material-conflict STOP under commission §2 / §19 (`F18-5-MATERIAL-CONFLICT-STOP-RETURN-01.md`, this tranche's commission directory); reproduced by TestRI507DuplicatePublicationDeterministic; test-infrastructure commit of record lattice 9d370b0; product baseline f6c1663 untouched |
| Affected surface | `internal/distregistry` — Publish re-stamps `PublishedAt = opts.Now.UTC()` and recomputes the digest on every publication call (store.go ~L127); admitLocked compares digests at equal revision and calls writeConflict on difference (sync.go ~L160-172). Accepted F18-4 contract REG4-07 evidence does not generalise under a non-fixed clock; touches F18-5-AC-17 duplicate leg, RI5-07 and SYNC-04 |
| Security consequence | NONE — fail-closed quarantine; no authority creation, no revocation bypass, no anti-rollback weakening, no secret exposure. Availability/correctness only: a node republicating its own identical record degrades its own live record into conflict state |
| Current mitigation | Fail-closed conflict quarantine with preserved conflict evidence; anti-rollback and terminal-revocation guards verified untouched; the defect is captured by an executed deterministic reproduction test; MITIGATED 2026-12-24 by the bounded Option B correction — `internal/distregistry/store.go` Publish now dispositions semantic-identical equal-revision duplicates BEFORE the PublishedAt re-stamp and digest recompute, returning the stored record unchanged (original PublishedAt/digest/revision preserved, no conflict, one suppression audit event); sync.go untouched |
| Residual severity | LOW (availability/correctness; zero security impact on implemented surfaces) |
| Current disposition | CLOSED / MITIGATED / AUTHORITY ACCEPTED (2026-12-24 — AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01 §3; previously MITIGATED / PENDING AUTHORITY ACCEPTANCE per the corrective instrument §6) |
| Authority decision | AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01 (ISSUED / BINDING / OPERATIVE, recorded chorais b678213e): material-conflict STOP accepted; bounded Option B correction authorised and executed; F18-5 resumption conditionally authorised after 12/12 corrective pass. THEN AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01 (ISSUED / BINDING / OPERATIVE, recorded chorais at the closure-recording commit) §3: "LATTICE-F18-SEC-013: CLOSED / MITIGATED / AUTHORITY ACCEPTED" — the registry duplicate corrective acceptance is recorded with DUP-COR 12/12, DUPX 12/12, REG4-07 reconciled, RI5-07 PASS, SYNC-04 reconciled; original risk history remains intact and this entry and its provenance are NOT deleted |
| Required corrective action | COMPLETE — CORRECTED 2026-12-24 under the corrective instrument (12/12 DUP-COR gates PASS; DUPX-01..12 all PASS; REG4-07 / SYNC-04 re-executed PASS; RI5-07 converted from captured observation to genuine acceptance assertion — not deleted, bypassed or weakened) and ACCEPTED by the Authority at the final F18-5 milestone review (closure instrument §3). No outstanding corrective action |
| Destination | CLOSED — no successor concern required; the defect was corrected and Authority-accepted within ECOS-F:18 (closure instrument §3). Historical holding-area note in `.fugue/future/unestablished/future-concerns.md` preserved |
| Forward reference | `.fugue/future/unestablished/future-concerns.md` register note (added 2026-12-24; updated to MITIGATED / PENDING AUTHORITY ACCEPTANCE 2026-12-24; updated to CLOSED / AUTHORITY ACCEPTED 2026-12-24) |
| Back-reference | RESOLVED BY CLOSURE — reciprocal reference recorded in the unestablished holding area (2026-12-24) now records the Authority closure; the pending-backlink condition terminates with the risk's closure (no successor concern exists or is required for a corrected, closed defect) |
| Closure evidence | Corrective implementation commit of record lattice e41f5ad (lineage f6c1663 <- 9d370b0 <- e41f5ad; product-line change confined to internal/distregistry/store.go); DUP-COR-01..12 PASS with executed evidence; DUPX-01..12 PASS (internal/distregistry/duplicate_correction_test.go); REG4-07 / RI5-07 / SYNC-04 reconciled; full regression of record 2,066 top-level = 2,062 PASS / 1 FAIL / 3 SKIP + 1,835 subtests — zero unexplained regression; sole failure TestAbsenceGoldenEstate AB-3-attributed CARRIED / NOT WAIVED; F18-5 milestone return GREEN submitted (chorais 33943ac6, D1..D12); final closure instrument AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01 §3 ACCEPTED |
| Last review | 2026-12-24 — F18-5 final acceptance and ECOS-F:18 closure (Authority closure determination) |

#### SEC-013 corrective reconciliation (DUP-COR-12, 2026-12-24)

Recorded additively; the pre-correction record above is preserved in the
material-conflict STOP return and this register's history.

- Instrument: AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01 (recorded verbatim chorais b678213e).
- Defect reproduced pre-correction (DUP-COR-01): advancing-clock republication through the real node boundary quarantined the publisher's own live record as ResolutionConflicting.
- Bounded Option B correction implemented in `internal/distregistry/store.go` ONLY: equal-revision `semanticBodyEqual` duplicate disposition inside Publish's lock, before the PublishedAt re-stamp and digest recompute; semantic identity evaluated over every governed field excluding only server-generated PublishedAt and derived Digest; nil and empty capability sets equal, order significant; terminal states never match, so quarantine/stale/terminal behaviour preserved byte-identical. `sync.go` untouched (not authorised).
- Gates DUP-COR-01..11 PASS; DUP-COR-12 (this register reconciliation) recorded by this update. DUPX-01..12 all PASS (`internal/distregistry/duplicate_correction_test.go`).
- Corrective acceptance reconciliation: REG4-07 PASS, SYNC-04 PASS, RI5-07 converted from captured observation to a genuine acceptance assertion in `internal/f18integration/registry_integrity_test.go` (same-revision republication under the advancing clock now idempotent, returns the stored record unchanged, NOT quarantined; peer exchange remains duplicate/no-op).
- Full regression of record: 2,066 top-level = 2,062 PASS / 1 FAIL / 3 SKIP (gated live-LLM) + 1,835 subtests PASS — delta vs the STOP baseline (2,054) exactly +12 top-level (DUPX), zero subtest delta, zero unexplained regression.
- Register disposition after correction per instrument §6: LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE. Do NOT mark CLOSED merely because corrective tests pass; the Authority determines final closure at the F18-5 milestone return, which must include the corrective commit e41f5ad, DUP-COR and DUPX evidence, REG4-07/RI5-07/SYNC-04 results, regression reconciliation, reciprocal future-concern references and the proposed closure disposition.

## Reconciliation status summary (F18-5 bounded corrective verification, DUP-COR-12)

- Risks registered: 13 (minimum inventory per ADDENDUM 01 §5, plus evidence-derived concerns SEC-011, SEC-012 and the F18-5 material conflict SEC-013 added additively).
- Bidirectional references COMPLETE: SEC-001, SEC-002, SEC-006, SEC-007 (ED-29 cross-reference note added 2026-12-24).
- Bidirectional references PENDING formal successor: SEC-003, SEC-004, SEC-005, SEC-008, SEC-009, SEC-010, SEC-011, SEC-013 — reciprocal notes recorded in `.fugue/future/unestablished/future-concerns.md` (allowed destination per ADDENDUM 01 §3); conditions remain OPEN until formal successor concerns exist.
- Cross-reference only: SEC-012 (existing AB-3 disposition governs, unchanged).
- No risk CLOSED. No risk silently waived or omitted. Destinations not invented.
- SEC-013 disposition updated per AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01 §6: LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE (corrective implementation commit of record lattice e41f5ad; DUP-COR-01..12 and DUPX-01..12 PASS; REG4-07 / RI5-07 / SYNC-04 reconciled; regression of record 2,066 = 2,062/1/3 + 1,835 subtests). The risk is NOT closed — final closure is determined by the Authority at the F18-5 milestone review.
- The F18-5 milestone return (GREEN/AMBER/RED) and the complete deliverable set D1..D12 are being produced under the conditional resumption authority and end in STOP at the final F18-5 Authority review.

#### SEC-013 final closure (2026-12-24 — AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01 §3)

Recorded additively; the pre-closure record above (including the DUP-COR-12
reconciliation) is preserved intact. Closure does NOT authorise deletion of
this risk entry or its provenance.

- Authority determination (verbatim): "LATTICE-F18-SEC-013: CLOSED / MITIGATED / AUTHORITY ACCEPTED."
- The Authority accepted the bounded correction to `internal/distregistry/store.go` (corrective implementation `e41f5ad`): equal-revision semantic duplicate publication idempotent; original publication timestamp, digest and revision preserved; identical duplicates do not create conflicts; materially different equal-revision content remains conflicting; stale revisions remain rejected; terminal revocation and withdrawal protections remain effective; synchronisation remains safe after duplicate publication.
- Corrective evidence accepted: DUP-COR-01..12 12/12 PASS; DUPX-01..12 12/12 PASS; REG4-07 reconciled; RI5-07 PASS; SYNC-04 reconciled.
- Register updates recorded per instrument §3: original defect and material-conflict STOP; corrective instrument; implementation commit `e41f5ad`; DUP-COR and DUPX evidence; final Authority closure; historical future-concern references. Original risk history intact.
- ECOS-F:18 ACCEPTED GREEN / CLOSED in the same instrument; the seven MEDIUM risk references (TM4-08, TM4-10, TM5-05, TM5-07, TM5-12, TM5-17, TM5-19 → SEC-001, SEC-002, SEC-009, SEC-011) remain CARRIED / NOT WAIVED and are NOT reduced to LOW by this acceptance; the register remains binding for successor governance.

## Reconciliation status summary (F18-5 final acceptance and ECOS-F:18 closure, 2026-12-24)

Supersedes the DUP-COR-12-era statements below as of this write point; those
statements (including "No risk CLOSED") were accurate at their write point and
are preserved verbatim as historical record.

- Risks registered: 13. **SEC-013 CLOSED / MITIGATED / AUTHORITY ACCEPTED** per AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01 §3 — the only risk closed in this register, with full historical traceability preserved.
- SEC-001 (TM4-08), SEC-002 (TM4-10, TM5-12, TM5-19), SEC-009 (TM5-17), SEC-011 (TM5-07): MEDIUM / CARRIED — confirmed CARRIED / NOT WAIVED by the closure instrument §4; no carried MEDIUM risk is reduced to LOW; mandatory successor traceability maintained; unassigned destinations remain AUTHORITY DETERMINATION REQUIRED.
- SEC-003..SEC-005, SEC-008, SEC-010: DEFERRED / SPECIFICATION-BOUND / SUCCESSOR-REQUIRED dispositions unchanged; forward references and holding-area notes maintained.
- SEC-012 (standing AB-3 cross-reference): CARRIED / NOT WAIVED — closure instrument §5 records AB-3 as a standing exclusion-plane condition, not represented as passing and not closed by ECOS-F:18 acceptance.
- Register remains binding for successor governance per closure instrument §4 ("ECOS-F:18 closure does not waive these obligations").

*End of register.*
