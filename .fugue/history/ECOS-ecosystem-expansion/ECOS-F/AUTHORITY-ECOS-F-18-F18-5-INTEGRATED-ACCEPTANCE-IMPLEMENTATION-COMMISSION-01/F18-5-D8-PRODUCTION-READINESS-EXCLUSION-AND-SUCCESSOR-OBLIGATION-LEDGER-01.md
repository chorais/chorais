# F18-5-D8 — Production-Readiness Exclusion and Successor-Obligation Ledger

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D8 of 12 (commission Instrument 4 §16)
Status: COMPLETE

## 1. Production-readiness exclusion ledger

Integrated PoC acceptance (F18-5 GREEN) does NOT certify any of the following. No excluded capability may be described as production-ready.

| # | Excluded capability | Classification | Register cross-reference |
|---|---|---|---|
| 1 | Public-network deployment | NOT IMPLEMENTED / NOT TESTED | SEC-004 |
| 2 | Production TLS or mutual TLS | NOT IMPLEMENTED | SEC-004 |
| 3 | Production federation infrastructure | NOT IMPLEMENTED / SUCCESSOR-REQUIRED | SEC-010 |
| 4 | OAuth/OIDC provider integration | NOT IMPLEMENTED / SUCCESSOR-REQUIRED | SEC-004 family |
| 5 | Production node-enrolment protocols | NOT IMPLEMENTED | SEC-005 |
| 6 | Automated anti-entropy scheduling | NOT IMPLEMENTED | SEC-006 |
| 7 | Advanced conflict-merge algorithms | NOT IMPLEMENTED | SEC-007 |
| 8 | Production registry quotas and rate limiting | NOT IMPLEMENTED | SEC-008 |
| 9 | Production-grade attestation manifests | NOT IMPLEMENTED | SEC-005 family |
| 10 | Operational CI-platform controls | SPECIFICATION-BOUND / NOT OPERATIONALLY CERTIFIED | SEC-003 (CI-SEC-01..12) |
| 11 | Production secret-management infrastructure | NOT IMPLEMENTED | SEC-004 family |
| 12 | Production availability or disaster-recovery guarantees | NOT TESTED | SEC-010 family |
| 13 | Performance or scalability service-level objectives | NOT TESTED | Successor determination required |

Classification legend per commission §16: NOT IMPLEMENTED / NOT TESTED / SPECIFICATION-BOUND / SUCCESSOR-REQUIRED.

## 2. Successor-obligation ledger

Successor obligations arise from: the F18-4 review P0/P1 obligations; the F18-5 commission §4 F18-5-F reassessments; the exclusion ledger above; and the carried risk-register entries.

| Priority | Obligation | Source | Destination |
|---|---|---|---|
| P0 | Formalise node-qualified principal identity as an explicit contract surface | F18-5-F TM4-08 reassessment (D7 §2) | LATTICE-F18-SEC-001 — ED-29 cross-reference recorded |
| P0 | Address partition revocation-lag exposure (propagation latency guarantees or stale-knowledge semantics) | F18-5-F TM4-10 reassessment (D7 §3) | LATTICE-F18-SEC-002 — ED-29 cross-reference recorded |
| P0 | Record-level publisher authenticity (integrity ≠ authenticity — RI5-03 demonstrated the distinction; production needs an authenticity guarantee) | F18-4 review §5; RI5-03/TM5-07 | LATTICE-F18-SEC-011 |
| P0 | Provenance enrichment: durable request correlation IDs (PR-1), refusal-side principal attribution (PR-2), durable service-side governance grants (PR-5) | F18-5-D6 PS5-09 executed gap evidence | LATTICE-F18-SEC-009 |
| P0 | Production federation security controls (transport, enrolment, attestation, secret management) | Exclusion ledger | LATTICE-F18-SEC-004/005/010 |
| P1 | Anti-entropy scheduling, conflict-merge expansion, registry quotas — production registry operations | Exclusion ledger | LATTICE-F18-SEC-006/007/008 |
| P1 | CI-SEC-01..12 operational adoption prerequisites | CLI/CI instruments; SPECIFICATION-BOUND | LATTICE-F18-SEC-003 |
| Carried | Standing AB-3 exclusion-plane condition (TestAbsenceGoldenEstate) — cross-referenced where its implications affect security acceptance; existing unwaived disposition unchanged | Standing | LATTICE-F18-SEC-012 (cross-reference only) |
| Pending acceptance | Registry duplicate-publication idempotency — corrected (e41f5ad); MITIGATED / PENDING AUTHORITY ACCEPTANCE; closure by Authority determination | Corrective instrument | LATTICE-F18-SEC-013 |

## 3. Successor-programme boundaries

F18-5 GREEN does NOT authorise: production federation; public-network deployment; automated anti-entropy scheduling; new conflict-merge algorithms; OAuth/OIDC infrastructure; new Chord or Engram semantics; changes to protected ADRs or authority contracts. ECOS-G remains NOT OPENED / NOT CHARTERED; any successor programme requires a separate Authority charter.

## 4. Risk-register integration

The complete register reconciliation (13 risks, bidirectional reference status, no-closure rule) is recorded in D7 §6 and in `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (last review 2026-12-24, corrective verification). Register completeness and backlink verification are crosswalked at F18-5-RISK-AC-01..08 in D10.

*End of F18-5-D8.*
