# ECOS-F:10:5 — D-7: Validation Handoff Package

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:5 · Deliverable: D-7
Executor: Fugue · Status: COMPLETE · VALIDATION HANDOFF ASSEMBLED FOR ECOS-F:10:V-01

> Commission obligation (AUTHORITY-ECOS-F-10-5-COMMISSION-01): assemble
> the validation handoff package. This package is the complete input
> estate for ECOS-F:10:V-01 Independent Validation, per AUTHORITY-
> ECOS-F-10-5-COMMISSION-01 SD: "Successful completion shall permit
> AUTHORITY-ECOS-F-10-5-REVIEW-01 and subsequently
> AUTHORITY-ECOS-F-10-V-01-COMMISSION-01."

## 1. Handoff manifest

| # | Input | Location | Role in validation |
|---|---|---|---|
| H-1 | Certified estate assembly | `ECOS-F-10-5-d1-certification-estate-assembly.md` | Defines what is being validated and its provenance bounds |
| H-2 | Milestone certification map | `ECOS-F-10-5-d2-milestone-certification-assessment.md` | The M8-1..M8-12 claim set the validator challenges |
| H-3 | Validator readiness + rules of engagement | `ECOS-F-10-5-d3-validator-readiness-assessment.md` | Challenge surfaces and conduct rules |
| H-4 | CP-4 continuity assessment | `ECOS-F-10-5-d4-cp4-continuity-assessment.md` | Platform-plane re-demonstrations the validator may re-challenge |
| H-5 | Findings and limitations register | `ECOS-F-10-5-d5-findings-and-limitations-register.md` | Honest-claims bounds (FL-1..FL-5) and decision point DP-1 |
| H-6 | Certification determination | `ECOS-F-10-5-d6-certification-determination.md` | Executor certification under review |
| H-7 | :10:4 evidence corpora | `ECOS-F-10-4-d1..d4` (+ `d5`, `d6`) | The primary corpora: EV-10-B/X/I/O, VT assessment, M8 matrix |
| H-8 | Ratified boundary estate | :10:1 D-1..D-6 + AUTHORITY-ECOS-F-10-1-REVIEW-01 | Normative constraints (PB-1..PB-12, cornerstones, C/S/X, X-1..X-9, M-8 wording, M8 model) |
| H-9 | Ratified specification estate | :10:2 D-1..D-7 + AUTHORITY-ECOS-F-10-2-REVIEW-01 | Normative requirements (CFG/PKG/RT/DST/DEP/AUTH/SEC/OPS/OBS estates) |
| H-10 | Realisation + verification records | `ECOS-F-10-3-*`, `ECOS-F-10-4-*` + execution records | Implementation and verification provenance chains |
| H-11 | Evidence logs | `chorais/tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/` (`ECOS-F-10-4-*`, `ECOS-F-10-5-*`) | Raw run provenance (SP-3 posture) |
| H-12 | Repository estate | lattice at commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, tree clean, Register Revision 14 | The thing being validated, under unchanged-repository conditions |

## 2. Validation targets (challenge estate)

**VT-10-1 .. VT-10-8** as grounded in D-3 §1, with the ratification
posture that X-1..X-9 serve as the negative-verification (dark-test)
inventory. Validator determinations are expected per target:
PASS / FAIL / FINDING, fail-closed review posture.

## 3. Milestone gate

- The validator independently assesses **M8-1..M8-9, M8-11, M8-12** at
  validation grade against the certified claims (H-2).
- **M8-10** (independent validation confirms operational readiness) is
  realised **by the validation itself**: successful completion of
  :10:V-01 converts the estate's implementation-grade claims into
  validated claims and permits an Authority determination that
  **M-8 Platform Operational Readiness is ACHIEVED**.
- Until that determination, M-8 remains UNACHIEVED (Implemented ≠
  Validated).

## 4. Validator conduct rules (binding, from D-3 §3)

1. Read-only: no implementation, specification, evidence or doctrine
   modification; appends to `tests/results/` only.
2. Unchanged-repository conditions: tree clean at the recorded commit;
   REGENERATION GATE must PASS with empty diff before and after
   validator activity.
3. Fail-closed review: unchallengeable claims and posture gaps are
   findings, not passes.
4. M8-10/M-8 achievement is determined only by successful validation
   plus Authority determination.
5. Transient harnesses permitted under the :10:4 disclosure discipline
   (author → execute → record → delete → verify tree clean).

## 5. Declared limitations carried into validation

From D-5, the validator must record:

- **FL-1** digest-depth assurance limitation (FCQR-9-01 lineage) —
  digest presence + recomputation match demonstrated; deep verification
  not performed.
- **FL-3** transient-harness disclosure for the I-1 chain.
- **FL-4** HN-1..HN-3 are identification-only F:12 adjacencies.
- **DP-1** `ecos/platform` class registration is a pending Authority
  decision, not a certification precondition.

## 6. Expected validation outputs (for the :10:V-01 commission)

Per the F:9 validation precedent (ECOS-F:9:V-01), the validator estate
is expected to produce:

- Independent Validation Report (per-target determinations VT-10-1..8)
- Validator Challenge Log (adversarial review record)
- Repository Truth Assessment (build / vet / uncached tests / gate)
- Validation Determination Package (blocker / non-blocker findings)
- M-8 Validation Assessment (M8-1..M8-12 at validation grade)
- Authority Recommendation Package

## 7. Exclusions

- Performs no validation activity.
- Modifies no corpus, claim, doctrine or milestone condition.
- Opens no F:12 work; lifts no pause.

*End of D-7.*
