# FM-M5-EVIDENCE-REVIEW-01 — Post-Application Consumption Review

> Record type: post-application evidence review.
> Act: FM-M5-EVIDENCE-REVIEW-01 — Type: Post-Application Evidence Review.
> Status: DETERMINED. Date: 2026-11-03.
> This review evaluates evidence. It modifies no capability, no programme,
> and does not reopen FM-M5 or M5-D3.

## 1. Review Summary

FM-M5's dormancy capability was consumed live for the first time by
ADR-GOV-DORMANCY-01 (2026-11-03), which parked ADR-GOV at
OPEN · DORMANT under PROGRAMME-DORMANCY-01. This review assessed the
consumption across eight objectives (ER-01…ER-08) against fresh evidence:
every adopted element (one state, two transitions, two records, D-1,
DP-2, DP-3, DP-5) held; the single-read queryability goal — FM-M5's
primary design target — was achieved exactly; the registry solved
programme discovery; and the boundary discipline held without exception.

Determination: **CAPABILITY VALIDATED** (§9). FM-M5 is now evidence-
supported across discovery → design → adoption → application →
consumption and may close as COMPLETE rather than ADOPTED BUT UNPROVEN.

## 2. Capability Consumption Assessment (ER-01)

ADR-GOV consumed the capability exactly as adopted and applied:

| Adopted element | Consumption evidence | Verdict |
|---|---|---|
| One state (DORMANT) | Live marker `Status: DORMANT`, `State: OPEN · DORMANT` (`.fugue/state/adr-gov/programme-dormancy.md` L10–11); no other lifecycle state introduced | HELD |
| Transition 1: INTER-TRANCHE → DORMANT | Executed as an explicit authority act (ADR-GOV-DORMANCY-01) after C1–C4 + D-1 verification with locators — no self-executing transition | HELD |
| Transition 2: DORMANT → INTER-TRANCHE | Not exercised (no restart act) — pathway recorded in the marker; restart requires a separate authority act consuming the record | HELD (dormant side) |
| Two records | PROGRAMME-DORMANCY-01 promoted copy (`.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`) verbatim-identical to the live marker (diff: IDENTICAL); no restart record needed yet (episode open) | HELD |
| D-1 prohibition | ADR-GOV verified dormancy-eligible and not retirement-eligible before transition (act record §2 DE-05): no completion determination, no programme-close determination exists anywhere in the ADR-GOV record set (fresh `ls` verification, zero hits) | HELD |
| DP-2 (marker + record combined) | One file answers state and queryability; promoted copy is the durable form | HELD |
| DP-3 (no DORMANT → ACTIVE) | The only DORMANT→ACTIVE occurrences in the corpus remain the three known negative assertions; the act record and marker both record the absent edge | HELD |
| DP-5 (DORMANT ≠ RETIRED) | D-1 applied as the fifth eligibility gate before any action | HELD |

No unauthorised addition occurred: the consumed surface was exactly the
adopted capability as dispositioned by M5-D3 — nothing more.

## 3. Dormancy Record Assessment (ER-02)

The live marker was fresh-read and contains, from that single file, an
answer to every query in FM-M5's primary design goal:

| Question | Marker section | Present |
|---|---|---|
| Where are we up to? | Header (Status/State/Programme/act/date/authority) + Last tranche (ADR-GOV-T4, closed 2026-11-03) | YES |
| Why did we stop? | §Reason for dormancy (corpus sufficient for operational use; 0106 at DG-04; no authorised/planned tranche; parked-not-closed rationale) | YES |
| Can we restart? | §Restart conditions (R1 materially new evidence vs T4-D4 deficit set; R2 authority-directed reopening — both checkable against named recorded artefacts) + §Restart pathway | YES |
| What remains unresolved? | §Unresolved populations (39 ACTIVE questions with per-register counts; IC-A…IC-E with statuses; 0106 at REQUIRE ADDITIONAL EVIDENCE with D11 conditions undischarged; residual risks and irregularities) | YES |
| What governance applies? | §Governance position (0101…0105 ACCEPTED GOVERNANCE, each with its authority-act locator, "Unchanged by this act") | YES |
| What was the last decision? | §Last tranche and last decision (T4-CLOSURE-01 ENACTED; DG-04 rendered in T4-D4) with locators | YES |

