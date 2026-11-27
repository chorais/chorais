# ECOS-F:8:2 — D-3 Candidate Consumption Contract

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE). Tranche: ECOS-F:8. Date: 2026-11-27.
>
> **CONSUMPTION/SPECIFICATION RECORD — IMPLEMENTS NO CODE.** This
> contract creates no discovery runtime and no discovery grammar,
> imposes nothing on discovery, and amends no doctrine. Semantic-only:
> no serialisation, envelope or transport format is adopted
> (ADR-0157 D-11; routed concern RC-3).

---

## 1. Contract identity, parties and versioning

- **Contract:** Candidate Consumption Contract (**CCC-8-2**) — the
  consumption-side contract joining the :8:1 contract family (record-
  class · identity · provenance carriage · admission · resolution).
  Versioned under D-CON-1 **CR-8** and BC-7 contract-versioning.
- **Producer party:** the certified discovery surfaces — candidate
  production per ADR-0156 D-3, classified in D-2 as a registry-side
  discovery substrate (S-1) with the estate candidate-set contract
  (S-2) as the recorded conformance posture.
- **Consumer party:** the Understanding Event executing Understanding
  Artefact production (the :8:1 class; :8:0 D-8 §2 lifecycle).
- **Directionality:** the contract is one-directional. It adds **no
  obligation to discovery**: the certified candidate-set contract is
  consumed unchanged ("no change is authorised" — ADR-0156 D-3, L288–
  289). All new obligations bind the consumer only.

## 2. Producer-side assumptions (consumed, not imposed)

The consumer may rely on exactly these certified producer behaviours —
consumed as-is, never strengthened, never weakened:

| # | Certified producer behaviour | Source |
|---|---|---|
| PA-1 | Discovery produces candidate sets only; never interpretations, value copies or resolution outcomes | ADR-0156 D-1 (L214–222) |
| PA-2 | Verbatim reference carriage; no identity minting, no resolution | ADR-0156 D-3 (L282–284) |
| PA-3 | Frozen ordering carried as replay input | ADR-0156 D-3 (L284–285) |
| PA-4 | Filter Trail provenance carried | ADR-0156 D-3 (L280–281) |
| PA-5 | Realised-Empty first-class, never synthetic | ADR-0156 D-3 (L286–287); D-7 (L374–375) |
| PA-6 | Failures typed through FR-CAN-1 (FF-1/FF-2 as applicable); no new failure classes | ADR-0156 D-7 (L362–384) |
| PA-7 | No trust or governance evaluation inside discovery | ADR-0156 D-3 (L288); D-4 (L307–308: exchange never carries trust verdicts/interpretations) |

## 3. Consumer obligations (S-1..S-8)

Every obligation is binding on the Understanding Event (and, by
extension, the class specification that persists its output). Violations
are typed and fail closed (§4).

| ID | Obligation | Trace |
|---|---|---|
| **S-1** | Consume discovery output as a candidate set only — never as interpretation, copy, resolution outcome, authority or trust signal | CS-1/CS-5 (D-1 §4); ADR-0156 D-1; INV-8-16 |
| **S-2** | Never promote a candidate through consumption; promotion occurs only through admission | CS-3; INV-8-11; ADR-0154 D-2 |
| **S-3** | Never infer governance, trust, authority or admission standing from candidate presence, absence or ordering | CS-5; INV-8-16; ADR-0157 D-6 |
| **S-4** | Never widen the candidate set beyond its discovery posture; monotonic narrowing preserved end to end | CS-4; ADR-0156 D-6 (XB-4, L358); :8:0 D-5 §2.2 |
| **S-5** | Persist nothing discovery-shaped: no discovery expression, no locator, no wildcard/filter/expansion form in any field or reference | CS-7; INV-8-19/8-20; ADR-0152 D-I/D-C |
| **S-6** | Pin the consumed candidate set (with Filter Trail provenance) as a replay input — provenance carriage (PR-3/PR-4) or canonical digests; no unpinned ambient discovery state | CS-6; INV-8-21; R-2; :8:1 D-2 R-C5 |
| **S-7** | Refuse non-conforming candidate-set input loudly, typed and closed; never silently interpret, truncate or substitute | CS-8/CS-9; ADR-0156 D-7; INV-8-23 |
| **S-8** | Defer all resolution to use time, exclusively through the Registry Seam | CS-10; M6-7; :8:1 D-5 |

## 4. Violation classes

Every violation is detected by the realised invariant set (:8:1 D-6) and
classifies through the canonical FR-CAN-1 registry — **no new failure
class is created** (ADR-0156 D-7; ADR-0157 D-8).

| Violation | Detection point | Failure class | Invariant | Trace |
|---|---|---|---|---|
| Discovery expression persisted on the artefact | Structural (record/admission-contract shape) | Typed (FR-CAN-1) | INV-8-19 | ADR-0152 D-I; M6-6 |
| Persisted reference is a locator (L3) | Structural | Typed | INV-8-20 | ADR-0152 D-C/D-I |
| Candidate promoted outside the pipeline | Behavioural (pipeline path taken) | Typed | INV-8-11 | ADR-0154 D-2; M6-5 |
| Interpretation/authority content carried in record or provenance | Structural + behavioural | Typed | INV-8-8, INV-8-16 | ADR-0157 D-5; Understanding Boundary Clause |
| Candidate set widened during consumption | Behavioural | Typed | S-4 (this contract) | ADR-0156 D-6 XB-4 |
| Consumed candidate set unpinned at replay | Chain + behavioural | **FF-9** (fail closed) | INV-8-21, INV-8-23 | R-2/R-6; ADR-0157 D-5 (D-5 L328–330) |
| Non-conforming input: not a candidate set; fabricated source markers; silently truncated carriage | Consumption boundary; classified at the earliest applicable layer (Discovery ownership, FF-2, when attributable to candidate production) | Typed, fail closed | S-7 (this contract) | ADR-0156 D-3 (L285–286); D-7 (L372–375) |
| Trust content in any carriage | Structural + behavioural | Typed | INV-8-8, INV-8-26..8-29 | ADR-0157 D-5/D-7 |

## 5. Contract compatibility

- **Estate candidate-set contract (E-1):** consumed unchanged; no
  incompatibility introduced; no producer-side change required or made.
- **Admission contract (:8:1 D-4):** CCC-8-2 defers entirely to the
  named pipeline for promotion (S-2); the two contracts compose without
  overlap — consumption governs inputs to production, admission governs
  the produced record.
- **Provenance carriage (:8:1 D-3):** candidate-set pinning travels
  within PR-3/PR-4 as evidence; it never substitutes for trust and
  never produces a trust outcome (ADR-0157 D-5/D-6).
- **Registry Seam (:8:1 D-5):** S-8 is consistent with the seam's
  exactness regime (RG-1) — wildcards never resolve; scope never widens
  (`seam.go` L28–32, L367–373).

## 6. Restriction conformance (commission §4)

No grammar, no runtime, no visibility policy, no ranking, no candidate
materialisation, no retrieval optimisation, no AC-08-2/ADR-C11 contact.
The contract is requirement-form only; no format is adopted (ADR-0157
D-11, L515–534).

*End of D-3.*
