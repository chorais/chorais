# ECOS-F:11:4 — D-1: Verification Execution Plan

> Work unit: ECOS-F:11:4 — Repository Capability Verification, executed
> under **AUTHORITY-ECOS-F-11-4-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Verification-only. No implementation, specification, certification,
> validation or milestone-determination authority exercised (act §8).
> Environment: lattice commit `56e0536`, tree clean, Register
> Revision 14.

## 1. Mandate

Discharge VT-11-1..VT-11-12 and VO-11-1..VO-11-10 against the
realised F:11 repository-capability estate accepted at
AUTHORITY-ECOS-F-11-3-REVIEW-01 (AD-11-3-R8/R10), per the ratified
verification-obligations estate (ECOS-F-11-2-d5, AD-11-2-R6). Authority
is limited to verification (AD-11-4-2/AD-11-4-3). Implemented ≠
Validated remains binding: this work unit never converts Implemented
into Validated.

## 2. Execution Order

1. **Gate suite** (repository-truth precondition): `go build ./...`,
   `go vet ./...`, uncached `go test ./... -count=1`,
   `registergen -verify` (REGENERATION GATE), `behaviourgen -verify`
   (BEHAVIOURAL CORPUS GATE), `certify`. Repository truth first: no
   verification disposition is issued unless the gate suite passes on
   a clean tree.
2. **Golden evidence (EV-11-B)**: repository-layer test inventory and
   corpus execution across filesystem, sqlite and postgres.
3. **Dark evidence (EV-11-X)**: full dark-corpus execution; fail-closed
   outcome, ET typing and provider-uniformity checks.
4. **Integration evidence (EV-11-I)**: cross-provider estate
   equivalence; full-chain corpus scenarios; restart-chain discharge by
   recorded reference (AD-11-3-R1).
5. **Operational evidence (EV-11-O)**: gate lineage (REGENERATION,
   corpus, certification); non-assessment structural posture.
6. **Disposition**: VT/VO determinations at verification grade;
   findings recorded; readiness summary assembled.

## 3. Target-to-Evidence Mapping

| Target | Primary evidence source |
|---|---|
| VT-11-1 | `TestUpdateSupersessionChain`, corpus `rep-pos-update-*`, `rep-doc-asrt-rep-succ-*`; dark `rep-dark-update-*`, `rep-dark-lens-update` |
| VT-11-2 | `TestRetireTombstoneModel`, corpus `rep-pos-retire-*`, `rep-doc-asrt-rep-tomb-*`; dark `rep-dark-retire-*` |
| VT-11-3 | `TestGeneralEnumeration`, corpus `rep-pos-enumerate-*` |
| VT-11-4 | `TestPagination`, `TestPaginationScopeRefusals`, corpus `rep-pos-page-walk`; dark `rep-dark-page-*` |
| VT-11-5 | `TestRepositoryIndex`, corpus `rep-pos-index-consume`, `rep-dark-index-divergence` |
| VT-11-6 | `TestRegistryModeGates`, `TestNewRefusesInventedRegisterRevision`, corpus `rep-pos-registry-admit`; dark `rep-dark-registry-*`, `rep-doc-stale-revision` |
| VT-11-7 | `TestCrossProviderEstateEquivalence`; every corpus scenario × 3 providers |
| VT-11-8 | Structural inspection of `internal/repository` (operational-record emission surface); AUP-5/INV-11-10 posture |
| VT-11-9 | AUP-7 structural posture; restart-chain discharge record (D-5, AD-11-3-R1); `internal/restart` suite |
| VT-11-10 | AUP-3/AUP-6/CB-6 posture; dark corpus (no bypass/no governance-equivalent records) |
| VT-11-11 | Pre-existing certification-corpus re-execution (`certify`, `tests`, `internal/store/*`) |
| VT-11-12 | REGENERATION GATE; RM-12/RM-6 structural posture; `rep-dark-index-divergence` |

## 4. Restrictions Observed

No implementation change; no specification change; no amendment of
accepted review findings; no certification, validation or milestone
claim. Generated artefacts (`internal/contract/gen/*`,
`tests/fixtures/generated/*`) never hand-edited. Restart chain not
re-executed (no Store-semantics change since discharge — RC-11-1
re-trigger condition unmet); discharge evidence consumed by reference.
