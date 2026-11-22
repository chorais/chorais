# ECOS-F:3:1 — Register Audit Report (D-1)

**Work unit:** ECOS-F:3:1 — Register Audit & Derivation Baseline
**Commission:** ECOS-F:3:1, recorded verbatim at `ECOS-F-3-1-register-audit-derivation-baseline-commission.md`
**Authority basis:** ECOS-F:3 Charter (Register Completion & Knowledge Model Derivation); ECOS-F:3 Tranche Opening Determination (DECOR-ECOS.9)
**Date:** 2026-11-19

---

## 1. Purpose and Mandate

Establish the authoritative derivation baseline for the staged register surface **before any field-level derivation activity commences**: what remains, what is staged, what is complete, what is blocked, and the correct derivation order. This work unit performed **audit only** — no field-level derivation, no contract amendment, no implementation (OBS envelope exception not exercised: no envelope amendment was required).

## 2. Method

Read-only audit of the lattice repository (`/Users/calum.shaw-mackay/dev/lattice`):

1. Full read of `contracts/register.yaml` (revision 1) and all 7 family files.
2. Corroboration against generated artefacts (`docs/contracts/generated/crosswalk.md`, `manifest.md`) and the generated contract surface (`internal/contract/gen`, `tests/fixtures/generated`).
3. Read-only verification battery (§5).
4. Cross-check for IC-2/IC-3 observation surfaces (CC-4 / C-R7 / OC-5) — none surfaced beyond discipline labels.

## 3. Headline Findings

**F-1.** The register contains **43 classes** across **7 family files** (F-A 8, F-B 7, F-C 9, F-D 6, F-E 3, F-F 7, FABRIC 3): **1 field-level implemented** (FA-ASSERTION, generation active) and **42 class-level staged** carrying **CCR-STAGE-1..42** in exact 1:1 correspondence, corroborated by the generated crosswalk.

**F-2.** Every staged class is classified with a recorded rationale and source citation (D-2/D-4; YAML inventory):

| Readiness | Count |
|---|---|
| Ready For Derivation | 34 (S1–S32, S41, S42) |
| Requires Clarification | 7 (S33–S39, family F-F) |
| Already Satisfied — no derivation owed | 1 (S40, FABRIC-FF-A) |
| Already Satisfied — implemented & derived | 1 (FA-ASSERTION) |
| Blocked / Superseded | 0 / 0 |

**F-3.** The F-F cohort (CCR-STAGE-33..39) is the only clarification band: its derivation sources cite architecture records (IA-07/IA-08/IA-09) rather than a named ratified responsibility table, which the register's mechanical-derivation rule D2-1 requires. Blocker and destination recorded (D-4 §3.2); no field model may be derived from architecture prose alone.

**F-4.** FABRIC-FF-A (CCR-STAGE-40) records `field_derivation: not-applicable` — a fabric-identity class with **no stored record class**. IC-1 discharge requires an explicit **no-derivation-owed determination** for this staging ref, never a silent lapse.

**F-5.** No blockers and no superseded entries exist anywhere in the register surface. The standing pauses (TA-01 D-7 exclusions) are implementation pauses and do not block model derivation.

**F-6.** Twelve evidence-cited dependencies were recorded across five categories (D-3), with no cycles; four critical-path classes and four high-risk areas identified (D-5).

**F-7.** An authoritative derivation order of eight cohorts was produced, collapsing into a proposed six-unit catalogue (D-6) — **recommendations only, non-authoritative**.

**F-8.** IC-1 is transformed from a broad inherited obligation into a measurable plan: 34 derivations + 7 clarifications→derivations + 1 explicit no-derivation determination = 42 of 42 staging refs dispositioned.

**F-9.** Four observations were recorded for routing, none decided at audit (D-2 YAML §observations): OBS-1 FA-ASSERTION residual CAND deferrals (outside IC-1); OBS-2 FF-/FABRIC prefix label collision (IC-2 input); OBS-3 determination-level pinning absent for whole-ADR sources (derivation-time record); OBS-4 IC-2/IC-3 review items not yet triggerable — no naming or C-R7/OC-5 alignment observations surfaced at audit.

## 4. Deliverables Index

| Deliverable | Artefact |
|---|---|
| D-1 Register Audit Report | This document |
| D-2 CCR-STAGE Inventory | `ECOS-F-3-1-ccr-stage-inventory.md` |
| D-3 Dependency Map | `ECOS-F-3-1-dependency-map.md` |
| D-4 Derivation Readiness Assessment | `ECOS-F-3-1-derivation-readiness-assessment.md` |
| D-5 Derivation Sequencing Report | `ECOS-F-3-1-derivation-sequencing-report.md` |
| D-6 Proposed Work Unit Catalogue | `ECOS-F-3-1-proposed-work-unit-catalogue.md` |
| D-7 Baseline Results Artefacts | `results/ECOS-F-3-1-register-inventory.yaml`, `results/ECOS-F-3-1-verification.yaml`, `results/ECOS-F-3-1-audit-manifest.yaml` |
| D-8 Execution Record | `ECOS-F-3-1-execution-record.md` (accounts ECOS-F:3:1-AC1..AC30) |

## 5. Verification Evidence

Executed 2026-11-19 against the lattice repository; audit modified no lattice file:

| Check | Command | Outcome |
|---|---|---|
| Regeneration gate | `go run ./cmd/registergen -verify` | **PASS (empty diff)** |
| Build | `go build ./...` | **PASS** |
| Vet | `go vet ./...` | **PASS** |
| Tests | `go test ./...` | **PASS** — all packages ok |

Machine record: `results/ECOS-F-3-1-verification.yaml`.

## 6. Completion Statement

Every staged register class possesses a recorded status, dependency position, readiness assessment, and derivation path. The register surface is completely known; no staged class exists without status; the derivation critical path is explicit; IC-1 is now a measurable execution plan; future derivation work may proceed without further audit activity.

## 7. Boundaries Observed

No field-level derivations produced (AC22/AC23). No lattice file modified. No contract amendment (envelope exception not exercised). No successor activity commenced (AC29). All recommendations in D-5/D-6 are explicitly non-authoritative (AC25). ECOS-F:3:2 commissioning requires a separate authority act.
