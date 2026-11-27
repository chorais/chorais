# ECOS-F:8:10 D-8 — Certification Assembly Report

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly
> (AUTHORITY-ECOS-F-8-10-COMMISSION-01 §5 D-8). Date: 2026-11-27.
> Status: **ASSEMBLED — complete Understanding Capability Extension
> certification estate; tranche certification-ready.**
>
> **ASSEMBLY REPORT** — this deliverable consumes and packages ACCEPTED
> evidence only (commission §7). It creates no new evidence, performs no
> implementation, amends no doctrine, no ADR, no D-CON register and no
> accepted determination, performs no Independent Validation, and lifts
> no standing pause. Final certification remains the Authority's act;
> ECOS-F:8:V-01 remains the validating activity.

---

## 1. Purpose

Commission §5 D-8 requires a comprehensive assembly report containing:
an evidence inventory, a milestone inventory, certification
conclusions, validation recommendations, unresolved observations and a
successor-direction recommendation. This report consolidates the seven
companion deliverables (D-1..D-7) into the single reviewable record
satisfying **AC-8-10-12** and demonstrating that the Understanding
Capability Extension certification package exists as a complete,
validation-ready estate (addressing **UUC-4**, the sole obligation
left open by AUTHORITY-ECOS-F-8-9-REVIEW-01 AD-9).

## 2. Sources consumed

| Source | Consumed content | Locator |
|---|---|---|
| **Commission act** | D-1..D-8 definitions; AC-8-10-1..12; §7 restrictions; §8 SC-1..SC-5 | `ECOS-F-8-10-commission-authority-act.md` |
| **Companion deliverables (this work unit)** | Traceability matrix (D-1), CP-4 extension review (D-2), replay package (D-3), boundary package (D-4), M-6 achievement package (D-5), readiness assessment (D-6), validation package (D-7) | `ECOS-F-8-10-d1..d7-*.md`, this directory |
| **Accepted evidence corpus** | E-1..E-5 (replay half) + EB-1..EB-8 (boundary half); realised builders `internal/understanding/evidence.go`; CLI `cmd/understanding` (`-evidence-out`) | `ECOS-F-8-9-d8-evidence-production-package.md`; lattice |
| **M-6 acceptance** | RF-10 eight-capability acceptance; AD-7 M-6 ACHIEVED; AD-9 UUC-4 OPEN | `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` |
| **Certification floor** | CP4-C1..CP4-C8 governing; AD-10 extension model (no new family; no CP-5) | :8:0 artefact-approval determination; `ECOS-F-8-10-d2-cp4-extension-review.md` |
| **Canonical boundary identifiers** | B-1..B-5 canonical; DP-6-5 rows as source mappings | `AUTHORITY-RC-8-6-1-DISPOSITION-01.md` (AD-RC-1..AD-RC-6) |
| **Register baseline** | Revision 14; `registryseam.RegisterRevision`; regeneration gate PASS | lattice `internal/registryseam/seam.go`; `cmd/registergen` |

## 3. Evidence inventory

The assembled corpus is **13 items by design**: 5 replay-half + 8
boundary-half. Every item is produced by executable behaviour from a
live demonstration run — nothing is hand-authored (:8:9 D-8 §7 REAL-2)
— and the complete corpus regenerates **byte-identically** across runs
(verified 2026-11-27, two runs, `diff` empty; SHA-256 of both outputs
`c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26`,
matching the SHA-256 recorded at :8:9 acceptance).

### 3.1 Replay half — E-1..E-5 (assembled in D-3)

