# ECOS-F:8:8 — D-2 Capability Realisation Matrix

> Work unit: **ECOS-F:8:8** — Specification Sufficiency & Realisation
> Readiness Review (review commission). Commission:
> **AUTHORITY-ECOS-F-8-8-COMMISSION-01** (verbatim at this directory:
> `ECOS-F-8-8-commission-authority-act.md`). Date: 2026-11-27.
>
> **REVIEW COMMISSION — REVIEW ONLY.** This deliverable performs
> assessment only: it implements no runtime machinery and no
> Understanding capability; it alters no replay, trust or provenance
> doctrine, no Registry Architecture, no accepted ECOS-F:8 output, no
> ADR and no D-CON register (commission §6). Settled authority
> positions are consumed by citation, never reinterpreted. Any
> constitutional ambiguity encountered is routed, not resolved.
> This matrix records the realisation state of every accepted
> ECOS-F:8 capability against verified ground truth; it determines no
> closure pathway and assigns no implementation ownership.

---

## 1. State definitions and ground-truth basis

State scale (commission §5 D-2):

- **Specified** — an accepted ECOS-F:8 specification exists; no
  runtime capability instantiates it.
- **Realised** — runtime machinery exists in the certified estate
  that instantiates the capability.
- **Validated** — the capability has survived independent validation
  (ECOS-F:8:V-01 has not yet been opened; nothing in ECOS-F:8 is
  Validated).
- **Certified** — the capability is certified under a certification
  floor or milestone. Final ECOS-F:8 milestone certification (M6-10
  and the Understanding Capability Extension) is reserved to the
  :8:8/:8:V-01 stages and beyond (AUTHORITY-ECOS-F-8-6-REVIEW-01
  AD-9).

