# ECOS-F:10:3 — D-3 Deployment Realisation (PS-1)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-3
Executor: Fugue · Status: REALISED · Verified (build, vet, uncached tests, REGENERATION GATE PASS)

## 1. Scope

Realises the ratified Deployment Specification (ECOS-F-10-2-d3) — surface PS-1, requirements DEP-1..DEP-16 — in `lattice/internal/platform/deploy.go`, preserving SI-1 (single-node), PB-7, OC-5 and the Class-X bindings X-8/X-9.

## 2. Realisation Map

| Requirement | Realised by | Posture |
|---|---|---|
| DEP-1 | `Instance` — installed single-node estate instance; records package digest, provenance, seams, configuration; no multi-node/coordinated/distributed deployment form exists | single-node (SI-1) |
| DEP-2 | `Deploy` — consumes verified packaged state only; `VerifyPackage` gate (DST-3-equivalent digest + RT-6 provenance); unverifiable artefact typed-refused (`ClassUnverifiable`) | fail-closed |
| DEP-3 | `Deploy` — acts on already-certified capability state; never constructs, re-derives or re-validates capability semantics (PB-1; F10-R-1) | consumption-only |
| DEP-4 | `DeploymentRecord` — operational-plane record of the deployment act (O-1/O-4 posture), SP-4 marker | recorded |
| DEP-5 | `SeamRefs` — no topology fields; no field names multiple execution targets, coordinators or peer estates; topology is unrepresentable in the type (AE-3: estate-relative addressing awareness permitted, execution awareness prohibited) | structural |
| DEP-6 | `Deploy` — declarative and recorded; the deployment record is the only trace; no ad hoc environment mutation | declarative |
| DEP-7 | `VerifyDeployment`/`seamResponsive` — read-only verification: digest equivalence, provenance match, seam responsiveness (path exists and is readable) | read-only |
| DEP-8 | `VerifyDeployment` — reads recorded state only; never re-executes capability behaviour to determine correctness (the health check that re-runs engine outcomes is the canonical F10-R-1 creep vector and is prohibited; X-8) | no recomputation |
| DEP-9 | `VerifyDeployment` — failed verification is typed (`ClassSeamUnresponsive`) and event-recorded; never silently retried (PB-10) | typed failure |
| DEP-10 | `Rollback` — restores a prior certified packaged state; instance digest equals the target package digest | provenance-verified restore |
| DEP-11 | `Rollback` — never rewrites capability state: no lineage, progression, register or evidence record is modified, appended or recomputed (PB-6; M8-8); only platform-plane deployment history is touched | structural |
| DEP-12 | `Rollback` — audited deployment-class act; `DeploymentRecord.RestoredDigest` names the restored provenance | audited |
| DEP-13 | `Rollback` — rollback to a provenance-unverifiable prior state typed-refused (`ClassUnverifiable`); fail-closed | fail-closed |
| DEP-14 | `Restart` — OC-5 restart purity invariant: reads recorded outcomes only; `recordedOutcomeRef` mandatory; no re-execution closure exists because recomputation is unrepresentable in the signature (F10-R-9) | purity invariant |
| DEP-15 | `RestartReport` — generalises the demonstrated `cmd/restartcheck` posture; names the recorded-outcome basis | demonstrated posture |
| DEP-16 | `RestartReport` — `RecomputedOutcomes` and `StimulusInjected` are structurally always-false invariants; restart never becomes a stimulus source (imports nothing from the lifecycle estate; no admission path; RI-5 posture) | always-false invariants |

## 3. Configuration Linkage

`BindConfig` attaches an `AppliedConfig` (CFG-12/CFG-18) to an instance — S-class supply: configuration supplies operational parameters; the configuration plane is not governance state (PB-8).

## 4. Verification Evidence

`TestDeploymentChainWithRollbackAndRestartPurity` exercises the full chain (DEP-1..DEP-16; G-3 serving M8-1/M8-9; G-6 serving M8-7; DX-8 grounds; I-1 chain anchor):

1. Deploy under OP-DEPLOY (A-1); deployment record carries the SP-4 marker.
2. Deployment of a provenance-tampered artefact refused (DEP-2).
3. Read-only verification against live relative seam fixtures — both CF-E seams created and responsive (DEP-7..DEP-9 positive path).
4. Verification against absent seams → typed `ClassSeamUnresponsive` (DEP-9).
5. Rollback to a provenance-verified prior package; record names the restored digest (DEP-10..DEP-12).
6. Rollback to an unverifiable prior state typed-refused (DEP-13).
7. Restart with a recorded-outcome basis; report confirms `RecomputedOutcomes=false`, `StimulusInjected=false` and carries the SP-4 marker (DEP-14..DEP-16; OC-5).
8. Restart without a recorded-outcome basis refused (DEP-14).

## 5. Boundary Preservation

No certified-surface bypass exists (PB-5/X-9/OB-5); no deploy/restart recomputation path exists (X-8); no authority mutation path exists (PB-9/M8-11); single-node posture is structural, not conventional (SI-1/PB-7/DEP-1/DEP-5).