| ID | Witnessed element | Canonical consumption chain |
|---|---|---|
| **E-1** | Deterministic replay — re-execution with pinned inputs producing a byte-identical artefact; digest match `true` (INV-8-22; M6-2/M6-10 continuity) | DP-5-5-a → :8:5 D-7 → `ReplayEvidenceE1` (`evidence.go` L56–73) |
| **E-2** | Resolution-bearing trace corpus — RG-1 at pinned Revision 14 through the Registry Seam; nothing persisted (INV-8-20; M6-7 continuity) | DP-5-5-b → :8:5 D-7 → `ResolutionEvidenceE2` (`evidence.go` L79–113) |
| **E-3** | Trust-at-replay-use-point — evaluation at the replay-time use point, verdict discarded, zero trust state across the run; verdicts never replayed (INV-8-25..8-27; M6-8 continuity) | DP-5-5-c → :8:5 D-7 → `TrustEvidenceE3` (`evidence.go` L120–139) |
| **E-4** | Failure-path evidence — exactly five typed fail-closed paths: FM-1, FF-4, FF-10, FF-9, FM-2; each `fail_closed: true`, nothing persisted (INV-8-23) | DP-5-5-d → :8:5 D-7 → `FailureEvidenceE4` (`evidence.go` L145–173) |
| **E-5** | Provider independence — identical replay digests across provider persistence rides (INV-8-24; M6-9 continuity) | DP-5-5-e → :8:5 D-7 → `ProviderEvidenceE5` (`evidence.go` L179–202) |

### 3.2 Boundary half — EB-1..EB-8 (assembled in D-4)

| ID | Witnessed element | Canonical B-claim served |
|---|---|---|
| **EB-1** | Construction separation — no Engram fields/lifecycle machinery; hand-off is a consumption event, not a lifecycle transition | **B-1** |
| **EB-2** | No governance effect — no crossing satisfies, replaces or alters a governance decision | **B-3** |
| **EB-3** | Consumable-without-conferral — designation, resolution and favourable provenance confer nothing (designation ≠ grant) | **B-2** |
| **EB-4** | Replay/boundary separation — replay produces no governance effect and never converts a replayed artefact into an Engram | **B-3** (replay row) |
| **EB-5** | Typed-reference linkage — typed L2 only; no persisted locator, no cached resolution; seam resolution at Revision 14 | **B-4** |
| **EB-6** | Trust boundary integrity — zero propagation, zero storage, evaluation-only-at-use, Layer-A absence | Trust posture underpinning **B-2/B-3** |
| **EB-7** | Provenance boundary integrity — read-only, extend-only carriage; FF-9 fail-closed; chains untouched by crossings | Provenance posture underpinning **B-2** |
| **EB-8** | Ambiguity routing — boundary ambiguity routes under D-CON-1 CR-3; escalations execute nothing; fail-closed held | **B-5** |

Per AUTHORITY-RC-8-6-1-DISPOSITION-01 (AD-RC-1..AD-RC-4), B-1..B-5 are
the sole canonical boundary-claim identifiers; the DP-6-5 boundary rows
are recorded as source mappings into that canonical model — including
the EB-6/EB-7 trust/provenance rows, which serve B-2/B-3 postures
rather than standing as separate B-claims. Full traceability (B-coverage,
coded IX→BV map, BV-5/BV-10/BV-11/BV-12 realisation surfaces,
IP-1..IP-6 InteractionGate map) is in D-4 §4–§6.

## 4. Milestone inventory (M6-1..M6-10)

Readiness grades per D-6 (G-1 accepted behavioural / G-2
accepted-preparatory / G-3 reserved); full detail in D-6 §4 and the
per-milestone trace tables of D-1.

