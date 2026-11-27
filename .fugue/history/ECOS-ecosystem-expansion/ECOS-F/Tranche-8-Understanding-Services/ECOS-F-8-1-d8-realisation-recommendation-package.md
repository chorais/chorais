# ECOS-F:8:1 — D-8 Realisation Recommendation Package

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **RECOMMENDATION PACKAGE — AUTHORITY-READY.** Contains A1..A5
> (commission §8 D-8) and the routed-concerns register. Recommendations
> are recommendations; authority remains external. No successor work
> package is authorised by this work unit (commission §10).

---

## A1 — Recommended record structure

Adopt the D-1 specification as the record-class baseline:

- Five semantic blocks: **Identity** (`{ecos/understanding, name,
  version}`) · **Descriptive content** (Results / Candidates / Signals
  per ACA-09 D-1) · **Provenance** (PR-1..PR-6 floor) · **References**
  (R-C1..R-C6) · **Replay evidence** (pinned inputs + canonical
  production digest).
- Structural absence guarantees, machine-checked (INV-8-15..8-20,
  INV-8-26): no trust fields, no discovery expressions, no Engram
  machinery, no governance fields, no self-owned lifecycle machinery,
  no persisted locators.
- Category dimension `understanding` recommended (classified reference
  rendering `understanding:ecos/understanding/<name>@<version>`); the
  value is adopted by register declaration at :8:3, never enters
  identity.
- Specification is semantic only (ADR-0151 D-8; ADR-0157 D-11): no
  serialisation format is normative (RC-3).

## A2 — Recommended invariant set

Adopt the D-6 catalogue — **29 invariants in six groups** (I-A Identity
×6 · I-B Provenance ×4 · I-C Admission ×4 · I-D Boundary ×6 · I-E Replay
×5 · I-F Trust-consumption ×4), INV-8-1..INV-8-29, each machine-checkable
by mechanism class S/C/B/D, every failure typed, every trace resolved to
a certified authority or a ratified :8:0 determination. The catalogue is
the machine-checkable expression of the Understanding Boundary Clause,
B-1..B-5, R-1..R-6 and the AD-6 consumption model.

## A3 — Recommended contract family

Five contracts under D-CON-1 stage discipline and contract-versioning
(BC-7; CR-8):

1. **Record-class contract** (D-1) — blocks, absence guarantees,
   category dimension.
2. **Identity contract** (D-1 §4) — tuple, renderings, identity events,
   lineage obligation, retirement non-effect.
3. **Provenance carriage contract** (D-3) — PR-1..PR-6 realisation,
   extension rules, CR-5 monotonicity, FF-9 failure conditions.
4. **Admission contract** (D-4) — stage obligations V-1..V-9, CR-9 delta
   obligations, failure classes, conformant-by-absence Arbitrate.
5. **Resolution contract** (D-5) — seam pathways, exactness discipline,
   structural ambiguity elimination, fail-closed behaviour.

Plus the **invariant catalogue** (D-6) as the sixth, binding element.
All contracts consume the certified surfaces unchanged; none amends
admission, trust, provenance, identity or resolution semantics.

## A4 — Recommended certification evidence strategy

Per D-7: CP4-C1..CP4-C8 floor re-demonstrated beneath the extension at
:8:8; the Understanding Capability Extension carries five claim groups
(E-1..E-5) each traced to a demonstration work unit (:8:2/:8:3/:8:4/
:8:5/:8:6/:8:7); CR-9 delta records produced at :8:3; replay evidence
and the certified trace corpus assembled at :8:5/:8:8 with demo
machinery consumed as patterns only (AP-6); independent validation at
:8:V-01 per the ECOS-F:7 precedent. No claim made by :8:1 itself.

## A5 — Recommended successor work-package sequence

Matches the commission §10 anticipation and the tranche work-package
dependency structure (:8:0 work-package definition §3):

