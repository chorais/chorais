# ADR-GOV-DORMANCY-01 — Programme Dormancy Act Record

> Record type: programme dormancy authority act record (DA-04).
> Act: ADR-GOV-DORMANCY-01 — Type: Programme Dormancy Authority Act.
> Status: EXECUTED. Date: 2026-11-03.
> This act records dormancy. It does not close ADR-GOV, does not retire
> ADR-GOV, and does not resolve ADR-GOV-0106.

## 1. Authority

Authority grant: **ADR-GOV-DORMANCY-01 ADR Governance Programme Dormancy
Act** (Status: Authorised, issued by the programme authority / Tech Lead,
2026-11-03). Capability basis: FM-M5 dormancy capability — established
(M5-T1), adopted (M5-D3, AO-02 PARTIALLY ADOPT), applied
(FM-M5-APPLICATION-01, determination APPLIED; FM-M5-APPLICATION-02 registry
extension, determination APPLIED).

Consumed authority records:

- ADR-GOV Programme Record — `.fugue/history/governance/ADR-GOV/ADR-GOV-programme-record.md`
- ADR-GOV-T4-CLOSURE-01 — `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md`
- ADR-GOV-T4 Closure Assessment — `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-Closure-Assessment.md`
- M5-D3 Authority Determination — `.fugue/history/governance/FM-M5/M5-T1/M5-D3-authority-determination.md`
- FM-M5-APPLICATION-01 — `.fugue/history/governance/FM-M5/APPLICATION-01/FM-M5-APPLICATION-01-determination.md`
- FM-M5-APPLICATION-02 — `.fugue/history/governance/FM-M5/APPLICATION-02/FM-M5-APPLICATION-02-determination.md`
- Canonical template — `fugue-governance` v1.7 §9 (verbatim from M5-D2 §3.4.2)

## 2. Dormancy Eligibility Verification (D-Step 2–3, G-1)

### DE-01 — C1: No Active Tranche — **PASS**