Ground truth (verified 2026-11-27, read-only): the Lattice estate is
clean at certified commit `68f3ae6` ("Preserve accepted
REGISTRY-ARCHITECTURE realisation state"), the preservation commit
from REGISTRY-ARCHITECTURE closure, with Register Revision 14 as the
governing baseline. ECOS-F:8 amended zero code files
(AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 RF-8; :8:6 review §5:
"No code implementation has been authorised or accepted under
ECOS-F:8"). Substrate machinery that IS realised in the certified
estate: `internal/registryseam/seam.go` (`Seam.Resolve`,
`Seam.Arbitrate`, `Revision()`), `internal/store/admission/admission.go`,
`internal/provenance/chain.go`, `internal/authoritytrust/gate.go`,
`internal/discovery/` (candidate sets, visibility gate per candidate),
`internal/contract/gen/latticecontracts_gen.go` (generated from
Register Revision 14, 2026-11-26). What is NOT realised: any
capability instantiating the ECOS-F:8 Understanding Artefact — zero
occurrences of the `ecos/understanding` namespace in any Go source
file; no UnderstandingArtefact type; no Understanding Event
production, persistence, replay or Engram-side consumption machinery
(detail in D-3).

A qualifier is used where the *substrate* is realised but the
*Understanding-Artefact consumption path* is specified-only and
unexercised: **Specified (substrate realised; artefact path
unexercised)**.

## 2. Capability realisation matrix

| # | Capability | Governing specification | State | Evidence |
|---|---|---|---|---|
| 1 | Artefact record-class structure (durable, descriptive output record of an Understanding Event; SP-1; canonical record class SP-3) | :8:1 D-1 Record-Class Specification (§3 structure, §3.1 classification dimension, §5 contract structure, §6 lifecycle representation) | **Specified** | :8:1 D-1; :8:0 D-1/D-8. Zero instantiating code in lattice (D-3 §3) |
| 2 | Identity / addressability (`{namespace, name, version}`; `ecos/understanding/<name>@<version>`; SP-2; ADR-0151/0152) | :8:1 D-1 §4 identity binding; :8:1 D-2 Typed Reference Model | **Specified** | :8:1 D-1 §4 table row D-1; `ecos/understanding` absent from lattice source (verified) |
| 3 | Typed references (`understanding:ecos/understanding/<name>@<version>`; typed references sole lawful linkage) | :8:1 D-2 Typed Reference Model; :8:6 D-5 Registry Reference Interaction Review | **Specified** | :8:1 D-2; AUTHORITY-ECOS-F-8-6-REVIEW-01 RF-6 |
| 4 | Admission pipeline integration (Construct → Ingest → Validate → Arbitrate → Coerce; V-1..V-9; fail-closed; denials persist nothing) | :8:3 D-1 Admission Specification (§4 stages, §5 path); :8:3 D-2 | **Specified (substrate realised; artefact path unexercised)** | Admission machinery exists (`internal/store/admission/`); the `ecos/understanding` admission path has never been executed; :8:3 D-1 §5 is specification only |
| 5 | CR-9 classification of admission deltas | :8:3 D-3 CR-9 Classification Register | **Specified** | :8:3 D-3; CONSUMPTION-WAVE-REVIEW-01 RF-3 ("CR-9 obligations satisfied" at specification grade) |
| 6 | Discovery candidate-set consumption (CS-1..CS-10; candidate sets never interpreted into decisions; Understanding Event not a discovery surface) | :8:2 D-1 (CS-1..CS-10), D-2 classification, D-3 contract (S-1..S-8), D-4 prohibition verification | **Specified** | :8:2 D-1..D-4; CONSUMPTION-WAVE-REVIEW-01 RF-2. No consumer runtime exists |
| 7 | Provenance carriage (PR-1..PR-6 on every artefact; CR-5 monotonicity; FF-9 fail-closed) | :8:4 D-1/D-2 (§5 monotonicity binding), D-3, D-4; :8:1 D-3 | **Specified (substrate realised; artefact path unexercised)** | `internal/provenance/chain.go` exists (ADR-0157 PR-1..PR-6 cited in generated-contract header); no Understanding Artefact has ever carried a chain |
| 8 | Registry Seam resolution (exclusive seam resolution; Revision 14 baseline; FF-4 sole reachable failure; FF-3 structurally unreachable; no persisted locator) | :8:1 D-5 (§2 pathways, §5 fail-closed); :8:7 D-1 (§3 Revision-14 baseline, §7 no persisted locator) | **Specified (substrate realised; artefact path unexercised)** | `internal/registryseam/seam.go` realised (`Resolve`/`Arbitrate`/`Revision()`); no understanding-class resolution has ever occurred |
| 9 | Layer-B trust consumption (No Trust State → Resolution → Use-Time Evaluation → Trust Disposal; never cached/propagated/persisted; FF-10 refusal posture) | :8:7 D-2 (§4 lifecycle, §5 obligations, §7 FF-10); :8:7 D-3 separation review | **Specified (substrate realised; artefact path unexercised)** | `internal/authoritytrust/gate.go` realised; trust consumption has never been exercised against an Understanding Artefact |
| 10 | Deterministic replay of understanding production (RP-1..RP-6; pinned input set; FM-1..FM-5 fail-closed; replay half of M6-10 evidence E-1..E-5) | :8:5 D-1 (§5 pinned inputs, §6 phases, §7 exclusions), D-2 equivalence model, D-6 failure catalogue, D-7 evidence model | **Specified** | AUTHORITY-ECOS-F-8-5-REVIEW-01 RF-2/RF-7. No replay machinery for Understanding Events exists in lattice (only an incidental comment in the generated-contract file); replay-input carriage shape routed under CR-3 |
| 11 | Engram boundary (B-1..B-5; permitted IP-1..IP-6; prohibited IX-1..IX-8; violation catalogue BV-1..BV-12; Engram-half evidence EB-1..EB-8) | :8:6 D-1, D-2, D-6, D-7 | **Specified** | AUTHORITY-ECOS-F-8-6-REVIEW-01 RF-2/RF-3/RF-7/RF-8. No Engram-side understanding capability exists in lattice; `internal/behaviour/collection.go` records Understanding Events as never member classes (ADR-0125) — a boundary constraint, not a capability |
| 12 | Invariant catalogue INV-8-1..INV-8-29 (I-A identity, I-B provenance, I-C admission, I-D boundary, I-E replay, I-F trust-consumption) | :8:1 D-6 Invariant Catalogue | **Specified** | :8:1 D-6; range corrected INV-8-1..27 → INV-8-1..29 per CONSUMPTION-WAVE-REVIEW-01 AN-1. No invariant executable against an Understanding Artefact instance exists |
| 13 | Certification mapping (M6-4/5/6/8 preparatory evidence; M6-9 three-provider equivalence preserved; M6-10 both halves DEFINED: E-1..E-5 + EB-1..EB-8; CP4-C1..CP4-C8 floor; no new family, no CP-5) | :8:1 D-7 Certification Mapping Matrix; evidence packages :8:2 D-5, :8:3 D-5, :8:4 D-6, :8:5 D-8, :8:6 D-8, :8:7 D-5 | **Specified (preparatory evidence accepted; final certification reserved)** | CONSUMPTION-WAVE-REVIEW-01 AD-5; :8:5 REVIEW RF-7/AD-8; :8:6 REVIEW RF-9/AD-6/AD-9; :8:7 REVIEW AD-6. Nothing in ECOS-F:8 is Certified |

## 3. Aggregate posture

- **Every accepted ECOS-F:8 capability is at state Specified.**
  None is Realised in the Understanding-Artefact sense, none is
  Validated (ECOS-F:8:V-01 is not opened), and none is Certified.
- Four capabilities (admission, provenance carriage, seam resolution,
  trust consumption) sit over **realised certified substrate** — the
  REGISTRY-ARCHITECTURE machinery those specifications designate as
  the consumption surface exists and is operational for the certified
  record classes. What is absent is the Understanding-Artefact-specific
  exercise of that substrate: no Understanding Artefact has ever been
  created, persisted, admitted, resolved, trust-consumed, replayed or
  Engram-side consumed. D-3 details this ground truth.
- This posture is the tranche's recorded, accepted character:
  specification-first and integration-first, with zero code files
  amended (CONSUMPTION-WAVE-REVIEW-01 RF-8; :8:6 review §5), and
  behavioural demonstration expressly reserved as future work
  (:8:5 REVIEW AB-3; :8:6 REVIEW AB-2/AB-3).

## 4. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-2 — Capability realisation state determined | DETERMINED | §2 matrix: 13 capability rows, each with Specified/Realised/Validated/Certified state and evidence pointer; §3 aggregate posture |
| C-2 — No accepted determination altered | SATISFIED | All states derived from accepted authority reviews and verified lattice ground truth; no accepted output reinterpreted or reopened |

*End of D-2.*
