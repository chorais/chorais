# Closure Record — DEMO-AL:1 Surface Alignment

**Record class:** Programme record — closure output (fugue-tranche-closure Phase 10)
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Closed:** 2026-11-24
**Closure authority:** AD-DEMO-AL1-CLOSURE-01 (recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL1-CLOSURE-01.md`; session-log §42)

---

## Closure Authority

Closure authority was granted by **AD-DEMO-AL1-CLOSURE-01**, issued 2026-11-24,
status EFFECTUAL UPON ISSUE. The determination assessed readiness, recorded findings
F-1..F-8, determined "DEMO-AL:1 has achieved its mandated objectives" and
"CLOSURE READY", closed the tranche, and simultaneously opened the successor
(DEMO-AL:2) under FM-M7 compression. Authority basis cited by the determination:
WS-1 and WS-3 closure records, AD-P6-CLOSE-01, AD-P7-PHASE4-COMPOSITE-01, the
P7 Phase-4 completion bundle, and the FM-M7 Fugue-Fast methodology.

## Closure Readiness

All mandatory inputs of the tranche-closure-input-contract v1.0 existed at closure
execution:

| Tier | Input | Location |
|---|---|---|
| 1 Authority | active-tranche.md, tranche-open-report.md, DECOR.md, session-log.md | `state/` (preserved), tranche records |
| 2 Intent | initial-decor.md, tranche-decor.md, DECOR.md, TIER-2 charter references | `state/` (preserved) |
| 3 Lifecycle | session-log §1–§43, work-unit/process records | tranche records + `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/` |
| 4 Outcome | validation corpus, contractual deliverables | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/` (38 artefacts) |
| 5 Reconciliation | reconciliation-report.md | this directory |
| 6 Ratification | ratification-record.md | this directory |
| 7 Capability | DEMO-AL1-CAPABILITY-ASSESSMENT.md | this directory |
| 8 State | startup-report.md, initial-decor.md, active-tranche.md, tranche-decor.md, tranche-map.md, tranche-open-report.md, tranche-reconcile-report.md | `state/` (preserved verbatim) |
| 9 Programme | session-log, DECOR, evidence corpus, reconciliation, ratification, capability, closure-record | this directory |

All ten required closure questions are answerable from this package (answered
throughout this record). One flagged item (C9 destination confirmation) travels to
the successor; it is a recorded residual, not a closure gap.

## Historical Context

**Original environment.** DEMO-ALIGNMENT was opened on 2026-11-23–24 as the
successor programme to ALPHA-DEMO (ALPHA-03 closure). The repository carried the
2026-11-23 surface investigation findings: dual operator HTTP surfaces with
divergent security postures; sutarti unauthenticated with open shutdown and
cluster-proxy endpoints; a chorais-web surface mounting fabricated values
(hardcoded confidence 0.95, placeholder trace ids); ~7,700 LOC dead in
`chorais/web`; triplicated CSRF / triple session-fingerprint / dual-RBAC strategies
(~117 call sites); unmounted certification endpoints returning fabricated success;
broken Docker entrypoint; RBAC vocabulary drift across three families. CAND-0146
(Operator Surface Consolidation into Sutarti) was drafted with quality review PASS
(45/50, DR-01 PASS, zero anti-patterns) but not promoted.

**Preceding tranche:** none — first operational tranche of the programme.

**Governance state at open:** programme charter + map + tranche map established;
debt register §A/§B/§C seeded; standing pauses B1–B9 unlifted; AD-DA-01
pre-promotion execution authority and AD-DA-02 baseline freeze governed all work.

## Original Intent

Why: ALPHA-DEMO's demonstration surface was untruthful — fabricated values,
unauthenticated operator paths, and duplicated authority mechanisms made the
demonstrated system diverge from the system that existed. What problems motivated
it: the debt register §C findings and the CAND-0146 analysis. What outcomes were
expected: single operator origin, authentication and authorisation alignment,
fabrication elimination, burn-in validation, retirement readiness. What success
looked like: "every operator-facing capability is served through the consolidated
surface, and every mounted value is traceable to Runtime, Governance, or Evidence —
or explicitly declared Unknown", with the structural success form "the architecture
no longer enables fabrication".

## Authority Narrative

Authority shaped every phase of execution:

- **AD-DA-01** (pre-promotion execution) authorised implementation, validation,
  integration, burn-in, and evidence — and explicitly withheld ADR
  acceptance/ratification/promotion. CAND-0146 remained DRAFT throughout; this
  boundary was never crossed, including at closure ("this closure act shall not be
  construed as ADR promotion").
- **AD-DA-02** (baseline freeze, via ruling DA-R1) admitted work only in six
  categories — Truthfulness Correction, Alignment Correction, Readiness
  Improvement, Defect Remediation, Evidence Generation, Governance Preservation —
  with priority Truthfulness > Governance > Evidence > Readiness > Convenience.
- **DA-R2** (mandatory consolidation sequence) ordered Add → Validate → Burn-In →
  Retire; no deletion-first event occurred in the entire tranche.
- Work-stream determinations (WS-1, WS-3, P6, P7 chain) supplied scope, rulings
  (deny-by-default; permission classification; 117 call sites → P7; D-A..D-H
  matrix; R-1..R-11; composite Phase-4 scope and PH4-AC-1..8), and one refinement
  direction mid-Phase-4: **archive-in-full** — reinstate deleted estate files
  under `archive/DEMO-ALIGNMENT` within their existing directory paths so
  reinstatement without context loss remains possible ("aligning for the demo
  should not make the system appear cleaner not functionally weaker").
- **FM-M7 compression** consolidated authority where additional determination
  loops would not improve assurance (composite execution act; delegated completion;
  combined closure/opening act). Used deliberately by authority; recorded at each
  use.
- **What authority did not exist:** ADR promotion; new capability development;
  platform expansion; shared-library relocation (D-B condition 1); OAuth
  port-to-origin (D-A); pause lifts (B1–B9). Absence of authority is recorded as
  boundary, not failure.
- **Standing pauses:** B1–B9 carried unlifted throughout (A1 grant); none blocked
  the tranche; ADR-RX-01 remained active.

## Lifecycle Summary

```text
OPENED      2026-11-24 (A2 grant; AD-DA-03 topology; TIER-2 charter provenance;
            DECOR-DEMO-AL:1 activated; confidence at open: 50 MEDIUM)
WS-1        authorised §6 → implemented §7 → burn-in 24/24 §8 → directive §9 →
            draft §10 → closure determination §11 (6/6 AC MET)
WS-3        guidance §12 → implemented §13 → walkthrough §14 → burn-in directive
            §15 → burn-in 20/20 §16 → closure direction §17 → draft + migration
            inventory §18 → closure determination §19 (7/7 AC MET)
P6          determination §21 → implementation §22 → burn-in 19/19 §23 → draft §24
            → authority brief §25 → AC-6 walkthrough §26 → receipt §27 → closure
            determination §28–29 (6/6 AC MET; CLOSED & ARCHIVED)
P7          commission §30 → proposal §31 → review D-A..D-H §32 → phases 1–3 §33
            → WP-7 commission §34 → assessment §35 → WP-7 review R-1..R-11 §36 →
            execution instrument §37 → composite determination §38 → Stage 4A
            close-out + archive refinement §39 → test disposition + final suite
            §40 → completion bundle §41
CLOSURE     determination received §42 → reconciliation §43 → closure execution
            (this record)
```

## Execution Summary

**Major implementation outcomes.** Governed security estate at the operator origin
(AuthMiddleware, `/auth` router, CSRF, sessions, tightened CORS, credential
materialisation, fingerprint binding — with one implementation-time fingerprint
defect found by test and remediated under AD-DA-02); unified config-driven security
policy module with self-description endpoint; unified session-derived RBAC with
RoleManager + `~/.chorais/roles.yaml` backend and permission-vocabulary map;
deny-by-default enforcement with structured 403 denials; truthful-unknown surface
convention with truthful 404; registry-derived plugin catalogue (0 runtime plugins,
no synthetic metadata); OAuth front-end coherence correction (UI advertising
removed; backend preserved per D-A); `/api/registry/local` re-expressed as
structured `not_implemented` (D-D); Phase-4 retirement cutover (distribute
execution estate, simulator estate, duplicate surfaces, orphan endpoint estates)
with archive-in-full preservation; registry row addition and storage-defect repair.

**Major validation outcomes.** Burn-in chain: WS-1 24/24 (real uvicorn origin, real
HTTP+WS handshakes), WS-3 20/20 (primary + negative Test Role Configuration
origin), P6 19/19, per-stage Phase-4 burn-ins, P7 Phase-2 harness 3/3, unit
regressions (1273; x146 suite 82/82 at WS-1), final full suite 18580 passed /
91 pre-existing failures classified estate-coupled and archived with their estates
(§40). Manual operator walkthroughs recorded at §14 (WS-1 operational confidence)
and §26 (P6-AC-6).

**Major discoveries.** Harness defects disclosed and repaired (WS-3 §16; P7 Phase 2
§33) — classified harness-not-platform each time; registry storage corruption
discovered and repaired content-preserving with script preserved; fingerprint
binding defect found by test; theAuthenticated ≠ Authorised distinction proven
negatively (AC-7); the orphan estate assessed as incomplete capability domains
rather than pure redundancy (P7-WP-7), reversing a would-have-been wholesale
retirement into DEFER/ARCHIVE/COMPLETE-AND-INTEGRATE dispositions.

**Decisions recorded:** see ratification-record.md chain (twelve authority acts).

## Reconciliation Summary

Reconciliation (session-log §43; `reconciliation-report.md`) found 22 RECORDED /
1 PARTIAL-RECORDED / 0 UNRECORDED / 0 UNDECLARED / 5 DEFERRED, zero contradictions,
zero unexplained residuals. The single partial — C9 Docker entrypoint remediation —
is disclosed with its defect still observable on the retired `docker/web`
deployment vehicle; its remainder is routed (flagged for authority confirmation).
Confidence 45 (LOW band, arithmetic in report §12; depressed solely by the
disclosed exception under coarse per-category signal design; decoupling rule
applies). This closure consumes those findings without modification.

## Capability Summary

Full table in `DEMO-AL1-CAPABILITY-ASSESSMENT.md`. Summary:

- **Operational (demonstration context):** authentication plane; unified security
  policy module; unified session-derived authorisation layer; single operator
  origin.
- **Demonstrated:** security-policy observability; deny-by-default negative
  authorisation; truthful-unknown convention; retirement/archival machinery;
  Presence OAuth-coherence.
- **Recorded (governance):** registry governance.
- **Planned:** D2–D6 recovery (DEMO-AL:4); D7 governance & provenance (DPI-WP-1);
  C11 narrative truthfulness (DEMO-AL:2).
- **Retired / not achieved:** distributed execution estate (D1); simulator-fed
  certification (D8) — both never Demonstrated and containing fabricated patterns.
- **Not functional (recorded residual):** `docker/web` deployment vehicle (C9).
- **Production proven: none** — no claim made or permitted.

No capability was silently promoted; every claim cites its evidence.

## Strategic Outcome

**Authorised objective: YES.** The tranche was authorised to deliver single
operator origin, surface consolidation, authentication alignment, authorisation
alignment, fabrication elimination, burn-in validation, and retirement readiness —
all seven are evidenced (exit expectations RECORDED; reconciliation verdict
COMPLETE; closure determination F-1..F-8).

**Programme vision: PARTIAL — by design.** The programme vision (truthful,
governed, demonstrable platform across O-1..O-7 and CC-1..CC-7) is deliberately
unfinished: DEMO-AL:2 (narrative), AL:3 (runtime pathways), AL:4 (capability
recovery), AL:5 (demonstration validation), DPI-WP-1, and CAND-0146 promotion all
remain. DEMO-AL:1 delivered the foundation it was mandated to deliver; the vision
advances through the recorded successor chain.

The distinction is recorded because the tranche's own framing demanded it: success
was structural ("the architecture no longer enables fabrication"), and that
structure now exists — the demonstration can no longer fabricate on the operator
origin even if someone later wishes it could.

## Deferred Work

See `SUCCESSOR_INPUTS.md` (12 items). Headline dispositions: D2–D6 → DEMO-AL:4
(binding preconditions); D7 → DPI-WP-1; C11 → DEMO-AL:2; C9 remainder → flagged
for authority confirmation (DEMO-AL:4 intake review proposed); C10 topology half →
DEMO-AL:4; C12 → external CAND-0146 promotion; §A A1–A3 → unchanged external
destinations; envelope/caller_roles unit + orphan skin → DEMO-AL:4 intake.

## Successor Inputs

`SUCCESSOR_INPUTS.md` (authoritative successor derivation) and
`SUCCESSOR_TRANCHE_CHARTER.md` (Status DRAFT; Authority NOT APPROVED). The
successor's opening authority already exists (AD-DEMO-AL1-CLOSURE-01 §7); the
charter is planning evidence only.

## Standing Pauses

B1–B9 carried forward unlifted (A1 grant; never lifted during the tranche):
ADR-RX-01; post-closure cluster execution/activation + unfencing; O-R10
consensus-before-arbitration; DP-7 provider-validation claim boundary; XM8 freeze
discipline; HITL-3 reference corpus sentinels; protected areas (`docs/adr/`,
`docs/design/`, `docs/architecture/` approval-required; `archive/` always
protected); thirteen ECOS-F standing pauses + Lattice DF-B/DF-C uncommissioned;
AP-6 additive baseline discipline. B7's protected-area list additionally recorded
`chorais/web/static` (served assets) and `presence/` wire contract as protected
during Phase-4 execution (PH4-AC-6 byte-identical requirement).

## Lessons Preserved

1. **Archive-in-full beats deletion.** The mid-Phase-4 refinement (§38–§39) —
   reinstate deleted estate files under `archive/DEMO-ALIGNMENT` in their original
   directory paths — preserved reinstatibility and development context. Retirement
   must not make the system appear cleaner while becoming functionally weaker.
2. **Estate-coupled tests retire with their estates.** §40 classified 91
   pre-existing failures as estate-coupled and archived the failing tests with the
   archived estates, preserving a green authoritative suite without discarding the
   tests' future value.
3. **Negative evidence is first-class.** WS3-AC-7 (authenticated ≠ authorised)
   proved a property no positive test could.
4. **Harness defects get recorded, not absorbed.** Every burn-in harness failure
   was disclosed and classified; endpoint behaviour was never adjusted to make a
   harness pass.
5. **Unreferenced code is not valueless.** P7-WP-7's authority question ("would we
   intentionally build it?") converted an orphan estate from a retirement queue
   into a recovery register.
6. **Truthful absence is a feature.** 404 and Unknown outrank fabricated success;
   observers can no longer distinguish what exists from what is displayed because
   the two have become the same thing (P6 strategic goal, achieved).

## Final Closure Decision

```text
CLOSURE AUTHORITY ....... AD-DEMO-AL1-CLOSURE-01 (recorded verbatim, §42)
DECISION ................ CLOSE — recorded by authority prior to closure execution
EXECUTION ............... Closure Phases 2–15 executed 2026-11-24 by the executor
                          under that recorded authority (FM-M7 delegation)
SKILL RECOMMENDATION .... CLOSE (Phase 11 recommendation — consistent with the
                          recorded authority act; the skill did not self-authorise)
FROZEN BASELINE ......... WS-1 + WS-3 + P6 + P7 + Phase-4 Completion Bundle +
                          session record through §43
CAND-0146 ............... DRAFT; promotion DEFERRED (external act; unchanged)
SUCCESSOR ............... DEMO-AL:2 Narrative Alignment — OPENED by §7 of the
                          closure determination; operational opening executed by
                          fugue-tranche-open
```

**DEMO-AL:1 STATUS: CLOSED.**
