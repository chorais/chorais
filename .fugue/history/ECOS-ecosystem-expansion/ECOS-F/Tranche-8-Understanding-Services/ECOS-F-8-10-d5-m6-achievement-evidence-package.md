# ECOS-F:8:10 — D-5 M-6 Achievement Evidence Package

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly
> (AUTHORITY-ECOS-F-8-10-COMMISSION-01 §5 D-5; UUC-4).
> Deliverable: **D-5 — M-6 Achievement Evidence Package** — the
> certification package demonstrating achievement of **M-6
> (Understanding Realised)** through accepted implementation evidence
> (commission §5 D-5). Date: 2026-11-27.
>
> **ASSEMBLY RECORD — ASSEMBLY ONLY.** This deliverable assembles,
> traces, cross-references and packages **accepted** evidence; it
> creates no new evidence, implements no capability, performs no
> Independent Validation, and modifies no doctrine, ADR, D-CON register
> or accepted determination (commission §2, §7). M-6 was determined
> **ACHIEVED** by the Programme Authority (AUTHORITY-ECOS-F-8-9-REVIEW-01
> AD-7); this package documents and traces that achievement for the
> certification estate — it certifies nothing itself. The register
> remains **Revision 14, additive in-14 only**. No CP-5.

---

## 1. Purpose

Commission §5 D-5 requires the certification package demonstrating
achievement of M-6 through accepted implementation evidence. M-6 was
achieved under ECOS-F:8:9 (Understanding Realisation Activity) and
accepted by the Authority under AUTHORITY-ECOS-F-8-9-REVIEW-01. This
package:

- records the accepted determination chain that carried the tranche
  from "Specified ≠ Realised" (:8:8) to **M-6 ACHIEVED** (:8:9);
- inventories and traces the accepted implementation evidence on which
  the M-6 achievement rests;
- demonstrates **M-6 achievement traceability is complete** (commission
  AC-8-10-4) — every element of the M-6 condition traces to accepted,
  reproducible evidence;
- addresses the portion of **UUC-4** (Certification Evidence Assembly,
  left OPEN by :8:9 review AD-9) that D-5 exists to discharge.

## 2. Sources consumed

All sources are accepted governing artefacts consumed by citation;
none is amended or reinterpreted.

| Source | Consumed for |
|---|---|
| `ECOS-F-8-9-d10-m6-achievement-submission.md` (:8:9 D-10) | The M-6 submission: tendered claim, evidence-estate map, baseline overturn, SC-1..SC-5, milestone evidence pointers |
| `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` | RF-10 (M-6 submission accepted); AD-1 (submission accepted); AD-6 (Specified + Realised); **AD-7 (M-6 ACHIEVED)**; **AD-9 (UUC-4 remains OPEN — this work addresses it)**; AD-10 (validation bar not yet discharged); RF-2..RF-9 (per-surface acceptances); §5 closure-readiness assessment; SD-1/SD-2 |
| `ECOS-F-8-9-d9-realisation-validation-report.md` (:8:9 D-9) | Primary behavioural evidence: live demonstration transcript (ADMIT/INSPECT/RESOLVE/TRUST/REPLAY/USE/EVIDENCE), reproducibility (byte-identical evidence packages), fail-closed posture, test-suite and regeneration-gate results |
| `ECOS-F-8-9-execution-record.md` | Evidence verification method (40/40 package tests, build/vet clean, generation gate PASS, live demonstration); restriction conformance; AC-8-9-1..12 gate PASS 12/12 |
| `ECOS-F-8-9-cr9-delta-register.md` | ΔR-1..ΔR-9 realisation-grade delta classifications; register completeness statement |
| `ECOS-F-8-8-d2-capability-realisation-matrix.md` / `ECOS-F-8-8-d3-understanding-implementation-assessment.md` | The overturned "Specified ≠ Realised" baseline (verified absences and Q3 operations formerly NO) |
| `ECOS-F-8-5-d7-m6-10-evidence-model.md` / `ECOS-F-8-6-d7-b1-b5-evidence-model.md` | E-1..E-5 and EB-1..EB-8 evidence element definitions governing the M6-10 halves |
| `AUTHORITY-RC-8-6-1-DISPOSITION-01.md` | B-1..B-5 as the sole canonical boundary identifiers |

