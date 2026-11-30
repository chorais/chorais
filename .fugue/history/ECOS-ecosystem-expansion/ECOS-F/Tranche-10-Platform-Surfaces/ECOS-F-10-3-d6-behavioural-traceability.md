# ECOS-F:10:3 — D-6 Behavioural Traceability

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-6
Executor: Fugue · Status: COMPLETE

## 1. Purpose

Complete feature-level traceability for the realised platform estate (`lattice/internal/platform/`, commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`): every realised feature traces to a Specification Requirement (:10:2 estate, ECOS-F-10-2-d1..d7), a Boundary Constraint (:10:1 ratified estate, PB-1..PB-12 / OC / OB) and a Milestone Condition (M8-1..M8-12), with the behavioural evidence that demonstrates it.

## 2. Implementation Sequence Compliance

The mandated :10:2 ordering was realised without deviation:

1. PS-2 Configuration (`config.go`)
2. PS-5/PS-6 Packaging & Distribution (`package.go`)
3. PS-1 Deployment (`deploy.go`)
4. PS-3/PS-4 Authentication & Secrets (`authsecrets.go`)
5. PS-7/PS-8 Operations & Observability (`operations.go`)

Shared doctrine (`refusal.go`, `doc.go`) and the behavioural corpus (`platform_test.go`) sit across the sequence as the realisation proceeded.

## 3. Traceability Matrix

| # | Realised feature | Specification Requirement | Boundary Constraint | Milestone Condition | Behavioural evidence |
|---|---|---|---|---|---|
| T-1 | Declarative versioned configuration schema, closed catalogue | CFG-1..CFG-6 | PB-8, F10-R-6 | M8-2 | `TestConfigurationAcceptsValidDocumentAndMaterialisesDefaults`; `TestFrozenKernelUnrepresentableAtAnySchemaVersion` |
| T-2 | Typed denial corpus, deny-by-default | CFG-9..CFG-13 | PB-10, X-2 | M8-2 | `TestConfigurationDenyByDefaultCorpus` |
| T-3 | Frozen-kernel, secret and identity keys unrepresentable at construction | CFG-13(e), CFG-7, CFG-8 | X-2, X-3, PB-2, PB-3 | M8-2 | `TestFrozenKernelUnrepresentableAtAnySchemaVersion`; `TestConfigurationDenyByDefaultCorpus` |
| T-4 | Provenance-required application, append-only provenance, non-secret fingerprints | CFG-12, CFG-14..CFG-18 | PB-8, PB-11 | M8-2, M8-8 | `TestConfigurationProvenanceAndApplication` |
| T-5 | Deterministic packaging with digest | PKG-1, PKG-4 | PB-10 | M8-1 (reproducibility) | `TestPackagingDeterminism` |
| T-6 | REGENERATION GATE integration | PKG-2, PKG-3 | PB-12, DX-5 | M8-1 | `TestPackagingDeterminism`; `TestPackagingRefusals` |
| T-7 | Repository-truth posture (SP-3): clean tree, commit identity, gate result + revision provenance | RT-1..RT-5 | F10-R-5, PB-12 | M8-1 | `TestPackagingMandatoryProvenance`; `TestPackagingRefusals` |
| T-8 | Unverifiable-provenance posture (completeness before divergence) | RT-6 | PB-10, RT-8 | M8-1 | `TestPackagingRefusals` |
| T-9 | Typed divergence failure | RT-7, RT-9 | PB-10, OB-4 | M8-1 | `TestPackagingRefusals` |
| T-10 | Integrity-preserving distribution with receipts, fail-closed both directions | DST-1..DST-4, RT-8 | PB-8, PB-11 | M8-1 | `TestDistributionReceiptVerification` |
| T-11 | Distribution non-scope (no federation/identity/lineage semantics; no authority mutation) | DST-5, DST-6 | F12-B exclusion, PB-9/M8-11 | M8-11 | `TestDistributionReceiptVerification`; `TestZeroGrantStructural` |
| T-12 | Single-node deployment of verified packages only | DEP-1..DEP-6 | SI-1, PB-7, PB-5 | M8-1, M8-9 | `TestDeploymentChainWithRollbackAndRestartPurity` |
| T-13 | Read-only deployment verification, seam responsiveness, typed failure | DEP-7..DEP-9 | PB-10, X-8 | M8-1 | `TestDeploymentChainWithRollbackAndRestartPurity` |
| T-14 | Provenance-verified rollback without capability-state rewrite | DEP-10..DEP-13 | PB-6, M8-8 lineage | M8-8 | `TestDeploymentChainWithRollbackAndRestartPurity` |
| T-15 | Restart purity: recorded outcomes only; no recomputation; never a stimulus source | DEP-14..DEP-16 | OC-5, X-8, RI-5 posture | M8-7 | `TestDeploymentChainWithRollbackAndRestartPurity` |
| T-16 | Configuration→instance binding (S-class supply) | CFG-18 linkage | PB-8 | M8-2 | exercised in deployment chain corpus |
| T-17 | Closed authentication gate with typed fail-closed refusals | AUTH-1, AUTH-3, AUTH-8 | PB-4, OC-1 | M8-4 | `TestAuthenticationGateCatalogue` |
| T-18 | Legitimacy-only roles; full-decision audit | AUTH-2, AUTH-5, AUTH-9 | PB-3, PB-4, OB-3 | M8-4, M8-5 | `TestAuthenticationGateCatalogue` |
| T-19 | Facet-split routing of identity-requiring requirements | AUTH-7 | OB-4, F10-R-3, PB-3 | M8-4 | `TestFacetSplitRouting` |
| T-20 | Secrets protect operation; provisioning without evaluation; access-only rotation | SEC-1..SEC-3, SEC-6 | PB-2 | M8-3 | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` |
| T-21 | Absence-of-persistence; redaction discipline; fingerprint refusal; ephemeral material | SEC-4, SEC-5, SEC-7..SEC-9 | PB-2, X-3, OC-4 | M8-3 | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` |
| T-22 | Append-only operational plane with audit/event/finding classes | OPS-1, OPS-9..OPS-13 | PB-8, PB-11, OC-7 | M8-5 | `TestNonAssessmentMarkerContract`; `TestFindingsRouteToAuthorityOnly` |
| T-23 | SP-4 non-assessment marker, mandatory and detectable | OBS-1, OBS-2 | SP-4, X-6, PB-11 | M8-6 | `TestNonAssessmentMarkerContract` |
| T-24 | No governance-equivalent records; no authority mutation paths | OPS-5, OPS-6 | OB-1, OB-2, PB-4, PB-9 | M8-5, M8-11 | `TestNoGovernanceMintage`; `TestZeroGrantStructural` |
| T-25 | No certified-surface bypass; no administrative backdoor; pause territory invisible | OPS-7, OPS-8 | OB-5, OB-6, PB-5, X-9 | M8-9 | `TestNoGovernanceMintage`; `TestZeroGrantStructural` |
| T-26 | Findings route to Authority only; no resolution path; findings never trigger estates | OPS-4, OPS-14, OPS-15 | OB-4, X-6, PB-11 | M8-6 | `TestFindingsRouteToAuthorityOnly` |
| T-27 | Evidence-boundary separation (certification consumes extracts, never the plane) | OBS-4 | PB-11 | M8-8 | `TestNonAssessmentMarkerContract` |
| T-28 | Read-only health check without capability re-execution | OPS-2, OBS-5..OBS-8 | OC-6, X-8, F10-R-1 | M8-7 | deployment chain corpus; `TestNoGovernanceMintage` |

## 4. Dark-Test Estate (X-1..X-9) Coverage

The :10:1-ratified negative-verification catalogue is grounded structurally in the realisation and exercised by the corpus:

- X-2 (frozen-kernel unrepresentable): schema construction screening — T-3.
- X-3 (secret/credential-free records): CFG-7/SEC-4/SEC-7 — T-21, plus corpus-wide serialisation scan.
- X-6 (telemetry never assessment input): SP-4 marker contract — T-23, T-26.
- X-8 (no deploy/restart recomputation): DEP-8/DEP-14 structural absence — T-13, T-15.
- X-9 (no certified-surface bypass): no write path into certified estates, no backdoor — T-25, T-28.

X-1, X-4, X-5 and X-7 are discharged by structural absence (no field, parameter or method in the realised types can express the prohibited form; verified by `TestZeroGrantStructural` and `TestNoGovernanceMintage`) and receive their behavioural dark-evidence treatment at :10:4 per D-6 of :10:2 (Verification Obligations).

## 5. Coverage Statement

Every specification requirement family in the mandated sequence (CFG, PKG, RT, DST, DEP, AUTH, SEC, OPS, OBS) is realised and evidenced; every realised feature appears in the matrix with all three trace anchors; no realised feature lacks a specification requirement, and no ratified requirement family is unrealised.
