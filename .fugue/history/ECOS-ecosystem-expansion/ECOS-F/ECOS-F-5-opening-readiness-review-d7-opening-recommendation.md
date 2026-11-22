# ECOS-F:5 Opening Readiness Review — D-7
# Opening Recommendation (OR-9)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:5 Opening
Readiness Review commission. Read-only: no tranche opened, no
architecture invented, no pause lifted. Evidence-backed only.

---

## Recommendation

```text
OUTCOME B — READY WITH CONDITIONS
```

ECOS-F is ready to enter Tranche 5 subject to four conditions, each
of which is a **charter-evaluation work item**, not an execution
defect. This recommendation opens nothing: it informs the Authority's
ECOS-F:5 charter evaluation and opening determination, which remain
separate authority acts.

## Conditions

### C-1 — Define the F:5 milestone/certification boundary

The candidate ECOS-F:5 charter (DRAFT) defines no milestone or
certification boundary. M-3 (Semantics executable) exists in the
ratified roadmap, but no CP-2-equivalent certification boundary is
recorded in any programme artefact. ECOS-F:4 operated under CP-1
fixed at charter approval; F:5 currently has nothing equivalent.

*Evidence:* candidate charter DRAFT status; absence of any recorded
F:5 certification boundary in programme records; ECOS-F:4 precedent
(CP-1 bound at charter approval; P-CON boundaries).

*Requirement:* the charter evaluation must fix the M-3 relationship
and a certification boundary before opening, or the Authority must
explicitly record that none is required.

### C-2 — Incorporate the routed semantic-enforcement obligations

The semantic-enforcement family has been routed to ECOS-F:5 by
accepted authority acts twice: OBS-4:3-C and OBS-4:4-C
(Sequence-of-ClosedEnumValue membership), and TemporalInstant
bare-shape enforcement, each "CARRIED FORWARD TO ECOS-F:5" or
routed at acceptance. OBS-V-01-D (ghost-identifier admission
boundary, designed per ADR-0140 D-5) is recorded as an F:5 awareness
input.

*Evidence:* D-2 §SI-1 and §SI-2; D-3 deferred-work assessment (all
four items belong in F:5, do not affect F:4 closure, and require
charter treatment); the ECOS-F:4 charter exclusion citing
"ECOS-F:5; WBS gate G-7; ADR-0140 D-5".

*Requirement:* the charter must treat these as explicit commissioned
scope or design-decision inputs — not silently inherited.

### C-3 — Disposition X-12 Estate Policy Pack

The charter-approval act (OG-4) determined "X-12 shall be deferred to
ECOS-F:5 Behaviour & Invariants" with a recorded destination and an
explicit dependency. That destination is the F:5 opening review and
charter evaluation — now.

*Evidence:* OG-4 determination (~L125-147); D-2 §SI-5.

*Requirement:* X-12 must be affirmatively dispositioned at charter
evaluation: accepted into F:5 scope, re-deferred with a new recorded
destination, or declined by authority act.

### C-4 — Review the untyped-reference and graph-separation surfaces (advisory)

OBS-V-01-B (9 `RecordReference`/`RecordReferenceSet` fields with no
`typed_targets` — runtime accepts any target class) and OBS-V-01-A
(4-component typed-reference graph; FB bridge classes connect only
via untyped Identifier-bearing references) materially define the
runtime governance and traversal scope the candidate charter implies.
Both are governance-owned (Derivation Authority Review / Derivation
Authority Review destination), not F:5 execution items.

*Evidence:* V-01 observations; D-2 §SI-3; D-5 OR-6 caveats.

*Requirement:* advisory — review before or during charter evaluation
so the semantic-governance scope is knowingly set. Non-blocking.

---

## Why Outcome B, Not A or C

- **Not A (READY TO OPEN):** conditions C-1 and C-3 have recorded
  destinations that are due *at* the opening review; opening without
  discharging them would orphan recorded authority determinations.
- **Not C (NOT READY):** no condition is an execution defect or a
  missing substrate; every prerequisite for runtime work is
  evidenced (D-5 OR-6); closure is verified (D-1); all routed
  obligations are correctly placed (D-2/D-3); no pause blocks
  opening (D-4); no architectural conflict exists (D-5 OR-7); no
  remaining risk is closure-blocking (D-6).

## OR-9 Output

```text
OUTCOME B — READY WITH CONDITIONS
Conditions: C-1, C-2, C-3 (binding on charter evaluation),
            C-4 (advisory)
Every condition explicitly evidenced above.
```

## End Of D-7
