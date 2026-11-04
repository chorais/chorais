# FM-M5-APPLICATION-01 — Acceptance Validation Report (AP-D3)

> Record type: acceptance validation. Activity: FM-M5-APPLICATION-01.
> Validates AC-1 … AC-7 from M5-D4-implementation-guidance.md §8 against
> the applied methodology. Each check is explicit and evidence-backed.

Status: COMPLETE — 7/7 PASS
Date: 2026-11-03

## AC-1 — No DORMANT → ACTIVE path introduced — **PASS**

Grep across all amended files for DORMANT → ACTIVE-TRANCHE edges returned
three occurrences, all negative assertions of absence:

- `.agents/skills/fugue-governance/SKILL.md:586` — "No direct
  DORMANT → ACTIVE-TRANCHE transition exists." (template restart pathway)
- `.agents/skills/fugue-governance/SKILL.md:821` — closure-time generation
  provision and DORMANT → ACTIVE-TRANCHE edge explicitly excluded (DP-3).
- `.agents/skills/fugue-startup/SKILL.md:218` — "There is no
  DORMANT → ACTIVE-TRANCHE path."

No positive transition definition exists anywhere. DP-3 holds.

## AC-2 — No skill generates dormancy artefacts at closure — **PASS**

DP-4 remains severed. No closure, reconciliation, or assessment skill
contains any generation behaviour for PROGRAMME-DORMANCY-01 or
PROGRAMME-RESTART-01. The only creation path recorded in the methodology is
an explicit authority act consuming the canonical templates (core §9).

## AC-3 — Tranche-open STOPs on live DORMANT marker — **PASS**

`.agents/skills/fugue-tranche-open/SKILL.md` v1.7 §2.0 "Dormancy Check
(FM-M5)": a live DORMANT marker causes STOP before precondition
evaluation; restart requires a restart authority act; the marker line was
added to the Phase 1 read list so the check cannot be skipped.

## AC-4 — Startup reports dormant state from a single record — **PASS**

`.agents/skills/fugue-startup/SKILL.md` v1.2 "Programme Dormancy Check
(FM-M5)": dormant state is reported directly from the
`programme-dormancy.md` record — reason, last decision, unresolved
populations, restart conditions — without replaying programme history;
startup never treats a dormant programme as work-ready or proposes
opening. Absence of the marker means not dormant — never inferred.

## AC-5 — Templates match M5-D2 §3.4 verbatim — **PASS**

Both canonical templates in `.agents/skills/fugue-governance/SKILL.md` §9
(core lines 537–587 and 590–608) diff byte-identical against
M5-D2-lifecycle-extension-draft.md §3.4.2 (source lines 212–262) and
§3.4.3 (source lines 267–285). `diff` result: IDENTICAL for both. Zero
drift.

## AC-6 — No programme transitioned — **PASS**

No file under any programme state domain was modified during application.
FM-M5 remains OPEN · INTER-TRANCHE. Verified by the amendment record
(AP-D2 §2 A-4) and by inspection.

## AC-7 — ADR-GOV remains unchanged — **PASS**

`.fugue/state/adr-gov/` untouched: no dormancy marker exists, state
remains as recorded before application (OPEN · INTER-TRANCHE, per
`active-tranche.md`). ADR-GOV remains evidence only, exactly as required
by IC-2 and M5-D2-6.

## Result

**AC-1 … AC-7: ALL PASS.** The applied methodology satisfies every
acceptance criterion rendered in M5-D4, with no deviation and no
unauthorised addition.