## 3. The accepted determination chain (Specified ≠ Realised → M-6 ACHIEVED)

| Step | Record | Effect |
|---|---|---|
| 1 | AUTHORITY-ECOS-F-8-8-REVIEW-01 AD-4 | Recorded the "Specified ≠ Realised" baseline: no Understanding capability existed in the certified estate (zero `ecos/understanding` occurrences; no artefact type; all :8:8 D-3 §6 Q3 operations NO) |
| 2 | ECOS-F:8:9 D-10 (M-6 Achievement Submission) | Tendered the claim: *the Understanding Artefact capability specified and accepted across ECOS-F:8:0–:8:7 exists as realised, behaviourally demonstrated capability in the certified estate* — a live artefact created, persisted, admitted, inspected, resolved, trust-consumed, replayed and consumed on 2026-11-27, with reproducible E-1..E-5 and EB-1..EB-8 evidence |
| 3 | :8:9 review RF-10 | **The Authority accepted the M-6 submission package**, finding the AD-4 condition addressed and the artefact capable of creation, persistence, admission, inspection, resolution, replay, trust-consumption and use within the certified estate |
| 4 | :8:9 review AD-6 | Understanding capability achieved **Specified + Realised** status |
| 5 | :8:9 review **AD-7** | **M-6 ACHIEVED** |
| 6 | :8:9 review **AD-9** | **UUC-4 (Certification Evidence Assembly) remains OPEN** — "evidence production has occurred, but the tranche certification package has not yet been assembled, reviewed and accepted." This work unit (ECOS-F:8:10) exists to address UUC-4; this D-5 discharges its M-6 component |
| 7 | :8:9 review AD-10 | ECOS-F:8:V-01 remains unavailable until certification assembly completes — the validation bar is partially satisfied but not discharged |

The claim this package documents is the **accepted** claim of step 3 —
it is not re-tendered, re-graded or extended here. Where this package
re-verifies repository truth (§5), it does so as assembly-stage
confirmation of accepted evidence, not as new evidence production.

## 4. Accepted implementation evidence inventory and M-6 traceability

### 4.1 Evidence inventory

| Evidence artefact | Grade | Acceptance | Repository anchor |
|---|---|---|---|
| Live eight-stage demonstration transcript (ADMIT → INSPECT → RESOLVE → TRUST → REPLAY → USE → EVIDENCE) | Behavioural demonstration, executed live 2026-11-27, twice, byte-consistent | RF-10, RF-8, AD-1 | `cmd/understanding/main.go`; :8:9 D-9 §2 |
| Package test suite — 40/40 PASS | Executable regression evidence | RF-9, AD-1 | `internal/understanding/understanding_test.go` |
| Full estate suite — 26 packages ok; `internal/query` environmental (pre-existing, PostgreSQL-dependent, ECOS-F:2:3 AC29; cache-skew honest note per :8:9 D-9 §4) | Repository truth | RF-9 | Recorded :8:9 D-9 §4; re-verified posture §5 |
| Regeneration gate — `REGENERATION GATE: PASS (empty diff)` | Repository truth | RF-9 | `cmd/registergen -verify` |
| 13-item reproducible evidence package (`evidence-package.yaml`: E-1..E-5 + EB-1..EB-8), byte-identical across runs | Behavioural evidence corpus | RF-8, AD-3 | `internal/understanding/evidence.go`; `main.go -evidence-out` |
| CR-9 delta register ΔR-1..ΔR-9 (register additive in-14 only; no fail-closed weakening) | Conformance evidence | RF-1, AD-1 | `ECOS-F-8-9-cr9-delta-register.md` |
| Realisation deliverables D-1..D-8 (implementation, admission, provenance/trust, seam, replay, boundary, provider, evidence production) | Accepted realisation records | RF-1..RF-7 | Sibling files, this directory |
| F-7 fixed-root duplicate refusal (ET-1, fail-closed, persists nothing) | Live fail-closed witness | RF-5 posture | :8:9 D-9 §3.2; `admission.go`; INV-8-13 |