| Milestone | Claim | Grade | Assembled evidence pointers |
|---|---|---|---|
| **M6-1** | Understanding Artefact class exists as executable capability | **G-1** | :8:1 D-1 (G-2 substrate); :8:9 D-1; 40/40 suite; D-9 transcript; D-1 §M6-1 |
| **M6-2** | Understanding production is deterministic | **G-1** | E-1; INV-8-21/8-22; D-9 §2 REPLAY; D-3 §3 |
| **M6-3** | No understanding path grants authority | **G-1** | EB-2/EB-3; INV-8-16; D-9 §2 USE (`authority conferred: zero`); D-4 §4 |
| **M6-4** | PR-1..PR-6 provenance + CR-5 monotonicity | **G-1** atop **G-2** (:8:4 carriage demonstration) | `provenance.go` carriage floor; append-only lineage tests; EB-7; D-1 §M6-4 |
| **M6-5** | Mapped admission surface + CR-9 deltas | **G-1** atop **G-2** (:8:3 integration + Δ1..Δ8) | V-1..V-9 traversed; F-1..F-12 negatives; CR-9 ΔR-1..ΔR-9; regen gate PASS |
| **M6-6** | Discovery candidate sets only; ADR-0156 prohibitions | **G-1** atop **G-2** (:8:2 consumption demonstration) | INV-8-19; F-4 refusal demonstrated; D-1 §M6-6 |
| **M6-7** | Resolution exclusively through the Registry Seam | **G-1** atop **G-2** (:8:7 integration) | RG-1 at Revision 14; E-2; FF-4-only posture; FF-3 structurally unreachable |
| **M6-8** | Trust Layer-B only: evaluated at use, never cached, never propagated | **G-1** atop **G-2** (:8:7) | E-3 (`zero_trust_state: true`); FF-10 typed refusal (E-4); EB-6; INV-8-26..8-29 |
| **M6-9** | Provider equivalence preserved | **G-1** atop **G-2** (:8:5/:8:8) | E-5 (identical digests across provider rides); INV-8-24; F9-FC6 disposed |
| **M6-10** | Deterministic Replay + Engram Boundaries demonstrated **and certified** | **G-1 for demonstration; G-3 for certification** (reserved — see D-6 §4.1) | Replay half E-1..E-5; boundary half EB-1..EB-8; both accepted (:8:9 RF-5/RF-6/RF-8); final certification expressly reserved (:8:5 RF-7; :8:6 AD-9; :8:9 AD-10) |

## 5. Certification conclusions

1. **The certification estate is complete at assembly grade.** Every
   M6-1..M6-10 claim is supported by traceable, accepted evidence:
   specification → implementation → evidence → test → repository
   reference (D-1, AC-8-10-3/AC-8-10-4).
2. **The corpus is closed and reproducible.** E-1..E-5 + EB-1..EB-8
   (13/13) are assembled (AC-8-10-1, AC-8-10-2), produced by
   executable behaviour, and byte-identical across regeneration runs
   (§3; AC-8-10-8).
3. **The extension extends CP-4 without creating a certification
   family.** No CP-5 exists (accepted determination, preserved verbatim
   through :8:0 AD-10 → :8:6 D-8 → :8:8 → this assembly); CP4-C1..C8
   remain the governing floor and the extension's floor contacts are
   documented posture-by-posture (D-2; AC-8-10-5).
4. **M-6 achievement is packaged.** The accepted determination chain
   (:8:8 AD-4 → :8:9 D-10 → RF-10 → AD-7) is assembled with full
   eight-capability traceability (D-5; AC-8-10-4).
5. **No certification gap remains unidentified** (AC-8-10-6): the one
   explicitly reserved item — final certification of M6-10 — is
   reserved by accepted authority records (G-3), not an assembly gap;
   carried observations are disclosed in §7.
6. **Repository truth is verified.** Build/vet clean; `go test
   ./internal/understanding/...` 40/40 PASS; `go run ./cmd/registergen
   -verify` → REGENERATION GATE: PASS (empty diff); register stays
   **Revision 14** (all verified 2026-11-27).
7. **The Understanding Capability Extension certification package
   exists as a complete reviewable artefact** (AC-8-10-12): D-1..D-8 +
   this report, all in the tranche directory.

## 6. Validation recommendations

1. **ECOS-F:8:V-01 is now preparable from the assembled estate** —
   D-7 provides the validation scope, evidence references,
   traceability inventory, review targets, validation constraints and
   validator command table, such that validators can execute without
   further assembly activity (AC-8-10-11).
