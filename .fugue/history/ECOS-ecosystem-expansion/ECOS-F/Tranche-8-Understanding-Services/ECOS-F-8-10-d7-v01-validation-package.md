# ECOS-F:8:10 — D-7 ECOS-F:8:V-01 Validation Package

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly
> (AUTHORITY-ECOS-F-8-10-COMMISSION-01 §5 D-7; UUC-4).
> Deliverable: **D-7 — ECOS-F:8:V-01 Validation Package** — the complete
> validation estate for **ECOS-F:8:V-01 Independent Validation**:
> validation scope, evidence references, traceability inventory, review
> targets and validation constraints (commission §5 D-7).
> Date: 2026-11-27.
>
> **ASSEMBLY RECORD — VALIDATION IS NOT PERFORMED HERE.** This
> deliverable prepares the validation estate so that validators can
> execute ECOS-F:8:V-01 **without further assembly activity**
> (commission SC-5, AC-8-10-11). It performs no validation itself,
> creates no new evidence, implements no capability, and modifies no
> doctrine, ADR, D-CON register or accepted determination (commission
> §2, §7). :8:V-01 is not commissioned, opened or scheduled by this
> deliverable (commission §9: "No validation work package is opened by
> this commission"). Register remains **Revision 14, additive in-14
> only**. No CP-5. The thirteen standing pauses remain **UNLIFTED**.

---

## 1. Purpose

Commission §5 D-7 requires the complete validation estate for
ECOS-F:8:V-01. This deliverable fixes, in one reviewable artefact:

- the **validation scope** :8:V-01 is to validate (§3);
- the complete **evidence references** validators will consume (§4);
- the **traceability inventory** linking specifications,
  implementations, evidence, milestones and the certification floor
  (§5);
- the explicit **validator review targets**, including the four
  non-blocking :8:9 execution observations and the fixture-count
  observation (§6);
- the **validation constraints** within which :8:V-01 must operate
  (§7);
- ready-to-execute **validator verification aids** (§8).

Nothing in this package performs, previews or pre-judges any validation
outcome.

## 2. Sources consumed

| Source | Consumed for |
|---|---|
| `ECOS-F-8-10-commission-authority-act.md` | D-7 definition (§5); AC-8-10-7/11/12; §9 successor direction (no validation work package opened) |
| `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` | AD-10 (:8:V-01 unavailable until certification assembly completes); SD-1/SD-2/SD-3 (successor sequence; SD-2 consumption set); §5 closure-readiness assessment |
| `ECOS-F-8-9-execution-record.md` §6 | The four non-blocking execution observations, reproduced verbatim at §6.1 |
| `ECOS-F-8-9-cr9-delta-register.md` | ΔR-8 fixture-count observation (13 not 12), reproduced at §6.2; ΔR-1..ΔR-9 classifications for the traceability inventory |
| `ECOS-F-8-8-d5-validation-readiness-review.md` | What :8:V-01 is per the record: "Independent validation of the tranche claims and certification package, per the ECOS-F:7 precedent"; the :7 precedent validates claims about **capability**, not merely documents; "`:8:8` assembles, `:8:V-01` validates" (:8:1 D-7 §4) |
| `ECOS-F-8-9-d9-realisation-validation-report.md` | Live demonstration transcript, reproducibility record, test/gate results — the behavioural evidence validators will re-execute |
| `ECOS-F-8-9-d10-m6-achievement-submission.md` | M-6 submission and milestone evidence pointers |
| `ECOS-F-8-1-d7-certification-mapping-matrix.md` | M6-1..M6-10 definitions; CP4-C1..CP4-C8 floor contact points |
| `ECOS-F-8-5-d7-m6-10-evidence-model.md` / `ECOS-F-8-6-d7-b1-b5-evidence-model.md` | E-1..E-5 and EB-1..EB-8 element definitions (the corpora validators must re-verify) |
| `AUTHORITY-ECOS-F-8-5-REVIEW-01.md` / `AUTHORITY-ECOS-F-8-6-REVIEW-01.md` | RF-7 and AD-9: M6-10 final certification reserved — a validation constraint (§7) |
| `AUTHORITY-RC-8-6-1-DISPOSITION-01.md` | B-1..B-5 as the canonical boundary identifiers validators must audit against |
| `ECOS-F-8-10-d5-m6-achievement-evidence-package.md` / `ECOS-F-8-10-d6-certification-readiness-assessment.md` | Assembled M-6 achievement package and honest milestone readiness grading |

## 3. Validation scope

ECOS-F:8:V-01 is Independent Validation of the tranche claims and
certification package, per the ECOS-F:7 precedent. The claims to be
validated, fixed by the assembled estate, are:

| Claim surface | Content | Governing definition |
|---|---|---|
| **M-6 (Understanding Realised)** | The Understanding Artefact is capable of creation, persistence, admission, inspection, resolution, replay, trust-consumption and use within the certified estate | :8:9 review RF-10/AD-7; D-5 (this commission) |
| **M6-1..M6-10 milestone estate** | Each milestone claim at its honestly graded posture: M6-1..M6-9 on accepted behavioural evidence atop accepted-preparatory substrates; M6-10 demonstrated (both halves) with final certification reserved | :8:1 D-7 §1; D-6 (this commission) |
| **Understanding Capability Extension** | The extension comprises the class-realisation, admission-integration, provenance-carriage, discovery+resolution-consumption and replay+boundary claim groups, extending CP-4 without a new certification family and without CP-5 | :8:1 D-7 §3; D-2 (this commission) |
| **CP4-C1..CP4-C8 floor** | The certification floor remains undisturbed beneath the extension; contact points re-demonstrated | :8:1 D-7 §2; :8:9 review §2 |
| **E-1..E-5 replay corpus** | All five replay-half elements witnessed by reproducible behaviour | :8:5 D-7 §3 (DP-5-5-a..e) |
| **EB-1..EB-8 boundary corpus** | All eight Engram-half elements witnessed by reproducible behaviour, on canonical B-1..B-5 labels | :8:6 D-7 §4; AUTHORITY-RC-8-6-1-DISPOSITION-01 |
| **Repository truth** | The realised estate builds, vets, tests and regenerates clean at Revision 14 | :8:9 review RF-9; §8 of this package |

Out of scope for :8:V-01: certification conferral (Authority act),
tranche closure, pause lifting, doctrine amendment, and any capability
outside the accepted :8:9 delta set (ΔR-1..ΔR-9).

## 4. Evidence references

The complete evidence estate validators consume. All files are in this
directory unless noted; repository paths are in the `lattice`
implementation repository (read-only for validators).

### 4.1 Accepted evidence corpora

| Reference | Element | Validator re-verification surface |
|---|---|---|
| **E-1** | Deterministic replay demonstration — byte-identical artefact re-execution over pinned inputs, canonical-digest comparison (`e38956dac9b81ce1…` full digest identical carried vs recomputed) | `go run ./cmd/understanding -evidence-out <dir>`; `replay.go` L83–182; INV-8-22 |
| **E-2** | Resolution-bearing trace corpus — references resolved at pinned revision 14 via the Registry Seam, `outcome_persisted: false` | Evidence package `resolution_traces`; `resolve.go` L45–84; INV-8-20 |
| **E-3** | Trust-at-replay-use-point corpus — evaluation at replay use point, verdicts discarded, `trust_state_across_run: zero`, `verdicts_replayed: false` | Evidence package; `trust.go` L56–110; INV-8-25/8-26/8-27 |
| **E-4** | Failure-path evidence — five typed fail-closed paths (FM-1, FF-4, FF-10, FF-9, FM-2), each `fail_closed: true`, `nothing_persisted: true`, `condition_not_record: true` | Evidence package; `TestReplay*` suite; D-6 §3 (:8:5) |
| **E-5** | Provider-independence evidence — identical digests across provider rides (`filesystem-ride` = `replay-ride`) | Evidence package; `provider.go`; INV-8-24 |
| **EB-1** | Construction separation — no Engram fields/machinery on the record; hand-off is a consumption event, not a lifecycle transition | Evidence package; `boundary.go` L10–195; INV-8-15/8-17 |
| **EB-2** | No governance effect — no field, output or method has governance effect (M6-3) | Evidence package; INV-8-16 |
| **EB-3** | Consumable-without-conferral — zero authority flow; designation ≠ grant | USE stage; `main.go` L136–146 |
| **EB-4** | Replay/boundary separation — replay never converts an artefact into an Engram (shared seam INV-8-25, boundary side) | Evidence package; :8:5 D-7 §6 |
| **EB-5** | Typed-reference linkage — typed L2 linkage only; no persisted discovery expression (INV-8-19), no locator/cached resolution (INV-8-20); resolution at use through the seam at Revision 14 | Evidence package; `seam.go` L54–57, L190–193 |
| **EB-6** | Trust boundary integrity — zero propagation (INV-8-28), zero storage (INV-8-26), evaluation-only-at-use (INV-8-27), Layer-A absence (INV-8-29) | Evidence package; `trust.go` |
| **EB-7** | Provenance boundary integrity — read-only, extend-only across boundaries; FF-9 fail-closed on unanswerable elements | Evidence package; `provenance.go` L22–100, L140–161 |
| **EB-8** | Ambiguity routing — boundary ambiguity routes to Authority review under D-CON-1 CR-3 (B-5), never resolved locally | Evidence package; `boundary.go` Escalate; `TestBoundaryEscalationRouting` |

The 13-item corpus (E-1..E-5 + EB-1..EB-8) is emitted deterministically
by `go run ./cmd/understanding -evidence-out <dir>` as
`evidence-package.yaml`; it was verified **byte-identical across two
runs** at :8:9 (D-9 §3.1).

### 4.2 Realisation and conformance records

| Reference | Content |
|---|---|
| :8:9 D-1..D-8 (`ECOS-F-8-9-d1..d8-*.md`) | Implementation, admission, provenance/trust, seam integration, replay, boundary, provider framework, evidence production realisation records — accepted RF-2..RF-7 |
| :8:9 D-9 (`ECOS-F-8-9-d9-realisation-validation-report.md`) | Live demonstration transcript (verbatim, §2); reproducibility and fail-closed posture (§3); test/gate results (§4); AC-8-9-1..12 dispositions (§5) |
| :8:9 D-10 (`ECOS-F-8-9-d10-m6-achievement-submission.md`) | M-6 submission: baseline overturn (§3), SC-1..SC-5 (§4), milestone pointers (§5) |
| CR-9 register (`ECOS-F-8-9-cr9-delta-register.md`) | ΔR-1..ΔR-9; completeness statement (§4): the delta set is exactly ΔR-1..ΔR-9; no stage extension; no fail-closed weakening |
| :8:9 execution record (`ECOS-F-8-9-execution-record.md`) | Verification method (§5); routed concerns and the four non-blocking observations (§6); restriction conformance (§7); AC gate 12/12 (§8) |
| This commission's D-1..D-6 | Certification traceability matrix; CP-4 extension review; replay certification package; boundary certification package; M-6 achievement evidence package; certification readiness assessment |

### 4.3 Governing law (consumed unchanged by validators)

Registry Architecture Revision 14; ADR-0151..ADR-0159; D-CON-1/2/3;
certification floor CP4-C1..CP4-C8; specification estate SP-1..SP-7,
V-1..V-9, PR-1..PR-6, CS-1..CS-10, RP-1..RP-6, FM-1..FM-5, B-1..B-5,
IP-1..IP-6, IX-1..IX-8, BV-1..BV-12, INV-8-1..INV-8-29; accepted
determination posture **No CP-5**; AUTHORITY-RC-8-6-1-DISPOSITION-01
(canonical B-labels).

## 5. Traceability inventory

Validators audit the following chains. Each row is complete end-to-end:
no milestone claim lacks an implementation, evidence and test anchor.

| Chain | Specification | Implementation | Evidence | Tests |
|---|---|---|---|---|
| M6-1 class realisation | :8:1 D-1; INV-8-15/8-17 | `identity.go`, `artefact.go`, `internal/contract/gen` (`gen.Understanding`) | D-9 §2 ADMIT/INSPECT; D-5 §4.3 | `TestAdmitRetrieveRoundTrip`, `TestRetrieveAbsentIsET2` |
| M6-2 deterministic production | :8:2 D-2 §R-C5; INV-8-21/8-22 | `replay.go`, `provider.go` | E-1; D-9 §3.1 byte-identity | `TestReplayDigestMatch` family |
| M6-3 zero authority | :8:6 DP-6-1..2; INV-8-16 | `boundary.go` | EB-2, EB-3; D-9 §2 USE | boundary gate tests |
| M6-4 provenance + monotonicity | :8:4 D-1/D-2; INV-8-7/8-9 | `provenance.go` | EB-7; carriage floor live | `TestAppendOnlyLineageExtendsNeverRewrites` |
| M6-5 admission surface + CR-9 | :8:3 D-1..D-4; INV-8-11..8-14 | `admission.go`; CR-9 ΔR-1..ΔR-9 | D-9 §2 ADMIT; regeneration gate | `TestAdmitHappyPathRealisesV1toV9`, F-1..F-12 negatives |
| M6-6 discovery prohibitions | :8:2 D-2/D-4; INV-8-19 | `admission.go` L129–135, `resolve.go` L67–70 | F-4 refusal live | `TestAdmitF4DiscoveryExpressionReference` |
| M6-7 seam-exclusive resolution | :8:7 D-1/D-2; INV-8-20 | `resolve.go`; `internal/registryseam` | E-2 | `TestResolveClassDesignationsThroughSeam`, `TestResolveReferenceTypedAndRefusesProhibitedForms` |
| M6-8 Layer-B trust only | :8:7 D-2/D-3; INV-8-26..8-29 | `trust.go` | E-3, E-4 (FF-10), EB-6 | `TestTrustEvaluateAtUsePermits`, `TestTrustMissingInputRefuses`, `TestTrustDenialConditionRefuses` |
| M6-9 provider equivalence | :8:5 D-3; INV-8-24 | `provider.go` | E-5 | `TestProviderRegistryRegisterLookupDuplicate` |
| M6-10 replay half | :8:5 D-1..D-7; INV-8-21/8-22/8-23/8-25 | `replay.go` | E-1..E-5 | `TestReplay*` suite |
| M6-10 Engram half | :8:6 D-1..D-7; INV-8-15/8-18; B-1..B-5 | `boundary.go` | EB-1..EB-8 | `TestIXRefusalsCarryBVRealisations`, `TestBoundaryEscalationRouting` |
| CP4-C3/C4/C6/C8 contact points | :8:1 D-7 §2 | respective package files | RF-3/RF-6/RF-7/RF-9 re-demonstrations | full-suite substrate packages |

## 6. Validator review targets

### 6.1 The four non-blocking ECOS-F:8:9 execution observations

Recorded by the :8:9 execution record §6 as "recorded for review
transparency, non-blocking" notes, reproduced here **verbatim** as
explicit validator review targets for :8:V-01:

1. **Structural Revision-14 conformance.** "Revision-14 conformance at
   resolution is structural (seam construction pinning, seam.go
   L190–193) rather than asserted per call; recorded in D-4 §4."
2. **Partial P-1 floor coverage.** "Replay P-1 floor check reuses the
   observability-floor check (PR-1/PR-3/PR-6); the full admission floor
   is enforced at admission, and the R-2 pinned-input checks cover the
   replay-required input set; recorded in D-5 §4."
3. **Caller-supplied replay resolver.** "Replay re-resolution occurs
   when a resolver is supplied; callers exercising resolution-bearing
   replay must supply it (fail-closed holds when they do); recorded in
   D-5 §4."
4. **FF-10→FM-4 classification.** "A lawful FF-10 trust refusal at the
   replay use point classifies as FM-4 (lifecycle did not complete) — a
   defensible interpretive mapping consistent with :8:5 D-6; flagged
   for :8:V-01 confirmation."

Targets 1–3 ask validators to confirm the structural postures are
conformant with the accepted models; target 4 asks validators to
**confirm the interpretive mapping** expressly flagged for :8:V-01
confirmation. None is a routed concern ("No prohibited scope entered
(§7); the four execution observations below are recorded as
non-blocking notes for review, not routed concerns" — :8:9 execution
record §6).

### 6.2 Fixture-count observation (CR-9 register ΔR-8)

The :8:9 commission brief and :8:9 D-1 §3 describe "12 fixtures"; the
CR-9 register ΔR-8 records the verified count as **13** generated
ECOS-UNDERSTANDING fixtures (2 positive, 11 negative) plus **13**
corresponding index rows in `tests/fixtures/generated/index_gen.yaml`,
classifying the discrepancy as a count discrepancy in the sibling
record, not a semantic difference, with the verified count (13)
recorded as governing.

Independently re-enumerated during this assembly on **2026-11-27**:
`ls tests/fixtures/generated/ | grep -c ecos-understanding` → **13**;
`grep -c ecos-understanding tests/fixtures/generated/index_gen.yaml` →
**13**. The 13 count is confirmed; validators should audit the 13
fixtures against the ΔR-8 enumerated set (positive-full,
positive-ref-layers, and the 11 negative fixtures: unknown-field,
missing-required, cardinality, ref-untyped, ref-wrong-type,
ref-embedding, ref-locator-malformed, ref-designation-vocabulary,
malformed-value, yaml-profile-alias, version-violation), each with its
`expected_rule`, and confirm no fail-closed weakening (ΔR-8
classification).

### 6.3 Additional standing review targets

- **M6-10 certification reservation**: confirm the validation posture
  is consistent with :8:5 RF-7 and :8:6 AD-9 — the corpora support the
  demonstration claim; final certification is the Authority's act.
- **Register Revision 14 integrity**: resolutions report revision 14;
  regeneration gate verify-clean; all deltas additive in-14.
- **No CP-5 posture**: the certification-extension model introduces no
  new certification family and no CP-5 (:8:1 D-7; D-2 of this
  commission).

## 7. Validation constraints

:8:V-01, when commissioned by the Authority, operates under:

1. **Read-only repository access for validation proofs.** Validators
   re-execute the verification surface (§8) against the `lattice`
   repository; no repository modification is a validation act.
2. **Register stays Revision 14.** No validation activity may amend,
   regenerate-with-change or reclassify the register; the generation
   gate must remain `PASS (empty diff)` throughout.
3. **No CP-5.** The accepted determination posture is preserved; no
   validation output may create a new certification family or a CP-5
   determination.
4. **Certification finality reserved.** Validation validates claims;
   it does not confer certification. M6-10 final certification remains
   reserved to the Authority (:8:5 RF-7; :8:6 AD-9; :8:9 AD-10).
5. **No pause lifting.** The thirteen standing pauses remain UNLIFTED;
   validation of the Understanding Capability Extension does not lift
   any pause covering successor-stage surfaces (runtime, lifecycle,
   stimulus, scheduling, projection, RE-EVALUATE, provider onboarding —
   EX-2/EX-3/EX-4 remain honoured).
6. **No doctrine amendment.** ADRs, D-CON registers, certification
   doctrine and accepted determinations are consumed by citation;
   ambiguities are routed under D-CON-1 CR-3, never resolved locally
   (EB-8 posture).
7. **No closure act.** Validation does not close the tranche; closure
   follows the Authority's separate determination.
8. **Honest full-suite interpretation.** Where validators re-run the
   full clean-cache suite, the `internal/query` PostgreSQL-precondition
   failure (ECOS-F:2:3 AC29, environmental and pre-existing, untouched
   by ECOS-F:8) is an accepted environmental note, not a :8:9
   regression (:8:9 D-9 §4; :8:9 RF-9).

## 8. Validator verification aids

Executed during this assembly on **2026-11-27** in `lattice` (read-only
proofs); validators may reproduce all of them:

| Check | Command | Expected (observed 2026-11-27) |
|---|---|---|
| Build | `go build ./...` | clean |
| Vet | `go vet ./internal/understanding/...` | clean |
| Package suite | `go test ./internal/understanding/...` | `ok github.com/chorais/lattice/internal/understanding` — 40 tests, 40 PASS (verbose count confirmed) |
| Regeneration gate | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| Live eight-stage demonstration | `go run ./cmd/understanding` | ADMIT `01ARZ3NDEKTSV4RRFFQ69G5FA` → INSPECT digest `e38956dac9b81ce1…` → RESOLVE at revision 14 → TRUST `permitted=true`, discarded → REPLAY digest match `true` → USE zero authority → EVIDENCE 13 items → `UNDERSTANDING: PASS` |
| Evidence reproducibility | two runs with `-evidence-out <dir1> <dir2>`, then diff | byte-identical `evidence-package.yaml` |
| Fail-closed witness | two runs over the same fixed root | second run refused F-7/ET-1, persists nothing, exit 1 |
| Fixture enumeration | `ls tests/fixtures/generated/ \| grep -c ecos-understanding`; `grep -c ecos-understanding tests/fixtures/generated/index_gen.yaml` | 13 and 13 (§6.2) |

## 9. Conclusions against commission acceptance criteria

| Criterion | Disposition |
|---|---|
| **AC-8-10-7** (a complete validation package exists) | **MET** — scope (§3), evidence references (§4), traceability inventory (§5), review targets (§6), constraints (§7), verification aids (§8) |
| **AC-8-10-11** (Independent Validation can be executed directly from the assembled estate) | **MET** — §4/§5/§8 provide every reference, anchor and command a validator needs without further assembly; the four non-blocking observations and the fixture-count observation are pre-staged as explicit review targets |
| **AC-8-10-12** (the certification package exists as a complete reviewable artefact) | **MET** — together with D-1..D-6 of this commission, this package completes the reviewable certification estate |
| **AC-8-10-8** (repository-truth references verified) | **MET** — §8, 2026-11-27 |

## 10. Non-claims

1. **Validation is not performed, commissioned or opened.** ECOS-F:8:V-01
   remains unavailable until the Authority accepts the certification
   assembly (:8:9 AD-10); commission §9 opens no validation work
   package. Nothing here pre-judges any validation outcome.
2. **No certification is conferred.** Final milestone certification —
   including M6-10 finality and the Understanding Capability Extension
   — remains reserved to the Authority; the review targets in §6 are
   confirmations sought from validators, not conclusions reached.
3. **No new evidence is created**; every reference in §4 is accepted
   record or read-only re-verification (§6.2, §8, 2026-11-27).
4. **No doctrine, register, architecture or determination is modified.**
   Register stays Revision 14, additive in-14; no CP-5; the thirteen
   standing pauses remain **UNLIFTED**; no implementation work was
   performed and nothing was written inside the lattice repository.

*End of D-7.*