### 4.2 M-6 condition traceability (RF-10 capability set)

The Authority's acceptance (RF-10) fixes the M-6 condition as the
Understanding Artefact being capable of eight things within the
certified estate. Each is traced below.

| M-6 capability element | Accepted evidence | Repository anchor |
|---|---|---|
| **Creation** | D-9 §2 ADMIT: candidate `ecos/understanding/ecos-demonstration@1.0.0` constructed with full PR-1..PR-6 carriage floor and nine R-2 replay pins; `TestAdmitRetrieveRoundTrip` | `artefact.go` L102–134; `main.go` L80–96 |
| **Persistence** | D-9 §2 ADMIT/INSPECT: persist through the certified pipeline (Construct → Ingest → Validate → Arbitrate → Coerce, consumed unchanged); retrieve returns carried digest `e38956dac9b81ce1…` | `artefact.go` L141–153; `TestRetrieveAbsentIsET2` |
| **Admission** | D-9 §2 ADMIT: V-1..V-9 traversed on the canonical pipeline stages; F-1..F-12 typed negatives; live F-7 refusal (D-9 §3.2); `TestAdmitHappyPathRealisesV1toV9` | `admission.go` L48–98; D-2 §2/§4 |
| **Inspection** | D-9 §2 INSPECT: retrieval through the certified persistence path; carried canonical production digest observed on the live record `01ARZ3NDEKTSV4RRFFQ69G5FA` | `main.go` L98–104 |
| **Resolution** | D-9 §2 RESOLVE: `ECOS-UNDERSTANDING` and `FA-ASSERTION` resolved to classes at **revision 14**, regime RG-1, exclusively through the Registry Seam; E-2 traces with `outcome_persisted: false` | `resolve.go` L45–84; `main.go` L106–114 |
| **Replay** | D-9 §2 REPLAY: RP-1..RP-6 executed over pinned inputs through P-1..P-4; **digest match = true**; verdicts never replayed (RP-6) | `replay.go` L83–182; E-1 |
| **Trust-consumption** | D-9 §2 TRUST: Layer-B use-time evaluation, `permitted=true`, verdict discarded post-use, `trust_state_across_run: zero` (E-3); typed refusals FF-10/FF-9 (E-4) | `trust.go` L56–110 |
| **Use** | D-9 §2 USE: boundary-preserved consumption — read-only input (IP-1), read-only provenance observation (IP-3), artefact unchanged, **authority conferred: zero** (B-2/B-3; EB-2/EB-3) | `boundary.go` L102–144 |

### 4.3 Baseline overturn traceability

Every verified absence recorded by :8:8 (the AD-4 condition) is now
realised and accepted, per :8:9 D-10 §3 and RF-2:

| :8:8 verified absence | Accepted realised state |
|---|---|
| `ecos/understanding` namespace absent (§4.1) | Fixed namespace; live artefact identity `ecos/understanding/ecos-demonstration@1.0.0` (`identity.go` L13–41) |
| UnderstandingArtefact type absent (§4.2) | Generated `gen.Understanding` (19 canonical fields) plus class lifecycle path; `internal/understanding/` 11 files + `cmd/understanding/main.go` (ΔR-9) |
| Understanding Event production absent (§4.3) | Deterministic `Producer` interface over pinned inputs; demonstration producer executes (`provider.go` L62–77) |
| Persistence absent (§4.4) | Live artefact persisted and retrieved through the certified pipeline |
| Replay absent (§4.5) | RP-1..RP-6 executed, P-1..P-4 complete, digest match (E-1) |
| Engram-side capability absent (§4.6) | B-1..B-5 boundary demonstrated at boundary grade — consumable, zero conferral, no governance effect; ADR-0125 never-member constraint untouched (EB-1..EB-8) |