2. **Recommended validator review targets** (consumed verbatim from
   the :8:9 execution record §6 non-blocking observations, plus the
   carried CR-9 observation):
   - "Revision-14 conformance at resolution is structural (seam
     construction pinning, seam.go L190–193) rather than asserted per
     call; recorded in D-4 §4."
   - "Replay P-1 floor check reuses the observability-floor check
     (PR-1/PR-3/PR-6); the full admission floor is enforced at
     admission, and the R-2 pinned-input checks cover the
     replay-required input set; recorded in D-5 §4."
   - "Replay re-resolution occurs when a resolver is supplied; callers
     exercising resolution-bearing replay must supply it (fail-closed
     holds when they do); recorded in D-5 §4."
   - "A lawful FF-10 trust refusal at the replay use point classifies
     as FM-4 (lifecycle did not complete) — a defensible interpretive
     mapping consistent with :8:5 D-6; flagged for :8:V-01
     confirmation."
   - ΔR-8 fixture-count observation (see §7.1) as a standing
     verification item.
3. **Recommended validation constraints** (full list in D-7 §6):
   validation is independent review of the assembled estate; it
   creates no evidence, lifts no pause, certifies no milestone by
   itself, and consumes B-1..B-5 as canonical identifiers.
4. **Recommended sequencing**: Authority review of this assembly
   submission → consideration of AUTHORITY-ECOS-F-8-V-01 commissioning
   → validation → certification/closure activity. No successor work
   package is opened by this report.

## 7. Unresolved observations

| # | Observation | Status |
|---|---|---|
| 7.1 | **ΔR-8 fixture-count discrepancy** — the :8:9 commission brief and :8:9 D-1 §3 described 12 generated validator fixtures; direct enumeration verified 13 (recorded as governing, CR-9 ΔR-8). Not about the evidence corpus (13 items by design: 5 + 8). | Carried; disposition remains with the Authority |
| 7.2 | **Four :8:9 execution observations** (Revision-14 structural conformance; partial P-1 floor reuse; caller-supplied replay resolver; FF-10→FM-4 classification) | Non-blocking; reproduced as validator review targets (§6.2) |
| 7.3 | **M6-10 final certification** — demonstration complete (G-1, both halves); certification component expressly reserved (G-3) to the Authority's certification act and the validation stage | Reserved by accepted record, not a gap |
| 7.4 | **UUC-4** — the sole obligation left open by AUTHORITY-ECOS-F-8-9-REVIEW-01 AD-9 | **Addressed by this work unit** (assembly complete); its formal closure is the Authority's acceptance act |
| 7.5 | Full-suite clean-cache PostgreSQL-dependent failure (`internal/query`, ECOS-F:2:3 AC29) | Environmental and pre-existing; recorded honestly wherever full-suite results are cited |

No new CR-3 concern is raised by this assembly.

## 8. Success-direction recommendation

Per commission §9: successful completion of this work unit permits
Authority consideration of **ECOS-F:8:V-01 Independent Validation**
against CP4-C1..CP4-C8, M6-1..M6-10 and the assembled Understanding
Capability Extension certification package (D-7 is the prepared
validation estate). The recommendation of this report is that the
tranche is **certification-ready** and that :8:V-01 commissioning is
the next eligible Authority action. No validation work package is
opened by this report; no closure review is opened; the thirteen
standing pauses remain **UNLIFTED**.

## 9. Non-claims

- **No certification is claimed.** Final certification of M6-1..M6-10
  and of the Understanding Capability Extension is the Authority's
  disposition; this report is a submission only.
- **No Independent Validation was performed.** :8:V-01 remains the
  validating activity; D-7 prepares, but does not execute, it.
- **No new evidence was created and no implementation was
  performed.** Regenerated TEMP outputs are verification artefacts;
  no lattice file was modified (AC-8-10-9, AC-8-10-10).
- **No doctrine was amended.** The settled corpus, the ADRs, D-CON and
  all accepted determinations were consumed verbatim; the register
  revision is unchanged at **Revision 14**; **no CP-5** exists; the
  thirteen standing pauses remain UNLIFTED.

*End of D-8.*