`.fugue/state/adr-gov/active-tranche.md` line 20: `Status: CLOSED`
(ADR-GOV-T4, opened 2026-11-03, closed 2026-11-03 per
ADR-GOV-T4-CLOSURE-01, ENACTED — header lines 14–18: "ADR-GOV is
OPEN / INTER-TRANCHE"). No active-tranche marker with Status: ACTIVE
exists in the ADR-GOV state domain. No other domain file presents an
active tranche.

### DE-02 — C2: No Planned Or Authorised Successor Work — **PASS**

- `.fugue/state/adr-gov/tranche-map.md`: ADR-GOV-T1…T4 all `[X] CLOSED`;
  no T5 entry exists anywhere in the map.
- ADR-GOV-T4-CLOSURE-01 §Closure Conclusion: "This act opens nothing. No
  successor tranche is opened; no successor charter is created; no T5 is
  authorised or implied."
- ADR-GOV-T4 Closure Assessment: successor recommendation for 0106
  (REQUIRE ADDITIONAL EVIDENCE) recorded as non-binding, scope-free,
  non-authorising — it creates no scope.

### DE-03 — C3: Restart Conditions Can Be Recorded — **PASS**

Two restart conditions recorded (see marker §Restart conditions), each
checkable against named recorded artefacts:

- **R1 Materially New Evidence** — checkable against the deficit set
  recorded by `ADR-GOV-T4-Programme-Governance-Evidence-Assessment.md`
  (variation/exception in cycle shape, authority contention, no governance
  act has ever acted upon between-cycle state — OQ-T3-03 basis 4 entries,
  zero in-state governed acts; no living-programme closure instance) and
  the 0106 readiness determination.
- **R2 Authority-Directed Reopening** — checkable against the existence of
  a recorded Tech Lead authority act directing restart.

### DE-04 — C4: Population Preservation — **PASS**

All populations remain consumable by reference, unchanged by this act
(fresh-verified by ADR-GOV-T4-Closure-Assessment and recorded in
ADR-GOV-T4-CLOSURE-01 §3 findings and §4 Carry-Forward Record):

- Accepted governance: 0101, 0102, 0103 (T1 authority acts), 0105 (T2),
  0104 (T3) — all STATUS = ACCEPTED GOVERNANCE, each with authority act,
  owning artefact, traceability chain and open-question register. No
  accepted governance depends on any tranche remaining open.
- Questions: 39 ACTIVE (0101×9, 0102×9, 0103×8, 0104×5, 0105×8, plus
  OQ-T3-01…03 on the T3-D4 register) — zero ownership ambiguity
  (T4-CLOSURE-01 CF-05).
- Concerns: IC-A…IC-E (IC-D Expanded But Thin; all others Carried)
  (T4-CLOSURE-01 §CF-B).
- Deferred territory: ADR-GOV-0106 — REQUIRE ADDITIONAL EVIDENCE; D11
  conditions undischarged (T4-CLOSURE-01 §CF-C).
- Residual risks / irregularities: six ADR-GOV-0104 residual risks
  (ADR-GOV-0104-AUTHORITY-01 §6); IR-6, IR-T4-1 informational (§CF-D/§CF-E).
- Lesson lineage: TL-01…TL-06 (§CF-F).

No mutation performed by this act: no question resolved, no concern
reclassified, no governance modified, no disposition changed (V-14: state
domain files byte-unchanged except the additive marker).

### DE-05 — D-1: Dormancy Eligible, Not Retirement Eligible — **PASS**

No completion determination and no programme close determination exists
for ADR-GOV: `.fugue/history/governance/ADR-GOV/` contains no
completion-authority or programme-close record (only T1–T4 tranche
records, charter, programme record, shared understanding, and the new
dormancy records); `.fugue/state/adr-gov/` contains no close/complete
records. ADR-GOV carries live unresolved territory (0106; 39 questions;
IC-A…IC-E) and is restartable — dormancy eligible under D-1. The D-1
prohibition is not triggered: a completion-determined programme would
take the retirement path; ADR-GOV has none.

**All five verifications PASS. Dormancy may proceed.**

## 3. Actions Taken

| Action | Record | Locator |
|---|---|---|
| DA-01 Dormancy record created | PROGRAMME-DORMANCY-01 promoted copy | `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md` (verbatim from the canonical applied template, M5-D2 §3.4.2) |
| DA-02 Live marker created | `programme-dormancy.md` | `.fugue/state/adr-gov/programme-dormancy.md` — Priority-1 state evidence for ADR-GOV |
| DA-03 Registry updated | `.fugue/programmes/INDEX.md` — ADR-GOV row moved OPEN · INTER-TRANCHE → OPEN · DORMANT (R-2 write point: this act) | Registry refresh-log entry 2 |
| DA-04 Act record created | This record | `.fugue/history/governance/ADR-GOV/ADR-GOV-DORMANCY-01.md` |

## 4. Transition

```text
ADR-GOV    OPEN · INTER-TRANCHE  →  OPEN · DORMANT
           STATUS = OPEN (unchanged)
           STATE  = OPEN · DORMANT
```

## 5. Dormancy Position

- **Reason:** accepted governance corpus (0101…0105) sufficient for
  operational use; ADR-GOV-0106 remains REQUIRE ADDITIONAL EVIDENCE
  (DG-04); no authorised or planned tranche exists; programme remains
  restartable.
- **Governance position:** 0101, 0102, 0103, 0104, 0105 — ACCEPTED
  GOVERNANCE, unchanged.
- **Deferred territory:** ADR-GOV-0106 — REQUIRE ADDITIONAL EVIDENCE; no
  disposition change.
- **Questions and concerns:** 39 ACTIVE questions and IC-A…IC-E preserved
  unchanged; ownership remains ADR-GOV.
- **Restart conditions:** R1 materially new programme-governance evidence
  relative to the T4-D4 evidence position; R2 authority-directed
  reopening.

## 6. Explicit Non-Goals Honoured

Not done by this act: no programme closure; no retirement; no resolution
of ADR-GOV-0106; no modification of accepted governance; no question or
concern resolved; no ADR-GOV-T5 created or authorised. The act records
dormancy only.

## 7. Effect

- ADR-GOV: **OPEN · DORMANT** (dormant since 2026-11-03).
- Dormancy episode: 1 (PROGRAMME-DORMANCY-01 live).
- Registry: ADR-GOV discoverable in OPEN · DORMANT at
  `.fugue/programmes/INDEX.md`.
- Skill behaviour: `fugue-startup` reports the dormant state from the
  marker without replay and never treats ADR-GOV as work-ready;
  `fugue-tranche-open` STOPs on the marker and requires a restart
  authority act; `fugue-reconcile` treats the marker as a recognised
  expected stop cause.
- Restart requires a separate authority act (PROGRAMME-RESTART-01)
  consuming this marker and citing satisfied restart conditions with
  evidence. Upon restart the live marker is retired verbatim to programme
  records and ADR-GOV stands at OPEN · INTER-TRANCHE.

## Success Criteria

| SC | Result |
|---|---|
| SC-01 C1–C4 verified | PASS — §2 DE-01…DE-04 with locators |
| SC-02 D-1 verified | PASS — §2 DE-05 |
| SC-03 ADR-GOV-PROGRAMME-DORMANCY-01 created | DONE — promoted copy at `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md` |
| SC-04 programme-dormancy.md created | DONE — `.fugue/state/adr-gov/programme-dormancy.md` |
| SC-05 Programme registry updated | DONE — OPEN · DORMANT section + refresh log |
| SC-06 ADR-GOV OPEN · INTER-TRANCHE → OPEN · DORMANT | DONE |

**ADR-GOV-DORMANCY-01: EXECUTED. ADR-GOV stands OPEN · DORMANT.**