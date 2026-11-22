# ECOS-F:5 Charter Evaluation — D-5
# Deliverability Assessment (CE-5)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Technical Feasibility

| Factor | Evidence | Verdict |
|---|---|---|
| Semantic substrate | Layer-1 is structural only by design (ADR-0140 D-5); layer-2 does not exist yet — it must be built, but the realised model supplies every surface it needs: 42 classes, 426 fields, 259 invariants recorded in the register | FEASIBLE — greenfield within a certified substrate |
| Recorded-semantics availability | 259 registered invariants already reconcile with executable artefacts; making recorded semantics *execute* is an engine problem, not a derivation problem | FEASIBLE |
| Regression protection | CP-1 battery, regeneration byte-stability, provider equivalence and SD-1 restart are all re-runnable estates; the candidate's exit condition correctly re-anchors on them | FEASIBLE |
| Typing of runtime work | Runtime code is separate from generated model code; regeneration gates hold provided the generator is not modified — a boundary the charter must state | FEASIBLE with a recorded constraint |
| Indirect-coverage exposure | `internal/contract/gen` and `internal/store` carry no direct unit tests (OBS-V-01-F); any F:5 work touching those surfaces inherits that residual risk | FEASIBLE — disclosed posture, worth a charter note |

## Tranche Structure Viability

The ratified programme definition already rates ECOS-F:5 as
complexity **L** with a defined acceptance boundary ("Layer-2 engine
operational; per-family behaviour suites PASS; all structural gates
hold") and a defined dependency ("ECOS-F:4" — satisfied). The
structure is viable. **The candidate charter itself contains no
work-unit structure** — no commissioned units, no ordering, no
per-unit acceptance boundaries — so viability currently rests on the
ratified roadmap rather than on the candidate text.

## Dependency Ordering

```text
ECOS-F:4 (closed) ──► [G-7 posture amendment — MISSING precondition]
                   ──► ECOS-F:5 behaviour work ──► M-3
                   ──► CP-1 battery re-execution + byte-stability
                       + closing inspection (candidate exit)
ECOS-F:5 ──► ECOS-F:6 (Discovery & Query, deps ECOS-F:4 + ECOS-F:5)
ECOS-F:5 ──► ECOS-F:7 (Knowledge Execution, deps ECOS-F:5 + ECOS-F:6;
                       G-3 record-status grant to be discharged by
                       F:5/F:6 execution at latest — RK-2)
ECOS-F:5 ──► ECOS-F:8 (deps ECOS-F:6 + ECOS-F:7; G-4 precondition)
```

Ordering is sound: nothing in F:5 scope requires ECOS-F:6+ output.
The G-7 amendment must precede behaviour work (P-01 sequencing
note 2) — the candidate does not sequence it. RK-2 also records that
the G-3 record-status grant should be discharged no later than
F:5/F:6 execution; the redraft should acknowledge that deadline even
though G-3 gates F:7 work.

## Implementation Sequencing

The ratified scope decomposes naturally: (1) G-7 posture amendment;
(2) layer-2 invariant engine over the recorded invariant corpus;
(3) family behaviours (fact status, relationships, collections,
lifecycle states, trust, visibility) in register dependency order;
(4) routed semantic-enforcement items (OBS-4:3-C, OBS-4:4-C,
TemporalInstant) absorbed into the engine; (5) structural gates
re-run (CP-1 battery, regeneration, equivalence, SD-1, closing
inspection). The candidate contains none of this sequencing.

## Commission Question

> Could the charter realistically be executed under ECOS governance?

**The tranche could; the charter as drafted could not.** The
underlying capability is feasible and the ratified structure is
viable, but the candidate text lacks the work-unit structure,
sequencing and preconditions a charter must carry to be executed
under serial commissioning. This is a drafting deficiency, not a
feasibility deficiency — ECOS-F:4 followed the same path (draft
projection → charter revision package → approved charter).

## CE-5 Output

```text
Technical feasibility:    FEASIBLE
Tranche structure:        VIABLE (per ratified definition)
Dependency ordering:      SOUND — one missing precondition (G-7)
Implementation sequencing: NOT PRESENT in candidate text
Overall:                  Deliverable after redraft; not
                          executable as written
```

## End Of D-5
