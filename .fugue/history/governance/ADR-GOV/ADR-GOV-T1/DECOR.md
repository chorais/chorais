# ADR-GOV-T1 DECOR
## Core Governance Codification — Tranche Governance Frame

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | Tranche DECOR (promoted) |
| DECOR Anchor | DECOR-ADR-GOV.T1 (ADR-GOV-T1 Tranche Activation) |
| Activation Date | 2026-11-02 |
| Authority | ADR-GOV-T1 Tranche Opening Commission (basis: FM-M4-D11-AUTHORITY-01; FM-M4-CLOSURE-01) |
| Status | ACTIVE |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# Governance Rulings (recorded at activation, binding)

Rulings recorded verbatim from the commission text; nothing invented.

| # | Ruling | Content | Basis |
|---|---|---|---|
| R1 | ECOS separation binding | ADR-GOV ≠ ECOS. No ECOS governance/architecture modification, no ECOS tranches, no implementation work. ECOS remains independent. | Commission CB-01 |
| R2 | FM-M4 evidence posture | FM-M4 evidence consumed; FM-M4 authority not inherited. Governance established only through ADR-GOV review/amendment/ratification/authority decision. Observed behaviour citable, never automatically normative. FM-M4 historical records never modified. | Commission CB-02/CB-03 |
| R3 | State governance | Working state exclusively `.fugue/state/adr-gov`; constitutional records in `.fugue/history/governance/ADR-GOV`; no state in `.fugue/state/ecos*` or `.fugue/state/fm-m4` (retired). | Commission State Governance |
| R4 | Scope fence | No drafting of ADR-GOV-0104/0105/0106; no authority governance, programme closure governance, governance templates, or governance skills — reserved for later ADR-GOV tranches. | Commission Explicit Non-Goals |
| R5 | Constraint visibility | IC-A authority continuity, IC-B authority variation, IC-C binding selection rules, IC-D between-cycle governance, IC-E governance measurement — all weakly evidenced; remain visible; never silently resolved by assumption. | Commission Active Constraints |
| R6 | Observed/inferred discipline | ADR-GOV-0101: observed lifecycle must remain distinguishable from inferred lifecycle. ADR-GOV-0102: artefacts must be evidenced within the FM-M4 population. ADR-GOV-0103: review mechanisms must remain evidence-traceable. | Commission Candidate ADR Scope, Special Requirements |

# Mandate and Scope

Codification of the strongest and most consistently evidenced governance
structures identified by FM-M4, expressed as three draft ADR candidates:

```text
ADR-GOV-0101  Fugue Governance Lifecycle
              (states, transitions, controls, variants, traceability)

ADR-GOV-0102  Governance Artefact Model
              (shared understanding, evidence catalogue/inventory, review,
               amendment, ratification, authority artefacts, programme records)

ADR-GOV-0103  Review and Challenge Process
              (review, challenge, amendment, verification, ratification
               preparation)
```

Tranche objectives TO-01…TO-06 per commission: determine codifiability of the
lifecycle, artefact model and review/challenge process; identify where observed
behaviour is and is not sufficient for codification (TO-04, TO-05); produce
ratification candidates suitable for authority review (TO-06).

All drafts remain candidates. None is governance until it passes draft review,
amendment review, ratification review and authority decision (BC-02).

# Programme Alignment

## Supported Programme Outcomes

- GO-2 — carry candidate ADRs into governed drafting (the three approved-for-drafting candidates)
- GO-3 — evidence-faithful drafting
- GO-4 — condition compliance
- GO-5 — gap and risk visibility

## Programme Acceptance Criteria Supported

- SC1 — partially: T-1 produces the draft candidates that enter the review lifecycle
- SC3 — directly: observed/inferred/unobserved distinguished
- SC4 — directly: weakly-evidenced concerns explicitly treated

## Inherited Programme Obligations

| Obligation | Disposition |
|---|---|
| BC-01…BC-05 authority boundary conditions | Adopted by this tranche |
| IC-01…IC-06 institutionalisation conditions | Adopted by this tranche |
| Skills/templates downstream of ratification (GO-6) | Out of scope; deferred to post-ratification |
| ADR-GOV-0104/0105/0106 | Deferred to future tranches (T-2/T-3/T-4 expectation) |
| Template catalogue production (FM-M4 OI-06) | Out of scope — post-ratification implementation artefact (FM-M4-D11-AUTHORITY-01 §9) |

## Relevant Programme Constraints

- SP-01/SP-02/SP-03 separation principles (ADR-GOV Charter §6)
- State domains (ADR-GOV Charter §7)
- Weakly-evidenced concerns IC-A…IC-E (ADR-GOV Charter §8)

## Non-Goals

- Drafting ADR-GOV-0104 (Ratification and Authority Model)
- Drafting ADR-GOV-0105 (Open Question Governance)
- Drafting ADR-GOV-0106 (Programme Governance and Closure)
- Defining authority governance
- Defining programme closure governance
- Defining governance templates
- Defining governance skills
- Any ECOS modification, ECOS tranche, or implementation work
- Any modification of FM-M4 historical artefacts

# Routed DECOR Items

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `.fugue/state/adr-gov/tranche-map.md` §3 T-1 | Expected T-1 scope (0101/0102/0103) | This tranche mandate | Adopted (confirmed by commission) |
| `.fugue/history/governance/FM-M4/FM-M4-RECONCILIATION-01.md` §4 OI-01…OI-05 | Weakly-evidenced concerns | Active constraints on all T-1 drafting | Still Open (carried; R5) |
| `FM-M4-RECONCILIATION-01.md` §4 OI-06 | Template catalogue production | Post-ratification activity | Out of scope for this tranche |
| `FM-M4-CLOSURE-01.md` §5 | Open concern transfers to ADR-GOV | Same as OI items above | Adopted as constraints |

# Inherited Constraints and Standing Pauses

- Standing pauses: none
- Constraints: R1–R6; BC-01…BC-05; IC-01…IC-06; IC-A…IC-E;
  FM-M4 historical immutability; state-domain exclusivity

# Exit Expectations

Per commission Success Criteria and programme SC1/SC3/SC4, closure/ratification
of T-1 will require:

- Draft candidates produced for ADR-GOV-0101, ADR-GOV-0102, ADR-GOV-0103
- Evidence traceability preserved throughout (path + locator citations)
- Boundary conditions preserved (CB-01…CB-03, BC-01…BC-05, IC-01…IC-06)
- No ECOS contamination; no FM-M4 historical artefact modified
- Codifiable and non-codifiable areas explicitly identified (TO-04, TO-05)
- Ratification candidates suitable for authority review (TO-06)

---

End of DECOR — DECOR-ADR-GOV.T1 ACTIVE