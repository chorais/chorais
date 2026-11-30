# ECOS-F:10:3 — D-2 Packaging & Distribution Realisation (PS-5/PS-6)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-2
Executor: Fugue · Status: REALISED · Verified (build, vet, uncached tests, REGENERATION GATE PASS)

## 1. Scope

Realises the ratified Packaging & Distribution Specification (ECOS-F-10-2-d2) — surfaces PS-5 and PS-6, requirements PKG-1..PKG-10, RT-1..RT-9 (SP-3 Repository-Truth Posture, the normative response to F10-R-5 Packaging-Truth Divergence) and DST-1..DST-6 — in `lattice/internal/platform/package.go`. PS-5 and PS-6 are distinct failure domains: artefact construction and integrity-preserving transport never share a code path (D-2 §1).

## 2. Packaging Realisation Map (PS-5)

| Requirement | Realised by | Posture |
|---|---|---|
| PKG-1 | `canonicalInput`/`canonicalBytes`/`BuildPackage` — deterministic canonical bytes (contents, commit, gate result, diff status, revision, estate digests; volatile provenance excluded) + SHA-256 digest | determinism demonstrated, not asserted |
| PKG-2 | `GateRunner`/`ExecGateRunner` — REGENERATION GATE executed (`go run ./cmd/registergen -verify` in repo root); packaging generalises the demonstrated gate discipline | gate-based (DX-5) |
| PKG-3 | `BuildPackage` — gate failure produces **no artefact**, typed `ClassGateNonEmptyDiff`, with an event and an RT-9 machinery finding routed per OB-4 | fail-closed |
| PKG-4 | `BuildPackage` estate collection — all-or-nothing; any missing artefact (`ClassEstateArtefactMissing`) produces no artefact | complete |
| PKG-5 | `EstateProvenance` — per-estate namespace, pinned revision, artefact digest; all three estates mandatorily present | per-estate provenance |
| PKG-6 | `VerifyPackage`/`VerificationRecord` — A-7 read-only verification: RT-6 completeness then RT-7 divergence recomputation | read-only |
| PKG-7 | `PackageProvenance` — operational-plane record (PB-8, PB-11) | plane-bounded |
| PKG-8 | `Package` structurally excludes secret/credential material — contents are generated certified contract documents only | structural |
| PKG-9 | `Package` excludes identity/federation semantics — no field can carry them | structural |
| PKG-10 | `Package`/`DeploymentRecord` — single-node estate package (SI-1; PB-7) | single-node |

## 3. Repository-Truth Posture (SP-3 — RT-1..RT-9)

| Requirement | Realised by | Posture |
|---|---|---|
| RT-1 | `VerifyRepositoryTruth` — `git status --porcelain` must be empty; uncommitted state refuses to produce artefacts (`ClassRepositoryDirty`) | clean-state requirement |
| RT-2 | commit identity mandatorily recorded via `git rev-parse HEAD`; absent identity is `ClassCommitUnrecorded` | commit-state requirement |
| RT-3 | dirty tree / unrecorded commit → typed refusal, no artefact (PB-10) | fail-closed |
| RT-4 | `PackageProvenance.GatePassed`/`GateDiffStatus`/`RegisterRevision` — gate result, diff status and Register Revision identity mandatorily recorded; revision read read-only from certified `registryseam.RegisterRevision` (never modified — PB-12) | gate-based provenance |
| RT-5 | `BuildPackage` provenance — commit, artefact digest, build role, timestamp; volatile fields recorded but excluded from the canonical artefact | recorded, excluded |
| RT-6 | `PackageProvenance.complete` + `VerifyPackage` — provenance lacking gate result or Register Revision identity is unverifiable; completeness checked before divergence assessment (an incomplete record cannot even be assessed; fail-closed either way) | unverifiable posture |
| RT-7 | `VerifyPackage` recomputation mismatch → typed `ClassDigestMismatch` divergence failure; `BuildPackage` gate failure → typed divergence, never a warning, never auto-repair | typed divergence |
| RT-8 | fail-closed both directions: `Distribute` refuses divergent/unverifiable artefacts (build-side); `ReceiveDistribution` refuses unverified receipts (receipt-side) | both directions |
| RT-9 | `BuildPackage` gate failure appends a machinery finding (`machinery/build-package`, OB-4 routing); resolving divergence is an Authority-routed process matter, never an operator repair | Authority-routed |

## 4. Distribution Realisation Map (PS-6)

| Requirement | Realised by | Posture |
|---|---|---|
| DST-1 | `Distribute`/`ReceiveDistribution` — artefact moves unmodified; receipt never re-derives content | integrity-preserving |
| DST-2 | `DistributionRecord` — origin provenance, digest, target, role, time; SP-4 marker (OBS-1) | recorded |
| DST-3 | `ReceiveDistribution` — mandatory digest verification against the record and provenance verification against RT-4/RT-6; typed refusals (`ClassDigestMismatch`, `ClassUnverifiable`) | fail-closed |
| DST-4 | `DistributionRecord` — operational-plane record (PB-8, PB-11) | plane-bounded |
| DST-5 | structurally absent — distribution introduces no identity, discovery, trust-boundary, lineage or replay semantics between estates (F12-B territory excluded) | non-scope preserved |
| DST-6 | structurally absent — no capability or authority mutation (PB-9/M8-11) | zero grant |

## 5. Verification Evidence

- `TestPackagingDeterminism` — PKG-1/2, RT-5: two builds from two independent fixture repositories with identical truth produce byte-identical canonical bytes and digests while provenance timestamps differ. Fixture commits are date-pinned so the two repositories are genuinely identical truth (commit identity is part of the canonical basis).
- `TestPackagingMandatoryProvenance` — RT-4/RT-5, PKG-5: gate result, diff status, Register Revision 14, commit, digest, role, timestamp; three estates with per-estate digests and pinned revisions.
- `TestPackagingRefusals` — RT-3, PKG-3, RT-6, RT-7, RT-9, AUTH-1: gate failure → no artefact + one OB-4 finding; tampered digest → RT-7; incomplete provenance → RT-6 with `Verifiable=false`; unauthenticated build refused.
- `TestDistributionReceiptVerification` — DST-1/2/3, RT-8, RT-6, OBS-1: content unchanged in transit; tampered receipt refused; unverifiable artefact refused at distribution (RT-8 build-side).
- All pass under uncached `go test ./...`; REGENERATION GATE PASS.

## 6. Boundary Preservation

Platform packaging consumes the validated capability estate (generated certified contract documents) read-only and never redefines it (PB-5/PB-1; F10-R-1). No governance-equivalent record is produced (PB-8/PB-11); no authority mutation path exists (PB-9/M8-11); Register Revision is never modified (PB-12); single-node posture preserved (SI-1).
