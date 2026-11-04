# FM-M5-APPLICATION-02 — Application Assessment (AP-D1)

> Record type: application assessment. Activity: FM-M5-APPLICATION-02
> (Application Amendment, authorised commission).
> This record assesses the discovery problem and the applied solution. It
> creates no governance, transitions no programme, and alters no dormancy
> semantics.

Status: COMPLETE
Date: 2026-11-03
Activity: FM-M5-APPLICATION-02
Assessment: AP-D1 (current versus amended state; design determination)

## 1. Problem Statement (confirmed)

FM-M5-APPLICATION-01 solved **programme state queryability** (one record
answers "what were we doing?" for a single programme). It did not solve
**programme discovery**: as programme count grows, answering "which
programmes are active / inter-tranche / dormant, and who parked them?"
requires scanning each programme's state domain individually.

Verified against the current corpus: four state domains exist under
`.fugue/state/` (adr-gov, ecos-readiness, fm-29-validation, fm-m5) plus
ECOS-legacy root state; none of the discovery questions above is answerable
from a single location today. No dormancy markers exist anywhere (verified
fresh).

## 2. Design Determination — Registry Structure (AO-01)

The commission proposed `INDEX.md` + four per-state files (`ACTIVE.md`,
`INTER-TRANCHE.md`, `DORMANT.md`, `CLOSED.md`) "or equivalent structure
supported by evidence", and directed (AO-01) determination of the minimum
required artefacts.

**Determined: a single `INDEX.md`** organised into state-grouped sections
(OPEN · ACTIVE-TRANCHE / OPEN · INTER-TRANCHE / OPEN · DORMANT /
CLOSED · RETIRED / NOT OPENED), with the registry discipline embedded as a
header block. Rationale:

- **AC-01 literally requires one-read.** A single file answers every
  discovery question in one read; the five-file split needs up to five
  reads for a full picture.
- **One write point per transition.** Under the split structure, every
  lifecycle transition moves a row between files — five write points, five
  drift opportunities, five files to keep consistent. A single file has
  one write point and one integrity check (registry discipline R-2/R-4).
- **Scale evidence.** The current tracked population is 5 programmes. At
  this scale no evidence supports per-state file partitioning; the
  structure can be revisited by a future amendment if the registry grows
  enough that a single file stops being one-read in practice.
- **DP-2 alignment.** The adopted capability's strongest design decision
  was "one read → one answer". The registry applies the same principle at
  programme-fleet level.

Per-state rows carry exactly the commission's required fields, by
reference: Programme, State (via section), Current tranche, Last decision,
Authority (act + locator), Dormancy status / restart-condition reference.

## 3. Authority Visibility Determination (AO-03)

Attribution is **by act, not by person**: the corpus deliberately tracks no
people-ownership structures (FM-M5 explicit non-goal, preserved). Each row
cites the authority act (closure act, dormancy act, readiness acceptance,
etc.) which itself names its granting authority (e.g. Tech Lead directives).
This satisfies AC-04 without introducing an ownership construct that FM-M5
explicitly excluded.

## 4. Authority-Relationship Determination (AO-05, C-04)

Recorded in the registry discipline (INDEX.md R-1…R-6) and in the
governance core §9:

- **Programme state domains remain the only authoritative programme
  state.** The registry is derived discovery state, consuming them by
  reference (path + locator).
- **Contradiction rule:** state domain wins, always. Discrepancies are
  reported and a registry refresh is proposed — never silently
  self-healed, never registry-over-observed-state.
- **Write points:** rows are written only by the act that changes
  programme state (programme open, tranche open, closure act, dormancy
  act, restart act), as additive edits. Skills are read-only against the
  registry.
- **Dual-authority prevention:** the registry creates no authority, grants
  nothing, supersedes nothing, and introduces no lifecycle states,
  transitions, or dormancy/restart rules (C-03).

## 5. Registry Seed (verified against state domains, 2026-11-03)

| Programme | Seeded state | Key locator |
|---|---|---|
| ADR-GOV | OPEN · INTER-TRANCHE (T4 CLOSED; DG-04; 0106 REQUIRE ADDITIONAL EVIDENCE) | `.fugue/state/adr-gov/active-tranche.md`; `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md` |
| FM-M5 | OPEN · INTER-TRANCHE (M5-T1 CLOSED; capability ADOPTED/APPLIED) | `.fugue/state/fm-m5/active-tranche.md`; `.fugue/history/governance/FM-M5/M5-T1/M5-T1-CLOSURE-01.md` |
| HITL-3 | CLOSED · RETIRED (2026-10-14; successor ECOS authorised) | `.fugue/state/programme-close-report.md` |
| Strategic Review Programme | CLOSED (historical evidence) | `.fugue/history/governance/strategic-review-programme/INDEX.md` |
| ECOS | NOT OPENED (readiness exercised: CONDITIONALLY_READY accepted 2026-10-15) | `.fugue/state/ecos-readiness/ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` |

Adjacent non-programme working-state domains (ecos-readiness,
fm-29-validation) are listed in a discovery-completeness note, not as
programmes. Dormancy section seeded empty (no markers exist — verified).

## 6. Application Questions

- Registry establishes `.fugue/programmes/` as the discovery surface? —
  YES (AO-01), single INDEX.md per §2.
- State visibility without scanning domains? — YES (AO-02, AC-01…AC-03):
  state sections cover ACTIVE / INTER-TRANCHE / DORMANT / CLOSED plus NOT
  OPENED.
- Authority attribution visible? — YES (AO-03, AC-04), by act.
- Skills consume the registry? — YES (AO-04, AC-07): all four project-local
  skills amended to consult; state domains remain authoritative.
- Registry integrity? — YES (AO-05): derived-not-authoritative recorded in
  registry discipline + governance core; dual-authority prevented (C-04).
- Dormancy semantics altered? — NO (C-02, AC-06): no dormancy rule, record
  type, template, transition or marker behaviour touched.
- Any programme relocated? — NO (C-01, AC-05): `.fugue/state/<programme>/`
  placements unchanged; domains verified untouched.

## 7. Conclusion

The discovery gap is real and now closed by a minimal, derived, by-reference
registry surface. Determination rendered separately (AP-D4).

## 8. Registry Refresh Addendum (2026-11-03, post-filing correction)

Authority direction identified an error in the §5 seed: ECOS was recorded
as "NOT OPENED". Fresh verification against the state domain (R-4: the
state domain wins) confirms ECOS **is opened**:

- Programme open executed 2026-10-15 — ECOS-ecosystem-expansion
  (`.fugue/state/programme-open-report.md`), consuming the accepted
  readiness determination (§5's cited locator was ECOS's entry evidence,
  not its current state).
- Tranches ECOS-A…ECOS-D all CLOSED (ECOS-D ratified AD-ECOS-D-R1 and
  closed AD-ECOS-D-CLOSE-REVIEW-01, 2026-10-22); ECOS-E…I NOT OPENED;
  no active-tranche marker exists at the `.fugue/state/` root.
- Recorded state: **OPEN · INTER-TRANCHE**, inter-tranche reference
  `.fugue/state/prior-tranche.md` (ECOS-D).
- Root-level working state reclassified: the `.fugue/state/` root files
  are ECOS's live programme working state (pre-programme-local placement),
  not a legacy area.

`programmes/INDEX.md` refreshed accordingly (ECOS row moved to
OPEN · INTER-TRANCHE; adjacent-domains note corrected; refresh-log entry
added). The originally filed §5 table above is retained as written — it is
the evidence of what was recorded at filing time; this addendum is the
correction of record.