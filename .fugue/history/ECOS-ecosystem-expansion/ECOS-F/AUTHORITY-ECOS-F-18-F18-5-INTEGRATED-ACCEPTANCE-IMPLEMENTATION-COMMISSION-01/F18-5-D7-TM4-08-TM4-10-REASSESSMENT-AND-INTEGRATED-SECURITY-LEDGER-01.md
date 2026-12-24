# F18-5-D7 — TM4-08/TM4-10 Reassessment (§F18-5-F) and Integrated Security Ledger

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D7 of 12
Status: COMPLETE

## 1. F18-5.5 stage checkpoint

PASS — provenance (PS5-01..12), residual-risk (RISK5-01..06) and §F18-5-F reassessment populations executed and recorded; checkpoint recorded. Executed at `9d370b0`, re-verified post-correction in the regression of record.

## 2. TM4-08 reassessment — Cross-node principal confusion

Commission current disposition: MEDIUM / CARRIED. Required evidence per commission §4 F18-5-F:

| Required evidence | Executed test | Observed result |
|---|---|---|
| Node-qualified principal identity | RISK5-01, RISK5-06 | OBSERVED — same principal ID resolved per receiving-node domain; distinct credentials per domain; node-scoped grants (fetch refused at node-b for the shared name, admitted at node-a); node-scoped audit attribution |
| Cross-node same-name collision | RISK5-01, RISK5-02, RISK5-06 | OBSERVED — a node-a-domain credential for a principal ID that also exists at node-b is refused (unauthenticated); node-b's own domain credential for the same ID resolves to its enrolled peer relationship and is admitted |
| Credential-owner binding | RISK5-03, RISK5-06 | OBSERVED — CredentialOwnerID preserves the credential's owning principal in both execution modes; a service credential cannot ride a delegation whose acting principal is not exactly the credential owner (typed execution-refused) |
| Receiving-node principal resolution | RISK5-02, RISK5-06 | OBSERVED — a remote same-named credential is refused at authentication; the local same-named credential authenticates but is refused at authorisation unless enrolled |
| No remote-to-local principal substitution | RISK5-02 | OBSERVED — principal identity is node-qualified, never name-qualified |

**Assessment:** all five required evidence classes are executed and observed. However, the executed evidence demonstrates the behaviour of the accepted contracts; the node-qualification of principal identity is not formalised as an explicit contract surface (formalisation was reserved for successor work in the F18-4 adjudication). No new executed evidence justifies reducing the structural risk classification beyond the observed mitigation.

**Disposition: MEDIUM / CARRIED (unchanged).** Reduction to LOW is NOT claimed. Successor mitigation: formalise node-qualified principal identity as an explicit contract surface; successor obligation recorded in the risk register (LATTICE-F18-SEC-001) and in D8.

## 3. TM4-10 reassessment — Partition-induced stale trust

Commission current disposition: MEDIUM / CARRIED. Required evidence per commission §4 F18-5-F:

| Required evidence | Executed test | Observed result |
|---|---|---|
| Trust revocation during partition | RISK5-04, MR5-07 | OBSERVED — trust and credential revocations applied during a partition are enforced locally at the receiving node on reconnect; no unsafe state produced while partitioned |
| Revocation knowledge at the receiving node | MR5-07, RISK5-04 | OBSERVED — revocation enforced at the receiving node regardless of partition lag |
| Behaviour before reconnection | MR5-05, MR5-06 | OBSERVED — partition prevents unsafe exchange; interrupted exchange leaves consistent state; no unsafe exchange occurred while partitioned |
| Behaviour after reconnection | MR5-09, MR5-10, RISK5-05 | OBSERVED — recovery reauthenticates peers and reevaluates trust; an expired trust relationship is refused after the interruption; only a freshly reestablished trust record admits exchange; stale-trust reevaluation on every operation (no session reuse) |
| Residual revocation-lag exposure | RISK5-06 | OBSERVED — the revocation lag is bounded to the pre-reconnect window. This exposure is STRUCTURAL: a node partitioned from the revoking authority cannot learn of a revocation before reconnection. Executed tests demonstrate bounded exposure, not its elimination |

**Assessment:** all required evidence classes are executed and observed; the mitigation is strong (bounded lag, enforced at every operation, no session reuse). However, the pre-reconnect revocation-lag window is inherent to distributed revocation without push-based invalidation or gossip; executed evidence cannot reduce a structural exposure to LOW.

**Disposition: MEDIUM / CARRIED (unchanged).** Reduction to LOW is NOT claimed. Successor mitigation: successor work may consider revocation propagation latency guarantees (anti-entropy scheduling is deferred, SEC-006) or explicit stale-knowledge acknowledgement semantics; recorded in the risk register (LATTICE-F18-SEC-002) and in D8.

## 4. Risk disposition rule compliance

Commission §4 F18-5-F: "A risk may be reduced from MEDIUM to LOW only with new executed evidence supporting the reduction." The executed evidence (RISK5-01..06) supports the MITIGATION being observed, but does not support LOW classification for either risk: TM4-08 because formalisation remains successor work, TM4-10 because the exposure is structural. Both remain **MEDIUM / CARRIED**, consistent with the F18-4 review adjudication and the F18-5 issuance binding qualifications. The executed RISK5-06 test records this explicitly ("classification MEDIUM-or-LOW; LOW is NOT claimed here").

F18-5 GREEN does not require every MEDIUM risk to become LOW — it requires accurate classification, bounded exposure and no unresolved HIGH/CRITICAL risk on the implemented surfaces. All satisfied.

## 5. Integrated security ledger

| Threat class | Count | Residual disposition |
|---|---|---|
| TM5-01..20 integrated threats | 20 | LOW × 15; MEDIUM × 5 (all mapping to carried register entries SEC-001/SEC-009/SEC-011 or the documented TM4-10 structural exposure) — see D1 §3 |
| Unresolved HIGH/CRITICAL | 0 | GREEN rule satisfied |
| New MEDIUM risks introduced by integration | 0 | All MEDIUM residuals pre-date F18-5 and are carried with successor dispositions |
| Security-negative tests weakened | 0 | RI5-07 strengthened (converted from captured observation to genuine acceptance assertion); none deleted, bypassed or weakened |
| Secret leakage | 0 | PS5-10/11/12 executed |
| SEC-013 corrective defect | 1 | Corrected; LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE (NOT closed — Authority determines closure) |

## 6. Register reconciliation summary

- Register: `.fugue/future/risks/LATTICE-F-18-SECURITY.md` — 13 risks.
- No risk CLOSED. Destinations not invented. Bidirectional references complete for ED-29 destinations (SEC-001/002/006/007); unestablished holding notes recorded for the remainder (backlink conditions OPEN).
- SEC-013 updated per corrective instrument §6: LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE.
- TM4-08 (SEC-001) and TM4-10 (SEC-002): MEDIUM / CARRIED, last-review refreshed with the executed F18-5 reassessment evidence.

*End of F18-5-D7.*