All six answers are by-reference (locators into named records), zero
re-recording of programme content (R5 discipline). **The single-read
objective is met exactly as designed.** Structural fidelity: the filled
marker diffs against the canonical template (governance core §9, M5-D2
§3.4.2) as pure placeholder→value substitution — no field omitted, no
field added, no drift.

## 4. Registry Assessment (ER-03)

`.fugue/programmes/INDEX.md` post-consumption state, fresh-verified:

- **State visibility:** five state-grouped sections; one read answers
  which programmes are ACTIVE (none), INTER-TRANCHE (FM-M5, ECOS),
  DORMANT (ADR-GOV), CLOSED (HITL-3, Strategic Review Programme). The
  discovery problem the commission identified is solved.
- **Dormant visibility:** ADR-GOV appears in OPEN · DORMANT with dormancy
  act + date, record type, live-marker and promoted-copy locators, last
  decision before dormancy, authority attribution, and a restart-condition
  reference pointing into the marker (DP-2 pattern held at fleet level:
  registry row for discovery, marker for detail).
- **Authority attribution:** every row cites its act with a locator; the
  dormancy row cites ADR-GOV-DORMANCY-01 and its authorising grant.
- **Operational navigation:** the row→marker hand-off works: the registry
  tells you where to look; the marker answers everything else.
- **Registry behaviour under R-2/R-4:** the dormancy act itself wrote the
  row (correct write point); refresh log records both the act-driven
  transition (refresh 2) and the earlier authority-directed ECOS
  correction (refresh 1).

## 5. Skill Behaviour Assessment (ER-04)

Verified by inspection of the applied skill text against the live marker
and registry (no live skill invocation was executed within this review —
a full startup or tranche-open run is outside review scope; wiring-level
verification is recorded as such):

- **fugue-startup v1.3:** its detection key is a live
  `programme-dormancy.md` with `Status: DORMANT` in the programme's state
  domain — exactly what now exists for ADR-GOV. The marker carries every
  field the skill's reporting behaviour requires (reason, last tranche /
  decision, unresolved populations, restart conditions), so the
  no-replay reporting path is satisfiable from the file as written.
  Inspection verdict: **wiring consistent; expected behaviour satisfiable
  without modification.**
- **fugue-tranche-open v1.8:** the Phase 1 read list includes the dormancy
  marker, and §2.0 STOPs on `Status: DORMANT` before preconditions,
  requiring a restart authority act. A live marker now exists in the
  target domain, so any attempted opening of ADR-GOV will hit the stop
  gate. Inspection verdict: **stop gate armed against the real marker.**
- **fugue-reconcile v1.2:** treats the marker as a recognised expected
  stop cause; ADR-GOV has no ACTIVE tranche marker, so reconciliation
  stops with dormancy as the recorded reason rather than an anomaly.
  Inspection verdict: **consistent.**
- **Registry consults (all three):** each skill's consult note keys on
  `.fugue/programmes/INDEX.md` existing — it does — and each preserves
  state-domain authority. Inspection verdict: **consistent.**

No skill ambiguity surfaced that would change behaviour; no amendment is
recommended by this review.

## 6. Boundary Assessment (ER-05)

Fresh verification that dormancy remained a recording act only:

- **Additive-only state mutation:** the ADR-GOV state domain contains
  exactly one new file (`programme-dormancy.md`, created by the act); all
  seven pre-existing files retain pre-act mtimes (verified by
  `ls -lt`). V-14 held.
- **No programme closure:** no close record, checklist, or retirement
  artefact was created for ADR-GOV; D-1 verification confirmed the
  retirement path was not the one taken and remains unavailable to a
  dormant programme.
- **No governance mutation:** 0101…0105 authority acts untouched and
  locatable (fresh `ls`); the marker consumes them by reference and says
  "Unchanged by this act".
- **No question or concern resolution:** the 39-question population and
  IC-A…IC-E are recorded by reference with unchanged statuses; the act
  record §6 records each non-goal as honoured.
- **ADR-GOV-0106:** disposition unchanged (REQUIRE ADDITIONAL EVIDENCE);
  no evaluation, no successor scope.

## 7. Unexpected Findings (ER-07)

Findings visible only through live consumption, recorded for future
application work — none is a capability defect, none requires action
under this review:

- **UF-1 — Registry seed-derivation gap.** The initial registry seed
  recorded ECOS as NOT OPENED, derived from ECOS's readiness-entry
  evidence rather than its programme-open state; the error was caught by
  authority direction, not by self-check, and corrected under R-4
  (refresh 1). The registry discipline resolved it correctly, but the
  seeding step lacked a "verify each row against the programme's
  programme-open record, not entry/ready evidence" check. **Lesson for
  future seeding/refresh work:** a row-derivation checklist belongs in
  the seeding procedure, not just in the contradiction rule.
- **UF-2 — Dual Priority-1 markers in one domain.** A dormant programme's
  state domain now holds both a CLOSED `active-tranche.md` (whose header,
  written at T4 closure, still says "ADR-GOV is OPEN / INTER-TRANCHE")
  and the live `programme-dormancy.md`. The two coexist correctly — the
  tranche marker is closed history and the dormancy marker is programme-
  level state — but an operator reading only the older marker's header
  could momentarily mis-read programme state. The registry's dormancy row
  mitigates this by pointing at the live marker. **Lesson:** future
  dormancy acts could note the supersession relationship explicitly in
  the marker's reason or a preamble line; not adopted here (no capability
  change permitted).
- **UF-3 — Prose state-notes age faster than markers.** FM-M5's own
  working-state note "next expected consumer: a separate ADR-GOV dormancy
  authority act" is now stale post-consumption. Working-state prose ages;
  the marker + registry model does not. Reinforces DP-2.
- **UF-4 — Placement heterogeneity.** ECOS's root-level working state
  required a placement note in its registry row for discovery to be
  accurate. Programmes with non-standard placements need that note; the
  registry carried it, but nothing in the discipline yet *requires*
  noting non-standard placement. Minor; record for future registry work.
- **UF-5 — Positive finding.** The canonical template filled with zero
  structural drift, and the promoted copy verified verbatim-identical —
  the "templates verbatim, no drift" discipline (A-3) survived its first
  live consumer without any temptation to embellish.

## 8. Closure Readiness Assessment (ER-08)

FM-M5's evidence chain is now complete at every stage:

| Stage | Evidence | Status |
|---|---|---|
| Discovery | M5-D1 — genuine lifecycle gap identified (evidence register E1–E14) | EVIDENCED |
| Design | M5-D2 — minimal extension drafted, DP-1…DP-6 | EVIDENCED |
| Adoption | M5-D3 — AO-02 PARTIALLY ADOPT, exactly one outcome | EVIDENCED |
| Application | FM-M5-APPLICATION-01 (AC-1…AC-7 PASS), FM-M5-APPLICATION-02 (AC-1…AC-7 PASS) | EVIDENCED |
| Consumption | ADR-GOV-DORMANCY-01 — first live consumer; C1–C4 + D-1 verified; capability performed as adopted (§§2–6 of this review) | EVIDENCED |

The capability is no longer ADOPTED BUT UNPROVEN: it has been consumed by
a real programme, under a real authority act, with every adopted element
behaving as designed, and with its consumption recorded in the consumer's
own programme records. FM-M5 is supported by evidence across the full
lifecycle and may close as **COMPLETE** through its own closure
machinery when the programme authority elects to run it.

## 9. Evidence Review Determination

Exactly one determination is rendered:

**CAPABILITY VALIDATED**

Basis:

1. The adopted capability was consumed exactly as dispositioned — one
   state, two transitions, two records, D-1, DP-2, DP-3, DP-5 all held
   under live consumption (§2).
2. The primary design goal — single-read queryability — was met exactly:
   the live marker answers all six operator questions from one file, by
   reference, with zero template drift (§3).
3. The registry solves programme discovery, including dormant visibility
   and authority attribution, with correct write-point behaviour (§4).
4. All three amended skills are wired consistently against the real
   marker and registry; expected behaviour is satisfiable without
   modification (§5).
5. Boundary discipline held: dormancy was a recording act only, with
   additive-only state mutation and zero population change (§6).
6. Five consumption-only findings are recorded (§7) — all informational,
   none capability-defective; they constitute carry-forward material for
   future application work, not redesign pressure.

This determination modifies no capability, modifies no programme, creates
no new lifecycle state, and does not reopen M5-D3. Unexpected findings
UF-1…UF-5 transfer to FM-M5's carry-forward population for disposition at
programme closure.

**FM-M5 capability status: ADOPTED · APPLIED · VALIDATED BY CONSUMPTION.**

End of FM-M5-EVIDENCE-REVIEW-01.