# ECOS-F:5 Opening Readiness Review — D-4
# Standing Pause Assessment (OR-4)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:5 Opening
Readiness Review commission. Read-only: no tranche opened, no
architecture invented, no pause lifted. Evidence-backed only.

---

## Enumeration Basis

The canonical enumeration of the thirteen standing pauses is recorded
in the programme-continuity state surface:

```text
.fugue/state/ecos/prior-tranche.md § Standing Pauses

"All thirteen standing pauses carried forward UNLIFTED through every
ECOS-F:4 work unit (reaffirmed at opening and in the closure act);
pauses expire only by their own recorded authority acts."
```

The same enumeration is preserved in the superseded prior-tranche
reference (`state/prior-tranche-ECOS-F-3-superseded.md`).

Precedent note: ECOS-F:1 TA-10 D-4 retired only ECOS-F:1's
tranche-specific pauses and explicitly recorded that "retirement of a
pause is not equivalent to authorisation of work". No analogous
retirement act exists for the thirteen pauses carried through the
ECOS-F-era tranches. This review lifts nothing.

---

## Pause Assessment Table

| # | Pause | Status | Impacts F:5? | Lift Required? |
|---|---|---|---|---|
| 1 | ADR-RX-01 (IN FORCE) | UNLIFTED | No — governance/record discipline | No |
| 2 | Post-closure cluster execution/activation/unfencing authority ungranted | UNLIFTED | No — outside F:5 scope per ratified roadmap | No |
| 3 | xm8 freeze discipline | UNLIFTED | No — platform-freeze discipline, not F:5 work | No |
| 4 | HITL-3 five-fixture reference corpus sentinel | UNLIFTED | No — record-discipline sentinel | No |
| 5 | O-R10 consensus-before-arbitration | UNLIFTED | No — governance/decision discipline | No |
| 6 | Certified-surface authority requirement (AD-ECOS-D-5-CS-01) | UNLIFTED | No — constrains certification claims, applies equally in F:5 without lift | No |
| 7 | Deterministic-path byte-identity expectation | UNLIFTED | No — already honoured by the ECOS-F:4 determinism gates; F:5 inherits it as discipline, not as work | No |
| 8 | Federated six-peer-root shape and frozen API surface | UNLIFTED | No — federated surface is outside F:5 scope | No |
| 9 | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`) | UNLIFTED | No — record-area discipline | No |
| 10 | SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11) | UNLIFTED | **Yes — direct.** F:5 runtime work over persistence surfaces requires PostgreSQL-backed verification; SD-1 is mandatory whenever that occurs (executed at every ECOS-F:4 cohort and at CP-1) | No — obeyed, not lifted |
| 11 | TA-01 D-7 sharding/relationships pause | UNLIFTED | **Potential.** Gates extended repository surfaces (sharding/relationships); ECOS-F:4 deferred those surfaces under this authority; F:5 charter must not presume their availability | Only if the F:5 charter scopes extended repository surfaces |
| 12 | ADR-0137 snapshot/preservation pause | UNLIFTED | **Potential.** Gates snapshot/preservation repository surfaces (same ECOS-F:4 deferral posture) | Only if the F:5 charter scopes those surfaces |
| 13 | IA-01 optimistic-concurrency deferral | UNLIFTED | **Potential.** Gates optimistic-concurrency repository surfaces (same posture) | Only if the F:5 charter scopes those surfaces |

The ECOS-F:4 charter (P-CON-01) bound all thirteen pauses; the closure
act reaffirmed them; the candidate ECOS-F:5 charter does not request
any lift. No pause has an expiry condition that has matured: pauses
expire only by their own recorded authority acts, and none exists.

---

## OR-4 Output

```text
Pauses reviewed:      13 / 13
Status:               13 UNLIFTED
Direct F:5 impact:    1 (SD-1 — obeyed as mandatory discipline,
                       not lifted)
Conditional impact:   3 (TA-01 D-7, ADR-0137, IA-01 — bind any F:5
                       charter extension into extended repository
                       surfaces; lifts require separate authority
                       acts)
Lifts performed:      0
```

The F:5 charter evaluation must (a) carry SD-1 forward as a binding
verification directive for any PostgreSQL-backed runtime work, and
(b) make no assumption that TA-01 D-7, ADR-0137 or IA-01 surfaces are
available unless the Authority separately lifts them.

## End Of D-4