All six :8:8 D-3 §6 Q3 operations formerly NO are now
**YES — demonstrated** and accepted (RF-10): create, persist, admit
(V-1..V-9 traversed; F-7 live refusal), inspect, replay (digest match;
ΔR-8/ΔR-5 carriage-shape item resolved by the realised
ReplayPins/CanonicalInputDigests carriage), consume (boundary-preserved;
zero authority flow).

## 5. Verification record

Assembly-stage read-only proofs executed in the implementation
repository (`lattice`) on **2026-11-27**:

| Check | Command | Result |
|---|---|---|
| Build | `go build ./...` | **CLEAN** |
| Vet (understanding package) | `go vet ./internal/understanding/...` | **CLEAN** |
| Package test suite | `go test ./internal/understanding/...` | **PASS** — `ok github.com/chorais/lattice/internal/understanding`; verbose run confirms **40 tests, 40 PASS, 0 FAIL** |
| Regeneration gate | `go run ./cmd/registergen -verify` | **`REGENERATION GATE: PASS (empty diff)`** — register stays Revision 14 |

Honest full-suite note: this work unit did not re-run the full clean-cache
suite. The suite result accepted at :8:9 (RF-9) stands as recorded —
`go test ./...` on a clean test cache reported 26 packages ok / 1
package FAIL: `internal/query` `TestQueryCorpusProviderConformance`,
failing with `no maintenance PostgreSQL server reachable` (its own
message cites ECOS-F:2:3 AC29). That failure is **environmental and
pre-existing**, untouched by ECOS-F:8:9, which shares no surface with
the Understanding realisation; the package was also observed passing on
cache-present and server-reachable runs during :8:9 (:8:9 D-9 §4). This
cache-skew note is reproduced honestly and the accepted RF-9 finding is
not upgraded by this package.

## 6. Conclusions against commission acceptance criteria

| Criterion | Disposition |
|---|---|
| **AC-8-10-3** (every M6-1..M6-10 claim supported by traceable evidence) | **Supported by this deliverable for the M-6 achievement layer** — §4.2 traces the complete RF-10 capability set; the full M6-1..M6-10 milestone grading is D-6's obligation and is not duplicated here |
| **AC-8-10-4** (M-6 achievement traceability is complete) | **MET** — §4.2/§4.3: every element of the accepted M-6 condition and every overturned baseline row traces to accepted evidence with repository anchors |
| **AC-8-10-8** (repository-truth references verified) | **MET** — §5 verification record, 2026-11-27 |
| **AC-8-10-9** (no implementation work performed) | **MET** — assembly only; no lattice file touched |
| **AC-8-10-10** (no doctrine changes performed) | **MET** — no ADR, D-CON, register or certification-doctrine change; register stays Revision 14 (regeneration gate PASS) |

UUC-4 status after this deliverable: the M-6 achievement evidence
component of UUC-4 is assembled. UUC-4 as a whole remains a matter for
the complete assembly (D-1..D-8) and the Authority's acceptance of the
certification package; nothing here closes it.

## 7. Non-claims

1. **This package certifies nothing.** M-6 was determined ACHIEVED by
   the Authority (AD-7); this package documents that determination and
   traces its evidence. Any further certification posture (including
   M6-10 finality and Understanding Capability Extension certification)
   remains reserved to the Authority and ECOS-F:8:V-01.
2. **No new evidence is created.** All evidence herein is the accepted
   :8:9 estate, consumed by citation. The §5 verification runs are
   read-only repository-truth confirmations, not new behavioural
   evidence.
3. **No validation is performed or claimed.** ECOS-F:8:V-01 remains
   unopened and unavailable until certification assembly is accepted
   (:8:9 AD-10; commission §9 opens no validation work package).
4. **No doctrine, register, architecture or determination is modified.**
   The register stays Revision 14, additive in-14; no CP-5; the thirteen
   standing pauses remain **UNLIFTED**.
5. **Demonstration grade is not certified grade.** The accepted
   behavioural evidence was produced at demonstration grade by :8:9;
   certified-grade re-realisation discipline (AP-6, :8:5 D-7 §4 item 1;
   :8:6 D-7 §5 item 1) remains discharged as recorded by the Authority,
   and nothing here upgrades any evidence's grade.

*End of D-5.*
