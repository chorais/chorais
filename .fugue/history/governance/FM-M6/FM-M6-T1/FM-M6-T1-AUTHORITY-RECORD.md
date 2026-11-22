# FM-M6-T1
# DECOR Model Conformance
# Authority Record

## Status

Granted Authority — Tranche Opening + Implementation + Closure Pass

## Date

2026-11-19

---

# Authority Grant

The following authority statement was received verbatim in session:

```text
Yes I authorise both Option 1 and OPtion 2 as an independent FM-M6
methodology tranche (not attached to ECOS-F), implement and closure pass
```

Transcription note: reproduced verbatim including original capitalisation
("OPtion 2").

---

# Authorised Scope

## Option 1 — Skill Artefact Amendment

Amend `fugue-tranche-open` so that tranche DECOR generation conforms to
`fugue-governance/decor-model.md` §3 (Design / Extensions / Constraints /
Opportunities / Risks):

1. Phase 5 "Create Tranche DECOR" reworked to emit the five-section
   structure, with the legacy content items mapped into the five lenses.
2. Phase 6 promotion description aligned (DECOR.md five-section
   conformance).
3. The `.fugue/state/tranche-decor.md` artefact template restructured to
   the five-section shape.
4. Explicit loading of `decor-model.md` wired into the skill's Phase 1
   read list (it is a declared consumer in decor-model §1 but never
   loaded the model).
5. Version increment with changelog entry.
6. `fugue-reconcile` validation checklist extended to verify five-section
   DECOR conformance during reconciliation, with version increment and
   changelog entry.

## Option 2 — Active ECOS-F:2 DECOR Mutation

Bring the active ECOS-F:2 tranche DECOR into five-lens conformance via a
dated, append-only DECOR mutation under `decor-model.md` §7:

1. Record the lens mapping of the DECOR's existing sections onto the five
   lenses (no retrospective rewriting of existing sections).
2. Add an explicit Risks section sourced by citation from the ECOS-F:2
   charter §12 risk register (R-1..R-5).
3. Add an explicit Opportunities section recording recognised
   non-mandatory work with sources.
4. Record what changed / why / authority / evidence per §7.
5. Mirror the mutation into the working-state staging copy
   (`.fugue/state/ecos/tranche-decor.md`).
6. Log the mutation event in the ECOS-F:2 tranche session log (append-only).

---

# Explicit Boundaries

This act does NOT authorise:

```text
ECOS-F:2 implementation work units (ECOS-F:2:1+ remain uncommissioned)
Any new contract, ADR, or capability work
Modification of any historical / ratified / archived record
Restructuring of existing ECOS-F:2 DECOR sections (append-only mutation only)
Any lattice repository modification
Pursuit of the FM-M6-CANDIDATE future concern (project scope / themes)
```

Historical tranche DECORs (ECOS-A through ECOS-F:1) remain untouched:
they are reconciled/ratified or archived and are protected per
decor-model §4/§7.

---

# Surfaced Tension — FM-M6-CANDIDATE

A previously recorded future concern exists under the identifier
`FM-M6-CANDIDATE` (Project Scope, Themes and Cross-Cutting Artefacts —
`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`, Status:
FUTURE CONCERN, recorded; do not pursue).

The granting authority has directed the identifier `FM-M6` for this
methodology tranche. Disposition:

- This tranche (FM-M6-T1) is scoped exclusively to DECOR-model
  conformance (Options 1 + 2 above).
- The FM-M6-CANDIDATE future concern is NOT opened, pursued, scheduled,
  or affected by this act. It remains a recorded future concern with its
  own recommended future trigger.
- Future identifier collisions are resolved by citing this record
  (path + locator) as the FM-M6 identifier's authorised first use for
  methodology-change work.

---

# Programme Placement

```text
Programme:  FM-M6 — DECOR Model Conformance (methodology programme)
Branch:     governance
Tranche:    FM-M6-T1 — DECOR Model Conformance
Records:    .fugue/history/governance/FM-M6/FM-M6-T1/
State:      .fugue/state/fm-m6/
Methodology: FM-M2 canonical identifiers apply (FM-M6-T1; work units
            tranche-scoped; milestones tranche-scoped)
```

Per FM-M2 discipline the tranche is referenced with lineage and purpose:
**FM-M6 — DECOR Model Conformance**.

---

## End Of Authority Record
