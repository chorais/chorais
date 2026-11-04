# FM-M5-APPLICATION-02 — Application Determination (AP-D4)

> Record type: application determination. Activity: FM-M5-APPLICATION-02.
> Exactly one outcome is rendered.

Status: DETERMINED
Date: 2026-11-03

## Determination

**APPLIED**

## Basis

- The programme registry surface is established exactly as commissioned:
  `.fugue/programmes/` is the canonical discovery surface (AO-01), with a
  single `INDEX.md` as the determined minimum artefact set (AP-D1 §2),
  state-grouped rows carrying every commission-required field by reference.
- All acceptance criteria AC-1 … AC-7 PASS (AP-D3).
- All commission constraints held: no programme relocated (C-01); dormancy
  semantics untouched (C-02); no new lifecycle states, dormancy or restart
  rules (C-03); registry consumes and never supersedes programme state
  (C-04).
- Authority visibility is solved by attribution-by-act (AO-03), preserving
  the FM-M5 non-goal against people-ownership structures.
- Skill alignment complete (AO-04): governance core v1.7 (foundation),
  startup v1.3, tranche-open v1.8, reconcile v1.2 — core applied first,
  all consults read-only, contradiction rule uniform (state domain wins).
- Registry integrity recorded in registry discipline R-1…R-6 and
  mirrored in the governance core (AO-05): programme state domains remain
  the only authoritative programme state; the registry is derived
  discovery state.

## Scope Note

Project-local application only, per the standing direction; global skill
promotion remains a separate later authority act. The registry itself is a
repository artefact (`.fugue/programmes/`), not a skill, so no
global/project divergence arises from this application beyond the existing
skill-version divergence recorded in APPLICATION-01 AP-D1 §4.

## Governance Effect

- Programme discovery capability: **ESTABLISHED / APPLIED**
  (project-local).
- No governance created, modified, or ratified by this activity; the
  registry creates no authority and supersedes nothing.
- No lifecycle state, transition, dormancy rule or restart rule added.
- No programme state changed — every programme stands exactly where it
  stood before this activity. ADR-GOV: OPEN · INTER-TRANCHE, unchanged.
- FM-M5 capability remains ADOPTED / APPLIED (unchanged by this
  amendment); this activity extends the applied surface with discovery,
  per the authorised commission.

## Result

FM-M5-APPLICATION-02: **APPLIED**

A future operator — human or agent — can now answer *what programmes
exist, which are active, which are dormant, what the current tranche is,
who parked them, and what their last decision was* from a single registry
read at `.fugue/programmes/INDEX.md`, then resolve per-programme detail
from authoritative state domains as before.