```text
:8:1 (this work unit — class realisation)
   ├─ :8:2  Discovery Candidate-Set Consumption   (M6-6)
   ├─ :8:3  Admission Integration                 (M6-5; CR-9 records;
   │         register declaration of the class — requires RC-1/RC-2
   │         authority disposition first)
   ├─ :8:4  Provenance Carriage                   (M6-4)
   ├─ :8:7  Registry Seam Resolution & Trust Consumption (M6-7, M6-8)
   ├─ :8:5  Deterministic Replay                  (M6-2, M6-10; closure-critical)
   └─ :8:6  Engram Boundaries                     (M6-3, M6-10; closure-critical)
          └→ :8:8 Certification-Extension Evidence Assembly → :8:V-01
```

:8:2/:8:3/:8:4 are parallelisable as the commission anticipates, subject
to the RC-1/RC-2 gate on :8:3 (below). :8:5 and :8:6 remain
closure-critical (:8:0 D-7 §3; charter CA-4/IS-6/IS-7). No successor
work package is opened by this recommendation.

## Routed concerns register

| ID | Concern | Disposition route |
|---|---|---|
| **RC-1** | **Register revision baseline reconciliation.** R-1 (POST-7-RESTART closure review §3) fixes Register Revision 12 as the ECOS generation baseline; the realised Registry Seam (D-REAL-LAT-13) pins the Canonical Contract Register at revision 14 at construction. No behavioural conflict at resolution (the seam is register-authoritative and drift-refusing), but the revision baseline against which the class's register declaration (:8:3) is produced is an authority matter. | **D-CON-1 CR-3 — authority disposition required before :8:3 execution.** No :8:1 work resolves it. |
| **RC-2** | Category value `understanding` adoption — a register declaration act (:8:3 scope); recommended, not normatively fixed here. | :8:3, under register authority; RC-1 gate applies. |
| **RC-3** | Serialisation format — none adopted (ADR-0157 D-11; ADR-0151 D-8 semantic conformance). Any future format adoption is alignment work under separate authority. | Routed; no action in ECOS-F:8. |
| **RC-4** | **AC-08-2 / ADR-C11 bar (commission §7).** Discovery-materialisation, visibility-scope, retrieval-ranking and discoverability policy are out of scope; no :8:1 deliverable proceeds against them. Any contact pauses work and routes CR-3. | Authority-owned; standing bar (AN-2). |
| **RC-5** | PR-5 Delegation posture — the class declares direct authority within the ECOS-governed namespace family; no delegation relationship is created. Any future delegation of understanding-production authority is a separate authority act recorded in provenance. | Routed; no action in ECOS-F:8. |
| **RC-6** | Arbitrate conformant-by-absence — any future authority-consultation need at Arbitrate is new Realisation Activity under D-CON-1, authority-commissioned (carried from :8:0 D-5 RC-A). | Authority-reserved. |

## Success-condition self-assessment

| Condition | Status |
|---|---|
| S-1 Representable as formal registry record class | ✔ D-1/A1 |
| S-2 Identity obligations fully realised | ✔ D-1 §4 (ADR-0151 D-1..D-8 mapped) |
| S-3 Reference obligations fully realised | ✔ D-2 (R-C1..R-C6, compliance matrix) |
| S-4 Provenance carriage fully realised | ✔ D-3 (PR-1..PR-6, CR-5, FF-9) |
| S-5 Admission obligations fully realised | ✔ D-4 (stages, V-1..V-9, CR-9, failures) |
| S-6 Resolution obligations fully realised | ✔ D-5 (pathways, ambiguity, fail-closed) |
| S-7 Machine-checkable invariants exist | ✔ D-6 (29 invariants, I-A..I-F) |
| S-8 Complete certification mapping exists | ✔ D-7 (M6-1..M6-10, CP4 floor, E-1..E-5) |
| S-9 No settled determination reopened | ✔ SP-1..SP-7 consumed verbatim |
| S-10 No prohibited scope entered | ✔ EX-1..EX-19 conformance recorded per deliverable; RC-4 bar held |

*End of D-8.*
