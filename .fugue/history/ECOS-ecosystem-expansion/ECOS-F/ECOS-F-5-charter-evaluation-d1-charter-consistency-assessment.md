# ECOS-F:5 Charter Evaluation — D-1
# Charter Consistency Assessment (CE-1)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Material Evaluated

- Candidate charter: `Tranche-4-Domain-Model-Realisation/SUCCESSOR_TRANCHE_CHARTER.md`
  (DRAFT — Authority NOT APPROVED; 107 lines, read in full).
- Ratified programme definition: `ECOS-F-P-01-acceptance-determination-and-programme-definition-ratification.md`
  (D-5/D-6 RATIFIED) — tranche table, milestones M-2..M-8/M-11/M-9,
  roadmap risks RK-1..RK-4, sequencing constraint notes.
- ECOS-F:4 charter (`ECOS-F-4-charter-revision-package/ECOS-F-4-charter.md`,
  APPROVED), ECOS-F:4 closure act, CP-1 evidence, M-2 verification.
- ECOS-F:5 Opening Readiness Review D-1..D-8 (conditions C-1..C-4).

## Consistency Table

| Consistency Point | Evidence | Result |
|---|---|---|
| Charter lineage discipline | Candidate is explicitly DRAFT, NOT APPROVED, NOT OPENED; cites closure effect CE-4 as its production authority; "any opening requires a separate authority act and may amend or replace this draft entirely" | CONSISTENT |
| ECOS-F:4 closure posture | Candidate preserves the realised model as an untouchable input: "Any modification of the realised 42-class model, its contracts, its fixtures or its register content" excluded | CONSISTENT |
| CP-1 | Candidate exit condition requires the CP-1 certification battery re-executed and held PASS | CONSISTENT |
| M-2 | Candidate treats 42 implemented / 1 determined / 426 fields / 259 invariants as its foundation; no re-realisation implied | CONSISTENT |
| Standing pauses | All thirteen carried unlifted; extended repository surfaces gated on TA-01 D-7 / ADR-0137 / IA-01; SD-1 carried forward | CONSISTENT |
| Serial commissioning | "Recognition is not commission; no work unit self-accepts" | CONSISTENT |
| Successor inputs | SI-1 (semantic enforcement) and SI-2 (OBS-V-01-D) in scope; SI-3 held governance-side; SI-5 via X-12 re-examination | CONSISTENT |
| **Ratified tranche purpose** | P-01 ratification defines ECOS-F:5 as **Behaviour & Invariants** — "layer-2 invariants + family behaviours", exit "Layer-2 engine operational; per-family behaviour suites PASS"; M-3 "recorded semantics execute — layer-2 invariant engine + family behaviours (fact status, relationships, collections, lifecycle states, trust, visibility)". The candidate names itself **Runtime Knowledge Capability** and scopes only the routed semantic-enforcement items plus X-12, deferring all family behaviour to "separately commissioned work units" | **DIVERGENT** |
| Mandatory precondition | P-01 sequencing note 2: "ECOS-F:5's layer-2 posture requires the recorded ADR-0140 D-5 interpretation to be amended by authority act (G-7) before behaviour work." The candidate charter does not record G-7 at all | **OMISSION** |
| Milestone / certification boundary | Ratified roadmap carries M-3 at end ECOS-F:5; candidate defines no milestone and no certification boundary (readiness-review condition C-1, unmet) | **OMISSION** |
| Readiness-review condition C-2 | Routed semantic obligations (OBS-4:3-C, OBS-4:4-C, TemporalInstant, OBS-V-01-D) are in candidate scope | SATISFIED |
| Readiness-review condition C-3 | X-12 re-examination at opening is in candidate scope | SATISFIED |
| Readiness-review condition C-4 | OBS-V-01-B (untyped reference surfaces) and OBS-V-01-A (graph separation) are absent from the candidate | UNMET (advisory) |

## CE-1 Output

```text
PARTIALLY CONSISTENT
```

The candidate is consistent with programme authority, ECOS-F:4
closure, CP-1, M-2 and the successor-input routing in every
governance-discipline respect. It is **not** consistent with the
ratified definition of ECOS-F:5: it substitutes a fragment of the
ratified scope (semantic enforcement only) for the ratified purpose
(Behaviour & Invariants — layer-2 invariant engine plus family
behaviours), omits the mandatory G-7 posture-amendment precondition,
and defines no milestone or certification boundary. The divergence is
one of scope identity, not of governance posture.

## End Of D-1
