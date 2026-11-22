# ECOS-F:4 Charter Revision Package
# Amendment Trace

## Purpose

Traceability record for the revised ECOS-F:4 charter
(`ECOS-F-4-charter.md`). Every amendment in the twelve-amendment
package directed by ECOS-F:P-03 D-6, and every Authority disposition
carried by the P-03 acceptance determination, is mapped to the
charter section that incorporates it. No amendment is silently
absorbed.

## Status

```text
Prepared:    2026-11-19
Character:   Revision package for authority approval review
             — no approval, no opening, no gate execution,
             no pause lift
Amendments:  12 of 12 INCORPORATED
Dispositions: staged, not executed
```

## Sources of Authority

```text
ECOS-F:P-01  ACCEPTED & CLOSED — D-5/D-6 ratified as planning baseline
ECOS-F:P-02  ACCEPTED & CLOSED — programme DECOR baseline ACTIVATED
ECOS-F:P-03  ACCEPTED & CLOSED — F-1/F-2/F-3, OG-1..OG-4, CP-1 basis
```

## Amendment Trace Table

| # | Amendment (P-03 D-6) | Charter Section(s) | Status | Evidence |
|---|---|---|---|---|
| 1 | Name alignment — execution model named "Domain Model Realisation" | Title; Charter Classification | INCORPORATED | P-01 D-5 row ECOS-F:4 |
| 2 | M-2 / CP-1 anchoring, including the clarified M-2 reading | Realisation Surface (M-2 clarified reading); Acceptance Boundary CP-1; SC-1 | INCORPORATED | P-03 F-2 (binding); P-03 D-5 C-1..C-7 |
| 3 | Programme DECOR reconciliation — P-DES-01..05, P-CON-01..07, P-RSK-01/05 carried | Programme Alignment table; Governance Notes | INCORPORATED | `.fugue/state/ecos/programme-decor.md` (ACTIVE) |
| 4 | Scale facts — 41 unrealised classes, 411 fields, 255 invariants, typed references, enumeration postures | Realisation Surface (Scale Facts) | INCORPORATED | Tranche-3 closure record L140-150 (411/255 verified); ECOS-F:3:2..3:6 cohort evidence; crosswalk typed references |
| 5 | Revision envelope [1..6] with out-of-envelope rejection | Scope Included (Revision Envelope); C-3; AC21 | INCORPORATED | FA-ASSERTION supportedRevisions [1..6] (crosswalk L62-65) |
| 6 | FF-A generation guard requirement | Realisation Surface; AC7; C-1; completion statement | INCORPORATED | ECOS-F-3-4 fabric determination report L49-64 (No-Derivation-Owed; ADR-0142 D-8) |
| 7 | SD-1 restart validation operationalised at expanded corpus, per provider | Scope Included (Certification); C-6; AC24; Governance Notes | INCORPORATED | P-CON-05 (mandatory); ECOS-F:2 SD-1 precedent |
| 8 | Work-unit decomposition — family-cohort model ECOS-F:4:0..4:6 | Work-Unit Structure | INCORPORATED | P-03 F-3 (accepted as opening basis); P-03 D-3 |
| 9 | Opening-gate incorporation — OG-1..OG-4 staged as preconditions | Opening-Gate Preconditions; Status (opening act composition) | INCORPORATED | P-03 acceptance, OG-1..OG-4 adopted for opening review |
| 10 | CP-1 acceptance boundary adopted verbatim as closure basis | Acceptance Boundary CP-1 (C-1..C-7); AC19..AC25 | INCORPORATED | P-03 CP-1 Determination (mandatory elements recognised) |
| 11 | Charter classification — Execution tranche; Contract-Capable, Model-Realising, Non-Runtime | Charter Classification; Scope Excluded | INCORPORATED | P-01 D-5; WBS G-7 boundary (ECOS-F:5) |
| 12 | Inputs updated — P-01 D-5/D-6 and programme DECOR added to authority basis | Authority Basis | INCORPORATED | P-01 acceptance determination D-1/D-2; P-02 activation act |

## Authority Disposition Trace

| Disposition | Charter Treatment | Status |
|---|---|---|
| F-1 — charter requires amendment prior to opening review | This revision package is the amendment exercise; draft charter retained unmodified as historical evidence | PERFORMED (revision submitted; approval pending) |
| F-2 — M-2 clarification is binding | Stated as binding per P-03 F-2, "unless replaced by a formal milestone amendment"; not silently redefined | INCORPORATED |
| F-3 — family-cohort execution model accepted as opening basis | Work-Unit Structure adopts ECOS-F:4:0..4:6 with 4:0 gate constraint | INCORPORATED |
| OG-1 — WP-08 FUNCTIONALLY SUPERSEDED (recommended) | Staged in Opening-Gate Preconditions; executed only by opening act | STAGED — NOT EXECUTED |
| OG-2 — IC-2 disposed before realisation begins | Staged; charter forbids deferral into execution | STAGED — NOT EXECUTED |
| OG-3 — TA-R3 retirement acknowledged at opening | Staged; exclusions governed through charter scope | STAGED — NOT EXECUTED |
| OG-4 — estate-policy-pack posture decided at opening; leading candidate defer-to-ECOS-F:5 with recorded destination | Staged with leading candidate recorded; decision reserved to opening act | STAGED — NOT EXECUTED |
| CP-1 Determination — mandatory closure elements | C-1..C-7 adopted verbatim as the acceptance boundary | INCORPORATED |

## Boundary Compliance

```text
Draft charter (SUCCESSOR_TRANCHE_CHARTER.md)  NOT MODIFIED
Tranche-3 records                             NOT MODIFIED
Programme DECOR baseline                      NOT MODIFIED
Register                                      NOT MODIFIED
Lattice codebase                              NOT TOUCHED
Registry INDEX.md                             NOT UPDATED
                                              (no state change —
                                              revision package,
                                              P-03 precedent)
Standing pauses                               UNLIFTED (13)
OG-1..OG-4                                    NOT EXECUTED
ECOS-F:4                                      NOT APPROVED,
                                              NOT OPENED
```

## Verification Notes

Evidence citations were re-verified by direct inspection during
package preparation:

- Draft charter read in full (97 lines, DRAFT / NOT APPROVED).
- Programme DECOR baseline read in full (ACTIVE; 25 elements:
  P-DES-01..05, P-EXT-01..03, P-CON-01..07, P-OPP-01..04,
  P-RSK-01..06).
- Field/invariant totals (411/255) verified verbatim at
  `Tranche-3-Register-Completion-Knowledge-Model-Derivation/closure-record.md`
  L140-150 (93+57+74+126+61 = 411; 32+34+59+76+54 = 255) and
  cross-checked against P-01 D-3 L113-116.
- FF-A determination verified at
  `Tranche-3-.../ECOS-F-3-4-fabric-derivation-determination-report.md`
  L49-64.
- FA-ASSERTION realised row verified at
  `Tranche-3-.../ECOS-F-3-7-register-to-type-crosswalk.md` L62-65.
- WBS gate labels (G-1..G-8) noted as distinct from opening-gate
  labels OG-1..OG-4; OG- labels retained in this charter to avoid
  the label collision identified during P-03.

## End Of Amendment Trace
