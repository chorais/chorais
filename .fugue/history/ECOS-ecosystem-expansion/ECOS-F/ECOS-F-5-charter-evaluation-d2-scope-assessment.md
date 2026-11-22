# ECOS-F:5 Charter Evaluation — D-2
# Scope Assessment (CE-2)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Proposed Scope Items — Disposition

| Candidate scope item | In scope? | Duplicate of prior tranche? | Successor-appropriate? | Determination |
|---|---|---|---|---|
| Sequence-of-ClosedEnumValue element-membership enforcement (OBS-4:3-C, OBS-4:4-C) | Yes (projected) | No — ECOS-F:4 excluded semantic enforcement twice by accepted acts | Yes — routed to ECOS-F:5 by two acceptance determinations | IN SCOPE |
| TemporalInstant bare-shape enforcement (routed 4:1) | Yes (projected) | No | Yes — routed at ECOS-F:4:1 acceptance | IN SCOPE |
| Ghost-identifier admission boundary review (OBS-V-01-D) | Yes (projected, as awareness/review) | No — V-01 recorded it as a designed layer-1 boundary | Yes — runtime identity/semantic layer must treat it as known input | IN SCOPE (as review input; ownership belongs to the layer-2 runtime, not layer-1) |
| X-12 re-examination at opening | Yes (projected) | No — deferred to F:5 by recorded determination (OG-4) | Yes — destination due at this evaluation/opening | IN SCOPE |
| Discovery / observation / analytics / evolution runtime behaviour "only as separately commissioned work units" | Ambiguous | No | **Problematic** — the ratified roadmap places discovery & query in ECOS-F:6, knowledge execution in ECOS-F:7, understanding in ECOS-F:8. Leaving them "in scope (projected)" as F:5 work units blurs the ratified tranche boundaries and invites tranche drift | AMBIGUOUS — requires redraft clarification |
| Layer-2 invariant engine | **Absent from candidate** | No | Yes — this is the ratified core of ECOS-F:5 (P-01 D-5: "layer-2 invariants + family behaviours"; M-3) | MISSING — must be added |
| Family behaviours (fact status, relationships, collections, lifecycle states, trust, visibility) | **Absent from candidate** | No | Yes — ratified M-3 content | MISSING — must be added |
| Realised-model modification, contracts, fixtures, register content | Explicitly NOT in scope | — | Correct — ECOS-F:4:6 exclusions carry forward | CORRECTLY EXCLUDED |
| Extended repository surfaces (pause-gated) | Explicitly NOT in scope | Correctly deferred to ECOS-F:11/ECOS-F:12 posture | Correct | CORRECTLY EXCLUDED |
| Identity issuance | Explicitly NOT in scope | Correctly deferred (ECOS-F:12 conditional) | Correct | CORRECTLY EXCLUDED |
| Lattice platform binary | Explicitly NOT in scope | Correctly deferred to platform tranches (ECOS-F:10 posture) | Correct | CORRECTLY EXCLUDED |
| Thirteen standing pauses | Explicitly NOT lifted | — | Correct | CORRECTLY EXCLUDED |

## Commission Question

> Does the charter define runtime concerns rather than
> model-realisation concerns?

**Yes** — every included item is runtime or enforcement behaviour
over the realised model; nothing is model-realisation. However, the
charter defines only a **fragment** of the ratified runtime scope:
the semantic-enforcement routes. The ratified tranche purpose
(layer-2 invariant engine and family behaviours) is absent, and the
open-ended "discovery / observation / analytics / evolution runtime
behaviour" clause reaches into tranches the roadmap assigns
elsewhere.

## CE-2 Output

```text
Scope verdict: RUNTIME-ORIENTED — CORRECT IN CHARACTER,
INCOMPLETE AND PARTIALLY AMBIGUOUS IN EXTENT.
In scope: 4 routed items + X-12 — all successor-appropriate,
          none duplicated.
Missing:  ratified core scope (layer-2 engine, family behaviours).
Ambiguous: open-ended runtime-behaviour clause overlapping the
           ratified ECOS-F:6/:7 boundaries.
Exclusions: all six recorded exclusions verified correct.
```

## End Of D-2
