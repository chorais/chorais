# F18-5-D6 — Provenance Reconstruction and ADR-0157 Reconciliation

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D6 of 12 (workstream F18-5-E)
Status: COMPLETE

Scope: verification that integrated operations can be reconstructed from available evidence without exposing secrets; reconciliation of the ADR-0157 provenance requirements identified in the F18-4 conformance addendum. Harness: `internal/f18integration/provenance_risk_test.go`.

## Population and disposition

| Case | Test of record | Result | Observed behaviour |
|---|---|---|---|
| PS5-01 | TestPS501ExecutionProvenanceReconstructed | PASS | Positive execution provenance reconstructed: originating request (closed static detail, no request-controlled values), service admission, attribution envelope; receiving-node and registry-revision fields recorded NOT APPLICABLE for a direct service call (explicitly distinguished from missing) |
| PS5-02 | TestPS502RefusalProvenanceReconstructed | PASS | Refusal provenance reconstructed; chain-evaluation refusal attributed in the service audit stream (trust-stream absence documented, not manufactured) |
| PS5-03 | TestPS503CredentialAttributableWithoutSecret | PASS | Credential identifier attributable without any secret |
| PS5-04 | TestPS504DelegationIdentifierAttributable | PASS | Delegation identifier attributable |
| PS5-05 | TestPS505TrustDecisionAttributable | PASS | Trust decision attributable |
| PS5-06 | TestPS506GovernanceDecisionAttributable | PASS | Governance decision attributable (see PR-5 limitation below) |
| PS5-07 | TestPS507ReceivingNodeAttributable | PASS | Receiving node attributable |
| PS5-08 | TestPS508RegistryIdentityRevisionAttributable | PASS | Registry record identity and revision attributable |
| PS5-09 | TestPS509ProvenanceReconciliationPR1toPR6 | PASS | ADR-0157 PR-1..PR-6 reconciled with executed evidence (below) |
| PS5-10 | TestPS510NoSecretInRegistryEvidence | PASS | No secret in registry evidence |
| PS5-11 | TestPS511NoSecretInAuditOrReplay | PASS | No secret in audit or replay surfaces (absent surfaces recorded as absent, nothing to scan) |
| PS5-12 | TestPS512NoSecretInServiceOutput | PASS | No secret in CLI or service output |

12/12 PASS. Population: 12 cases = commission matrix §12 exactly.

## ADR-0157 PR-1..PR-6 reconciliation (executed evidence from PS5-09)

| PR | Requirement | Reconstructed | Documented evidence limitation |
|---|---|---|---|
| PR-1 | Origin / request | YES | No request correlation identifier exists in either closed audit schema; correlation across boundaries is by operation class and evaluation instant only (closed static detail posture, ATTR-03). GAP RECORDED — SEC-009 / successor obligation |
| PR-2 | Principal + credential | YES | Refused admissions carry no principal or credential identifiers in the service stream (uniform-refusal posture); refusal-side principal attribution is durable only in the identity and trust streams and correlates temporally. GAP RECORDED |
| PR-3 | Delegation | YES | None |
| PR-4 | Trust decision | YES | None (PR-4 execution-evidence depth concern addressed by the attribution envelope; deeper enrichment carried as SEC-009) |
| PR-5 | Governance decision | PARTIAL | Accepted-execution governance grants used are carried on the attribution envelope of record but are NOT persisted in the durable service audit event schema; mesh governance refusals ARE durable in the node audit stream. GAP RECORDED — never manufactured |
| PR-6 | Execution outcome + receiving node + record revision | YES | None |

## Gap disposition rule compliance

Per commission §4 F18-5-E: existing evidence could not fully support PR-1, PR-2 (refusal side) and PR-5 (durable service-side grants). These are RECORDED AS GAPS with executed `t.Logf` evidence — no provenance manufactured, no new product fields introduced, no silent expansion. The gaps map to the carried register entry LATTICE-F18-SEC-009 (cross-node provenance enrichment) with successor destination recorded.

*End of F18-5-D6.*
