# ECOS-F:9:2 — D-1: Re-EVALUATE Concept Model

> Deliverable of ECOS-F:9:2 (commission §5 D-1; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q1, Q5 (AC-9-2-1).
>
> **Status: SPECIFICATION CANDIDATE.** Produced inside the ratified
> perimeter (S-1..S-4, BX-9-1..BX-9-9, SR-1..SR-7, M7-1..M7-10). Binds
> nothing until Authority review (PROPOSED — NOT RATIFIED).

## 1. Purpose (what RE-EVALUATE is)

**RE-EVALUATE is the governed capability by which the system changes its
mind over time.** Normatively (adopting the :9:0 D-3 S-1 scope, ratified
AD-2 of AUTHORITY-ECOS-F-9-1-REVIEW-01):

> RE-EVALUATE assembles re-evaluation inputs from the certified estate,
> evaluates whether existing determinations, assessments, execution
> outcomes or lifecycle states require reconsideration, produces
> re-evaluation outcomes carrying monotonic provenance, and routes every
> outcome through the certified governance path. It **never grants**.

RE-EVALUATE realises the responsibility adopted by
AUTHORITY-ECOS-F-9-0-REVIEW-01 AD-2/AD-3: consume governed
Understanding, determine future execution **consequences** — where
"determine consequences" means *produce governed proposals about
consequences*, never effect them (SR-1).

## 2. Responsibility and ownership

| Aspect | Normative position | Basis |
|---|---|---|
| Ownership | ECOS-F:9 (S-1); realised in :9:4 per the adopted baseline | R-4; :7:3 deferral (Tranche-7 closure record L81); EX-1; BC-6; :9:0 review AD-2 |
| Substrate | The certified :7:3 foundations — evolution-candidate consumption (FF-EVOLUTION-CANDIDATE), assessment integration, linkage resolution, re-evaluation input assembly and provenance | Tranche-7 closure record L81, L114–115 |
| Consumed machinery | Store seam, determination runtime (:7:2), assessment runtime (:7:1), discovery estate, admission pathway | :9:0 D-2 §2; SR-2/NSR-2 |
| Sits atop | F:8 Understanding capability (M-6): Understanding artefacts are first-class re-evaluation inputs | F:8→F:9 mandatory dependency; M7-2 |
| Relationship to S-2 | Lifecycle machinery (stimulus/scheduling/projections) **triggers** RE-EVALUATE and **carries** its outcomes; neither subsumes the other | S-1/S-2 scope split; D-4 |
| Relationship to S-3 | Understanding enters re-evaluation only through the S-3 consumption contracts (D-2, RI-1 class) | M7-2; BX-9-8 (BX-9-1..9 historical labels: EX-9-1..9-9) |
| Position vs governance | Re-evaluation is **upstream of** governance decisions, never a substitute for them; reconsideration decisions remain governance acts | "Assessment Never Grants" (Tranche-7 closure L115–117); SR-1 |

## 3. The normative RE-EVALUATE request (Q1)

A **REVAL request** is the unit of re-evaluation work. Normative fields:

| Field | Requirement |
|---|---|
| Request identity | Typed reference issued through the Registry Seam (RG-1 lineage; FF-4-only failure posture). Candidate persistence class namespace: `ecos/reeval/<name>@<version>` — **PROPOSED**, namespace registration is an implementation-stage act (:9:4) per the :8:9 precedent, not authorised by this specification |
| Trigger origin | The stimulus, lifecycle event or upstream process that caused the request (provenance-linked; see D-4 LC-1/LC-4) |
| Input set | A pinned, ordered set of re-evaluation inputs (D-2 classes RI-1..RI-6), each a typed reference into the certified estate — never inline values |
| Requested scope | The determination/assessment/outcome/lifecycle-state range the request targets |
| Provenance context | CR-5 AppendOnlyLineage carriage: the request appends lineage linking trigger, inputs and issuer (NSR-4) |
| Replay context | Pinned-input replay context sufficient for deterministic reproduction (M7-3; RP-1..RP-6 lineage) |

Normative requirements:

- **REQ-9-01** — RE-EVALUATE operates **exclusively** on the certified
  estate through the governed execution path (SR-2/NSR-2); it builds no
  persistence, admission or determination machinery of its own.
- **REQ-9-02** — every REVAL request SHALL be a provenance-carrying
  record of the certified estate (CR-5 monotonic append; NSR-4) whose
  inputs are typed references, never raw values.
- **REQ-9-03** — for equivalent requests (same pinned input set against
  the same certified state), the produced outcome SHALL be deterministic
  (M7-3). Any nondeterministic source (e.g. resolver state, wall-clock
  timing) SHALL be pinned into the replay context or excluded from
  evaluation inputs.
- **REQ-9-04** — every outcome SHALL be routed to the certified
  governance path (SR-1/NSR-1). Routing is itself recorded (RO-2 class).
- **REQ-9-05** — RE-EVALUATE SHALL contain **zero grant paths**: no code
  path, configuration or data flow by which any outcome effects an
  elevation, status change, determination, artefact construction or
  lifecycle state transition (SR-1; PO-1..PO-10 in D-3).
- **REQ-9-06** — all produced records SHALL append provenance and never
  rewrite existing lineage (NSR-4; M7-4).
- **REQ-9-07** — trust SHALL be consumed at use time only (Layer-B
  posture); no request, outcome or lifecycle record SHALL carry,
  cache, persist or propagate a trust verdict (NSR-3; M7-5).
- **REQ-9-08** — requests and outcomes SHALL respect replay doctrine:
  pinned-input replay, deterministic reproduction, typed fail-closed
  handling, verdict-free replay reporting (RP-1..RP-6, FM-1..FM-5
  lineage; M7-6).
- **REQ-9-09** — inputs distributedly originating are consumable under
  the governed consumption model (AUTHORITY-RC-9-0-1-DISPOSITION-01
  RF-RC-3; BX-9-1 clarification AD-4); no distributed execution
  machinery SHALL be assumed, created or required (NSR-6; M7-9).
- **REQ-9-10** — fail-closed posture: any condition not covered by a
  valid outcome class (D-3) SHALL produce a typed failure (RO-5) and
  SHALL NOT default to any granting or construction behaviour.

## 4. Constraints binding the concept (summary)

Full normalisation is D-5. Binding summary: RE-EVALUATE is
**single-node** (SR-6), **non-granting** (SR-1), **certified-path-only**
(SR-2), **use-time-trust** (SR-3), **append-only-provenance** (SR-4),
**canonical-boundary** (SR-5), **contact-disciplined** (SR-7), and
**pause-respecting** (BX-9-6 — scheduling "as pause permits"; thirteen
pauses UNLIFTED).

## 5. Finding

**F-9-2-D1-1.** The concept model fully answers Q1 and Q5: the REVAL
request is normatively defined (identity, trigger origin, pinned inputs,
scope, provenance, replay context), and SR-1 is realised architecturally
by the zero-grant-path requirement (REQ-9-05) plus outcome-class
exclusion (D-3) and governance routing (REQ-9-04) — re-evaluation
proposes and routes; governance decides. AC-9-2-1 is served at
candidate grade.

*End of D-1.*
